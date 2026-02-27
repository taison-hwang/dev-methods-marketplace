#!/usr/bin/env python3
"""
VibeCMMI PostToolUse Hook: Commit message format validation
───────────────────────────────────────────────────────────
Checks for [vibe] tag in git commit messages.
Format: [vibe] {summary} | spec: SPEC-NNN | issue: #N
"""
import json, sys

def main():
    try:
        input_data = json.load(sys.stdin)
    except (json.JSONDecodeError, EOFError):
        sys.exit(0)

    command = input_data.get("tool_input", {}).get("command", "")
    if "git commit" not in command or "--amend" in command:
        sys.exit(0)

    if "[vibe]" in command:
        if "spec:" not in command.lower():
            print("⚠️ VibeCMMI: Commit message missing spec reference.\n"
                  "   Format: [vibe] intent | spec: SPEC-NNN | issue: #N", file=sys.stderr)
        if "issue:" not in command.lower():
            print("⚠️ VibeCMMI: Commit message missing issue reference.\n"
                  "   Format: [vibe] intent | spec: SPEC-NNN | issue: #N", file=sys.stderr)
        sys.exit(0)

    print("⚠️ VibeCMMI: Commit message missing [vibe] tag.\n"
          "   Required: [vibe] {summary} | spec: SPEC-NNN | issue: #N\n"
          "   Example:  [vibe] implement JWT login API | spec: SPEC-003 | issue: #12\n\n"
          "   This enforces REQM (traceability).", file=sys.stderr)
    sys.exit(0)

if __name__ == "__main__":
    main()
