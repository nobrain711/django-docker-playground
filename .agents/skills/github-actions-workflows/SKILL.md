---
name: github-actions-workflows
description: Create, update, review, and debug GitHub Actions workflows. Use when working on files under .github/workflows, CI/CD pipelines, pull_request checks, Django or Django REST Framework test actions, code review gates, job dependencies, workflow permissions, secrets, caching, matrices, or GitHub Actions failures.
---

# GitHub Actions Workflows

## Workflow

1. Inspect existing workflows before editing:
   - Read `.github/workflows/*.yml` and `.github/workflows/*.yaml`.
   - Check the repository structure for dependency files, test entry points, Docker Compose files, and app paths.
   - Preserve existing branch names, event triggers, indentation style, and naming conventions unless they are wrong for the request.

2. Choose the smallest reliable workflow shape:
   - Prefer one workflow file for related PR validation jobs.
   - Use separate jobs when one job should gate another with `needs`.
   - Use separate workflow files only when triggers, permissions, or ownership are meaningfully different.

3. Make validation run before expensive or noisy automation:
   - Put lint, tests, build, and type checks before review, deploy, notification, or comment-writing jobs.
   - Gate dependent jobs with `needs`.
   - Do not let AI code review or deploy jobs run when required tests fail.

4. Set least-privilege permissions:
   - Start with `contents: read`.
   - Add `pull-requests: write` only when a job comments on or updates PRs.
   - Add other permissions only with a clear need.

5. Keep secrets scoped to the job that needs them:
   - Use `secrets.*` only in the exact step or job requiring the secret.
   - Do not echo secrets or place them in generated artifacts.
   - For forked PRs, consider whether the event should be `pull_request`, `pull_request_target`, or disabled.

6. Verify the workflow after editing:
   - Check YAML formatting and indentation.
   - Confirm all referenced actions use stable major versions where possible.
   - Confirm each job has a clear failure mode.
   - Run local tests when available; otherwise explain why the workflow could not be executed locally.

## Common Patterns

Read `references/ci-patterns.md` when creating or modifying:

- Django or Django REST Framework CI
- pytest or `manage.py test` jobs
- Docker Compose based test jobs
- code review jobs that should run only after tests pass
- GitHub Actions permission, event, or secret handling

## Pull Request Gate Pattern

Use this structure when code review should run only after tests pass:

```yaml
jobs:
  django-rest-framework-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run tests
        run: python manage.py test

  code-review:
    needs: django-rest-framework-tests
    runs-on: ubuntu-latest
    steps:
      - name: Review
        run: echo "review step"
```

The dependent job is skipped automatically if the required test job fails.

## Review Checklist

Before finishing, check:

- Triggers match the requested branch and event.
- Required jobs run before dependent jobs.
- Dependency installation matches the repository files.
- Cache keys include lockfiles when lockfiles exist.
- Services or Docker containers have health checks when tests depend on them.
- Workflow permissions are not broader than needed.
- Secrets are not exposed to unsafe PR contexts.
- Job and step names explain the workflow in the GitHub UI.
