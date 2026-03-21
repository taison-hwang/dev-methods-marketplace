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

### 2단계: Story Pipeline 실행 (병렬 최적화)

각 Story에 대해 5-Stage를 실행하되, 각 Stage 내부에서 에이전트를 병렬 배치한다.
의존관계 없는 Story들은 동시에 다른 Stage에 있을 수 있다.

#### Stage 1: Design — architect 병렬

> 상세 설계 가이드: `vibecmmi-design` 스킬 참조

```
architect[design]    ──→ architect[contract]  (설계 → Contract 도출)
architect[adr]       ──┐ 병렬 실행 (필요 시)
architect[ownership] ──┘
```

- **design**: 상세 설계서 작성 (4+1 View, 컴포넌트, API, 에러 처리, Mermaid 다이어그램)
- **contract**: 설계서에서 도출한 타입 정의
- 불명확 사항은 질문으로 해소 후 진행

#### Stage 2: Implement + Test — developer 병렬

복잡도에 따라 배치:

```
Simple:  developer[single]      → 순차 TDD
Medium:  developer[BE] + [FE]   → Agent Team 병렬
Complex: developer[BE] + [FE] + [DB] → Agent Team + tmux 병렬
```

각 developer가 소유 디렉토리에서 독립 TDD:

```
RED → GREEN → REFACTOR → COMMIT (각 Sub-task마다)
```

#### Stage 3: Verify — 4개 에이전트 동시 실행

```
tester[ver]       ──┐
tester[val]       ──┤ 4개 동시 (Subagent)
security-auditor  ──┤
reviewer          ──┘
```

#### Stage 4+5: QA + Trace — 병렬 실행

```
qa[e2e]  ──┐ 병렬 실행
trace    ──┘
```

- **qa**: 실제 인프라 E2E + 통합 + 경계값 테스트
- **trace**: 추적성 체인 검증 + 고아 항목 탐지 + 갱신
- QA 완료 후 Trace가 E2E 결과를 추적성에 반영

#### metrics (백그라운드)

Story 완료 시 metrics 수집 — 다음 Story와 병렬 실행

### 3단계: 에이전트 간 피드백

각 Stage 결과에 따라 자동 피드백:

```
VER/VAL 실패 → Stage 2로 되돌아가 수정 → 재검증 (최대 5회)
E2E 실패   → Stage 2로 되돌아가 수정 → Stage 3, 4 재실행
추적성 미달 → 테스트 추가 → Stage 3, 4 재검증
Contract 불일치 → Stage 1로 되돌아가 Contract 갱신
5회 실패 → 사용자에게 보고
```

### 4단계: 전체 통합 최종 검증

모든 Story의 5-Stage 완료 후:

1. 전체 프로젝트 빌드 실행
2. 전체 통합 E2E 테스트 (크로스 Story 시나리오)
3. 전체 추적성 최종 검증
4. VER/VAL/QA 통합 보고서 생성

### 5단계: 요약

```
SPEC-{NNN} 구현 완료

파이프라인 (Story별 5-Stage):
  Story S1.1: Design → Implement ({N}개 테스트) → Verify → QA (E2E {N}개) → Trace ({N}%)
  Story S1.2: Design → Implement ({N}개 테스트) → Verify → QA (E2E {N}개) → Trace ({N}%)
  전체 통합: 빌드 OK, E2E {pass}/{total}, 추적성 {N}%

테스트 실행:
  단위 테스트: {pass}/{total} (커버리지 {N}%)
  E2E 테스트:  {pass}/{total} (Story별 + 전체)
  추적성:      {N}%
  피드백 루프: {N}회

검증:
  VER: {pass/fail}
  VAL: {N}/{N} 수용 기준 충족
  QA:  {pass/fail}
  보안: {pass/fail}

커밋: {N}개 ([vibe] 태그 포함)

다음: 모두 통과 → PR 리뷰 요청
      실패 항목 → 수정 후 재실행
```
