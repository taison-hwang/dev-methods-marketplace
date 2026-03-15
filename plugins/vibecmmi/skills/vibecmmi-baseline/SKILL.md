---
name: vibecmmi-baseline
description: >
  배포 전 품질 게이트를 실행합니다. VER/VAL/보안 스캔 결과를 종합 확인하고
  배포 가능 여부를 판단하는 Baseline Gate 절차입니다.
  Use this whenever preparing to deploy, release, or tag a version — checking deployment readiness,
  running the pre-release quality checklist, verifying all gates pass before going live.
  Triggers for: "배포 준비 됐는지 확인", "릴리스 체크", "배포해도 되나", "baseline gate",
  "배포 가능?", "릴리스 준비", "ready to deploy?", "pre-deployment check",
  "can we release this?", or any deployment readiness verification.
---

# VibeCMMI Baseline Gate

Pre-deployment quality gate. **All required gates must pass** before creating a release tag or deploying.

> **Document I/O Rules**: 모든 문서 읽기/쓰기는 `../../references/document-io-rules.md`의 공통 규칙을 따른다.
> 핵심: 보고서는 index.md에서 경로 확인 후 읽기, 기존 파일은 갱신(UPDATE), 쓰기 후 검증.

## Step 1: Collect Required Reports

Find and read these reports:

| Report | Location | Purpose |
|--------|----------|---------|
| VER Report | `.vibecmmi/docs/ver-report-SPEC-{NNN}.md` | Technical verification |
| VAL Report | `.vibecmmi/docs/val-report-SPEC-{NNN}.md` | Requirements validation |
| Traceability | `.vibecmmi/docs/traceability/index.md` → 개별 Spec 파일 | Full chain linkage |

If reports are missing or outdated:
- Missing VER → run the **vibecmmi-ver** skill first
- Missing VAL → run the **vibecmmi-val** skill first
- Traceability incomplete → run the **vibecmmi-trace** skill first

## Step 2: Run Security Scan

Run a security check appropriate to the project's tech stack:

| Stack | Command |
|-------|---------|
| Node.js | `npm audit --audit-level=high` |
| Python | `pip audit` or `safety check` |
| Go | `govulncheck ./...` |
| Rust | `cargo audit` |

Pass criteria: zero Critical or High severity vulnerabilities.

## Step 3: Verify All Gates

| # | Gate | How to Verify | Required |
|---|------|---------------|----------|
| 1 | VER passed | VER report shows all items ✅ | Yes |
| 2 | VAL passed | VAL report shows all AC ✅ | Yes |
| 3 | Security clean | Zero Critical/High vulnerabilities | Yes |
| 4 | Risk register current | `.vibecmmi/docs/risk-register.md` exists and updated | Yes |
| 5 | Traceability complete | Run **vibecmmi-trace** or check `.vibecmmi/docs/traceability.md` — 100% chain coverage required | Yes |
| 6 | ADR recorded | New technical decisions documented (if any were made) | Conditional |

## Step 4: Verdict

- **All required gates pass** →
  ```
  ✅ Baseline Gate PASSED — deployment approved
  ```

- **Any gate fails** →
  ```
  ❌ Baseline Gate FAILED — deployment blocked
  Failed gates:
  - [list each failed gate with reason]
  ```

## Step 5: Prepare Release (on pass only)

1. **Determine version** — analyze commits since the last tag:
   - New feature → bump **minor** (0.X.0)
   - Bug fix → bump **patch** (0.0.X)
   - Breaking change → bump **major** (X.0.0)

2. **Update CHANGELOG** — summarize changes since last release

3. **Create git tag**:
   ```bash
   git tag -a v{X.Y.Z} -m "Release v{X.Y.Z}: {summary}"
   ```

4. **Report**:
   ```
   ✅ Baseline Gate PASSED
   Version: v{X.Y.Z}
   Gates: VER ✅ | VAL ✅ | Security ✅ | Risk ✅ | Traceability ✅

   Ready to deploy. Push the tag: git push origin v{X.Y.Z}
   ```
