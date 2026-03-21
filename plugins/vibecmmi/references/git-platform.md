# VibeCMMI Git 플랫폼 감지 및 명령어 매핑

> 모든 VibeCMMI 스킬과 에이전트가 Issue/MR/PR 관련 작업 시 참조하는 공통 규칙.
> Git remote URL을 분석하여 GitHub / GitLab을 자동 판별하고, 적절한 CLI 명령어를 사용한다.

---

## 1. 플랫폼 감지 방법

### 감지 명령어

```bash
git remote get-url origin 2>/dev/null
```

### 판별 규칙

| remote URL 패턴 | 플랫폼 | CLI 도구 |
|-----------------|--------|----------|
| `github.com` 포함 | **GitHub** | `gh` |
| `gitlab.com` 또는 GitLab 자체 호스팅 | **GitLab** | `glab` |
| 위 어디에도 해당하지 않음 | **알 수 없음** | Issue 관리 건너뜀 (로컬만 유지) |
| remote 없음 | **로컬 전용** | Issue 관리 건너뜀 |

### 감지 스크립트 (Bash)

```bash
REMOTE_URL=$(git remote get-url origin 2>/dev/null)
if [ -z "$REMOTE_URL" ]; then
  GIT_PLATFORM="none"
elif echo "$REMOTE_URL" | grep -qi "github.com"; then
  GIT_PLATFORM="github"
elif echo "$REMOTE_URL" | grep -qi "gitlab"; then
  GIT_PLATFORM="gitlab"
else
  GIT_PLATFORM="unknown"
fi
echo "플랫폼: $GIT_PLATFORM"
```

---

## 2. Issue 관련 명령어 매핑

### Issue 생성

| 작업 | GitHub (`gh`) | GitLab (`glab`) |
|------|---------------|-----------------|
| Issue 생성 | `gh issue create --title "{제목}" --body "{내용}" --label "{라벨}"` | `glab issue create --title "{제목}" --description "{내용}" --label "{라벨}"` |
| Issue 목록 | `gh issue list --state open --limit 20` | `glab issue list --state opened --per-page 20` |
| Issue 목록 (전체) | `gh issue list --state all --limit 100 --json number,title,labels,state` | `glab issue list --all --per-page 100` |
| Issue 검색 | `gh issue list --label "bug" --search "{키워드}"` | `glab issue list --label "bug" --search "{키워드}"` |
| Issue 닫기 | `gh issue close {번호}` | `glab issue close {번호}` |

### PR / MR 관련

| 작업 | GitHub (`gh`) | GitLab (`glab`) |
|------|---------------|-----------------|
| PR/MR 생성 | `gh pr create --title "{제목}" --body "{내용}"` | `glab mr create --title "{제목}" --description "{내용}"` |
| PR/MR 목록 | `gh pr list` | `glab mr list` |
| PR/MR 상세 | `gh pr view {번호}` | `glab mr view {번호}` |

### 기타

| 작업 | GitHub (`gh`) | GitLab (`glab`) |
|------|---------------|-----------------|
| CI/CD 상태 | `gh run list` | `glab ci list` |
| 릴리스 생성 | `gh release create v{X.Y.Z}` | `glab release create v{X.Y.Z}` |
| API 호출 | `gh api {endpoint}` | `glab api {endpoint}` |

---

## 3. 사용 규칙

### 스킬/에이전트에서의 사용 패턴

Issue 관련 작업을 수행할 때 다음 패턴을 따른다:

```bash
# 1. 플랫폼 감지
REMOTE_URL=$(git remote get-url origin 2>/dev/null)

# 2. 플랫폼별 분기 실행
if echo "$REMOTE_URL" | grep -qi "github.com"; then
  # GitHub
  gh issue create --title "{제목}" --body "{내용}" --label "{라벨}"
elif echo "$REMOTE_URL" | grep -qi "gitlab"; then
  # GitLab
  glab issue create --title "{제목}" --description "{내용}" --label "{라벨}"
else
  # remote 없음 또는 판별 불가 — 건너뜀
  echo "Git remote를 감지할 수 없어 Issue 생성을 건너뜁니다. 로컬 task 목록만 유지합니다."
fi
```

### CLI 도구 미설치 시

- `gh` 미설치: `gh auth status` 실행 시 에러 → GitHub Issue 생성 건너뜀
- `glab` 미설치: `glab auth status` 실행 시 에러 → GitLab Issue 생성 건너뜀
- 어느 경우든 **로컬 tasks.md 기반 관리는 항상 유지**

### 용어 통일

문서에서 플랫폼 중립적으로 표현할 때:

| 플랫폼 중립 용어 | GitHub | GitLab |
|------------------|--------|--------|
| **Issue** | Issue | Issue |
| **병합 요청** | Pull Request (PR) | Merge Request (MR) |
| **CI/CD** | GitHub Actions | GitLab CI/CD |
| **코드 저장소** | Repository | Project |

---

## 4. settings.local.json 권한

GitLab CLI 사용을 위해 `.claude/settings.local.json`에 다음 권한이 필요하다:

```json
{
  "permissions": {
    "allow": [
      "Bash(glab:*)"
    ]
  }
}
```

`gh:*`는 이미 등록되어 있어야 한다.

---

## 5. 에이전트 필수 실행 규칙

**모든 에이전트와 스킬은 Issue/PR/MR/CI 관련 작업 시 반드시 다음을 실행해야 한다:**

### 세션 시작 시 1회 플랫폼 감지

에이전트가 Issue 관련 작업을 수행하기 전에 **반드시 Bash로 플랫폼 감지**를 실행한다:

```bash
# 반드시 Bash로 실행하여 결과를 확인
REMOTE_URL=$(git remote get-url origin 2>/dev/null)
echo "Remote: $REMOTE_URL"
```

결과에 따라:
- `github.com` 포함 → 이후 모든 Issue/PR 명령에 `gh` 사용
- `gitlab` 포함 → 이후 모든 Issue/MR 명령에 `glab` 사용
- 없음/판별 불가 → Issue 기능 건너뜀 (로컬 tasks.md만 유지)

### 에이전트별 사용 시점

| 에이전트/스킬 | 사용하는 Git 기능 | 감지 필수 |
|---------------|------------------|-----------|
| vibecmmi-spec | Issue 생성 (WBS의 Task별) | ✅ |
| vibecmmi-tester | Issue 등록 (VER/VAL 불일치) | ✅ |
| vibecmmi-trace | Issue 목록 조회 (추적성 검증) | ✅ |
| vibecmmi-car | Issue 검색 (버그 패턴) | ✅ |
| vibecmmi-metrics | Issue 통계 (클로즈 속도) | ✅ |
| vibecmmi-status | Issue 현황 조회 | ✅ |
| vibecmmi-deployer | 릴리스 생성 | ✅ |
| vibecmmi-reviewer | PR/MR 코멘트 | ✅ |

### `gh` 또는 `glab`만 하드코딩하는 것은 금지

```
금지: gh issue create --title "..."    ← GitHub 전용, GitLab에서 동작 안 함
금지: glab issue create --title "..."  ← GitLab 전용, GitHub에서 동작 안 함

필수: 먼저 플랫폼 감지 → 결과에 따라 gh 또는 glab 사용
```
