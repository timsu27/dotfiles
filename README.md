# dotfiles

Personal project starter kit and versioned agent setup. Copy the project templates you need, or use the inventory below to restore selected skills, roles, plugins, and MCP settings.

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
├── .codex/
│   └── config.toml
├── .config/
│   └── opencode/
│       ├── agents/
│       ├── AGENTS.md
│       └── opencode.json
├── .omp/
│   ├── agent/
│   │   ├── agents/
│   │   └── AGENTS.md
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

For OMP-only user installation, link the skill directory under `~/.omp/agent/skills/`. The local `ub-mode` installation uses that path and points to [the repository copy](.agents/skills/engineering-workflows/ub-mode/). In OMP, invoke it with `/skill:ub-mode`.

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

### Agent roles and hooks

The [OpenCode user policy](.config/opencode/AGENTS.md) and [OMP user policy](.omp/agent/AGENTS.md) are optional templates. Compare them with your existing `AGENTS.md` before copying or merging. They describe when to delegate, but do not install role files or enforce a dispatch allowlist.

The [OpenCode roles](.config/opencode/agents/) and [OMP roles](.omp/agent/agents/) each contain eight definitions adapted from [Pilotfish-Codex v1.8.1](https://github.com/miyago9267/pilotfish-codex/tree/v1.8.1). Use `sol-executor` for bounded implementation and `executor` for deep work or escalations. OMP uses the `pilotfish-` prefix to avoid collisions with built-in agents.

Neither set pins models or allows child delegation. OpenCode keeps its existing permissions, including machine-specific paths. OMP does not grant shell or MCP access. When a check needs either, the OMP role requests the evidence from the main session instead of claiming to have run it. These files do not change global dispatch policy. If deploying to OpenCode with a `build` subagent allowlist, add `sol-executor` to that allowlist as well as installing the role file.

OpenCode's `setup-pstack` writes `pstack-models.md` for model selection and routing, not these agent definitions. Keep the Codex and OpenCode role files, model choices, permissions, and hooks separate. Codex also has a Pilotfish routing hook in `~/.codex/hooks/`. Do not enable a hook as part of inventory restoration.

### MCP servers

The paths below mirror the native configuration paths under `$HOME`. The files contain MCP settings only. In a trusted dotfiles checkout, Codex can also load `.codex/config.toml` as project configuration.

| Source | Destination |
| --- | --- |
| [Codex config](.codex/config.toml) | `~/.codex/config.toml` |
| [OpenCode v2 config](.config/opencode/opencode.json) | `~/.config/opencode/opencode.json` |

If the destination already exists, merge the Codex `[mcp_servers.*]` tables or the OpenCode `mcp.servers` entries into it. Do not replace an existing full configuration with an MCP-only file. Copy or symlink the file as-is only when setting up an empty destination that needs no other settings.

The Codex template lists Context7, Cloudflare, ToAlpha, and Playwright. Set `CONTEXT7_API_KEY` in the Codex process environment for Context7. Playwright remains disabled. The OpenCode template uses the remote Context7 endpoint. No OMP MCP template is provided. Built-in or plugin-provided servers are not duplicated here.

### Marketplace plugins and Herdr

See the [personal plugin inventory](.agents/plugins/README.md) for native marketplace sources, plugin IDs, and restore instructions.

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
