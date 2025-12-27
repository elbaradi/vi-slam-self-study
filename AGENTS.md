# Repository Guidelines

## Project Structure & Module Organization

- `notes/`: primary content in Markdown, organized by numbered sections (e.g., `notes/3-image-processing/3.30-harris-corner.md`).
- `roadmap.md`: study checklist and navigation entry point.
- `scripts/`: helper scripts for local workflows (currently docs build/serve).
- `mkdocs.yml`, `mkdocs_hooks.py`, and `requirements.txt`: MkDocs site configuration, math hook, and Python dependencies.
- `package.json` and `package-lock.json`: Node dependency metadata for KaTeX assets.
- `.github/`: repo metadata (workflows, templates, etc.).
- `.gitignore`: excludes generated or local-only files like `node_modules/`, `site/`, and `.obsidian/`.

## Build, Test, and Development Commands

- `bash scripts/build_docs.sh`: install Python deps and run `mkdocs serve` for local preview.
- `pip install -r requirements.txt`: install MkDocs dependencies only.
- `mkdocs serve`: start the live-reload docs site (docs source is `notes/`).
- `mkdocs build`: generate the static site into `site/`.

## Coding Style & Naming Conventions

- Markdown-first repo; keep notes concise and structured with headings.
- Use numbered filename prefixes to match the roadmap sequence (e.g., `3.21-rgb-d.md`).
- Prefer descriptive, kebab-case filenames for new notes and assets.
- Keep links relative and point to `notes/` or `assets/` as needed.

## Testing Guidelines

- No automated tests are defined for this repo.
- Validate changes by running `mkdocs serve` and browsing affected pages.

## Commit & Pull Request Guidelines

- No Git history is available here to infer commit conventions.
- Suggested commit style: short, imperative subject (e.g., `Add note on stereo depth`).
- PRs should describe scope, link related roadmap items, and include screenshots for visual changes to docs.

## Content Notes

- Keep `roadmap.md` updated if you add or complete topics.
