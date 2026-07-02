"""
Pre-flight consistency check for podcast scripts.

Reads a brief.yaml file listing canonical brand terms and forbidden variants,
then scans the script JSON for any forbidden spellings or wrong casing.
Exits non-zero if issues are found.

Usage:
  python check_consistency.py --script path/to/script.json --brief path/to/brief.yaml
"""

import argparse
import json
import re
import sys
from pathlib import Path

import yaml


def check_script(script_path: Path, brief_path: Path) -> int:
    with open(script_path) as f:
        segments = json.load(f)
    with open(brief_path) as f:
        brief = yaml.safe_load(f) or {}

    full_text = "\n".join(seg.get("text", "") for seg in segments)

    issues: list[str] = []

    forbidden = brief.get("forbidden_variants") or []
    for variant in forbidden:
        for m in re.finditer(re.escape(variant), full_text, re.IGNORECASE):
            line_no = full_text[: m.start()].count("\n") + 1
            issues.append(
                f"forbidden variant '{m.group()}' at line {line_no} "
                f"(do not use; this is a known misspelling)"
            )

    canonical = brief.get("canonical_terms") or []
    for term in canonical:
        pattern = rf"(?<![A-Za-z]){re.escape(term)}(?![A-Za-z])"
        for m in re.finditer(pattern, full_text, re.IGNORECASE):
            if m.group() != term:
                line_no = full_text[: m.start()].count("\n") + 1
                issues.append(
                    f"casing '{m.group()}' at line {line_no} should be '{term}'"
                )

    if issues:
        print(
            f"\nConsistency check FAILED ({len(issues)} issue(s)):",
            file=sys.stderr,
        )
        for issue in issues:
            print(f"  - {issue}", file=sys.stderr)
        print(
            f"\nFix the script at {script_path} and re-run the check before TTS.",
            file=sys.stderr,
        )
        return 1

    print(f"Consistency check passed: {script_path.name} against {brief_path.name}")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Check a podcast script against a brand brief for spelling consistency.",
    )
    parser.add_argument("--script", required=True, type=Path)
    parser.add_argument("--brief", required=True, type=Path)
    args = parser.parse_args()
    sys.exit(check_script(args.script, args.brief))
