---
name: vibecmmi-spec
description: >
  사용자 요구사항을 체계적인 Feature Spec으로 변환하고, 업무 분해(WBS)를 통해 구현 가능한
  업무 목록과 업무별 세부 사항을 생성합니다. GitHub Issue도 자동으로 생성합니다.
  Use this whenever someone describes a feature to build, has requirements to document,
  wants to break down work into tasks, or needs a specification before implementation.
  Triggers for: "이 기능 만들어줘", "요구사항 정리", "기능 명세 작성", "스펙 작성해줘",
  "업무 분해", "작업 목록 만들어줘", "이걸 구현하려면 뭘 해야 해?",
  "write a spec", "break this into tasks", "what needs to be done for this feature",
  or any request to plan and specify a feature before building it.
---

# VibeCMMI Spec & Work Breakdown

Turn a user's feature request into a structured specification, a prioritized task list,
and traceable GitHub Issues — all before writing a single line of code.

> **Document I/O Rules**: 모든 문서 읽기/쓰기는 `../../references/document-io-rules.md`의 공통 규칙을 따른다.
> 핵심: Spec은 디렉토리 구조(index.md + spec.md + tasks.md), 기존 파일은 갱신(UPDATE), 쓰기 후 검증.

## Step 1: Understand the Requirement

Start by clarifying the user's request. If the request is vague, ask focused questions:

1. **What problem does this solve?** — The core purpose
2. **Who uses it?** — Target user or system
3. **What does success look like?** — Observable outcomes
4. **What's NOT included?** — Explicit boundaries

Check `.vibecmmi/SCOPE.md` to confirm the feature is within project scope.
If it's out of scope, flag it to the user before proceeding.

## Step 2: Determine Spec Number

```bash
ls .vibecmmi/docs/specs/ -d SPEC-* 2>/dev/null | sort -t'-' -k2 -n | tail -1
```

Increment from the highest number. If none exist, start at SPEC-001.

## Step 3: Create Spec Directory Structure

Spec은 처음부터 디렉토리로 생성한다 (Document I/O Rules §6 참조):

```bash
mkdir -p .vibecmmi/docs/specs/SPEC-{NNN}
```

### 3a. Spec Index — `SPEC-{NNN}/index.md`

```markdown
# SPEC-{NNN}: {Feature Name} — Index

> Status: Pending | ACs: {N} | Tasks: {N}
> Created: {date} | Updated: {date}

| Section | File | Summary |
|---------|------|---------|
| Specification | spec.md | 요구사항, AC, 기술 요건 |
| Work Breakdown | tasks.md | 업무 분해, 의존관계, 구현 순서 |
```

### 3b. Spec Body — `SPEC-{NNN}/spec.md`

```markdown
# SPEC-{NNN}: {Feature Name}

> VibeCMMI RD (Spec Driven Requirements)

## Overview
{Purpose, background, and why this feature matters.}

## Acceptance Criteria

### AC-1: {Criterion Name}
- **Given**: {precondition — the starting state}
- **When**: {action — what the user or system does}
- **Then**: {result — the observable outcome}

### AC-2: {Criterion Name}
- **Given**: ...
- **When**: ...
- **Then**: ...

## Technical Requirements
- {Specific technical requirements}

## Non-Functional Requirements
- **Performance**: {targets}
- **Security**: {requirements}

## File Ownership Hints
- **Backend**: {expected files}
- **Frontend**: {expected files}
- **Shared**: {contracts, schema}

## Constraints
- {Technical/business constraints}

## Dependencies
- Preceding Spec: {SPEC-NNN or "None"}
- Related ADR: {ADR-NNN or "None"}
- Related Contract: {path or "To be created"}
```

Every spec must have **at least one AC** with Given-When-Then.
Write ACs clearly enough that an AI agent can implement and test them without ambiguity.

spec.md가 150라인을 초과하면 `acceptance-criteria.md`, `technical-reqs.md`로 추가 분할하고 index.md를 갱신한다.

## Step 4: Work Breakdown (WBS) — `SPEC-{NNN}/tasks.md`

Break the spec into concrete, implementable tasks.

```markdown
# Work Breakdown — SPEC-{NNN}: {Feature Name}

## Summary
| Total Tasks | Estimated Effort | Priority |
|-------------|-----------------|----------|
| {N} | {S/M/L} | {High/Medium/Low} |

## Task List

### Task 1: {Task Title}
- **Type**: Backend / Frontend / Database / Infra / Test
- **Description**: {What to implement — specific enough to start coding}
- **Acceptance Criteria**: AC-{N} (from spec)
- **Files to create/modify**: {expected file paths}
- **Dependencies**: {other task numbers, or "None"}
- **Priority**: {High / Medium / Low}
- **Estimated Size**: {S / M / L}

(Continue for all tasks)

## Dependency Graph
{Text diagram showing execution order and parallel opportunities}

## Implementation Order
1. {Task N} — {reason}
2. {Task N, M} (parallel) — {reason}
```

### WBS Guidelines
- **One task = one focused unit** — if it touches both FE and BE, split it
- **Every task links to at least one AC** — no orphan tasks
- **Dependencies are explicit** — which tasks block which
- **Parallel opportunities identified** — for Agent Team
- **Size**: S (< 1h), M (1-4h), L (4h+)

tasks.md가 150라인을 초과하면 `tasks/index.md` + 개별 task 파일로 분할한다.

## Step 5: Create GitHub Issues

For each task in the WBS, create a GitHub Issue:

```bash
gh issue create \
  --title "[SPEC-{NNN}] Task {N}: {Task Title}" \
  --body "## Description
{task description}

## Acceptance Criteria
{linked ACs from spec}

## Files
{expected file paths}

---
spec: SPEC-{NNN} | task: {N}" \
  --label "type:{feat|fix|refactor}" \
  --label "priority:{high|medium|low}" \
  --label "size:{S|M|L}"
```

GitHub remote가 없으면 이 단계를 건너뛰고, 로컬 task 목록만 유지한다.

## Step 6: Initialize Traceability

Spec별 추적성 파일을 생성한다 (Document I/O Rules §7 참조):

### 6a. Per-Spec 추적성 — `.vibecmmi/docs/traceability/SPEC-{NNN}.md`

```markdown
# Traceability — SPEC-{NNN}: {Feature Name}

> Created: {date} | Updated: {date}

## AC → Task → Issue → Code → Test

| AC | Task | Issue | Contract | Source | Test | Status |
|----|------|-------|----------|--------|------|--------|
| AC-1 | Task 1,2 | (TBD) | (TBD) | (TBD) | (TBD) | Pending |
| AC-2 | Task 2,4 | (TBD) | (TBD) | (TBD) | (TBD) | Pending |

## Gaps
- (to be filled during implementation and verification)
```

### 6b. 추적성 인덱스 갱신 — `.vibecmmi/docs/traceability/index.md`

기존 index.md를 **Read → Edit으로 갱신** (새 Spec 행 추가):

```markdown
| SPEC-{NNN} | 0/{N} | - | - | - | - | Pending |
```

## Step 7: Update Specs Index

`.vibecmmi/docs/specs/index.md`를 **Read → Edit으로 갱신** (새 Spec 추가):

```markdown
| SPEC-{NNN} | {Feature Name} | {N} | {N} | Pending | SPEC-{NNN}/ |
```

## Step 8: Post-Write Verification

생성된 모든 파일 확인:
```bash
ls .vibecmmi/docs/specs/SPEC-{NNN}/
ls .vibecmmi/docs/traceability/SPEC-{NNN}.md
```

index.md들이 동기화되어 있는지 확인:
- `specs/index.md`에 새 Spec 등록 확인
- `traceability/index.md`에 새 Spec 등록 확인

## Step 9: Report & Next Steps

```
✅ SPEC-{NNN}: {Feature Name}

Spec: .vibecmmi/docs/specs/SPEC-{NNN}/spec.md
  - {N} Acceptance Criteria defined

WBS: .vibecmmi/docs/specs/SPEC-{NNN}/tasks.md
  - {N} tasks identified ({N} parallel opportunities)

Traceability: .vibecmmi/docs/traceability/SPEC-{NNN}.md

Next steps:
  1. Review the spec and tasks — adjust if needed
  2. Design phase: create interface contracts
  3. Implement: /vibecmmi-implement SPEC-{NNN}
```

## Important Notes
- **Always check scope first** — don't spec features outside `.vibecmmi/SCOPE.md`
- **Write for AI implementation** — avoid vague language
- **One spec = one independently deployable feature**
- **기존 파일 처리: 갱신(UPDATE)** — Read → Edit, 전체 덮어쓰기 금지
