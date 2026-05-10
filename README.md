# Django Docker Playground

Django, Django REST Framework, MySQL, Docker Compose를 함께 학습하기 위한 실습용 저장소입니다. 현재는 JWT 인증 API, 로그인 로그 저장, 두 개의 MySQL database alias(`default`, `nosql`)를 사용하는 구성이 들어 있습니다.

## Overview

이 프로젝트는 Docker Compose로 MySQL 8.4와 Django backend를 함께 실행합니다. Django의 기본 SQL 데이터는 `sql_db`에 저장하고, 로그인 로그 모델은 database router를 통해 `nosql_db`에 저장합니다.

현재 backend는 컨테이너 시작 시 두 DB에 마이그레이션을 적용한 뒤 개발 서버를 실행합니다.

```text
python app/manage.py migrate --database default --noinput
python app/manage.py migrate --database nosql --noinput
python app/manage.py runserver 0.0.0.0:8000
```

## Tech Stack

- Python 3.12
- Django 6
- Django REST Framework
- Simple JWT
- drf-spectacular
- django-cors-headers
- MySQL 8.4
- Docker Compose

## Getting Started

개발 서버는 Docker Compose로 실행합니다.

```powershell
docker compose up -d backend
```

실행 후 host machine에서 아래 주소로 접근할 수 있습니다.

```text
http://localhost:8000
```

Swagger UI는 아래 URL에서 확인합니다.

```text
http://localhost:8000/api/docs/
```

## API

현재 인증 API는 아래 경로를 사용합니다.

- `POST /api/auth/login/`: username/password로 JWT `access`, `refresh` 발급
- `POST /api/auth/refresh/`: refresh token으로 access token 재발급
- `POST /api/auth/verify/`: token 유효성 확인
- `POST /api/auth/logout/`: refresh token blacklist 처리
- `GET /api/schema/`: OpenAPI schema
- `GET /api/docs/`: Swagger UI

Postman에서 로그인 테스트를 할 때는 `raw` JSON body를 사용합니다.

```json
{
  "username": "postman",
  "password": "postman-pass-123"
}
```

현재 로컬 DB에는 위 계정을 테스트용으로 생성해 둔 상태입니다. 새 DB volume에서 다시 시작하면 계정은 다시 만들어야 합니다.

```powershell
docker compose exec backend python app/manage.py shell -c "from django.contrib.auth import get_user_model; User=get_user_model(); User.objects.update_or_create(username='postman', defaults={'email':'postman@example.com'}); u=User.objects.get(username='postman'); u.set_password('postman-pass-123'); u.save()"
```

## Database

`DATABASES`에는 두 alias가 있습니다.

- `default`: `sql_db`, 사용자 `sql_admin`
- `nosql`: `nosql_db`, 사용자 `nosql_admin`

로그인 로그는 `auth.models.LoginLog` 모델로 저장되며, `app.db_routers.LoginLogRouter`가 app label `accounts`를 `nosql` DB로 라우팅합니다.

주의할 점은 초기 SQL의 `nosql_db.logs` 테이블과 Django 로그인 로그 테이블이 다르다는 것입니다. 현재 로그인 로그는 `logs`가 아니라 Django 마이그레이션으로 생성되는 아래 테이블에 저장됩니다.

```text
nosql_db.accounts_loginlog
```

로그 확인 SQL은 아래처럼 실행합니다.

```powershell
docker compose exec -T database mysql -unosql_admin -pnosql_admin_password nosql_db -e "SELECT id, username, user_id, success, failure_reason, ip_address, created_at FROM accounts_loginlog ORDER BY id DESC LIMIT 10;"
```

## Testing

전체 Django 테스트는 `manage.py`가 있는 `/backend/app`에서 실행해야 합니다. 컨테이너 기준 명령은 아래와 같습니다.

```powershell
docker compose run --rm --workdir /backend/app backend python manage.py test --noinput
```

현재 확인된 결과는 다음과 같습니다.

```text
Found 4 test(s).
Creating test database for alias 'default'...
Creating test database for alias 'nosql'...
....
Ran 4 tests in 1.519s

OK
Destroying test database for alias 'default'...
Destroying test database for alias 'nosql'...
```

## Test Database Notes

Django 테스트는 실제 DB를 직접 사용하지 않고 alias별 테스트 DB를 생성합니다.

- `default` alias: `test_sql_db`
- `nosql` alias: `test_nosql_db`

그래서 `backend/app/app/settings.py`에는 각 alias의 `TEST.NAME`이 명시되어 있고, Docker Compose는 아래 환경변수를 전달합니다.

```text
SQL_TEST_DB_NAME=test_sql_db
NOSQL_TEST_DB_NAME=test_nosql_db
```

MySQL 초기화 SQL도 테스트 DB와 권한을 함께 준비합니다.

- `database/init/001_create_sql_database.sql`: `sql_db`, `test_sql_db` 생성
- `database/init/002_create_nosql_database.sql`: `nosql_db`, `test_nosql_db` 생성
- `database/init/004_create_sql_users.sql`: `sql_admin`에게 `sql_db.*`, `test_sql_db.*` 권한 부여
- `database/init/005_create_nosql_users.sql`: `nosql_admin`에게 `nosql_db.*`, `test_nosql_db.*` 권한 부여

이미 생성된 Docker volume에는 `/docker-entrypoint-initdb.d/` SQL이 다시 실행되지 않습니다. 기존 volume에서 테스트 DB 권한 오류가 나면 root 계정으로 현재 컨테이너에 직접 적용해야 합니다.

```powershell
docker compose exec -T database mysql -uroot -proot_password -e "CREATE DATABASE IF NOT EXISTS test_sql_db CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci; GRANT ALL PRIVILEGES ON test_sql_db.* TO 'sql_admin'@'%'; CREATE DATABASE IF NOT EXISTS test_nosql_db CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci; GRANT ALL PRIVILEGES ON test_nosql_db.* TO 'nosql_admin'@'%'; FLUSH PRIVILEGES"
```

테스트 실행 중 `Can't create database 'test_sql_db'; database exists`가 나오면 이전 테스트 DB가 남아 있는 상태입니다. `--noinput`으로 실행하면 Django가 기존 테스트 DB를 삭제하고 다시 생성합니다.

## Project Structure

```text
backend/
  Dockerfile
  requirements.txt
  app/
    manage.py
    app/
      settings.py
      db_routers.py
      urls.py
    auth/
      models.py
      serializers.py
      tests.py
      urls.py
      views.py
database/
  Dockerfile
  conf.d/
  init/
docker-compose.yml
.env.example
```

## Notes for Future Agents

- README 본문은 한국어로 작성하고 Markdown heading은 영어로 유지합니다.
- DRF 관련 작업은 `.agents/skills/drf-api-toolkit/SKILL.md`를 먼저 확인합니다.
- README 수정은 `.agents/skills/readme-writer/SKILL.md` 규칙을 따릅니다.
- Postman에서 확인하는 로그인 로그는 `nosql_db.logs`가 아니라 `nosql_db.accounts_loginlog`입니다.
- 테스트가 0개로 잡히면 작업 디렉터리가 잘못된 것입니다. `/backend/app`에서 실행해야 합니다.
- Docker 밖에서 `python manage.py test`를 실행하려면 DB host를 `database`가 아니라 `127.0.0.1`로 맞춰야 합니다.

## License

이 프로젝트는 MIT License를 사용합니다.
