# Triobol for Codex

Use this free Skill to locate Python functions and inspect long test runs. Python 3.11+ is recommended. The scripts use the standard library. No Triobol account or hosted service is required.

## Install

For a project-local install with npx, follow the [Skills.sh instructions and installation check](../BETA.md#install-with-skillssh). The examples below use a repository clone.

Review the [Skill files](../skills/triobol) first. In Codex, ask:

> Use $skill-installer to install https://github.com/Triobol/triobol/tree/main/skills/triobol

If you prefer a project-local copy, copy the entire [triobol directory](../skills/triobol) to `.agents/skills/triobol` in a trusted project. Keep any existing installation intact. Start a new session if needed. To remove the Skill, remove only the copy you installed.

## One-minute check

From the root of a clone of this repository, run these commands in Bash or Zsh. They use a fictional log and the helper’s own source file.

```bash
set -o pipefail
printf '%s\n' 'test_demo (suite.Check.test_demo) ... ok' 'Ran 1 test in 0.001s' 'OK' |
  python3 skills/triobol/scripts/adaptive.py tests
python3 skills/triobol/scripts/focus.py find tests skills/triobol/scripts/focus.py
```

Look for one routine pass omitted, the original test count, an OK status and a line range for the function. Try this failure example separately. It should print `test_total` and exit with status 1.

```bash
printf '%s\n' 'FAIL: test_total (suite.Check.test_total)' 'Ran 1 test in 0.001s' 'FAILED (failures=1)' |
  python3 skills/triobol/scripts/adaptive.py tests
```

The summary previews a limited number of lines and up to eight failure names. Keep the test runner's exit status and inspect the full diagnostics when required. A zero-test run cannot pass. Only run tests in projects you trust.

## Try four tasks

We’re looking for three teams that regularly debug Python tests in Codex. You can try this exercise now without enrolling.

1. Pick four synthetic failures of similar difficulty. Decide what must be diagnosed and which checks must pass. Use a fresh session and clean project copy each time, keeping model and settings fixed.
2. Use your normal workflow without Triobol for tasks 1 and 4. Use the Skill for tasks 2 and 3. Mark an uncertain setup as inconclusive.
3. Record correctness, elapsed time, retries and total tokens locally, including failed attempts. Leave missing values unknown. Would you use the Skill again on a new task?

[Follow the study discussion](https://github.com/Triobol/triobol/discussions/1) for updates. Subscribing or commenting does not enroll you. Participation and sharing a summary are separate choices. No card or automatic paid upgrade. Your AI provider's usual fees may apply.

**Keep results private.** The helpers do not redact logs. Never post code, paths, credentials, prompts, customer information or test output. The optional contribution command only previews manually supplied numbers locally. The bundled display policy is static. This exercise cannot establish the benefit of future hosted recommendations.
