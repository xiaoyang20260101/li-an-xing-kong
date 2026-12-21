#!/usr/bin/env python3
"""Download GitHub Release parts from latest.json, verify them, and join them.

Example:
  python tools/download_and_join.py --manifest https://raw.githubusercontent.com/YOUR_GITHUB_NAME/YOUR_REPO/main/downloads/latest.json --out downloads

This is a test downloader. The public launcher can reuse the same manifest format.
"""
import argparse
import hashlib
import json
import urllib.request
from pathlib import Path

CHUNK = 1024 * 1024


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(CHUNK), b""):
            h.update(block)
    return h.hexdigest()


def download(url: str, dest: Path, expected_size: int) -> None:
    existing = dest.stat().st_size if dest.exists() else 0
    if existing == expected_size and expected_size > 0:
        return
    headers = {}
    mode = "wb"
    if existing and existing < expected_size:
        headers["Range"] = f"bytes={existing}-"
        mode = "ab"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req) as resp, dest.open(mode) as f:
        while True:
            block = resp.read(CHUNK)
            if not block:
                break
            f.write(block)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", required=True, help="latest.json URL or local path")
    parser.add_argument("--out", default="downloads", help="Download folder")
    args = parser.parse_args()

    if args.manifest.startswith("http://") or args.manifest.startswith("https://"):
        with urllib.request.urlopen(args.manifest) as resp:
            manifest = json.loads(resp.read().decode("utf-8"))
    else:
        manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    part_paths = []
    for part in manifest["parts"]:
        dest = out / part["name"]
        print(f"Downloading {part['name']}...")
        download(part["url"], dest, int(part["sizeBytes"]))
        digest = sha256_file(dest)
        if digest != part["sha256"]:
            raise SystemExit(f"SHA-256 mismatch: {part['name']}")
        part_paths.append(dest)

    joined = out / manifest["file"]["name"]
    print(f"Joining into {joined}...")
    with joined.open("wb") as out_f:
        for p in part_paths:
            with p.open("rb") as pf:
                for block in iter(lambda: pf.read(CHUNK), b""):
                    out_f.write(block)
    if sha256_file(joined) != manifest["file"]["sha256"]:
        raise SystemExit("Whole-file SHA-256 mismatch after joining.")
    print(f"Done: {joined}")


if __name__ == "__main__":
    main()
