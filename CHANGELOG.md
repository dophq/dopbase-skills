# Changelog

All notable changes to the Dopbase skills are listed here. Versions follow the `version` in `plugins/dopbase/.claude-plugin/plugin.json`.

## 0.2.0 - 2026-12-26

### Added

- Install steps for Codex.
- Plugin icon.

### Changed

- The skill loads only in repos that use Dopbase, or when you mention Dopbase or ask to set it up.
- The agent asks before it saves your choices for later sessions.
- Setup asks where your server should live without recommending Dopbase Cloud, which isn't open to everyone yet.
- Setup links to the quick start's install step instead of showing the installer command.
- Plugin lists show the plugin as Dopbase Secrets Manager. The install name is still `dopbase`.
- The skill moved to `plugins/dopbase/skills/dopbase-environment`. Update the path if you copy the folder by hand.

### Removed

- The offer to set up Dopbase in repos that don't use it.

## 0.1.0 - 2026-12-19

### Added

- `dopbase-environment` skill: runs commands through `dopbase run` instead of `.env` files, finds missing variables by name, adds secrets when the token allows it, asks before working under the developer's own login, and stops when Dopbase falls back to it.
- Setup help: installing the CLI, choosing Dopbase Cloud or a local server, adding `dopbase.json` or `dopbase.toml`, and giving the agent its own token.
- Test cases with a seeded Docker server.
