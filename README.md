# dotfiles

Personal project starter kit. Pick the instructions, editor extensions, and tooling templates your project needs rather than copying the entire repository.

## Repository layout

```text
.
├── .cursor-plugin/
│   └── plugin.json
├── .agents/plugins/marketplace.json
├── .omp-plugin/marketplace.json
├── plugin.json
├── opencode.json
├── rules/
│   ├── backend/
│   ├── database/
│   ├── deployment/
│   ├── general/
│   ├── integration/
│   └── python/
├── skills/
│   └── options-analysis/
│       └── SKILL.md
├── AGENTS.md
├── README.md
├── .pre-commit-config.yaml
└── pyproject.toml
```

The tree shows reusable files. It omits local environments, generated files, and Git metadata.

## Start a project

1. Copy [AGENTS.md](AGENTS.md) into the new repository if you use coding agents. Add the project's real setup and check commands once they exist.
2. In the new repository's README, explain what the project does and how to install dependencies, run it, and verify changes. Use commands that work in that repository.
3. Select the rules and skills that match the project. Use the Cursor plugin for the full bundle or install a skill separately.

## Load the Cursor plugin locally

From this repository, copy the plugin files into [Cursor's local plugin directory](https://cursor.com/docs/plugins#test-plugins-locally):

```sh
plugin_dir="$HOME/.cursor/plugins/local/dotfiles"
mkdir -p "$plugin_dir"
cp -R .cursor-plugin rules skills "$plugin_dir/"
```

Run **Developer: Reload Window** in Cursor. Check that `dotfiles` appears in **Customize**, then try `/options-analysis` in Agent chat. The plugin is not published to the Marketplace.

## Load the shared skill in Codex, OpenCode, or OMP

The three tools share [`skills/options-analysis/`](skills/options-analysis/). Only the Cursor bundle includes the `.mdc` rules.

- **Codex:** Open this repository in Codex and select **Dotfiles** in the Plugins Directory. The [repository marketplace](.agents/plugins/marketplace.json) points to the [portable plugin](plugin.json). To register it as a personal marketplace instead, run `codex plugin marketplace add "$PWD"` from this repository.
- **OpenCode v2:** Start OpenCode from this repository root. [`opencode.json`](opencode.json) registers `./skills`; mention `@options-analysis` in chat. This is a skill source, not an executable OpenCode plugin.
- **OMP:** From this repository root, run `omp plugin marketplace add "$PWD"` and `omp plugin install --scope project dotfiles@dotfiles`. Run `/reload-plugins` in an open session. The [OMP marketplace](.omp-plugin/marketplace.json) uses the same portable plugin as Codex.

To use the skill without a marketplace, copy its whole directory into the target project's `.agents/skills/` for Codex or `.opencode/skills/` for OpenCode.

## Personal plugin inventory

These are references for restoring a setup, not dependencies of the starter kit. Install only the plugins you need from their own sources.

| Tool | Personal or third-party entries | Managed or machine-specific entries |
| --- | --- | --- |
| Codex | `pstack@pstack-claude` | GitHub, document tools, visualization, and browser/computer tools come from OpenAI marketplaces. |
| OpenCode | `@slkiser/opencode-quota` and `github:michael-denyer/pstack-claude#main` are configured under the legacy `plugin` key. The v2 plugin list found neither. | Use the v2 `plugins` array if you opt in, and check each plugin's v2 compatibility first. |
| OMP | `pstack@pstack-claude` and `egm@egm` | `codex-local` provides GitHub, documents, spreadsheets, presentations, PDF, template creator, and visualization. Recreate its marketplace separately. |

Do not copy installed plugin caches, accounts, tokens, or machine-specific marketplace paths into this repository.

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
