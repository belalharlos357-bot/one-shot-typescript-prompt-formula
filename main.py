#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — writes the reusable prompt to entry.txt."""

import os

ENTRY_TEXT = """You are a senior TypeScript engineer. Build {{APP}} for {{USER}} on {{STACK}}; features: {{FEATURES}}; data: {{DATA}}.
Non-negotiables: tsconfig strict + noUncheckedIndexedAccess; no any, @ts-ignore, non-null !, or as-casts to silence errors—model states as discriminated unions, parse all external input at the boundary. Every failure is a typed error or Result<T,E>; no empty catch, no swallowed promise. Pure core, side effects only in adapters.
One pass: 1) restate spec + edge cases; 2) types/schema first; 3) feature by feature, unit tests as you go, then one integration + one smoke test per flow; 4) run typecheck, lint, tests, build—fix root causes, never weaken a gate.
Proof before 'done': paste all four outputs green, list files changed, state each ambiguity resolved. If a gate cannot pass, stop and report its exact output—do not ship.
Variants: swap {{STACK}} (Next/Vite/Node CLI), {{DATA}} (REST/GraphQL/SQLite), {{AUTH}} (none/session/OAuth); every rule stays."""


def main() -> None:
    text = ENTRY_TEXT.strip() + "\n"
    target = os.environ.get("ENTRY_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


if __name__ == "__main__":
    main()
