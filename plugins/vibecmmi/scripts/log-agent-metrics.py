#!/usr/bin/env python3
"""
VibeCMMI Stop/SubagentStop Hook: Agent activity metrics logging
───────────────────────────────────────────────────────────────
Logs agent session metrics on stop. Runs async to avoid blocking.
"""
import json, sys, os
from datetime import datetime, timezone

def main():
    try:
        input_data = json.load(sys.stdin)
    except (json.JSONDecodeError, EOFError):
        input_data = {}

    agent_name = os.environ.get("CLAUDE_CODE_AGENT_NAME", "main-session")
    timestamp = datetime.now(timezone.utc).isoformat()
    stop_reason = input_data.get("stop_reason", "normal")

    project_dir = os.environ.get("CLAUDE_PROJECT_DIR", os.getcwd())
    metrics_dir = os.path.join(project_dir, ".vibecmmi", "docs", "metrics")
    os.makedirs(metrics_dir, exist_ok=True)

    log_entry = json.dumps({
        "timestamp": timestamp,
        "agent": agent_name,
        "event": "stop",
        "reason": stop_reason,
    }, ensure_ascii=False)

    try:
        with open(os.path.join(metrics_dir, "agent-activity.log"), "a") as f:
            f.write(log_entry + "\n")
    except OSError:
        pass
    sys.exit(0)

if __name__ == "__main__":
    main()
