#!/usr/bin/env python3
"""Validate a JSON list of research cards.

Usage:
    python3 src/validate_cards.py examples/city-renewal/cards.json

Only the Python standard library is required.
"""
import json
import sys
from pathlib import Path

REQUIRED = {
    "problem": ["question"],
    "research": ["context", "evidence"],
    "prediction": ["claim", "conditions", "due_date", "falsify_if"],
    "gap": ["gap"],
    "judgment": ["claim", "due_date", "falsify_if", "status"],
}
BASE = ["id", "type", "title"]


def load_cards(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(data, dict):
        data = data.get("cards", [])
    if not isinstance(data, list):
        raise ValueError("expected a JSON list of cards (or {'cards': [...]})")
    return data


def main():
    if len(sys.argv) != 2:
        print("usage: python3 src/validate_cards.py <cards.json>", file=sys.stderr)
        return 2
    cards = load_cards(sys.argv[1])
    errors = []
    ids = set()
    counts = {k: 0 for k in REQUIRED}

    for i, card in enumerate(cards, 1):
        if not isinstance(card, dict):
            errors.append(f"card #{i}: not an object")
            continue
        for field in BASE:
            if not card.get(field):
                errors.append(f"card #{i} ({card.get('id', '?')}): missing {field}")
        cid = card.get("id")
        if cid in ids:
            errors.append(f"card #{i}: duplicate id {cid}")
        if cid:
            ids.add(cid)
        ctype = card.get("type")
        if ctype not in REQUIRED:
            errors.append(f"card #{i} ({cid}): unknown type {ctype!r}")
            continue
        counts[ctype] += 1
        for field in REQUIRED[ctype]:
            if field not in card or card[field] in (None, "", []):
                errors.append(f"card #{i} ({cid}): missing {field}")

    print(f"cards: {len(cards)} | " + " ".join(f"{k}={v}" for k, v in counts.items()))
    if errors:
        print(f"errors: {len(errors)}")
        for e in errors:
            print("  -", e)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
