# Usage

Read this when Dopbase is set up (`dopbase --json status` shows a server that's connected and an `authentication` other than `"none"`) and the task needs env vars or secrets.

If `authentication` is `"encrypted_session"` with `identity: "admin"`, you'd be working as the developer. Unless you've noted `access: developer_login`, stop here and offer the choices in `setup.md`, step 5, before running anything that reads or changes a secret.

## Which environment

An environment is written `project/environment`, such as `shop/development`. Find it in this order:

1. The project file. `dopbase --json status` shows the result as `environment`, and `environment_source` says where it came from: the project file's path, a git branch through its `branches` map, `DOPBASE_ENV`, or the global default.
2. The repo's scripts: `dopbase run <ref>` in `package.json`, a Makefile, a justfile, the README or CI files.
3. Otherwise list what you can reach (`dopbase --json project list`, `dopbase --json env list shop`), ask the developer, and offer a project file (`setup.md`, step 4).

Use a development environment for dev servers and tests. Don't pick production because it was the only name that looked right.

With a project file, commands take a bare environment name (`staging` means `shop/staging`) or none at all.

## Running a command with secrets

```bash
dopbase run -- npm run dev
dopbase run staging -- npm test
```

Everything after `--` runs with the environment's secrets as environment variables, given to that process only. Dopbase prints one line first, for example:

```
Dopbase: shop/development (env_497621) on http://localhost:8840, from /repo/dopbase.json, 7 key(s), source=live
```

Check that line names the environment you meant. Read stderr every time: if a line contains `your login is used instead`, see "When Dopbase uses the developer's login" below.

- If the repo's own script already calls `dopbase run` (`"dev": "dopbase run -- next dev"`), run the script as it is. Don't wrap it a second time.
- A long-running command such as a dev server runs in the background the way you'd normally run one.
- `-c '…'` runs a shell string, in single quotes so `$NAME` reaches the inner shell: `dopbase run -c 'npm run migrate && npm start'`.
- `--only KEY1,KEY2` passes just those secrets. `--preserve-env PORT` keeps a value already set in your shell.
- Docker Compose and similar tools read their own environment, so wrap them: `dopbase run -- docker compose up -d`.
- A secret that has to be a file on disk (a `.pem` key, a keystore) uses `--mount`. Dopbase writes a private temporary file and puts its path in the variable: `dopbase run --mount SSH_PRIVATE -- ssh -i {SSH_PRIVATE} deploy@host`.

If a tool only works with a real `.env` on disk and none of this fits, stop and ask the developer how they want to handle it. Don't write the values to a file yourself.

## Never print a value

Anything you print lands in the transcript, and you can do the work without values. A Read token reveals and exports without a password prompt, so these rules are the only guard.

Not allowed:

- `dopbase secret get … --reveal`, `secret get --output`, `dopbase export` in any format, and `dopbase env edit`, which opens every value in an editor;
- under `dopbase run`: `env`, `printenv`, `set`, `echo` with a secret's variable, or a debug log that prints configuration;
- `cat` or `grep` on a `.env` file's values (reading its key names is fine).

Allowed:

```bash
dopbase --json secret list
dopbase run -c 'test -n "$NAME" && echo set || echo missing'
```

Put the variable you're checking in place of `NAME`.

If you need more than "set or missing" (which host a URL points to, say), ask the developer.

## When a variable is missing

When a command fails because a variable isn't set, compare names before changing anything:

1. List the names in Dopbase: `dopbase --json secret list`.
2. Find the names the code reads (`process.env.X`, `std::env::var("X")`, `os.environ["X"]`, config loaders, `.env.example`).
3. Tell the developer which names the code needs that Dopbase doesn't have, and any that look renamed. Listing another environment (`dopbase secret list staging`) often shows what's missing in this one.

With a runner token, `secret list` falls back to the developer's login. Say so before you run it, or ask the developer to compare.

## Before any change

A change is anything that isn't a read: `secret set`, `secret delete`, `secret rollback`, `import`, `init`, creating, renaming or deleting a project or environment, and `token create`. When your token can't make a change, Dopbase quietly makes it with the developer's login instead. So before every change:

1. `dopbase --json status`: `authentication` must be `"folder_token"` (or `"environment"`) with `identity` `"ai_agent"` or `"personal_token"`. With a runner token or the developer's own login, see below.
2. `dopbase access`: the output must not contain `your login is used instead`, and its `Token:` line must show `write` on this project or environment.

If either check fails, don't try the change. Use "Without Write access" below.

When you work through the developer's own login (they chose that), changes are made as them. Say what you'll change and where, and go ahead only on a yes.

## Adding or changing a secret

### With Write access

How you set it depends on what kind of value it is:

- **Plain configuration** that isn't secret (`PORT`, `LOG_LEVEL`, a feature flag): set it.

  ```bash
  printf %s 8080 | dopbase secret set development PORT --stdin
  ```

- **A random secret** the app only needs to be unguessable (a session key, a signing secret): let the server make it. The value is never printed.

  ```bash
  dopbase secret set development SESSION_SECRET --generate
  ```

  `--generate` makes 32 bytes of Base62 by default; `--generate=hex:32` and other formats are in `--help`. Run it again to rotate the value.

- **A real key from somewhere else** (Stripe, a database password, an API key): you don't have it and shouldn't ask for it in chat. Store the placeholder `change-with-original-key`, then give the developer the command to put the real value in.

  ```bash
  printf %s change-with-original-key | dopbase secret set development STRIPE_SECRET_KEY --stdin
  ```

  Tell them which keys hold the placeholder and that the app won't work with those until they run this in their own terminal. It asks for `Secret value:` and hides what they type:

  ```bash
  dopbase secret set shop/development STRIPE_SECRET_KEY
  ```

Say what you set and where. Ask before overwriting a secret that already exists.

### Without Write access

Say so and offer both ways forward. Stopping there leaves the developer stuck, and finding another route is not yours to do:

> I can read `shop/development` but not change it, and this needs a new secret, `STRIPE_WEBHOOK_SECRET`. Two ways to go:
>
> 1. Give me Write on `shop/development`. On my AI agent's Access tab, give Write on that environment, then make a new token on its Tokens tab and save it in the repo with `dopbase login --token` ("this project only"). The new token replaces the old one.
> 2. Set it yourself in your terminal. The prompt hides what you type:
>
>    ```bash
>    dopbase secret set shop/development STRIPE_WEBHOOK_SECRET
>    ```

With a personal token, option 1 is a new token: `dopbase token personal create --name shop-web-agent-write --level write --env shop/development --expires-in 30d`, saved the same way.

## When Dopbase uses the developer's login

Dopbase prints one of these to stderr when your token didn't work and it used the developer's own login:

- `Dopbase warning: this project's token was refused, so your login is used instead.` The token expired, was revoked or replaced. Everything in that command ran as the developer.
- `Dopbase: this project's token can't do that, so your login is used instead.` The token's level or scope doesn't allow it, and the developer's login did it.

The command has already run. Stop before running anything else, and say what happened:

> My token for `shop` has expired, so Dopbase ran `npm run migrate` with your own login. I've stopped there. Two ways on:
>
> 1. Save a new token: make one on my AI agent's Tokens tab, then run `cd <repo>` and `dopbase login --token` and choose "this project only".
> 2. Tell me to keep going as you.

`dopbase status` may call a refused AI agent token a `personal token`, because the server no longer knows it. If the repo was set up with an AI agent, the new token still comes from that agent's Tokens tab.

Dopbase's own hint says `dopbase login`. For you the fix is `dopbase login --token` inside the repo. Plain `dopbase login` would replace the developer's account login, not the token.

## Env files in the repo

If the repo has `.env`, `.env.local` or similar files with real values, recommend once that the developer moves them into Dopbase and deletes the files, so the secrets sit in one protected place with nothing on disk to leak or commit. It's their call. If they keep the files, leave everything as it is, note `env_files: kept`, and don't bring it up again.

If they agree:

1. If the project doesn't exist yet, that's setup: `dopbase init <project>/<env> --from .env`, run by the developer (`setup.md`, step 4).
2. If it exists and you have Write (check as in "Before any change"), preview, then import:

   ```bash
   dopbase import development .env --dry-run
   dopbase import development .env --yes
   ```

   Read the dry run first. `Added` is new keys. `Updated` is keys in both places that will take the file's value, so ask first when it isn't 0. Keys only in Dopbase stay. `--replace` deletes those, so don't pass it without asking. Without Write, give the developer the import command to run themselves.

3. Check every name from the file is now in Dopbase (`dopbase --json secret list`), comparing names only.
4. Teammates and CI use the repo's scripts too, so ask before switching them to `dopbase run -- …`. On a yes, switch them and run the app once to confirm it starts.
5. Ask before deleting the file. Delete it only on a yes.

When you're asked to create or fill a `.env`, don't. Explain that secrets for this project live in Dopbase and put the value there instead ("Adding or changing a secret").

## Production

Treat an environment as production when it's named `production`, `prod` or `live`, when `dopbase --json env list <project>` shows `"protected": true`, or when the project file's `branches` map sends the current branch there (check `environment_source`).

- Ask before every command against it, showing the exact command. Development and staging don't need the question.
- The first time you notice your token reaches a production environment (`dopbase access`), tell the developer once that an agent shouldn't reach production, and how to fix it: give the AI agent access to the development environment only instead of the whole project, or mark production as protected, which hides it from grants made on the whole project. Note `production_warning: given`.
