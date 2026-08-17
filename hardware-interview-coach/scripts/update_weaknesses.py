#!/usr/bin/env python3
"""Merge one confirmed weakness event into a JSON store."""

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path


def slug(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-") or "item"


def load(path):
    if not path.exists():
        return {"weaknesses": []}
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return {"weaknesses": data}
    if isinstance(data, dict) and isinstance(data.get("weaknesses"), list):
        return data
    raise ValueError("store must be a list or contain 'weaknesses'")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--store", type=Path, required=True)
    parser.add_argument("--event", type=Path, required=True)
    args = parser.parse_args()
    event = json.loads(args.event.read_text(encoding="utf-8"))
    required = {"key", "category", "title", "severity", "evidence"}
    missing = sorted(required - event.keys())
    if missing:
        raise ValueError(f"event missing: {', '.join(missing)}")

    data = load(args.store)
    now = event.get("observedAt") or datetime.now(timezone.utc).isoformat()
    match = next((x for x in data["weaknesses"] if x.get("key") == event["key"]), None)
    if match:
        old = {(e.get("interviewId"), e.get("questionId")) for e in match.get("evidence", [])}
        new_key = (event["evidence"].get("interviewId"), event["evidence"].get("questionId"))
        if new_key not in old:
            match.setdefault("evidence", []).append(event["evidence"])
            match["occurrenceCount"] = int(match.get("occurrenceCount", 0)) + 1
        match["lastSeenAt"] = now
        if match.get("status") == "mastered":
            match["status"] = "to_verify"
        rank = {"low": 1, "medium": 2, "high": 3}
        if rank.get(event["severity"], 0) > rank.get(match.get("severity"), 0):
            match["severity"] = event["severity"]
    else:
        data["weaknesses"].append({
            "id": event.get("id") or f"weakness-{slug(event['key'])}",
            "key": event["key"], "category": event["category"],
            "title": event["title"], "description": event.get("description", ""),
            "severity": event["severity"], "status": "active", "occurrenceCount": 1,
            "firstSeenAt": now, "lastSeenAt": now, "evidence": [event["evidence"]],
        })
    args.store.parent.mkdir(parents=True, exist_ok=True)
    args.store.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"updated {event['key']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
