#!/usr/bin/env python3
"""Build a package-level latest.json for GitHub Releases updates.

Example:
  python tools/make_packages.py --input-dir packages --version 0.1.1 --repo YOUR_GITHUB_NAME/YOUR_REPO --out release-out

Each input file should be a package zip, for example base.zip or map_forest_valley.zip.
Packages larger than 1.9 GiB are split into .part001, .part002, ... files so every
GitHub Release asset stays under the 2 GiB limit.
"""
import argparse
import hashlib
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

DEFAULT_PART_SIZE = int(1.9 * 1024 * 1024 * 1024)
CHUNK = 1024 * 1024


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(CHUNK), b""):
            h.update(block)
    return h.hexdigest()


def part_url(base_url: str | None, repo: str, version: str, part_name: str) -> str:
    quoted = quote(part_name)
    if base_url:
        return base_url.rstrip("/") + "/" + quoted
    return f"https://github.com/{repo}/releases/download/v{version}/{quoted}"


def write_parts(src: Path, out: Path, part_size: int) -> list[dict]:
    size = src.stat().st_size
    if size <= part_size:
        dest = out / src.name
        shutil.copyfile(src, dest)
        return [{"name": src.name, "sizeBytes": size, "sha256": sha256_file(dest)}]

    parts: list[dict] = []
    with src.open("rb") as f:
        index = 1
        while True:
            part_name = f"{src.name}.part{index:03d}"
            part_path = out / part_name
            written = 0
            h = hashlib.sha256()
            with part_path.open("wb") as pf:
                while written < part_size:
                    block = f.read(min(CHUNK, part_size - written))
                    if not block:
                        break
                    pf.write(block)
                    h.update(block)
                    written += len(block)
            if written == 0:
                part_path.unlink(missing_ok=True)
                break
            parts.append({"name": part_name, "sizeBytes": written, "sha256": h.hexdigest()})
            index += 1
    return parts


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", required=True, help="Folder containing package .zip files")
    parser.add_argument("--version", required=True, help="Version, for example 0.1.1")
    parser.add_argument("--repo", required=True, help="GitHub repo, for example YOUR_GITHUB_NAME/YOUR_REPO")
    parser.add_argument("--out", default="release-out", help="Output folder for parts and latest.json")
    parser.add_argument("--base-url", default=None, help="Override download base URL, useful for local file:// tests")
    parser.add_argument("--part-size", type=int, default=DEFAULT_PART_SIZE, help="Part size in bytes; must stay under 2 GiB")
    args = parser.parse_args()

    if args.part_size >= 2 * 1024 * 1024 * 1024:
        raise SystemExit("Part size must stay under 2 GiB for GitHub Releases.")

    input_dir = Path(args.input_dir)
    package_files = sorted(input_dir.glob("*.zip"))
    if not package_files:
        raise SystemExit(f"No .zip package files found in {input_dir}")

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    packages = []
    sums: list[str] = []
    for src in package_files:
        package_sha = sha256_file(src)
        package_size = src.stat().st_size
        raw_parts = write_parts(src, out, args.part_size)
        parts = []
        for part in raw_parts:
            parts.append({
                "name": part["name"],
                "url": part_url(args.base_url, args.repo, args.version, part["name"]),
                "sizeBytes": part["sizeBytes"],
                "sha256": part["sha256"],
            })
            sums.append(f"{part['sha256']}  {part['name']}")
        packages.append({
            "name": src.stem,
            "file": src.name,
            "sizeBytes": package_size,
            "sha256": package_sha,
            "parts": parts,
        })
        sums.append(f"{package_sha}  {src.name}")
        print(f"Package {src.name}: {package_size} bytes, {len(parts)} part(s)")

    manifest = {
        "game": "LiAnXingKong",
        "channel": "pc-free-github-packages",
        "version": args.version,
        "releasedAt": datetime.now(timezone.utc).isoformat(),
        "releasePage": f"https://github.com/{args.repo}/releases/tag/v{args.version}",
        "packages": packages,
        "notes": "Download only packages whose sha256 differs from installed.json. Verify every part and package before extracting.",
    }
    (out / "latest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    (out / "SHA256SUMS.txt").write_text("\n".join(sums) + "\n", encoding="utf-8")
    print(f"Wrote {out / 'latest.json'} with {len(packages)} package(s).")
    print("Upload the part files and latest.json to the GitHub Release.")


if __name__ == "__main__":
    main()
