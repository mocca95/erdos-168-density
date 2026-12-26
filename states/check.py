"""Finite tests for Signed relations. All comparisons use integers."""
from collections import defaultdict
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from certificate import increment_stream
from strips.crosscheck import walks

# First 170 decimal places as reported by David Balsa, submission RXF6D0.
BALSA = int("80096575500655898909042032638808241322472498911028458781919045603644708044249630021895087751711467131844149435653902330834474374355158455711455465043499920520141248129618")


def below(p, q):
    return int(p[0] < q[0] and p[1] < q[1])


def rectangle():
    A = 600
    B = max(j for j in range(A) if 3**j < (1 << A))
    p, q = walks(A)
    U, V = defaultdict(int), defaultdict(int)
    for a in range(A+1):
        U[p[a]] += 1 << (A-a)
    for b in range(4, B+1):
        V[q[b]] += 3**(B-b)
    denominator = (1 << A)*3**(B+1)
    bulk = sum(u*v for x, u in U.items() for y, v in V.items() if below(x, y))
    direct = sum(3**(B-b) << (A-a) for a in range(A+1)
                 for b in range(4, B+1) if below(p[a], q[b]))
    assert bulk == direct
    # Compare against a sorted prefix. It covers the four bottom rows.
    cutoff = 27 << A
    points = sorted((3**b << a, a, b) for b in range(B+5)
                    for a in range(A+6) if 3**b << a <= cutoff)
    edge = count = 0
    for a, b, h in increment_stream((a, b) for _, a, b in points):
        if b >= 4:
            assert h == below(p[a], q[b])
        elif a <= A:
            edge += h*3**(B-b) << (A-a)
        if 3**b << a <= 1 << A:
            count += 1
    assert count == 114057
    upper = denominator - bulk - edge
    # Omitted weight in H/3 is <= 2^(-A-1)+3^(-B-1).
    lower = upper - (denominator >> (A+1)) - (1 << A) - 1
    assert lower * 10**170 // denominator == upper * 10**170 // denominator == BALSA
    print("rectangle", A+1, B+1, "interior states", len(U), len(V))
    print("sorted prefix comparisons through 27*2^600", len(points), "through 2^600", count)
    print("rho first 170 decimals agree with RXF6D0", BALSA)


def triangular():
    # Test the abstract branch matrices in a box of Lambda, without
    # assuming that every test state occurs for the specific rotation.
    points = [(a, b) for a in range(-18, 19) for b in range(-18, 19)
              if (a+b) % 3 == 0]
    for name in ("rows", "columns", "horizontal", "vertical"):
        order = sorted(points, key=lambda x: (-sum(x), x[0]),
                       reverse=name in ("columns", "vertical"))
        nz = 0
        for i, (a, b) in enumerate(order):
            for j, v in enumerate(order):
                if name == "rows":
                    t = below((a-2, b-1), v)-below((a+1, b+2), v)
                elif name == "columns":
                    t = below(v, (a+2, b+1))-below(v, (a-1, b+1))
                elif name == "horizontal":
                    t = (v == (a, b))-(v == (a+3, b+3))
                else:
                    t = (v == (a, b))-(v == (a-3, b))
                assert i > j or t == int(i == j)
                nz += t != 0
        print("unit triangular", name, "size", len(order), "nonzero", nz)


def returns():
    # Exact signs for n*theta-l=(n+m*log_2(3)*(-1))/(3*log_2(3)).
    p, q = walks(3000)
    signs = [set(), set()]
    hits = 0
    for n in range(10, 2901):
        for m in range((-n) % 3, 1900, 3):
            # n+m is a multiple of 3; keep very small phase errors only.
            z = (3**m).bit_length()
            if z > n+1:
                break
            if z < n or abs((1 << n)-3**m)*16 >= 3**m:
                continue
            plus = int((1 << n) > 3**m)
            u, v = p[n]
            assert p[n-1] == ((u-2, v-1) if plus else (u+1, v+2))
            assert q[m+3] == ((v, u+3) if plus else (v+3, u+3))
            hits += 1
            signs[plus].add(p[n])
    assert len(signs[0] & signs[1]) > 0
    print("finite paired phase checks", hits, "states on both sides", len(signs[0] & signs[1]))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    rectangle()
    triangular()
    returns()
