#!/usr/bin/env python3
"""Generate a Markdown review index from weakness and task records."""

import argparse
import json
from pathlib import Path


def items(path, key):
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    return data if isinstance(data, list) else data.get(key, [])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    weaknesses = items(args.root / "weaknesses/weaknesses.json", "weaknesses")
    tasks = items(args.root / "reviews/tasks.json", "tasks")
    rank = {"high": 0, "medium": 1, "low": 2}
    weaknesses.sort(key=lambda x: (rank.get(x.get("severity"), 9), -int(x.get("occurrenceCount", 0))))
    lines = ["# 面试复习索引", "", "## 活跃薄弱点", ""]
    active = [x for x in weaknesses if x.get("status") != "mastered"]
    lines += [f"- **{x.get('title', '未命名')}** — {x.get('severity')} / {x.get('occurrenceCount', 0)} 次 / {x.get('status')}" for x in active] or ["- 暂无"]
    lines += ["", "## 待处理任务", ""]
    pending = [x for x in tasks if x.get("status") not in {"mastered", "skipped"}]
    for task in pending:
        lines.append(f"- [ ] {task.get('title', '未命名')} — {task.get('status', 'todo')}")
        lines.append(f"  - 完成标准：{task.get('completionCriteria', '待补充')}")
    if not pending:
        lines.append("- 暂无")
    output = args.output or args.root / "reviews/index.md"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
