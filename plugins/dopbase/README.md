# Dopbase Secrets Manager

Run your dev server, tests and scripts with API keys and environment variables from [Dopbase](https://dopbase.com), an open source, self-hosted secrets manager, instead of `.env` files. Works in Claude Code and Codex.

In a repo that uses Dopbase, the agent:

- runs your dev server, tests and scripts through `dopbase run`, so secrets reach the process and never land in a file;
- finds a missing variable by comparing names, without printing values;
- adds a secret when its token allows it, and stores a placeholder for a real key so you type the value yourself;
- asks before it touches production or works under your own login.

It can also help you set Dopbase up when you ask. In a repo that doesn't use Dopbase, it stays out of the way.

## What you need

- The `dopbase` CLI, 0.2.4 or newer. The [quick start](https://docs.dopbase.com/guide/quick-start) covers installing it.
- A Dopbase server, on your machine or run by your team.
- An agent that can run shell commands on your machine. The plugin doesn't work in chat-only apps.

## Try it

- "Start the dev server with the secrets from Dopbase."
- "npm test fails because a variable is missing. Which one isn't in Dopbase?"
- "Set up Dopbase for this repo and move my .env into it."

## What it runs and where data goes

The plugin is one skill: written instructions, with no scripts, hooks or servers of its own. The agent follows them by running the `dopbase` CLI and your project's own commands on your machine.

The CLI talks to the Dopbase server your project or your login names. The one exception is `dopbase update`, which asks GitHub for the latest release. The plugin itself collects nothing. If you install the CLI with Dopbase's installer, that script sends one event with the version, operating system, CPU type, installer type and how far the install got; set `DO_NOT_TRACK=1` to turn it off. `dopbase run` hands secret values to the command you asked for. The skill tells the agent never to print a value and never to ask you for a password, token or key in the chat.

Instructions can't enforce a limit. The token you give the agent does that, so give it Read on one development environment.

With your permission, the agent can save a short note per repo about choices you made, such as "keep the .env file". The note holds no secrets.

## Learn more

- [Dopbase, a secrets manager for AI coding agents](https://dopbase.com/ai-agents)
- [Can AI coding agents read your .env file?](https://dopbase.com/blog/coding-agent-can-read-env)
- [Use Dopbase from a coding agent](https://docs.dopbase.com/guide/coding-agents)

## Help

- Questions: [open an issue](https://github.com/dophq/dopbase-skills/issues) or write to dev@dopbase.com
- Security reports: [SECURITY.md](https://github.com/dophq/dopbase-skills/blob/main/SECURITY.md)
- [Privacy policy](https://dopbase.com/privacy) and [terms](https://dopbase.com/terms)

[Apache 2.0](https://github.com/dophq/dopbase-skills/blob/main/LICENSE). The license doesn't cover the Dopbase name or logo.
