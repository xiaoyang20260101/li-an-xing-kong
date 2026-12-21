#!/usr/bin/env python3
"""Update a local game folder from a package-level latest.json.

Example:
  python tools/update_client.py --manifest https://raw.githubusercontent.com/YOUR_GITHUB_NAME/YOUR_REPO/main/downloads/latest.json --game-dir "C:/Games/LiAnXingKong"

The updater keeps installed.json in the game folder. Packages whose SHA-256 already
matches installed.json are skipped, so small updates do not redownload the whole game.
"""
import argparse
import hashlib
import json
import shutil
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlparse
from urllib.request import url2pathname

CHUNK = 1024 * 1024


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(CHUNK), b""):
            h.update(block)
    return h.hexdigest()


def read_manifest(source: str) -> dict:
    parsed = urlparse(source)
    if parsed.scheme in {"http", "https", "file"}:
        with urllib.request.urlopen(source) as resp:
            return json.loads(resp.read().decode("utf-8"))
    return json.loads(Path(source).read_text(encoding="utf-8"))


def load_state(game_dir: Path) -> dict:
    state_path = game_dir / "installed.json"
    if state_path.is_file():
        return json.loads(state_path.read_text(encoding="utf-8"))
    return {"version": None, "packages": {}}


def save_state(game_dir: Path, state: dict) -> None:
    game_dir.mkdir(parents=True, exist_ok=True)
    (game_dir / "installed.json").write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")


def file_url_to_path(url: str) -> Path:
    parsed = urlparse(url)
    return Path(url2pathname(unquote(parsed.path)))


def download_part(url: str, dest: Path, expected_size: int) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    existing = dest.stat().st_size if dest.exists() else 0
    if existing == expected_size and expected_size > 0:
        return
    if existing > expected_size:
        dest.unlink()
        existing = 0

    parsed = urlparse(url)
    if parsed.scheme == "file":
        src = file_url_to_path(url)
        with src.open("rb") as sf, dest.open("ab" if existing else "wb") as df:
            sf.seek(existing)
            shutil.copyfileobj(sf, df, length=CHUNK)
        return

    headers = {}
    mode = "wb"
    if existing and existing < expected_size:
        headers["Range"] = f"bytes={existing}-"
        mode = "ab"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req) as resp:
        status = getattr(resp, "status", 200)
        if existing and status == 200:
            # Server ignored the Range request; restart this part to avoid corruption.
            mode = "wb"
        with dest.open(mode) as f:
            shutil.copyfileobj(resp, f, length=CHUNK)


def ensure_part(url: str, dest: Path, expected_size: int, expected_sha: str) -> None:
    for attempt in range(2):
        download_part(url, dest, expected_size)
        actual_size = dest.stat().st_size if dest.exists() else 0
        actual_sha = sha256_file(dest) if dest.exists() else ""
        if actual_size == expected_size and actual_sha == expected_sha:
            return
        print(f"VERIFY FAILED {dest.name}: size {actual_size}/{expected_size}, sha256 mismatch; retrying")
        dest.unlink(missing_ok=True)
        if attempt == 1:
            raise SystemExit(f"SHA-256 verification failed for {dest.name}")


def join_parts(part_paths: list[Path], package_path: Path) -> Path:
    if len(part_paths) == 1 and part_paths[0].name == package_path.name:
        return part_paths[0]
    package_path.parent.mkdir(parents=True, exist_ok=True)
    with package_path.open("wb") as out:
        for part in part_paths:
            with part.open("rb") as pf:
                shutil.copyfileobj(pf, out, length=CHUNK)
    return package_path


def safe_extract(zip_path: Path, game_dir: Path) -> None:
    game_root = game_dir.resolve()
    with zipfile.ZipFile(zip_path) as zf:
        for member in zf.infolist():
            target = (game_root / member.filename).resolve()
            if target != game_root and game_root not in target.parents:
                raise SystemExit(f"Unsafe zip entry blocked: {member.filename}")
            if member.is_dir():
                target.mkdir(parents=True, exist_ok=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                with zf.open(member) as src, target.open("wb") as dst:
                    shutil.copyfileobj(src, dst, length=CHUNK)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--manifest", required=True, help="latest.json URL, file:// URL, or local path")
    parser.add_argument("--game-dir", required=True, help="Game installation folder")
    parser.add_argument("--download-dir", default=None, help="Download cache folder; default is <game-dir>/.downloads")
    args = parser.parse_args()

    manifest = read_manifest(args.manifest)
    game_dir = Path(args.game_dir)
    game_dir.mkdir(parents=True, exist_ok=True)
    download_root = Path(args.download_dir) if args.download_dir else game_dir / ".downloads"
    version_dir = download_root / str(manifest.get("version", "unknown"))
    version_dir.mkdir(parents=True, exist_ok=True)

    state = load_state(game_dir)
    installed = state.setdefault("packages", {})
    updated: list[str] = []
    skipped: list[str] = []

    for package in manifest.get("packages", []):
        name = package["name"]
        expected_sha = package["sha256"]
        if installed.get(name, {}).get("sha256") == expected_sha:
            print(f"SKIP {name}: already installed")
            skipped.append(name)
            continue

        print(f"UPDATE {name}: downloading {len(package.get('parts', []))} part(s)")
        part_paths: list[Path] = []
        for part in package.get("parts", []):
            dest = version_dir / part["name"]
            ensure_part(part["url"], dest, int(part["sizeBytes"]), part["sha256"])
            print(f"VERIFY OK {part['name']}")
            part_paths.append(dest)

        package_path = join_parts(part_paths, version_dir / package["file"])
        actual_size = package_path.stat().st_size
        actual_sha = sha256_file(package_path)
        if actual_size != int(package["sizeBytes"]) or actual_sha != expected_sha:
            raise SystemExit(f"Package verification failed: {package['file']}")
        print(f"VERIFY OK {package['file']}")

        safe_extract(package_path, game_dir)
        print(f"EXTRACT OK {name}")
        installed[name] = {
            "file": package["file"],
            "sizeBytes": int(package["sizeBytes"]),
            "sha256": expected_sha,
            "installedAt": datetime.now(timezone.utc).isoformat(),
        }
        state["version"] = manifest.get("version")
        save_state(game_dir, state)
        updated.append(name)

    state["version"] = manifest.get("version")
    save_state(game_dir, state)
    print(f"DONE version={manifest.get('version')} updated={updated} skipped={skipped}")


if __name__ == "__main__":
    main()
