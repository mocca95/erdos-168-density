"""Finite comparison of the old and extended sign criteria. No recurrence inference."""
from pathlib import Path
import sys
from collections import Counter
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from followup.scan import digits


def concatenate(x, y):
    # Residue and two integer coordinates of G for an ordered pair.
    s, a, b = x
    t, u, v = y
    i, j = ((u, v), (-v, u-v), (v-u, -u))[s]
    return (s+t) % 3, a+i, b+j


def combine(V, U, k, left):
    # The word for kV+U has k copies of V on the indicated side.
    result = (0, 0, 0)
    while k:
        if k % 2:
            result = concatenate(result, V)
        V = concatenate(V, V)
        k //= 2
    return concatenate(result, U) if left else concatenate(U, result)


def scan():
    cf = list(digits())
    p, q, u, v = 1, 0, 0, 1
    counts = Counter()
    assert cf[0] == 1
    V, U = (2, 1, 0), (1, 0, 0)
    mixed, in_range = [], []
    for i, (digit, k) in enumerate(zip(cf, cf[1:])):
        p, q, u, v = digit*p+u, digit*q+v, p, q
        if i:
            V, U = combine(V, U, digit, (i-1) % 2 == 0), V
        assert V[0] == (p+q) % 3
        if not i or (p+q) % 3 == 0 or k < 5:
            continue
        r, s = k*p+u, k*q+v
        T = (p+q+r+s) % 3
        counts["eligible"] += 1
        counts["T=" + str(T)] += 1
        if T == 1:
            t, J, imag = combine(V, U, k+1, i % 2 == 0)
            assert t == 1 and imag == 0 and J % 3 == (q+s) % 3
            mixed.append(J)
            if -154 <= J <= 99:
                in_range.append(i)
        if T != 2:
            continue
        previous = (u+v) % 3
        if (p+q) % 3 == 1 or previous == 1 or (previous == 2 and digit >= 2):
            counts["part 2 original"] += 1
        else:
            assert (p+q) % 3 == 2
            counts["part 2 added"] += 1
            if counts["part 2 added"] <= 4:
                print("additional pattern at", i, "z_U", previous, "a_i", digit, "k", k)
    print("indices 1 through", len(cf)-2)
    for label, n in sorted(counts.items()):
        print(label, n)
    print("mixed J extrema", min(mixed), max(mixed))
    print("mixed patterns within [-154,99]", len(in_range))
    print("indices in range", *in_range)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    scan()
