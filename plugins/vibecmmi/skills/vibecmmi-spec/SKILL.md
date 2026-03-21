---
name: vibecmmi-spec
description: >
  사용자 요구사항을 심층 분석하여 체계적인 Feature Spec으로 변환하고,
  계층적 업무 분해(WBS)를 통해 구현 가능한 업무 목록을 생성합니다.
  배경 이해 → 요구사항 분석 → 부족 정보 질문 → Spec 작성 → WBS → Issue (GitHub/GitLab 자동 감지) 순으로 진행합니다.
  트리거: "이 기능 만들어줘", "요구사항 정리", "기능 명세 작성", "스펙 작성해줘",
  "업무 분해", "작업 목록 만들어줘", "이걸 구현하려면 뭘 해야 해?",
  또는 기능을 구현하기 전에 계획하고 명세하는 모든 요청.
---

# VibeCMMI Spec 및 업무 분해 (URD 기반)

사용자의 기능 요청을 **배경 이해부터 시작하여** 체계적인 명세서, 우선순위가 지정된 업무 목록,
추적 가능한 Issue (GitHub/GitLab)로 변환합니다 — 코드를 한 줄도 작성하기 전에.

**모호한 요구사항 상태에서 Spec을 작성하면 프로젝트 실패 위험이 있다.**
모든 중요한 정보가 수집될 때까지 Spec 작성을 시작하지 않는다.

> **Document I/O Rules**: 모든 문서 읽기/쓰기는 `../../references/document-io-rules.md`의 공통 규칙을 따른다.
> 핵심: Spec은 디렉토리 구조(index.md + spec.md + tasks.md), 기존 파일은 갱신(UPDATE), 쓰기 후 검증.

---

## 1단계: 배경 이해 및 요구사항 심층 분석

### 1a. 배경 이해 (가장 먼저 수행)

표면적 요구가 아니라 **진정한 과제와 해결해야 할 문제**를 식별한다.

다음 정보를 반드시 파악한다:

| 카테고리 | 파악할 내용 |
|----------|-------------|
| **프로젝트 경위** | 왜 이 프로젝트/기능이 필요하게 되었는가? 비즈니스 과제는? |
| **현재 상황** | 기존 시스템의 문제점, 제약, 이용자의 실제 업무 흐름 |
| **과제의 본질** | 표면적 요구 뒤에 있는 본질적인 과제 |
| **이해관계자** | 누가 관련되어 있는가? 각자의 역할, 관심사, 제약 |
| **성공 기준** | 이 기능이 성공했다고 판단하는 구체적 기준 |

### 1b. 요구사항 분석

사용자가 제공한 요구사항 정보를 신중하게 분석한다:

1. **주요 요소 식별**: 핵심 문구를 나열하고 분석 결과를 기록
2. **논리적 카테고리 분류**: 개발 언어, 대상 사용자, 주요 기능, 비기능 요구 등
3. **제약 사항 식별**:
   - **비즈니스 제약**: 예산, 일정, 릴리스 마감일, 유지보수 비용, 법규 대응
   - **기술적 제약**: 언어, 프레임워크, 환경(클라우드/온프레미스), 기존 시스템 연계
4. **품질 특성 목표 수집** (정량적 목표값):
   - 가용성, 성능, 보안, 유지보수성, 이식성, 확장성

### 1c. 부족 정보 식별 및 질문

**정보가 부족한 상태에서 진행하지 않는다.** 부족한 정보를 파악하고 사용자에게 질문한다.

#### 질문 가이드라인

- 질문은 **구체적이며 한 번에 하나의 관점**만 포함한다
- 사용자의 답변에 따라 **심층 질문을 전개**한다
- 답변하기 쉽도록 **선택지를 제시**하는 경우도 있다
- 기술 용어 사용 시 **간결한 설명을 추가**한다
- 사용자가 정보 제공을 거부하면 **판단을 존중하되 위험을 설명**한다

#### 필수 확인 항목

다음이 모두 명확해질 때까지 질문을 계속한다:

1. **어떤 문제를 해결하는가?** — 핵심 목적과 배경
2. **누가 사용하는가?** — 대상 사용자, 역할, 전문성 수준
3. **성공은 어떤 모습인가?** — 관찰 가능한 구체적 결과
4. **무엇이 포함되지 않는가?** — 명시적 경계
5. **기술적 제약은?** — 언어, 프레임워크, 환경, 기존 시스템
6. **비즈니스 제약은?** — 일정, 예산, 규정
7. **품질 목표는?** — 성능, 보안, 가용성의 정량적 목표
8. **향후 확장 계획은?** — 이번 범위 이후의 로드맵

### 1d. 배경 이해 공유 및 확인

수집한 정보를 다음 구조로 정리하여 사용자에게 공유하고 **인식의 일치를 확인**한다:

- **프로젝트 배경**: 발생 경위, 비즈니스 과제
- **현재 상황**: 기존 시스템, 업무 흐름, 문제점
- **해결할 과제**: 본질적 과제, 핵심 문제
- **이해관계자**: 관련자 역할, 관심사
- **제약 사항**: 비즈니스(일정, 예산, 법규) / 기술적(언어, 환경, 연계)
- **품질 목표**: 성능, 보안, 가용성 등 정량적 목표

사용자에게 이 보고서가 맞는지 확인한 후, 다음 단계로 진행한다.

### 1e. UI 개념 설계 (해당 시)

프론트엔드가 포함된 프로젝트인 경우, 다음 4개 Phase로 UI 개념 설계를 수행한다.
**UI 개념 설계의 목표는 80% 품질의 프로토타입** — 클라이언트 체험 및 합의에 필요한 수준.

#### Phase 1: UI 요구사항 추출

기존 문서(배경 이해 보고서, 제약 사항, 품질 목표)에서 UI 관련 요구사항을 추출한다:
- **사용자 역할 및 권한**: 각 화면에 접근 가능한 역할
- **주요 기능 및 화면 전환**: 화면 간 이동 흐름
- **데이터 표시 및 입력 항목**: 각 화면의 입출력 필드
- **업무 흐름 및 조작 절차**: 실제 사용자의 업무 흐름에 맞춘 동선

UI 요구사항 매트릭스(기능/화면/입력/출력/권한/우선순위)를 작성한다.

#### Phase 2: 와이어프레임 설계

다음 항목을 정의한다:
- **화면 구성 및 계층 구조**: 인증, 메인, 기능별 화면의 트리 구조
- **레이아웃 구성 요소**: 헤더, 사이드바, 메인 콘텐츠, 푸터 및 반응형 동작
- **공통 컴포넌트 식별**: 프로젝트 기술 스택(`.vibecmmi/CONVENTIONS.md`)에 맞는 레이아웃/입력/표시/네비게이션/화면별 컴포넌트

#### Phase 3: 프로토타입 방침

| 항목 | 80% 품질 기준 |
|------|---------------|
| 핵심 기능 | 동작 확인 가능 |
| 시각적 완성도 | 실제 구현 수준에 근접 |
| 반응형 | 모바일/데스크톱 동시 대응 |
| 데이터 | 모의 데이터로 동작 (Contract 기반, `lib/mock-data.ts`에 집중 관리) |
| 성능/보안 | 간이 구현으로 대응 |
| 에러 처리 | 주요 케이스만 대응 |

프로토타입은 CONVENTIONS.md에 정의된 **실제 구현 스택으로 직접 제작**한다.

#### Phase 4: 합의 및 피드백

프로토타입 완성 후 사용자(클라이언트)와 합의한다:
- 화면 레이아웃/디자인, 조작 흐름, 표시 항목, 반응형 대응을 확인
- 승인/수정/추가 요구사항을 정리
- 합의된 UI를 Spec의 AC로 변환 (화면별 렌더링 AC, 인터랙션 AC)

`.vibecmmi/SCOPE.md`를 확인하여 해당 기능이 프로젝트 범위 내에 있는지 확인한다.
범위 밖이면 진행 전에 사용자에게 알린다.

---

## 2단계: Spec 번호 결정

```bash
ls .vibecmmi/docs/specs/ -d SPEC-* 2>/dev/null | sort -t'-' -k2 -n | tail -1
```

가장 높은 번호에서 증가시킨다. 존재하지 않으면 SPEC-001부터 시작한다.

## 3단계: Spec 디렉토리 구조 생성

Spec은 처음부터 디렉토리로 생성한다 (Document I/O Rules S6 참조):

```bash
mkdir -p .vibecmmi/docs/specs/SPEC-{NNN}
```

### 3a. Spec 인덱스 — `SPEC-{NNN}/index.md`

```markdown
# SPEC-{NNN}: {기능명} — 인덱스

> 상태: Pending | AC: {N}개 | 업무: {N}개
> 생성일: {날짜} | 갱신일: {날짜}

| 섹션 | 파일 | 요약 | 템플릿 |
|------|------|------|--------|
| URD (요구사항) | ../../urd/SPEC-{NNN}.md | 배경, AC, 기술/비기능 요건, 제약 | urd-template.md |
| UI 개념 설계 | ../../ui-concept/SPEC-{NNN}.md | 화면 구조, 컴포넌트, 사용자 흐름 (FE 시) | ui-concept-template.md |
| 업무 분해 | tasks.md | 계층적 WBS, 의존관계, 구현 순서 | — |
| 상세 설계 | ../../design/SPEC-{NNN}.md | 4+1 View, 컴포넌트, API, 에러 처리 | detail-design-template.md |
| 설계 리뷰 | ../../design-review/SPEC-{NNN}.md | 리뷰 질문/답변, 이해도 평가, 판정 | design-review-template.md |
| 구현 계획 | ../../impl-plan/SPEC-{NNN}.md | 우선순위, 전략, 공수, 리스크, 품질 | impl-plan-template.md |
| 테스트 계획 | ../../test-plan/SPEC-{NNN}.md | L1/L2/L3 테스트 계획, AC 매핑 | — |
| QA 보고서 | ../../qa-report/SPEC-{NNN}.md | E2E 결과, 시나리오, 판정 | qa-report-template.md |
```

### 3b. URD — `.vibecmmi/docs/urd/SPEC-{NNN}.md`

`../../templates/urd-template.md` 템플릿을 사용하여 작성한다.
배경/과제/이해관계자/AC/기술요건/비기능요건/제약/의존성을 포함한다.

### 3c. UI 개념 설계서 — `.vibecmmi/docs/ui-concept/SPEC-{NNN}.md` (FE 포함 시)

`../../templates/ui-concept-template.md` 템플릿을 사용하여 작성한다.
UI 요구사항 매트릭스/화면 계층/레이아웃/컴포넌트/사용자 흐름/프로토타입 기준을 포함한다.
**FE가 없는 프로젝트(CLI, API only 등)는 이 문서를 생략한다.**

모든 Spec은 **최소 하나의 AC**에 Given-When-Then이 포함되어야 한다.
AC는 AI 에이전트가 모호함 없이 구현하고 테스트할 수 있을 만큼 명확하게 작성한다.

### AC 작성 품질 기준

피상적인 AC는 구현 품질 저하의 근본 원인이다. 다음 기준을 반드시 준수:

1. **구체적 입출력 명시**: "적절한 응답을 반환한다" → "HTTP 200과 `{ id, name, createdAt }` JSON을 반환한다"
2. **경계 조건 포함**: 정상 케이스뿐 아니라 에러, 빈 값, 최대값 등 경계 조건도 별도 AC로 작성
3. **테스트 가능성**: 각 AC는 자동화된 테스트로 검증 가능해야 함. "사용자 경험이 좋다" 같은 주관적 AC 금지
4. **하나의 AC = 하나의 검증 포인트**: AC가 "A를 하고 B도 하고 C도 한다"이면 AC-1, AC-2, AC-3으로 분리
5. **UI 관련 AC**: 프론트엔드 포함 시 화면별 렌더링, 인터랙션, 상태 전이에 대한 AC 작성

### AC 예시 (나쁜 예 vs 좋은 예)

```
나쁜 AC: "사용자가 로그인할 수 있다"

좋은 AC:
AC-1: 유효한 자격증명으로 로그인
- Given: 등록된 사용자 (email: test@example.com, password: hashed)
- When: POST /api/auth/login { email, password }
- Then: HTTP 200, body에 { accessToken (JWT, 1h), refreshToken (7d) }, Set-Cookie httpOnly
```

spec.md가 500라인을 초과하면 `acceptance-criteria.md`, `technical-reqs.md`로 추가 분할하고 index.md를 갱신한다.

## 4단계: 계층적 업무 분해 (WBS) — `SPEC-{NNN}/tasks.md`

Spec을 **대/중/소/세부** 4단계 계층으로 분해한다.
피상적 분해(대 단위만 나열)는 구현 품질을 떨어뜨리는 핵심 원인이다.
**반드시 세부(Sub-task) 수준까지 분해해야** AI 에이전트가 모호함 없이 구현할 수 있다.

### 구현 우선순위 결정

- **기본 기능을 먼저** 구현하고, 추가 기능은 단계적으로 확장
- 비즈니스 제약(마감일, 법규)이 있으면 해당 기능의 우선순위 상향
- 의존관계에 따른 자연스러운 구현 순서 반영

### 분해 계층

| 계층 | 단위 | 설명 | 크기 기준 |
|------|------|------|-----------|
| **대 (Epic)** | Feature Group | AC 여러 개를 묶는 기능 그룹 | 1일+ |
| **중 (Story)** | User Story | 독립 배포 가능한 사용자 가치 단위. 반드시 1개 이상의 AC에 매핑 | 2-8시간 |
| **소 (Task)** | Implementation Unit | 단일 파일/모듈 범위의 구현 단위. FE/BE를 반드시 분리 | 30분-2시간 |
| **세부 (Sub-task)** | Atomic Work Item | 단일 함수/컴포넌트/테스트 케이스 수준. 즉시 코딩 시작 가능 | 15-30분 |

### 분해 규칙

1. **모든 Story는 반드시 Task로 분해** — Story를 직접 구현하지 않는다
2. **모든 Task는 최소 1개의 Sub-task 보유** — Task가 30분 이상이면 Sub-task 필수
3. **Sub-task는 "무엇을 어떤 파일에 어떻게 구현"까지 명시** — AI가 읽고 바로 코딩 가능해야 함
4. **각 Task에 테스트 Sub-task 포함** — 구현 Sub-task와 1:1 대응하는 테스트 Sub-task 필수
5. **FE/BE 분리**: 같은 Story라도 FE Task와 BE Task를 반드시 분리
6. **의존관계 명시**: Task 간, Sub-task 간 의존관계 모두 표기

### WBS 파일 구조

tasks.md는 반드시 계층적으로 작성한다:

```markdown
# 업무 분해 — SPEC-{NNN}: {기능명}

## 요약
| Epic | Story | Task | Sub-task | 우선순위 |
|------|-------|------|----------|----------|

## 구현 단계 계획
### 1단계: 기본 기능 — {핵심 가치 전달}
### 2단계: 확장 기능 — {단계적 확장}

---

## E1: {Epic명}
> AC 연결: AC-1, AC-2

### S1.1: {Story 제목}
> AC 연결: AC-1 | 크기: M (4h) | 우선순위: High | 구현 단계: 1단계

#### T1.1.1: {Task 제목} [Backend]
- **AC 연결**: AC-1 | **의존**: None | **크기**: S (1h)

| # | Sub-task | 파일 | 설명 | 테스트 |
|---|----------|------|------|--------|
| 1 | {구현 내용} | `src/api/xxx.ts` | {상세} | `tests/xxx.test.ts` |

#### T1.1.2: {Task 제목} [Frontend]
- **AC 연결**: AC-1 | **의존**: T1.1.1 | **크기**: S (1h)

| # | Sub-task | 파일 | 설명 | 테스트 |
|---|----------|------|------|--------|
| 1 | {구현 내용} | `src/components/xxx.tsx` | {상세} | `tests/xxx.test.tsx` |

---

## 의존관계 그래프
{Epic/Story/Task 간 의존관계}

## Pipeline 실행 계획
Story 단위 Design->Implement->Verify 파이프라인.
병렬 가능 Story / 순차 필수 Story를 명시한다.
```

### WBS 품질 검증 체크리스트

WBS 작성 완료 후 반드시 검증:

- [ ] 모든 AC가 최소 1개 Story에 매핑되어 있는가?
- [ ] 모든 Story가 최소 2개 이상의 Task로 분해되어 있는가?
- [ ] 모든 Task가 Sub-task를 가지고 있는가?
- [ ] 모든 구현 Sub-task에 대응하는 테스트 Sub-task가 있는가?
- [ ] FE/BE가 별도 Task로 분리되어 있는가?
- [ ] Sub-task의 설명이 "바로 코딩 시작 가능" 수준으로 구체적인가?
- [ ] 의존관계 그래프에 순환(cycle)이 없는가?
- [ ] Pipeline Execution Plan이 작성되어 있는가?
- [ ] 구현 단계 계획(1단계/2단계)이 작성되어 있는가?

검증 실패 시 해당 항목을 보완한 후 다음 단계로 진행한다.

tasks.md가 500라인을 초과하면 `tasks/index.md` + Epic별 파일(`E1-tasks.md`, `E2-tasks.md`)로 분할한다.

## 5단계: Issue 생성 (GitHub/GitLab)

WBS의 각 업무에 대해 Issue를 생성한다.
먼저 git remote를 감지하여 플랫폼을 판별한다 (`../../references/git-platform.md` 참조):

```bash
REMOTE_URL=$(git remote get-url origin 2>/dev/null || echo "")

if echo "$REMOTE_URL" | grep -qi "github"; then
  # GitHub
  gh issue create \
    --title "[SPEC-{NNN}] Task {N}: {업무 제목}" \
    --body "## 설명
{업무 설명}

## 수용 기준
{Spec에서 연결된 AC}

## 파일
{예상 파일 경로}

---
spec: SPEC-{NNN} | task: {N}" \
    --label "type:{feat|fix|refactor}" \
    --label "priority:{high|medium|low}" \
    --label "size:{S|M|L}"

elif echo "$REMOTE_URL" | grep -qi "gitlab"; then
  # GitLab
  glab issue create \
    --title "[SPEC-{NNN}] Task {N}: {업무 제목}" \
    --description "## 설명
{업무 설명}

## 수용 기준
{Spec에서 연결된 AC}

## 파일
{예상 파일 경로}

---
spec: SPEC-{NNN} | task: {N}" \
    --label "type:{feat|fix|refactor}" \
    --label "priority:{high|medium|low}" \
    --label "size:{S|M|L}"
fi
```

Git remote가 없거나 플랫폼을 판별할 수 없으면 이 단계를 건너뛰고, 로컬 task 목록만 유지한다.

## 6단계: 추적성 초기화

Spec별 추적성 파일을 생성한다 (Document I/O Rules S7 참조):

### 6a. Spec별 추적성 — `.vibecmmi/docs/traceability/SPEC-{NNN}.md`

```markdown
# 추적성 — SPEC-{NNN}: {기능명}

> 생성일: {날짜} | 갱신일: {날짜}

## AC -> Task -> Issue -> Code -> Test

| AC | Task | Issue | Contract | Source | Test | 상태 |
|----|------|-------|----------|--------|------|------|
| AC-1 | Task 1,2 | (TBD) | (TBD) | (TBD) | (TBD) | Pending |

## 차이
- (구현 및 검증 중 채워질 예정)
```

### 6b. 추적성 인덱스 갱신 — `.vibecmmi/docs/traceability/index.md`

기존 index.md를 **Read -> Edit으로 갱신** (새 Spec 행 추가):

```markdown
| SPEC-{NNN} | 0/{N} | - | - | - | - | Pending |
```

## 7단계: Spec 인덱스 갱신

`.vibecmmi/docs/specs/index.md`를 **Read -> Edit으로 갱신** (새 Spec 추가):

```markdown
| SPEC-{NNN} | {기능명} | {N} | {N} | Pending | SPEC-{NNN}/ |
```

## 8단계: 작성 후 검증

생성된 모든 파일 확인:
```bash
ls .vibecmmi/docs/specs/SPEC-{NNN}/
ls .vibecmmi/docs/traceability/SPEC-{NNN}.md
```

index.md들이 동기화되어 있는지 확인:
- `specs/index.md`에 새 Spec 등록 확인
- `traceability/index.md`에 새 Spec 등록 확인

## 9단계: 보고 및 다음 단계

```
SPEC-{NNN}: {기능명}

배경 이해:
  - 프로젝트 경위: {요약}
  - 핵심 과제: {요약}
  - 제약 사항: {비즈니스/기술 요약}

Spec: .vibecmmi/docs/specs/SPEC-{NNN}/spec.md
  - {N}개 수용 기준 정의 완료
  - 품질 목표: {성능/보안/가용성 요약}

WBS: .vibecmmi/docs/specs/SPEC-{NNN}/tasks.md
  - {N}개 업무 식별 ({N}개 병렬 가능)
  - 구현 단계: 1단계 {N}개 Story, 2단계 {N}개 Story

추적성: .vibecmmi/docs/traceability/SPEC-{NNN}.md

다음 단계:
  1. Spec과 업무 검토 — 필요 시 조정
  2. 인프라 준비: vibecmmi-infra (필요 시)
  3. 설계 단계: 인터페이스 Contract 생성
  4. 구현: /vibecmmi-implement SPEC-{NNN}
```

---

## 중요 사항

- **모호한 상태에서 Spec을 시작하지 않는다** — 배경 이해와 정보 수집이 선행
- **항상 범위를 먼저 확인** — `.vibecmmi/SCOPE.md` 밖의 기능은 명세하지 않는다
- **AI 구현을 위해 작성** — 모호한 표현을 피한다
- **하나의 Spec = 하나의 독립 배포 가능한 기능**
- **기본 기능을 먼저, 추가 기능은 단계적** — 구현 우선순위를 명확히 한다
- **기존 파일 처리: 갱신(UPDATE)** — Read -> Edit, 전체 덮어쓰기 금지
