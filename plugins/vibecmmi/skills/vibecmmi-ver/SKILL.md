---
name: vibecmmi-ver
description: >
  코드의 기술적 정확성을 검증합니다. 타입 체크, 린팅, 단위 테스트, 빌드, 컨트랙트 준수 여부를 확인하는
  Verification Gate ("제대로 만들었는가?") 절차입니다.
  Use this whenever code needs technical verification — running tests, checking types, linting,
  building the project, or confirming implementation matches interface contracts.
  Triggers for: "코드 검증해줘", "테스트 돌려줘", "빌드 확인", "타입 체크", "린트 실행",
  "코드 품질 확인", "제대로 구현됐는지 확인", "verify the code", "run verification",
  "check if the build passes", or any request to verify code correctness.
---

# VibeCMMI Verification Gate (VER)

"Did we build it right?" — Verify that the code is technically correct.

> **Document I/O Rules**: 모든 문서 읽기/쓰기는 `../../references/document-io-rules.md`의 공통 규칙을 따른다.
> 핵심: 기존 VER 보고서는 갱신(UPDATE), Spec은 index.md부터 읽기, 쓰기 후 검증.

## Step 1: Detect the Tech Stack

Before running any commands, figure out what tech stack this project uses.
Check these sources in order:

1. `.vibecmmi/CONVENTIONS.md` → look for the "Tech Stack" section
2. `CLAUDE.md` → look for tech stack info
3. Project root config files: `package.json`, `pyproject.toml`, `requirements.txt`, `go.mod`, `Cargo.toml`, `build.gradle`

This determines which commands to run in each verification step.

## Step 2: Run Verification Checklist

Execute each check based on the detected stack. If a tool isn't installed, note it and move on rather than failing the entire verification.

### Check 1: Type Safety

| Stack | Command | Pass criteria |
|-------|---------|---------------|
| TypeScript | `npx tsc --noEmit` | 0 errors |
| Python (mypy) | `mypy .` | 0 errors |
| Python (pyright) | `pyright` | 0 errors |
| Go | `go vet ./...` | 0 issues |
| Rust | `cargo check` | 0 errors |
| No type checker configured | Skip — mark as N/A |

### Check 2: Linting

| Stack | Command | Pass criteria |
|-------|---------|---------------|
| TypeScript/JS | `npx eslint . --max-warnings 0` | 0 errors, 0 warnings |
| Python (ruff) | `ruff check .` | 0 violations |
| Python (flake8) | `flake8 .` | 0 violations |
| Go | `golangci-lint run` | 0 issues |
| Rust | `cargo clippy -- -D warnings` | 0 warnings |
| No linter configured | Skip — mark as N/A |

### Check 3: Unit Tests + Coverage

| Stack | Command | Pass criteria |
|-------|---------|---------------|
| Node.js (vitest) | `npx vitest run --coverage` | All pass, coverage ≥ threshold |
| Node.js (jest) | `npx jest --coverage` | All pass |
| Python | `pytest --cov` | All pass |
| Go | `go test -cover ./...` | All pass |
| Rust | `cargo test` | All pass |

### Check 4: Build

| Stack | Command | Pass criteria |
|-------|---------|---------------|
| Node.js | `npm run build` | Exit code 0 |
| Go | `go build ./...` | Exit code 0 |
| Rust | `cargo build` | Exit code 0 |
| Python | Check if build/compile command exists in `pyproject.toml` | Exit code 0 |

### Check 5: Contract Compliance

Only if `.vibecmmi/contracts/` contains files:
1. Read each contract file (type definitions / interfaces)
2. Compare against the actual implementation
3. Check: API request/response types match, DB schema compatible, no missing fields

If no contracts exist, mark as N/A.

## Step 3: Generate VER Report

Determine which SPEC this verification covers:
- Check recent commits for `spec: SPEC-NNN` references
- Read `.vibecmmi/docs/traceability/index.md`에서 진행 중인 Spec 확인
- If unclear, ask the user

기존 보고서가 있으면 **Read → Edit으로 갱신**, 없으면 **Write로 새로 생성**:
`.vibecmmi/docs/ver-report-SPEC-{NNN}.md`:

```markdown
# VER Report — SPEC-{NNN}

Date: {YYYY-MM-DD}

| Item | Result | Detail |
|------|--------|--------|
| Type Safety | ✅/❌/N/A | {error count or "not configured"} |
| Linting | ✅/❌/N/A | {issue count} |
| Unit Tests | ✅/❌ | {pass}/{total} (coverage {N}%) |
| Build | ✅/❌ | {exit code, error summary} |
| Contract Compliance | ✅/❌/N/A | {mismatch details} |

**VER Verdict: ✅ PASS / ❌ FAIL**
```

## Step 4: Handle Failures

If any check fails:
1. List specific failures with file locations and error messages
2. For critical issues (type errors, test failures, build errors): suggest concrete fixes
3. After the user fixes them, re-run only the failed checks
4. Update the VER report with final results

## Step 5: Post-Write Verification

```bash
ls .vibecmmi/docs/ver-report-SPEC-{NNN}.md
```
보고서 존재 및 Verdict 내용 확인.

## Next Steps

- VER passed → run **VAL** (vibecmmi-val skill) to verify the implementation matches requirements
- VER failed → fix issues, re-run VER
- Both VER and VAL passed → ready for **Baseline Gate** (vibecmmi-baseline skill)
