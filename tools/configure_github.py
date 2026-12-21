#!/usr/bin/env python3
"""Apply a GitHub username/repo to the LiAnXingKong free-site package.

Example:
  python tools/configure_github.py --username lianxingkong-studio --repo li-an-xing-kong

This only edits local site files. It does not log in to GitHub, create a repo,
or upload anything.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
USERNAME_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$")
REPO_RE = re.compile(r"^[A-Za-z0-9_.-]{1,100}$")


def replace_in_file(path: Path, replacements: list[tuple[str, str]]) -> bool:
    text = path.read_text(encoding="utf-8")
    new_text = text
    for old, new in replacements:
        new_text = new_text.replace(old, new)
    if new_text != text:
        path.write_text(new_text, encoding="utf-8")
        return True
    return False


def main() -> int:
    parser = argparse.ArgumentParser(description="Configure GitHub links for the free site package")
    parser.add_argument("--username", required=True, help="GitHub username, for example lianxingkong-studio")
    parser.add_argument("--repo", default="li-an-xing-kong", help="GitHub repository name")
    parser.add_argument("--itch", default="", help="Optional itch.io username for the mirror link")
    args = parser.parse_args()

    username = args.username.strip()
    repo = args.repo.strip()
    if not USERNAME_RE.match(username):
        print("Invalid GitHub username. Use letters, numbers, and hyphens; do not start or end with a hyphen.", file=sys.stderr)
        return 2
    if not REPO_RE.match(repo):
        print("Invalid repository name. Use letters, numbers, hyphen, underscore, or dot.", file=sys.stderr)
        return 2

    slug = f"{username}/{repo}"
    replacements = [
        ("YOUR_GITHUB_NAME/YOUR_REPO", slug),
        ("YOUR_GITHUB_NAME", username),
        ("YOUR_REPO", repo),
    ]
    if args.itch.strip():
        replacements.append(("YOUR_NAME.itch.io", f"{args.itch.strip()}.itch.io"))

    changed = []
    for rel in ["assets/app.js", "README_FREE.md", "CHECKLIST_FREE_SETUP.md", "UPDATE_GUIDE.md"]:
        path = ROOT / rel
        if path.exists() and replace_in_file(path, replacements):
            changed.append(rel)

    latest_path = ROOT / "downloads" / "latest.json"
    if latest_path.exists():
        data = json.loads(latest_path.read_text(encoding="utf-8"))
        text = json.dumps(data, ensure_ascii=False)
        for old, new in replacements:
            text = text.replace(old, new)
        latest_path.write_text(json.dumps(json.loads(text), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        changed.append("downloads/latest.json")

    print(f"Configured GitHub repo: https://github.com/{slug}")
    print("Changed files:")
    for rel in changed:
        print(f"- {rel}")
    print("Next: create the public GitHub repo, push this folder, then connect it to Cloudflare Pages.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
