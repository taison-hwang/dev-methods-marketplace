---
name: vibecmmi-car
description: >
  반복 발생하는 버그나 문제의 근본 원인을 5 Whys 기법으로 분석하고,
  재발 방지 대책을 수립하여 즉시 적용하는 Root Cause Analysis 절차입니다.
  같은 유형의 버그가 계속 재발하거나, 유사한 이슈 패턴이 나타나거나,
  AI 에이전트가 같은 실수를 반복하거나, 문제 발생 원인을 파악하고 싶을 때 사용합니다.
  다음과 같은 요청 시 실행: "이 버그가 또 생겼어", "같은 문제가 반복", "왜 자꾸 이러지",
  "근본 원인 분석", "root cause analysis", "왜 이 문제가 계속 발생하지",
  "why does this keep happening", "investigate recurring bug", 또는
  문제가 왜 계속 발생하는지 분석하는 모든 요청.
---

# VibeCMMI Root Cause Analysis (CAR)

문제가 왜 반복적으로 발생하는지 분석하고, 재발을 방지하기 위한 조치를 수립합니다.

> **Document I/O Rules**: 모든 문서 읽기/쓰기는 `../../references/document-io-rules.md`의 공통 규칙을 따른다.
> 핵심: car/ 디렉토리에 index.md 필수, 기존 파일은 갱신(UPDATE), 쓰기 후 검증.

## 적용 시점

- 같은 유형의 버그가 **2회 이상** 발생
- 같은 리뷰 피드백이 계속 반복
- AI 에이전트가 같은 종류의 실수를 반복
- 여러 기능에 걸쳐 유사한 실패 패턴이 나타남

## 1단계: 증거 수집

문제의 모든 발생 사례를 수집합니다. 여러 소스를 검색합니다:

```bash
# Issue에서 패턴 검색 (GitHub/GitLab)
# GitHub
gh issue list --label "bug" --search "{keyword}" 2>/dev/null
# GitLab
glab issue list --label "bug" --search "{keyword}" 2>/dev/null

# git 이력에서 관련 수정 검색
git log --all --grep="{keyword}" --oneline

# 코드에서 관련 변경 검색
git log --all --diff-filter=M -- "{related-file-pattern}" --oneline
```

각 발생 사례의 타임라인을 작성합니다: 언제 발생했는지, 증상이 무엇이었는지, 매번 어떤 수정이 적용되었는지.

## 2단계: 5 Whys 분석

표면적 원인을 넘어 깊이 파고듭니다. 목표는 **시스템적 Gap** — 누락된 규칙, 테스트, 또는 프로세스 — 을 찾는 것이며, 사람이나 AI를 탓하는 것이 아닙니다.

1. **Why** 이 버그가 발생했는가? → {직접적 원인}
2. **Why** {직접적 원인}이 존재하는가? → {중간 원인}
3. **Why** {중간 원인}이 발생했는가? → {더 깊은 원인}
4. **Why** {더 깊은 원인}이 존재하는가? → {구조적 원인}
5. **Why** {구조적 원인}이 더 일찍 발견되지 않았는가? → **근본 원인**

절대로 "사람 실수" 또는 "AI 환각"에서 끝내지 마세요 — 그것은 증상이지 근본 원인이 아닙니다. 질문하세요: 이것을 방지했어야 할 프로세스나 검사는 무엇인가?

## 3단계: 예방 조치 도출 및 적용

근본 원인에 따라 적절한 수정을 선택하고 **즉시 적용**합니다:

| 근본 원인 유형 | 수행할 작업 |
|----------------|------------|
| 코딩 규칙 누락 | `.vibecmmi/CONVENTIONS.md`에 규칙 추가 |
| 자동 검사 누락 | CI 검사, linter 규칙, 또는 pre-commit hook 추가 |
| 불명확한 명세 | Spec 템플릿 개선 또는 더 명확한 인수 기준 작성 |
| 불명확한 Contract | `.vibecmmi/contracts/`에 타입 추가 또는 정제 |
| 테스트 커버리지 누락 | 이 문제를 잡았을 특정 테스트 작성 |
| AI 컨텍스트 Gap | `CLAUDE.md` 또는 관련 에이전트 정의에 가이드 추가 |
| 반복적 AI 환각 | CONVENTIONS.md의 "Forbidden Patterns" 섹션에 추가 |

변경해야 할 사항을 문서화만 하지 말고 — **지금 바로 변경하세요**. CAR의 가치는 보고서가 아니라 예방에 있습니다.

## 4단계: CAR 보고서 작성

다음 CAR 번호를 확인합니다:
```bash
ls .vibecmmi/docs/car/CAR-*.md 2>/dev/null | sort -t'-' -k2 -n | tail -1
```

`.vibecmmi/docs/car/CAR-{NNN}-{slug}.md`를 생성합니다:

```markdown
# CAR-{NNN}: {설명적 제목}

## 증상
{사용자에게 보이는 현상. 무엇이 깨지는가.}

## 발생 이력

| # | 날짜 | 설명 | 적용된 수정 |
|---|------|------|------------|
| 1 | {date} | {발생 내용} | {수행한 조치} |
| 2 | {date} | {발생 내용} | {수행한 조치} |

## 5 Whys

1. Why: {답변}
2. Why: {답변}
3. Why: {답변}
4. Why: {답변}
5. Why: **{근본 원인}**

## 근본 원인
{시스템적 문제에 대한 명확한 한 문장 진술}

## 예방 조치

| 조치 | 대상 | 상태 |
|------|------|------|
| {수행한 작업} | {변경한 파일 또는 시스템} | ✅ Done |
| {보류 중인 작업} | {대상} | 🔄 Pending |

## 검증
{수정이 작동하는지 확인하는 방법 — 어떤 테스트를 실행하고, 무엇을 확인하는지}
```

## 5단계: CAR 인덱스 갱신

`.vibecmmi/docs/car/index.md`를 **Read → Edit으로 갱신** (새 CAR 행 추가).
파일이 없으면 Write로 새로 생성한다.

## 6단계: 쓰기 후 검증

```bash
ls .vibecmmi/docs/car/CAR-{NNN}-*.md
```
- 파일 존재 확인
- index.md에 새 CAR이 등록되어 있는지 확인

## 7단계: 수정 검증

1. 원래 버그를 발생시킨 조건을 재현
2. 예방 조치가 문제를 감지하거나 방지하는지 확인
3. 검증 결과를 반영하여 CAR 보고서 상태 갱신
