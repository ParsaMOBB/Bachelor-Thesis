#!/usr/bin/env python3
"""Mechanical bilingual sync check for thesis/ and thesis-en/.

Verifies that the Persian and English chapter sources still have the same
labels and the same counts of sections, figures, tables, and algorithms.
A lockfile records a content hash of each edition. CI compares that pair
with the previous lockfile: if only one edition's hash changed, the
change is rejected so a one-sided edit cannot land unnoticed.

The check is deliberately loose. It does not compare prose, only
structure and the recorded hash pair.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCKFILE = ROOT / "bilingual.lock"

CHAPTERS = [1, 2, 3, 4, 5]
FA_CHAPTERS = [ROOT / "thesis" / "tex" / f"chapter{n}.tex" for n in CHAPTERS]
EN_CHAPTERS = [ROOT / "thesis-en" / "tex" / f"chapter{n}.tex" for n in CHAPTERS]
FA_SNAPSHOTS = [ROOT / "thesis-en" / "source-fa" / f"chapter{n}.tex" for n in CHAPTERS]

FA_HASH_FILES = FA_CHAPTERS + [
    ROOT / "thesis" / "tex" / "words.tex",
    ROOT / "thesis" / "tex" / "MyReferences.bib",
    ROOT / "thesis" / "tex" / "enTitle.tex",
]
EN_HASH_FILES = EN_CHAPTERS + [
    ROOT / "thesis-en" / "tex" / "words.tex",
    ROOT / "thesis-en" / "tex" / "MyReferences.bib",
    ROOT / "thesis" / "tex" / "enTitle.tex",
]

HEADING_RE = re.compile(r"\\(chapter|section|subsection)\*?\{")
LABEL_RE = re.compile(r"\\label\{([^}]+)\}")
FIGURE_RE = re.compile(r"\\begin\{figure\}")
TABLE_RE = re.compile(r"\\begin\{table\}")
ALGORITHM_RE = re.compile(r"\\begin\{algorithm\}")
INCLUDEGRAPHICS_RE = re.compile(r"\\includegraphics")


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def file_hash(paths: list[Path]) -> str:
    digest = hashlib.sha256()
    for path in paths:
        rel = path.relative_to(ROOT).as_posix()
        digest.update(rel.encode("utf-8"))
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest()


def structure(path: Path) -> dict:
    text = _read(path)
    headings = HEADING_RE.findall(text)
    return {
        "headings": headings,
        "labels": LABEL_RE.findall(text),
        "figures": len(FIGURE_RE.findall(text)),
        "tables": len(TABLE_RE.findall(text)),
        "algorithms": len(ALGORITHM_RE.findall(text)),
        "includegraphics": len(INCLUDEGRAPHICS_RE.findall(text)),
    }


def compare_structure() -> list[str]:
    errors: list[str] = []
    for fa, en in zip(FA_CHAPTERS, EN_CHAPTERS):
        left, right = structure(fa), structure(en)
        name = fa.name
        if left["headings"] != right["headings"]:
            errors.append(
                f"{name}: heading sequence differs "
                f"(fa={left['headings']}, en={right['headings']})"
            )
        if left["labels"] != right["labels"]:
            errors.append(
                f"{name}: label sequence differs "
                f"(fa={left['labels']}, en={right['labels']})"
            )
        for key in ("figures", "tables", "algorithms", "includegraphics"):
            if left[key] != right[key]:
                errors.append(
                    f"{name}: {key} count differs (fa={left[key]}, en={right[key]})"
                )
    return errors


def compare_snapshots() -> list[str]:
    errors: list[str] = []
    for src, snap in zip(FA_CHAPTERS, FA_SNAPSHOTS):
        if not snap.exists():
            errors.append(f"missing translation snapshot {snap.relative_to(ROOT)}")
            continue
        if src.read_bytes() != snap.read_bytes():
            errors.append(
                f"{snap.relative_to(ROOT)} is not an exact copy of "
                f"{src.relative_to(ROOT)}; refresh the snapshot after editing Persian"
            )
    return errors


def current_lock() -> dict:
    return {
        "thesis": file_hash(FA_HASH_FILES),
        "thesis-en": file_hash(EN_HASH_FILES),
    }


def write_lock() -> dict:
    data = current_lock()
    LOCKFILE.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return data


def read_lock(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def git_show(ref: str, relpath: str) -> str | None:
    try:
        result = subprocess.run(
            ["git", "show", f"{ref}:{relpath}"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
    except subprocess.CalledProcessError:
        return None
    return result.stdout


def previous_lock(base: str | None) -> dict | None:
    if not base or set(base) <= {"0"}:
        return None
    raw = git_show(base, "bilingual.lock")
    if raw is None:
        return None
    return json.loads(raw)


def xor_check(current: dict, previous: dict | None) -> str | None:
    if previous is None:
        return None
    fa_changed = current["thesis"] != previous.get("thesis")
    en_changed = current["thesis-en"] != previous.get("thesis-en")
    if fa_changed != en_changed:
        changed = "Persian" if fa_changed else "English"
        untouched = "English" if fa_changed else "Persian"
        return (
            f"{changed} chapter sources changed but {untouched} did not. "
            "Update both editions, then run tools/check-bilingual-sync.py --write."
        )
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write",
        action="store_true",
        help="rewrite bilingual.lock from the current sources",
    )
    parser.add_argument(
        "--ci",
        action="store_true",
        help="also reject one-sided hash changes against SYNC_BASE or the parent commit",
    )
    parser.add_argument(
        "--base",
        default=os.environ.get("SYNC_BASE"),
        help="git ref of the previous lockfile (CI sets SYNC_BASE)",
    )
    args = parser.parse_args()

    errors = compare_structure() + compare_snapshots()
    computed = current_lock()

    if args.write:
        if errors:
            print("Refusing to write bilingual.lock while structure is out of sync:", file=sys.stderr)
            for item in errors:
                print(f"  {item}", file=sys.stderr)
            return 1
        write_lock()
        print(f"Wrote {LOCKFILE.relative_to(ROOT)}")
        print(f"  thesis    {computed['thesis']}")
        print(f"  thesis-en {computed['thesis-en']}")
        return 0

    if not LOCKFILE.exists():
        errors.append("bilingual.lock is missing; run tools/check-bilingual-sync.py --write")
    else:
        locked = read_lock(LOCKFILE)
        if locked != computed:
            errors.append(
                "bilingual.lock does not match the current sources; "
                "run tools/check-bilingual-sync.py --write after updating both editions"
            )

    if args.ci and not errors:
        previous = previous_lock(args.base)
        if previous is None and args.base:
            # First commit that introduces the lockfile, or a shallow clone.
            try:
                previous = previous_lock("HEAD^")
            except Exception:
                previous = None
        mismatch = xor_check(computed, previous)
        if mismatch:
            errors.append(mismatch)

    if errors:
        print("Bilingual sync check failed:", file=sys.stderr)
        for item in errors:
            print(f"  {item}", file=sys.stderr)
        return 1

    print("Bilingual sync check passed.")
    print(f"  thesis    {computed['thesis']}")
    print(f"  thesis-en {computed['thesis-en']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
