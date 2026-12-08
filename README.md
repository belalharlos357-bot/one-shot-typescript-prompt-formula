# One-Shot TypeScript Prompt Formula — Sprint Handoff Contract

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/belalharlos357-bot/one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/belalharlos357-bot/one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Competition: https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351

A reusable prompt formula (under 1000 characters) a developer pastes to an AI
coding agent to get a clean, working TypeScript app in one shot. V2 restructures
the formula as a sprint handoff contract: acceptance tests first, zero type
escapes, explicit errors, no shortcuts, ambiguity handled with `[ASSUMED]`
defaults instead of stalling, and a proof pack ending in a cold-start check —
SHIPPED = a stranger can cold-start it.

## Run

```bash
python3 main.py
```

Writes the formula to `/output/entry.txt` (override with `ENTRY_PATH`).
See `VERIFICATION.md` for character count, hashes, and checks.
