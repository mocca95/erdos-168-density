"""Finite witness check for both strong natural boundaries, integers only."""
from functools import lru_cache
from itertools import product

# A pair (a,b) denotes a + b*w with w a primitive cube root of unity.
ZERO = (0, 0)
def E(k):
    return ((1, 0), (0, 1), (-1, -1))[k % 3]

def add(u, v):
    return u[0]+v[0], u[1]+v[1]

def sub(u, v):
    return u[0]-v[0], u[1]-v[1]

def shift(u):
    return -u[1], u[0]-u[1]  # w * u

def div(u):
    a, b = 2*u[0]-u[1], u[0]+u[1]
    assert a % 3 == b % 3 == 0
    return a//3, b//3  # u / (1-w)

def alpha(k):
    """floor(k*log_2(3)), signed integer k."""
    if k < 0:
        return -alpha(-k)-1
    return (3**k).bit_length()-1

def beta(k):
    """floor(k/log_2(3)), signed integer k."""
    if k < 0:
        return -beta(-k)-1
    j, v = 0, 1
    while 3*v <= 1 << k:
        v *= 3
        j += 1
    return j

@lru_cache(None)
def base(a, b):
    """Normalized colour sum after (a,b) by direct enumeration."""
    v = ZERO
    for j in range(b + beta(a) + 1):
        for i in range(a + 1 + alpha(b-j)):
            v = add(v, E(i-j-a+b))
    return v

def corr(L, t):
    """The correction in normalized colours, t = b-a modulo 3."""
    d = tuple(L[j]-L[j+1] for j in range(3))
    if d[0] == 2:
        return E(L[0]-1+t)
    if d == (1, 2, 2):
        return E(L[0]+t)
    return ZERO

def gain(v, new, old):
    after = sub(v, new)
    before = sub(sub(v, E(0)), old)
    d2 = int(old == E(2)) - int(new == E(2))
    h = min(*after, 0) - min(*before, 0) + d2
    assert h in (0, 1)
    return h

def horizontal(S, k, side, b):
    # Cutoff column at offset -k from n, k >= 1. Subtract the last k steps.
    assert k >= 1
    V = sub(S, E(0 if side > 0 else 1))
    for j in range(1, k):
        V = sub(V, E(j+beta(j)+1))
    a = sum(V) % 3
    for j in range(1, a+1):
        V = sub(V, E(b+1-j))
    v = add(base(0, b), div(V))
    # Since the column is large, every one of the first four lengths
    # can be reduced by the column index. Its residue cancels in corr.
    L = [1+alpha(b-j) for j in range(4)]
    new = corr(L, b)
    if b < 4:
        L[b] -= 1
    return gain(v, new, corr(L, b))

def vertical(S, k, side, a):
    # Cutoff row at offset k from n, 0 <= k <= 3.
    V = S
    for j in range(1, k+1):
        V = add(V, E(j+alpha(j)))
    b = sum(V) % 3
    T = ZERO
    for j in range(1, b+1):
        T = add(T, E(j-a))
    v = add(base(a, 0), div(sub(T, shift(V))))
    L = [a+1-sum(S)+alpha(k-j)-int(k == j and side < 0)
         for j in range(4)]
    g = corr(L, b-a)
    return gain(v, g, g)

def states():
    out = {ZERO}
    for r, e, f in product((1, 2), (0, 1), (0, 1)):
        m = 2*r//3
        counts = e, m+f-e, r-m-f
        out.add((counts[0]-counts[2], counts[1]-counts[2]))
    assert len(out) == 9
    return {add(s, t) for s in out for t in out}

def witness(S, fn, offsets):
    for k in offsets:
        first = None
        for j in range(43):
            u, v = fn(S, k, +1, j), fn(S, k, -1, j)
            if u != v and first is None:
                first = j
            if u == v and first is not None:
                return k, first, j
    raise AssertionError((S, fn.__name__))

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    pool = states()
    assert len(pool) == 27
    print("S | horizontal k, mismatch b, later match b | vertical k, mismatch a, later match a")
    for S in sorted(pool):
        conjugate = (S[0]-S[1], -S[1])
        print(S, witness(conjugate, horizontal, (1,)), witness(S, vertical, (3, 1)))
