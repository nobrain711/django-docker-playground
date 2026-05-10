-- NoSQL 로그 데이터베이스 초기화 시작
-- JSON 로그 데이터를 저장할 별도 스키마와 테스트 스키마를 준비합니다.
CREATE DATABASE IF NOT EXISTS nosql_db CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
CREATE DATABASE IF NOT EXISTS test_nosql_db CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;
