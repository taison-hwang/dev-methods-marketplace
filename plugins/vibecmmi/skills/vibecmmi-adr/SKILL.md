---
name: vibecmmi-adr
description: >
  기술 의사결정을 ADR(Architecture Decision Record)로 기록합니다.
  Use this whenever a technical decision needs to be documented — choosing a library or framework,
  changing architecture patterns, selecting a database, making API design choices, security decisions,
  or any "we chose X over Y because..." moment. Also triggers for: "기술 결정 기록해줘",
  "왜 이걸 선택했지?", "ADR 작성", "기술 스택 변경 기록", "대안 비교",
  "document a decision", "record why we chose", or discussions about technology trade-offs.
---

# Write an Architecture Decision Record (ADR)

Record a technical decision so the team (and future you) understands what was chosen, why, and what the trade-offs are.

> **Document I/O Rules**: 모든 문서 읽기/쓰기는 `../../references/document-io-rules.md`의 공통 규칙을 따른다.
> 핵심: adr/ 디렉토리에 index.md 필수, 기존 파일은 갱신(UPDATE), 쓰기 후 검증.

## When to Write an ADR

- Adopting a new library or framework
- Changing an architecture pattern
- Selecting a database or infrastructure
- Making API design decisions
- Security-related choices
- Changing `.vibecmmi/contracts/`

## Step 1: Understand the Decision

Determine what decision needs to be recorded. If the user hasn't stated it clearly, ask:
- What problem are you solving?
- What options did you consider?
- Why did you choose this one?

## Step 2: Find the Next ADR Number

```bash
ls .vibecmmi/docs/adr/ADR-*.md 2>/dev/null | sort -t'-' -k2 -n | tail -1
```

Increment from the highest number. If none exist, start at ADR-002 (ADR-001 is typically the tech stack selection from project init).

## Step 3: Write the ADR

Create `.vibecmmi/docs/adr/ADR-{NNN}-{slug}.md` with this structure:

```markdown
# ADR-{NNN}: {Decision Title}

## Status
Proposed
<!-- Proposed | Accepted | Deprecated | Superseded by ADR-XXX -->

## Context
{What's the situation? What problem needs solving? What constraints exist?
Include relevant technical details and business context.}

## Alternatives Considered

### Alternative 1: {Name}
- **Description**: {what is it}
- **Pros**: {advantages}
- **Cons**: {disadvantages}
- **Cost/Complexity**: {assessment}

### Alternative 2: {Name}
- **Description**: {what is it}
- **Pros**: {advantages}
- **Cons**: {disadvantages}
- **Cost/Complexity**: {assessment}

## Decision
**{Chosen alternative}** adopted.
Rationale: {specific reasons — include benchmarks, team experience, ecosystem maturity,
or other concrete evidence. "Better" or "more popular" is not enough.}

## Consequences

### Positive
- {expected benefits}

### Negative / Trade-offs
- {accepted downsides — be honest, every choice has trade-offs}

### Follow-up Actions
- {what needs to happen as a result of this decision}
```

## Rules for Good ADRs

These rules exist because biased or vague ADRs are worse than no ADR at all — they give false confidence in poorly-examined decisions.

- **Minimum 2 alternatives** — there's always at least "do nothing" as an alternative
- **Pros AND cons for every option** — prevents rubber-stamping a predetermined choice
- **Specific rationale with evidence** — benchmarks, team expertise, ecosystem maturity, cost estimates
- **Honest about negatives** — acknowledging trade-offs builds trust and helps future reviewers
- **Update superseded ADRs** — if this replaces a previous decision, mark the old ADR as "Superseded by ADR-{NNN}"

## Step 4: Update ADR Index

`.vibecmmi/docs/adr/index.md`를 **Read → Edit으로 갱신** (새 ADR 행 추가).
파일이 없으면 Write로 새로 생성한다.

## Step 5: Post-Write Verification

```bash
ls .vibecmmi/docs/adr/ADR-{NNN}-*.md
```
- 파일 존재 확인
- index.md에 새 ADR이 등록되어 있는지 확인

## Step 6: Update Traceability

If this ADR relates to a specific spec, 해당 Spec의 추적성 파일(`.vibecmmi/docs/traceability/SPEC-{NNN}.md`)을 Read → Edit으로 갱신한다.
