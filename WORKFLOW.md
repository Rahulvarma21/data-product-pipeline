# Team GitHub Workflow

This document defines our team's branching strategy, commit message convention, pull request review process, and issue tracking approach.

## 1. Branching Strategy

- **`main` branch**: Holds releasable, production-ready code only. Direct commits to `main` are not allowed.
- **Feature branches**: All work is developed on short-lived branches following the `[type]/[short-description]` naming convention, where `type` is one of:
  - `feature/` — new functionality (e.g., `feature/data-ingestion`)
  - `fix/` — bug fixes (e.g., `fix/validation-logic`)
  - `docs/` — documentation updates (e.g., `docs/data-dictionary`)
  - `refactor/` — code restructuring without changing behavior
  - `chore/` — maintenance, dependencies, or tooling
- **Branch cleanup**: Feature branches are deleted after their pull request is merged into `main`.

## 2. Commit Message Convention

All commits must follow the Conventional Commits format:

```text
[type]: [description]

[optional body explaining why]
```

### Allowed Types
- `feat`: A new feature
- `fix`: A bug fix
- `docs`: Documentation only changes
- `refactor`: Code change that neither fixes a bug nor adds a feature
- `chore`: Build process, dependencies, or auxiliary tool changes

### Why We Use This Convention
- Enables automated changelog generation and semantic versioning.
- Keeps Git history readable so teammates can quickly understand the intent behind every change.

## 3. Pull Request (PR) Review Process

- **Approvals**: Every PR requires **at least one approval** from a teammate before merging into `main`.
- **Review focus areas**:
  - **Correctness**: Does the code do what the linked issue requires?
  - **Clarity**: Is the code readable, well-structured, and maintainable?
  - **Data integrity**: Are schemas, encodings, and edge cases handled safely?
  - **Test coverage**: Are changes verified with appropriate tests?
- **Commit message review**: Reviewers also verify that commit messages follow the team's `[type]: [description]` convention.

## 4. GitHub Issue Tracking Approach

- **Issue-first workflow**: Every feature, bug fix, or documentation task starts with a GitHub issue.
- **Required fields**: Every issue must have:
  - A clear, action-oriented title
  - A description explaining *why* the work matters and *what done means*
  - At least one label (e.g., `feature`, `documentation`, `data-pipeline`)
  - An assignee responsible for the work
- **Closing issues**: Issues are automatically closed when the corresponding PR is merged (using `Closes #<issue-number>` or `Fixes #<issue-number>` in the PR description).
