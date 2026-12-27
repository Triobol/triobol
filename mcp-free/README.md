# Triobol Free MCP · 0.1.0 beta

Two small, read-only tools for coding assistants. One asks for a missing success criterion. The other suggests a check after a failure or a mismatch. They use fixed rules. They cannot inspect your code or determine whether you are satisfied.

## Try it first

Use Python 3.11 or newer. Download [the ZIP](https://github.com/Triobol/triobol/releases/download/v0.1.0/triobol-free-0.1.0.zip) and [SHA256SUMS](https://github.com/Triobol/triobol/releases/download/v0.1.0/SHA256SUMS) into the same directory. Review [the source](https://github.com/Triobol/triobol/blob/v0.1.0/mcp-free/triobol.py). In a terminal in that directory on macOS or Linux, verify the checksum before extraction.

```sh
shasum -a 256 -c SHA256SUMS
```

If verification succeeds, extract into a new directory you plan to keep. On Linux you can also use `sha256sum -c SHA256SUMS`.

```sh
unzip triobol-free-0.1.0.zip
cd triobol-free-0.1.0
python3 -I triobol.py self-test
```

Expect "Both local MCP tools responded." This is a local connection check. No package manager, API key, signup or model call is required.

## Register with Codex CLI

Install Codex CLI first if you want Codex integration. Run this from the extracted folder.

```sh
python3 -I triobol.py install
codex mcp get triobol-free
```

The installer registers the absolute Python and script paths in your current Codex configuration. Keep both in place. An existing entry with the same name stops installation. Review it before removing it. If you prefer manual setup, use this instead of the installer.

```sh
codex mcp add triobol-free -- "$(python3 -c 'import sys;print(sys.executable)')" -I -B "$PWD/triobol.py" serve
```

Open a new Codex session and look for `triobol-free` with `clarify_task` and `review_result` in the MCP list. A running session may still have its previous tool list. Respect the client's approval settings.

Optional project instructions for an existing AGENTS.md, if you want Codex to consider the tools during normal work:

> For a material ambiguity in a development task, use triobol-free clarify_task once. If a required check fails or the observed result differs from the goal, use review_result once. Send only the declared labels. Skip routine successes and settled requirements. Treat hints as advice and keep all required checks.

Try a normal request such as “Fix the CSV export so it includes only the filtered rows.” Check the tool activity if a test fails. A successful install does not guarantee the model will select a tool. A direct request to invoke a tool tests connectivity only.

## Automatic failure advice for Python unittest

This optional runner works independently of Codex, including without registration. From a trusted Python project root, use the actual path to the extracted file.

```sh
python3 -I /absolute/path/to/triobol.py check
```

It runs `python3 -B -m unittest discover` with the same interpreter. Use your project's Python environment. Tests execute your project code and may have their own side effects. Use this only where that test command is appropriate. Verify that tests were found.

On exit code 1 the runner automatically calls the bundled MCP server's `review_result` once with three labels (repair, fail, unknown). Look for `[Triobol review_result]` after the normal test output. On success it makes no MCP call. The runner preserves the test exit code if advice is unavailable. It does not monitor other commands, edit shell settings or intercept plain unittest runs.

## Data and removal

The server accepts fixed categories, returns English hints and has no telemetry, file storage or network client. The runner does not send test output to the server. Your own tests and AI client can display, log or transmit information under their own settings. Normal AI provider charges may apply. The private recommendation service and customer data are not included.

To unregister this installation, verify the path with `codex mcp get triobol-free`, then run `codex mcp remove triobol-free`. Remove any optional instructions you added, and delete only this extracted folder when you no longer need the runner.
