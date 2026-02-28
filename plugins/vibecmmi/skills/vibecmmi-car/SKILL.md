---
name: vibecmmi-car
description: >
  Root Cause Analysis procedure. Analyzes recurring problems using 5 Whys
  and derives preventive measures to stop recurrence.
---

# VibeCMMI Root Cause Analysis (CAR)

Analyze recurring issues and prevent recurrence.

## Trigger
- Same bug type recurs **2+ times**
- Same review pattern found repeatedly
- Same AI-generated mistake recurs

## Procedure

### Step 1: Collect Occurrences
```bash
gh issue list --label "bug" --search "{keyword}"
git log --all --grep="{keyword}" --oneline
```

### Step 2: 5 Whys Analysis
1. **Why**: Why did this bug occur? → {direct cause}
2. **Why**: Why does {direct cause} exist? → {intermediate cause}
3. **Why**: Why did {intermediate cause} happen? → {deeper cause}
4. **Why**: Why does {deeper cause} exist? → {structural cause}
5. **Why**: Why wasn't {structural cause} resolved? → **ROOT CAUSE**

**Important**: Never end at "human error" or "AI mistake" — find the system/process cause.

### Step 3: Derive Preventive Measures

| Root Cause Type | Preventive Action |
|-----------------|-------------------|
| Missing rule | Add rule to .vibecmmi/CONVENTIONS.md |
| Missing check | Add automated check to CI/CD |
| Insufficient context | Enhance CLAUDE.md or Spec |
| Unclear contract | Refine .vibecmmi/contracts/ types |
| Missing test | Add test cases |
| AI prompt issue | Enhance agent definitions |

## CAR Report — `.vibecmmi/docs/car/CAR-{NNN}-{slug}.md`
```markdown
# CAR-{NNN}: {Title}

## Symptom
## Occurrence History
## 5 Whys
## Root Cause
## Preventive Measures
## Verification Method
```
