# Verification — One-Shot TypeScript Prompt Formula V2

Competition: u-gabrieldo-one-shot-typescript-prompt-formula-7166b351 ($2, pays 10).
R1 baseline: V1 ranked 717/2,612 (568,574). V2 follows the gap analysis at
`~/workspace/makefun/ts-r1-gap-analysis-20261208.md`: sprint-handoff contract
structure (contract head, acceptance tests first, zero escape + zero shortcuts,
ambiguity defaults with `[ASSUMED]` tags, proof pack with cold-start, variant axis).

## Authorship

Written by hand in this session with write/edit in
`~/workspace/makefun/ts-prompt-formula-v2-src/` (main.py: two real writes — an
initial write with the first four formula lines, then an edit adding the
remaining lines and the writer logic). The V1 source directory was not read.
CCode was NOT used for V2 (its web app was blocked by Turnstile in V1's record);
no claim of CCode use is made.

## Final entry text (990 chars incl. trailing newline; 989 without)

```
ROLE: staff TS engineer, sprint handoff not demo. Build [APP:__] for [USER:__]; [STACK:__] [DATA:__] [AUTH:__].
1 ACCEPTANCE FIRST: each user flow = 1 runnable acceptance test (e2e/smoke), red→green first; nothing ships untested.
2 ZERO ESCAPE: strict tsconfig (+noUncheckedIndexedAccess); ban any/as/@ts-ignore/@ts-expect-error/!. Discriminated unions for state; validate external input at boundaries (zod/valibot).
3 ERRORS: no silent catch, no thrown strings; typed Result<T,E> or typed errors at one boundary; test failure paths.
4 ZERO SHORTCUTS: no mock data in prod, no TODO/FIXME, no unjustified deps; small pure modules.
5 AMBIGUITY: never stall—safest default, tag [ASSUMED], keep building; end with a flippable assumptions list.
6 PROOF PACK (paste raw output): tsc --noEmit, lint, tests, build green; cold-start: clone→install→run in ≤3 README steps, show boot; diff self-review vs spec; list files. SHIPPED = a stranger can cold-start it.
Variants: swap STACK/DATA/AUTH slots.
```

## Checks (all run locally, 2026-12-08)

1. **Character count**: entry.txt = 990 characters including the trailing
   newline (989 without), 1000 UTF-8 bytes, decodes as UTF-8, not blank.
   Within the 1–1000 limit and the 960–990 target.
2. **Two-run byte identity**: two runs to separate paths, `diff` clean.
   - main.py SHA256: `d245e86251c17d11e264c099f2ae4b4d58b4e3d3be553ea3c8f2fad45d8c0ccb`
   - entry.txt SHA256 (both runs): `24b6c83207a43807a508f32dc1d84df947034a620467404027bfbf07fde38b3e`
3. **Scoring-environment simulation**: read-only copy of main.py, cwd `/`,
   single CPU (`taskset -c 0`): exit 0, entry.txt produced, same SHA256,
   0.064s wall. Default path run (no ENTRY_PATH) also wrote `/output/entry.txt`
   with exit 0. Output never targets the script directory.
4. **Adversarial self-check** (local judgment only — this does NOT equal the
   blind pairwise judging; it is a gate, not a rank estimate):
   - Weak contrast (slogan only): "Write clean bug-free TypeScript, use best
     practices and test it well." — loses on every official element.
   - Mid contrast (constraints, no proof loop): strict types, no `any`,
     explicit errors, tests requested, but no required green gates, no shown
     output, no cold-start — loses on proof and on all three new points.
   - Strong contrast (written fresh for this check, V1-level complete
     checklist): senior-engineer role, strict mode, no `any`/assertions,
     explicit errors, unit+integration tests, tsc/lint/test/build shown green,
     zod validation, assumptions documented, "ask if requirements are unclear."
   - Pairwise vs the strong contrast on official elements + the three new
     points: role — tie; engineering constraints — V2 more specific (named
     tsconfig flag, full escape list, discriminated unions, Result typing,
     no mock/TODO/unjustified deps); acceptance-first — V2 only (runnable
     acceptance test per flow, red→green); ambiguity — V2 wins (safest default
     + `[ASSUMED]` + flippable list vs "ask", which stalls a sprint);
     proof — V2 wins (same four gates plus cold-start in ≤3 README steps and
     diff self-review); adaptability — tie (slots both sides). V2 beats the
     strong contrast; gate passed on local criteria.
5. **Fact check**: every technical term is real TypeScript practice —
   `strict` and `noUncheckedIndexedAccess` are tsconfig flags; `any`, `as`,
   `@ts-ignore`, `@ts-expect-error`, non-null `!` are the standard escape
   hatches; discriminated unions, boundary validation with zod/valibot,
   `Result<T,E>`, `tsc --noEmit`, e2e/smoke tests, and red→green TDD are all
   established practice. No invented APIs or commands; the text makes no
   "guaranteed zero bugs" claim.

## Rank estimate (honest)

Pays 10 of ~2,612. V2 is a structural upgrade on the three gaps the R1
analysis identified, but the top of this field is unobserved and pairwise
blind judging is noisy: estimated chance of a paid place roughly 2–5%,
most likely outcome $0. Value is R2 calibration (2026-12-09 00:05 CST) plus a
final-round ticket. Submission still requires LI's confirmation; nothing has
been submitted, pushed, or registered by this build.
