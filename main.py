#!/usr/bin/env python3
"""Sum of squares of the even integers in the single input file.

Reads the one file in the input directory (default /input, override with
MAKEFUN_INPUT_DIR), parses whitespace-separated decimal integers of
arbitrary size, and writes the exact sum of squares of the even ones
(0 and negative evens included, odds ignored) to the output directory
(default /output, override with MAKEFUN_OUTPUT_DIR) under the same
stem with a .out suffix.
"""
import os
import sys

# Integers may have up to 1000 digits; lift the str<->int digit cap so
# both parsing huge evens and printing the (up to ~2000+ digit) result
# are always allowed.
sys.set_int_max_str_digits(0)

EVEN_LAST_BYTES = frozenset(b"02468")


def solve(data: bytes) -> int:
    total = 0
    # Cache squares of long even tokens only: repeated huge values then
    # cost one conversion + one multiplication total, while ordinary
    # short tokens never pay for dict lookups/hashing.
    cache: dict[bytes, int] = {}
    for tok in data.split():
        # Parity is decided by the final digit, so odd tokens (however
        # huge) are skipped without paying for a big-int conversion.
        if tok[-1] in EVEN_LAST_BYTES:
            if len(tok) > 18:
                sq = cache.get(tok)
                if sq is None:
                    x = int(tok)
                    sq = x * x
                    cache[tok] = sq
                total += sq
            else:
                x = int(tok)
                total += x * x
    return total


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(os.listdir(in_dir))
    if not names:
        return
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    result = solve(data)
    stem = name[:-3] if name.endswith(".in") else os.path.splitext(name)[0]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write(str(result) + "\n")


if __name__ == "__main__":
    main()
