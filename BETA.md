# Find a failing Python test with Triobol for Codex

**We're inviting three independent developers or teams who use Codex with Python to try Triobol for free.** We want to find out whether making the goal explicit helps you repeat yourself less and redo less work.

<a name="try-it-privately-in-one-minute"></a>

## Install with Skills.sh

**Which test would you open first?** Here are three excerpts from a sample run of 101 tests. You can try this part without installing anything.

    Routine passes omitted: 100.
    FAIL: test_total
    AssertionError: 15 != 36

<details>
<summary>Check your answer</summary>

Open `test_total`. The test expected 36 and got 15. Check how the function combines 12 and 3 before changing the test. The sample fails on purpose. Triobol keeps the failure visible and preserves exit code 1.

</details>

[Watch the 20-second demo](https://raw.githubusercontent.com/Triobol/triobol/main/docs/media/triobol-demo.mp4) · [Ask about the free beta](#interested-in-one-of-the-three-places)

Review the [Skill files](skills/triobol) first. In a fresh project folder with Node.js and npx available, run this command. `--yes` accepts the defaults without prompting. If you already have Triobol installed, keep your existing copy.

```bash
npx skills add Triobol/triobol --skill triobol --agent codex --yes
```

Look for `Installed 1 skill` and `.agents/skills/triobol`. A warning about skipping `docs/SKILL.md` refers to the guide. The Skill lives in `skills/triobol`.

[View on Skills.sh](https://www.skills.sh/triobol/triobol/triobol) · [Other installation options](docs/SKILL.md#install). To opt out of [CLI installation telemetry](https://skills.sh/docs/cli) in Bash or Zsh, prefix the command with `DISABLE_TELEMETRY=1`.

## Check your installation

In the same folder, run this one-minute check in Bash or Zsh with Python 3.11 or newer. It uses fictional output and requires no Codex session, MCP server or API key.

```bash
printf '%s\n' 'FAIL: test_total (suite.Check.test_total)' 'Ran 1 test in 0.001s' 'FAILED (failures=1)' |
  python3 .agents/skills/triobol/scripts/adaptive.py tests
```

The summary should include `FAIL: test_total` and the command should exit with status 1. The sample fails on purpose so you can see whether the helper preserves a failure. A missing file or Python error means the check did not run.

[Try four practice tasks](docs/SKILL.md#try-four-tasks) or [request a beta update](#interested-in-one-of-the-three-places). You can also stop here and keep using the Skill privately.

| Free tool | What you can try today |
| --- | --- |
| [Codex Skill](docs/SKILL.md) | Find a failing Python test in verbose output and locate a definition. |
| [Optional MCP v0.1.0](mcp-free/README.md) | Ask for a missing success criterion or suggest a next check after a failure or mismatch. |

The MCP uses fixed rules. It doesn't inspect your implementation or decide whether you met the goal. Its optional test runner can call the tool on a failing run. Codex decides separately when to use tools. We haven't established that Triobol saves time, tokens or rework.

## Interested in one of the three places?

[Open the GitHub discussion](https://github.com/Triobol/triobol/discussions/1) and comment **Interested in the Codex trial** once to request the next update. Solo developers, small teams and teams using multiple agents are welcome. One independent project or organization per place. You can also subscribe silently.

This is a public thread. A comment requests information only. It doesn't enroll you or reserve a place. We'll post next steps in the thread. Please don't post contact details, code, prompts, screenshots, logs, credentials or customer data.

## What the optional trial involves

1. Choose [four comparable practice tasks](docs/SKILL.md#try-four-tasks) with fictional data. Write down the expected behavior and required checks before you start each one.
2. Use your usual approach for tasks 1 and 4, and the free Skill for tasks 2 and 3. Keep the model and settings consistent.
3. Check both the behavior and the tests. Note privately when you had to explain an existing requirement again or redo work because it was missed. New requirements don't count.
4. On the next similar task, would you choose Triobol again?

You can decline an interview, keep all results on your device or stop at any time. No Triobol account, card or automatic upgrade. Your usual AI provider charges may apply. Stop if a step would require extra spending. Use only trusted code and non-sensitive examples.

[Back to Triobol](README.md) · [MCP setup and removal](mcp-free/README.md)
