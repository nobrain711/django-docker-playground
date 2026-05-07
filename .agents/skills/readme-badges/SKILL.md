---
name: readme-badges
description: Project-local guidance for adding README badges and technology icons. Use when creating or updating badge/icon blocks in README.md, including Shields.io badges, Simple Icons logos, GitHub Actions status badges, license badges, Docker badges, Python/Django/DRF badges, and repository metadata badges.
---

# README Badges

## Overview

Use this skill only for README badge and icon blocks. Keep badge work separate from README prose writing so the visual metadata stays focused, consistent, and easy to maintain.

## Badge Sources

- Use Shields.io badge URLs for status, technology, license, and metadata badges.
- Use Simple Icons logo names through Shields.io `logo=` when the icon is available.
- Prefer official GitHub Actions badge URLs for workflow status once workflows exist.
- Do not add badges for tools that are not actually used in the repository.

## Placement

Place badges directly under the README title.

```md
# Django Docker Playground

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-planned-092E20?logo=django&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-planned-2496ED?logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
```

## Badge Selection

For this repository, start with only badges that match the current state:

- `License`: Use when `LICENSE` exists.
- `Python`: Use after the Python version is known or keep `3.x` for early bootstrap documentation.
- `Django`: Use `planned` until Django is actually added.
- `Docker`: Use `planned` until Docker files exist.
- `DRF`: Use `planned` until `djangorestframework` is added.
- `GitHub Actions`: Add only after a workflow file exists under `.github/workflows`.

## Style Rules

- Keep badge labels short.
- Use consistent color choices across related badges.
- Prefer flat default Shields.io badges unless the project already uses another style.
- Use `logoColor=white` for dark or saturated colors.
- Avoid decorative badge overload. Four to six useful badges are usually enough.

## GitHub Actions Badge

After a workflow exists, prefer the official badge format:

```md
![CI](https://github.com/<owner>/<repo>/actions/workflows/<workflow-file>.yml/badge.svg)
```

Use the real owner, repository, and workflow filename. Do not invent these values.

## Maintenance Rules

- Update badges when project status changes from `planned` to actual versions or workflow status.
- Remove badges for removed tools.
- Keep badge markdown near the top of `README.md`; do not scatter badges across sections.
