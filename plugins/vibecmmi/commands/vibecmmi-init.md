---
name: vibecmmi-init
description: VibeCMMI 프로젝트를 초기화합니다. .vibecmmi/ 디렉터리를 생성하고 방법론 문서, 템플릿, 설정 파일을 구성합니다.
---

# /vibecmmi-init

VibeCMMI 방법론으로 프로젝트를 초기화합니다.
모든 VibeCMMI 관련 파일은 `.vibecmmi/` 디렉터리에 저장됩니다.

## 작업 목록

### 1. 프로젝트 요구사항 수집

무엇보다 먼저, 사용자와 대화를 통해 프로젝트를 파악합니다:

**Step 1-1: 프로젝트 기본 정보 질문**
사용자에게 다음을 질문합니다:
- 프로젝트 이름
- 프로젝트 목적 (1-2문장)
- 대상 사용자 / 타겟
- 핵심 기능 (3-5개 항목)

**Step 1-2: 요구사항 분석 및 기술 스택 추천**

수집한 요구사항을 바탕으로, **AI(Claude)가 직접 분석**하여 전체 기술 스택을 **추천**합니다. 고려 사항:
- 프로젝트 유형 (SPA, SSR, API-only, full-stack, mobile, CLI 등)
- 규모 예상 (스타트업 MVP vs 엔터프라이즈)
- 실시간 요구사항, 데이터 복잡도, 배포 대상
- 최신 모범 사례 및 생태계 성숙도
- 기존 코드가 있는 경우, `package.json`, `requirements.txt`, `go.mod`, `Cargo.toml` 등을 분석하여 추천에 반영

`AskUserQuestion`을 사용하여 **4가지 질문** (스택 카테고리별 1개)으로 추천을 제시합니다:

1. **Frontend** — 2-3개 옵션 제공. 첫 번째 = 추천 항목에 "(Recommended)" 접미사 추가. 불필요 시 건너뛰고 "N/A"로 표기.
2. **Backend** — 프레임워크 + 언어로 2-3개 옵션 제공.
3. **Database** — ORM/드라이버 포함 2-3개 옵션 제공.
4. **Deployment** — 호스팅 + CI/CD로 2-3개 옵션 제공.

각 옵션의 `description`에는 해당 옵션이 프로젝트 요구사항에 **왜 적합한지** 설명합니다.

실시간 협업 앱 예시:
- Frontend: "Next.js App Router (Recommended)" / "Remix" / "SvelteKit"
- Backend: "Node.js + tRPC (Recommended)" / "Node.js + Express" / "Go + Fiber"
- Database: "PostgreSQL + Prisma (Recommended)" / "MongoDB + Mongoose" / "Supabase (BaaS)"
- Deployment: "Vercel + Railway (Recommended)" / "AWS (ECS + RDS)" / "Docker + Fly.io"

프로젝트에 특정 레이어가 필요 없는 경우 (예: CLI 도구의 Frontend, 정적 사이트의 DB), 해당 카테고리를 AskUserQuestion에서 생략하고 최종 요약에 "N/A"로 표기합니다.

**Step 1-3: 최종 선택 확인**

사용자가 옵션을 선택한 후, 전체 프로젝트 프로필과 기술 스택을 요약합니다. 파일 생성에 앞서 최종 확인을 받습니다.

### 2. 디렉터리 구조 생성
```bash
mkdir -p .vibecmmi/contracts
mkdir -p .vibecmmi/hooks
mkdir -p .vibecmmi/docs/{adr,specs,car,metrics}
mkdir -p tests
```

생성되는 구조:
```
my-project/
├── CLAUDE.md                         ← 프로젝트 루트 (Claude Code 필수)
├── .vibecmmi/                        ← VibeCMMI 전용 폴더
│   ├── SCOPE.md                      ← 프로젝트 범위 (Step 1에서 작성)
│   ├── CONVENTIONS.md                ← 코딩 표준 (선택한 스택에 맞게 작성)
│   ├── contracts/                    ← 인터페이스 계약서 (⚠️ Architect 전용)
│   ├── hooks/                        ← Hook 스크립트 (플러그인에서 복사)
│   │   ├── protect-contracts.py
│   │   ├── enforce-commit-format.py
│   │   ├── verify-baseline-gate.py
│   │   └── log-agent-metrics.py
│   └── docs/
│       ├── architecture.md           ← 시스템 아키텍처
│       ├── traceability.md           ← 추적성 매트릭스
│       ├── risk-register.md          ← 리스크 등록부
│       ├── file-ownership.md         ← 파일 소유권 맵
│       ├── adr/                      ← Architecture Decision Records
│       │   ├── ADR-001-tech-stack-selection.md
│       │   └── template.md
│       ├── specs/                    ← Feature Specs
│       │   └── template.md
│       ├── car/                      ← 근본원인 분석
│       ├── metrics/                  ← 메트릭 데이터
│       ├── ver-report-*.md           ← VER 보고서
│       └── val-report-*.md           ← VAL 보고서
├── src/                              ← 소스 코드 (변경 없음)
└── tests/                            ← 테스트 코드
```

### 3. Hook 스크립트 설치

플러그인의 `scripts/` 디렉터리에서 4개의 Hook 스크립트를 프로젝트의 `.vibecmmi/hooks/` 디렉터리로 복사합니다.

`.vibecmmi/hooks/`에 다음 파일들이 생성되어야 합니다:

| 스크립트 | 용도 | Hook 이벤트 |
|----------|------|-------------|
| `protect-contracts.py` | Agent가 Architect가 아닌 경우 `.vibecmmi/contracts/`에 대한 Write/Edit 거부 | PreToolUse (Write\|Edit) |
| `enforce-commit-format.py` | `git commit`에 `[vibe]`, `spec:`, `issue:` 태그가 누락된 경우 경고 | PostToolUse (Bash) |
| `verify-baseline-gate.py` | VER/VAL 보고서가 누락되었거나 실패가 있는 경우 `git tag` 차단 | PreToolUse (Bash) |
| `log-agent-metrics.py` | Agent 중지 이벤트를 `.vibecmmi/docs/metrics/agent-activity.log`에 기록 | Stop / SubagentStop |

**복사 방법**: 플러그인 소스(이 플러그인의 `scripts/` 디렉터리)에서 각 스크립트를 읽어 동일한 내용을 `.vibecmmi/hooks/`에 작성합니다. 스크립트 내용은 **절대 수정하지 마세요**.

복사 후 4개 파일이 모두 존재하는지 확인합니다:
```bash
ls -la .vibecmmi/hooks/
# 예상 결과: protect-contracts.py, enforce-commit-format.py, verify-baseline-gate.py, log-agent-metrics.py
```

### 4. 필수 문서 생성 (수집된 요구사항 기반)

Step 1에서 수집한 정보를 사용하여 다음 문서를 생성합니다. **사용자에게 다시 질문하지 마세요** — 이미 수집된 데이터를 활용합니다.

- **.vibecmmi/SCOPE.md**: Step 1에서 얻은 프로젝트 이름, 목적, 기능, 대상 사용자, 제약사항으로 템플릿 작성
- **.vibecmmi/CONVENTIONS.md**: **선택한 기술 스택에 맞춘** 코딩 규약 생성:
  - Python 백엔드인 경우 → Python 네이밍 규약 (snake_case 함수명, 4칸 들여쓰기, type hints 등)
  - Go 백엔드인 경우 → Go 규약 (exported names, error handling, gofmt 등)
  - Rust인 경우 → Rust 규약 (ownership 패턴, clippy 규칙 등)
  - Next.js 프론트엔드인 경우 → App Router 규약, Server Components 규칙 등
  - Vue/Svelte인 경우 → 각각의 프레임워크 규약
  - 프론트엔드가 없는 경우 → 프론트엔드 섹션 생략
  - 데이터베이스가 없는 경우 → 데이터베이스 섹션 생략
  - 항상 포함: 일반 규칙, AI 코딩 규칙, 보안 규칙, 금지 패턴
- **.vibecmmi/docs/architecture.md**: 선택한 스택 기반 초기 아키텍처 생성
- **.vibecmmi/docs/traceability.md**: 빈 추적성 매트릭스 템플릿
- **.vibecmmi/docs/risk-register.md**: 선택한 스택 관련 리스크 사전 작성
- **.vibecmmi/docs/file-ownership.md**: **선택한 스택의 디렉터리 구조에 맞는** 소유권 맵 생성
- **.vibecmmi/docs/adr/ADR-001-tech-stack-selection.md**: 기술 스택 선정 과정에서 자동 생성 (배경, 검토한 대안, 결정, 결과)
- **.vibecmmi/docs/adr/template.md**: 향후 결정을 위한 ADR 템플릿
- **.vibecmmi/docs/specs/template.md**: Feature Spec 템플릿

### 5. CLAUDE.md 업데이트

템플릿을 사용하여 기존 CLAUDE.md에 VibeCMMI 섹션을 추가합니다. **실제 기술 스택 값**을 사용합니다 (플레이스홀더가 아닌):
- 5가지 핵심 규칙 (`.vibecmmi/` 경로 포함)
- 기본 파일 소유권 규칙 (선택한 스택에 맞게)
- Agent 목록
- 기술 스택 참조 (Step 1에서 선택한 실제 값으로 채움)

### 6. 완료 보고
```
✅ VibeCMMI 프로젝트가 초기화되었습니다!

기술 스택:
- Frontend: [선택한 항목 또는 N/A]
- Backend: [선택한 항목]
- Database: [선택한 항목 또는 N/A]
- Deployment: [선택한 항목]

생성된 파일:
- .vibecmmi/SCOPE.md — 프로젝트 범위
- .vibecmmi/CONVENTIONS.md — 코딩 표준 ([스택]에 맞게 작성)
- .vibecmmi/hooks/ — 4개 Hook 스크립트 설치됨
- .vibecmmi/docs/architecture.md — 초기 아키텍처
- .vibecmmi/docs/traceability.md — 추적성 매트릭스
- .vibecmmi/docs/risk-register.md — 리스크 등록부 (스택별 리스크 포함)
- .vibecmmi/docs/file-ownership.md — 파일 소유권 맵
- .vibecmmi/docs/adr/ADR-001-tech-stack-selection.md — 기술 스택 결정 기록
- .vibecmmi/contracts/ (빈 폴더, Architect 준비 완료)
- CLAUDE.md (VibeCMMI 섹션 추가됨)

다음 단계:
1. .vibecmmi/SCOPE.md를 검토하고 필요 시 수정하세요
2. .vibecmmi/CONVENTIONS.md를 팀 선호에 맞게 검토하세요
3. "기능 추가해 줘"라고 말하면 VibeCMMI 워크플로우가 시작됩니다
```

## 참고사항
- 기존 파일을 덮어쓰지 않습니다
- 기존 프로젝트에서도 안전하게 실행 가능합니다
- CLAUDE.md는 기존 내용을 보존하고 VibeCMMI 섹션만 추가합니다
- `.vibecmmi/`를 `.gitignore`에 추가하지 **마세요** — 팀과 공유해야 합니다
- 첫 번째 ADR (ADR-001)은 기술 스택 결정을 기록하기 위해 자동 생성됩니다
- 프로젝트에 기존 코드가 있는 경우, 기존 코드를 분석하여 더 적합한 추천을 합니다
- `.vibecmmi/hooks/`의 Hook 스크립트는 `hooks.json`에서 `$CLAUDE_PROJECT_DIR/.vibecmmi/hooks/` 경로로 참조됩니다
