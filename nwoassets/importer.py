from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
import csv
import hashlib
import os
import struct

from .appearance_sheet import split_appearance_sheet
from .client import inspect_dat, inspect_spr
from .content import sha256_file
from .errors import FormatError
from .otb import OtbNode, inspect_otb, parse_otb_tree
from .otfi import OtfiConfig, parse_otfi
from .pipeline import inspect_client, validate_root
from .png import (
    MAX_ITEM_DIMENSION,
    PngImage,
    normalize_rgba,
    read_png_rgba,
    split_vertical_animation_sheet,
)
from .roundtrip import (
    DatRecordSpan,
    append_spr_blocks,
    encode_item_appearance,
    read_dat_animation_timings,
    scan_dat_record_spans,
    write_dat_item_appearances,
    write_otb_document,
)
from .sprites import (
    RGBA_SIZE,
    decode_sprite_rgba,
    decode_sprite_for_hash,
    encode_sprite_rgba,
    read_spr_blocks,
    sprite_hash,
)
from .versioning import create_version, require_asset_layout


@dataclass(frozen=True)
class ManifestEntry:
    sequence: int
    client_id: int
    source_path: Path
    frames: int
    frame_duration_ms: int | None
    animation_async: bool
    preserve_layout: bool = False
    frame_sequence: tuple[int, ...] = ()
    frame_durations_ms: tuple[int, ...] = ()


@dataclass(frozen=True)
class PreparedItem:
    sequence: int
    client_id: int
    source_path: str
    file_sha256: str
    pixels_sha256: str
    image_width: int
    image_height: int
    width_tiles: int
    height_tiles: int
    frames: int
    frame_duration_ms: int | None
    animation_async: bool
    sprite_ids: tuple[int, ...]
    sprite_hash: str
    layout_preserved: bool = False
    layers: int = 1
    pattern_x: int = 1
    pattern_y: int = 1
    pattern_z: int = 1
    frame_sequence: tuple[int, ...] = ()
    frame_durations_ms: tuple[int, ...] = ()


def read_manifest(path: Path) -> list[ManifestEntry]:
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            required = {"sequence", "client_id", "source_path"}
            missing = required - set(reader.fieldnames or ())
            if missing:
                raise FormatError(
                    f"{path}: colunas ausentes no manifesto: {', '.join(sorted(missing))}"
                )
            rows = list(reader)
    except (OSError, UnicodeError, csv.Error) as exc:
        raise FormatError(f"{path}: não foi possível ler o manifesto: {exc}") from exc
    if not rows:
        raise FormatError(f"{path}: manifesto vazio")

    entries: list[ManifestEntry] = []
    for row_number, row in enumerate(rows, start=2):
        raw_preserve = (row.get("preserve_layout") or "0").strip()
        if raw_preserve not in {"0", "1"}:
            raise FormatError(f"{path}:{row_number}: preserve_layout deve ser 0 ou 1")
        preserve_layout = raw_preserve == "1"
        if preserve_layout and any(
            (row.get(field) or "").strip()
            for field in ("frames", "frame_duration_ms", "animation_async", "frame_sequence", "frame_durations_ms")
        ):
            raise FormatError(
                f"{path}:{row_number}: preserve_layout exige frames/duracao/async vazios; "
                "os valores existentes do DAT serao preservados"
            )
        try:
            sequence = int(row["sequence"])
            client_id = int(row["client_id"])
            frames = int((row.get("frames") or "1").strip())
        except (TypeError, ValueError) as exc:
            raise FormatError(
                f"{path}:{row_number}: sequence/client_id/frames inválido"
            ) from exc
        if not 1 <= frames <= 255:
            raise FormatError(f"{path}:{row_number}: frames deve estar entre 1 e 255")
        raw_duration = (row.get("frame_duration_ms") or "").strip()
        raw_sequence = (row.get("frame_sequence") or "").strip()
        raw_durations = (row.get("frame_durations_ms") or "").strip()
        try:
            frame_duration_ms = int(raw_duration) if raw_duration else None
            frame_sequence = tuple(map(int, raw_sequence.split("|"))) if raw_sequence else ()
            frame_durations_ms = tuple(map(int, raw_durations.split("|"))) if raw_durations else ()
        except ValueError as exc:
            raise FormatError(
                f"{path}:{row_number}: frame_duration_ms inválido"
            ) from exc
        raw_async = (row.get("animation_async") or "0").strip()
        if raw_async not in {"0", "1"}:
            raise FormatError(
                f"{path}:{row_number}: animation_async deve ser 0 ou 1"
            )
        animation_async = raw_async == "1"
        if frame_sequence or frame_durations_ms:
            if frame_duration_ms is not None:
                raise FormatError(f"{path}:{row_number}: duração uniforme e por passo são incompatíveis")
            if not 2 <= len(frame_sequence) <= 255 or len(frame_sequence) != len(frame_durations_ms):
                raise FormatError(f"{path}:{row_number}: informe uma duração para cada um dos 2 a 255 passos")
            if set(frame_sequence) != set(range(1, frames + 1)):
                raise FormatError(f"{path}:{row_number}: cada quadro da folha deve aparecer na sequência")
            if any(not 1 <= value <= 0xFFFFFFFF for value in frame_durations_ms):
                raise FormatError(f"{path}:{row_number}: duração por passo fora da faixa")
        elif frames > 1 and frame_duration_ms is None:
            raise FormatError(
                f"{path}:{row_number}: animação exige frame_duration_ms"
            )
        if frames == 1 and not frame_sequence and (frame_duration_ms is not None or animation_async):
            raise FormatError(
                f"{path}:{row_number}: duração/async exige mais de um frame"
            )
        raw_source = (row.get("source_path") or "").strip()
        if not raw_source:
            raise FormatError(f"{path}:{row_number}: source_path vazio")
        source = Path(raw_source)
        if not source.is_absolute():
            source = path.parent / source
        source = source.resolve()
        if source.suffix.casefold() != ".png" or not source.is_file():
            raise FormatError(f"{path}:{row_number}: PNG não encontrado: {source}")
        entries.append(
            ManifestEntry(
                sequence,
                client_id,
                source,
                frames,
                frame_duration_ms,
                animation_async,
                preserve_layout,
                frame_sequence,
                frame_durations_ms,
            )
        )

    expected_sequences = list(range(1, len(entries) + 1))
    sequences = [entry.sequence for entry in entries]
    if sequences != expected_sequences:
        raise FormatError(
            f"{path}: sequence deve ser contínua e ordenada: esperado "
            f"{expected_sequences}, recebido {sequences}"
        )
    client_ids = [entry.client_id for entry in entries]
    if len(set(client_ids)) != len(client_ids):
        raise FormatError(f"{path}: Client IDs duplicados")
    sources = [str(entry.source_path).casefold() for entry in entries]
    if len(set(sources)) != len(sources):
        raise FormatError(f"{path}: caminhos PNG duplicados")
    return entries


def prepare_preserved_appearance(
    entry: ManifestEntry,
    source_data: bytes,
    source_span: DatRecordSpan,
    otfi: OtfiConfig,
    first_sprite_id: int,
) -> tuple[PngImage, tuple[bytes, ...], tuple[int, ...], bytes]:
    """Read the export layout and replace only its sprite-ID array.

    Item records have exactly one appearance. Copy its metadata byte for byte,
    including exactSize, all patterns/layers and variable animation timings.
    """
    if source_span.category != "items" or len(source_span.appearances) != 1:
        raise FormatError("preserve_layout exige um item DAT com uma aparencia")
    if entry.client_id != source_span.thing_id:
        raise FormatError("preserve_layout: Client ID diverge do registro DAT")
    appearance = source_span.appearances[0]
    cell_width = appearance.width * otfi.sprite_size
    cell_height = appearance.height * otfi.sprite_size
    if max(cell_width, cell_height) > MAX_ITEM_DIMENSION:
        raise FormatError("preserve_layout: tamanho do quadro excede o limite de item")
    if len(appearance.sprite_ids) > otfi.sprite_data_size:
        raise FormatError("preserve_layout: quantidade de sprites excede o perfil OTFI")
    sheet_width = cell_width * appearance.layers * appearance.pattern_x
    sheet_height = cell_height * appearance.frames * appearance.pattern_y * appearance.pattern_z
    image = normalize_rgba(read_png_rgba(
        entry.source_path,
        max_width=sheet_width,
        max_height=sheet_height,
    ))
    groups = split_appearance_sheet(
        image, sprite_size=otfi.sprite_size,
        width=appearance.width, height=appearance.height,
        layers=appearance.layers, pattern_x=appearance.pattern_x,
        pattern_y=appearance.pattern_y, pattern_z=appearance.pattern_z,
        frames=appearance.frames,
    )
    tiles = tuple(tile for group in groups for tile in group)
    if len(tiles) != len(appearance.sprite_ids) or len(tiles) > otfi.sprite_data_size:
        raise FormatError("preserve_layout: quantidade de sprites diverge da baseline")
    sprite_ids = tuple(range(first_sprite_id, first_sprite_id + len(tiles)))
    maximum = 0xFFFFFFFF if otfi.extended else 0xFFFF
    if first_sprite_id < 1 or sprite_ids[-1] > maximum:
        raise FormatError("preserve_layout: Sprite IDs excedem o perfil DAT")
    code = "I" if otfi.extended else "H"
    old_ids = struct.pack("<" + code * len(tiles), *appearance.sprite_ids)
    original = source_data[source_span.properties_end:source_span.end]
    if not original.endswith(old_ids):
        raise FormatError("preserve_layout: array de sprites DAT inconsistente")
    replacement = original[:-len(old_ids)] + struct.pack("<" + code * len(tiles), *sprite_ids)
    return image, tiles, sprite_ids, replacement


def _parse_otb_attributes(node: OtbNode, source: str) -> tuple[int | None, list[tuple[int, bytes]]]:
    if len(node.data) < 5:
        raise FormatError(f"{source}: nó OTB curto demais")
    position = 5
    attributes: list[tuple[int, bytes]] = []
    client_id: int | None = None
    while position < len(node.data):
        if position + 3 > len(node.data):
            raise FormatError(f"{source}: atributo OTB truncado")
        attribute = node.data[position]
        length = struct.unpack_from("<H", node.data, position + 1)[0]
        position += 3
        if position + length > len(node.data):
            raise FormatError(f"{source}: payload OTB truncado")
        payload = node.data[position : position + length]
        position += length
        attributes.append((attribute, payload))
        if attribute == 0x11:
            if length != 2:
                raise FormatError(f"{source}: Client ID OTB com tamanho {length}")
            client_id = struct.unpack("<H", payload)[0]
    return client_id, attributes


def _otb_sprite_hashes(path: Path) -> dict[int, list[bytes]]:
    _file_version, root = parse_otb_tree(path)
    result: dict[int, list[bytes]] = {}
    for index, node in enumerate(root.children):
        client_id, attributes = _parse_otb_attributes(node, f"{path}:nó-{index}")
        if client_id is None:
            continue
        hashes = [payload for attribute, payload in attributes if attribute == 0x20]
        if hashes:
            if any(len(value) != 16 for value in hashes):
                raise FormatError(f"{path}: SpriteHash inválido no Client ID {client_id}")
            result.setdefault(client_id, []).extend(hashes)
    return result


def update_otb_sprite_hashes(
    source: Path,
    destination: Path,
    replacements: dict[int, bytes],
    *,
    animated: dict[int, bool] | None = None,
) -> dict[int, int]:
    if source.resolve() == destination.resolve() or destination.exists():
        raise FormatError("OTB de destino deve ser novo e diferente da origem")
    if any(len(value) != 16 for value in replacements.values()):
        raise FormatError("todo SpriteHash deve possuir 16 bytes")
    animated = animated or {}
    if not set(animated).issubset(replacements):
        raise FormatError("flags de animacao OTB exigem SpriteHash no mesmo Client ID")
    file_version, root = parse_otb_tree(source)
    original_root_data = root.data
    original_nodes = tuple((node.data, node.children) for node in root.children)
    expected_node_data: dict[int, bytes] = {}
    updated = {client_id: 0 for client_id in replacements}
    for index, node in enumerate(root.children):
        client_id, attributes = _parse_otb_attributes(node, f"{source}:nó-{index}")
        if client_id not in replacements:
            continue
        rebuilt = bytearray(node.data[:5])
        if client_id in animated:
            flags = struct.unpack_from("<I", rebuilt, 1)[0]
            animation_bit = 1 << 24
            flags = flags | animation_bit if animated[client_id] else flags & ~animation_bit
            struct.pack_into("<I", rebuilt, 1, flags)
        found_hash = False
        for attribute, payload in attributes:
            if attribute == 0x20:
                payload = replacements[client_id]
                found_hash = True
            rebuilt.append(attribute)
            rebuilt.extend(struct.pack("<H", len(payload)))
            rebuilt.extend(payload)
        if not found_hash:
            rebuilt.append(0x20)
            rebuilt.extend(struct.pack("<H", 16))
            rebuilt.extend(replacements[client_id])
        node.data = bytes(rebuilt)
        expected_node_data[index] = node.data
        updated[client_id] += 1
    missing = sorted(client_id for client_id, count in updated.items() if count == 0)
    if missing:
        raise FormatError(f"Client IDs não mapeados no OTB: {missing}")
    write_otb_document(file_version, root, destination)
    written_version, written_root = parse_otb_tree(destination)
    if written_version != file_version or written_root.data != original_root_data:
        raise FormatError("header/root OTB mudou durante a importação")
    if len(written_root.children) != len(original_nodes):
        raise FormatError("quantidade de nós OTB mudou durante a importação")
    for index, (written_node, (original_data, original_children)) in enumerate(
        zip(written_root.children, original_nodes)
    ):
        expected_data = expected_node_data.get(index, original_data)
        if written_node.data != expected_data or written_node.children != original_children:
            raise FormatError(f"nó OTB {index} sofreu alteração fora do escopo")
    written = _otb_sprite_hashes(destination)
    for client_id, expected in replacements.items():
        if not written.get(client_id) or any(value != expected for value in written[client_id]):
            raise FormatError(f"SpriteHash OTB não persistiu para Client ID {client_id}")
    return updated


def verify_sprite_hash_algorithm(
    dat_path: Path,
    spr_path: Path,
    otb_path: Path,
    otfi: OtfiConfig,
    *,
    sample_limit: int = 64,
) -> dict[str, object]:
    data = dat_path.read_bytes()
    items = {
        span.thing_id: span
        for span in scan_dat_record_spans(data, otfi, str(dat_path))
        if span.category == "items"
    }
    otb_hashes = _otb_sprite_hashes(otb_path)
    candidates = sorted(set(items) & set(otb_hashes))
    if not candidates:
        raise FormatError("não há hashes OTB disponíveis para validar o algoritmo")
    if len(candidates) > sample_limit:
        indices = {
            round(index * (len(candidates) - 1) / (sample_limit - 1))
            for index in range(sample_limit)
        }
        candidates = [candidates[index] for index in sorted(indices)]

    sprite_ids: set[int] = set()
    selected: dict[int, tuple[int, ...]] = {}
    for client_id in candidates:
        appearance = items[client_id].appearances[0]
        count = appearance.width * appearance.height * appearance.layers
        selected[client_id] = appearance.sprite_ids[:count]
        sprite_ids.update(sprite_id for sprite_id in selected[client_id] if sprite_id)
    blocks = read_spr_blocks(spr_path, sprite_ids, otfi)
    blank = bytes(RGBA_SIZE)
    mismatches: list[dict[str, object]] = []
    for client_id, ids in selected.items():
        tiles = [
            blank
            if sprite_id == 0
            else decode_sprite_for_hash(blocks[sprite_id], transparency=otfi.transparency)
            for sprite_id in ids
        ]
        calculated = sprite_hash(tiles)
        expected_values = otb_hashes[client_id]
        if any(value != calculated for value in expected_values):
            mismatches.append(
                {
                    "client_id": client_id,
                    "calculated": calculated.hex().upper(),
                    "expected": [value.hex().upper() for value in expected_values],
                }
            )
    return {
        "sample_count": len(candidates),
        "mismatch_count": len(mismatches),
        "mismatches": mismatches[:20],
        "passed": not mismatches,
    }


def _sha256_segment(path: Path, start: int, length: int | None = None) -> str:
    digest = hashlib.sha256()
    remaining = length
    with path.open("rb") as stream:
        stream.seek(start)
        while remaining is None or remaining > 0:
            request = 1024 * 1024 if remaining is None else min(1024 * 1024, remaining)
            chunk = stream.read(request)
            if not chunk:
                break
            digest.update(chunk)
            if remaining is not None:
                remaining -= len(chunk)
    if remaining not in (None, 0):
        raise FormatError(f"{path}: segmento solicitado ultrapassa o fim do arquivo")
    return digest.hexdigest().upper()


def _transaction_path(path: Path, kind: str) -> Path:
    return path.with_name(f".{path.name}.nwoassets.{kind}")


def _remove_if_exists(paths: list[Path]) -> None:
    for path in paths:
        try:
            path.unlink()
        except FileNotFoundError:
            pass


def _commit_transaction(
    root: Path,
    replacements: dict[Path, Path],
    *,
    deep_spr: bool,
) -> dict[str, object]:
    rollback = {original: _transaction_path(original, "rollback") for original in replacements}
    conflicts = [str(path) for path in rollback.values() if path.exists()]
    if conflicts:
        raise FormatError(f"arquivos de rollback já existem: {conflicts}")

    moved: list[Path] = []
    try:
        for original in replacements:
            os.replace(original, rollback[original])
            moved.append(original)
        for original, pending in replacements.items():
            os.replace(pending, original)
        final_report = validate_root(root, deep_spr=deep_spr)
        if not final_report["passed"]:
            raise FormatError(
                f"validação final reprovou; alterações revertidas: "
                f"{final_report['errors']}"
            )
    except BaseException as original_error:
        restoration_errors: list[str] = []
        for original in reversed(moved):
            old = rollback[original]
            if old.exists():
                try:
                    os.replace(old, original)
                except OSError as exc:
                    restoration_errors.append(f"{original}: {exc}")
        _remove_if_exists(list(replacements.values()))
        if restoration_errors:
            raise FormatError(
                "falha crítica ao restaurar arquivos após erro: "
                + "; ".join(restoration_errors)
            ) from original_error
        raise
    else:
        _remove_if_exists(list(rollback.values()))
        return final_report


def _import_items_impl(
    root: Path,
    manifest_path: Path,
    *,
    deep_spr: bool = False,
) -> dict[str, object]:
    root = root.resolve()
    manifest_path = manifest_path.resolve()
    layout = require_asset_layout(root)
    entries = read_manifest(manifest_path)
    source_report = inspect_client(root, deep_spr=deep_spr)
    if not source_report["passed"]:
        raise FormatError(f"baseline de origem reprovou: {source_report['errors']}")
    paths = {name: Path(value) for name, value in source_report["paths"].items()}
    maps = sorted(layout["world"].glob("*.otbm"))
    if len(maps) != 1:
        raise FormatError(f"esperado um mapa canônico; encontrados {len(maps)}")
    protected_sources = {**paths, "otbm": maps[0]}
    protected_untouched = {
        "otfi": paths["otfi"],
        "otbm": maps[0],
        **{
            f"xml:{path.relative_to(root).as_posix()}": path
            for path in sorted((root / "assets").rglob("*.xml"))
        },
        **{
            f"otml:{path.relative_to(root).as_posix()}": path
            for path in sorted(root.glob("*.otml"))
        },
    }
    source_hashes_before = {
        name: sha256_file(path) for name, path in protected_sources.items()
    }
    otfi = parse_otfi(paths["otfi"])
    if not (otfi.extended and otfi.transparency and otfi.frame_durations and otfi.frame_groups):
        raise FormatError("importador exige as quatro features OTFI da baseline")
    max_item_id = int(source_report["dat"]["max_ids"]["items"])
    invalid_ids = sorted(
        entry.client_id for entry in entries if entry.client_id < 100 or entry.client_id > max_item_id
    )
    if invalid_ids:
        raise FormatError(
            f"esta fase importa somente em Client IDs existentes 100..{max_item_id}: {invalid_ids}"
        )

    hash_gate = verify_sprite_hash_algorithm(paths["dat"], paths["spr"], paths["otb"], otfi)
    if not hash_gate["passed"]:
        raise FormatError(
            "algoritmo SpriteHash não coincide com a baseline: "
            f"{hash_gate['mismatches'][:3]}"
        )

    old_sprite_count = int(source_report["spr"]["sprite_count"])
    next_sprite_id = old_sprite_count + 1
    blocks: list[bytes] = []
    expected_tiles: dict[int, bytes] = {}
    appearances: dict[int, bytes] = {}
    hashes: dict[int, bytes] = {}
    prepared: list[PreparedItem] = []
    source_data = paths["dat"].read_bytes()
    source_spans = scan_dat_record_spans(source_data, otfi, str(paths["dat"]))
    source_items = {span.thing_id: span for span in source_spans if span.category == "items"}
    animated_preserved_ids = {
        entry.client_id for entry in entries
        if entry.preserve_layout and source_items[entry.client_id].appearances[0].frames > 1
    }
    source_timings = read_dat_animation_timings(
        source_data, otfi, "items", animated_preserved_ids, str(paths["dat"])
    ) if animated_preserved_ids else {}
    for entry in entries:
        layers = pattern_x = pattern_y = pattern_z = 1
        frames = entry.frames
        animation_async = entry.animation_async
        first_frame_offset = 0
        if entry.preserve_layout:
            source_span = source_items[entry.client_id]
            appearance = source_span.appearances[0]
            image, tiles, sprite_ids, encoded = prepare_preserved_appearance(
                entry, source_data, source_span, otfi, next_sprite_id
            )
            width_tiles, height_tiles = appearance.width, appearance.height
            layers, frames = appearance.layers, appearance.frames
            pattern_x, pattern_y, pattern_z = appearance.pattern_x, appearance.pattern_y, appearance.pattern_z
            timing = source_timings.get(entry.client_id)
            animation_async = timing.animation_async if timing else False
        else:
            image = normalize_rgba(
                read_png_rgba(
                    entry.source_path,
                    max_width=MAX_ITEM_DIMENSION,
                    max_height=MAX_ITEM_DIMENSION * entry.frames,
                )
            )
            tiles, width_tiles, height_tiles = split_vertical_animation_sheet(
                image, entry.frames, otfi.sprite_size
            )
            sprite_ids = tuple(range(next_sprite_id, next_sprite_id + len(tiles)))
            if entry.frame_sequence:
                tiles_per_frame = width_tiles * height_tiles
                frame_offsets = [(frame - 1) * tiles_per_frame for frame in entry.frame_sequence]
                first_frame_offset = frame_offsets[0]
                sprite_ids = tuple(
                    sprite_id for offset in frame_offsets
                    for sprite_id in sprite_ids[offset:offset + tiles_per_frame]
                )
                frames = len(entry.frame_sequence)
            encoded = encode_item_appearance(
                width_tiles,
                height_tiles,
                frames,
                sprite_ids,
                otfi,
                frame_duration_ms=entry.frame_duration_ms,
                frame_durations_ms=entry.frame_durations_ms or None,
                animation_async=entry.animation_async,
            )
        if len(tiles) > otfi.sprite_data_size:
            raise FormatError(
                f"Client ID {entry.client_id}: aparência usa {len(tiles)} sprites; "
                f"limite OTFI {otfi.sprite_data_size}"
            )
        blocks.extend(encode_sprite_rgba(tile) for tile in tiles)
        expected_tiles.update(zip(range(next_sprite_id, next_sprite_id + len(tiles)), tiles))
        next_sprite_id += len(tiles)
        appearances[entry.client_id] = encoded
        first_frame_tile_count = width_tiles * height_tiles * layers
        item_hash = sprite_hash(tiles[first_frame_offset:first_frame_offset + first_frame_tile_count])
        hashes[entry.client_id] = item_hash
        prepared.append(
            PreparedItem(
                sequence=entry.sequence,
                client_id=entry.client_id,
                source_path=str(entry.source_path),
                file_sha256=sha256_file(entry.source_path),
                pixels_sha256=hashlib.sha256(image.rgba).hexdigest().upper(),
                image_width=image.width,
                image_height=image.height,
                width_tiles=width_tiles,
                height_tiles=height_tiles,
                frames=frames,
                frame_duration_ms=entry.frame_duration_ms,
                animation_async=animation_async,
                sprite_ids=sprite_ids,
                sprite_hash=item_hash.hex().upper(),
                layout_preserved=entry.preserve_layout,
                layers=layers,
                pattern_x=pattern_x,
                pattern_y=pattern_y,
                pattern_z=pattern_z,
                frame_sequence=entry.frame_sequence,
                frame_durations_ms=entry.frame_durations_ms,
            )
        )

    targets = {
        name: _transaction_path(paths[name], "pending")
        for name in ("dat", "spr", "otb")
    }
    stale = [str(path) for path in targets.values() if path.exists()]
    if stale:
        raise FormatError(f"arquivos temporários de importação já existem: {stale}")
    backup = create_version(root)

    def abort_pending(message: str) -> None:
        _remove_if_exists(list(targets.values()))
        raise FormatError(message)

    try:
        append_spr_blocks(paths["spr"], targets["spr"], otfi, blocks)
        write_dat_item_appearances(paths["dat"], targets["dat"], otfi, appearances)
        otb_updates = update_otb_sprite_hashes(
            paths["otb"],
            targets["otb"],
            hashes,
            animated={item.client_id: item.frames > 1 for item in prepared if not item.layout_preserved},
        )

        pending_spr = inspect_spr(targets["spr"], otfi, deep=deep_spr)
        pending_dat = inspect_dat(
            targets["dat"],
            otfi,
            expected_metadata_reader=int(source_report["profile"]["metadata_reader"]),
            sprite_count=int(pending_spr["sprite_count"]),
        )
        pending_otb = inspect_otb(targets["otb"])
        if pending_otb["malformed_attributes"]:
            raise FormatError("OTB preparado possui atributos malformados")
    except BaseException:
        _remove_if_exists(list(targets.values()))
        raise

    expected_sprite_count = old_sprite_count + len(blocks)
    if int(pending_spr["sprite_count"]) != expected_sprite_count:
        abort_pending("count SPR preparado diverge do lote")
    if int(pending_dat["appearance"]["max_referenced_sprite_id"]) > expected_sprite_count:
        abort_pending("DAT preparado referencia Sprite ID fora do novo SPR")

    source_spr_table_end = int(source_report["spr"]["table_end"])
    staged_spr_table_end = int(pending_spr["table_end"])
    old_sprite_body_size = paths["spr"].stat().st_size - source_spr_table_end
    source_sprite_body_hash = _sha256_segment(paths["spr"], source_spr_table_end)
    staged_old_sprite_body_hash = _sha256_segment(
        targets["spr"], staged_spr_table_end, old_sprite_body_size
    )
    if source_sprite_body_hash != staged_old_sprite_body_hash:
        abort_pending("payload dos sprites antigos mudou durante a importação")

    staged_data = targets["dat"].read_bytes()
    source_data = paths["dat"].read_bytes()
    source_spans = scan_dat_record_spans(source_data, otfi, str(paths["dat"]))
    if source_data[:12] != staged_data[:12]:
        abort_pending("header DAT foi alterado durante a importação")
    staged_items = {
        span.thing_id: span
        for span in scan_dat_record_spans(staged_data, otfi, str(targets["dat"]))
        if span.category == "items"
    }
    staged_spans = scan_dat_record_spans(staged_data, otfi, str(targets["dat"]))
    if len(source_spans) != len(staged_spans):
        abort_pending("quantidade de registros DAT mudou durante a importação")
    for source_span, staged_span in zip(source_spans, staged_spans):
        identity = (source_span.category, source_span.thing_id)
        if identity != (staged_span.category, staged_span.thing_id):
            abort_pending("ordem de registros DAT mudou durante a importação")
        source_prefix = source_data[source_span.start : source_span.properties_end]
        staged_prefix = staged_data[staged_span.start : staged_span.properties_end]
        if source_prefix != staged_prefix:
            abort_pending(f"propriedades DAT mudaram em {identity}")
        if source_span.category != "items" or source_span.thing_id not in appearances:
            if source_data[source_span.start : source_span.end] != staged_data[staged_span.start : staged_span.end]:
                abort_pending(f"registro DAT não alvo mudou em {identity}")
    variable_timing_ids = {item.client_id for item in prepared if item.frame_durations_ms}
    staged_timings = read_dat_animation_timings(
        staged_data, otfi, "items", variable_timing_ids, str(targets["dat"])
    ) if variable_timing_ids else {}
    for item in prepared:
        staged_span = staged_items[item.client_id]
        appearance = staged_span.appearances[0]
        if appearance.sprite_ids != item.sprite_ids:
            abort_pending(f"Sprite IDs DAT divergentes no Client ID {item.client_id}")
        if item.frame_durations_ms:
            timing = staged_timings[item.client_id]
            if timing.durations != tuple((duration, duration) for duration in item.frame_durations_ms):
                abort_pending(f"duração dos passos divergente no Client ID {item.client_id}")
            if timing.loop_count != 0 or timing.start_frame != 0 or timing.animation_async != item.animation_async:
                abort_pending(f"configuração da animação divergente no Client ID {item.client_id}")
        if item.layout_preserved:
            original = source_items[item.client_id]
            id_bytes = len(item.sprite_ids) * (4 if otfi.extended else 2)
            before = source_data[original.properties_end:original.end - id_bytes]
            after = staged_data[staged_span.properties_end:staged_span.end - id_bytes]
            if before != after:
                abort_pending(f"Metadados visuais DAT mudaram no Client ID {item.client_id}")

    written_blocks = read_spr_blocks(targets["spr"], set(expected_tiles), otfi)
    for sprite_id, expected_tile in expected_tiles.items():
        decoded = decode_sprite_rgba(
            written_blocks[sprite_id], transparency=otfi.transparency
        )
        if decoded != expected_tile:
            abort_pending(f"pixels divergentes após reabrir Sprite ID {sprite_id}")
    staged_hashes = _otb_sprite_hashes(targets["otb"])
    for client_id, expected in hashes.items():
        values = staged_hashes.get(client_id, [])
        if not values or any(value != expected for value in values):
            abort_pending(f"SpriteHash divergente no OTB para Client ID {client_id}")

    source_hashes_precommit = {
        name: sha256_file(path) for name, path in protected_sources.items()
    }
    if source_hashes_before != source_hashes_precommit:
        abort_pending("um arquivo de origem mudou durante a importação")

    untouched_before = {
        name: sha256_file(path) for name, path in protected_untouched.items()
    }
    replacements = {
        paths["dat"]: targets["dat"],
        paths["spr"]: targets["spr"],
        paths["otb"]: targets["otb"],
    }
    final_report = _commit_transaction(root, replacements, deep_spr=deep_spr)
    untouched_after = {
        name: sha256_file(path) for name, path in protected_untouched.items()
    }
    if untouched_before != untouched_after:
        raise FormatError(
            "arquivo fora do lote mudou após o commit; restaure pela versão criada"
        )
    output_hashes = {
        name: sha256_file(paths[name]) for name in ("dat", "spr", "otb")
    }

    return {
        "root": str(root),
        "manifest": str(manifest_path),
        "profile": source_report["profile"]["key"],
        "version_backup": backup,
        "sprite_hash_gate": hash_gate,
        "item_count": len(prepared),
        "new_sprite_count": len(blocks),
        "sprite_id_range": [old_sprite_count + 1, expected_sprite_count],
        "items": [asdict(item) for item in prepared],
        "otb_nodes_updated": otb_updates,
        "transaction_committed": True,
        "output_hashes": output_hashes,
        "dat_non_targets_preserved": True,
        "old_sprite_payload_preserved": True,
        "new_sprite_pixels_verified": True,
        "layout_preserved_client_ids": [item.client_id for item in prepared if item.layout_preserved],
        "untouched_files_preserved": True,
        "map_byte_equal": untouched_before["otbm"] == untouched_after["otbm"],
        "final_validation_passed": final_report["passed"],
        "warnings": final_report["warnings"],
        "errors": [],
        "passed": True,
    }


def import_items(
    root: Path,
    manifest_path: Path,
    *,
    deep_spr: bool = False,
) -> dict[str, object]:
    root = root.resolve()
    try:
        return _import_items_impl(root, manifest_path, deep_spr=deep_spr)
    except BaseException:
        asset_root = root / "assets"
        if asset_root.is_dir():
            _remove_if_exists(
                [
                    path
                    for path in asset_root.rglob(".*.nwoassets.pending")
                    if path.is_file()
                ]
            )
        raise
