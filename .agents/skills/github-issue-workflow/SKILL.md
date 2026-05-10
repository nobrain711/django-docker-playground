---
name: github-issue-workflow
description: Query, save, map, and reference GitHub issues for repository work. Use when listing GitHub issues, finding which issue matches a commit or branch, adding issue footers to Conventional Commits, preparing PR descriptions from issues, saving issue lists locally, or deciding whether a commit should use Refs, Closes, Fixes, or Related issue metadata.
---

# GitHub Issue Workflow

## Workflow

1. Identify the repository:
   - Prefer the current git remote with `git remote -v`.
   - Use `owner/name` form when calling GitHub tools or `gh`.
   - Confirm the active branch when issue mapping depends on branch scope.

2. Query issues before mapping work:
   - Use available GitHub plugin tools when they expose the needed issue data.
   - Use `gh issue list` or `gh issue view` when plugin issue tools are unavailable.
   - Include closed issues only when mapping older commits or checking duplicate work.

3. Match issues to work conservatively:
   - Prefer explicit issue numbers in branch names, commit messages, PR titles, or user prompts.
   - Otherwise match by concrete task area, not by vague similarity.
   - If multiple issues fit, list candidates and explain the tradeoff.

4. Add issue metadata intentionally:
   - Use `Refs: #N` when the commit relates to an issue but should not close it.
   - Use `Closes: #N`, `Fixes: #N`, or `Resolves: #N` only when the commit or PR fully completes the issue.
   - Put issue footers after the commit body, one footer per line or paragraph.

5. Keep GitHub Actions concerns separate:
   - Use `github-actions-workflows` for CI workflow design and action syntax.
   - Use this skill for issue discovery, local issue snapshots, commit footer mapping, and PR issue references.

6. Save issue snapshots only when useful:
   - Prefer `docs/github-issues.md` for human-readable planning.
   - Prefer `docs/github-issues.json` for machine-readable snapshots.
   - Do not save issue lists unless the user asks or the list is needed for repeated local work.

## Commands

Use these patterns from the repository root:

```bash
gh issue list --repo OWNER/REPO --state all --limit 100
gh issue view ISSUE_NUMBER --repo OWNER/REPO
gh issue list --repo OWNER/REPO --state open --json number,title,state,labels,updatedAt
```

For local commit mapping:

```bash
git log --oneline --decorate -10
git show --no-patch --format=full COMMIT
git branch --show-current
```

## References

Read `references/issue-mapping.md` when:

- choosing issue footers for commits
- deciding whether an issue should be closed
- saving issue lists into local documentation
- preparing PR descriptions that reference issues

## Checklist

Before finishing:

- Confirm the issue number exists in the current repository.
- Confirm `Refs` versus `Closes` semantics.
- Avoid rewriting pushed commits unless the user explicitly approves.
- Preserve unrelated untracked or unstaged files.
- Report unresolved ambiguity instead of guessing an issue number.
