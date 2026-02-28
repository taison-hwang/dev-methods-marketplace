# VibeCMMI Plugin for Claude Code

> A lightweight CMMI-inspired framework for AI-assisted software development

## Quick Start

```bash
# 1. Initialize project
/vibecmmi-init

# 2. Request a feature (VibeCMMI workflow starts automatically)
> "Add user authentication"

# 3. Check project status
/vibecmmi-status

# 4. Run implementation for a specific spec
/vibecmmi-implement SPEC-003
```

## Project Structure

After running `/vibecmmi-init`, the `.vibecmmi/` directory is created:

```
my-project/
├── CLAUDE.md                         ← VibeCMMI section auto-added
├── .vibecmmi/                        ← All methodology files
│   ├── SCOPE.md                      ← Project scope
│   ├── CONVENTIONS.md                ← Coding standards
│   ├── contracts/                    ← Interface contracts
│   ├── hooks/                        ← Hook scripts (4)
│   └── docs/
│       ├── architecture.md
│       ├── traceability.md
│       ├── risk-register.md
│       ├── file-ownership.md
│       ├── adr/                      ← Architecture Decision Records
│       ├── specs/                    ← Feature Specs
│       ├── car/                      ← Root Cause Analysis
│       └── metrics/                  ← Metrics data
├── src/
└── tests/
```

## Components

### 🤖 Agents (9)

| Agent | Role | Model | Pattern |
|-------|------|-------|---------|
| `vibecmmi-planner` | SDLC orchestration | Opus | Main session |
| `vibecmmi-spec-writer` | Requirements & specs | Sonnet | Subagent |
| `vibecmmi-architect` | Architecture & contracts | Opus | Subagent |
| `vibecmmi-developer` | Contract-compliant code | Sonnet | Subagent / Team |
| `vibecmmi-tester` | VER & VAL | Sonnet | Subagent only |
| `vibecmmi-security-auditor` | Security audit (read-only) | Sonnet | Subagent only |
| `vibecmmi-reviewer` | Code review & CAR | Opus | Subagent |
| `vibecmmi-metrics` | Metrics collection | Haiku | Subagent |
| `vibecmmi-deployer` | Baseline Gate & deploy | Sonnet | Subagent |

### 📚 Skills (5)

| Skill | Purpose |
|-------|---------|
| `vibecmmi-baseline` | Pre-deployment Baseline Gate checklist |
| `vibecmmi-adr` | Architecture Decision Record writing guide |
| `vibecmmi-ver` | Verification Gate (technical correctness) |
| `vibecmmi-val` | Validation Check (intent alignment) |
| `vibecmmi-car` | Root Cause Analysis (5 Whys) |

### ⚡ Commands (3)

| Command | Purpose |
|---------|---------|
| `/vibecmmi-init` | Initialize project (creates `.vibecmmi/`) |
| `/vibecmmi-status` | Comprehensive project status report |
| `/vibecmmi-implement SPEC-NNN` | Hybrid implementation workflow |

### 🔒 Hooks (4)

| Hook | Event | Action |
|------|-------|--------|
| `protect-contracts.py` | PreToolUse (Write/Edit) | Restrict `.vibecmmi/contracts/` to Architect |
| `enforce-commit-format.py` | PostToolUse (Bash) | Validate [vibe] commit format |
| `verify-baseline-gate.py` | PreToolUse (Bash) | Check Baseline Gate on git tag |
| `log-agent-metrics.py` | Stop / SubagentStop | Log agent activity metrics |

## SDLC Workflow

```
PLAN → SPECIFY → DESIGN → IMPLEMENT → VERIFY → DEPLOY
 │        │         │         │           │        │
 │    Subagent   Subagent  Hybrid     Subagent  Subagent
 │    (Spec +    (Arch)   (Team +    (Tester    (Deployer
 │     Arch)              Subagent)   Security   + Metrics)
 │                                    Reviewer)
 │        ▼         ▼                    ▼
 └── [Human Review] [Human Review]  [Human PR Approval]
```

## License

MIT

---

*VibeCMMI v1.1 — "The methodology guides the agents, the agents execute the methodology"*
