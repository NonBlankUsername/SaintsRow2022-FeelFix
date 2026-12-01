#!/usr/bin/env python3
"""Apply config/feel.json multipliers to extracted text tables.

Reads a folder of files you extracted yourself. Writes a mod_data-style
folder. Does not download or embed game data.

Usage:
  python tools/apply_feel.py --input ./vanilla --output ./mod_data
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config" / "feel.json"

TAG_RE_TEMPLATE = r"(<{tag}>)([^<]+)(</{tag}>)"


def load_config(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def matches(name: str, needles: list[str]) -> bool:
    lowered = name.lower()
    return any(needle.lower() in lowered for needle in needles)


def scale_tag(text: str, tag: str, multiplier: float) -> tuple[str, int]:
    pattern = re.compile(TAG_RE_TEMPLATE.format(tag=re.escape(tag)))
    count = 0

    def replacer(match: re.Match[str]) -> str:
        nonlocal count
        raw = match.group(2).strip()
        try:
            value = float(raw)
        except ValueError:
            return match.group(0)
        count += 1
        scaled = value * multiplier
        if raw.isdigit() or (raw.startswith("-") and raw[1:].isdigit()):
            rendered = str(int(round(scaled)))
        else:
            rendered = f"{scaled:.4f}".rstrip("0").rstrip(".")
        return f"{match.group(1)}{rendered}{match.group(3)}"

    return pattern.sub(replacer, text), count


def rules_for(name: str, config: dict) -> dict[str, float]:
    tags: dict[str, float] = {}
    for section in config.values():
        if not isinstance(section, dict):
            continue
        needles = section.get("file_name_contains")
        section_tags = section.get("tags")
        if not needles or not isinstance(section_tags, dict):
            continue
        if matches(name, needles):
            for tag, multiplier in section_tags.items():
                tags[tag] = float(multiplier)
    return tags


def apply_tree(source: Path, dest: Path, config: dict) -> list[str]:
    notes: list[str] = []
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)

    files = [path for path in source.rglob("*") if path.is_file()]
    if not files:
        raise SystemExit(f"No files under {source}")

    for path in files:
        relative = path.relative_to(source)
        target = dest / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        rules = rules_for(path.name, config)
        if not rules:
            shutil.copy2(path, target)
            notes.append(f"copied {relative}")
            continue

        original = path.read_text(encoding="utf-8", errors="replace")
        updated = original
        total = 0
        for tag, multiplier in rules.items():
            updated, hits = scale_tag(updated, tag, multiplier)
            total += hits
        target.write_text(updated, encoding="utf-8")
        notes.append(f"patched {relative}: {total} values")
    return notes


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="Extracted vanilla folder")
    parser.add_argument("--output", required=True, type=Path, help="Folder to drop into sr5/mod_data")
    parser.add_argument("--config", type=Path, default=CONFIG_PATH)
    args = parser.parse_args()

    if not args.input.is_dir():
        raise SystemExit(f"Input folder not found: {args.input}")

    config = load_config(args.config)
    notes = apply_tree(args.input, args.output, config)
    print(f"Wrote {args.output}")
    for line in notes:
        print(line)


if __name__ == "__main__":
    try:
        main()
    except BrokenPipeError:
        sys.exit(0)
