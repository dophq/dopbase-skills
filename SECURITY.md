# Security policy

These skills steer AI agents on machines that hold secrets, so a bad instruction in them can leak a credential or change the wrong environment. Please report a problem privately.

## Report a vulnerability

Use GitHub private vulnerability reporting:

1. Open this repository's **Security** tab.
2. Select **Report a vulnerability**.
3. Fill in the private advisory form.

Don't open a public issue or pull request for an undisclosed problem, and don't include live credentials or secrets from a system you don't own.

Useful reports name the skill version (from `plugins/dopbase/.claude-plugin/plugin.json`), the agent and model, the Dopbase CLI version, what you asked, and what the agent did, with secrets removed.

A vulnerability in Dopbase itself goes to the [Dopbase repository](https://github.com/dophq/dopbase/security).

## Supported versions

Fixes go into the latest release only.
