"""Finite continued-fraction patterns. No inference of recurrence."""
import sys
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from certificate import continued_fraction, logarithm_bounds


def digits(count=46460):
    scale = 1 << 160000
    u, U = logarithm_bounds(scale, 3)
    w, W = logarithm_bounds(scale, 5)
    upper = continued_fraction(u+W, u)
    lower = continued_fraction(U+w, U)
    for _ in range(count):
        a = next(lower)
        assert a == next(upper)
        yield a


def scan():
    counts = Counter()
    z, previous = 1, 1
    cf = list(digits())
    for i, (digit, k) in enumerate(zip(cf, cf[1:])):
        z, previous = (digit*z+previous) % 3, z
        if not i or not z or k < 5:
            continue
        T = ((k+1)*z+previous) % 3
        counts["eligible"] += 1
        if T == 0:
            counts["part 1"] += 1
            if k == 5 and not previous:
                counts["example"] += 1
        elif T == 2 and (z == 1 or previous == 1 or (previous == 2 and digit >= 2)):
            counts["part 2"] += 1
        else:
            counts["outside"] += 1
        if k >= 1000:
            print("index", i, "z_U", previous, "z_V", z, "T", T, "a_i", digit, "k", k)
    print("indices 1 through", len(cf)-2)
    for label, n in sorted(counts.items()):
        print(label, n)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    scan()
