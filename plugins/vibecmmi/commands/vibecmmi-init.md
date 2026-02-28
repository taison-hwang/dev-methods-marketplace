---
name: vibecmmi-init
description: Initialize a VibeCMMI project. Creates .vibecmmi/ directory with methodology docs, templates, and configuration.
---

# /vibecmmi-init

Initialize a project with the VibeCMMI methodology.
All VibeCMMI-related files are stored under the `.vibecmmi/` directory.

## Tasks

### 1. Gather Project Requirements

Before anything else, have a conversation with the user to understand the project:

**Step 1-1: Ask project basics**
Ask the user for:
- Project name
- Project purpose (1-2 sentences)
- Target users / audience
- Key features (3-5 bullet points)

**Step 1-2: Analyze requirements and recommend tech stack**

Based on the gathered requirements, **YOU (Claude) analyze** the project needs and **recommend** a full tech stack. Consider:
- Project type (SPA, SSR, API-only, full-stack, mobile, CLI, etc.)
- Scale expectations (startup MVP vs enterprise)
- Real-time needs, data complexity, deployment targets
- Modern best practices and ecosystem maturity
- If existing code is present, analyze `package.json`, `requirements.txt`, `go.mod`, `Cargo.toml`, etc. to inform recommendations

Present recommendations using `AskUserQuestion` with **4 questions** (one per stack category):

1. **Frontend** — provide 2-3 options. First = recommended with "(Recommended)" suffix. If not needed, skip and note "N/A".
2. **Backend** — provide 2-3 options with framework + language.
3. **Database** — provide 2-3 options with ORM/driver.
4. **Deployment** — provide 2-3 options with hosting + CI/CD.

Each option's `description` should explain WHY it fits the project requirements.

Example for a real-time collaboration app:
- Frontend: "Next.js App Router (Recommended)" / "Remix" / "SvelteKit"
- Backend: "Node.js + tRPC (Recommended)" / "Node.js + Express" / "Go + Fiber"
- Database: "PostgreSQL + Prisma (Recommended)" / "MongoDB + Mongoose" / "Supabase (BaaS)"
- Deployment: "Vercel + Railway (Recommended)" / "AWS (ECS + RDS)" / "Docker + Fly.io"

If the project doesn't need a particular layer (e.g., no frontend for a CLI tool, no DB for a static site), skip that category entirely in the AskUserQuestion and note it as "N/A" in the final summary.

**Step 1-3: Confirm final selections**

After the user selects options, summarize the complete project profile and tech stack. Get final confirmation before proceeding to file generation.

### 2. Create Directory Structure
```bash
mkdir -p .vibecmmi/contracts
mkdir -p .vibecmmi/hooks
mkdir -p .vibecmmi/docs/{adr,specs,car,metrics}
mkdir -p tests
```

Resulting structure:
```
my-project/
├── CLAUDE.md                         ← Project root (required by Claude Code)
├── .vibecmmi/                        ← VibeCMMI dedicated folder
│   ├── SCOPE.md                      ← Project scope (filled from Step 1)
│   ├── CONVENTIONS.md                ← Coding standards (tailored to chosen stack)
│   ├── contracts/                    ← Interface contracts (⚠️ Architect only)
│   ├── hooks/                        ← Hook scripts (copied from plugin)
│   │   ├── protect-contracts.py
│   │   ├── enforce-commit-format.py
│   │   ├── verify-baseline-gate.py
│   │   └── log-agent-metrics.py
│   └── docs/
│       ├── architecture.md           ← System architecture
│       ├── traceability.md           ← Traceability matrix
│       ├── risk-register.md          ← Risk register
│       ├── file-ownership.md         ← File ownership map
│       ├── adr/                      ← Architecture Decision Records
│       │   ├── ADR-001-tech-stack-selection.md
│       │   └── template.md
│       ├── specs/                    ← Feature Specs
│       │   └── template.md
│       ├── car/                      ← Root Cause Analysis
│       ├── metrics/                  ← Metrics data
│       ├── ver-report-*.md           ← VER reports
│       └── val-report-*.md           ← VAL reports
├── src/                              ← Source code (unchanged)
└── tests/                            ← Test code
```

### 3. Install Hook Scripts

Copy the 4 hook scripts from the plugin's `scripts/` directory into the project's `.vibecmmi/hooks/` directory.

The following files must be created in `.vibecmmi/hooks/`:

| Script | Purpose | Hook Event |
|--------|---------|------------|
| `protect-contracts.py` | Denies Write/Edit to `.vibecmmi/contracts/` unless agent is Architect | PreToolUse (Write\|Edit) |
| `enforce-commit-format.py` | Warns if `git commit` is missing `[vibe]`, `spec:`, `issue:` tags | PostToolUse (Bash) |
| `verify-baseline-gate.py` | Blocks `git tag` if VER/VAL reports are missing or have failures | PreToolUse (Bash) |
| `log-agent-metrics.py` | Logs agent stop events to `.vibecmmi/docs/metrics/agent-activity.log` | Stop / SubagentStop |

**How to copy**: Read each script from the plugin source (this plugin's `scripts/` directory) and write the identical content into `.vibecmmi/hooks/`. Do NOT modify the script contents.

After copying, verify all 4 files exist:
```bash
ls -la .vibecmmi/hooks/
# Expected: protect-contracts.py, enforce-commit-format.py, verify-baseline-gate.py, log-agent-metrics.py
```

### 4. Generate Required Documents (from gathered requirements)

Using the information from Step 1, generate these documents. **Do not ask the user again** — use the already-gathered data.

- **.vibecmmi/SCOPE.md**: Fill in the template with project name, purpose, features, target users, constraints from Step 1
- **.vibecmmi/CONVENTIONS.md**: Generate coding conventions **tailored to the selected tech stack**:
  - If Python backend → Python naming (snake_case functions, 4-space indent, type hints, etc.)
  - If Go backend → Go conventions (exported names, error handling, gofmt, etc.)
  - If Rust → Rust conventions (ownership patterns, clippy rules, etc.)
  - If Next.js frontend → App Router conventions, Server Components rules, etc.
  - If Vue/Svelte → their respective conventions
  - If no frontend → omit frontend section entirely
  - If no database → omit database section entirely
  - Always include: General Rules, AI Coding Rules, Security Rules, Forbidden Patterns
- **.vibecmmi/docs/architecture.md**: Generate initial architecture based on chosen stack
- **.vibecmmi/docs/traceability.md**: Empty traceability matrix template
- **.vibecmmi/docs/risk-register.md**: Pre-fill with risks relevant to the chosen stack
- **.vibecmmi/docs/file-ownership.md**: Generate ownership map **matching the chosen stack's directory structure**
- **.vibecmmi/docs/adr/ADR-001-tech-stack-selection.md**: Auto-generate from the tech stack selection process (context, alternatives considered, decision, consequences)
- **.vibecmmi/docs/adr/template.md**: ADR template for future decisions
- **.vibecmmi/docs/specs/template.md**: Feature Spec template

### 5. Update CLAUDE.md

Add VibeCMMI section to existing CLAUDE.md using the template, with **actual tech stack values** (not placeholders):
- 5 core rules (with `.vibecmmi/` paths)
- Default file ownership rules (matching chosen stack)
- Agent list
- Tech stack reference (filled with actual selections from Step 1)

### 6. Report Completion
```
✅ VibeCMMI project initialized!

Tech Stack:
- Frontend: [selected or N/A]
- Backend: [selected]
- Database: [selected or N/A]
- Deployment: [selected]

Created files:
- .vibecmmi/SCOPE.md — Project scope
- .vibecmmi/CONVENTIONS.md — Coding standards (tailored to [stack])
- .vibecmmi/hooks/ — 4 hook scripts installed
- .vibecmmi/docs/architecture.md — Initial architecture
- .vibecmmi/docs/traceability.md — Traceability matrix
- .vibecmmi/docs/risk-register.md — Risk register (with stack-specific risks)
- .vibecmmi/docs/file-ownership.md — File ownership map
- .vibecmmi/docs/adr/ADR-001-tech-stack-selection.md — Tech stack decision record
- .vibecmmi/contracts/ (empty, ready for Architect)
- CLAUDE.md (VibeCMMI section added)

Next steps:
1. Review .vibecmmi/SCOPE.md and adjust if needed
2. Review .vibecmmi/CONVENTIONS.md for team preferences
3. Say "add a feature" to start the VibeCMMI workflow
```

## Notes
- Never overwrites existing files
- Safe to run on existing projects
- CLAUDE.md preserves existing content, adds VibeCMMI section only
- Do NOT add `.vibecmmi/` to `.gitignore` — it should be shared with the team
- The first ADR (ADR-001) is automatically created to record the tech stack decision
- If the project already has code, analyze existing code to make smarter recommendations
- Hook scripts in `.vibecmmi/hooks/` are referenced by `hooks.json` via `$CLAUDE_PROJECT_DIR/.vibecmmi/hooks/`
