"""The single index in the effective application in swaps.tex."""
from scan import digits
from shift import floor_alpha, state
from certificate import logarithm_bounds


def check():
    cf = list(digits(46461))
    u, v, p, q = 0, 1, 1, 0
    for a in cf[:46459]:
        u, v, p, q = p, q, a*p+u, a*q+v
    k = cf[46459]
    r, s = k*p+u, k*q+v
    P, Q = p+r, q+s
    assert u*q-p*v == 1 and cf[46459:] == [19813, 2]
    assert (u+v) % 3 == 0 and (p+q) % 3 == 1 and (P+Q) % 3 == 2
    assert (p.bit_length(), q.bit_length(), s.bit_length()) == (79379, 79378, 79393)
    print("index 46458, k and following digit", k, cf[46460])
    print("bits(p,q,s)", p.bit_length(), q.bit_length(), s.bit_length())
    l, m = 123276, 143069
    # Certify 0 < m*(1+alpha)-3*l < 3/m using p/q < alpha < r/s.
    assert 0 < m*(p+q)-3*l*q
    assert m*(m*(r+s)-3*l*s) < 3*s
    assert 3*q < 3*p < 5*q and 2*p > 3*q and 3*r < 5*s
    assert 3*40 < m and s > 40 and q > 2*m
    for j in range(1, 8):
        t = 20*floor_alpha(j)
        assert (t+1)*q < 20*j*p and 20*j*r < (t+19)*s
    print("lower return", l, m, "and floors at offsets -7 through 7 certified")
    # Exact H_m from a short separate log interval.
    low, high = logarithm_bounds(1 << 80, 3)
    w, W = logarithm_bounds(1 << 80, 5)
    counts = [0]*3
    for j in range(m):
        h = j*(2*high+w)//high
        assert h == j*(2*low+W)//low
        counts[h % 3] += 1
    assert counts == [47690, 47689, 47690]
    # From the neighbour identity J+K is 1 exactly when V < F.
    assert P*q-p*Q == 1
    total = int(p*Q < P*q)
    M = [1, total-1, 0]
    for j, count in enumerate(counts):
        M[(1-j) % 3] -= count
    M = tuple(z-M[2] for z in M)
    assert M == (2, 0, 0)
    assert state(1, M, 0, 0) == (0, 0, 1)
    print("H_m counts", counts, "M=2, witness (a,d)=(0,0)")
    assert 3**m > 36*s*2**60000
    assert s < 2**79393
    assert P-6*p-17 > 2**79392
    assert P-3302*(6*p+14)-5400 > 2**79379
    assert 1+3302*(P+p) < 2**79405
    assert 3303*3**3302 < 2**5300
    print("exponent checks passed for denominator, height and separation")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    check()
