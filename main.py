"""Sum of the squares of the even integers on one line.

Reads the only file in /input (or argv[1], or $MAKEFUN_INPUT_DIR) and
writes the answer to /output/<id>.out (or argv[2] / $MAKEFUN_OUTPUT_DIR).
The line holds 1 to 500,000 space-separated integers of up to 1,000
digits each, negatives included; the answer is the exact sum of the
squares of the even ones, or 0 when there are none.

Craft notes
-----------
Parity is read from each token's last byte, never from a converted
value: ASCII digit bytes '0'..'9' are 48..57, so the last byte is odd
exactly when the last digit is odd, and an integer is even exactly
when its last digit is.  That holds for negatives and zero too, and
it means odd integers -- including 1,000-digit ones -- are skipped
without ever being parsed.  Only even tokens go through int(), whose
exact arbitrary-precision arithmetic squares and sums them; no float
or fixed-width step ever touches a value, so results stay exact far
past 2**53 and 2**64.

Splitting the raw bytes on whitespace (bytes.split) is a single
C-level pass and also tolerates a missing final newline or stray
extra whitespace, though the graded layout is exactly one line of
single-space-separated integers ending in LF.  A square cache for
repeated values was measured and dropped: hashing every token costs
more than int() plus a square at these sizes, on the repeats shape
included.  The answer has at most about 2,006 digits, inside
Python's default 4,300-digit int<->str limit; the limit is raised
anyway so a longer-than-promised input still converts instead of
raising.  Standard library only, no network, deterministic: the same
input bytes always produce the same output bytes.
"""

import os
import sys


def solve(data):
    """Exact sum of squares of the even integers in `data` (bytes)."""
    total = 0
    for token in data.split():
        if not token[-1] & 1:  # last digit even -> integer even
            value = int(token)
            total += value * value
    return total


def main():
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(100000)
    in_dir = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    )
    out_dir = (
        sys.argv[2]
        if len(sys.argv) > 2
        else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as handle:
        data = handle.read()
    out = str(solve(data)).encode() + b"\n"
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "wb") as handle:
        handle.write(out)


if __name__ == "__main__":
    main()
