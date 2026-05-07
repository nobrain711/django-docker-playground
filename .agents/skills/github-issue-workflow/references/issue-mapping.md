# Issue Mapping

## Footer Selection

Use `Refs: #N` when the work is related but not complete:

```text
feat(skills): add github issue workflow

Adds a project-local skill for querying issues and mapping them to commits and pull requests.

Refs: #7
```

Use `Closes: #N`, `Fixes: #N`, or `Resolves: #N` only when the change fully satisfies the issue:

```text
ci(github-actions): add django ci workflow

Adds pull request CI that installs dependencies and runs Django tests before review jobs.

Closes: #4
```

When one commit relates to multiple issues:

```text
Refs: #4
Refs: #5
```

Prefer separate footers over comma-separated issue lists.

## Mapping Heuristics

Use the strongest available evidence:

1. Explicit issue number in the user's request.
2. Issue number in branch name, PR title, or commit body.
3. Exact title match between issue and changed behavior.
4. Strong domain match based on files changed.

Examples:

- `.github/workflows/*.yml` changes usually map to CI or GitHub Actions issues.
- `.agents/skills/*` changes usually map to Codex local skill or project instruction issues.
- `backend/` and `database/` structure changes usually map to project structure or architecture issues.
- README-only changes usually map to documentation issues.

## Saving Issue Lists

For Markdown snapshots:

```markdown
# GitHub Issues

| Number | State | Title | Labels | Updated |
| --- | --- | --- | --- | --- |
| #1 | OPEN | Example issue | enhancement | 2026-05-07 |
```

For JSON snapshots, use `gh issue list --json` and preserve GitHub field names:

```bash
gh issue list --repo OWNER/REPO --state all --limit 100 --json number,title,state,labels,updatedAt
```

Do not treat snapshots as authoritative if issue state can change. Refresh before closing issues, writing final PR text, or rewriting commit footers.

## PR Descriptions

Include issue references in a compact section:

```markdown
## Issues

Refs #4
Refs #5
```

Use closing keywords in PR descriptions only if merging the PR should close the issue.
