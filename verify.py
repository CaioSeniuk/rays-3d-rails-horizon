#!/usr/bin/env python3
"""Compares the converted pack here with its author's official download. Changes nothing.

Example: python3 verify.py
"""
import hashlib
import io
import sys
import urllib.request
import zipfile
from pathlib import Path

CONVERTED_PACK = Path(__file__).resolve().parent / "RAYs_3D_Rails_v3.8-horizon.zip"
OFFICIAL_URL = "https://cdn.modrinth.com/data/jKa9Ievs/versions/1kzNAKfd/RAYs_3D_Rails_v3.8.zip"
OFFICIAL_SHA512 = (
    "4a0df5bba28132104438cb828027cadc213393f6e48a17a5687806c15f1539b0"
    "a5339e1d645f4fae63883b57369260dd244b84b91a1e0b075dee732d20ba27cd"
)
# The only file the conversion had to change.
EXPECTED_DIFFERENCES = ["pack.mcmeta"]


def read_entries(pack: bytes) -> dict[str, bytes]:
    """Maps each file in a pack to its content. Example: read_entries(CONVERTED_PACK.read_bytes())"""
    with zipfile.ZipFile(io.BytesIO(pack)) as archive:
        return {entry.filename: archive.read(entry) for entry in archive.infolist() if not entry.is_dir()}


def find_differences(official: bytes, converted: bytes) -> list[str]:
    """Lists files added, removed or changed. Example: find_differences(official, converted)  # ["pack.mcmeta"]"""
    before, after = read_entries(official), read_entries(converted)
    return sorted(name for name in before.keys() | after.keys() if before.get(name) != after.get(name))


def main() -> int:
    """Prints the differences; fails if there is an unexpected one. Example: sys.exit(main())"""
    request = urllib.request.Request(OFFICIAL_URL, headers={"User-Agent": "rays-3d-rails-horizon"})
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            official = response.read()
    except OSError as error:
        print(f"Error: could not download {OFFICIAL_URL}: {error}", file=sys.stderr)
        return 1
    found = hashlib.sha512(official).hexdigest()
    if found != OFFICIAL_SHA512:
        print(f"Error: official file has SHA-512 {found}, expected {OFFICIAL_SHA512}", file=sys.stderr)
        return 1
    differences = find_differences(official, CONVERTED_PACK.read_bytes())
    print(f"Files that differ from the official pack: {differences}")
    return int(differences != EXPECTED_DIFFERENCES)


if __name__ == "__main__":
    sys.exit(main())
