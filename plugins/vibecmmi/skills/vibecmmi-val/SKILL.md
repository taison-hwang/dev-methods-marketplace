---
name: vibecmmi-val
description: >
  구현이 원래 요구사항과 일치하는지 검증합니다. 수용 기준 충족 여부, 스코프 크리프(불필요한 추가 기능) 탐지,
  원래 의도와의 정합성을 확인하는 Validation Check ("올바른 것을 만들었는가?") 절차입니다.
  Use this whenever you need to verify implementation matches the original requirements — checking
  acceptance criteria, detecting AI-generated scope creep, confirming what was built matches what
  was requested. Triggers for: "요구사항대로 됐는지 확인", "스펙 대비 검증", "수용 기준 체크",
  "스코프 크리프 확인", "원래 요청한 대로 만들어졌는지", "validate against spec",
  "check requirements", "did we build the right thing", or any intent-alignment verification.
---

# VibeCMMI Validation Check (VAL)

"Did we build the right thing?" — Verify the implementation matches what was requested.

> **Document I/O Rules**: 모든 문서 읽기/쓰기는 `../../references/document-io-rules.md`의 공통 규칙을 따른다.
> 핵심: Spec은 디렉토리의 index.md부터 읽기, 기존 보고서는 갱신(UPDATE), 쓰기 후 검증.

## Step 1: Load the Spec

Spec은 디렉토리 구조이므로, index.md부터 읽는다:

1. **`.vibecmmi/docs/specs/SPEC-{NNN}/index.md`를 먼저 읽는다** — Spec 구조 파악
2. **`spec.md`를 읽는다** — Acceptance Criteria 추출
3. Note the **original purpose** and **scope boundaries**

Spec 번호가 불분명하면: `.vibecmmi/docs/specs/index.md`를 읽어 전체 Spec 목록 확인.
정식 Spec이 없으면: 사용자에게 기대 동작을 확인한 후 그것을 검증 기준으로 사용.

## Step 2: Acceptance Criteria Cross-Check

For each AC in the spec:

1. **Find the corresponding test** — search `tests/`, `__tests__/`, or test directories
2. **If no test exists** — write one based on the AC's Given-When-Then definition
3. **Run the test** — execute and record the result
4. **Record evidence** — pass/fail with output details

## Step 3: Scope Creep Detection

AI-generated code tends to add "helpful" features nobody asked for. This step catches that.

Scan the implementation for things **NOT in the spec**:
- API endpoints not described in the spec
- UI elements not requested (extra buttons, pages, modals, settings)
- Configuration options nobody asked for
- Unnecessary abstraction layers (base classes, factories, or adapters wrapping a single implementation)
- Unrequested error handling extensions
- Extra database tables or columns beyond the spec

How to find them: compare `git diff` or recent commits against the spec requirements.

## Step 4: Original Intent Comparison

1. Check `.vibecmmi/docs/traceability.md` for linked GitHub Issues
2. Read the original issue descriptions
3. Compare the issue's stated purpose against what was actually implemented
4. Confirm every requested item is present — nothing was dropped

## Step 5: Generate VAL Report

Create `.vibecmmi/docs/val-report-SPEC-{NNN}.md`:

```markdown
# VAL Report — SPEC-{NNN}

Date: {YYYY-MM-DD}

## Acceptance Criteria

| AC | Description | Test File | Result |
|----|-------------|-----------|--------|
| AC-1 | {description} | {test path} | ✅/❌ |
| AC-2 | {description} | {test path} | ✅/❌ |

## Scope Creep

| # | Item | Location | Verdict | Reason |
|---|------|----------|---------|--------|
| 1 | {unrequested addition} | {file:line} | Keep/Remove/Discuss | {justification} |

## Intent Alignment
{Does the implementation fully satisfy the original request? Any gaps or mismatches?}

**VAL Verdict: ✅ PASS / ❌ FAIL**
```

## Scope Creep Verdicts

- **Keep** — reasonable additions that improve safety or usability (input validation, error boundaries, accessibility)
- **Remove** — unrelated features, unnecessary UI, configuration nobody needs. Delete the code.
- **Discuss** — potentially useful but wasn't in the spec. Flag to the user and let them decide.

## Step 6: Post-Write Verification

```bash
ls .vibecmmi/docs/val-report-SPEC-{NNN}.md
```
보고서 존재 및 Verdict 내용 확인.

기존 보고서가 있었으면 Read → Edit으로 갱신했는지 확인.

## Next Steps

- VAL passed (and VER also passed) → ready for **Baseline Gate** (vibecmmi-baseline skill)
- VAL failed → fix the gaps, remove scope creep items marked "Remove", re-run VAL
- Haven't run VER yet → run **VER** (vibecmmi-ver skill) first for technical verification
