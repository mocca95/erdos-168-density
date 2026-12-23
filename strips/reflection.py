"""Both digits along every positive zero return. All arithmetic is integral."""
def E(n):
    return ((1, 0), (0, 1), (-1, -1))[n % 3]

def g(n):
    return ((0, 0), (0, 1), (-1, 0))[n % 3]

def add(z, w):
    return (z[0] + w[0], z[1] + w[1])

def sub(z, w):
    return (z[0] - w[0], z[1] - w[1])

def conj(z):
    return (z[0] - z[1], -z[1])

def rot(z):
    return (-z[1], z[0] - z[1])

def div(z):
    u, v = 2*z[0] - z[1], z[0] + z[1]
    assert u % 3 == v % 3 == 0
    return (u//3, v//3)

def correction(L, shift):
    d = tuple(L[i] - L[i+1] for i in range(3))
    assert set(d) <= {1, 2}
    if d[0] == 2:
        return E(L[0] - 1 + shift)
    if d == (1, 2, 2):
        return E(L[0] + shift)
    return (0, 0)

def witness(horizontal, c, P, Q, k, radius):
    # The phase t is at the left endpoint {k P/Q} of a half-open cell.
    r = (k*P) % Q
    if horizontal:
        K = correction([(r - i*P)//Q + 1 for i in range(4)], c)

    def gain(j, Z):
        if horizontal:
            num = add(sub(conj(Z), rot(g(c))), g(c + 1 - j))
            corr = K
        else:
            num = add(sub(conj(g(c)), rot(Z)), g(j - 1 - c))
            L = [1 + (r + (j-1-i)*Q)//P for i in range(4)]
            corr = correction(L, j - 1 - c)
        u, v = sub(add(E(0), div(num)), corr)
        return int(u <= min(0, v))

    def step(i):
        return E(i - c + (r + i*Q)//P)

    left = right = (-1, 0)
    first = gain(0, left)
    for j in range(1, radius+1):
        right = add(right, step(j-1))
        left = sub(left, step(-j))
        if gain(j, right) != first or gain(-j, left) != first:
            return j
    raise AssertionError((horizontal, c, k))

def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    p, q, u, v = 50508, 31867, 125743, 79335
    assert (1 << p) < 3**q and 3**v < (1 << u)
    assert u*q - p*v == 1
    for horizontal, P, Q, radius in [(True, p, q, 805), (False, q, p, 96)]:
        M = 2*radius + 12
        assert 2*M < min(p, q, u, v)
        for c in range(3):
            result = max(witness(horizontal, c, P, Q, k, radius)
                         for k in range(-M, M+1))
            print("row" if horizontal else "column", c, 2*M+1, result)

if __name__ == "__main__":
    main()
