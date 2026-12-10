# Personal plugin inventory

[plugins.toml](plugins.toml) is the cross-tool restore list. Native clients do not read it. Use each client's own installer and update mechanism. Do not copy credentials, plugin caches, or runtime state into this repository.

Each `[plugins.<name>]` entry lists native IDs or package references under `targets`. `update = "native"` uses the original marketplace or package source. Set `enabled = false` on a target to leave it out of a default restore.

For OpenCode, merge the `opencode` references into the native `plugins` array. Keep unrelated entries intact. Run `opencode plugin list` to verify the result. For Codex and OMP, resolve each ID against its original marketplace.

For standalone skills maintained here, follow the [shared skill instructions](../../README.md#load-the-shared-skills). Restore Codex plugins in Codex from their official marketplaces. Do not recreate the `codex-local` copies in OMP.

Herdr has no verified user-installed mod sources in the manifest. Herdr panes use their own CLI's plugins. `herdr-omp-agent-state.ts` is an OMP extension, not a Herdr mod.
