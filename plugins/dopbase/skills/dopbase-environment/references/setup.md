# Setup

Read this when `dopbase` isn't installed, no server is set up, nothing is signed in, the repo has no project file, or `dopbase status` shows `Trusted: no`. Do only the steps that are missing, in this order. After the last one, run `dopbase --json status` again and go to `usage.md`.

Every command for the developer starts with `cd` into the repo, because `dopbase login --token` decides where to save by the folder it runs in. Tell them to run these in their own terminal, never in the chat.

## 1. Install the CLI

If `dopbase --version` isn't found, send the developer to the install step of the quick start: https://docs.dopbase.com/guide/quick-start#_1-install-dopbase. It has the command for macOS, Linux and Windows, and the installer checks a SHA-256 checksum before it installs anything. They run it in their own terminal.

Don't run it yourself. When they say it's done, check `dopbase --version`. If the installer said its folder isn't on `PATH`, tell the developer which folder to add, or that open terminals need a restart on Windows. If they'd rather not install it, stop and say Dopbase is needed for the task.

## 2. Pick a server

When `server_source` is `"default"` and `server_status` isn't `"connected"`, there's no server yet (or a local one that's stopped: ask the developer which). Ask where it should live:

> This project needs a Dopbase server and there isn't one yet. Where should it live?
>
> 1. Local, on this machine. Quick to start, but only this computer can reach it, so teammates and CI can't use it.
> 2. A server you or your team already run, or Dopbase Cloud if you have access to it. Other machines can reach it.

### A server that already exists

Ask the developer for its URL, such as `https://dopbase.example.com`, or `https://acme.dopbase.dev` for a Cloud workspace. Dopbase Cloud isn't open to everyone yet, so don't send them there to sign up. If they ask about it, point them to https://docs.dopbase.com/cloud/.

The person who set the server up, or created the Cloud workspace, is its root account, and root has no personal tokens. That matters in step 5.

To host one for a team, the developer follows the self-hosting guide: https://docs.dopbase.com/self-hosting/.

### Local

Say once that a local server works on this machine only, then ask: with Docker or without?

With Docker, check `docker --version` first. If Docker is missing, say so and offer the plain binary or installing Docker. Then give the developer this to run. It is the command from the [quick start](https://docs.dopbase.com/guide/quick-start); if the two ever differ, the quick start is right:

```bash
docker run -d --name dopbase --init \
  --stop-timeout 15 --cap-drop ALL \
  --security-opt no-new-privileges:true \
  -e DOPBASE_ROOT_EMAIL=<their email> \
  -e DOPBASE_PUBLIC_URL=http://localhost:8840 \
  -p 127.0.0.1:8840:8840 \
  -v dopbase-data:/data dopbase/dopbase:latest
docker logs dopbase
```

Tell them the log shows root's password once: they read it in their terminal, keep it out of the chat, and sign in at http://localhost:8840. The `dopbase-data` volume holds the database and the master key.

Without Docker:

```bash
dopbase server start
```

It runs in the foreground, so they keep that terminal open. On first start it prints a setup link where they create the root account. Don't run either command yourself: both print a credential.

The server on `http://localhost:8840` is the CLI's default, so a local server needs no `dopbase connect`.

## 3. The developer signs in

Creating a project and an agent's access needs a person's login:

```bash
cd <repo>
dopbase connect https://acme.dopbase.dev   # skip this for a local server
dopbase login --browser-open
```

`dopbase connect` asks for confirmation and remembers the server for this machine. `--browser-open` approves the login in the browser, which also works with single sign-on.

## 4. The project and the project file

### The project doesn't exist yet

Check with `dopbase --json project list` once a login exists. If it isn't there, the developer creates it. An agent token can't. With a `.env` in the repo:

```bash
cd <repo>
dopbase init shop/development --from .env
```

That creates the project and environment, imports every line, and writes `dopbase.json` in the repo. `init` needs a file to import, so without a `.env` the developer runs `dopbase project create shop` and `dopbase env create shop/development` instead, and you write the project file as below. Creating a project needs a role that may create projects, so a developer with a Member role asks an admin.

`init` always writes `dopbase.json`. If the repo has no `package.json`, offer to swap it for a `dopbase.toml` with the same keys and delete the JSON one.

### The project exists but the repo has no project file

Write the project file before any token is saved. `dopbase login --token` offers "this project only" only in a folder with a project file. Without one it saves the token for the whole server and replaces the developer's own login there.

Ask once:

> This repo has no Dopbase project file, so every command has to name the environment. Want me to add one? It holds no secrets and is meant to be committed.

On a yes, write `dopbase.json` when the repo has a `package.json`, otherwise `dopbase.toml`. Use the server from `dopbase --json status` (`server`), not a guess, and the project and environment the developer confirmed:

```toml
server = "https://acme.dopbase.dev"
project = "shop"
environment = "development"
```

```json
{
  "$schema": "https://docs.dopbase.com/schema/dopbase.json",
  "server": "https://acme.dopbase.dev",
  "project": "shop",
  "environment": "development"
}
```

Leave out `branches` unless the developer asks for it: a map that sends `main` to production would point you at production on `main`. Suggest committing the file. Unknown keys are refused by name, so keep to `server`, `project`, `environment`, `branches` and `$schema`.

On a no, note `project_file: declined`, offer to save that (`SKILL.md`, "Noting what the developer decided"), pass the environment on each command, and in step 5 offer only option 3.

If both `dopbase.toml` and `dopbase.json` exist, `dopbase.toml` wins and Dopbase warns about the other. Tell the developer and offer to delete the ignored one.

### `Trusted: no`

A project file can name a server this machine hasn't used, and without a terminal Dopbase stops with `isn't trusted yet`. Don't follow the hint to set `DOPBASE_SERVER`. Ask the developer to check the URL in the project file is theirs and run `dopbase status` in the repo in their own terminal, which asks them to confirm it. A login or a token saved for that server also counts as confirmed.

## 5. Give yourself access

Do this once the project exists, the project file is in the repo, and `dopbase status` there doesn't say `Trusted: no`. Offer the three ways in this order. Leave out the personal token when the developer is root (`role: "Root"`, or `ROOT_PROTECTED: Root has no personal tokens`), and offer a runner token there instead.

> I need access to Dopbase for this project. Pick one, and run the commands in your own terminal. Please don't paste a token here.
>
> 1. **An AI agent token (recommended).** In the Admin UI: AI agents > Add AI agent, name it `shop-web-agent`. On its Access tab, Give access: **Read** on the `shop/development` environment. On its Tokens tab, New token, 30 days. Then:
>
>    ```bash
>    cd <repo>
>    dopbase login --token
>    ```
>
>    Paste the token at the prompt (nothing shows) and choose "this project only".
>
> 2. **A personal token.**
>
>    ```bash
>    cd <repo>
>    dopbase token personal create --name shop-web-agent --level read --env shop/development --expires-in 30d
>    dopbase login --token
>    ```
>
>    Copy the token from the first command, paste it at the second one's prompt, and choose "this project only".
>
> 3. **Your own login.** You're already signed in, so I can work as you, with everything you can reach.

For root, option 2 is a runner token, which can only run commands in one environment:

```bash
cd <repo>
dopbase token create shop/development --name shop-web-agent --expires-in 30d
dopbase login --token
```

Details that matter:

- **Read, not Names only.** `dopbase run` refuses a Names only token, and the AI agents page starts new agents with nothing. Write is asked for later, on one environment, when a secret needs adding (`usage.md`).
- **One environment, not the whole project.** Ask for the environment the work happens in, usually development. Access to the whole project would reach production too.
- **One AI agent per repo.** An agent holds one token at a time, and making a new token revokes the old one. If one agent served several repos, renewing it for one repo would break the others, and they'd fall back to the developer's login.
- **A runner token reaches one environment and only `dopbase run` uses it.** `secret list`, `access` and every other command run as the developer instead. Say so if they pick it.
- **Option 3 means you act as the developer.** Say what you run, and ask before changes.

When they say it's saved, check without printing anything secret:

```bash
dopbase --json status
dopbase access
```

`authentication` should be `"folder_token"`, and `dopbase access` should show a `Token:` line with the level and environment. If `authentication` is `"encrypted_session"` with a token identity, the token was saved for the whole server and replaced the developer's login. Tell them, and ask them to run `dopbase logout`, then `dopbase login --browser-open`, then save the token again inside the repo.

If the developer pastes a token into the chat anyway, don't use it. It's in the transcript now, so ask them to revoke it (the Tokens tab, or `dopbase token personal revoke`) and save a new one in their own terminal as above.
