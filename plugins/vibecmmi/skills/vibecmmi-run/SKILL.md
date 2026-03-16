---
name: vibecmmi-run
description: >
  VibeCMMI 전체 워크플로우를 단일 요청으로 순차 실행하는 오케스트레이터.
  프로젝트 초기화 → 요구사항 분석 → 설계 → 구현 → 검증 → 배포 준비까지 전 과정을 자동 관리합니다.
  사용자 확인이 필요한 체크포인트에서만 멈추고, 나머지는 자동으로 진행합니다.
  Use this whenever someone wants to build a complete project or feature end-to-end,
  implement something from start to finish, or run the full development lifecycle.
  Triggers for: "이 프로젝트를 만들어줘", "이 기능을 처음부터 끝까지 구현해줘",
  "전체 프로세스 실행", "VibeCMMI로 개발해줘", "build this project",
  "implement this end to end", "run the full workflow",
  or any request to build something completely with methodology.
---

# VibeCMMI Run — Full Lifecycle Orchestrator

단일 요청으로 전체 VibeCMMI 워크플로우를 순차 실행한다.
각 Phase의 세부 절차는 해당 스킬 파일을 참조한다.

> **Document I/O Rules**: `../../references/document-io-rules.md`의 공통 규칙을 따른다.

## 실행 전 상태 감지

먼저 프로젝트 상태를 판단하여 시작 지점을 결정한다:

```bash
ls .vibecmmi/SCOPE.md 2>/dev/null
```

| 상태 | 시작 Phase |
|------|-----------|
| `.vibecmmi/` 없음 | **Phase 1 (INIT)**부터 시작 |
| `.vibecmmi/` 있음, 새 기능 요청 | **Phase 2 (SPECIFY)**부터 시작 |
| SPEC 있음, 구현 안 됨 | **Phase 4 (IMPLEMENT)**부터 시작 |
| 구현 완료, 검증 안 됨 | **Phase 5 (VERIFY)**부터 시작 |

---

## Phase 1: INIT — 프로젝트 초기화

> 세부 절차: `../../skills/vibecmmi-init/SKILL.md` 참조

이 Phase에서 수행할 작업:
1. 사용자에게 프로젝트 정보 수집 (이름, 목적, 대상, 핵심 기능)
2. 기술 스택 추천 및 확정
3. `.vibecmmi/` 디렉토리 구조 생성
4. Hook 스크립트 설치
5. 프로젝트 문서 생성 (SCOPE, CONVENTIONS, architecture, etc.)
6. 컬렉션 index.md 파일 생성
7. CLAUDE.md 생성/갱신

### 🔄 체크포인트 1: 프로젝트 설정 확인
```
사용자에게 확인:
- 기술 스택 선택이 맞는지
- 프로젝트 범위(SCOPE.md)가 맞는지
→ 확인 받은 후 Phase 2로 진행
```

---

## Phase 2: SPECIFY — 요구사항 분석 & 업무 분해

> 세부 절차: `../../skills/vibecmmi-spec/SKILL.md` 참조

사용자의 기능 요청을 체계적 문서로 변환한다:

1. 요구사항 명확화 (사용자와 Q&A)
2. Feature Spec 작성 (`SPEC-{NNN}/spec.md`)
   - Overview, Acceptance Criteria (Given-When-Then)
   - Technical Requirements, Non-Functional Requirements
3. Work Breakdown 작성 (`SPEC-{NNN}/tasks.md`)
   - Task별 타입, 설명, AC 연결, 파일 경로, 의존관계, 크기
   - Dependency Graph, Implementation Order
4. Spec/Tasks index.md 갱신

### GitHub Issue 생성
GitHub remote가 있으면 WBS의 각 Task를 GitHub Issue로 생성.
없으면 로컬 tasks.md만 유지하고 건너뛴다.

### 추적성 초기화
- `.vibecmmi/docs/traceability/SPEC-{NNN}.md` 생성
- `traceability/index.md` 갱신

### 🔄 체크포인트 2: Spec & WBS 확인
```
사용자에게 확인:
- Acceptance Criteria가 맞는지
- 업무 분해(WBS)가 합리적인지
- 빠진 요구사항은 없는지
→ 확인 받은 후 Phase 3로 진행
```

---

## Phase 3: DESIGN — 인터페이스 설계 & Contract

이 Phase는 별도 스킬이 아닌, 오케스트레이터가 직접 수행한다.

### 3a. Interface Contract 생성

SPEC의 Technical Requirements와 Architecture를 기반으로 인터페이스 계약을 정의한다.

`.vibecmmi/contracts/` 에 타입 정의 파일을 생성:

```
.vibecmmi/contracts/
├── {feature}.ts     ← TypeScript 프로젝트
├── {feature}.go     ← Go 프로젝트
├── {feature}.py     ← Python 프로젝트 (dataclass/TypedDict)
└── index.ts         ← 전체 export (있는 경우)
```

Contract에 포함할 내용:
- API 요청/응답 타입
- DB 스키마에 대응하는 타입
- 컴포넌트 Props 인터페이스
- 공유 enum/상수

Contract은 Spec의 AC와 Technical Requirements에서 도출한다.
Spec에 없는 타입을 만들지 않는다.

### 3b. ADR 작성 (필요 시)

> 세부 절차: `../../skills/vibecmmi-adr/SKILL.md` 참조

이 Phase에서 기술적 결정이 필요한 경우 (라이브러리 선택, 패턴 결정 등) ADR을 작성한다.
결정이 필요 없으면 건너뛴다.

### 3c. File Ownership 갱신

SPEC의 File Ownership Hints를 기반으로 `.vibecmmi/docs/file-ownership.md`를 갱신한다.

### 🔄 체크포인트 3: Contract 확인
```
사용자에게 확인:
- Contract 타입 정의가 맞는지
- API 인터페이스가 요구사항과 일치하는지
→ 확인 받은 후 Phase 4로 진행
```

---

## Phase 4: IMPLEMENT — 구현

WBS의 Implementation Order를 따라 순차적으로 구현한다.

### 4a. 구현 순서 결정

`SPEC-{NNN}/tasks.md`의 Dependency Graph와 Implementation Order를 읽는다.

```
의존관계가 없는 Task → 먼저 구현
의존관계가 있는 Task → 선행 Task 완료 후 구현
병렬 가능 Task → 순서 무관 (단, 단일 세션이므로 순차 실행)
```

### 4b. Task별 구현

각 Task에 대해:

1. **Task 정보 읽기**: tasks.md에서 해당 Task의 Description, Files, AC 확인
2. **Contract 참조**: `.vibecmmi/contracts/`의 타입 정의를 따라 구현
3. **CONVENTIONS 준수**: `.vibecmmi/CONVENTIONS.md`의 코딩 규칙 따르기
4. **구현**: 코드 작성
5. **단위 테스트 작성**: 구현과 함께 테스트 코드 작성
6. **커밋**: `[vibe] {summary} | spec: SPEC-{NNN} | issue: #{N}`

### 4c. 구현 진행 상황 추적

각 Task 완료 시 추적성 파일 갱신:
- `.vibecmmi/docs/traceability/SPEC-{NNN}.md`의 Source, Test 컬럼 업데이트

### 구현 중 문제 발생 시

- Contract과 불일치 → Contract을 수정하지 말고, 사용자에게 보고
- Spec에 없는 기능 필요 → 구현하지 말고, Spec 갱신 필요 여부를 사용자에게 확인
- 기술적 장벽 → ADR 작성 후 대안 선택

Phase 4는 체크포인트 없이 연속 실행한다 (각 Task가 작은 단위이므로).
단, Task 실패 시 사용자에게 보고하고 판단을 요청한다.

---

## Phase 5: VERIFY — 기술 검증 & 요구사항 확인

### 5a. VER (기술 검증)

> 세부 절차: `../../skills/vibecmmi-ver/SKILL.md` 참조

1. 기술 스택 감지
2. 타입 체크, 린트, 단위 테스트, 빌드, Contract 준수 검사
3. VER Report 생성 (`ver-report-SPEC-{NNN}.md`)

### 5b. VAL (요구사항 확인)

> 세부 절차: `../../skills/vibecmmi-val/SKILL.md` 참조

1. Spec의 AC를 하나씩 검증
2. Scope Creep 탐지
3. 원래 의도 대비 비교
4. VAL Report 생성 (`val-report-SPEC-{NNN}.md`)

### 5c. 검증 실패 처리

```
VER 실패 → 실패 항목 수정 → VER 재실행 (최대 3회 반복)
VAL 실패 → AC 미충족 수정, Scope Creep 제거 → VAL 재실행
3회 실패 → 사용자에게 보고하고 판단 요청
```

Phase 5는 자동 재시도 후에도 실패하면 체크포인트:

### 🔄 체크포인트 4 (조건부): 검증 실패 시만
```
사용자에게 보고:
- 어떤 검증이 실패했는지
- 시도한 수정 내용
- 사용자 판단 요청: 수정 계속? 스킵? 스펙 변경?
```

---

## Phase 6: TRACE — 추적성 검증

> 세부 절차: `../../skills/vibecmmi-trace/SKILL.md` 참조

1. 전체 추적성 체인 검증: Spec → Task → Issue → Code → Test → VER/VAL
2. 고아 항목 탐지
3. 추적성 파일 자동 갱신
4. 커버리지 리포트 생성

추적성이 100% 미만이면 누락 항목을 자동으로 보완 시도한다.

---

## Phase 7: RELEASE — 배포 준비

> 세부 절차: `../../skills/vibecmmi-baseline/SKILL.md` 참조

1. Baseline Gate 검사 (VER, VAL, Security, Risk Register, Traceability)
2. 보안 스캔 실행

### Gate 통과 시:
3. 시맨틱 버전 결정
4. CHANGELOG 갱신
5. Git 태그 생성 준비

### 🔄 체크포인트 5: 최종 릴리스 확인
```
사용자에게 확인:
- Baseline Gate 결과 요약
- 버전 번호
- 태그 생성 및 배포 진행 여부
→ 확인 시 git tag 생성
→ 거절 시 수정 사항 안내
```

---

## 전체 요약 리포트

모든 Phase 완료 후 최종 요약을 출력한다:

```
🏁 VibeCMMI Run Complete — SPEC-{NNN}: {Feature Name}

Phase Results:
  ① INIT        ✅ Project initialized ({tech stack})
  ② SPECIFY     ✅ {N} ACs, {N} tasks defined
  ③ DESIGN      ✅ {N} contract files, {N} ADRs
  ④ IMPLEMENT   ✅ {N} tasks completed, {N} commits
  ⑤ VERIFY      ✅ VER passed, VAL {N}/{N} ACs met
  ⑥ TRACE       ✅ {N}% traceability coverage
  ⑦ RELEASE     ✅ v{X.Y.Z} tagged

Artifacts:
  Spec:       .vibecmmi/docs/specs/SPEC-{NNN}/
  Contracts:  .vibecmmi/contracts/
  VER Report: .vibecmmi/docs/ver-report-SPEC-{NNN}.md
  VAL Report: .vibecmmi/docs/val-report-SPEC-{NNN}.md
  Trace:      .vibecmmi/docs/traceability/SPEC-{NNN}.md

Commits: {N} commits with [vibe] tags
```

---

## 중요 원칙

### 체크포인트 규칙
- 체크포인트는 **사용자 판단이 필요한 곳에서만** 발생한다
- 자동화 가능한 단계는 멈추지 않고 연속 실행한다
- 체크포인트에서 사용자가 변경을 요청하면, 해당 Phase를 수정 후 재실행한다

### 실패 처리
- 자동 재시도: VER/VAL 실패 시 수정 → 재검증 (최대 3회)
- 사용자 판단: 3회 실패, Spec 변경 필요, 기술적 장벽
- 절대 스킵 안 함: 검증 단계를 건너뛰지 않는다

### 스킬 참조 방법
각 Phase의 세부 절차는 해당 스킬 파일을 **Read 도구로 읽어** 따른다.
오케스트레이터는 흐름을 관리하고, 실제 절차는 개별 스킬에 위임한다.

```
Phase 실행 시:
1. Read로 해당 스킬의 SKILL.md를 읽는다
2. 스킬의 Step들을 순서대로 실행한다
3. 완료 후 다음 Phase로 자동 전환한다
```

### Scope 준수
- `.vibecmmi/SCOPE.md`의 범위를 벗어나는 구현은 하지 않는다
- Scope 외 요구사항 → 사용자에게 Scope 갱신 여부 확인
- AI가 "도움이 될 것 같아서" 추가하는 기능 → 금지 (Phase 5 VAL에서 탐지)
