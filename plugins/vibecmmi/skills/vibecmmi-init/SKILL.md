---
name: vibecmmi-init
description: >
  VibeCMMI 프로젝트 초기화 및 새 프로젝트 생성. .vibecmmi/ 디렉토리 구조, 프로젝트 스코프,
  코딩 컨벤션, 아키텍처 문서, 품질 게이트 훅을 자동으로 생성합니다.
  Use this whenever someone asks to create a new project, start a project, initialize VibeCMMI,
  scaffold an application, set up a development environment, or bootstrap a codebase.
  Triggers for: "프로젝트 만들어줘", "새 프로젝트", "프로젝트 초기화", "개발 시작",
  "프로젝트 셋업", "create project", "init project", or any project setup request.
  Also use /vibecmmi-init command for explicit invocation.
---

# VibeCMMI Project Initialization

Set up a new project with the VibeCMMI lightweight CMMI methodology.
Creates `.vibecmmi/` directory with all necessary documents, conventions, and quality gate hooks.

> **Document I/O Rules**: 모든 문서 읽기/쓰기는 `../../references/document-io-rules.md`의 공통 규칙을 따른다.
> 핵심: 150라인 초과 시 분할, 컬렉션에는 index.md 필수, 기존 파일은 갱신(UPDATE), 쓰기 후 검증.

## Step 1: Gather Project Information

Have a brief conversation with the user. Ask for:

1. **Project name** — identifier for the project
2. **Purpose** — what problem does it solve? (1-2 sentences)
3. **Target users** — who will use this?
4. **Key features** — 3-5 main capabilities

If the project already has code, check for existing config files (`package.json`, `requirements.txt`, `go.mod`, `Cargo.toml`, `pyproject.toml`) and use them to inform your tech stack recommendation.

## Step 2: Recommend & Confirm Tech Stack

Analyze the requirements and recommend a stack across 4 categories.
Present 2-3 options per category, marking your recommendation with "(Recommended)":

| Category | What to recommend |
|----------|-------------------|
| **Frontend** | Framework + language. Skip if CLI/API-only project. |
| **Backend** | Framework + language |
| **Database** | Database + ORM/driver. Skip if not needed. |
| **Deployment** | Hosting + CI/CD |

For each option, briefly explain why it fits this project.
Get explicit user confirmation before proceeding.

## Step 3: Create Directory Structure

```bash
mkdir -p .vibecmmi/contracts
mkdir -p .vibecmmi/hooks
mkdir -p .vibecmmi/docs/{adr,specs,car,metrics,traceability}
```

## Step 4: Install Hook Scripts

Copy the 4 hook scripts from this plugin's `scripts/` directory (relative to this skill: `../../scripts/`) into `.vibecmmi/hooks/`.

Read each script from the plugin source and write it **unchanged** to the project:

| Script | What it does |
|--------|-------------|
| `protect-contracts.py` | Locks `.vibecmmi/contracts/` — only Architect agent can modify |
| `enforce-commit-format.py` | Validates `[vibe] summary \| spec: SPEC-NNN \| issue: #N` commit format |
| `verify-baseline-gate.py` | Blocks `git tag` without VER/VAL gate approval |
| `log-agent-metrics.py` | Records agent session activity for metrics |

After copying, verify all 4 files exist:
```bash
ls .vibecmmi/hooks/
```

## Step 5: Generate Project Documents

Use the project info from Step 1 and confirmed tech stack from Step 2.
Templates are available at `../../templates/` — use them as starting points but fill in **real content, not placeholders**.

### Document I/O 규칙 적용

- 모든 컬렉션 디렉토리(specs, adr, car, traceability, metrics)에 `index.md` 생성
- 각 문서는 150라인 이하로 유지
- 파일 생성 후 반드시 Glob/ls로 존재 확인
- 기존 파일이 있으면 갱신(UPDATE), 덮어쓰기 금지

### Required files:

**`.vibecmmi/SCOPE.md`**
- Project name, purpose, target users, in-scope features (from Step 1)
- Out-of-scope items (infer reasonable boundaries)
- Success criteria and constraints

**`.vibecmmi/CONVENTIONS.md`** — Tailor rules to the chosen stack:
- Python → snake_case, Black, isort, pytest, type hints
- Go → gofmt, golint, exported naming, error wrapping patterns
- TypeScript → ESLint, Prettier, strict mode, camelCase
- React/Next.js → component naming, hook rules, Server vs Client Components
- Rust → ownership patterns, clippy rules, cargo fmt
- Skip sections entirely for unused layers
- Always include: General Rules, AI Coding Rules, Security Rules, Forbidden Patterns

**`.vibecmmi/docs/architecture.md`**
- System overview (text-based architecture diagram)
- Component descriptions matching chosen stack
- Data flow and key integration points

**`.vibecmmi/docs/traceability/index.md`** — 추적성 전체 요약 (빈 템플릿)

**`.vibecmmi/docs/risk-register.md`**
- AI-specific risks (hallucinated packages, scope creep, generated dead code)
- Stack-specific risks

**`.vibecmmi/docs/file-ownership.md`**
- Map directories to backend/frontend/shared ownership
- Match the actual directory structure of the chosen stack

**`.vibecmmi/docs/adr/index.md`** — ADR 목록 인덱스
**`.vibecmmi/docs/adr/ADR-001-tech-stack-selection.md`** — 첫 번째 ADR
**`.vibecmmi/docs/adr/template.md`** — ADR 템플릿

**`.vibecmmi/docs/specs/index.md`** — Spec 목록 인덱스
**`.vibecmmi/docs/specs/template.md`** — Spec 템플릿

**`.vibecmmi/docs/car/index.md`** — CAR 목록 인덱스 (빈 상태)

**`.vibecmmi/docs/metrics/index.md`** — 메트릭 인덱스 (빈 상태)

### 컬렉션 index.md 생성 예시

```markdown
# Feature Specs — Index

> Total: 0 specs | Last updated: {date}

| Spec | Name | ACs | Tasks | Status | Path |
|------|------|-----|-------|--------|------|
| (no specs yet) | | | | | |
```

## Step 6: Create or Update CLAUDE.md

If `CLAUDE.md` exists, **Read로 먼저 읽은 후 Edit으로 VibeCMMI 섹션만 추가/갱신**한다.
If it doesn't exist, Write로 새로 생성한다.

Include these with **actual values** (not placeholders):
- Project name and description
- Tech stack details
- 5 VibeCMMI core rules
- File ownership rules matching the chosen stack
- Reference document paths
- Available skills workflow:
  - `vibecmmi-run` → **전체 워크플로우 자동 실행** (init → spec → design → implement → verify → release)
  - `vibecmmi-init` → Project setup
  - `vibecmmi-spec` → Requirements → Spec → WBS → Issues
  - `vibecmmi-adr` → Technical decision records
  - `vibecmmi-ver` → Technical verification
  - `vibecmmi-val` → Requirements validation
  - `vibecmmi-trace` → Traceability audit
  - `vibecmmi-baseline` → Deployment readiness gate
  - `vibecmmi-car` → Root cause analysis
- Available agents and commands

## Step 7: Post-Write Verification

모든 파일 생성 후 검증:
```bash
# 전체 구조 확인
find .vibecmmi -type f | sort

# 핵심 파일 존재 확인
ls .vibecmmi/SCOPE.md .vibecmmi/CONVENTIONS.md CLAUDE.md
ls .vibecmmi/docs/specs/index.md .vibecmmi/docs/adr/index.md .vibecmmi/docs/traceability/index.md
ls .vibecmmi/hooks/*.py
```

누락된 파일이 있으면 즉시 생성한다.

## Step 8: Report & Next Steps

Show a completion summary listing all created files and next steps:
1. Review `.vibecmmi/SCOPE.md` — adjust if needed
2. Review `.vibecmmi/CONVENTIONS.md` — add team preferences
3. Start building: describe a feature to implement

## Important Notes
- 기존 파일 처리: **갱신(UPDATE)이 기본** — Read → Edit (전체 덮어쓰기 금지)
- `.vibecmmi/` should be version controlled (don't add to .gitignore)
- Safe to run on projects that already have code
- If CLAUDE.md already exists, append the VibeCMMI section without removing existing content
