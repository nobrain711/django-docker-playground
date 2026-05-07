---
name: readme-writer
description: Project-local README writing guidance for this Django Docker playground. Use when creating, updating, polishing, or localizing README.md in this repository, especially when headings should stay in English and body text should be written in natural Korean.
---

# README Writer

## Overview

Use this skill when writing this repository's `README.md`. Keep Markdown headings in English and write body text in natural Korean so the document stays easy to scan on GitHub while remaining comfortable for Korean readers.

## Language Rules

- Write all Markdown headings in English, including `#`, `##`, and `###`.
- Write body paragraphs, bullet descriptions, notes, and explanations in Korean.
- Keep commands, file paths, package names, environment variables, API names, and code identifiers in their original form.
- Avoid stiff translation, marketing copy, and exaggerated claims.
- If a feature is not implemented yet, describe it as planned or in progress.

## Repository Rules

- Read the repository before writing: `README.md`, `AGENTS.md`, `.gitignore`, Docker files, Django files, dependency files, and test files when present.
- Use only commands that are actually supported by the repository.
- For the current bootstrap stage, keep the README short and honest.
- When Docker, Django, DRF, or GitHub Actions are added later, update setup and testing sections with real commands.

## Recommended Sections

Choose only sections that match the current state.

- `# Django Docker Playground`: 프로젝트 이름과 한 줄 설명.
- `## Overview`: 현재 프로젝트 목적과 진행 상태.
- `## Tech Stack`: 확인된 기술만 작성.
- `## Getting Started`: 로컬 실행 절차.
- `## Docker`: Docker Compose 실행 방법이 생긴 뒤 작성.
- `## API`: DRF API가 생긴 뒤 작성.
- `## Testing`: 테스트 또는 GitHub Actions가 생긴 뒤 작성.
- `## Project Structure`: 파일 구조가 의미 있게 생긴 뒤 작성.
- `## License`: `LICENSE`가 있으므로 포함 가능.

## Writing Style

- Start with what this project is for.
- Prefer concrete setup steps over broad project descriptions.
- Use bullets when they improve scanning, but keep short paragraphs for context.
- Do not invent roadmaps, features, endpoints, or commands.
- Use "현재는 ... 단계입니다" when the repository is still being prepared.
