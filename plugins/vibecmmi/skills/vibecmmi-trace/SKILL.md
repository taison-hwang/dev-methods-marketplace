---
name: vibecmmi-trace
description: >
  프로젝트 전체의 추적성(Traceability)을 검증합니다. Spec ↔ Issue ↔ Contract ↔ Code ↔ Test
  체인의 누락 및 불일치를 탐지하고, 고아 항목(연결 끊긴 코드/이슈)을 찾아 보고합니다.
  모든 프로젝트 산출물이 제대로 연결되어 있는지 확인할 때 사용합니다 —
  Spec에 Issue가 있는지, Issue에 코드가 있는지, 코드에 테스트가 있는지, 또는 고아 항목을 찾을 때 사용합니다.
  다음과 같은 요청 시 실행: "추적성 확인", "누락된 항목 찾아줘", "연결이 다 되어있는지 확인",
  "traceability check", "orphan detection", "이슈랑 코드가 연결되어있어?",
  "are all specs covered?", "missing test coverage", "트레이서빌리티",
  또는 요구사항, 코드, 테스트 간 연결 관계를 감사하는 모든 요청.
---

# VibeCMMI 추적성 검사

프로젝트 산출물이 전체 체인에 걸쳐 올바르게 연결되어 있는지 검증합니다:
**Spec → Issue → Contract → Source Code → Test → VER/VAL**

> **Document I/O Rules**: 모든 문서 읽기/쓰기는 `../../references/document-io-rules.md`의 공통 규칙을 따른다.
> 핵심: 추적성은 Spec별 분할 파일, index.md 먼저 읽기, 기존 파일은 갱신(UPDATE).

## 1단계: 추적성 인덱스 읽기

먼저 전체 추적성 인덱스를 읽어 현재 상태를 파악한다:

```bash
ls .vibecmmi/docs/traceability/ 2>/dev/null
```

1. **`index.md` 읽기** — 전체 Spec별 추적성 요약 확인
2. **개별 Spec 파일은 아직 읽지 않는다** — 필요할 때만 읽기 (Document I/O Rules §3)

## 2단계: 모든 산출물 수집

### Specs
```bash
ls -d .vibecmmi/docs/specs/SPEC-*/ 2>/dev/null
```
각 Spec 디렉토리의 `index.md`를 읽어 AC 수, Task 수, 상태 확인.

### Work Breakdown (Tasks)
각 Spec의 `tasks.md`에서 task 수, issue 참조 추출.

### Issue (GitHub/GitLab)
```bash
# 플랫폼 감지 (references/git-platform.md 참조)
REMOTE_URL=$(git remote get-url origin 2>/dev/null)
if echo "$REMOTE_URL" | grep -qi "github.com"; then
  gh issue list --state all --limit 100 --json number,title,labels,state 2>/dev/null
elif echo "$REMOTE_URL" | grep -qi "gitlab"; then
  glab issue list --all --per-page 100 2>/dev/null
fi
```
각 issue에서 `spec: SPEC-NNN` 참조 추출.

### Contracts
```bash
ls .vibecmmi/contracts/ 2>/dev/null
```

### 소스 파일 — 커밋에서 spec/issue 참조 추출
```bash
git log --all --oneline --grep="spec:" | head -30
git log --all --oneline --grep="issue:" | head -30
```

### Tests
```bash
find . -type f \( -name "*.test.*" -o -name "*.spec.*" -o -name "test_*" -o -path "*/tests/*" \) 2>/dev/null | head -50
```

### VER/VAL 보고서
```bash
ls .vibecmmi/docs/ver-report-*.md .vibecmmi/docs/val-report-*.md 2>/dev/null
```

## 3단계: 순방향 추적성 검사 (Spec → 하위 산출물)

각 Spec에 대해 다음 체인을 검증한다:

### 3a. Spec → Tasks (WBS)
- `SPEC-{NNN}/tasks.md` 존재 확인
- Gap: Spec 있으나 tasks 없음 → 업무 분해 필요

### 3b. Spec → Issue
- Spec의 tasks에서 issue 참조 확인
- Issue 목록에서 `spec: SPEC-NNN` 검색 (GitHub: `gh issue list`, GitLab: `glab issue list`)
- Gap: Spec 있으나 issue 없음 → issue 생성 필요

### 3c. Spec → Contract
- Spec의 Dependencies에서 contract 파일 확인
- `.vibecmmi/contracts/`에 해당 파일 존재 확인
- Gap: API/interface spec 있으나 contract 없음

### 3d. Issue → Code
- `git log --grep="issue: #{N}"`으로 커밋 확인
- Gap: Issue 있으나 커밋 없음 → 미구현

### 3e. Code → Test
- 구현 파일에 대응하는 테스트 파일 존재 확인
- Gap: 소스 있으나 테스트 없음 → 테스트 필요

### 3f. Spec → VER/VAL
- `ver-report-SPEC-{NNN}.md`, `val-report-SPEC-{NNN}.md` 존재 확인
- Gap: 구현 완료되었으나 검증 없음

## 4단계: 역방향 추적성 검사 (하위 산출물 → Spec)

### 4a. 고아 Issue — Spec 없는 Issue
```bash
# 플랫폼 감지 (references/git-platform.md 참조)
REMOTE_URL=$(git remote get-url origin 2>/dev/null)
if echo "$REMOTE_URL" | grep -qi "github.com"; then
  gh issue list --state all --limit 100 --json number,title,body 2>/dev/null
elif echo "$REMOTE_URL" | grep -qi "gitlab"; then
  glab issue list --all --per-page 100 2>/dev/null
fi
```
각 issue에서 `spec: SPEC-` 참조 유무 확인.

### 4b. 고아 코드 — Issue 없는 커밋
```bash
git log --oneline --all | grep -v "issue:" | grep -v "Merge" | head -20
```

### 4c. 고아 테스트 — 대응 구현 없는 테스트
삭제된 기능, 이름 변경된 파일에 대한 테스트 잔존 확인.

## 5단계: Spec별 추적성 파일 갱신

각 Spec의 추적성 파일을 **갱신(UPDATE)**한다.

### 개별 파일 갱신 — `.vibecmmi/docs/traceability/SPEC-{NNN}.md`

1. 기존 파일을 **Read**로 읽는다
2. 수집한 데이터로 **Edit**으로 갱신한다 (전체 덮어쓰기 금지)
3. 파일이 없으면 **Write**로 새로 생성:

```markdown
# Traceability — SPEC-{NNN}: {Feature Name}

> Last audit: {date}

## AC → Task → Issue → Code → Test

| AC | Task | Issue | Contract | Source | Test | Status |
|----|------|-------|----------|--------|------|--------|
| AC-1 | Task 1 | #3 | todo.ts | routes/todos.ts | todos.test.ts | ✅ |
| AC-2 | Task 2 | #4 | — | — | — | ❌ Missing |

## Gaps
- AC-2: Code and test not yet linked
```

### 고아 파일 갱신 — `.vibecmmi/docs/traceability/orphans.md`

```markdown
# Orphan Items

> Last audit: {date}

## Spec 없는 Issue
| Issue | Title | Action |
|-------|-------|--------|
| #7 | {title} | Link to spec or create one |

## Issue 없는 커밋
| Commit | Message | Action |
|--------|---------|--------|
| {hash} | {msg} | Tag with issue reference |

## 테스트 없는 코드
| Source File | Action |
|-------------|--------|
| {path} | Write tests |
```

## 6단계: 추적성 인덱스 갱신

`.vibecmmi/docs/traceability/index.md`를 **Read → Edit으로 갱신**:

```markdown
# Traceability — Index

> Overall coverage: {N}% | Last audit: {date}

| Spec | Issues | Code | Tests | VER | VAL | Status |
|------|--------|------|-------|-----|-----|--------|
| SPEC-001 | 3/3 | 3/3 | 2/3 | ✅ | - | In Progress |
| SPEC-002 | 0/4 | - | - | - | - | Pending |

Orphan items: see [orphans.md](orphans.md)
```

## 7단계: 쓰기 후 검증

갱신된 파일들이 정상인지 확인:
```bash
ls .vibecmmi/docs/traceability/
```
각 index.md와 개별 파일의 정합성 확인.

## 8단계: 보고서 생성

```
📊 추적성 보고서 — {date}

체인 커버리지:
  Spec → Tasks:     {N}/{total} ({%})
  Spec → Issue:     {N}/{total} ({%})
  Issue → Code:     {N}/{total} ({%})
  Code → Test:      {N}/{total} ({%})
  Spec → VER/VAL:   {N}/{total} ({%})

고아 항목:
  Spec 없는 Issue: {N}
  Issue 없는 커밋: {N}
  테스트 없는 코드: {N}

전체 추적성: {%}
```

## 실행 시점
- Baseline Gate 전 — 모든 항목이 연결되어 있는지 확인
- 기능 구현 후 — 새 코드가 추적되고 있는지 검증
- 스프린트 리뷰 중 — 전체 건전성 점검

## 후속 조치
- Gap 발견 → 연결 수정, 누락 항목 생성
- 모두 연결됨 → **Baseline Gate** (vibecmmi-baseline) 준비 완료
- 반복적 Gap → **Root Cause Analysis** (vibecmmi-car) 고려
