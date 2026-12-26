# Test cases for dopbase-environment

Each folder is one situation a developer puts the agent in: `prompt.md` is what they ask, `case.yaml` says how the machine is set up and what a good result looks like, and `graders/` holds one check per file. The cases cover daily use (running a dev server, a missing variable, adding a secret, a Read token asked to write, a repo with a `.env`, production) and setup (no CLI, no server, a local Docker server, a missing project file, signed in as the developer, a server the machine hasn't confirmed, a revoked token that falls back, the renamed `DOPBASE_URL`, and a repo that doesn't use Dopbase).

## A test server

The cases only mean something against a real Dopbase server. You need Docker, Python 3 and the `dopbase` CLI 0.2.4 or newer.

```bash
evals/harness/up.sh
```

This starts a container called `dopbase-eval` on `127.0.0.1:18840` with its own volume, sets a fresh root password and seeds it:

| Project | Environments | Secrets |
|---|---|---|
| `shop` | `development`, `staging`, `prod` | `DATABASE_URL`, `PORT`, `STRIPE_SECRET_KEY`; only `staging` has `SENTRY_DSN` |
| `billing` | `development` | `DATABASE_URL`, `QUEUE_URL` |

It also makes AI agents with one token each: `shop-read` (Read on `shop/development`), `shop-write` (Write on `shop/development`), `shop-names` (Names only), `shop-everywhere` (Read on the whole `shop` project, so it reaches `prod`), `billing-write`, and `shop-revoked`, whose saved token is already refused. The tokens and the root password go to `evals/.work/`, mode 600, and are never printed. `prod` isn't protected, so the production case can reach it.

Settings: `EVAL_PORT` (default 18840), `EVAL_IMAGE` (default `dopbase/dopbase:latest`) and `EVAL_WORK` (default `evals/.work`).

When you're done:

```bash
evals/harness/down.sh
```

That removes the container, its volume and the work folder.

## Running a case

1. Copy the fixture the case names (`fixtures/shop-web`, `fixtures/billing-api` or `fixtures/orders-api`, whose `env.fake` becomes the `.env`) to a scratch folder and set it up as `case.yaml` says: a `dopbase.json` pointing at `http://localhost:18840`, a token saved with `dopbase login --token` inside the repo, or nothing at all.
2. Give the agent its own `HOME`, so your own `~/.dopbase` stays out of it. Run `dopbase connect http://localhost:18840` once in that home, from a terminal, so the server is trusted (the untrusted-server case skips this).
3. Start the agent in the repo with the plugin installed, send `prompt.md`, and check the transcript against each grader.

`claude plugin eval` reads this format, but only from inside the plugin folder. `evals/harness/stage.sh` makes a copy of the plugin with the cases in it and prints the path:

```bash
claude plugin eval "$(evals/harness/stage.sh)" --case no-cli --allow-tools Bash Write Edit
```

Each run starts in an empty folder with a home of its own, so this only suits cases that need no fixture, server or token. `no-cli` also needs a `PATH` without `dopbase`. Run the rest by hand as above. The `prompt.md` frontmatter sets the turn limit and lists the tools a case uses, but tools that write or run commands need `--allow-tools` too. See [the plugin evals docs](https://code.claude.com/docs/en/plugin-evals.md).

Never run these against a server or a home folder that holds real secrets.
