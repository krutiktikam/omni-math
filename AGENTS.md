# AGENTS.md: omnimath

## Project
Local-first backend and CLI for math and programming questions (work in progress, per README).
Stack: FastAPI, Ollama (deepseek-r1:1.5b), ChromaDB (all-MiniLM-L6-v2), SymPy, Ruff for generated-code checks. Windows, RTX 3050 4 GB.

## Start here
Read .agent/MEMORY.md and the newest 5 entries of .agent/ERRORS.md before anything else. If .agent/ is missing, say so and stop.

## Verify
- One command: `.\check.ps1`, run in the Python environment that has the app's dependencies and pytest.
- Checks it runs: `python -m pytest tests/test_math_input.py tests/test_inference_parsing.py tests/test_inference_errors.py tests/test_inference_request.py tests/test_language_detect.py tests/test_no_localhost.py -q` (offline, no GPU; from the README "Tests" section).
- The rest of tests/ is being rebuilt and some files need a running server, so they are not part of check.ps1 (README).
- No linter config, CI or pinned requirements exist yet (README). Do not add them unless asked.

## Evidence for review
- Raw pytest output of the command above.
- Tests run offline against recorded model responses in tests/fixtures/. Never edit a fixture to make a test pass.
- No accuracy, latency or memory figures exist yet (README). Never state any.

<!-- GLOBAL-RULES:START -->
## Global rules (synced from _playbook; edit them there, not here)

1. **Scope.** Touch only files the task names. If another file seems to need a change, stop and ask.
2. **Evidence.** Never describe a file, command output, test result or line number you have not read or run in this session. Anything unverified goes under "Not verified". Final reports are raw command output: no summaries of your own work, no "Sources" sections.
3. **Secrets and private data.** Never read, print or log .env files, keys, tokens, *.db, *.db.*, *.bak*, *.sqlite, *.log, raw datasets or personal text. Ask first.
4. **Git safety.** Never push. Never use --no-verify. Never run destructive commands (reset --hard, clean, force operations, branch -D, recursive delete) without my explicit yes in this session. One commit per step, conventional message, checks pass before each commit.
5. **Tokens.** Read .agent/MEMORY.md first and trust its repo map instead of re-reading files. Use rg and line-ranged reads. Read each file at most once per session. Run the project's single check command (check.ps1) instead of assembling commands yourself.
6. **Memory.** When I paste the end-of-session prompt, follow it. Write to .agent/ERRORS.md only entries I approve.
7. **Additions.** No new dependencies, no new markdown files (except inside .agent/), no performance claims unless I ask.
8. **Windows.** PowerShell syntax, `git --no-pager`, no angle-bracket placeholders inside commands.
9. **Checks are not negotiable.** Never loosen, skip or delete a check to make it pass (noqa, skipped tests, weaker assertions, lower thresholds). Fix the root cause, or stop and ask.
10. **Comments.** Default to no code comments. Never write comments or markdown that justify a workaround; comments go stale and get trusted over the code.
11. **Two strikes.** If your second fix for the same problem fails, stop. State the assumption you were relying on, test that assumption with a command, then continue.
12. **Checks over prose.** When asked to prevent a mistake, propose a test, lint rule or hook first. Propose a new written rule only if none is possible.
<!-- GLOBAL-RULES:END -->

## Project-specific rules
- Model state so impossible combinations cannot exist (enums or Literal types, not pairs of booleans).
- On Windows use 127.0.0.1, not localhost, in local URLs (README: localhost added about 2 s per request).
- Do not change which interface the API binds to without asking (README lists binding to all interfaces as a known issue).
- Do not commit textbook text or the vector index; they are built locally and not distributed (README).
