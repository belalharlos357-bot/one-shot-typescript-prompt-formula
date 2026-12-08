#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula V2 — writes the formula to entry.txt.

Sprint-handoff contract structure: acceptance tests first, zero escape,
ambiguity never stalls, proof pack with a cold-start check.
Scoring runs in a read-only /bot directory, so output goes to
/output/entry.txt (or $ENTRY_PATH), never next to this script.
"""
import os
import sys
import tempfile

ENTRY_LINES = [
    "ROLE: staff TS engineer, sprint handoff not demo. Build [APP:__] for [USER:__]; [STACK:__] [DATA:__] [AUTH:__].",
    "1 ACCEPTANCE FIRST: each user flow = 1 runnable acceptance test (e2e/smoke), red→green first; nothing ships untested.",
    "2 ZERO ESCAPE: strict tsconfig (+noUncheckedIndexedAccess); ban any/as/@ts-ignore/@ts-expect-error/!. Discriminated unions for state; validate external input at boundaries (zod/valibot).",
    "3 ERRORS: no silent catch, no thrown strings; typed Result<T,E> or typed errors at one boundary; test failure paths.",
    "4 ZERO SHORTCUTS: no mock data in prod, no TODO/FIXME, no unjustified deps; small pure modules.",
    "5 AMBIGUITY: never stall—safest default, tag [ASSUMED], keep building; end with a flippable assumptions list.",
    "6 PROOF PACK (paste raw output): tsc --noEmit, lint, tests, build green; cold-start: clone→install→run in ≤3 README steps, show boot; diff self-review vs spec; list files. SHIPPED = a stranger can cold-start it.",
    "Variants: swap STACK/DATA/AUTH slots.",
]

ENTRY = "\n".join(ENTRY_LINES) + "\n"


def write_entry() -> str:
    target = os.environ.get("ENTRY_PATH") or "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
        return target
    except OSError:
        fallback = os.path.join(tempfile.gettempdir(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
        return fallback


def main() -> int:
    path = write_entry()
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
