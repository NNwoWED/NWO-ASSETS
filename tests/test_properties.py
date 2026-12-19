from __future__ import annotations

from pathlib import Path
import struct
import tempfile
import unittest

from nwoassets.importer import _parse_otb_attributes
from nwoassets.otb import OtbNode, parse_otb_tree
from nwoassets.otfi import OtfiConfig
from nwoassets.properties import read_otb_items, write_otb_item_flags
from nwoassets.roundtrip import (
    dat_item_flags,
    write_dat_item_flags,
    write_otb_document,
)


OTFI = OtfiConfig(
    extended=True, transparency=True, frame_durations=True, frame_groups=True,
    metadata_file="Tibia.dat", sprites_file="Tibia.spr", sprite_size=32,
    sprite_data_size=4096,
)


def _appearance() -> bytes:
    return b"\x01\x01\x01\x01\x01\x01\x01\x00\x00\x00\x00"


class DatPropertyTests(unittest.TestCase):
    def test_edits_only_boolean_flags_and_preserves_payload_and_appearance(self) -> None:
        item = b"\x00\x96\x00\x02\x0D\xFF" + _appearance()
        plain = b"\xFF" + _appearance()
        outfit = b"\xFF\x01\x00" + _appearance()
        original = struct.pack("<IHHHH", 1, 100, 1, 1, 1) + item + outfit + plain + plain
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "source.dat"
            output = root / "output.dat"
            source.write_bytes(original)
            changes = write_dat_item_flags(source, output, OTFI, {100: ({0x0C}, {0x0D})})
            flags = dat_item_flags(output.read_bytes(), OTFI, str(output))
            rewritten = output.read_bytes()
        self.assertEqual(changes[100]["before"], (0x00, 0x02, 0x0D))
        self.assertEqual(flags[100], (0x00, 0x02, 0x0C))
        self.assertIn(b"\x00\x96\x00", rewritten)
        self.assertTrue(rewritten.endswith(outfit + plain + plain))

    def test_removes_known_payload_property_without_touching_appearance(self) -> None:
        appearance = _appearance()
        item = b"\x04\x1C\x34\x12\xFF" + appearance
        plain = b"\xFF" + appearance
        outfit = b"\xFF\x01\x00" + appearance
        original = struct.pack("<IHHHH", 1, 100, 1, 1, 1) + item + outfit + plain + plain
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "source.dat"
            output = root / "output.dat"
            source.write_bytes(original)
            changes = write_dat_item_flags(source, output, OTFI, {100: (set(), {0x1C})})
            flags = dat_item_flags(output.read_bytes(), OTFI, str(output))
            rewritten = output.read_bytes()
        self.assertEqual(changes[100]["before"], (0x04, 0x1C))
        self.assertEqual(flags[100], (0x04,))
        self.assertNotIn(b"\x1C\x34\x12", rewritten)
        self.assertTrue(rewritten.endswith(appearance + outfit + plain + plain))


class OtbPropertyTests(unittest.TestCase):
    def test_on_top_order_keeps_collision_and_sprite_hash(self) -> None:
        def attribute(kind: int, payload: bytes) -> bytes:
            return struct.pack("<BH", kind, len(payload)) + payload

        item_data = (
            struct.pack("<BI", 0, 0x2001)
            + attribute(0x10, struct.pack("<H", 28019))
            + attribute(0x11, struct.pack("<H", 27134))
            + attribute(0x20, bytes(range(16)))
            + attribute(0x2B, b"\x02")
        )
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "source.otb"
            output = Path(directory) / "output.otb"
            write_otb_document(0, OtbNode(b"root", [OtbNode(item_data, [])]), source)
            changes = write_otb_item_flags(
                source, output, {28019: (0, 0)}, stack_order_changes={28019: (2, 3)},
            )
            _, rewritten = parse_otb_tree(output)
        self.assertEqual(rewritten.children[0].data, item_data[:-1] + b"\x03")
        self.assertEqual(changes[28019]["before_stack_order"], 2)
        self.assertEqual(changes[28019]["after_stack_order"], 3)

    def test_edits_server_node_flags_without_changing_mapping(self) -> None:
        attributes = (
            b"\x10\x02\x00" + struct.pack("<H", 22019)
            + b"\x11\x02\x00" + struct.pack("<H", 21134)
        )
        root_node = OtbNode(b"root", [OtbNode(b"\0" + struct.pack("<I", 0x2002) + attributes, [])])
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "source.otb"
            output = root / "output.otb"
            write_otb_document(0, root_node, source)
            changes = write_otb_item_flags(source, output, {22019: (1, 0)})
            items = read_otb_items(output)
        self.assertEqual(changes[22019], {"before": 0x2002, "after": 0x2003})
        self.assertEqual(items[22019]["client_id"], 21134)
        self.assertEqual(items[22019]["flags"], 0x2003)

    def test_ground_conversion_preserves_animation_mapping_and_sprite_hash(self) -> None:
        def attribute(kind: int, payload: bytes) -> bytes:
            return struct.pack("<BH", kind, len(payload)) + payload

        reference = OtbNode(
            struct.pack("<BI", 0, 0x2000)
            + attribute(0x10, struct.pack("<H", 1794))
            + attribute(0x11, struct.pack("<H", 2572))
            + attribute(0x2B, b"\x01"),
            [],
        )
        sprite_hash = bytes(range(16))
        plate = OtbNode(
            struct.pack("<BI", 1, 0x03000000)
            + attribute(0x10, struct.pack("<H", 27915))
            + attribute(0x11, struct.pack("<H", 27030))
            + attribute(0x20, sprite_hash)
            + attribute(0x21, b"\x79\0")
            + attribute(0x14, b"\x64\0"),
            [],
        )
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "source.otb"
            output = Path(directory) / "output.otb"
            write_otb_document(0, OtbNode(b"root", [reference, plate]), source)
            changes = write_otb_item_flags(
                source, output, {27915: (0x2000, 0x02000000)},
                overlay_references={27915: 1794},
            )
            items = read_otb_items(output)
            _, rewritten = parse_otb_tree(output)
        self.assertEqual(changes[27915]["after_group"], 0)
        self.assertEqual(items[27915], {"group": 0, "flags": 0x01002000, "client_id": 27030})
        self.assertEqual(rewritten.children[0].data, reference.data)
        _, attributes = _parse_otb_attributes(rewritten.children[1], "plate")
        self.assertEqual(dict(attributes)[0x20], sprite_hash)
        self.assertEqual(dict(attributes)[0x2B], b"\x01")
        self.assertNotIn(0x14, dict(attributes))
        self.assertNotIn(0x21, dict(attributes))


if __name__ == "__main__":
    unittest.main()
