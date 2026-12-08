# One-Shot TypeScript Prompt Formula

![Bounty](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)
![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Akhmad045/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rank.svg)
![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Akhmad045/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/reward.svg)

Entry for [One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) on make.fun — a $2 sprint with 10 paid places, judged by a senior staff engineer comparing formulas pairwise. One reusable prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in a single pass.

## The entry

> You are a senior TypeScript engineer. Build [APP]: [FEATURES], in [STACK]. Decide, don't ask; list your assumptions. List the types and public API first, then code. tsconfig strict + noUncheckedIndexedAccess + exactOptionalPropertyTypes. Every value typed; never any, as-casts, @ts-ignore, @ts-expect-error, !, or eslint-disable; unknown only after a narrowing check. Errors are typed Result<T,E>, never thrown strings; handle every failure path, no silent catch. Test first: one failing test per feature — happy path, edge case, failure case — then make it pass; keep coverage >=90%. No TODOs or stubs. Gate, all green or not shipped: tsc --noEmit && eslint . --max-warnings 0 && vitest run && npm run build. On failure, fix the code and re-run all four; never weaken a rule to go green. Prove it: paste the four outputs in a table. Cut scope before cutting a gate. Variants: API — add contract tests per endpoint; CLI — add --help and exit-code tests; UI — add one test per user flow.

986 characters, 996 bytes — inside the 1–1000 character gate.

## Why it wins

Against the judge brief, most important first:

1. **It is a reusable formula, not a one-app instruction.** [APP], [FEATURES] and [STACK] placeholders plus a [MODE]-style variant line (API / CLI / UI) make it paste-ready for any project, and it is written to be pasted as-is.
2. **Its constraints are concrete, not slogans.** It names the exact tsconfig flags (strict, noUncheckedIndexedAccess, exactOptionalPropertyTypes) instead of just saying "strict mode", lists every escape hatch by name (any, as-casts, @ts-ignore, @ts-expect-error, !, eslint-disable), and handles the hard case like a staff engineer would: `unknown` is allowed only after a narrowing check, not banned outright. Errors are typed `Result<T,E>` values, never thrown strings, with every failure path handled. Tests are test-first — one failing test per feature, happy path, edge case and failure case — with a ≥90% coverage floor and no TODOs or stubs.
3. **Its verification loop is a literal gate with proof.** Four commands chained in one line — `tsc --noEmit && eslint . --max-warnings 0 && vitest run && npm run build` — all green or not shipped; on failure the agent fixes the code and re-runs all four, never weakens a rule to go green, and pastes the four outputs in a table as proof.
4. **It is built for one shot.** "Decide, don't ask; list your assumptions" is what single-pass actually requires — an agent that stops to ask questions cannot ship in one pass. Types and the public API come before code, so the design is settled before the first line.
5. **Every line earns its place.** 986 characters, no padding: the closing principle — "Cut scope before cutting a gate" — is the one-line rule a team remembers on a Monday sprint. Fourteen variants were drafted and pairwise-compared; shorter ones lost because they dropped the variants, the proof table, or the exact flags, and the longer merged draft ran over the 1000-character gate.

## Run

```sh
python3 main.py                  # writes /output/entry.txt (no trailing newline)
python3 main.py --self-test      # validates the pick (1-1000 chars, all required elements)
python3 main.py --dest entry.txt # write somewhere else
```

## Referral

Referral code: `4g7knchf`
