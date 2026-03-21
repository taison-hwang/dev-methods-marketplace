---
name: vibecmmi-run
description: >
  VibeCMMI 전체 워크플로우를 단일 요청으로 실행하는 오케스트레이터.
  프로젝트 초기화 → 요구사항 분석 → 인프라 준비 → 파이프라인(설계→구현→검증→QA→추적성) → 배포까지 자동 관리.
  사용자 확인이 필요한 체크포인트에서만 멈추고, 나머지는 자동으로 진행합니다.
  Use this whenever someone wants to build a complete project or feature end-to-end,
  implement something from start to finish, or run the full development lifecycle.
  Triggers for: "이 프로젝트를 만들어줘", "이 기능을 처음부터 끝까지 구현해줘",
  "전체 프로세스 실행", "VibeCMMI로 개발해줘", "build this project",
  "implement this end to end", "run the full workflow",
  or any request to build something completely with methodology.
---

# VibeCMMI Run — Full Lifecycle Orchestrator

단일 요청으로 전체 VibeCMMI 워크플로우를 실행한다.
Phase 1-2는 순차, Phase 2.5(INFRA)로 테스트 환경 준비,
**Phase 3은 5-Stage Story Pipeline (Design→Implement→Verify→QA→Trace)** 으로 동시 실행,
Phase 4(RELEASE)는 순차.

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
| SPEC 있음, 인프라 미준비 | **Phase 2.5 (INFRA)**부터 시작 |
| SPEC 있음, 인프라 준비됨, 구현 안 됨 | **Phase 3 (PIPELINE)**부터 시작 |
| Pipeline 완료, 배포 미진행 | **Phase 4 (RELEASE)**부터 시작 |

### 수동 변경 감지 (Pipeline 재진입 시)

Pipeline을 재개하기 전에, 마지막 [vibe] 커밋 이후 수동 변경이 있었는지 확인한다:

```bash
LAST_VIBE=$(git log --oneline --grep="\[vibe\]" -1 --format="%H" 2>/dev/null)
if [ -n "$LAST_VIBE" ]; then
  MANUAL_CHANGES=$(git log --oneline "$LAST_VIBE"..HEAD --invert-grep --grep="\[vibe\]" 2>/dev/null | wc -l)
  echo "수동 변경 커밋: $MANUAL_CHANGES 건"
fi
```

**수동 변경이 감지되면**:
1. 사용자에게 "문서 현행화(vibecmmi-sync)를 먼저 실행하시겠습니까?" 확인
2. 확인 시 → `vibecmmi-sync` 실행 → 문서 갱신 → Pipeline 재개
3. 건너뛸 시 → 문서와 코드 불일치 위험을 알리고 진행

> 세부 절차: `../../skills/vibecmmi-sync/SKILL.md` 참조

---

## Phase 1: INIT — 프로젝트 초기화

> 세부 절차: `../../skills/vibecmmi-init/SKILL.md` 참조

1. 사용자에게 프로젝트 정보 수집 (이름, 목적, 대상, 핵심 기능)
2. 기술 스택 추천 및 확정
3. `.vibecmmi/` 디렉토리 구조 생성, Hook 설치
4. 프로젝트 문서 생성 (SCOPE, CONVENTIONS, architecture 등)
5. 컬렉션 index.md 및 CLAUDE.md 생성/갱신

### 체크포인트 1: 프로젝트 설정 확인
- 기술 스택 선택, 프로젝트 범위(SCOPE.md) 확인 → Phase 2로 진행

---

## Phase 2: SPECIFY — 요구사항 분석 & 업무 분해

> 세부 절차: `../../skills/vibecmmi-spec/SKILL.md` 참조

사용자의 기능 요청을 체계적 문서로 변환한다:

1. 요구사항 명확화 (사용자와 Q&A)
2. Feature Spec 작성 (`SPEC-{NNN}/spec.md`)
   - Overview, Acceptance Criteria (Given-When-Then)
   - Technical Requirements, Non-Functional Requirements
3. Work Breakdown 작성 (`SPEC-{NNN}/tasks.md`)
   - 계층적 분해: Epic → Story → Task → Sub-task
   - Dependency Graph, Pipeline Execution Plan
4. Spec/Tasks index.md 갱신

### Issue 생성 (GitHub/GitLab)
Git remote가 있으면 (GitHub: `gh`, GitLab: `glab` 사용) WBS의 각 Task를 Issue로 생성. 없으면 건너뛴다.

### 추적성 초기화
- `.vibecmmi/docs/traceability/SPEC-{NNN}.md` 생성, `traceability/index.md` 갱신

### 체크포인트 2: Spec & WBS 확인
- AC, WBS, 누락 요구사항 확인 → Phase 2.5로 진행

---

## Phase 2.5: INFRA — 테스트 인프라 준비

> 세부 절차: `../../skills/vibecmmi-infra/SKILL.md` 참조

Spec의 기술 요건에 따라 테스트에 필요한 인프라를 로컬에 설치/구동한다.
**인프라 없이는 실제 테스트가 불가능하므로, Pipeline 시작 전에 반드시 완료한다.**

1. Spec과 아키텍처에서 필요한 인프라 파악 (DB, 캐시, 스토리지 등)
2. Docker Compose 또는 네이티브로 인프라 구성
3. 환경 변수 파일 (`.env.test`) 생성
4. 인프라 구동 및 헬스체크, DB 스키마/마이그레이션 적용
5. 테스트 연결 검증, 인프라 문서 (`.vibecmmi/docs/infra.md`) 생성

### 인프라 불필요 시
순수 프론트엔드, CLI 도구, 라이브러리 등은 이 Phase를 건너뛰고 Phase 3으로 진행.

### 체크포인트 2.5 (조건부): 인프라 설정 확인
- Docker Compose 서비스 목록, DB 스키마, healthy 상태 확인 → Phase 3으로 진행

---

## Phase 3: PIPELINE — 5-Stage Story Pipeline

> **핵심**: 설계, 구현, 검증, QA, 추적성이 **하나의 루프** 안에서 Story 단위로 순환한다.

### 파이프라인 전체 구조

```
각 Story가 5개 Stage를 하나의 사이클로 거친다:

  Story A: Design → Implement+Test → Verify → QA → Trace
  Story B:          Design → Implement+Test → Verify → QA → Trace
  Story C:                    Design → Implement+Test → Verify → QA → Trace

모든 Story 완료 후 → 전체 통합 E2E + 전체 추적성 최종 검증
```

의존관계가 없는 Story들은 동시에 다른 Stage에 있을 수 있다.

### 3a. 파이프라인 준비

1. `SPEC-{NNN}/tasks.md`의 Dependency Graph 읽기
2. Story 간 의존관계 분석 — 독립 Story는 동시 투입, 의존 Story는 선행 완료 후 투입
3. 순환 의존 발견 시 사용자에게 보고

### 체크포인트 3: 파이프라인 계획 확인
- Story 실행 순서, 병렬 계획, 의존관계 확인 → 파이프라인 실행 시작

---

### 3b. Story 루프 실행 절차

**각 Story에 대해 아래 5개 Step을 순서대로 실행한다. 어떤 Step도 건너뛰지 않는다.**

```
┌─────────────────────────────────────────────────────────┐
│  for each Story in Pipeline Schedule:                   │
│                                                         │
│    Step A: Stage 1 — Design (설계)                      │
│    Step B: 설계 리뷰 + 구현 계획 + QA Gate              │
│    Step C: Stage 2 — Implement + Test (TDD)             │
│    Step D: Stage 3 — Verify (VER/VAL/보안/리뷰)         │
│    Step E: Stage 4+5 — QA (E2E) + Trace (추적성)  ←필수 │
│    Step F: Story 완료 확인 (체크리스트)                   │
│    Step G: metrics 수집 (백그라운드)                      │
│                                                         │
│    → Story 완료 조건 미충족 시 해당 Step으로 되돌아감     │
│    → 5회 연속 실패 시 Story 일시 중지 + 사용자 보고      │
│                                                         │
│  end for                                                │
│                                                         │
│  Step H: 전체 통합 최종 검증 (모든 Story 완료 후)        │
└─────────────────────────────────────────────────────────┘
```

**루프 제어 규칙**:
- 독립 Story는 동시에 다른 Step에 있을 수 있다
- 의존 Story는 선행 Story의 Step C 완료 후 투입
- **Step E (QA+Trace)를 건너뛰고 다음 Story로 진행하는 것은 금지**
- **Step F (완료 확인)를 통과해야만 Story가 "완료"로 간주**

---

#### Step A: Stage 1 — Design (설계)

> 상세 설계 가이드: `../../skills/vibecmmi-design/SKILL.md` 참조

```
architect[design]    ──→ architect[contract] (설계 → Contract 도출)
architect[adr]       ──┐ 병렬 (필요 시)
architect[ownership] ──┘
```

1. **architect[design]**: 상세 설계서 작성 (4+1 View, 컴포넌트, 데이터, API, 에러 처리)
2. **architect[contract]**: Contract 타입 정의 (`.vibecmmi/contracts/`)
3. **architect[adr]**: 기술 결정 필요 시 ADR 작성
4. **architect[ownership]**: File Ownership 갱신

**Stage 1 완료 조건**: design.md + Contract 파일 생성 완료

---

#### Step B: 설계 리뷰 + 구현 계획 + QA Gate

`vibecmmi-design` 4~5단계 및 `vibecmmi-qa-gate` 참조.

| 게이트 항목 | 기준 | 미통과 시 |
|------------|------|-----------|
| 설계 리뷰 | 5개 카테고리 전부 OK | Step A로 되돌아가 설계 보완 |
| 구현 계획 | impl-plan.md + test-plan.md 완성 | 계획 보완 |
| 품질보증 게이트 | Phase 1-3 기준 충족, Critical 0건 | 해당 부분 수정 후 재검증 |

**전체 통과해야 Step C로 진입. 미통과 시 Step C에 절대 진입하지 않는다.**

---

#### Step C: Stage 2 — Implement + Test (TDD)

> TDD 사이클 상세: `../../agents/vibecmmi-developer.md` 참조

Planner가 복잡도에 따라 실행 모드를 결정한다:

| 판단 항목 | Subagent (순차) | Agent Team 2명 (병렬) | Agent Team 3명 (병렬+tmux) |
|-----------|-----------------|----------------------|---------------------------|
| 레이어 | BE only 또는 FE only | BE + FE | BE + FE + DB 변경 |
| 변경 파일 수 | 1-5 | 6-15 | 16+ |
| API 엔드포인트 | 0-2 | 3-7 | 8+ |
| UI 화면/컴포넌트 | 0-2 | 3-8 | 9+ |

**하나라도 상위 기준에 해당하면 상위 모드를 적용한다.**

```
Subagent 모드: developer가 BE Task → FE Task 순차 실행 (FE 빠뜨리기 금지)
Agent Team 2명: developer[BE] + developer[FE] 병렬 실행
Agent Team 3명: developer[BE] + developer[FE] + developer[DB] 병렬 (tmux)
```

각 developer는 Sub-task마다 **RED → GREEN → REFACTOR → COMMIT** TDD 사이클 실행.
**BE만 구현하고 FE를 빠뜨리는 것은 절대 금지.**

**Stage 2 완료 조건**:
- [ ] Backend Task 전체 구현 + 테스트 PASS
- [ ] Frontend Task 전체 구현 + 테스트 PASS (FE 있으면 필수)
- [ ] BE+FE 전체 테스트 실행 시 회귀 없음
- [ ] 추적성 파일 Source/Test 컬럼 업데이트 완료

**BE만 완료하고 FE가 남아있으면 Stage 2는 미완료. Step D로 진행하지 않는다.**

---

#### Step D: Stage 3 — Verify (검증)

**4개 에이전트를 동시 실행한다 (전부 Subagent):**

```
tester[ver]       ──┐
tester[val]       ──┤ 4개 동시 실행
security-auditor  ──┤
reviewer          ──┘
```

- **tester[ver]**: 타입체크, 린트, 단위 테스트 재실행, 빌드
- **tester[val]**: AC 검증, Scope Creep 탐지
- **security-auditor**: 보안 스캔 (읽기 전용)
- **reviewer**: 코드 품질, CONVENTIONS 준수, AI 패턴 탐지

**Stage 3 완료 조건**:
- [ ] VER: 타입체크 + 린트 + 테스트 + 빌드 전부 PASS
- [ ] VAL: 이 Story의 모든 AC PASS, Scope Creep 없음
- [ ] 보안: Critical/High 취약점 0건
- [ ] 리뷰: Critical 이슈 0건

**실패 시**: Developer에게 구체적 피드백 → 수정 → Step C부터 재실행 (최대 5회)
**완료 조건 미충족 시 Step E로 진행하지 않는다.**

---

#### Step E: Stage 4+5 — QA (E2E) + Trace (추적성)

> **이 Step은 건너뛸 수 없다. QA와 Trace를 실행하지 않으면 Story는 미완료이다.**
> **E2E에서 mock 사용은 절대 금지. 실제 인프라(Docker)에 연결해야 한다.**
> QA Agent: `../../agents/vibecmmi-qa.md` 참조
> Trace: `../../skills/vibecmmi-trace/SKILL.md` 참조

**qa[e2e]** 와 **trace**를 병렬 실행하되, QA는 반드시 다음 순서를 따른다:

##### E2E 실행 순서 (QA Agent가 Bash로 실제 실행)

```
1단계: 인프라 구동 확인 (Bash 실행 필수)
  → docker compose ps
  → 모든 서비스 healthy 아니면: docker compose up -d → 재확인
  → healthy 아니면 E2E 시작하지 않음

2단계: 테스트 DB 초기화 + 시드 데이터 삽입 (Bash 실행 필수)
  → DB 초기화: npx prisma migrate reset --force (또는 프로젝트 마이그레이션 도구)
  → 마이그레이션: npx prisma migrate dev
  → 시드 삽입: npx prisma db seed (또는 scripts/seed.ts)
  → 시드 스크립트가 없으면 직접 생성

3단계: 앱 서버 구동 (Bash 실행 필수)
  → npm run dev & (백그라운드)
  → 서버 ready 확인: curl -s http://localhost:3000/health

4단계: E2E 테스트 실행 (Bash 실행 필수, mock 사용 금지)
  → dotenv -e .env.test -- npx vitest run tests/e2e/
  → 또는: npx playwright test
  → 실제 DB 연결, 실제 API 호출, 실제 응답 검증

5단계: 정리
  → 앱 서버 종료: kill %1
```

**E2E 테스트 파일에 MSW, nock, vi.mock 등 모킹 코드가 있으면 제거한다.**

**trace — 추적성 검증** (QA와 병렬):
1. 추적성 체인 검증: AC → Task → Code → Test → VER/VAL → QA
2. 고아 항목 탐지
3. 추적성 파일 갱신, 커버리지 % 산출

QA 완료 후 Trace가 E2E 결과를 추적성에 반영한다.

**Stage 4+5 완료 조건**:
- [ ] `docker compose ps` 출력에서 모든 서비스 healthy 확인됨
- [ ] 시드 데이터가 삽입되었는가? (빈 DB에서 E2E 실행 금지)
- [ ] E2E 테스트를 **Bash로 실제 실행**했는가? (실행 출력 로그 존재)
- [ ] E2E 테스트에 mock이 사용되지 않았는가?
- [ ] E2E 테스트 전체 PASS인가?
- [ ] QA 보고서가 생성되었는가?
- [ ] 추적성 검증 완료, 커버리지 기록되었는가?

**QA 실패 시**: Developer 수정 → Step C (Stage 2)부터 재실행 (최대 5회)
**추적성 미달 시**: 누락 항목 자동 보완 → 보완 불가 시 기록 후 진행

---

#### Step F: Story 완료 확인

**다음 체크리스트를 모두 통과해야 이 Story가 "완료"로 간주된다.**
**하나라도 미통과 시 해당 Step으로 되돌아가 보완한다.**

```
Story S{X.Y} 완료 체크리스트:
  [Stage 1] □ design.md 생성 완료
  [Stage 1] □ Contract 파일 생성 완료
  [Gate  ] □ 설계 리뷰 통과 (전 카테고리 OK)
  [Gate  ] □ impl-plan.md + test-plan.md 완성
  [Stage 2] □ 모든 Task 구현 완료
  [Stage 2] □ 모든 단위 테스트 실행 및 PASS
  [Stage 3] □ VER PASS (타입/린트/테스트/빌드)
  [Stage 3] □ VAL PASS (AC 전체 충족)
  [Stage 3] □ 보안 스캔 PASS
  [Stage 3] □ 코드 리뷰 PASS
  [Stage 4] □ 인프라 healthy 확인 (docker compose ps)  ← 건너뛰기 금지
  [Stage 4] □ 시드 데이터 삽입 완료                     ← 건너뛰기 금지
  [Stage 4] □ E2E 테스트 Bash로 실제 실행 (mock 금지)   ← 건너뛰기 금지
  [Stage 4] □ E2E 테스트 전체 PASS                      ← 건너뛰기 금지
  [Stage 4] □ QA 보고서 생성                             ← 건너뛰기 금지
  [Stage 5] □ 추적성 검증 완료                           ← 건너뛰기 금지
  [Stage 5] □ 추적성 커버리지 기록                        ← 건너뛰기 금지
```

**모든 항목 체크 → Story 완료 → 다음 Story로 진행**
**미체크 항목 있음 → 해당 Stage로 되돌아가 보완**

---

#### Step G: metrics 수집 (백그라운드)

Story 완료 확인(Step F) 통과 후, Planner가 metrics 에이전트를 백그라운드 호출.
다음 Story와 병렬 실행하므로 Pipeline을 블로킹하지 않는다.

---

### 3c. 에이전트 간 통신 규칙

| 방향 | 발신 | 수신 | 트리거 |
|------|------|------|--------|
| 역방향 | QA | Developer | E2E 실패 → 즉시 수정 |
| 역방향 | Verify | Developer | AC 테스트 실패 → 즉시 수정 |
| 역방향 | Verify | Architect | Contract 필드 누락 → Contract 갱신 |
| 역방향 | Trace | QA/Verify | 테스트 미존재 → 테스트 추가 요청 |
| 역방향 | Developer | Architect | Contract 누락 → Contract 보강 |
| 순방향 | Architect | Developer | Contract 변경 통보 |
| 순방향 | Developer | Verify | Task 완료 → 검증 시작 |
| 순방향 | Verify | QA | VER/VAL 통과 → E2E 시작 |
| 순방향 | QA | Trace | E2E 통과 → 추적성 검증 시작 |
| 교차 | Story A | Story B | 공유 모듈 통보 / QA 실패 시 의존 Story 일시중지 |

---

### 3d. 실패 처리

| 실패 유형 | 되돌아가는 Step | 최대 재시도 |
|-----------|----------------|-------------|
| 테스트 실패 (Stage 2) | Step C 내부에서 즉시 수정 | 5회 |
| VER/VAL 실패 (Stage 3) | Step C → Step D 재실행 | 5회 |
| E2E 실패 (Stage 4) | Step C → Step D → Step E 재실행 | 5회 |
| 추적성 미달 (Stage 5) | 자동 보완 시도, 불가 시 기록 후 진행 | - |
| Contract 불일치 | Step A → 전체 재실행 | 5회 |
| 5회 연속 실패 | Story 일시 중지 + 사용자 보고 | - |

### 체크포인트 4 (조건부): 5회 실패 시
- 실패 Story/Stage, 테스트 결과, 추적성 현황, 시도한 수정 내용 보고
- 사용자 판단 요청: 수정 계속? 스킵? 스펙 변경?

---

### Step H: 전체 Story 완료 후 — 통합 최종 검증

**모든 Story의 Step F (완료 확인)를 통과한 후, 반드시 이 Step을 실행한다.**
**이 Step을 건너뛰고 Phase 4 (RELEASE)로 진행하는 것은 금지.**

1. **전체 빌드 확인**: 프로젝트 전체 빌드 실행 (Bash)
2. **전체 통합 E2E 테스트**: 크로스 Story 시나리오 + 전체 사용자 여정 (Bash로 실행)
3. **최종 VER/VAL 통합 보고서 생성**
4. **최종 QA 보고서 생성**: `.vibecmmi/docs/qa-report/SPEC-{NNN}.md`
5. **전체 추적성 최종 검증**: 모든 AC 체인 완전성, 커버리지 % 산출

**Step H 완료 조건**:
- [ ] 전체 빌드 PASS
- [ ] 전체 통합 E2E PASS
- [ ] 통합 보고서 생성 완료
- [ ] 전체 추적성 100% (또는 미달 사유 기록)

**통합 실패 시**: 원인 Story의 해당 Step으로 되돌아가 수정 후, Step H 재실행

---

## Phase 4: RELEASE — 배포 준비

> 세부 절차: `../../skills/vibecmmi-baseline/SKILL.md` 참조

1. Baseline Gate 검사 (VER, VAL, QA, Security, Risk Register, Traceability)
2. 보안 스캔 실행
3. Gate 통과 시: 시맨틱 버전 결정, CHANGELOG 갱신, Git 태그 생성 준비

### 체크포인트 5: 최종 릴리스 확인
- Baseline Gate 결과 요약, 버전 번호, 태그/배포 진행 여부 확인
- 확인 시 git tag 생성 / 거절 시 수정 사항 안내

---

## 전체 요약 리포트

모든 Phase 완료 후 최종 요약을 출력한다:

```
VibeCMMI Run 완료 — SPEC-{NNN}: {Feature Name}

Phase 결과:
  1   INIT      프로젝트 초기화 ({tech stack})
  2   SPECIFY   {N} ACs, {E} Epics, {S} Stories, {T} Tasks
  2.5 INFRA     인프라 ({서비스 목록}) healthy
  3   PIPELINE  Story별 5-Stage 결과 (Design/Implement/Verify/QA/Trace)
                통합 검증: 빌드 OK, E2E {pass}/{total}, 추적성 {N}%
  4   RELEASE   v{X.Y.Z} 태그

테스트: 단위 {pass}/{total} | 통합 {pass}/{total} | E2E {pass}/{total} | 추적성 {N}%
산출물: specs/ contracts/ ver-report val-report qa-report traceability
커밋: {N}개 ([vibe] 태그)
```

---

## 중요 원칙

1. **5-Stage Story Pipeline**: Phase 3은 Story 단위 Design→Implement→Verify→QA→Trace 루프. QA/추적성은 별도 Phase가 아닌 루프 내 실행.
2. **테스트 실행 필수**: 테스트 없는 구현은 미완료. TDD 사이클(`vibecmmi-developer` 참조) 준수. Stage 4에서 실제 인프라 E2E 실행.
3. **체크포인트**: 사용자 판단 필요 시에만 발생. 자동화 가능 단계는 연속 실행. 변경 요청 시 해당 Phase 수정 후 재실행.
4. **실패 처리**: 즉시 수정 → 재실행 (최대 5회) → 5회 실패 시 사용자 보고. 테스트/검증/QA/추적성 단계는 절대 스킵하지 않는다.
5. **스킬 참조**: 각 Phase 실행 시 해당 스킬의 SKILL.md를 Read 도구로 읽어 따른다. 오케스트레이터는 흐름 관리, 실제 절차는 개별 스킬에 위임.
6. **Scope 준수**: `.vibecmmi/SCOPE.md` 범위 외 구현 금지. Scope 외 요구사항은 사용자에게 갱신 여부 확인. AI 임의 추가 기능 금지.
