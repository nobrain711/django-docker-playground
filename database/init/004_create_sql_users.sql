-- SQL 데이터베이스 사용자 초기화 시작
-- 마이그레이션/관리용, 애플리케이션 런타임용, 조회 전용 계정을 분리합니다.
-- 로컬 개발 DB 클라이언트 호환성을 위해 mysql_native_password 인증을 사용합니다.
CREATE USER IF NOT EXISTS 'sql_admin' @'%' IDENTIFIED
WITH
    mysql_native_password BY 'sql_admin_password';

CREATE USER IF NOT EXISTS 'sql_app' @'%' IDENTIFIED
WITH
    mysql_native_password BY 'sql_app_password';

CREATE USER IF NOT EXISTS 'sql_readonly' @'%' IDENTIFIED
WITH
    mysql_native_password BY 'sql_readonly_password';

GRANT ALL PRIVILEGES ON sql_db.* TO 'sql_admin' @'%';

GRANT ALL PRIVILEGES ON test_sql_db.* TO 'sql_admin' @'%';

GRANT SELECT, INSERT , UPDATE, DELETE ON sql_db.* TO 'sql_app' @'%';

GRANT SELECT ON sql_db.* TO 'sql_readonly' @'%';

-- 생성한 SQL 사용자 권한을 즉시 반영합니다.
FLUSH PRIVILEGES;
