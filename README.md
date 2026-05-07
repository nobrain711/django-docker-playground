# Django Docker Playground

Django와 Docker를 함께 학습하기 위한 실습용 저장소입니다. 현재는 Django 애플리케이션을 Docker 기반으로 구성하기 전, 프로젝트 기본 문서와 Codex 작업용 로컬 skill을 정리하는 단계입니다.

## Status

현재 저장소에는 기본 `.gitignore`, `LICENSE`, 임시 `README.md`, 그리고 프로젝트 전용 Codex 지침이 추가되어 있습니다.

아직 Django 프로젝트, Docker 설정, GitHub Actions 워크플로는 생성되지 않았습니다.

## Local Skills

이 저장소에서는 작업 목적별로 로컬 skill을 분리해서 사용합니다.

- `.agents/skills/drf-api-toolkit/SKILL.md`: Django REST Framework API 설계와 패키지 선택 기준을 다룹니다.
- `.agents/skills/readme-writer/SKILL.md`: README 본문 작성 규칙을 다룹니다.
- `.agents/skills/readme-badges/SKILL.md`: README badge와 기술 아이콘 작성 규칙을 다룹니다.

자세한 사용 기준은 `AGENTS.md`에 정리되어 있습니다.

## Planned Setup

앞으로 아래 항목을 순서대로 추가할 예정입니다.

- Django 프로젝트 구조 생성
- Dockerfile과 Docker Compose 설정 추가
- 개발용 환경 변수 예시 파일 추가
- 기본 실행 방법 문서화
- GitHub Actions 기반 자동 검증 설정

## Development

아직 실행 가능한 Django 서버는 없습니다. Django와 Docker 설정이 추가된 뒤 실제 실행 명령을 이 섹션에 정리합니다.

## License

이 프로젝트는 MIT License를 사용합니다.
