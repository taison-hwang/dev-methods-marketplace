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
