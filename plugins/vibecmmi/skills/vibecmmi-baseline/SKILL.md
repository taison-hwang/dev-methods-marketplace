---
name: vibecmmi-baseline
description: >
  VibeCMMI Baseline Gate procedure. Pre-deployment quality gate checklist.
  Reads VER/VAL/Security reports and determines overall pass/fail.
---

# VibeCMMI Baseline Gate

Pre-deployment quality gate procedure.

## Procedure

### Step 1: Collect Reports
- `.vibecmmi/docs/ver-report-SPEC-{NNN}.md` — VER (technical verification) result
- `.vibecmmi/docs/val-report-SPEC-{NNN}.md` — VAL (intent validation) result
- Latest Security Scan result

### Step 2: Verify Checklist

| # | Gate | How to Verify | Required |
|---|------|---------------|----------|
| 1 | VER passed | All items ✅ in VER Report | ✅ |
| 2 | VAL passed | All acceptance criteria ✅ in VAL Report | ✅ |
| 3 | Security passed | Zero Critical/High vulnerabilities | ✅ |
| 4 | Risk register | `.vibecmmi/docs/risk-register.md` updated | ✅ |
| 5 | Traceability | All changes linked to Issues (git log) | ✅ |
| 6 | ADR | New technical decisions recorded (if any) | Conditional |

### Step 3: Verdict
- **All required gates passed** → `✅ Baseline Gate PASSED — deployment approved`
- **Any gate failed** → `❌ Baseline Gate FAILED — deployment blocked`

### Step 4: Prepare Tag
On pass, determine semantic version: feat→minor, fix→patch, BREAKING→major.
