# make-my-repo

make-my-repo is an open Agent Skill that prepares an existing codebase for a clear, accurate public release on GitHub. It inspects the project before writing and creates practical documentation, contribution guidance, and repository metadata rather than inventing details.

![make-my-repo preview](docs/C833A073-578D-4807-90D8-D99447A0BB7C.png)

## Install

### Add the skill with skills

```sh
npx skills add Kartik13-op/make-my-repo
```

### Paste the repository URL into your agent

Give your coding agent this URL and ask it to install or use the `make-my-repo` skill:

```text
https://github.com/Kartik13-op/make-my-repo
```

### Copy it manually

Copy `skills/repo-ready/` into your agent's skills directory. Keep the `SKILL.md`, `references/`, `assets/`, and `scripts/` paths together so relative references resolve.

## Example prompts

- “Prepare this repository for a public GitHub release with the make-my-repo skill. Inspect the code and verify every setup command before documenting it.”
- “Refresh this project's README and contribution files from the current source, manifests, and CI configuration.”
- “Review the repository's architecture and add a Mermaid diagram using real module names.”

## Repository layout

```text
make-my-repo/
├── README.md
├── LICENSE
├── docs/
│   └── index.html
└── skills/
    └── repo-ready/
        ├── SKILL.md
        ├── references/
        │   ├── anti-slop-rules.md
        │   └── architecture-guide.md
        ├── assets/
        │   ├── bug_report.yml
        │   ├── feature_request.yml
        │   ├── issue_config.yml
        │   └── pull_request_template.md
        └── scripts/
            └── lint_slop.py
```

## Documentation site

The single-file GitHub Pages site is available at [Kartik13-op.github.io/make-my-repo](https://Kartik13-op.github.io/make-my-repo/).

## License

This project is distributed under the MIT License. See [LICENSE](LICENSE).
