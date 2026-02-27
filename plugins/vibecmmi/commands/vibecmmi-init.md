---
name: vibecmmi-init
description: Initialize a VibeCMMI project. Creates required directories, template files, and configuration.
---

# /vibecmmi-init

Initialize a project with the VibeCMMI methodology.

## Tasks

### 1. Create Directory Structure
```bash
mkdir -p contracts
mkdir -p docs/{adr,specs,car,metrics}
mkdir -p tests
```

### 2. Generate Required Documents (if not present)

- **SCOPE.md**: Ask the human for project name, purpose, and feature scope
- **CONVENTIONS.md**: Detect tech stack (package.json, etc.) and generate matching rules
- **docs/architecture.md**: Analyze existing code or create empty template
- **docs/traceability.md**: Empty traceability matrix template
- **docs/risk-register.md**: Empty risk register template
- **docs/file-ownership.md**: Empty file ownership map template
- **docs/adr/template.md**: ADR template
- **docs/specs/template.md**: Feature Spec template

### 3. Update CLAUDE.md
Add VibeCMMI section to existing CLAUDE.md:
- 5 core rules
- Default file ownership rules
- Agent list
- Tech stack reference

### 4. Report Completion
```
✅ VibeCMMI project initialized!

Created files:
- SCOPE.md, CONVENTIONS.md
- docs/architecture.md, traceability.md, risk-register.md, file-ownership.md
- docs/adr/template.md, docs/specs/template.md
- contracts/ (empty directory)

Next steps:
1. Review and finalize SCOPE.md
2. Say "add a feature" to start the VibeCMMI workflow
```

## Notes
- Never overwrites existing files
- Safe to run on existing projects
- CLAUDE.md preserves existing content, adds VibeCMMI section only
