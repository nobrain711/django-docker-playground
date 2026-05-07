# CI Patterns

## Django REST Framework Tests

Prefer the repository's established test command. If none exists, choose the first valid option:

1. `python manage.py test`
2. `pytest`
3. `docker compose run --rm <test-service>`

For a root Django project:

```yaml
- uses: actions/checkout@v4
- uses: actions/setup-python@v5
  with:
    python-version: "3.12"
    cache: "pip"
- name: Install dependencies
  run: |
    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt
- name: Run Django tests
  run: python manage.py test
```

For a `backend/` Django project:

```yaml
- name: Run Django tests
  working-directory: backend
  run: python manage.py test
```

## pytest

Use pytest when the repository has `pytest.ini`, `pyproject.toml` pytest config, or existing tests using pytest conventions.

```yaml
- name: Run pytest
  run: pytest
```

If Django settings are required, prefer the repository's existing config. Only add environment variables when the project requires them:

```yaml
env:
  DJANGO_SETTINGS_MODULE: config.settings
```

## Docker Compose Tests

Use Docker Compose when the app depends on services such as Postgres, MySQL, Redis, or the repo already defines test containers.

```yaml
- uses: actions/checkout@v4
- name: Build containers
  run: docker compose build
- name: Run backend tests
  run: docker compose run --rm backend-tests
```

Prefer an existing test service name. Do not invent a service name without checking `docker-compose.yml` or `compose.yaml`.

## Test-Gated Code Review

Use `needs` to run code review only after CI succeeds:

```yaml
jobs:
  ci:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: pytest

  code-review:
    needs: ci
    runs-on: ubuntu-latest
    permissions:
      contents: read
      pull-requests: write
    steps:
      - uses: anc95/ChatGPT-CodeReview@main
        env:
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
          OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
```

## Event Selection

Use `pull_request` for normal PR checks from trusted branches and forks when secrets are not needed.

Use `pull_request_target` only when absolutely necessary for PR write permissions or secrets. When using it:

- Do not check out untrusted PR code before running privileged steps.
- Avoid executing code from the PR with secrets available.
- Keep permissions explicit and minimal.

## Permissions

Start with:

```yaml
permissions:
  contents: read
```

Add:

```yaml
pull-requests: write
```

only when the workflow writes PR comments, reviews, labels, or statuses.

## Dependency Caching

Use package-manager-native caching where possible:

```yaml
- uses: actions/setup-python@v5
  with:
    python-version: "3.12"
    cache: "pip"
    cache-dependency-path: |
      requirements.txt
      requirements-dev.txt
      backend/requirements.txt
      backend/requirements-dev.txt
```

Only include paths that can exist in the repository. If files are optional, avoid cache dependency paths that make setup brittle.
