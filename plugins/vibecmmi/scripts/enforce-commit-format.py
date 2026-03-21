#!/usr/bin/env python3
"""
VibeCMMI PostToolUse Hook: Commit message format validation
───────────────────────────────────────────────────────────
Checks for [vibe] tag in git commit messages.
Format: [vibe] {summary} | spec: SPEC-NNN | story: S{X.Y} | task: T{X.Y.Z}
Optional: | issue: #N (when GitHub Issue exists)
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
        warnings = []
        if "spec:" not in command.lower():
            warnings.append("spec reference (spec: SPEC-NNN)")
        if "story:" not in command.lower():
            warnings.append("story reference (story: S{X.Y})")
        if "task:" not in command.lower():
            warnings.append("task reference (task: T{X.Y.Z})")

        if warnings:
            missing = ", ".join(warnings)
            print(f"⚠️ VibeCMMI: Commit message missing: {missing}\n"
                  "   Format: [vibe] intent | spec: SPEC-NNN | story: S{X.Y} | task: T{X.Y.Z}\n"
                  "   Optional: | issue: #N", file=sys.stderr)
        sys.exit(0)

    print("⚠️ VibeCMMI: Commit message missing [vibe] tag.\n"
          "   Required: [vibe] {summary} | spec: SPEC-NNN | story: S{X.Y} | task: T{X.Y.Z}\n"
          "   Example:  [vibe] implement JWT login API | spec: SPEC-003 | story: S1.1 | task: T1.1.1\n\n"
          "   This enforces REQM (traceability).", file=sys.stderr)
    sys.exit(0)

if __name__ == "__main__":
    main()
