# dotfiles

Personal project starter kit. Pick the instructions, editor extensions, and tooling templates your project needs rather than copying the entire repository.

## Repository layout

```text
.
├── .cursor-plugin/
│   └── plugin.json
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

## Use the skill without the Cursor plugin

Copy [skills/options-analysis/](skills/options-analysis/) into a skill directory supported by your editor. For per-project use, Cursor reads `.cursor/skills/` and Codex reads `.agents/skills/`. Copy the whole `options-analysis/` directory.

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
