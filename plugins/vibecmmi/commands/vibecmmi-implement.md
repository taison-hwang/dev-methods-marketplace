---
name: vibecmmi-implement
description: 특정 SPEC에 대한 5단계 Story Pipeline을 실행합니다. 각 Story는 Design → Implement+Test → Verify → QA → Trace를 에이전트 간 통신이 포함된 동시 파이프라인으로 거칩니다.
---

# /vibecmmi-implement

주어진 SPEC 번호에 대해 Story Pipeline 워크플로우를 실행합니다.

## 사용법

```
/vibecmmi-implement SPEC-003
```

## 전제 조건 확인

1. `.vibecmmi/docs/specs/SPEC-{NNN}/spec.md` 존재 (AC 포함)
2. `.vibecmmi/docs/specs/SPEC-{NNN}/tasks.md` 존재 (계층적 WBS)
3. `.vibecmmi/docs/file-ownership.md` 소유권 정의 존재
4. `.vibecmmi/CONVENTIONS.md` 존재
5. **인프라 구동 확인**: `docker compose ps` — 필요한 서비스가 healthy 상태
   - 인프라 미준비 시 → `vibecmmi-infra` 스킬로 먼저 준비

전제 조건 미충족 시, 해당 Phase를 먼저 실행하도록 안내한다.

## 워크플로우

### 1단계: WBS 로드 및 Pipeline 스케줄 구성

1. `SPEC-{NNN}/tasks.md` 읽기 — Epic/Story/Task/Sub-task 계층 확인
2. 의존관계 그래프 분석 — Story 간 의존관계 파악
3. Pipeline 실행 계획 읽기 — 병렬/순차 스케줄 확인

```
독립 Story → 파이프라인에 동시 투입
의존 Story → 선행 Story의 Stage 2 완료 후 투입
```

### 2단계: Story 루프 실행

**각 Story에 대해 Step A~F를 순서대로 실행한다. 어떤 Step도 건너뛰지 않는다.**

```
for each Story:
  Step A: Stage 1 — Design (설계)
  Step B: 설계 리뷰 + 구현 계획 + QA Gate
  Step C: Stage 2 — Implement + Test (TDD)
  Step D: Stage 3 — Verify (VER/VAL/보안/리뷰)
  Step E: Stage 4+5 — QA (E2E) + Trace (추적성)  ← 건너뛰기 금지
  Step F: Story 완료 확인 (체크리스트)
end for

Step G: 전체 통합 최종 검증 (모든 Story 완료 후)
```

#### Step A: Stage 1 — Design

```
architect[design]    ──→ architect[contract]
architect[adr]       ──┐ 병렬
architect[ownership] ──┘
```

- 상세 설계서 + Contract + ADR + File Ownership
- **완료 조건**: design.md + Contract 파일 생성

#### Step B: 설계 리뷰 + 구현 계획 + QA Gate

- 설계 리뷰 5개 카테고리 OK
- impl-plan.md + test-plan.md 완성
- 품질보증 게이트 Phase 1-3 통과
- **미통과 시 Step A로 되돌아감**

#### Step C: Stage 2 — Implement + Test (TDD)

```
Simple:  developer[single]           순차
Medium:  developer[BE] + [FE]        병렬
Complex: developer[BE] + [FE] + [DB] 병렬 + tmux
```

각 developer가 **RED → GREEN → REFACTOR → COMMIT** 실행.

**완료 조건**: 모든 Task 구현 + 단위 테스트 PASS + 추적성 갱신

#### Step D: Stage 3 — Verify

```
tester[ver] + tester[val] + security-auditor + reviewer (4개 동시)
```

**완료 조건**: VER PASS + VAL PASS + 보안 PASS + 리뷰 PASS

**실패 시**: Step C부터 재실행 (최대 5회)

#### Step E: Stage 4+5 — QA (E2E) + Trace

> **이 Step은 건너뛸 수 없다. 실행하지 않으면 Story는 미완료이다.**
> **E2E에서 mock 사용은 절대 금지. 실제 인프라(Docker)에 연결해야 한다.**

```
qa[e2e] + trace (병렬 실행)
```

**qa[e2e]** — Bash로 순서대로 실제 실행:

1. `docker compose ps` → 인프라 healthy 확인 (unhealthy면 `docker compose up -d`)
2. DB 초기화 + 시드 데이터 삽입 (`npx prisma migrate reset --force` → `npx prisma db seed`)
3. 앱 서버 구동 (`npm run dev &` → health 확인)
4. E2E 테스트 **Bash로 실제 실행** — mock 금지, 실제 DB/API 연결
5. 정리 (서버 종료) + QA 보고서 생성

**trace**: 추적성 체인 검증 + 고아 탐지 + 갱신 + 커버리지 산출

**완료 조건**:

- [ ] 인프라 healthy 확인됨
- [ ] 시드 데이터 삽입 완료 (빈 DB 금지)
- [ ] E2E Bash 실제 실행 (mock 금지)
- [ ] E2E 전체 PASS + QA 보고서 생성
- [ ] 추적성 검증 완료

**QA 실패 시**: Step C부터 재실행 (최대 5회)

#### Step F: Story 완료 확인

```
Story S{X.Y} 완료 체크리스트:
  □ design.md + Contract 생성 완료
  □ 설계 리뷰 통과
  □ 모든 Task 구현 + 단위 테스트 PASS
  □ VER + VAL + 보안 + 리뷰 PASS
  □ E2E 테스트 실행 및 PASS        ← 건너뛰기 금지
  □ QA 보고서 생성                 ← 건너뛰기 금지
  □ 추적성 검증 완료               ← 건너뛰기 금지

모든 항목 체크 → Story 완료 → 다음 Story로 진행
미체크 항목 → 해당 Stage로 되돌아가 보완
```

### 3단계: 에이전트 간 피드백

| 실패 유형 | 되돌아가는 Step | 최대 재시도 |
|-----------|----------------|-------------|
| VER/VAL 실패 | Step C → Step D 재실행 | 5회 |
| E2E 실패 | Step C → Step D → Step E 재실행 | 5회 |
| Contract 불일치 | Step A → 전체 재실행 | 5회 |
| 5회 연속 실패 | Story 일시 중지 + 사용자 보고 | - |

### Step G: 전체 통합 최종 검증

**모든 Story의 Step F 통과 후 반드시 실행. 건너뛰기 금지.**

1. 전체 프로젝트 빌드 실행 (Bash)
2. 전체 통합 E2E 테스트 (Bash로 실제 실행)
3. 전체 추적성 최종 검증
4. VER/VAL/QA 통합 보고서 생성

**통합 실패 시**: 원인 Story의 해당 Step으로 되돌아가 수정

### 4단계: 요약

```
SPEC-{NNN} 구현 완료

Story 루프 결과 (Story별 5-Stage):
  Story S1.1: Design→Implement({N}테스트)→Verify→QA(E2E {N}개)→Trace({N}%)  ✅
  Story S1.2: Design→Implement({N}테스트)→Verify→QA(E2E {N}개)→Trace({N}%)  ✅
  전체 통합: 빌드 OK, E2E {pass}/{total}, 추적성 {N}%

테스트:
  단위: {pass}/{total} (커버리지 {N}%)
  E2E:  {pass}/{total} (Story별 + 전체)
  추적성: {N}%

검증: VER {pass/fail} | VAL {N}/{N} | QA {pass/fail} | 보안 {pass/fail}
커밋: {N}개 ([vibe] 태그)

다음: 모두 통과 → PR 리뷰 요청
      실패 항목 → 수정 후 재실행
```
