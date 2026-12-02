# Documentation Release SOP

This SOP is for maintainers and developers working on the CoRE Stack documentation repository. It is not part of the published MkDocs site.

## Goal

All documentation changes move through a predictable, automated branch flow:

```text
developer_own_branch -> dev -> main -> gh-pages (auto-build & deploy)
```

`main` is the locked production source branch. Every merge into `main` triggers GitHub Actions (`.github/workflows/deploy-docs.yml`) to build `site/` and push it to `gh-pages`, keeping `gh-pages` 1:1 with `main` and publishing `https://docs.core-stack.org/`.

## Branch Rules

| Branch | Purpose | Rule |
| --- | --- | --- |
| `developer_own_branch` | Individual documentation edits. | Created from latest `dev`. |
| `dev` | Shared integration branch. | Accepts PRs from developer branches. Force pushes and deletions blocked. |
| `main` | Production source branch. | Strictly locked (including admins). Requires PR (from `dev`), 1 approving review, and passing `Build docs` check. |
| `gh-pages` | Generated production deployment branch. | Updated automatically by GitHub Actions on push to `main`. No manual edits, PRs, or force pushes. |

## Developer Workflow

```bash
git checkout dev
git pull origin dev
git checkout -b docs/short-change-name
```

Make documentation changes under `docs/`. If a page is added, renamed, or moved, update `mkdocs.yml`.

Preview and build locally:

```bash
uv sync
uv run mkdocs serve -a 127.0.0.1:8001
uv run mkdocs build --clean
```

Commit and push:

```bash
git status
git add docs mkdocs.yml
git commit -m "docs: describe the change"
git push -u origin docs/short-change-name
```

Open a PR into `dev` and wait for the `Build docs` CI check to pass before merging.

## Production Promotion (`dev` -> `main` -> `gh-pages`)

1. Open a Pull Request from `dev` into `main`.
2. Ensure the `Build docs` CI check (`.github/workflows/docs-build.yml`) passes.
3. Obtain at least 1 approving review from a maintainer.
4. Merge the PR into `main`.
5. GitHub Actions (`.github/workflows/deploy-docs.yml`) automatically runs `uv run mkdocs gh-deploy --clean --remote-branch gh-pages`, updating `gh-pages` and publishing `https://docs.core-stack.org/`.

Do **not** run `mkdocs gh-deploy` manually from a local machine or edit `gh-pages` directly.

## Release Checklist

- Developer branch is created from latest `dev`.
- PR into `dev` passes `Build docs` CI check.
- Promotion PR is from `dev` into `main`.
- Required maintainer review approval is complete on `main`.
- `Build docs` CI check passes on the `main` PR.
- Automated `Deploy Docs to GitHub Pages` workflow succeeds after merging to `main`.
- `gh-pages` matches `main` 1:1 with no manual commits.
