"""Verify every indexed file by relative path and SHA-256 digest."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

def verify(root, manifest):
    root = root.resolve()
    for entry in manifest:
        path = (root / entry["path"]).resolve()
        if not path.is_relative_to(root):
            raise ValueError("Path outside the repository")
        actual = sha256(path.read_bytes()).hexdigest()
        if actual != entry["sha256"]:
            raise ValueError(f"Changed file: {entry['path']}")
        print(f"OK {entry['skill']}: {entry['path']}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    verify(args.root, json.loads(args.manifest.read_text(encoding="utf-8")))
