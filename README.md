# CoRE Stack Documentation

This repository contains the source files for the CoRE Stack documentation site published at `https://docs.core-stack.org/`.

## Branch Workflow

```text
developer_own_branch -> dev -> main (locked) -> gh-pages (auto-deployed)
```

- `developer_own_branch`: individual documentation work branched from `dev`.
- `dev`: shared integration branch for developer pull requests.
- `main`: locked production source branch. Requires a pull request (from `dev`), at least 1 approving review, and a passing `Build docs` CI check. No direct pushes are allowed (including admins).
- `gh-pages`: generated production site output. Kept 1:1 with `main` automatically by GitHub Actions on every merge to `main`. Do not edit or push manually.

Maintainers should follow the internal release SOP in [DOCUMENTATION_RELEASE_SOP.md](DOCUMENTATION_RELEASE_SOP.md) when promoting changes from `dev` to `main`.

## Local Development

```bash
git clone https://github.com/core-stack-org/core-stack-docs.git
cd core-stack-docs
git checkout dev
git pull origin dev
uv sync
uv run mkdocs serve -a 127.0.0.1:8001
```

Open `http://127.0.0.1:8001` to preview the site.

## Editing Guide

- Most pages live under `docs/`.
- Screenshots and static files belong under `docs/assets/`.
- If you add, move, or rename a page, update `mkdocs.yml`.
- Do not commit generated `site/` output.
- Always branch off `dev` using short-lived branches such as `docs/update-stac-specs`, and open your PR into `dev`.

## Build Commands

```bash
# Build the hosted documentation site
uv run mkdocs build --clean

# Build an offline bundle
MKDOCS_OFFLINE=true uv run mkdocs build --clean

# Preview locally
uv run mkdocs serve -a 127.0.0.1:8001
```

## Production Deployment

Production deploys are fully automated via `.github/workflows/deploy-docs.yml`:

1. Merge reviewed developer PRs into `dev`.
2. Open a PR from `dev` to `main`, get approval, and wait for the `Build docs` check to pass.
3. Merge the PR into `main`. GitHub Actions automatically builds `main` and publishes the generated site to `gh-pages` (`https://docs.core-stack.org/`).

`gh-pages` must only be updated by the automated deployment workflow so it stays 1:1 with `main`.

## Repository Layout

```text
.github/workflows/  # CI build validation and automated gh-pages deployment
docs/               # Markdown pages, assets, and CNAME
hooks/              # MkDocs build hooks
overrides/          # Material for MkDocs theme overrides
mkdocs.yml          # site navigation and theme configuration
pyproject.toml      # Python dependencies
uv.lock             # locked Python dependency graph
```
