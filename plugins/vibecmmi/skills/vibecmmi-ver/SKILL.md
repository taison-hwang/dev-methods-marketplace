---
name: vibecmmi-ver
description: >
  Verification Gate procedure. "Did we build it right?"
  Technical correctness: type check, lint, unit tests, build, contract compliance.
---

# VibeCMMI Verification Gate (VER)

"Did we build it right?" — Technical correctness verification.

## Checklist

### 1. TypeScript Type Check
```bash
npx tsc --noEmit 2>&1
```
Pass: 0 errors

### 2. ESLint
```bash
npx eslint . --max-warnings 0 2>&1
```
Pass: 0 errors, 0 warnings

### 3. Unit Tests + Coverage
```bash
npx vitest run --coverage 2>&1
```
Pass: All tests pass, coverage meets threshold

### 4. Build
```bash
npm run build 2>&1
```
Pass: Exit code 0

### 5. Contract Compliance
Compare `.vibecmmi/contracts/*.ts` types against implementation:
- API request/response types match
- DB schema compatible with contract types
- No missing fields or wrong types

## VER Report — `.vibecmmi/docs/ver-report-SPEC-{NNN}.md`

| Item | Result | Detail |
|------|--------|--------|
| TypeScript | ✅/❌ | {N} errors |
| ESLint | ✅/❌ | {N} errors, {N} warnings |
| Unit Tests | ✅/❌ | {pass}/{total} (coverage {N}%) |
| Build | ✅/❌ | {result} |
| Contract | ✅/❌ | {mismatch count} |

**VER Verdict**: ✅/❌

## On Failure
1. Report issues to Developer via Planner
2. Critical issues: fix immediately, re-run VER
3. Unfixable issues: register in risk register
