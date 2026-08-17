#!/usr/bin/env python3
"""Validate JSON syntax and core interview-coach record fields."""

import argparse
import json
import sys
from pathlib import Path

REQUIRED = {
    "weaknesses.json": {"id", "key", "category", "title", "severity", "status", "occurrenceCount"},
    "tasks.json": {"id", "weaknessId", "type", "title", "completionCriteria", "status"},
}
ALLOWED = {
    "severity": {"low", "medium", "high"},
    "weakness": {"active", "reviewing", "to_verify", "mastered"},
    "task": {"todo", "doing", "to_verify", "mastered", "skipped"},
}


def records(data, name):
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        key = "weaknesses" if name == "weaknesses.json" else "tasks"
        return data.get(key, [data])
    return []


def validate(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"{path}: invalid JSON: {exc}"]
    if path.name not in REQUIRED:
        return []
    errors = []
    for i, item in enumerate(records(data, path.name)):
        if not isinstance(item, dict):
            errors.append(f"{path}[{i}]: record must be object")
            continue
        missing = sorted(REQUIRED[path.name] - item.keys())
        if missing:
            errors.append(f"{path}[{i}]: missing {', '.join(missing)}")
        if path.name == "weaknesses.json":
            if item.get("severity") not in ALLOWED["severity"]:
                errors.append(f"{path}[{i}]: invalid severity")
            if item.get("status") not in ALLOWED["weakness"]:
                errors.append(f"{path}[{i}]: invalid weakness status")
        elif item.get("status") not in ALLOWED["task"]:
            errors.append(f"{path}[{i}]: invalid task status")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    if not args.root.is_dir():
        print(f"error: directory not found: {args.root}", file=sys.stderr)
        return 2
    files = sorted(args.root.rglob("*.json"))
    errors = [e for path in files for e in validate(path)]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"validated {len(files)} JSON file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
