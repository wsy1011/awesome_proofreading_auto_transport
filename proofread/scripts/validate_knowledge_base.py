"""Validate interdisciplinary proofreading knowledge-base JSON files."""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

KB_DIR = Path(__file__).resolve().parent.parent / "references" / "knowledge_base"
IDENTITY_FIELDS = ("term", "abbr", "indicator", "method", "unit", "issue_type")


def identity(record: dict[str, Any]) -> str:
    for field in IDENTITY_FIELDS:
        if record.get(field):
            return f"{field}:{record[field]}".lower()
    return json.dumps(record, ensure_ascii=False, sort_keys=True).lower()


def validate_file(path: Path) -> list[str]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        return [f"{path.name}: invalid JSON: {exc}"]

    if not isinstance(data, list):
        return [f"{path.name}: top-level value must be a JSON array"]

    errors: list[str] = []
    seen: set[str] = set()
    for index, record in enumerate(data):
        if not isinstance(record, dict):
            errors.append(f"{path.name}[{index}]: record must be an object")
            continue
        key = identity(record)
        if key in seen:
            errors.append(f"{path.name}[{index}]: duplicate identity {key}")
        seen.add(key)
    return errors


def main() -> int:
    all_errors: list[str] = []
    for path in sorted(KB_DIR.glob("*.json")):
        errors = validate_file(path)
        if errors:
            all_errors.extend(errors)
        else:
            count = len(json.loads(path.read_text(encoding="utf-8")))
            print(f"OK: {path.name} ({count} records)")

    if all_errors:
        for error in all_errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
