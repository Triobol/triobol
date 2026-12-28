# Triobol

**Did Codex build what you asked for?** Triobol helps you clarify what counts as done and find the next check when a Python test fails.

[Install with Skills.sh](#install-with-skillssh) · [Try the free beta](BETA.md) · [See the Skill on Skills.sh](https://www.skills.sh/triobol/triobol/triobol)

[Watch the 20-second demo](https://raw.githubusercontent.com/Triobol/triobol/main/docs/media/triobol-demo.mp4) · 101 sample tests, 100 passes summarized, one failure preserved.

<details>
<summary>Play the demo here</summary>

![Triobol finds test_total in a real run of a sample Python suite. Exit code 1 is preserved.](docs/media/triobol-demo.gif)

Edited terminal output from a local run. The sample fails intentionally. The local path is shortened.
</details>

## Install with Skills.sh

Review the [Skill files](skills/triobol) first. In a fresh project folder with Node.js and npx available, run this command. `--yes` accepts the defaults without prompting. If you already have Triobol installed, keep your existing copy.

```bash
npx skills add Triobol/triobol --skill triobol --agent codex --yes
```

Look for `Installed 1 skill` and `.agents/skills/triobol`. A warning about skipping `docs/SKILL.md` refers to the guide. The Skill lives in `skills/triobol`.

[Check your installation in one minute](BETA.md#check-your-installation) using fictional Python test output. No repository clone or MCP setup required. To use the Skill in Codex, open the project in a fresh session and mention `$triobol`.

The [Skills CLI](https://skills.sh/docs/cli) collects anonymous installation telemetry by default. To opt out in Bash or Zsh, prefix the command with `DISABLE_TELEMETRY=1`.

## Free MCP beta for Codex

[Download v0.1.0](https://github.com/Triobol/triobol/releases/tag/v0.1.0) · [Install and uninstall](mcp-free/README.md) · [Inspect the Python file](mcp-free/triobol.py)

Get one clarifying question or a next step after a failed check. The optional Python unittest runner calls the local MCP automatically on exit code 1. Codex chooses its own tools separately. No Triobol account or hosted service is needed.

## Free Codex Skill

**Find the failing test in a long Python run.** Triobol is a free Codex Skill that summarizes verbose `unittest` output and locates Python definitions without importing your code.

[Install the free Skill](docs/SKILL.md) · [Try four tasks with your team](docs/SKILL.md#try-four-tasks) · [Read the source](skills/triobol/SKILL.md)

If you prefer the Codex installer, ask:

> Use $skill-installer to install https://github.com/Triobol/triobol/tree/main/skills/triobol

Then try:

> Use $triobol to review my Python tests. Keep the original exit status, list failing tests and tell me if more diagnostics are needed.

The included Python helpers work locally without a Triobol account or API key. They do not upload results. Use non-sensitive examples. Diagnostic text may appear in your AI session. Savings depend on your workflow.

## Earlier API research

[Run a local example](docs/API.md) with fictional data. This separate experiment explores API selection and cost per successful task. The hosted API is closed. The recommendation engine and operational datasets remain private.
