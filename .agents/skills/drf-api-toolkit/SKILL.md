---
name: drf-api-toolkit
description: Project-local Django REST Framework API guidance for this Django Docker playground. Use when designing DRF APIs, selecting API packages, creating serializers/viewsets/routers, adding authentication/authorization, generating OpenAPI docs, or planning GitHub issues for DRF work.
---

# DRF API Toolkit

## Overview

Use this skill to keep Django REST Framework decisions conservative and aligned with the current project stage. The source inspiration is `nioperas06/awesome-django-rest-framework`, an awesome list of DRF packages, tutorials, best practices, and common issues.

Source: https://github.com/nioperas06/awesome-django-rest-framework

## Default Stack

Start small. Do not install every package from an awesome list.

- Use `djangorestframework` as the required API foundation.
- Use `drf-spectacular` when API schema or Swagger/OpenAPI docs are needed.
- Use `django-filter` when list endpoints need query filtering.
- Use `djangorestframework-simplejwt` only when token/JWT auth is explicitly required.
- Use built-in DRF pagination first before adding pagination packages.
- Use built-in DRF permissions first before adding authorization packages.

## Package Selection

When selecting packages, use this order:

1. Prefer DRF built-ins when they cover the need cleanly.
2. Add one focused package only when it removes clear custom code or establishes a common API convention.
3. Explain why the package is needed in the issue, PR, or commit body.
4. Avoid packages for visualization, export formats, social auth, OAuth2, nested writes, role systems, or JSON:API until the project has a concrete feature requiring them.

Good first additions for this project:

- `drf-spectacular`: OpenAPI 3 schema and Swagger UI.
- `django-filter`: Query parameter filtering for list APIs.
- `djangorestframework-simplejwt`: JWT access/refresh tokens, only after auth is part of scope.

## API Implementation

For basic resources, prefer this shape:

- `serializers.py` for request/response shape.
- `views.py` with `ModelViewSet` only when CRUD is actually required.
- `urls.py` with DRF routers for conventional REST endpoints.
- `permissions.py` only when permissions outgrow simple built-ins.
- Tests for serializers, permissions, and endpoint behavior before broad refactors.

Keep serializers explicit. Avoid dynamic field packages until repeated serializer variants become a real maintenance issue.

## Issue Planning

For DRF issues, include:

- Endpoint goal and resource name.
- Required model fields, serializer fields, and validation rules.
- Auth and permission expectations.
- Filtering, ordering, pagination, and schema requirements.
- Completion criteria with tests and GitHub Actions passing.

## Commit Guidance

Use scoped Conventional Commits for DRF work, for example `feat(api): add product endpoints`, `docs(api): document DRF setup`, or `test(api): cover serializer validation`.
