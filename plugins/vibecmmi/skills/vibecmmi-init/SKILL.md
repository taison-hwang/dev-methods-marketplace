---
name: vibecmmi-init
description: >
  VibeCMMI 프로젝트 초기화 및 새 프로젝트 생성. .vibecmmi/ 디렉토리 구조, 프로젝트 스코프,
  코딩 컨벤션, 아키텍처 문서, 품질 게이트 훅을 자동으로 생성합니다.
  새 프로젝트 생성, 프로젝트 시작, VibeCMMI 초기화, 애플리케이션 스캐폴딩,
  개발 환경 설정, 코드베이스 부트스트랩 요청 시 사용합니다.
  트리거: "프로젝트 만들어줘", "새 프로젝트", "프로젝트 초기화", "개발 시작",
  "프로젝트 셋업", "create project", "init project", 또는 모든 프로젝트 셋업 요청.
  명시적 호출 시 /vibecmmi-init 명령어도 사용 가능합니다.
---

# VibeCMMI 프로젝트 초기화

VibeCMMI 경량 CMMI 방법론으로 새 프로젝트를 셋업합니다.
필요한 모든 문서, 컨벤션, 품질 게이트 훅이 포함된 `.vibecmmi/` 디렉토리를 생성합니다.

> **Document I/O Rules**: 모든 문서 읽기/쓰기는 `../../references/document-io-rules.md`의 공통 규칙을 따른다.
> 핵심: 500라인 초과 시 분할, 컬렉션에는 index.md 필수, 기존 파일은 갱신(UPDATE), 쓰기 후 검증.

## 1단계: 프로젝트 정보 수집

사용자와 간단한 대화를 나눈다. 다음을 확인한다:

1. **프로젝트 이름** — 프로젝트 식별자
2. **목적** — 어떤 문제를 해결하는가? (1-2문장)
3. **대상 사용자** — 누가 사용하는가?
4. **핵심 기능** — 3-5개 주요 기능
5. **문서 언어** — 기본은 한국어. 다른 언어 원하면 확인 (English, 日本語 등)

프로젝트에 이미 코드가 있으면, 기존 설정 파일(`package.json`, `requirements.txt`, `go.mod`, `Cargo.toml`, `pyproject.toml`)을 확인하여 기술 스택 추천에 참고한다.

## 2단계: 기술 스택 추천 및 확인

요구사항을 분석하여 4개 카테고리에 걸쳐 스택을 추천한다.
카테고리당 2-3개 옵션을 제시하고, 추천 항목에 "(권장)"을 표시한다:

| 카테고리 | 추천 내용 |
|----------|-----------|
| **Frontend** | 프레임워크 + 언어. CLI/API 전용 프로젝트면 생략. |
| **Backend** | 프레임워크 + 언어 |
| **데이터베이스** | 데이터베이스 + ORM/드라이버. 필요 없으면 생략. |
| **배포** | 호스팅 + CI/CD |

각 옵션에 대해 이 프로젝트에 적합한 이유를 간략히 설명한다.
진행 전에 명시적인 사용자 확인을 받는다.

## 3단계: 디렉토리 구조 생성

```bash
mkdir -p .vibecmmi/contracts
mkdir -p .vibecmmi/hooks
mkdir -p .vibecmmi/docs/{adr,specs,car,metrics,traceability,urd,ui-concept,design,design-review,impl-plan,test-plan}
```

## 4단계: 훅 스크립트 설치

이 플러그인의 `scripts/` 디렉토리(이 스킬 기준 상대 경로: `../../scripts/`)에서 4개의 훅 스크립트를 `.vibecmmi/hooks/`로 복사한다.

플러그인 소스에서 각 스크립트를 읽고 **변경 없이** 프로젝트에 작성한다:

| 스크립트 | 기능 |
|----------|------|
| `protect-contracts.py` | `.vibecmmi/contracts/` 잠금 — Architect 에이전트만 수정 가능 |
| `enforce-commit-format.py` | `[vibe] summary \| spec: SPEC-NNN \| story: S{X.Y} \| task: T{X.Y.Z}` 커밋 형식 검증 |
| `verify-baseline-gate.py` | VER/VAL 게이트 승인 없이 `git tag` 차단 |
| `log-agent-metrics.py` | 에이전트 세션 활동을 메트릭으로 기록 |

복사 후 4개 파일 모두 존재하는지 확인:
```bash
ls .vibecmmi/hooks/
```

## 5단계: 프로젝트 문서 생성

1단계의 프로젝트 정보와 2단계에서 확인된 기술 스택을 사용한다.
템플릿은 `../../templates/`에서 사용 가능 — 출발점으로 사용하되 **플레이스홀더가 아닌 실제 내용**으로 채운다.

### Document I/O 규칙 적용

- 모든 컬렉션 디렉토리(specs, adr, car, traceability, metrics)에 `index.md` 생성
- 각 문서는 500라인 이하로 유지
- 파일 생성 후 반드시 Glob/ls로 존재 확인
- 기존 파일이 있으면 갱신(UPDATE), 덮어쓰기 금지

### 필수 파일:

**`.vibecmmi/SCOPE.md`**
- 프로젝트 이름, 목적, 대상 사용자, 범위 내 기능 (1단계에서 수집)
- 범위 외 항목 (합리적 경계 추론)
- 성공 기준 및 제약 사항

**`.vibecmmi/CONVENTIONS.md`** — 선택한 스택에 맞게 규칙 조정:
- Python → snake_case, Black, isort, pytest, type hints
- Go → gofmt, golint, exported naming, error wrapping patterns
- TypeScript → ESLint, Prettier, strict mode, camelCase
- React/Next.js → component naming, hook rules, Server vs Client Components
- Rust → ownership patterns, clippy rules, cargo fmt
- 사용하지 않는 레이어의 섹션은 완전히 생략
- 항상 포함: General Rules, AI Coding Rules, Security Rules, Forbidden Patterns

**`.vibecmmi/docs/architecture.md`**
- 시스템 개요 (텍스트 기반 아키텍처 다이어그램)
- 선택한 스택에 맞는 컴포넌트 설명
- 데이터 흐름 및 주요 통합 포인트

**`.vibecmmi/docs/traceability/index.md`** — 추적성 전체 요약 (빈 템플릿)

**`.vibecmmi/docs/risk-register.md`**
- AI 관련 위험 (환각 패키지, 스코프 크리프, 생성된 죽은 코드)
- 스택 관련 위험

**`.vibecmmi/docs/file-ownership.md`**
- 디렉토리를 backend/frontend/shared 소유권으로 매핑
- 선택한 스택의 실제 디렉토리 구조에 맞춤

**`.vibecmmi/docs/adr/index.md`** — ADR 목록 인덱스
**`.vibecmmi/docs/adr/ADR-001-tech-stack-selection.md`** — 첫 번째 ADR
**`.vibecmmi/docs/adr/template.md`** — ADR 템플릿

**`.vibecmmi/docs/specs/index.md`** — Spec 목록 인덱스
**`.vibecmmi/docs/specs/template.md`** — Spec 템플릿

**`.vibecmmi/docs/car/index.md`** — CAR 목록 인덱스 (빈 상태)

**`.vibecmmi/docs/metrics/index.md`** — 메트릭 인덱스 (빈 상태)

**`.vibecmmi/docs/urd/index.md`** — URD 인덱스 (빈 상태)
**`.vibecmmi/docs/ui-concept/index.md`** — UI 개념 설계 인덱스 (빈 상태)
**`.vibecmmi/docs/design/index.md`** — 상세 설계 인덱스 (빈 상태)
**`.vibecmmi/docs/design-review/index.md`** — 설계 리뷰 인덱스 (빈 상태)
**`.vibecmmi/docs/impl-plan/index.md`** — 구현 계획 인덱스 (빈 상태)
**`.vibecmmi/docs/test-plan/index.md`** — 테스트 계획 인덱스 (빈 상태)

### 컬렉션 index.md 생성 예시

```markdown
# Feature Spec — 인덱스

> 총: 0개 Spec | 최종 갱신: {날짜}

| Spec | 이름 | AC | 업무 | 상태 | 경로 |
|------|------|----|------|------|------|
| (아직 Spec 없음) | | | | | |
```

## 6단계: CLAUDE.md 생성 또는 갱신

`CLAUDE.md`가 존재하면, **Read로 먼저 읽은 후 Edit으로 VibeCMMI 섹션만 추가/갱신**한다.
존재하지 않으면 Write로 새로 생성한다.

다음을 **실제 값**으로 포함한다 (플레이스홀더가 아닌):
- 프로젝트 이름 및 설명
- 기술 스택 상세
- VibeCMMI 5대 핵심 규칙
- 선택한 스택에 맞는 파일 소유권 규칙
- 참조 문서 경로
- 사용 가능한 스킬 워크플로우:
  - `vibecmmi-run` → **전체 워크플로우 자동 실행** (init → spec → infra → pipeline → QA → release)
  - `vibecmmi-init` → 프로젝트 초기화
  - `vibecmmi-spec` → 요구사항 → Spec → 계층적 WBS → Issues
  - `vibecmmi-design` → 상세 설계 (4+1 View, 컴포넌트, API, 에러 처리) + 설계 리뷰 + 구현 계획
  - `vibecmmi-test-plan` → 풀스택 테스트 계획 (L1 단위/L2 통합/L3 E2E)
  - `vibecmmi-qa-gate` → 품질보증 게이트 (설계↔구현↔테스트 정합성 검증)
  - `vibecmmi-infra` → 테스트 인프라 준비 (DB, 캐시, 스토리지 등)
  - `vibecmmi-adr` → 기술 결정 기록
  - `vibecmmi-ver` → 기술 검증
  - `vibecmmi-val` → 요구사항 검증
  - `vibecmmi-trace` → 추적성 감사
  - `vibecmmi-baseline` → 배포 준비 게이트
  - `vibecmmi-car` → 근본 원인 분석
  - `vibecmmi-sync` → 문서 동기화 (수동 코드 변경 후 문서 현행화)
- 사용 가능한 에이전트 및 명령어

## 7단계: 작성 후 검증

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

## 8단계: 보고 및 다음 단계

생성된 모든 파일과 다음 단계를 포함한 완료 요약을 표시한다:
1. `.vibecmmi/SCOPE.md` 검토 — 필요 시 조정
2. `.vibecmmi/CONVENTIONS.md` 검토 — 팀 선호사항 추가
3. 구현 시작: 구현할 기능을 설명

## 중요 사항
- 기존 파일 처리: **갱신(UPDATE)이 기본** — Read → Edit (전체 덮어쓰기 금지)
- `.vibecmmi/`는 버전 관리 대상이다 (.gitignore에 추가하지 않는다)
- 이미 코드가 있는 프로젝트에서도 안전하게 실행 가능
- CLAUDE.md가 이미 존재하면 기존 내용을 제거하지 않고 VibeCMMI 섹션을 추가
