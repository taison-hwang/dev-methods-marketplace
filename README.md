# Dev Methods Marketplace

> Development methodologies for AI-assisted software engineering — Claude Code Plugin Marketplace
>
> A curated collection of methodology plugins, starting with VibeCMMI.

## Quick Start (3 Steps)

### Step 1: Add the marketplace
```bash
# In Claude Code
/plugin marketplace add taison-hwang/dev-methods-marketplace
```

### Step 2: Install the plugin
```bash
/plugin install vibecmmi@dev-methods-marketplace
```

### Step 3: Start building
```bash
# Option A: Full lifecycle (init → spec → design → implement → verify → release)
"Todo 앱을 VibeCMMI로 만들어줘"

# Option B: Initialize only
/vibecmmi-init
```

That's it! The `vibecmmi-run` orchestrator handles the entire workflow automatically.

---

## Available Plugins

### vibecmmi (v1.2.0)
A lightweight CMMI-inspired framework reimagined for AI-assisted development.
9 specialized agents, 9 skills, 7-phase automated SDLC.

| Component | Count | Contents |
|-----------|-------|----------|
| **Skills** | 9 | `vibecmmi-run` (orchestrator), `vibecmmi-init`, `vibecmmi-spec`, `vibecmmi-adr`, `vibecmmi-ver`, `vibecmmi-val`, `vibecmmi-trace`, `vibecmmi-baseline`, `vibecmmi-car` |
| **Agents** | 9 | Planner, Spec Writer, Architect, Developer, Tester, Security Auditor, Reviewer, Metrics, Deployer |
| **Commands** | 3 | `/vibecmmi-init`, `/vibecmmi-status`, `/vibecmmi-implement` |
| **Hooks** | 4 | Contract protection, commit format, baseline verification, metrics logging |
| **Templates** | 8 | CLAUDE.md, SCOPE.md, CONVENTIONS.md, Spec, ADR, Risk Register, etc. |
| **References** | 1 | Document I/O Rules (shared across all skills) |

### Skills Workflow

```
vibecmmi-run (orchestrator) — single request, full lifecycle
    │
    ├─ Phase 1: INIT ──────── vibecmmi-init
    │   Project setup, tech stack, hooks, docs
    │
    ├─ Phase 2: SPECIFY ───── vibecmmi-spec
    │   Requirements → Spec → WBS → Issues → Traceability
    │
    ├─ Phase 3: DESIGN
    │   Contracts, ADR (vibecmmi-adr), file ownership
    │
    ├─ Phase 4: IMPLEMENT
    │   Code following WBS dependency order + contracts
    │
    ├─ Phase 5: VERIFY ────── vibecmmi-ver + vibecmmi-val
    │   Type check, lint, tests, build, AC validation
    │
    ├─ Phase 6: TRACE ─────── vibecmmi-trace
    │   Full chain audit: Spec ↔ Issue ↔ Code ↔ Test
    │
    └─ Phase 7: RELEASE ───── vibecmmi-baseline
        Baseline gate → version → tag

    vibecmmi-car: Root cause analysis (on-demand)
```

Each skill can also be used independently:
- "코드 검증해줘" → `vibecmmi-ver` triggers
- "추적성 확인해줘" → `vibecmmi-trace` triggers
- "이 버그 왜 자꾸 생겨?" → `vibecmmi-car` triggers

### Document I/O Rules

All skills follow shared document management rules (`references/document-io-rules.md`):

- **150-line max** per file — auto-split with index.md when exceeded
- **Collection directories** (specs, adr, car, traceability) always have `index.md`
- **Read protocol**: index.md first → read only needed sections
- **Write protocol**: existing files are **updated** (Read → Edit), never overwritten
- **Post-write verification**: existence + content + index sync check

### Project Structure After Init

```
my-project/
├── CLAUDE.md
├── .vibecmmi/
│   ├── SCOPE.md
│   ├── CONVENTIONS.md          ← Tailored to your tech stack
│   ├── contracts/              ← Interface types (Architect only)
│   ├── hooks/                  ← 4 automation scripts
│   └── docs/
│       ├── architecture.md
│       ├── specs/
│       │   ├── index.md
│       │   └── SPEC-001/
│       │       ├── index.md
│       │       ├── spec.md     ← Requirements + ACs
│       │       └── tasks.md    ← WBS task breakdown
│       ├── traceability/
│       │   ├── index.md        ← Overall coverage summary
│       │   └── SPEC-001.md     ← Per-spec traceability
│       ├── adr/
│       │   ├── index.md
│       │   └── ADR-001-*.md
│       ├── car/
│       │   └── index.md
│       ├── risk-register.md
│       ├── file-ownership.md
│       └── metrics/
│           └── index.md
├── src/
└── tests/
```

---

## Tech Stack Support

VibeCMMI auto-detects and adapts to your project's tech stack:

| Stack | Type Check | Lint | Test | Build |
|-------|-----------|------|------|-------|
| TypeScript/Node.js | `tsc --noEmit` | `eslint` | `vitest` / `jest` | `npm run build` |
| Python | `mypy` / `pyright` | `ruff` / `flake8` | `pytest` | `python -m py_compile` |
| Go | `go vet` | `golangci-lint` | `go test` | `go build` |
| Rust | `cargo check` | `cargo clippy` | `cargo test` | `cargo build` |

---

## Marketplace Management

```bash
# List marketplaces
/plugin marketplace list

# Update (pull latest versions)
/plugin marketplace update dev-methods-marketplace

# Remove marketplace
/plugin marketplace remove dev-methods-marketplace

# Uninstall plugin
/plugin uninstall vibecmmi@dev-methods-marketplace
```

---

## Prerequisites

- Claude Code installed and running
- Git
- Language runtime for your project (Node.js, Python, Go, etc.)

### Enable Agent Teams (optional)
For parallel FE+BE implementation:
```json
// .claude/settings.json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"
  }
}
```

---

## Marketplace Structure

```
dev-methods-marketplace/
├── plugins/
│   └── vibecmmi/
│       ├── .claude-plugin/plugin.json
│       ├── agents/           ← 9 agent definitions
│       ├── skills/           ← 9 skills (including orchestrator)
│       ├── commands/         ← 3 slash commands
│       ├── hooks/            ← Hook event configuration
│       ├── scripts/          ← Hook scripts
│       ├── templates/        ← Project document templates
│       ├── references/       ← Shared rules (Document I/O)
│       └── README.md
└── README.md
```

---

## License

MIT

---

*VibeCMMI v1.2 — "One request, full lifecycle. The methodology guides the AI, the AI delivers the product."*
