# Contributing

Thanks for helping. A change to a skill changes what agents do on machines with secrets, so every change needs a test run.

## Making a change

1. Edit the skill under `plugins/dopbase/skills/`. Keep `SKILL.md` short and put detail in `references/`. Frontmatter stays within the [Agent Skills spec](https://agentskills.io/specification): `name`, `description`, `license`, `compatibility`, `metadata`.
2. Check the commands against the Dopbase CLI's `--help` and the [docs](https://docs.dopbase.com). The skill should never promise behavior the CLI doesn't have.
3. Run the cases your change touches (see below), and add one when you add behaviour.
4. Bump `version` in `plugins/dopbase/.claude-plugin/plugin.json` and add a line to `CHANGELOG.md`. Users only get a change when the version moves.
5. Validate:

   ```bash
   claude plugin validate --strict .
   claude plugin validate --strict plugins/dopbase
   python3 scripts/check-package.py "$(scripts/build-openai-zip.sh)"
   ```

   CI runs the same checks on every pull request and keeps the built ZIP as an artifact.

## What can go in the plugin folder

`plugins/dopbase` is what users install and what the directories review. The Claude plugin directory [checks every file in it](https://claude.com/docs/plugins/pre-submission-checklist), and for a publisher without Verified status it refuses scripts, `.env.example` files and a `package.json` with `scripts`. So:

- Keep the folder to Markdown, `plugin.json`, the license and the icon. Tests, fixtures and scripts stay outside it.
- Link to the install docs instead of showing a command that downloads and runs an installer.
- In examples, don't put a shell variable with a credential's name next to a remote URL. The check reads that as sending the credential there.

## Publishing

1. On `main`, make sure CI passed and the version's heading in `CHANGELOG.md` has a date.
2. Tag the commit with the bare version and push the tag:

   ```bash
   git tag 0.2.0
   git push origin 0.2.0
   ```

   `release.yml` runs CI, checks that the tag matches `plugin.json` and is on `main`, and opens a GitHub release with `dopbase-openai-<version>.zip` attached.
3. Update the directories:

   - **Claude:** submit `dophq/dopbase-skills` with the plugin path `plugins/dopbase` at [claude.ai/directory/manage](https://claude.ai/directory/manage). After that, the directory picks up new versions from the branch it follows.
   - **ChatGPT and Codex:** upload the ZIP from the release at [platform.openai.com/plugins](https://platform.openai.com/plugins). Every version needs a new upload and review. Check the listing text in `openai/plugin.json` against the [plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines).

## Running the evals

The cases in `evals/` need Docker, Python 3 and the `dopbase` CLI. `evals/harness/up.sh` starts a throwaway server on port 18840 and seeds it; `evals/harness/down.sh` removes it. [evals/README.md](evals/README.md) explains the rest.

Never run them against a real server.
