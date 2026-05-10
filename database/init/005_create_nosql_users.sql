-- NoSQL 로그 데이터베이스 사용자 초기화 시작
-- 로그 관리자, 로그 입력 전용, 로그 조회 전용 계정을 분리합니다.
-- 로컬 개발 DB 클라이언트 호환성을 위해 mysql_native_password 인증을 사용합니다.
CREATE USER IF NOT EXISTS 'nosql_admin' @'%' IDENTIFIED
WITH
    mysql_native_password BY 'nosql_admin_password';

CREATE USER IF NOT EXISTS 'nosql_writer' @'%' IDENTIFIED
WITH
    mysql_native_password BY 'nosql_writer_password';

CREATE USER IF NOT EXISTS 'nosql_readonly' @'%' IDENTIFIED
WITH
    mysql_native_password BY 'nosql_readonly_password';

GRANT ALL PRIVILEGES ON nosql_db.* TO 'nosql_admin' @'%';

GRANT ALL PRIVILEGES ON test_nosql_db.* TO 'nosql_admin' @'%';

GRANT INSERT ON nosql_db.logs TO 'nosql_writer' @'%';

GRANT SELECT ON nosql_db.logs TO 'nosql_readonly' @'%';

-- 생성한 NoSQL 로그 사용자 권한을 즉시 반영합니다.
FLUSH PRIVILEGES;
