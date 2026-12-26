# Dopbase skills for Claude Code and Codex

Skills that teach AI coding agents to get API keys and environment variables from [Dopbase](https://dopbase.com), an open source, self-hosted secrets manager, instead of `.env` files.

With the `dopbase-environment` skill, your agent:

- runs your dev server, tests and scripts through `dopbase run`, so secrets reach the process and never land in a file;
- finds a missing variable by comparing names, without printing values;
- adds a secret when its token allows it, and stores a placeholder for a real key so you type the value yourself;
- helps you install the CLI, pick a server, add a `dopbase.json` or `dopbase.toml` and give it a token of its own;
- asks before it touches production or works under your own login, and leaves sign-in and anything that prints a credential to you.

In a repo that doesn't use Dopbase, it stays out of the way unless you ask it to set Dopbase up.

## What you need

- The `dopbase` CLI, 0.2.4 or newer. See the [quick start](https://docs.dopbase.com/guide/quick-start). The skill can walk you through it.
- A Dopbase server: on your machine, one your team runs, or [Dopbase Cloud](https://docs.dopbase.com/cloud/) if you have access.
- An agent that can run shell commands on your machine. The skill runs `dopbase` locally, so it doesn't work in chat-only apps.

## Install

### Claude Code

```bash
claude plugin marketplace add dophq/dopbase-skills
claude plugin install dopbase@skills
```

Or inside a session: `/plugin marketplace add dophq/dopbase-skills`, then `/plugin install dopbase@skills`.

The skill loads by itself when a task needs env vars or secrets. You can also call it as `/dopbase:dopbase-environment`.

To update, run `claude plugin marketplace update skills`, then `claude plugin update dopbase@skills`. To remove it, run `claude plugin uninstall dopbase@skills`.

### Codex

```bash
codex plugin marketplace add dophq/dopbase-skills
codex plugin add dopbase@skills
```

### Other agents

The skill follows the open [Agent Skills](https://agentskills.io) format. With the [`skills`](https://github.com/vercel-labs/skills) installer:

```bash
npx skills add dophq/dopbase-skills
```

That installer collects anonymous usage data unless you set `DO_NOT_TRACK=1`. The skill itself sends nothing anywhere.

Or copy `plugins/dopbase/skills/dopbase-environment` into the folder your agent reads skills from.

## The token to give your agent

The skill asks for its own token instead of using your login. We recommend an AI agent account, made in the Dopbase Admin UI:

- **Read** on the one environment it works in, usually development. A grant on the whole project would reach production too.
- 30 days, then a new token.
- Saved inside the repo with `dopbase login --token`, choosing "this project only".

The skill walks you through this. A few things to know:

- The skill only gives the agent instructions. What actually limits it is the token's scope, and a Read token can reveal any value it reaches.
- A token saved for a folder falls back to your own login when it's refused or not allowed to do something, and Dopbase prints a warning. The skill stops at that warning and checks its level before every change. If you want no fallback at all, export the token as `DOPBASE_TOKEN` instead, which never falls back.
- Windows commands in the skill haven't been tested yet.

## Learn more

- [Dopbase, a secrets manager for AI coding agents](https://dopbase.com/ai-agents)
- [Can AI coding agents read your .env file?](https://dopbase.com/blog/coding-agent-can-read-env)
- [Use Dopbase from a coding agent](https://docs.dopbase.com/guide/coding-agents)

## Repository layout

```
.claude-plugin/          the marketplace that lists the plugin
plugins/dopbase/         the plugin, as submitted to the Claude plugin directory
  skills/
    dopbase-environment/ SKILL.md and its reference files
openai/                  manifest for the ChatGPT and Codex plugin directory
scripts/                 build and check the OpenAI ZIP
evals/                   test cases, a seeded test server and fixtures
```

## Help

[Open an issue](https://github.com/dophq/dopbase-skills/issues) or write to dev@dopbase.com. Dopbase has a [privacy policy](https://dopbase.com/privacy) and [terms](https://dopbase.com/terms).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Report security problems privately, as described in [SECURITY.md](SECURITY.md).

## License

[Apache 2.0](LICENSE). The license doesn't cover the Dopbase name or logo.
