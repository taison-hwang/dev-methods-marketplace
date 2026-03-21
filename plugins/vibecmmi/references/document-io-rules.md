# VibeCMMI Document I/O Rules

> 모든 VibeCMMI 스킬과 에이전트가 문서를 읽고 쓸 때 반드시 따라야 하는 공통 규칙.
> LLM의 긴 문서 처리 성능 저하를 방지하기 위해 인덱스 기반 분할 구조를 사용한다.

---

## 0. 문서 작성 언어

### 기본 언어: 한국어

VibeCMMI가 생성하는 모든 문서는 **기본적으로 한국어**로 작성한다.

- Spec, WBS, ADR, VER/VAL 보고서, QA 보고서, 추적성, 인프라 문서 등
- 문서 제목, 섹션명, 설명, AC의 Given-When-Then 모두 한국어
- 코드 주석은 코드 컨벤션을 따름 (영어 또는 한국어)

### 언어 변경

`.vibecmmi/SCOPE.md`의 `문서 언어` 필드로 변경 가능:

```markdown
## 문서 언어
- **기본**: 한국어
- **변경 시**: 이 필드를 원하는 언어로 수정
```

지원 언어 예시:
| 설정값 | 언어 |
|--------|------|
| `한국어` (기본) | 한국어 |
| `English` | 영어 |
| `日本語` | 일본어 |
| `中文` | 중국어 |

### 언어 판단 순서

문서 작성 시 언어를 결정하는 순서:

1. `.vibecmmi/SCOPE.md`의 `문서 언어` 필드 확인
2. 필드가 없으면 → **한국어** (기본)
3. 사용자가 대화 중 다른 언어로 요청하면 → 해당 요청에만 적용 (SCOPE.md 변경 아님)

### 예외

- 기술 용어 (API, DB, TDD, E2E 등)는 원어 그대로 사용
- 코드 블록 내의 변수명, 함수명은 언어와 무관
- 커밋 메시지 형식 (`[vibe] ...`)은 영어 기반 유지

---

## 1. 문서 크기 관리

### 기본 원칙
Claude 1M 컨텍스트를 지원하므로 기존보다 여유 있는 크기를 허용한다.
단, 과도하게 긴 문서는 여전히 가독성과 유지보수에 불리하므로
모든 문서는 **500라인 이하**를 유지한다.

### 분할 기준

| 문서 상태 | 처리 방식 |
|-----------|----------|
| ≤ 500 라인 | 단일 파일로 유지 |
| > 500 라인 | 디렉토리로 전환: `index.md` + 섹션별 분할 파일 |

### 분할 시 디렉토리 구조

```
{document-name}/
├── index.md          ← 전체 목차 + 각 섹션 파일 경로 + 한줄 요약
├── {section-1}.md    ← 내용별 분할 파일
├── {section-2}.md
└── {section-N}.md
```

### index.md 형식

```markdown
# {Document Title} — Index

> Last updated: {YYYY-MM-DD}

| # | Section | File | Summary | Updated |
|---|---------|------|---------|---------|
| 1 | {섹션명} | {filename}.md | {한줄 설명} | {날짜} |
| 2 | {섹션명} | {filename}.md | {한줄 설명} | {날짜} |
```

index.md 자체는 **목차와 경로만** 포함한다. 실제 내용을 index.md에 쓰지 않는다.

---

## 2. 컬렉션 디렉토리 규칙

여러 문서가 모이는 디렉토리(specs, adr, car 등)에는 반드시 `index.md`를 둔다.

### 필수 index.md 위치

```
.vibecmmi/docs/
├── specs/
│   ├── index.md        ← 전체 Spec 목록
│   ├── SPEC-001/
│   │   ├── index.md    ← 이 Spec의 섹션 목차 (분할된 경우)
│   │   ├── spec.md
│   │   └── tasks.md
│   └── SPEC-002/
│       └── ...
├── adr/
│   ├── index.md        ← 전체 ADR 목록
│   ├── ADR-001-*.md
│   └── ...
├── car/
│   ├── index.md        ← 전체 CAR 목록
│   └── ...
├── traceability/
│   ├── index.md        ← 추적성 전체 요약
│   ├── SPEC-001.md     ← Spec별 추적성
│   └── SPEC-002.md
└── metrics/
    ├── index.md        ← 메트릭 목록
    └── ...
```

### 컬렉션 index.md 형식 (예: specs)

```markdown
# Feature Specs — Index

> Total: {N} specs | Last updated: {date}

| Spec | Name | ACs | Tasks | Status | File |
|------|------|-----|-------|--------|------|
| SPEC-001 | Todo CRUD | 7 | 6 | Pending | SPEC-001/ |
| SPEC-002 | User Auth | 5 | 4 | In Progress | SPEC-002/ |
```

---

## 3. 읽기 프로토콜 (Read Protocol)

문서를 읽을 때 반드시 이 순서를 따른다:

### Step 1: 경로 확인
```
대상 경로가 파일인가, 디렉토리인가?
├── 파일 → Step 2a
└── 디렉토리 → Step 2b
```

### Step 2a: 단일 파일 읽기
- Read 도구로 파일을 직접 읽는다
- 500라인 이하이면 전체를 읽는다
- 500라인 초과이면 분할을 권고하는 경고를 출력한다

### Step 2b: 인덱스 기반 읽기
1. **먼저 `index.md`를 읽는다** — 전체 구조를 파악
2. **필요한 섹션 파일만 읽는다** — 전체를 한 번에 읽지 않는다
3. 여러 섹션이 필요하면 순차적으로 읽되, 한 번에 3개 이하로 제한

### 읽기 실패 처리
- 파일이 없으면: 경고를 출력하고 대안을 제시 (생성 필요 여부)
- index.md가 없으면: 디렉토리 내 파일 목록을 Glob으로 조회하여 대체

---

## 4. 쓰기 프로토콜 (Write Protocol)

### Step 1: 대상 확인
```
대상 파일이 이미 존재하는가?
├── 존재 → Step 2a (갱신)
└── 미존재 → Step 2b (신규 생성)
```

### Step 2a: 기존 파일 갱신 (UPDATE — 기본 방침)
기존 파일이 있을 때의 **기본 처리는 갱신(UPDATE)**이다.

1. **기존 파일을 Read로 먼저 읽는다**
2. **변경이 필요한 부분만 Edit으로 수정한다** (전체 덮어쓰기 금지)
3. 기존 내용을 보존하면서 새 내용을 추가/수정한다
4. 삭제가 필요한 경우에만 해당 섹션을 제거한다

갱신 시 주의사항:
- 사용자가 직접 작성한 내용 (수동 편집)은 절대 삭제하지 않는다
- 충돌이 발생하면 사용자에게 확인을 요청한다
- 갱신 시각을 문서 내 `Last updated` 필드에 반영한다

### Step 2b: 신규 생성 (CREATE)
1. **부모 디렉토리 존재 확인** — 없으면 `mkdir -p`로 생성
2. **Write 도구로 파일 생성**
3. **컬렉션에 속하는 문서면 index.md도 갱신**

### Step 3: 크기 검사
쓰기 완료 후 결과 파일이 500라인을 초과하면:
1. 분할이 필요하다고 경고
2. 디렉토리 구조로 자동 전환 (index.md + 섹션 파일)
3. 원본 단일 파일은 삭제

### Step 4: 사후 검증 (Post-Write Verification)
모든 쓰기 작업 후 반드시 수행:
1. **파일 존재 확인**: `ls` 또는 Glob으로 대상 파일이 존재하는지 확인
2. **내용 확인**: 핵심 내용이 포함되어 있는지 Read로 첫 몇 줄 확인
3. **index.md 동기화**: 컬렉션 문서면 index.md에 항목이 등록되어 있는지 확인

검증 실패 시:
- 파일 미존재 → 재시도 (최대 1회)
- 내용 불일치 → Edit으로 수정
- index.md 미동기화 → index.md 갱신

---

## 5. 템플릿 활용 워크플로우

스킬이 문서를 생성할 때 템플릿을 사용하는 경우:

### Step 1: 템플릿 위치 확인
- 플러그인 템플릿: `{plugin-root}/templates/` 디렉토리
- 프로젝트 템플릿: `.vibecmmi/docs/{collection}/template.md`
- 스킬에서의 상대 경로: `../../templates/` (스킬 → 플러그인 루트)

### Step 2: 템플릿 읽기
```
Read 도구로 템플릿 파일을 읽는다
```

### Step 3: 플레이스홀더 치환
- `{{PLACEHOLDER}}` 형태의 모든 변수를 실제 값으로 치환
- 치환할 값이 없는 플레이스홀더는 제거하거나 "(TBD)"로 표시
- **플레이스홀더를 그대로 남기지 않는다**

### Step 4: 내용 보강
- 템플릿은 뼈대일 뿐, 프로젝트 맥락에 맞게 내용을 보강한다
- 섹션이 불필요하면 제거 (빈 섹션을 남기지 않는다)
- 프로젝트에 특화된 내용을 추가

### Step 5: 쓰기
- Write Protocol (섹션 4)을 따라 파일을 생성/갱신한다

---

## 6. Spec 문서 구조 (분할 기준)

Spec은 프로젝트 핵심 문서이므로, 처음부터 디렉토리 구조로 생성한다.

```
.vibecmmi/docs/specs/SPEC-{NNN}/
├── index.md          ← Spec 요약 + 섹션 목차
├── spec.md           ← 본문 (Overview, AC, Technical/NFR, Constraints)
└── tasks.md          ← WBS 업무 분해
```

### Spec의 index.md 형식

```markdown
# SPEC-{NNN}: {Feature Name} — Index

> Status: {Pending|In Progress|Done} | ACs: {N} | Tasks: {N}
> Created: {date} | Updated: {date}

| Section | File | Summary |
|---------|------|---------|
| Specification | spec.md | 요구사항, AC, 기술 요건 |
| Work Breakdown | tasks.md | 업무 분해, 의존관계, 구현 순서 |
```

Spec 본문(spec.md)이 500라인을 초과하면 추가 분할:
- `acceptance-criteria.md` — AC만 분리
- `technical-reqs.md` — 기술/비기능 요건 분리

---

## 7. 추적성 문서 구조 (분할 기준)

추적성은 Spec이 늘어날수록 커지므로, 처음부터 Spec별로 분할한다.

```
.vibecmmi/docs/traceability/
├── index.md          ← 전체 추적성 요약 (커버리지 %, Spec별 상태)
├── SPEC-001.md       ← SPEC-001의 추적성 상세
├── SPEC-002.md       ← SPEC-002의 추적성 상세
└── orphans.md        ← 고아 항목 (Spec 없는 Issue, Issue 없는 코드 등)
```

### traceability/index.md 형식

```markdown
# Traceability — Index

> Overall coverage: {N}% | Last audit: {date}

| Spec | Issues | Code | Tests | VER | VAL | Status |
|------|--------|------|-------|-----|-----|--------|
| SPEC-001 | 3/3 | 3/3 | 2/3 | ✅ | - | In Progress |
| SPEC-002 | 0/4 | - | - | - | - | Pending |

Orphan items: see [orphans.md](orphans.md)
```

### 개별 Spec 추적성 파일 형식 (SPEC-001.md)

```markdown
# Traceability — SPEC-001: {Feature Name}

## AC → Task → Issue → Code → Test

| AC | Task | Issue | Contract | Source | Test | Status |
|----|------|-------|----------|--------|------|--------|
| AC-1 | Task 1,2 | #1 | todo.ts | routes/todos.ts | todos.test.ts | ✅ |
| AC-2 | Task 2,4 | #2 | todo.ts | components/ | TodoList.test.tsx | 🔄 |

## Gaps
- {누락된 연결 항목}
```

---

## 8. 요약: 도구 사용 규칙

| 작업 | 도구 | 주의사항 |
|------|------|---------|
| 파일 읽기 | Read | index.md 먼저 → 필요 섹션만 |
| 파일 존재 확인 | Glob 또는 ls | 쓰기 전 반드시 확인 |
| 신규 파일 생성 | Write | 부모 디렉토리 확인 → 생성 → 검증 |
| 기존 파일 수정 | Edit | 먼저 Read → 변경 부분만 Edit (덮어쓰기 금지) |
| 파일 검색 | Glob | 패턴 매칭으로 대상 파일 탐색 |
| 내용 검색 | Grep | 특정 키워드/패턴으로 내용 검색 |
| 디렉토리 생성 | Bash (mkdir -p) | 쓰기 전 부모 경로 보장 |
| 사후 검증 | Glob + Read | 쓰기 후 존재 + 내용 확인 |
