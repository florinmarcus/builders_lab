"""Print a saved run: the tool calls Claude made and its final answer, with model and date.

Usage: python publications/connector-demo/show.py publications/connector-demo/runs/<file>.jsonl
"""
import json
import sys

for path in sys.argv[1:]:
    print(f"=== {path}")
    for line in open(path, encoding="utf-8"):
        event = json.loads(line)
        if event.get("type") == "assistant":
            for part in event["message"]["content"]:
                if part["type"] == "tool_use" and part["name"].startswith("mcp__"):
                    print(f"[tool] {part['name'].split('__')[-1]} {json.dumps(part['input'], ensure_ascii=False)}")
        if event.get("type") == "result":
            print(event["result"])
            print(f"[model] {', '.join(event.get('modelUsage', {}))}")
