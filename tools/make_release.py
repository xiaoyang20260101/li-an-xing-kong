#!/usr/bin/env python3
"""Split a PC client file into GitHub-Release-safe parts and build latest.json.

Example:
  python tools/make_release.py --input LiAnXingKong-0.1.0.zip --version 0.1.0 --repo YOUR_GITHUB_NAME/YOUR_REPO --out release-out

GitHub Releases require each asset to be under 2 GiB. The default part size is
1.9 GiB to stay safely below the limit.
"""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_PART_SIZE = int(1.9 * 1024 * 1024 * 1024)
CHUNK = 1024 * 1024


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(CHUNK), b""):
            h.update(block)
    return h.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Installer or zip file to publish")
    parser.add_argument("--version", required=True, help="Version, for example 0.1.0")
    parser.add_argument("--repo", required=True, help="GitHub repo, for example YOUR_GITHUB_NAME/YOUR_REPO")
    parser.add_argument("--out", default="release-out", help="Output folder")
    parser.add_argument("--part-size", type=int, default=DEFAULT_PART_SIZE, help="Part size in bytes")
    args = parser.parse_args()

    src = Path(args.input)
    if not src.is_file():
        raise SystemExit(f"Input file not found: {src}")
    if args.part_size >= 2 * 1024 * 1024 * 1024:
        raise SystemExit("Part size must stay under 2 GiB for GitHub Releases.")

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    whole_sha = sha256_file(src)
    whole_size = src.stat().st_size
    tag = f"v{args.version}"
    parts = []

    with src.open("rb") as f:
        index = 1
        while True:
            part_name = f"{src.name}.part{index:03d}"
            part_path = out / part_name
            written = 0
            h = hashlib.sha256()
            with part_path.open("wb") as pf:
                while written < args.part_size:
                    block = f.read(min(CHUNK, args.part_size - written))
                    if not block:
                        break
                    pf.write(block)
                    h.update(block)
                    written += len(block)
            if written == 0:
                part_path.unlink(missing_ok=True)
                break
            parts.append({
                "name": part_name,
                "url": f"https://github.com/{args.repo}/releases/download/{tag}/{part_name}",
                "sizeBytes": written,
                "sha256": h.hexdigest(),
            })
            index += 1

    manifest = {
        "game": "LiAnXingKong",
        "channel": "pc-free-github",
        "version": args.version,
        "releasedAt": datetime.now(timezone.utc).isoformat(),
        "releasePage": f"https://github.com/{args.repo}/releases/tag/{tag}",
        "file": {"name": src.name, "sizeBytes": whole_size, "sha256": whole_sha},
        "parts": parts,
        "notes": "Download all parts, verify SHA-256, then join them in order.",
    }
    (out / "latest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    sums = [f"{whole_sha}  {src.name}"] + [f"{p['sha256']}  {p['name']}" for p in parts]
    (out / "SHA256SUMS.txt").write_text("\n".join(sums) + "\n", encoding="utf-8")
    print(f"Created {len(parts)} part(s) in {out}")
    print("Upload these files to the GitHub Release:")
    for p in parts:
        print("-", p["name"])
    print("- latest.json")
    print("- SHA256SUMS.txt")


if __name__ == "__main__":
    main()
