# Can Codex pass the tests and still miss what you asked for?

**We're inviting three independent developers or teams who use Codex with Python to try Triobol for free.** We want to find out whether making the goal explicit helps you repeat yourself less and redo less work.

Imagine asking for a CSV export of **only the visible rows**. The test checks that a file exists. It passes even though the export includes hidden rows. What check would have caught that?

## Try it privately in one minute

[Run the local Skill example](docs/SKILL.md#one-minute-check) from a clone of this repository. It uses fictional test output. Look for the failing test name `test_total` and exit code 1. That failure is intentional. You can stop here without signing up.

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
