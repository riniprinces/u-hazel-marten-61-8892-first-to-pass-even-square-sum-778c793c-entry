"""First-to-Pass Even-Square Sum.

Reads one line of space-separated integers and writes the sum of the
squares of the even ones as a single decimal line.  Odd integers,
negative odds included, contribute nothing; zero contributes zero;
negative evens square to a positive value.

Grader contract (program/v1): the test line lives in the only
``*.in`` file under ``/input`` and the answer goes to the same-named
``*.out`` file under ``/output``.  Standard input is closed there, so
the file route is primary; stdin/stdout is only a local fallback.

Exactness and speed, for up to 500,000 integers of up to 1,000 digits:
  * parity comes from the last digit byte, so odd tokens are skipped
    without ever building a big integer from them;
  * even tokens go through ``int()`` and exact multiplication, never
    floating point, so 1,000-digit values stay exact;
  * each distinct even token's square is cached by its raw bytes,
    turning repeated values into a dict lookup plus an addition.
"""

import os
import sys

# Last-digit bytes that make a decimal integer even: 0, 2, 4, 6, 8.
EVEN_ENDINGS = frozenset(b"02468")


def sum_even_squares(payload):
    """Exact sum of squares of the even integers in ``payload``."""
    total = 0
    cache = {}
    lookup = cache.get
    for word in payload.split():
        if word[-1] not in EVEN_ENDINGS:
            continue
        cached = lookup(word)
        if cached is None:
            number = int(word)
            cached = number * number
            cache[word] = cached
        total += cached
    return total


def graded_file():
    """Name of the single test file in /input, or None outside grading."""
    try:
        names = os.listdir("/input")
    except OSError:
        return None
    tests = [name for name in names if name.endswith(".in")]
    return sorted(tests)[0] if tests else None


def main():
    test_name = graded_file()
    if test_name is None:
        # Local use only: one line in, one line out.
        answer = sum_even_squares(sys.stdin.buffer.read())
        sys.stdout.write(str(answer) + "\n")
        return 0
    with open(os.path.join("/input", test_name), "rb") as source:
        payload = source.read()
    answer = sum_even_squares(payload)
    os.makedirs("/output", exist_ok=True)
    answer_name = test_name[:-len(".in")] + ".out"
    with open(os.path.join("/output", answer_name), "wb") as sink:
        sink.write(str(answer).encode("ascii"))
        sink.write(b"\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
