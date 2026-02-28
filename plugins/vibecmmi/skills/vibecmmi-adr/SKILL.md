---
name: vibecmmi-adr
description: >
  Architecture Decision Record writing procedure.
  Records technical decisions in Context-Alternatives-Decision-Consequences structure.
---

# VibeCMMI ADR Writing Procedure

Guide for creating Architecture Decision Records.

## When to Write an ADR
- New library/framework adoption
- Architecture pattern change
- Database/infrastructure selection
- API design decisions
- Security decisions
- Contract changes

## Template — `.vibecmmi/docs/adr/ADR-{NNN}-{slug}.md`

```markdown
# ADR-{NNN}: {Decision Title}

## Status
Proposed
<!-- Proposed | Accepted | Deprecated | Superseded by ADR-XXX -->

## Context
{Background, problem, current state, constraints, requirements}

## Alternatives Considered

### Alternative 1: {Name}
- **Description**: {description}
- **Pros**: {pros}
- **Cons**: {cons}
- **Cost/Complexity**: {assessment}

### Alternative 2: {Name}
- **Description**: {description}
- **Pros**: {pros}
- **Cons**: {cons}
- **Cost/Complexity**: {assessment}

## Decision
**{Chosen alternative}** adopted.
Rationale: {specific reasons with quantitative evidence where possible}

## Consequences
### Positive
- {expected benefits}

### Negative / Trade-offs
- {accepted downsides}

### Follow-up Actions
- {required next steps}
```

## Rules
1. **Minimum 2 alternatives** — "No other option" is insufficient
2. **Pros AND cons for each** — Prevent bias
3. **Specific rationale** — "Better" is insufficient; include evidence
4. **Honest about negatives** — Acknowledge trade-offs
5. **Update superseded ADRs** — Maintain decision history
