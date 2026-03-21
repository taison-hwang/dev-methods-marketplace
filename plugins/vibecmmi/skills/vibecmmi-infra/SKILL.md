---
name: vibecmmi-infra
description: >
  테스트 및 개발에 필요한 인프라(DB, 캐시, 스토리지, 메시지 큐 등)를 로컬 환경에 설치하고
  구동하여 실제 테스트가 가능한 상태로 준비합니다.
  프로젝트에 데이터베이스 설정, 로컬 인프라, Docker 컨테이너, 또는
  구현 시작 전 테스트 환경 준비가 필요한 경우 사용합니다.
  트리거: "인프라 준비", "DB 설치", "테스트 환경 셋업", "로컬 환경 구성",
  "Docker 설정", "setup infrastructure", "prepare test environment",
  또는 모든 로컬 개발 인프라 설정 요청.
---

# VibeCMMI 인프라 준비 (INFRA)

기술 스택에 맞는 로컬 인프라를 설치/구동하여, TDD와 E2E 테스트가 실제로 동작하는 환경을 보장한다.
**인프라 없이는 실제 테스트를 실행할 수 없으므로, 구현(Phase 3 Pipeline) 시작 전에 반드시 완료해야 한다.**

> **Document I/O Rules**: `../../references/document-io-rules.md`의 공통 규칙을 따른다.

## 1단계: 인프라 요구사항 분석

Spec과 기술 스택에서 필요한 인프라를 파악한다:

### 1a. 기술 스택 확인

```bash
cat .vibecmmi/CONVENTIONS.md   # 기술 스택 섹션 확인
cat .vibecmmi/docs/architecture.md  # 아키텍처에서 인프라 확인
```

### 1b. 인프라 카테고리별 필요 여부 판단

| 카테고리 | 예시 | 판단 기준 |
|----------|------|-----------|
| **데이터베이스** | PostgreSQL, MySQL, MongoDB, SQLite, Redis | Spec에 데이터 저장/조회 AC가 있는가? |
| **캐시** | Redis, Memcached | 성능 요건에 캐싱이 포함되어 있는가? |
| **스토리지** | MinIO (S3 호환), 로컬 파일 시스템 | 파일 업로드/다운로드 AC가 있는가? |
| **메시지 큐** | RabbitMQ, Kafka, Redis Pub/Sub | 비동기 처리, 이벤트 기반 AC가 있는가? |
| **검색 엔진** | Elasticsearch, Meilisearch | 검색 기능 AC가 있는가? |
| **인증/권한** | Keycloak, Auth0 로컬 에뮬레이터 | 인증/인가 AC가 있는가? |
| **이메일** | Mailhog, Mailtrap | 이메일 전송 AC가 있는가? |

AC에서 요구하지 않는 인프라는 설치하지 않는다.

## 2단계: 인프라 구성 방식 결정

### 우선순위 (위에서 아래로 시도)

1. **Docker Compose** (권장) — 가장 일관되고 재현 가능
2. **네이티브 설치** — Docker 불가 시 homebrew/apt 등으로 직접 설치
3. **인메모리/에뮬레이터** — 경량 대안 (SQLite, 로컬 파일 등)
4. **외부 서비스** — 불가피한 경우에만 (클라우드 Free Tier 등)

### Docker Compose 사용 시

프로젝트 루트에 `docker-compose.yml` (또는 `docker-compose.test.yml`) 생성:

```yaml
# docker-compose.yml — VibeCMMI 로컬 개발/테스트 인프라
version: '3.8'

services:
  # 예시: PostgreSQL
  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: ${DB_NAME:-app_dev}
      POSTGRES_USER: ${DB_USER:-dev}
      POSTGRES_PASSWORD: ${DB_PASSWORD:-devpass}
    ports:
      - "${DB_PORT:-5432}:5432"
    volumes:
      - db_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U dev"]
      interval: 5s
      timeout: 3s
      retries: 5

  # 예시: Redis
  cache:
    image: redis:7-alpine
    ports:
      - "${REDIS_PORT:-6379}:6379"
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 3s
      retries: 5

volumes:
  db_data:
```

### 환경 변수 파일

`.env.test` 파일 생성 (`.gitignore`에 `.env*` 추가):

```env
# VibeCMMI 테스트 환경 변수
DB_HOST=localhost
DB_PORT=5432
DB_NAME=app_test
DB_USER=dev
DB_PASSWORD=devpass
REDIS_HOST=localhost
REDIS_PORT=6379
```

## 3단계: 인프라 구동 및 헬스체크

### 3a. 구동

```bash
# Docker Compose
docker compose up -d

# 또는 네이티브
brew services start postgresql  # macOS 예시
```

### 3b. 헬스체크 — 모든 서비스가 Ready 상태인지 확인

```bash
# Docker 헬스체크 확인
docker compose ps

# 직접 연결 테스트
# PostgreSQL
pg_isready -h localhost -p 5432 -U dev

# Redis
redis-cli ping

# MongoDB
mongosh --eval "db.runCommand({ping:1})"
```

**모든 서비스가 healthy/ready 상태가 아니면 다음 단계로 진행하지 않는다.**

## 4단계: 데이터베이스 스키마/마이그레이션

DB가 필요한 경우:

1. **마이그레이션 도구 확인**: Prisma, Drizzle, Alembic, GORM, Diesel 등
2. **초기 스키마 적용**:

```bash
# Prisma 예시
npx prisma migrate dev --name init

# Alembic 예시
alembic upgrade head

# Go migrate 예시
migrate -path db/migrations -database "postgres://..." up
```

3. **시드 데이터** (필요 시): 테스트에 필요한 기초 데이터 삽입

## 5단계: 테스트 연결 검증

실제 테스트 코드에서 인프라에 연결 가능한지 확인:

```bash
# 간단한 연결 테스트 실행
npx vitest run tests/setup/  # 또는 해당 테스트 프레임워크
```

연결 실패 시:
- 환경 변수 확인
- 포트 충돌 확인 (`lsof -i :{port}`)
- 방화벽/네트워크 확인
- 수정 후 재시도 (최대 5회)

## 6단계: 인프라 구성 문서화

`.vibecmmi/docs/infra.md` 생성:

```markdown
# 인프라 구성 — {프로젝트명}

> 최종 갱신: {날짜}

## 서비스 목록

| 서비스 | 이미지/버전 | 포트 | 용도 | 상태 |
|--------|-------------|------|------|------|
| PostgreSQL | postgres:16-alpine | 5432 | 주 데이터베이스 | 구동 중 |
| Redis | redis:7-alpine | 6379 | 캐시/세션 | 구동 중 |

## 구동 방법

\`\`\`bash
# 시작
docker compose up -d

# 중지
docker compose down

# 데이터 초기화 (볼륨 포함 삭제)
docker compose down -v
\`\`\`

## 환경 변수

`.env.test` 참조. 테스트 실행 시 자동 로드.

## 마이그레이션

\`\`\`bash
{마이그레이션 명령어}
\`\`\`

## 트러블슈팅

| 증상 | 원인 | 해결 |
|------|------|------|
| 포트 충돌 | 기존 서비스가 해당 포트 사용 중 | `lsof -i :{port}`로 확인 후 중지 |
| 연결 거부 | 서비스 미구동 | `docker compose up -d` 재실행 |
```

## 7단계: 사후 검증

```bash
# docker-compose.yml 존재 확인
ls docker-compose.yml 2>/dev/null || ls docker-compose.test.yml 2>/dev/null

# .env.test 존재 확인
ls .env.test

# 인프라 문서 확인
ls .vibecmmi/docs/infra.md

# 모든 서비스 healthy 확인
docker compose ps
```

## 8단계: 보고

```
인프라 준비 완료

서비스:
  - {서비스1}: {이미지} (포트 {N}) — healthy
  - {서비스2}: {이미지} (포트 {N}) — healthy

구성 파일:
  - docker-compose.yml
  - .env.test
  - .vibecmmi/docs/infra.md

마이그레이션: {적용됨/해당없음}
연결 테스트: 통과

다음 단계: Story Pipeline 실행 준비 완료
```

## 인프라 관리 명령어 (개발 중 사용)

| 명령 | 설명 |
|------|------|
| `docker compose up -d` | 모든 서비스 시작 |
| `docker compose down` | 모든 서비스 중지 |
| `docker compose down -v` | 서비스 중지 + 데이터 삭제 |
| `docker compose logs {서비스}` | 로그 확인 |
| `docker compose ps` | 상태 확인 |
| `docker compose restart {서비스}` | 서비스 재시작 |

## 중요 원칙

- **인프라 없이 TDD/E2E 불가**: 이 단계를 건너뛰면 테스트가 mock만으로 동작하여 실제 동작을 검증할 수 없다
- **Docker Compose 우선**: 재현 가능한 환경이 최우선
- **헬스체크 필수**: 서비스가 ready 상태인지 확인 없이 다음 단계로 가지 않는다
- **.env.test 분리**: 개발/테스트 환경 변수를 코드에 하드코딩하지 않는다
- **인프라 변경 = 문서 갱신**: infra.md를 항상 최신으로 유지한다

---

## 실행 필수 규칙

**이 스킬의 모든 단계는 Bash 도구로 실제 실행해야 한다.**
"docker-compose.yml을 생성합니다"라고 설명만 하고 끝내는 것은 금지.

### 반드시 실행해야 하는 Bash 명령어

```bash
# 1. Docker Compose 파일 생성 후 반드시 실행
docker compose up -d

# 2. 헬스체크 — 모든 서비스가 healthy인지 반드시 확인
docker compose ps

# 3. DB 마이그레이션 — 반드시 실행
npx prisma migrate dev  # 또는 프로젝트에 맞는 마이그레이션 명령

# 4. 연결 테스트 — 반드시 실행
npx vitest run tests/setup/  # 또는 간단한 연결 확인 스크립트
```

**위 4개 명령어를 실행하지 않으면 인프라 준비는 미완료이다.**
docker-compose.yml 파일만 작성하고 `docker compose up -d`를 실행하지 않는 것은 인프라 준비가 아니다.
