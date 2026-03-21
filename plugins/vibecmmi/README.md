# VibeCMMI Plugin for Claude Code

> AI 기반 소프트웨어 개발을 위한 경량 CMMI 프레임워크

## 빠른 시작

```bash
# 1. 프로젝트 초기화
/vibecmmi-init

# 2. 기능 요청 (VibeCMMI 워크플로우가 자동으로 시작)
> "사용자 인증 기능 추가해 줘"

# 3. 프로젝트 현황 확인
/vibecmmi-status

# 4. 특정 Spec에 대한 구현 실행
/vibecmmi-implement SPEC-003
```

## 구성 요소

### 에이전트 (10개)

| Agent | 역할 | Model | 패턴 |
|-------|------|-------|------|
| `vibecmmi-planner` | Pipeline 오케스트레이션 + 감독 | Opus | Main session |
| `vibecmmi-spec-writer` | 요구사항 및 Spec 작성 | Sonnet | Subagent |
| `vibecmmi-architect` | 상세 설계, Contract, ADR | Opus | Subagent |
| `vibecmmi-developer` | TDD 구현 (BE/FE/DB 병렬) | Sonnet | Subagent / Team |
| `vibecmmi-tester` | VER + VAL (병렬 분리) | Sonnet | Subagent only |
| `vibecmmi-qa` | E2E 최종 품질 검증 | Sonnet | Subagent |
| `vibecmmi-security-auditor` | 보안 감사 (읽기 전용) | Sonnet | Subagent only |
| `vibecmmi-reviewer` | 코드 리뷰 및 CAR | Opus | Subagent |
| `vibecmmi-metrics` | 메트릭 수집 (Story별) | Haiku | Subagent |
| `vibecmmi-deployer` | Baseline Gate 및 배포 | Sonnet | Subagent |

### 스킬 (14개)

| Skill | 용도 |
|-------|------|
| `vibecmmi-run` | 전체 워크플로우 오케스트레이터 |
| `vibecmmi-init` | 프로젝트 초기화 |
| `vibecmmi-spec` | 요구사항 분석 → Spec → 계층적 WBS |
| `vibecmmi-design` | 상세 설계 (4+1 View) + 설계 리뷰 + 구현 계획 |
| `vibecmmi-test-plan` | 풀스택 테스트 계획 (L1/L2/L3) |
| `vibecmmi-qa-gate` | 품질보증 게이트 (설계↔구현↔테스트 정합성) |
| `vibecmmi-infra` | 테스트 인프라 준비 (DB, 캐시 등) |
| `vibecmmi-adr` | Architecture Decision Record |
| `vibecmmi-ver` | Verification Gate (기술 검증) |
| `vibecmmi-val` | Validation Check (요구사항 검증) |
| `vibecmmi-trace` | 추적성 검증 |
| `vibecmmi-baseline` | 배포 전 Baseline Gate |
| `vibecmmi-car` | 근본원인 분석 (5 Whys) |
| `vibecmmi-sync` | 문서 동기화 (수동 코드 변경 후 현행화) |

### 명령어 (3개)

| Command | 용도 |
|---------|------|
| `/vibecmmi-init` | 프로젝트 초기화 |
| `/vibecmmi-status` | 종합 프로젝트 현황 보고 |
| `/vibecmmi-implement SPEC-NNN` | Story Pipeline 실행 |

### Hook (4개)

| Hook | 이벤트 | 동작 |
|------|--------|------|
| `protect-contracts.py` | PreToolUse | contracts/ 접근을 Architect로 제한 |
| `enforce-commit-format.py` | PostToolUse | 커밋 형식 검증 |
| `verify-baseline-gate.py` | PreToolUse | git tag 시 Baseline Gate 검사 |
| `log-agent-metrics.py` | Stop | 에이전트 활동 메트릭 기록 |

## 워크플로우

```
Phase 1:   INIT     — 프로젝트 초기화
Phase 2:   SPECIFY  — 요구사항 → 계층적 WBS
Phase 2.5: INFRA    — 테스트 인프라 준비
Phase 3:   PIPELINE — 5-Stage Story Pipeline (병렬 실행)
             Stage 1: Design    — 상세 설계 + Contract + 설계 리뷰 + 구현 계획 + QA Gate
             Stage 2: Implement — TDD (BE/FE/DB 병렬)
             Stage 3: Verify    — VER + VAL + 보안 + 리뷰 (4개 동시)
             Stage 4: QA        — E2E 테스트 (실제 인프라)
             Stage 5: Trace     — 추적성 검증
           → 전체 통합 검증
Phase 4:   RELEASE  — 배포 준비
```

## License

MIT

---

*VibeCMMI v1.3 — "방법론이 Agent를 이끌고, Agent가 방법론을 실행한다"*
