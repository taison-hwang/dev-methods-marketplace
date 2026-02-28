---
name: vibecmmi-val
description: >
  Validation Check procedure. "Did we build the right thing?"
  Acceptance criteria verification, scope creep detection, and original intent alignment.
---

# VibeCMMI Validation Check (VAL)

"Did we build the right thing?" — Intent alignment verification.

## Checklist

### 1. Acceptance Criteria Cross-Check
1. Read all ACs from `.vibecmmi/docs/specs/SPEC-{NNN}.md`
2. Verify corresponding test exists for each Given-When-Then
3. Write E2E tests for missing coverage
4. Execute tests to determine AC fulfillment

### 2. Scope Creep Detection
Identify code AI added "helpfully" beyond the spec:
- API endpoints not in spec
- UI elements not in spec (buttons, pages, modals)
- Configuration options not in spec
- Unnecessary abstraction layers
- Unrequested error handling extensions

### 3. Original Issue Intent Comparison
1. Read related GitHub Issues
2. Compare Issue purpose against implementation
3. Confirm all requested items are implemented

## VAL Report — `.vibecmmi/docs/val-report-SPEC-{NNN}.md`

| AC | Description | Test File | Result |
|----|-------------|-----------|--------|
| AC-1 | {desc} | tests/{file} | ✅/❌ |

### Scope Creep
| # | Item | Location | Verdict |
|---|------|----------|---------|
| 1 | {item} | {file:line} | Keep/Remove |

**VAL Verdict**: ✅/❌

## Scope Creep Verdicts
- **Keep**: Reasonable additions (security, error handling)
- **Remove**: Unrelated features, UI, settings
- **Discuss**: Useful but not in spec → escalate to human
