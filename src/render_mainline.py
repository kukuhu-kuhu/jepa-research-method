#!/usr/bin/env python3
"""Render a simple judgment-continuity view from cards + links.

Usage:
    python3 src/render_mainline.py examples/city-renewal/cards.json examples/city-renewal/links.json
"""
import json
import sys
from pathlib import Path


def load(path, key):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(data, dict):
        data = data.get(key, [])
    if not isinstance(data, list):
        raise ValueError(f"expected a JSON list in {path}")
    return data


def main():
    if len(sys.argv) != 3:
        print("usage: python3 src/render_mainline.py <cards.json> <links.json>", file=sys.stderr)
        return 2
    cards = load(sys.argv[1], "cards")
    links = load(sys.argv[2], "links")
    by_id = {c.get("id"): c for c in cards if isinstance(c, dict)}

    counts = {}
    for c in cards:
        counts[c.get("type")] = counts.get(c.get("type"), 0) + 1
    print(f"cards: {len(cards)} | " + " ".join(f"{k}={v}" for k, v in sorted(counts.items())))

    print("\nLinks:")
    if not links:
        print("- (none)")
    for link in links:
        frm, to = link.get("from"), link.get("to")
        rel = link.get("relation", "?")
        reason = link.get("reason", "")
        print(f"- {frm} --{rel}--> {to}")
        if reason:
            print(f"    {reason}")

    print("\nOpen predictions / judgments by due date:")
    rows = [c for c in cards if c.get("type") in ("prediction", "judgment")]
    rows.sort(key=lambda c: c.get("due_date") or "9999-99-99")
    if not rows:
        print("- (none)")
    for c in rows:
        print(f"- {c.get('due_date', '—')} [{c.get('type')}] {c.get('id')} {c.get('title', '')}")

    print("\nMain line (edges):")
    for link in links:
        frm = by_id.get(link.get("from"), {})
        to = by_id.get(link.get("to"), {})
        print(f"- {to.get('title', link.get('to'))} => {frm.get('title', link.get('from'))} ({link.get('relation')})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
