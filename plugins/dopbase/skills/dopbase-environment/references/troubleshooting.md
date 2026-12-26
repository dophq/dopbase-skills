# When a Dopbase command fails

Read this when a `dopbase` command prints an error or a warning you didn't expect. Find the message, do what the row says, and don't look for a way around a refusal. Never fix a sign-in problem with the developer's saved login or by pasting a token into a command.

| What you see | What it means and what to do |
|---|---|
| `your login is used instead` (in a `Dopbase warning:` or `Dopbase:` line) | Your token didn't work and the command ran as the developer. Stop and tell them (`usage.md`, "When Dopbase uses the developer's login"). |
| `DOPBASE_URL was renamed to DOPBASE_SERVER` | Something set the old name, maybe a shell profile or an old note. Tell the developer to unset `DOPBASE_URL`. Don't set `DOPBASE_SERVER` yourself; the project file names the server. |
| `isn't trusted yet. Run a dopbase command here in a terminal to trust it, or set DOPBASE_SERVER=…` | The project file names a server this machine hasn't confirmed. Don't set `DOPBASE_SERVER`. Ask the developer to check the URL is theirs and run `dopbase status` in the repo in their own terminal (`setup.md`, "Trusted: no"). |
| `Plain HTTP does not encrypt traffic to http://…` | A warning for a server on plain `http://`. Fine for `localhost`. For any other host, tell the developer. |
| `AUTHENTICATION_INVALID`, or a message naming `DOPBASE_TOKEN`, the project's saved token or the saved login as refused | That credential is expired, revoked, mistyped or for another server. Ask for a new one saved the same way (`setup.md`, step 5). A new AI agent token revokes the old one. |
| `DOPBASE_TOKEN is set but empty` | Something exported an empty `DOPBASE_TOKEN`. Ask the developer to unset it or set it properly. |
| `AUTHORIZATION_DENIED: Your access to this environment does not allow this.` on `run` | The token is Names only, or doesn't reach this environment. Running needs Read. Ask for Read on the environment. |
| `AUTHORIZATION_DENIED` on `secret set`, `import` or `delete` | No Write. Offer the two ways in `usage.md`, "Without Write access". |
| `AUTHORIZATION_DENIED: Your role does not allow this operation` | A token can't create projects or environments, and some roles can't either. The developer does it, or asks an admin. |
| `ENVIRONMENT_NOT_FOUND` | The name is wrong, or the environment exists and your token can't see it (outside its scope, or protected). Check `dopbase env list`, then ask. |
| `ROOT_PROTECTED: Root has no personal tokens` | The developer is root. Offer the AI agent token or a runner token instead (`setup.md`, step 5). |
| `interactive login requires a terminal` | A login was started from your shell, which has no terminal. Give the command to the developer. |
| `DOPBASE_TOKEN is set, so Dopbase would ignore a saved login` | The developer exported `DOPBASE_TOKEN`, which wins over any saved login. Use it, or ask them to unset it first. |
| `Dopbase warning: ignoring …/dopbase.json because …/dopbase.toml is in the same folder` | Both project files exist and the TOML one wins. Tell the developer and offer to delete the ignored file. |
| `failed to parse …/dopbase.toml` (or `.json`) pointing at a line | The project file is broken or has a key Dopbase doesn't know, often a typo such as `enviroment`. Fix that line. |
| `Could not connect to Dopbase` | The server is unreachable. `dopbase run` still works for an environment this login has run before: it warns, uses its encrypted cache and prints `source=cache`. Tell the developer the command ran on cached values. Other commands fail: say the server is unreachable and stop. A stopped local server needs the developer to start it. |
| A message that the server needs a newer CLI | Tell the developer to run `dopbase update`, which says how to get the newer CLI, or to run the installer again (`setup.md`, step 1). |
| `command not found: dopbase` | `setup.md`, step 1. |
| The project isn't in Dopbase | The developer creates it (`setup.md`, step 4). Your token can't. |

If an error isn't in this table, read the command's `--help`, tell the developer what Dopbase said, and ask how to go on.
