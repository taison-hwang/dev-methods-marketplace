#!/usr/bin/env python3
"""
VibeCMMI PreToolUse Hook: Baseline Gate verification
────────────────────────────────────────────────────
Checks VER/VAL/Security reports exist and pass before allowing git tag.
"""
import json, sys, os, glob

def check_reports(project_dir):
    issues = []
    ver_reports = sorted(glob.glob(os.path.join(project_dir, ".vibecmmi/docs/ver-report-*.md")))
    if not ver_reports:
        issues.append("VER Report does not exist")
    elif "❌" in open(ver_reports[-1]).read():
        issues.append(f"VER Report has failures: {os.path.basename(ver_reports[-1])}")

    val_reports = sorted(glob.glob(os.path.join(project_dir, ".vibecmmi/docs/val-report-*.md")))
    if not val_reports:
        issues.append("VAL Report does not exist")
    elif "❌" in open(val_reports[-1]).read():
        issues.append(f"VAL Report has unmet criteria: {os.path.basename(val_reports[-1])}")

    if not os.path.exists(os.path.join(project_dir, ".vibecmmi/docs/risk-register.md")):
        issues.append("Risk register (.vibecmmi/docs/risk-register.md) does not exist")
    return issues

def main():
    try:
        input_data = json.load(sys.stdin)
    except (json.JSONDecodeError, EOFError):
        sys.exit(0)

    command = input_data.get("tool_input", {}).get("command", "")
    if "git tag" not in command:
        sys.exit(0)

    issues = check_reports(os.environ.get("CLAUDE_PROJECT_DIR", os.getcwd()))
    if not issues:
        sys.exit(0)

    issue_list = "\n".join(f"  - {i}" for i in issues)
    json.dump({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason":
            f"🚫 VibeCMMI Baseline Gate FAILED:\n{issue_list}\n\n"
            f"All gates must pass before tagging. (CM — Baseline Gate)"
    }}, sys.stdout)
    sys.exit(0)

if __name__ == "__main__":
    main()
