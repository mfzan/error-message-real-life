#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

One sentence, in the voice of a payment-system error log, for make.fun's
bounty "u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b":
the funniest error message for an everyday human problem, complete
with a realistic error code.

The joke personifies the salary as a guest. The rent is the one bill
everyone recognises, so the error code stays deadpan (ERR_WALLET_EMPTY,
a plausible hex code), the decline reads like a real payment failure,
and the punchline is the salary doing the most human thing possible:
arriving, seeing the rent, and walking out without a word. Problem,
code and punchline all pull the same way, in 17 words.

The program writes that one sentence to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when the grader sets it), and nothing
else. The run is deterministic: the same bytes every time.
"""

import os
import sys

# The message, exactly as the judge will see it: one sentence, no
# second sentence, no hashtag, no stage direction.
ENTRY = (
    "ERR_WALLET_EMPTY (0x2A): Payment declined \u2014 your salary "
    "arrived, looked at the rent, and left without saying goodbye."
)

MAX_WORDS = 25


def fail(message):
    """Print a failure to stderr and return a non-zero exit code."""
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    line = ENTRY

    if not line.strip():
        return fail("entry is blank")
    # The bounty caps the message at 25 words; enforce it here so a
    # future edit to ENTRY can never silently break that rule.
    if len(line.split()) > MAX_WORDS:
        return fail(
            "entry is %d words, over the %d limit"
            % (len(line.split()), MAX_WORDS)
        )
    if "\n" in line or "\r" in line:
        return fail("entry must be a single line")
    # One sentence only: exactly one sentence-ending full stop, at the
    # end -- a stray abbreviation or second sentence fails loudly.
    if line.count(".") != 1 or not line.endswith("."):
        return fail("entry must be exactly one sentence")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    # The grader collects /output as another user (uid 65534), so the
    # file has to be world-readable no matter what the umask is.
    # NOTE: chmod the file only -- never the /output directory itself,
    # which is root-owned and cannot be chmodded by this process.
    os.chmod(path, 0o644)
    # Read the file back and compare it byte for byte: a silent
    # partial write must fail loudly here, not ship a truncated line.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != line + "\n":
        return fail("entry.txt on disk does not match the entry")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
