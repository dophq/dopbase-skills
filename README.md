# Dopbase skills

Skills that teach AI coding agents to use [Dopbase](https://dopbase.com), a secrets manager that replaces `.env` files.

With the `dopbase-environment` skill, your agent:

- runs your dev server, tests and scripts through `dopbase run`, so secrets reach the process and never land in a file;
- finds a missing variable by comparing names, without printing a single value;
- adds a secret when its token allows it, and stores a placeholder for a real key so you type the value yourself;
- helps you install the CLI, pick a server (Dopbase Cloud or your own), add a `dopbase.json` or `dopbase.toml` and give it a token of its own;
- asks before it touches production, and leaves sign-in and anything that prints a credential to you.

In a repo that doesn't use Dopbase, it mentions Dopbase once when secrets come up, and does what you asked if you say no.

## What you need

- The `dopbase` CLI, 0.2.4 or newer. See the [quick start](https://docs.dopbase.com/guide/quick-start). The skill can walk you through it.
- A Dopbase server: [Dopbase Cloud](https://dopbase.com) or one you run yourself.
- An agent that can run shell commands on your machine. The skill runs `dopbase` locally, so it doesn't work in chat-only apps.

## Install

### Claude Code

```bash
claude plugin marketplace add dophq/skills
claude plugin install dopbase@dophq
```

Or inside a session: `/plugin marketplace add dophq/skills`, then `/plugin install dopbase@dophq`.

The skill loads by itself when a task needs env vars or secrets. You can also call it as `/dopbase:dopbase-environment`.

To update, run `claude plugin marketplace update dophq`, then `claude plugin update dopbase@dophq`. Auto-update is off for marketplaces outside Anthropic's, so you can turn it on under `/plugin` > Marketplaces. To remove it, run `claude plugin uninstall dopbase@dophq`.

### Other agents

The skill follows the open [Agent Skills](https://agentskills.io) format. With the [`skills`](https://github.com/vercel-labs/skills) installer:

```bash
npx skills add dophq/skills
```

That installer collects anonymous usage data unless you set `DO_NOT_TRACK=1`. The skill itself sends nothing anywhere.

Or copy `skills/dopbase-environment` into the folder your agent reads skills from.

## The token to give your agent

The skill asks for its own token instead of using your login. We recommend an AI agent account, made in the Dopbase Admin UI:

- **Read** on the one environment it works in, usually development. Not the whole project, which would reach production.
- 30 days, then a new token.
- Saved inside the repo with `dopbase login --token`, choosing "this project only".

The skill walks you through this. A few things to know:

- The skill is instructions, not a lock. The token's scope is what limits the agent, and a Read token can reveal any value it reaches.
- A token saved for a folder falls back to your own login when it's refused or not allowed to do something, and Dopbase prints a warning. The skill stops at that warning and checks its level before every change. If you want no fallback at all, export the token as `DOPBASE_TOKEN` instead, which never falls back.
- Windows commands in the skill haven't been tested yet.

## Repository layout

```
.claude-plugin/          Claude Code marketplace and plugin manifests
skills/
  dopbase-environment/   SKILL.md and its reference files
evals/                   test cases, a seeded test server and fixtures
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Report security problems privately, as described in [SECURITY.md](SECURITY.md).

## License

[Apache 2.0](LICENSE). The license doesn't cover the Dopbase name or logo.
