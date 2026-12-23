"""Small reflected pairs in the actual rotation. Independent illustrative search."""
from fractions import Fraction


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    p, q, u, v = 50508, 31867, 125743, 79335
    assert u*q-p*v == 1 and (1 << p) < 3**q and (1 << u) > 3**v
    # q/p and v/u bracket beta. No floor for 1 <= a < p can change.
    w = [(0, 0)]
    for a in range(1, p):
        x, y = w[-1]
        j = (a+a*q//p) % 3
        w.append((x+(j == 0)-(j == 2), y+(j == 1)-(j == 2)))
    for n0 in (14,20):
        test(w,n0)


def test(w,n0):
    p = len(w)
    def candidates(t):
        dx, dy = t
        return [a for a in range(5, p-n0+1) if w[a] == t and all(
            w[a+j] == (w[j][0]+dx, w[j][1]+dy) for j in range(1, n0))]
    print("search through", p-1, "with", n0, "future columns")
    base = candidates((0, 0))
    for sign in (-1, 1):
        moved = candidates((2*sign, sign))
        best = 0
        print("sign",sign, "candidate counts",len(base),len(moved))
        print("past length, zero state, shifted state, ratio to later index")
        for m in moved:
            for n in base:
                if n <= best+5 or n >= m:
                    continue
                # Exact slice equality avoids any hashing assumption.
                if w[n-best-1:n] != w[m-best-1:m]:
                    continue
                L = best+1
                while n-L > 5 and w[n-L-1] == w[m-L-1]:
                    L += 1
                assert w[n-L:n] == w[m-L:m]
                best = L
                print(L,n,m,Fraction(L,m))
        if not best:
            print('no such pair in this search')


if __name__ == "__main__":
    main()
