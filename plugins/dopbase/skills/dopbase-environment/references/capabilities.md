# What Dopbase can do

Read this when the developer asks what Dopbase can do, or when a task needs a feature you haven't used. Each row is one feature and the command that does it. Read the command's `--help` before the first use. The last column says whether you may run it or whether it's for the developer.

Dopbase is one binary: a server that keeps secrets encrypted per project and environment, a web Admin UI, and a CLI that gives a command its secrets without writing a file. The server can be self-hosted (a binary or Docker) or Dopbase Cloud.

## Secrets and running

| Feature | Command | Who |
|---|---|---|
| Run a command with an environment's secrets as env vars | `dopbase run [env] -- <cmd>`, or `-c '<shell string>'` | You |
| Pass only some secrets, or keep one already in the shell | `run --only A,B`, `run --preserve-env PORT` | You |
| Give a secret to a tool as a private temporary file | `run --mount KEY -- tool {KEY}` | You |
| Keep running when the server is unreachable, from an encrypted cache of the last run | automatic in `run`, prints `source=cache`; `dopbase cache list`, `cache clean` | You |
| List secret names, versions and dates (never values) | `dopbase secret list [env]` | You |
| Show a secret's metadata | `dopbase secret get [env] KEY` | You |
| Print a value | `secret get --reveal` | Developer only |
| Set a value from stdin, a masked prompt or a file | `dopbase secret set [env] KEY --stdin` | You with Write; the prompt is for the developer |
| Have the server make a random value it never prints, or rotate it | `secret set [env] KEY --generate[=FORMAT[:BYTES]]` (Base62, hex, Base64, Base64URL) | You with Write |
| See a secret's versions and restore an older one | `dopbase secret history`, `secret rollback KEY N` | History: you. Rollback: you with Write, after asking |
| Delete a secret | `dopbase secret delete [env] KEY` | You with Write, after asking |
| Secret references such as `${DB_PASS}` inside another value | on when the server sets `DOPBASE_SECRET_REFERENCES=true` | Server setting |
| File secrets (a `.p8` or `.pem` stored as a file) | Admin UI, or `secret set --file` | You with Write |

## Projects and environments

| Feature | Command | Who |
|---|---|---|
| Create a project and its first environment from a `.env`, `.json`, `.yaml` or `.toml`, and write `dopbase.json` | `dopbase init project/env --from .env` | Developer |
| List projects and environments you can reach | `dopbase project list`, `dopbase env list [project]` | You |
| Create, clone, rename or delete a project or environment | `dopbase project …`, `dopbase env create/clone/rename/delete` | Developer |
| Import many secrets at once, with a preview | `dopbase import [env] FILE --dry-run`, then `--yes` | You with Write |
| Export secrets as dotenv, JSON, YAML, TOML, shell or a Docker env file | `dopbase export` | Developer only |
| Edit every secret as `.env` text in an editor | `dopbase env edit` | Developer only |
| Protected environments, hidden from grants made on the whole project | Admin UI, environment settings | Developer |

## Project file and servers

| Feature | Command | Who |
|---|---|---|
| Link a repo to a server, project and environment, with a git `branches` map | `dopbase.json` or `dopbase.toml` in the repo root | You write it after asking |
| Show the server, sign-in and environment in use | `dopbase status`, `dopbase --json status` | You |
| Pick the server for this machine, or go back to the local one | `dopbase connect <url>`, `dopbase connect local` | Developer |
| Default environment outside a repo with a project file | `dopbase env default project/env` | Developer |
| Check for a newer CLI | `dopbase update` (tells, doesn't install) | You |

## Sign-in, people and tokens

| Feature | Command | Who |
|---|---|---|
| Sign in as a person, in the terminal or the browser (also single sign-on) | `dopbase login`, `login --browser-open` | Developer |
| Save a token for one repo folder, or for the whole server | `dopbase login --token`, run inside the repo | Developer |
| Show what the current login or token reaches | `dopbase access` | You |
| Personal tokens (`dpp_`) at Names only, Read or Write, for a project or environment | `dopbase token personal create/list/revoke` | Developer. Root has none |
| AI agent accounts with their own access and one token each | Admin UI, AI agents page | Developer |
| Runner tokens (`dbs_`) for one environment, for CI and deployed apps | `dopbase token create project/env`, `token list`, `token revoke` | Developer |
| People, groups, roles, grants and single sign-on | Admin UI | Developer (roles and SSO: root) |

## Server and records

| Feature | Command | Who |
|---|---|---|
| Start a local server, set it up, reset a password | `dopbase server start`, `server setup`, `dopbase admin reset-password` | Developer |
| Encrypted backups and restores | `dopbase backup`, `dopbase restore` | Developer (root) |
| Audit log of every read and change, with a hash chain | `dopbase audit list/export/verify` | Developer with audit access |

Levels, lowest first: **Names only** (`metadata`) lists names, **Read** also runs commands with values, **Write** also sets, imports and deletes. A token never reaches more than its account, and never manages people, grants, projects or other tokens.

Docs: https://docs.dopbase.com
