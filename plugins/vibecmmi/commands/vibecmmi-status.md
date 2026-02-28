---
name: vibecmmi-status
description: Report comprehensive VibeCMMI project status. Shows spec progress, open issues, latest VER/VAL results, and metrics summary.
---

# /vibecmmi-status

Report comprehensive VibeCMMI project status.

## Collected Data

### 1. Spec Status
```bash
ls .vibecmmi/docs/specs/SPEC-*.md 2>/dev/null | wc -l
cat .vibecmmi/docs/traceability.md
```

### 2. Issue Status
```bash
gh issue list --state open --limit 20 2>/dev/null
```

### 3. Latest Verification Results
```bash
ls -t .vibecmmi/docs/ver-report-*.md .vibecmmi/docs/val-report-*.md 2>/dev/null | head -6
```

### 4. Code Quality Snapshot
```bash
npx tsc --noEmit 2>&1 | tail -5
npx eslint . --quiet 2>&1 | tail -5
npm audit --audit-level=high 2>&1 | tail -5
```

### 5. ADR / CAR Count
```bash
ls .vibecmmi/docs/adr/ADR-*.md .vibecmmi/docs/car/CAR-*.md 2>/dev/null | wc -l
```

## Output Format
```markdown
# VibeCMMI Status Report — {date}

## 📋 Specs: {done}/{total}
## 🎫 Issues: {open}/{total} (Critical: {N})
## ✅ Latest Verification: VER {result}, VAL {result}
## 📊 Code Quality: TS {errors}, ESLint {warnings}, Coverage {N}%
## 📝 Documents: {N} ADRs, {N} CARs
## 🏷️ Latest Release: {git describe}
```
