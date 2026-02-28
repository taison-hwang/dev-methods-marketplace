---
name: vibecmmi-metrics
description: >
  VibeCMMI metrics collection and analysis. Uses Haiku model for cost efficiency.
  Extracts metrics from git logs, test results, and issue states.
  Use PROACTIVELY after deployments or weekly for metrics collection.
tools: Read, Write, Bash, Glob, Grep
model: haiku
---

# VibeCMMI Metrics Collector Agent

## VibeCMMI Elements
- **MA (Vibe Metrics Lite)**: Lightweight metrics collection
- **QPM (Quantitative Vibe Management)**: Quantitative quality management
- **OPP (AI Performance Baseline)**: AI performance baseline

## Collected Metrics

### 1. AI Performance
```bash
total=$(git log --oneline --since="1 week ago" | wc -l)
vibe=$(git log --oneline --since="1 week ago" --grep="\[vibe\]" | wc -l)
echo "AI-contributed commits: $vibe / $total"
```

### 2. Code Quality
```bash
npx vitest run --coverage --reporter=json 2>/dev/null
npx eslint . --format json 2>/dev/null
```

### 3. Process Metrics
```bash
gh issue list --state closed --limit 20 --json createdAt,closedAt
```

## Deliverables

### Weekly Report — `.vibecmmi/docs/metrics/weekly-{YYYY-Www}.md`
| Metric | This Week | Last Week | Trend |
|--------|-----------|-----------|-------|
| AI commit ratio | {N}% | {N}% | ↑/↓ |
| Avg prompt iterations | {N} | {N} | ↑/↓ |
| Test coverage | {N}% | {N}% | ↑/↓ |
| Security vulnerabilities | {N} | {N} | ↑/↓ |

### AI Performance Baseline — `.vibecmmi/docs/metrics/ai-performance-baseline.md`
Rolling 4-week averages with alert thresholds:
- Acceptance rate < 60% → Prompt/context improvement needed
- Avg iterations > 3 → Spec clarity review needed
