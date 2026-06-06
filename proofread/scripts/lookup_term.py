"""Interdisciplinary knowledge-base lookup tool.

Usage:
  python lookup_term.py WTW --kb all
  python lookup_term.py "well-to-wake" --kb domain_terms
  python lookup_term.py --ambiguous ETS
  python lookup_term.py --issue-pattern causal
  python lookup_term.py --stats
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

SCRIPT_DIR = Path(__file__).resolve().parent
KB_DIR = SCRIPT_DIR.parent / "references" / "knowledge_base"

KB_FILES = {
    "abbreviations": "abbreviations.json",
    "domain_terms": "domain_terms.json",
    "transport_indicators": "transport_indicators.json",
    "energy_indicators": "energy_indicators.json",
    "economic_indicators": "economic_indicators.json",
    "environment_indicators": "environment_indicators.json",
    "policy_terms": "policy_terms.json",
    "methods": "methods.json",
    "units": "units_and_dimensions.json",
    "claim_boundaries": "claim_boundaries.json",
}

SEARCH_FIELDS = (
    "term",
    "zh",
    "abbr",
    "full",
    "indicator",
    "method",
    "unit",
    "definition",
    "pattern",
    "issue_type",
)

LIST_FIELDS = (
    "aliases",
    "avoid",
    "domains",
    "possible_meanings",
    "common_misuse",
    "required_context",
    "risky_words",
    "safer_phrasing",
    "allowed_when",
    "red_flags",
)


def load_kb(name: str) -> list[dict[str, Any]]:
    path = KB_DIR / KB_FILES[name]
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, list):
        raise ValueError(f"{path} must contain a JSON array")
    return data


def selected_kbs(name: str) -> list[str]:
    if name == "all":
        return list(KB_FILES)
    if name not in KB_FILES:
        raise SystemExit(f"Unknown knowledge base: {name}")
    return [name]


def text_values(record: dict[str, Any]) -> list[str]:
    values: list[str] = []
    for field in SEARCH_FIELDS:
        value = record.get(field)
        if value:
            values.append(str(value))
    for field in LIST_FIELDS:
        value = record.get(field)
        if isinstance(value, list):
            values.extend(str(item) for item in value)
    return values


def matches(query: str, record: dict[str, Any], fuzzy: bool) -> bool:
    query_lower = query.lower()
    for value in text_values(record):
        value_lower = value.lower()
        if value_lower == query_lower:
            return True
        if fuzzy and query_lower in value_lower:
            return True
    return False


def title_for(record: dict[str, Any]) -> str:
    return str(
        record.get("term")
        or record.get("indicator")
        or record.get("abbr")
        or record.get("method")
        or record.get("unit")
        or record.get("issue_type")
        or record.get("pattern")
        or "record"
    )


def print_record(kb_name: str, record: dict[str, Any]) -> None:
    print(f"[{kb_name}] {title_for(record)}")
    for key in (
        "zh",
        "full",
        "domain",
        "domains",
        "category",
        "unit",
        "boundary",
        "definition",
        "notes",
        "required_context",
        "common_misuse",
        "possible_meanings",
        "issue_type",
        "pattern",
        "allowed_when",
        "safer_phrasing",
        "severity",
    ):
        if key in record and record[key] not in ("", [], None):
            value = record[key]
            if isinstance(value, list):
                value = ", ".join(str(item) for item in value)
            print(f"  {key}: {value}")


def cmd_stats() -> None:
    for name in KB_FILES:
        data = load_kb(name)
        print(f"{name}: {len(data)}")


def cmd_lookup(query: str, kb_name: str, fuzzy: bool) -> int:
    found = 0
    for name in selected_kbs(kb_name):
        for record in load_kb(name):
            if matches(query, record, fuzzy=fuzzy):
                print_record(name, record)
                found += 1
    if not found:
        print(f"No match: {query}")
        return 1
    return 0


def cmd_ambiguous(abbr: str) -> int:
    query = abbr.lower()
    for record in load_kb("abbreviations"):
        if str(record.get("abbr", "")).lower() == query:
            print_record("abbreviations", record)
            print(f"  ambiguity: {str(bool(record.get('ambiguous'))).lower()}")
            return 0
    print(f"No abbreviation match: {abbr}")
    return 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Lookup interdisciplinary proofreading knowledge bases.")
    parser.add_argument("query", nargs="?", help="Term, abbreviation, unit, method, or issue pattern to search.")
    parser.add_argument("--kb", default="all", help="Knowledge base name or 'all'.")
    parser.add_argument("--all", action="store_true", help="Enable fuzzy substring matching.")
    parser.add_argument("--stats", action="store_true", help="Print record counts by knowledge base.")
    parser.add_argument("--ambiguous", metavar="ABBR", help="Inspect abbreviation ambiguity.")
    parser.add_argument("--issue-pattern", metavar="QUERY", help="Search claim-boundary issue patterns.")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    if args.stats:
        cmd_stats()
        return 0
    if args.ambiguous:
        return cmd_ambiguous(args.ambiguous)
    if args.issue_pattern:
        return cmd_lookup(args.issue_pattern, "claim_boundaries", fuzzy=True)
    if not args.query:
        build_parser().print_help()
        return 2
    return cmd_lookup(args.query, args.kb, fuzzy=args.all or args.kb == "all")


if __name__ == "__main__":
    raise SystemExit(main())
