---
name: vibecmmi-implement
description: Execute the hybrid IMPLEMENT workflow for a specific SPEC. Runs Agent Team (parallel FE+BE) → Subagent (tests) → Subagent (verification) in sequence.
---

# /vibecmmi-implement

Run the hybrid IMPLEMENT workflow for a given SPEC number.

## Usage
```
/vibecmmi-implement SPEC-003
```

## Prerequisites Check
1. `.vibecmmi/docs/specs/SPEC-{NNN}.md` exists
2. Related `.vibecmmi/contracts/*.ts` exists
3. `.vibecmmi/docs/file-ownership.md` has ownership definitions
4. `.vibecmmi/CONVENTIONS.md` exists

If any are missing, prompt to run SPECIFY/DESIGN phases first.

## Workflow

### Step 1: Assess Complexity
Analyze spec's file ownership hints:
- **Backend only** or **Frontend only** → Subagent (Developer) directly
- **FE + BE** → Agent Team hybrid
- **3+ layers** → Agent Team + multiple Subagents

### Step 2A: Agent Team (if FE+BE)
Auto-create Agent Team with:
- Ownership from `.vibecmmi/docs/file-ownership.md`
- Acceptance criteria from spec
- Rules in spawn prompt

### Step 2B: Subagent (if single layer)
Call `vibecmmi-developer` Subagent directly.

### Step 3: Test Augmentation
After implementation: `vibecmmi-tester` Subagent for E2E and integration tests.

### Step 4: Verification (auto-run)
Parallel Subagents:
- `vibecmmi-tester` (VER + VAL)
- `vibecmmi-security-auditor`
- `vibecmmi-reviewer`

### Step 5: Summary
```
📊 SPEC-{NNN} Implementation Complete

Implementation:
- Agent Team: BE ({N}min) + FE ({N}min) parallel
- Commits: {N}

Verification:
- VER: {pass/fail}
- VAL: {N}/{N} acceptance criteria met
- Security: {pass/fail}
- Review: {pass/fail}

Next: ✅ All passed → Request human PR review
      ❌ Failures → Fix and re-run
```
