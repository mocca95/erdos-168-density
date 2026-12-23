"""Finite stress tests independent of the rotation and reflection certificates."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from certificate import increment_stream


def walks(limit):
    horizontal = [(0, 0)]
    z = 0
    for a in range(1, limit+1):
        while 3**(z+1) <= 1 << a:
            z += 1
        i = (a+z) % 3
        x, y = horizontal[-1]
        horizontal.append((x+3*(i == 0)-1, y+1-3*(i == 2)))
    vertical = [(0, 0)]
    z = [(3**b).bit_length()-1 for b in range(limit+1)]
    x = y = 0
    for b in range(1, limit+1):
        i = (b+z[b]) % 3
        x += 3*(i == 2)-1
        y += 1-3*(i == 0)
        if b < 4:
            vertical.append(None)
            continue
        d = tuple(z[b-k]-z[b-k-1] for k in range(3))
        k = i if d[0] == 2 else (1+i) % 3 if d == (1, 2, 2) else 3
        u, v = [(1, 1), (0, -1), (-1, 0), (0, 0)][k]
        vertical.append((x+3*u, y+3*v))
    return horizontal, vertical


def check(limit):
    p, q = walks(limit)
    points = []
    m = 1
    b = 0
    while m < 1 << limit:
        points.extend((m << a, a, b) for a in range(limit+1-m.bit_length()))
        b += 1
        m *= 3
    points.sort()
    compared = first = second = 0
    for a, b, h in increment_stream((a, b) for _, a, b in points):
        if b < 4:
            continue
        x, y = p[a]
        u, v = q[b]
        assert h == int(x < u and y < v)
        first += x == u
        second += y == v
        compared += 1
    print("exponent <", limit, "points", len(points), "compared", compared,
          "ties in each coordinate", first, second)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    check(1024)
