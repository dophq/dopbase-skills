# Changelog

All notable changes to the Dopbase skills are listed here. Versions follow the `version` in `.claude-plugin/plugin.json`.

## 0.1.0 - 2026-12-19

### Added

- `dopbase-environment` skill: runs commands through `dopbase run` instead of `.env` files, finds missing variables by name, adds secrets when the token allows it, asks before working under the developer's own login, and stops when Dopbase falls back to it.
- Setup help: installing the CLI, choosing Dopbase Cloud or a local server, adding `dopbase.json` or `dopbase.toml`, and giving the agent its own token.
- Test cases with a seeded Docker server.
