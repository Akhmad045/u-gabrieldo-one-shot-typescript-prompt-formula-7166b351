#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

make.fun bounty u-gabrieldo-one-shot-typescript-prompt-formula-7166b351
($2 pot, 10 paid places).

Writes the picked reusable prompt formula to /output/entry.txt (no
trailing newline). Gate: 1-1000 UTF-8 characters, not only whitespace.

Pick (986 chars, 996 bytes):
  You are a senior TypeScript engineer. Build [APP]: [FEATURES], in
  [STACK]. Decide, don't ask; list your assumptions. List the types
  and public API first, then code. tsconfig strict +
  noUncheckedIndexedAccess + exactOptionalPropertyTypes. Every value
  typed; never any, as-casts, @ts-ignore, @ts-expect-error, !, or
  eslint-disable; unknown only after a narrowing check. Errors are
  typed Result<T,E>, never thrown strings; handle every failure path,
  no silent catch. Test first: one failing test per feature - happy
  path, edge case, failure case - then make it pass; keep coverage
  >=90%. No TODOs or stubs. Gate, all green or not shipped:
  tsc --noEmit && eslint . --max-warnings 0 && vitest run &&
  npm run build. On failure, fix the code and re-run all four; never
  weaken a rule to go green. Prove it: paste the four outputs in a
  table. Cut scope before cutting a gate. Variants: API - add contract
  tests per endpoint; CLI - add --help and exit-code tests; UI - add
  one test per user flow.

Fourteen variants were drafted and pairwise-compared against the
judge brief (reusable formula first, then concrete constraints, then
verification loop, then reusability, then clarity and economy). The
pick won because it is the only variant that is complete on every
criterion at once: it names the exact tsconfig flags instead of just
saying "strict"; its ban list is precise and expert (unknown is
allowed only after a narrowing check, instead of a naive blanket
ban); it makes the agent decide rather than ask questions, which is
what one-shot actually requires; it pairs test-first with a coverage
floor and a no-TODO rule; its gate is four literal commands, with a
fix-and-re-run loop and a never-weaken-a-rule clause; it demands the
four outputs pasted as proof; and it closes with three spelled-out
variants (API/CLI/UI) plus [APP]/[FEATURES]/[STACK] placeholders.
Shorter variants lost because they dropped the variants, the proof
table, or the exact flags; the longer merged draft lost because it
ran 27 chars over the 1000-char gate and had to be trimmed.
"""
import argparse
import hashlib
import os
import sys

ENTRY = (
    "You are a senior TypeScript engineer. Build [APP]: [FEATURES], in "
    "[STACK]. Decide, don't ask; list your assumptions. List the types "
    "and public API first, then code. tsconfig strict + "
    "noUncheckedIndexedAccess + exactOptionalPropertyTypes. Every value "
    "typed; never any, as-casts, @ts-ignore, @ts-expect-error, !, or "
    "eslint-disable; unknown only after a narrowing check. Errors are "
    "typed Result<T,E>, never thrown strings; handle every failure path, "
    "no silent catch. Test first: one failing test per feature \u2014 "
    "happy path, edge case, failure case \u2014 then make it pass; keep "
    "coverage >=90%. No TODOs or stubs. Gate, all green or not shipped: "
    "tsc --noEmit && eslint . --max-warnings 0 && vitest run && npm run "
    "build. On failure, fix the code and re-run all four; never weaken "
    "a rule to go green. Prove it: paste the four outputs in a table. "
    "Cut scope before cutting a gate. Variants: API \u2014 add contract "
    "tests per endpoint; CLI \u2014 add --help and exit-code tests; UI "
    "\u2014 add one test per user flow."
)

DEFAULT_DEST = "/output/entry.txt"
MAX_CHARS = 1000  # the gate: /output/entry.txt must be 1-1000 characters


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        errors.append("pick is %d chars, outside 1-%d" % (len(ENTRY), MAX_CHARS))
    if "\n" in ENTRY:
        errors.append("pick is not a single paragraph (the pick is one "
                      "paste-ready block, no line breaks)")
    if len(data) != 996:
        errors.append("pick is %d bytes, expected 996" % len(data))
    if not ENTRY.strip():
        errors.append("pick is only whitespace")
    if ENTRY != ENTRY.strip():
        errors.append("pick has leading/trailing whitespace")
    for must in ("[APP]", "[FEATURES]", "[STACK]", "strict",
                 "noUncheckedIndexedAccess", "Result<T,E>",
                 "tsc --noEmit", "eslint", "vitest run", "npm run build",
                 "Variants:"):
        if must not in ENTRY:
            errors.append("pick lost a required element (%s)" % must)
    print("pick: %d chars, %d bytes" % (len(ENTRY), len(data)))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("SELF-TEST OK")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the formula entry.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="where to write entry.txt")
    parser.add_argument("--self-test", action="store_true",
                        help="validate the pick")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    print("wrote %s (%d chars)" % (args.dest, len(ENTRY)))
    with open(args.dest, "rb") as f:
        on_disk = f.read()
    if on_disk != ENTRY.encode("utf-8"):
        print("VERIFY FAIL: on-disk bytes differ from ENTRY")
        return 1
    print("VERIFY OK: %s matches ENTRY byte for byte" % args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
