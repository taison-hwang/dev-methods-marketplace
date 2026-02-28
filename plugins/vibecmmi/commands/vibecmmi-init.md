---
name: vibecmmi-init
description: Initialize a VibeCMMI project. Creates .vibecmmi/ directory with methodology docs, templates, and configuration.
---

# /vibecmmi-init

Initialize a project with the VibeCMMI methodology.
All VibeCMMI-related files are stored under the `.vibecmmi/` directory.

## Tasks

### 1. Create Directory Structure
```bash
mkdir -p .vibecmmi/contracts
mkdir -p .vibecmmi/docs/{adr,specs,car,metrics}
mkdir -p tests
```

Resulting structure:
```
my-project/
├── CLAUDE.md                         ← Project root (required by Claude Code)
├── .vibecmmi/                        ← VibeCMMI dedicated folder
│   ├── SCOPE.md                      ← Project scope
│   ├── CONVENTIONS.md                ← Coding standards
│   ├── contracts/                    ← Interface contracts (⚠️ Architect only)
│   │   └── *.ts
│   └── docs/
│       ├── architecture.md           ← System architecture
│       ├── traceability.md           ← Traceability matrix
│       ├── risk-register.md          ← Risk register
│       ├── file-ownership.md         ← File ownership map
│       ├── adr/                      ← Architecture Decision Records
│       ├── specs/                    ← Feature Specs
│       ├── car/                      ← Root Cause Analysis
│       ├── metrics/                  ← Metrics data
│       ├── ver-report-*.md           ← VER reports
│       └── val-report-*.md           ← VAL reports
├── src/                              ← Source code (unchanged)
└── tests/                            ← Test code
```

### 2. Generate Required Documents (if not present)

- **.vibecmmi/SCOPE.md**: Ask the human for project name, purpose, and feature scope
- **.vibecmmi/CONVENTIONS.md**: Detect tech stack (package.json, etc.) and generate matching rules
- **.vibecmmi/docs/architecture.md**: Analyze existing code or create empty template
- **.vibecmmi/docs/traceability.md**: Empty traceability matrix template
- **.vibecmmi/docs/risk-register.md**: Empty risk register template
- **.vibecmmi/docs/file-ownership.md**: Empty file ownership map template
- **.vibecmmi/docs/adr/template.md**: ADR template
- **.vibecmmi/docs/specs/template.md**: Feature Spec template

### 3. Update CLAUDE.md
Add VibeCMMI section to existing CLAUDE.md:
- 5 core rules (with `.vibecmmi/` paths)
- Default file ownership rules
- Agent list
- Tech stack reference

### 4. Report Completion
```
✅ VibeCMMI project initialized!

Created files:
- .vibecmmi/SCOPE.md, .vibecmmi/CONVENTIONS.md
- .vibecmmi/docs/architecture.md, traceability.md, risk-register.md, file-ownership.md
- .vibecmmi/docs/adr/template.md, .vibecmmi/docs/specs/template.md
- .vibecmmi/contracts/ (empty directory)
- CLAUDE.md (VibeCMMI section added)

Next steps:
1. Review and finalize .vibecmmi/SCOPE.md
2. Say "add a feature" to start the VibeCMMI workflow
```

## Notes
- Never overwrites existing files
- Safe to run on existing projects
- CLAUDE.md preserves existing content, adds VibeCMMI section only
- Do NOT add `.vibecmmi/` to `.gitignore` — it should be shared with the team
