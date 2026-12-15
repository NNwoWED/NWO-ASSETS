from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from .content import sha256_file
from .errors import FormatError
from .pipeline import inspect_client
from .versioning import _archive_rar, _run_rar, find_rar


CLIENT_FILES = ("Tibia.dat", "Tibia.spr")
ARCHIVE_NAME = "860.rar"
MANIFEST_NAME = "860.json"
GITHUB_FILE_LIMIT = 100 * 1024 * 1024


def fingerprint(path: Path) -> dict[str, str | int]:
    return {"bytes": path.stat().st_size, "sha256": sha256_file(path)}


def pack(root: Path, package_dir: Path) -> None:
    client_dir = root / "assets" / "860"
    sources = [client_dir / name for name in CLIENT_FILES]
    expected = {source.name: fingerprint(source) for source in sources}
    inspection = inspect_client(root, deep_spr=True)
    if not inspection["passed"]:
        raise FormatError(f"validação do client reprovada: {inspection['errors']}")

    rar = find_rar()
    package_dir.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".pack-860-", dir=package_dir) as temp_dir:
        archive = Path(temp_dir) / ARCHIVE_NAME
        _archive_rar(rar, client_dir, sources, archive)
        archive_info = fingerprint(archive)
        if archive_info["bytes"] > GITHUB_FILE_LIMIT:
            raise FormatError(f"{ARCHIVE_NAME} excede o limite de 100 MiB do GitHub")
        with TemporaryDirectory(dir=temp_dir) as extraction_dir:
            verify_extraction(rar, archive, Path(extraction_dir), expected)
        manifest = Path(temp_dir) / MANIFEST_NAME
        manifest.write_text(
            json.dumps({"archive": archive_info, "files": expected}, indent=2) + "\n",
            encoding="utf-8",
        )
        archive.replace(package_dir / ARCHIVE_NAME)
        manifest.replace(package_dir / MANIFEST_NAME)


def verify_extraction(
    rar: Path, archive: Path, dest: Path, expected: dict[str, object]
) -> None:
    listed = _run_rar(rar, ["lb", str(archive)]).decode("utf-8").splitlines()
    if sorted(listed) != sorted(CLIENT_FILES):
        raise FormatError(f"conteúdo inesperado em {archive.name}")
    _run_rar(rar, ["e", "-idq", "-o-", str(archive)], cwd=dest)
    for name in CLIENT_FILES:
        if fingerprint(dest / name) != expected[name]:
            raise FormatError(f"tamanho ou SHA-256 divergente para {name}")


def restore(root: Path, package_dir: Path) -> None:
    archive = package_dir / ARCHIVE_NAME
    manifest = json.loads((package_dir / MANIFEST_NAME).read_text(encoding="utf-8"))
    if not isinstance(manifest, dict) or fingerprint(archive) != manifest.get("archive"):
        raise FormatError(f"tamanho ou SHA-256 divergente para {ARCHIVE_NAME}")
    expected = manifest.get("files")
    if not isinstance(expected, dict) or set(expected) != set(CLIENT_FILES):
        raise FormatError(f"lista de arquivos inválida em {MANIFEST_NAME}")

    client_dir = root / "assets" / "860"
    missing = []
    for name in CLIENT_FILES:
        path = client_dir / name
        if path.is_symlink():
            raise FormatError(f"{path} é um link simbólico")
        if not path.exists():
            missing.append(path)
        elif fingerprint(path) != expected[name]:
            raise FormatError(f"{path} já existe com conteúdo diferente")
    if not missing:
        return

    rar = find_rar()
    with TemporaryDirectory(prefix=".restore-860-", dir=client_dir) as temp_dir:
        extracted = Path(temp_dir)
        verify_extraction(rar, archive, extracted, expected)
        installed = []
        try:
            for path in missing:
                os.link(extracted / path.name, path)
                installed.append(path)
        except OSError:
            for path in installed:
                if path.exists() and path.samefile(extracted / path.name):
                    path.unlink()
            raise


def main() -> None:
    parser = argparse.ArgumentParser(description="Gerencia o pacote Git de DAT/SPR")
    parser.add_argument("action", choices=("pack", "restore"))
    parser.add_argument("root", type=Path)
    parser.add_argument("--package-dir", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    package_dir = args.package_dir.resolve() if args.package_dir else root / "packages"
    try:
        if args.action == "pack":
            pack(root, package_dir)
            print(f"Pacote verificado em {package_dir / ARCHIVE_NAME}")
        else:
            restore(root, package_dir)
            print(f"DAT e SPR verificados em {root / 'assets' / '860'}")
    except (OSError, ValueError, FormatError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
