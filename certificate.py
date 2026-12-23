"""Integer certificate. Run with Python 3, without -O."""
from itertools import combinations
from math import gcd


def logarithm_bounds(B, m):
    """Bound B * log((m+1)/(m-1)) from below and above, strictly."""
    # At iteration n, power = floor(2*B / m**(2*n+1)).
    power, n, lower = 2 * B // m, 0, 0
    while power:
        lower += power // (2*n+1)
        power //= m*m
        n += 1
    # n truncated terms lose < n. The rest is < sum m**(-2*j) < 2.
    return lower, lower + n + 2


def continued_fraction(a, b):
    while b:
        quotient, remainder = divmod(a, b)
        yield quotient
        a, b = b, remainder


# Index from zero: bit lengths of p,q, next digit, (p+q) mod 3.
ROWS = {
    46296: (79109, 79108, 10, 1),
    46304: (79120, 79119, 10, 2),
    46309: (79128, 79128, 14, 1),
    46458: (79379, 79378, 19813, 1),
}


def certify_slopes():
    scale = 1 << 160000
    u, U = logarithm_bounds(scale, 3)  # ln 2
    w, W = logarithm_bounds(scale, 5)  # ln(3/2)
    endpoints = ((U+w, U), (u+W, u))
    left, right = (continued_fraction(a, b) for a, b in endpoints)
    p, q, previous_p, previous_q = 1, 0, 0, 1
    pairs = []
    print("index bits(p) bits(q) next (p+q)%3")
    for j, (a, b) in enumerate(zip(left, right)):
        assert a == b
        if j-1 in ROWS:
            row = (p.bit_length(), q.bit_length(), a, (p+q) % 3)
            assert row == ROWS[j-1]
            assert 3*q < 3*p < 5*q and gcd(p, q) == 1
            r, s = a*p + previous_p, a*q + previous_q
            assert abs(p*s-q*r) == 1
            # Independently verify strict bracketing at both endpoints.
            for x, y in endpoints:
                assert (p*y-q*x)*(r*y-s*x) < 0
            print(j-1, *row)
            pairs.append((p, q))
            if len(pairs) == 4:
                break
        p, previous_p = a*p + previous_p, p
        q, previous_q = a*q + previous_q, q
    assert len(pairs) == 4
    for (p, q), (r, s) in combinations(pairs[:3], 2):
        assert gcd(p, r) == gcd(q, s) == 1
    print("first three rows: all six pairwise gcds are 1")


def increment_stream(points):
    """Apply the two corrections of Li, Li and Yang in the given order."""
    counts, lengths, last = [0]*3, [0]*4, 0
    for a, b in points:
        counts[(a-b) % 3] += 1
        if b < 4:
            lengths[b] += 1
        d = tuple(lengths[i]-lengths[i+1] for i in range(3))
        corrected = counts.copy()
        if d[0] == 2:
            corrected[(lengths[0]-1) % 3] -= 1
        elif d == (1, 2, 2):
            corrected[lengths[0] % 3] -= 1
        now = min(corrected)
        yield a, b, now-last
        last = now


def certify_small_denominator():
    N = 64
    A, B = 2**N, 3**N
    scale = 3*A*B
    M = 2**5 * 3**5 * 7 * 26
    weights = {(a, b): 2**a * 3**b for a in range(N+1) for b in range(N+1)
               if 2**a * 3**b <= A}
    numerator = scale
    for a, b, jump in increment_stream(sorted(weights, key=weights.get)):
        assert jump in (0, 1)
        numerator -= jump * (A*B // weights[a, b])
    error = 2*(N+1)*B + A
    rem = (M*numerator) % scale
    assert 36*scale < 100*(rem-M*error) < 100*rem < 37*scale
    print("prefix size", len(weights))
    print("M =", M, "and 0.36 < fractional part of M*rho < 0.37")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that assertions are enabled.")
    certify_small_denominator()
    certify_slopes()
