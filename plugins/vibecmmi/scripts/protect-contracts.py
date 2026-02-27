#!/usr/bin/env python3
"""
VibeCMMI PreToolUse Hook: contracts/ directory protection
─────────────────────────────────────────────────────────
Only allows the Architect agent to modify files in contracts/.
Triggered when Write or Edit tools target contracts/ paths.
"""
import json, sys, os

def main():
    try:
        input_data = json.load(sys.stdin)
    except (json.JSONDecodeError, EOFError):
        sys.exit(0)

    tool_input = input_data.get("tool_input", {})
    file_path = (
        tool_input.get("file_path", "")
        or tool_input.get("path", "")
        or tool_input.get("target", "")
        or ""
    )

    if "contracts/" not in file_path and not file_path.startswith("contracts"):
        sys.exit(0)

    agent_name = os.environ.get("CLAUDE_CODE_AGENT_NAME", "unknown")

    if "architect" in agent_name.lower():
        sys.exit(0)

    output = {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": (
                f"🛡️ VibeCMMI: contracts/ can only be modified by the Architect agent.\n"
                f"Current agent: {agent_name}\n"
                f"Target file: {file_path}\n\n"
                f"If a contract change is needed, request it through the Planner to the Architect.\n"
                f"(This enforces the PI — Contract First principle)"
            ),
        }
    }
    json.dump(output, sys.stdout)
    sys.exit(0)

if __name__ == "__main__":
    main()
