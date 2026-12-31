"""Run with: python3 -m unittest"""
import io
import json
import unittest
import zipfile

import verify


def build_pack(files: dict[str, bytes]) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as pack:
        for name, content in files.items():
            pack.writestr(name, content)
    return buffer.getvalue()


class VerifyTest(unittest.TestCase):
    def test_lists_added_removed_and_changed_files(self) -> None:
        official = build_pack({"same": b"1", "changed": b"1", "removed": b"1"})
        converted = build_pack({"same": b"1", "changed": b"2", "added": b"1"})
        self.assertEqual(verify.find_differences(official, converted), ["added", "changed", "removed"])

    def test_identical_packs_have_no_differences(self) -> None:
        pack = build_pack({"same": b"1"})
        self.assertEqual(verify.find_differences(pack, pack), [])

    def test_published_pack_is_complete(self) -> None:
        files = verify.read_entries(verify.CONVERTED_PACK.read_bytes())
        self.assertIn("LICENSE", files)
        self.assertEqual(json.loads(files["pack.mcmeta"])["pack"]["max_format"], [999, 0])


if __name__ == "__main__":
    unittest.main()
