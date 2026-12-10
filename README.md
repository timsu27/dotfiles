# dotfiles

Personal project starter kit. Pick the instructions, editor extensions, and tooling templates your project needs rather than copying the entire repository.

## Repository layout

```text
.
├── .agents/
│   ├── plugins/
│   │   └── plugins.toml
│   └── skills/
│       ├── discovery/
│       ├── engineering-workflows/
│       ├── finance/
│       ├── learning/
│       ├── matt-pocock/
│       └── software-engineering/
├── .omp/
│   └── config.yml
├── rules/
│   ├── backend/
│   ├── database/
│   ├── deployment/
│   ├── general/
│   ├── integration/
│   └── python/
├── AGENTS.md
├── README.md
├── .pre-commit-config.yaml
└── pyproject.toml
```

The tree shows reusable files. It omits local environments, generated files, and Git metadata.

## Start a project

1. Copy [AGENTS.md](AGENTS.md) into the new repository if you use coding agents. Add the project's real setup and check commands once they exist.
2. In the new repository's README, explain what the project does and how to install dependencies, run it, and verify changes. Use commands that work in that repository.
3. Copy only the rules and skills the project needs.

## Use the Cursor rules

Copy the rules you need from [`rules/`](rules/) into the target project's `.cursor/rules/` directory. These are project rules, not a marketplace plugin.

## Load the shared skills

[`options-analysis`](.agents/skills/finance/options-analysis/) and the other standalone skills live under `.agents/skills/<domain>/<skill>/`. The domain is for organization. Invoke a skill by its name, without the domain prefix.

- **Codex and OpenCode v2:** Start the tool from this repository to discover its shared skills. Do not add a second OpenCode skill source for the same directory.
- **OMP:** Start from the repository root. [`.omp/config.yml`](.omp/config.yml) lists the domain folders because automatic OMP discovery only scans one level below each skill source.
- **Another project or your home directory:** Copy or symlink the individual skill directory under the destination's `.agents/skills/`, directly below it. Keep each skill's supporting files with its `SKILL.md`.

## Personal agent inventory

This inventory records observed local files and configuration for restoring a setup. It is not an install list. A configured MCP server or plugin is not necessarily running.

### Standalone skills

The [standalone skill collection](.agents/skills/) groups skills by purpose and keeps the Matt Pocock collection together. Categories do not grant permissions.

| Directory | Skills |
| --- | --- |
| [`matt-pocock/`](.agents/skills/matt-pocock/) | From [Matt Pocock](https://github.com/mattpocock/skills): `ask-matt`, `code-review`, `codebase-design`, `domain-modeling`, `grill-me`, `grill-with-docs`, `grilling`, `implement`, `improve-codebase-architecture`, `setup-matt-pocock-skills`, `tdd`, `to-spec`, `to-tickets`, `triage`, `wayfinder`, `writing-for-agents`. The `tdd` name overlaps with pstack. |
| [`software-engineering/`](.agents/skills/software-engineering/) | `api-design-principles`, `architecture-decision-records`, `architecture-patterns`, `hexagonal-architecture`, `code-review-excellence`, `coding-standards`, `error-handling-patterns`, `security-review`, `verification-loop`, `frontend-design`, `web-design-guidelines`, `webapp-testing`. |
| [`engineering-workflows/`](.agents/skills/engineering-workflows/) | `planner-led-workflow` coordinates planning and implementation handoffs. `ub-mode` is a compact pstack-derived coding workflow with separate code quality tools. |
| [`discovery/`](.agents/skills/discovery/) | [`find-skills`](https://skills.sh/vercel-labs/skills/find-skills) is Vercel Labs' skill for finding and installing skills through the Skills CLI. |
| [`learning/`](.agents/skills/learning/) | `socratic-tutor` teaches through questions, drills, and spaced review. |
| [`finance/`](.agents/skills/finance/) | `analyze-ticker-state`, `options-analysis`. Review data dependencies before deploying either skill elsewhere. |

Keep Codex system skills and marketplace-provided skills out of the standalone collection.

OpenCode currently reads both `~/.agents/skills/` and `~/.codex/skills/`. Remove the Codex path only after each needed skill has a verified replacement. OMP and Codex CLI can read the shared directory. Verify symlink discovery and access to `references/` in Codex Desktop before relying on it. Do not import bundled plugin skills, audit snapshots, or skills inside dependency environments.

## Start a Python project

Copy [pyproject.toml](pyproject.toml) and [.pre-commit-config.yaml](.pre-commit-config.yaml) into the target Git repository. Set the project name and Python version. The template starts at Python 3.12 with no runtime dependencies or build backend.

Run these commands from the target repository with [uv](https://docs.astral.sh/uv/) installed:

```sh
uv sync
uv run --locked pre-commit install
uv run --locked pre-commit run --all-files
```

Commit the `uv.lock` generated in the target repository. The hooks use Ruff and mypy from the same uv environment as manual runs. Stage new files before running the hooks. Once you have tests, run `uv run --locked pytest`.

Add dependencies with `uv add <package>`. If you need to build a wheel or install the project as a package, remove `package = false` and add a build backend for your chosen layout.
