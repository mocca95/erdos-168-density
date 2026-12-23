"""Finite two-digit witnesses for all sector sums in Section 3."""
from reflection import E, add, sub, conj, rot, g, div, correction


def witness(D, horizontal):
    p, q, u, v = 50508, 31867, 125743, 79335
    assert (1 << p) < 3**q and 3**v < (1 << u)
    assert u*q - p*v == 1
    assert 5000 < min(p, q, u, v)

    def alpha(i):
        return i*p//q

    B4 = (0, 0)
    for t in range(1, 5):
        B4 = add(B4, E(t+alpha(t)))
    used = {}
    Z = D
    for k in range(1, 5001):
        Z = add(Z, E(k+(k*q//p if horizontal else alpha(k))))
        if k < 4:
            continue
        if horizontal:
            num = add(sub(conj(Z), rot(B4)), g(4-sum(Z)))
            K = correction([1+alpha(4-j) for j in range(4)], 4)
        else:
            num = sub(g(sum(Z)), rot(Z))
            K = correction([1-sum(D)+alpha(k-j) for j in range(4)], sum(Z))
        x, y = sub(add(E(0), div(num)), K)
        used.setdefault(int(x <= min(y, 0)), k)
        if len(used) == 2:
            return used[0], used[1]
    raise AssertionError((D, horizontal))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run without -O.")
    print("D | row 4, offsets for 0 and 1 | column 0, offsets for 0 and 1")
    for D in [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (-1, -1), (1, 1), (0, 2), (0, -2)]:
        print(D, witness(D, True), witness(D, False))
