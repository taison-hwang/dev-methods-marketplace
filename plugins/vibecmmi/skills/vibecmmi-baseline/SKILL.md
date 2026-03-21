---
name: vibecmmi-baseline
description: >
  배포 전 품질 게이트를 실행합니다. VER/VAL/보안 스캔 결과를 종합 확인하고
  배포 가능 여부를 판단하는 Baseline Gate 절차입니다.
  배포, 릴리스, 또는 버전 태그를 준비할 때 사용합니다 — 배포 준비 상태 확인,
  릴리스 전 품질 체크리스트 실행, 모든 게이트가 통과하는지 확인.
  다음과 같은 요청 시 실행: "배포 준비 됐는지 확인", "릴리스 체크", "배포해도 되나", "baseline gate",
  "배포 가능?", "릴리스 준비", "ready to deploy?", "pre-deployment check",
  "can we release this?", 또는 배포 준비 상태를 검증하는 모든 요청.
---

# VibeCMMI Baseline Gate

배포 전 품질 게이트입니다. 릴리스 태그를 생성하거나 배포하기 전에 **모든 필수 게이트를 통과**해야 합니다.

> **Document I/O Rules**: 모든 문서 읽기/쓰기는 `../../references/document-io-rules.md`의 공통 규칙을 따른다.
> 핵심: 보고서는 index.md에서 경로 확인 후 읽기, 기존 파일은 갱신(UPDATE), 쓰기 후 검증.

## 1단계: 필수 보고서 수집

다음 보고서를 찾아서 읽습니다:

| 보고서 | 위치 | 목적 |
|--------|------|------|
| VER 보고서 | `.vibecmmi/docs/ver-report-SPEC-{NNN}.md` | 기술적 검증 |
| VAL 보고서 | `.vibecmmi/docs/val-report-SPEC-{NNN}.md` | 요구사항 검증 |
| 추적성 | `.vibecmmi/docs/traceability/index.md` → 개별 Spec 파일 | 전체 체인 연결 |

보고서가 없거나 오래된 경우:
- VER 누락 → **vibecmmi-ver** 스킬을 먼저 실행
- VAL 누락 → **vibecmmi-val** 스킬을 먼저 실행
- 추적성 불완전 → **vibecmmi-trace** 스킬을 먼저 실행

## 2단계: 보안 스캔 실행

프로젝트의 기술 스택에 적합한 보안 검사를 실행합니다:

| 스택 | 명령어 |
|------|--------|
| Node.js | `npm audit --audit-level=high` |
| Python | `pip audit` or `safety check` |
| Go | `govulncheck ./...` |
| Rust | `cargo audit` |

통과 기준: Critical 또는 High 심각도 취약점이 0개여야 합니다.

## 3단계: 모든 게이트 검증

| # | 게이트 | 검증 방법 | 필수 |
|---|--------|----------|------|
| 1 | VER 통과 | VER 보고서에서 모든 항목 ✅ | Yes |
| 2 | VAL 통과 | VAL 보고서에서 모든 AC ✅ | Yes |
| 3 | 보안 통과 | Critical/High 취약점 0개 | Yes |
| 4 | 위험 등록부 최신 | `.vibecmmi/docs/risk-register.md` 존재 및 갱신됨 | Yes |
| 5 | 추적성 완료 | **vibecmmi-trace** 실행 또는 `.vibecmmi/docs/traceability.md` 확인 — 100% 체인 커버리지 필요 | Yes |
| 6 | ADR 기록됨 | 새로운 기술 결정이 문서화됨 (해당 사항이 있는 경우) | 조건부 |

## 4단계: 판정

- **모든 필수 게이트 통과** →
  ```
  ✅ Baseline Gate PASSED — 배포 승인
  ```

- **하나라도 실패** →
  ```
  ❌ Baseline Gate FAILED — 배포 차단
  실패한 게이트:
  - [실패한 각 게이트와 사유 나열]
  ```

## 5단계: 릴리스 준비 (통과 시에만)

1. **버전 결정** — 마지막 태그 이후의 커밋을 분석:
   - 새 기능 → **minor** 버전 올림 (0.X.0)
   - 버그 수정 → **patch** 버전 올림 (0.0.X)
   - 호환성 깨지는 변경 → **major** 버전 올림 (X.0.0)

2. **CHANGELOG 갱신** — 마지막 릴리스 이후 변경 사항 요약

3. **git 태그 생성**:
   ```bash
   git tag -a v{X.Y.Z} -m "Release v{X.Y.Z}: {요약}"
   ```

4. **보고**:
   ```
   ✅ Baseline Gate PASSED
   버전: v{X.Y.Z}
   게이트: VER ✅ | VAL ✅ | Security ✅ | Risk ✅ | Traceability ✅

   배포 준비 완료. 태그를 푸시하세요: git push origin v{X.Y.Z}
   ```
