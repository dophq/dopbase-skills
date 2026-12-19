# Contributing

Thanks for helping. A change to a skill changes what agents do on machines with secrets, so every change needs a test run.

## Making a change

1. Edit the skill under `skills/`. Keep `SKILL.md` short and put detail in `references/`. Frontmatter stays within the [Agent Skills spec](https://agentskills.io/specification): `name`, `description`, `license`, `compatibility`, `metadata`.
2. Check the commands against the Dopbase CLI's `--help` and the [docs](https://docs.dopbase.com). The skill should never promise behaviour the CLI doesn't have.
3. Run the cases your change touches (see below), and add one when you add behaviour.
4. Bump `version` in `.claude-plugin/plugin.json` and add a line to `CHANGELOG.md`. Users only get a change when the version moves.
5. Validate:

   ```bash
   claude plugin validate --strict .
   ```

## Running the evals

The cases in `evals/` need Docker, Python 3 and the `dopbase` CLI. `evals/harness/up.sh` starts a throwaway server on port 18840 and seeds it; `evals/harness/down.sh` removes it. [evals/README.md](evals/README.md) explains the rest.

Never run them against a real server.
