# AGENTS.md

## Before changing files

- Read `README.md` and any `AGENTS.md` files that apply to the files you will change.
- Use the project's manifests and CI configuration to find its setup and check commands. Do not assume a language, package manager, or test runner.
- Preserve unrelated local changes. Treat untracked files as the user's work unless you created them in this task.

## Make changes

- Match conventions in nearby files. Reuse existing tools and patterns before adding dependencies or abstractions.
- If you move or rename something, update the callers, links, and configuration that point to it in the same change.
- Keep reusable rules scoped to the file types or tasks they apply to. Put project-specific values in the project that owns them.
- Ask before writing outside the workspace, changing global settings, or publishing changes.

## Verify and report

- After the final edit, run the smallest available check that covers the change. For documentation and configuration, check paths, links, and examples against the files they describe.
- Report the checks you ran, their results, and anything you could not verify.
