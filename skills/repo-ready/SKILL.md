---
name: make-my-repo
description: Prepare an existing codebase for a public GitHub release by inspecting its real implementation and producing accurate project documentation, architecture diagrams, contribution and governance files, and GitHub issue and pull request templates. Use when a user asks to publish, document, or standardize a repository for contributors.
---

# Make My Repo

Prepare the current repository for public contribution. Work from evidence in the codebase, keep claims narrow, and show the user what changed.

## Workflow

1. Inspect before editing. Read repository instructions such as `AGENTS.md`, then inspect directory layout, source entry points, tests, existing documentation, and CI workflows. Read the real manifests that exist, such as `package.json`, `pyproject.toml`, `Cargo.toml`, `go.mod`, or their equivalents. Trace important commands and settings to their implementation. Never invent CLI flags, environment variables, supported platforms, integrations, or performance metrics. If a fact cannot be verified, omit it or label it as unverified.
2. Before drafting documentation, read both `references/anti-slop-rules.md` and `references/architecture-guide.md` relative to this skill directory.
3. Draft or upgrade the root `README.md` with a verified Quick Start, a Mermaid architecture diagram, a configuration table based on real configuration, and a directory tree. Include prerequisites, actual commands, expected results, and links that resolve in the repository. Copy the diagram guidance and use real folder and module names.
4. Add or update `.github/ISSUE_TEMPLATE/bug_report.yml`, `.github/ISSUE_TEMPLATE/feature_request.yml`, `.github/ISSUE_TEMPLATE/config.yml`, and `.github/PULL_REQUEST_TEMPLATE.md`. Use the supplied files in `assets/` as starting points, and replace or add links only when verified for this project.
5. Add or update `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, and `SECURITY.md`. Use Contributor Covenant v2.1 for the code of conduct, including its reporting contacts only when those contacts are verified or intentionally supplied by the user. Explain the project's actual development and security reporting paths; do not promise response times or support coverage without evidence.
6. Keep edits scoped to the requested release preparation. Preserve existing project-specific policy when it is accurate. Do not overwrite unrelated work. When a required fact is missing, use a clear placeholder for the maintainer to fill in rather than fabricating it.
7. Run the bundled checker against generated Markdown. From the repository root, run `python3 skills/repo-ready/scripts/lint_slop.py .` (or `python` on Windows). Fix every reported violation and report the result. The checker ignores literal inline-code examples so this skill can document its own detection rules.
8. Summarize created or changed files, the evidence used for important commands and claims, any placeholders that need maintainer input, and verification performed.

## Deliverables

Produce and review the README, architecture diagram, configuration reference, GitHub issue and pull request templates, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, and `SECURITY.md`. Do not claim a deliverable is complete if required contact or project-specific facts remain unresolved; mark the exact item clearly for the maintainer.

## References and assets

- `references/anti-slop-rules.md` defines the writing and lint conventions.
- `references/architecture-guide.md` contains diagram patterns and readability rules.
- `assets/` contains starter GitHub forms and a pull request template.
- `scripts/lint_slop.py` checks Markdown for the listed writing patterns.
