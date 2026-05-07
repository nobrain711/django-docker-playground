-- NoSQL 로그 테이블 초기화 시작
-- 구조가 유동적인 로그 부가 정보는 JSON 컬럼(context)에 저장합니다.
CREATE TABLE IF NOT EXISTS nosql_db.logs (
    id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    level VARCHAR(20) NOT NULL,
    message VARCHAR(1000) NOT NULL,
    context JSON NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    INDEX idx_logs_level (level),
    INDEX idx_logs_created_at (created_at),
    CHECK (
        context IS NULL
        OR JSON_VALID(context)
    )
) ENGINE = InnoDB;