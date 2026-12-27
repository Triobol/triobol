# Triobol

## Free MCP beta for Codex

[Download v0.1.0](https://github.com/Triobol/triobol/releases/tag/v0.1.0) · [Install and uninstall](mcp-free/README.md) · [Inspect the Python file](mcp-free/triobol.py)

Get one clarifying question or a next step after a failed check. The optional Python unittest runner calls the local MCP automatically on exit code 1. Codex chooses its own tools separately. No Triobol account or hosted service is needed.

## Free Codex Skill

**Find the failing test in a long Python run.** Triobol is a free Codex Skill that summarizes verbose `unittest` output and locates Python definitions without importing your code.

[Install the free Skill](docs/SKILL.md) · [Try four tasks with your team](docs/SKILL.md#try-four-tasks) · [Read the source](skills/triobol/SKILL.md)

In Codex, ask:

> Use $skill-installer to install https://github.com/Triobol/triobol/tree/main/skills/triobol

Then try:

> Use $triobol to review my Python tests. Keep the original exit status, list failing tests and tell me if more diagnostics are needed.

The included Python helpers work locally without a Triobol account or API key. They do not upload results. Use non-sensitive examples. Diagnostic text may appear in your AI session. Savings depend on your workflow.

## API research

[Free beta](BETA.md) · [Run the API example](docs/API.md) · [Get study updates](https://github.com/Triobol/triobol/discussions/1)

## What does a successful answer cost?

Imagine your agent needs a source published in the last 24 hours. A cheap search returns an older source twice before finding a usable result. A more expensive search finds it on the first try.

| Fictional search | Price per call | Calls | Cost for one valid answer |
| --- | ---: | ---: | ---: |
| Provider A | $0.003 | 3 | $0.009 |
| Provider B | $0.006 | 1 | $0.006 |

The cheaper call cost more to finish the task. This illustration holds all other costs equal. In the beta, we also account for model usage, integration costs, elapsed time, and failures. A result that misses a required source does not count as a success.

## Try Triobol

- **Building a search or extraction agent?** [Read the four-task beta plan](BETA.md). We’re looking for three developers or teams to compare their own provider choices with guided choices.
- **Exploring the API?** [Run a local example](docs/API.md) with Python or curl. It shows a separate use case for API builders, exploring a product idea and its break-even point.

The examples use fictional data. The hosted API is not open to the public. This repository contains the free Skill, documentation and sample clients. The recommendation engine and operational datasets remain private.
