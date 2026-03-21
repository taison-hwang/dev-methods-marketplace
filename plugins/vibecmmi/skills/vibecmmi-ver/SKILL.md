---
name: vibecmmi-ver
description: >
  코드의 기술적 정확성을 검증합니다. 타입 체크, 린팅, 단위 테스트, 빌드, 컨트랙트 준수 여부를 확인하는
  Verification Gate ("제대로 만들었는가?") 절차입니다.
  코드의 기술적 검증이 필요할 때 사용합니다 — 테스트 실행, 타입 체크, 린팅,
  프로젝트 빌드, 또는 구현이 인터페이스 Contract과 일치하는지 확인.
  다음과 같은 요청 시 실행: "코드 검증해줘", "테스트 돌려줘", "빌드 확인", "타입 체크", "린트 실행",
  "코드 품질 확인", "제대로 구현됐는지 확인", "verify the code", "run verification",
  "check if the build passes", 또는 코드 정확성을 검증하는 모든 요청.
---

# VibeCMMI Verification Gate (VER)

"제대로 만들었는가?" — 코드가 기술적으로 정확한지 검증합니다.

> **Document I/O Rules**: 모든 문서 읽기/쓰기는 `../../references/document-io-rules.md`의 공통 규칙을 따른다.
> 핵심: 기존 VER 보고서는 갱신(UPDATE), Spec은 index.md부터 읽기, 쓰기 후 검증.

## 1단계: 기술 스택 감지

명령어를 실행하기 전에, 이 프로젝트가 어떤 기술 스택을 사용하는지 파악합니다.
다음 소스를 순서대로 확인합니다:

1. `.vibecmmi/CONVENTIONS.md` → "Tech Stack" 섹션 확인
2. `CLAUDE.md` → 기술 스택 정보 확인
3. 프로젝트 루트 설정 파일: `package.json`, `pyproject.toml`, `requirements.txt`, `go.mod`, `Cargo.toml`, `build.gradle`

이를 통해 각 검증 단계에서 어떤 명령어를 실행할지 결정합니다.

## 2단계: 검증 체크리스트 실행

감지된 스택에 따라 각 검사를 실행합니다. 도구가 설치되어 있지 않으면 전체 검증을 실패 처리하지 않고 해당 항목을 기록하고 넘어갑니다.

### 검사 1: 타입 안전성

| 스택 | 명령어 | 통과 기준 |
|------|--------|----------|
| TypeScript | `npx tsc --noEmit` | 에러 0개 |
| Python (mypy) | `mypy .` | 에러 0개 |
| Python (pyright) | `pyright` | 에러 0개 |
| Go | `go vet ./...` | 이슈 0개 |
| Rust | `cargo check` | 에러 0개 |
| 타입 체커 미설정 | 건너뜀 — N/A로 표기 |

### 검사 2: 린팅

| 스택 | 명령어 | 통과 기준 |
|------|--------|----------|
| TypeScript/JS | `npx eslint . --max-warnings 0` | 에러 0개, 경고 0개 |
| Python (ruff) | `ruff check .` | 위반 0개 |
| Python (flake8) | `flake8 .` | 위반 0개 |
| Go | `golangci-lint run` | 이슈 0개 |
| Rust | `cargo clippy -- -D warnings` | 경고 0개 |
| 린터 미설정 | 건너뜀 — N/A로 표기 |

### 검사 3: 단위 테스트 + 커버리지

| 스택 | 명령어 | 통과 기준 |
|------|--------|----------|
| Node.js (vitest) | `npx vitest run --coverage` | 전체 통과, 커버리지 ≥ 임계값 |
| Node.js (jest) | `npx jest --coverage` | 전체 통과 |
| Python | `pytest --cov` | 전체 통과 |
| Go | `go test -cover ./...` | 전체 통과 |
| Rust | `cargo test` | 전체 통과 |

### 검사 4: 빌드

| 스택 | 명령어 | 통과 기준 |
|------|--------|----------|
| Node.js | `npm run build` | 종료 코드 0 |
| Go | `go build ./...` | 종료 코드 0 |
| Rust | `cargo build` | 종료 코드 0 |
| Python | `pyproject.toml`에서 빌드/컴파일 명령어 존재 확인 | 종료 코드 0 |

### 검사 5: Contract 준수

`.vibecmmi/contracts/`에 파일이 있는 경우에만:
1. 각 Contract 파일(타입 정의 / 인터페이스) 읽기
2. 실제 구현과 비교
3. 확인: API 요청/응답 타입 일치, DB 스키마 호환, 누락 필드 없음

Contract이 없으면 N/A로 표기합니다.

### 검사 6: Frontend 검증 (FE가 있는 프로젝트만)

FE 코드가 존재하면 (`src/components/` 또는 `src/pages/` 디렉토리 존재 시) 반드시 실행한다.

| 검사 | 명령어 | 통과 기준 |
|------|--------|----------|
| 컴포넌트 테스트 | `npx vitest run tests/components/` | 전체 통과 |
| 페이지 테스트 | `npx vitest run tests/pages/` | 전체 통과 |
| 훅 테스트 | `npx vitest run tests/hooks/` | 전체 통과 |
| FE 빌드 | `npm run build` (Next.js/Vite 등) | 종료 코드 0 |
| 접근성 검사 | `npx axe` 또는 린트 규칙 내 접근성 검사 | Critical 위반 0개 |

**FE 코드가 존재하는데 FE 테스트를 실행하지 않으면 VER PASS를 발행하지 않는다.**

## 3단계: VER 보고서 생성

이 검증이 어떤 SPEC을 대상으로 하는지 확인합니다:
- 최근 커밋에서 `spec: SPEC-NNN` 참조 확인
- `.vibecmmi/docs/traceability/index.md`에서 진행 중인 Spec 확인
- 불분명한 경우 사용자에게 질문

기존 보고서가 있으면 **Read → Edit으로 갱신**, 없으면 **Write로 새로 생성**:
`.vibecmmi/docs/ver-report-SPEC-{NNN}.md`:

```markdown
# VER Report — SPEC-{NNN}

Date: {YYYY-MM-DD}

| Item | Result | Detail |
|------|--------|--------|
| Type Safety | ✅/❌/N/A | {에러 수 또는 "미설정"} |
| Linting | ✅/❌/N/A | {이슈 수} |
| Unit Tests | ✅/❌ | {통과}/{전체} (커버리지 {N}%) |
| Build | ✅/❌ | {종료 코드, 에러 요약} |
| Contract Compliance | ✅/❌/N/A | {불일치 세부사항} |
| Frontend Tests | ✅/❌/N/A | {통과}/{전체} (FE 커버리지 {N}%) |
| FE Build | ✅/❌/N/A | {종료 코드} |
| Accessibility | ✅/❌/N/A | {Critical 위반 수} |

**VER Verdict: ✅ PASS / ❌ FAIL**
```

## 4단계: 실패 처리 — 자동 수정 + 재실행

테스트 실패를 "보고만 하고 끝내는" 것은 치명적 결함이다.
VER은 반드시 **실패를 수정하고 테스트를 재실행하여 통과를 확인**해야 한다.

### 자동 수정 사이클 (최대 5회)

```
1회차: 실패 발견
  → 에러 메시지 분석
  → 원인 코드 수정
  → 해당 테스트만 재실행
  → 통과? → 다음 체크로 이동
  → 실패? → 2회차

2회차: 다른 접근 시도
  → 수정 방식 변경
  → 재실행
  → 통과? → 다음 체크로 이동
  → 실패? → 3회차

3회차: 최종 시도
  → 재실행
  → 통과? → 다음 체크로 이동
  → 실패? → 사용자에게 보고 (구체적 에러 로그 포함)
```

### 실행 결과 기록

모든 테스트 실행 결과를 VER Report에 기록:
- 실행 명령어
- 통과/실패 테스트 수
- 실패한 테스트의 구체적 에러 메시지
- 커버리지 수치
- 수정 시도 내역 (몇 회차에서 통과했는지)

### 절대 규칙
- **테스트를 실행하지 않고 VER PASS를 발행하지 않는다**
- **테스트가 없으면 테스트를 먼저 작성한 후 실행한다**
- **"테스트 환경이 안 된다"는 VER PASS 사유가 아니다** — N/A로 표기하되, 사용자에게 환경 설정을 요청한다

## 5단계: 쓰기 후 검증

```bash
ls .vibecmmi/docs/ver-report-SPEC-{NNN}.md
```
보고서 존재 및 Verdict 내용 확인.

## 후속 조치

- VER 통과 → **VAL** (vibecmmi-val 스킬)을 실행하여 구현이 요구사항과 일치하는지 검증
- VER 실패 → 이슈 수정 후 VER 재실행
- VER과 VAL 모두 통과 → **Baseline Gate** (vibecmmi-baseline 스킬) 준비 완료
