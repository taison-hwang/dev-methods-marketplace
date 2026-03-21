---
name: vibecmmi-status
description: VibeCMMI 프로젝트의 종합 현황을 보고합니다. Spec 진행 상황, 미해결 이슈, 최신 VER/VAL 결과, 메트릭 요약을 표시합니다.
---

# /vibecmmi-status

VibeCMMI 프로젝트의 종합 현황을 보고합니다.

> **Git 플랫폼**: Issue/PR/MR 작업 시 반드시 `../../references/git-platform.md`의 플랫폼 감지를 먼저 실행한다.
> `gh`(GitHub) 또는 `glab`(GitLab)을 하드코딩하지 않고, `git remote get-url origin` 결과에 따라 분기한다.

## 수집 데이터

### 1. Spec 현황
```bash
ls .vibecmmi/docs/specs/SPEC-*.md 2>/dev/null | wc -l
cat .vibecmmi/docs/traceability.md
```

### 2. 이슈 현황
```bash
# GitHub
gh issue list --state open --limit 20 2>/dev/null
# GitLab
glab issue list --state opened --per-page 20 2>/dev/null
```

### 3. 최신 검증 결과
```bash
ls -t .vibecmmi/docs/ver-report-*.md .vibecmmi/docs/val-report-*.md 2>/dev/null | head -6
```

### 4. 코드 품질 스냅샷
```bash
npx tsc --noEmit 2>&1 | tail -5
npx eslint . --quiet 2>&1 | tail -5
npm audit --audit-level=high 2>&1 | tail -5
```

### 5. ADR / CAR 건수
```bash
ls .vibecmmi/docs/adr/ADR-*.md .vibecmmi/docs/car/CAR-*.md 2>/dev/null | wc -l
```

## 출력 형식
```markdown
# VibeCMMI 현황 보고서 — {date}

## 📋 Specs: {완료}/{전체}
## 🎫 이슈: {미해결}/{전체} (심각: {N}건)
## ✅ 최신 검증: VER {결과}, VAL {결과}
## 📊 코드 품질: TS {오류}건, ESLint {경고}건, Coverage {N}%
## 📝 문서: ADR {N}건, CAR {N}건
## 🏷️ 최신 릴리스: {git describe}
```
