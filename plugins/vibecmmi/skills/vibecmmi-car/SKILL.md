---
name: vibecmmi-car
description: >
  반복 발생하는 버그나 문제의 근본 원인을 5 Whys 기법으로 분석하고,
  재발 방지 대책을 수립하여 즉시 적용하는 Root Cause Analysis 절차입니다.
  Use this whenever the same type of bug keeps recurring, a pattern of similar issues appears,
  AI agents keep making the same mistake, or someone wants to understand why a problem happened.
  Triggers for: "이 버그가 또 생겼어", "같은 문제가 반복", "왜 자꾸 이러지",
  "근본 원인 분석", "root cause analysis", "왜 이 문제가 계속 발생하지",
  "why does this keep happening", "investigate recurring bug", or any request
  to analyze why a problem keeps occurring.
---

# VibeCMMI Root Cause Analysis (CAR)

Analyze why a problem keeps recurring and put measures in place to stop it from happening again.

> **Document I/O Rules**: 모든 문서 읽기/쓰기는 `../../references/document-io-rules.md`의 공통 규칙을 따른다.
> 핵심: car/ 디렉토리에 index.md 필수, 기존 파일은 갱신(UPDATE), 쓰기 후 검증.

## When This Applies

- Same type of bug appears **2+ times**
- Same review feedback keeps coming up
- AI agent keeps making the same kind of mistake
- A pattern of similar failures emerges across features

## Step 1: Collect Evidence

Gather all occurrences of the problem. Search multiple sources:

```bash
# Search GitHub Issues for the pattern
gh issue list --label "bug" --search "{keyword}" 2>/dev/null

# Search git history for related fixes
git log --all --grep="{keyword}" --oneline

# Search code for related changes
git log --all --diff-filter=M -- "{related-file-pattern}" --oneline
```

Create a timeline of each occurrence: when it happened, what the symptoms were, and what fix was applied each time.

## Step 2: 5 Whys Analysis

Dig past the surface cause. The goal is to find a **systemic gap** — a missing rule, test, or process — not to blame a person or an AI.

1. **Why** did this bug occur? → {direct cause}
2. **Why** does {direct cause} exist? → {intermediate cause}
3. **Why** did {intermediate cause} happen? → {deeper cause}
4. **Why** does {deeper cause} exist? → {structural cause}
5. **Why** wasn't {structural cause} caught earlier? → **ROOT CAUSE**

Never end at "human error" or "AI hallucinated" — that's a symptom, not a root cause. Ask: what process or check should have prevented this?

## Step 3: Derive and Apply Preventive Measures

Based on the root cause, choose the appropriate fix **and implement it immediately**:

| Root Cause Type | What to Do |
|-----------------|-----------|
| Missing coding rule | Add the rule to `.vibecmmi/CONVENTIONS.md` |
| Missing automated check | Add a CI check, linter rule, or pre-commit hook |
| Unclear specification | Improve the spec template or write clearer acceptance criteria |
| Unclear contract | Add or refine types in `.vibecmmi/contracts/` |
| Missing test coverage | Write the specific test that would have caught this |
| AI context gap | Add guidance to `CLAUDE.md` or the relevant agent definition |
| Repeated AI hallucination | Add to "Forbidden Patterns" section in CONVENTIONS.md |

Don't just document what should change — **make the change now**. The value of CAR is in the prevention, not the report.

## Step 4: Write the CAR Report

Find the next CAR number:
```bash
ls .vibecmmi/docs/car/CAR-*.md 2>/dev/null | sort -t'-' -k2 -n | tail -1
```

Create `.vibecmmi/docs/car/CAR-{NNN}-{slug}.md`:

```markdown
# CAR-{NNN}: {Descriptive Title}

## Symptom
{What the user sees. What breaks.}

## Occurrence History

| # | Date | Description | Fix Applied |
|---|------|-------------|-------------|
| 1 | {date} | {what happened} | {what was done} |
| 2 | {date} | {what happened} | {what was done} |

## 5 Whys

1. Why: {answer}
2. Why: {answer}
3. Why: {answer}
4. Why: {answer}
5. Why: **{root cause}**

## Root Cause
{Clear, one-sentence statement of the systemic issue}

## Preventive Measures

| Action | Target | Status |
|--------|--------|--------|
| {what was done} | {file or system changed} | ✅ Done |
| {pending action} | {target} | 🔄 Pending |

## Verification
{How to confirm the fix works — what test to run, what to check}
```

## Step 5: Update CAR Index

`.vibecmmi/docs/car/index.md`를 **Read → Edit으로 갱신** (새 CAR 행 추가).
파일이 없으면 Write로 새로 생성한다.

## Step 6: Post-Write Verification

```bash
ls .vibecmmi/docs/car/CAR-{NNN}-*.md
```
- 파일 존재 확인
- index.md에 새 CAR이 등록되어 있는지 확인

## Step 7: Verify the Fix

1. Re-create the conditions that caused the original bug
2. Confirm the preventive measure catches or prevents it
3. Update the CAR report status to reflect verification results
