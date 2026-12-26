"""Finite tests in 'Two families of inversions'. Python 3, integers only."""
P, Q = 50508, 31867
R, S = 125743, 79335
D = (-1, 0, 1, 0)
E = (-1, 1, 0, 0)
N = 52


def correction(word, colour):
    if word[0] == 2:
        return colour
    if word == (1, 2, 2):
        return (colour + 1) % 3
    return 3


def prefix(i):
    counts = [0] * 3
    for j in range(1, i + 1):
        counts[(j+j*P//Q) % 3] += 1
    return counts[0]-counts[1], counts[2]-counts[1]


def small():
    possible = set()
    for a in range(N):
        i = a*Q//P
        x, y = prefix(i)
        for J in range(-100, 101):
            d3 = 2*J+2*y-x-2 + D[(J-a) % 3]-D[(1-a-i) % 3]
            if d3 == -3:
                possible.update((-J, 1-J))
    assert possible == set(range(-1, 5))
    for K, (a, b) in enumerate(((0, 11), (0, 4), (0, 4), (0, 6), (0, 35), (2, 129)), -1):
        i = a*Q//P
        x, y = prefix(i)
        u, v = prefix(b)
        s, t = (b-1+K-a) % 3, (-a-i) % 3
        word = tuple((b-j)*P//Q-(b-j-1)*P//Q for j in range(3))
        g = correction(word, (b+b*P//Q) % 3)
        d3 = 1-K-x-y+2*v-u + D[s]-D[t]-3*D[g]
        e3 = -1-2*K+y-2*x+v-2*u + E[s]-E[t]-3*E[g]
        assert d3 > 0 and not d3 % 3 and e3 == 0
    print("small columns: K =", sorted(possible), "six witnesses")


def centre():
    expected = [
        (0, None, -6, 2, 1, 1, 1),
        (1, None, -9, -3, -3, 0, 1),
        (0, 0, -4, 1, -1, 1, 1),
        (0, 1, -2, 0, 0, 3, 0),
        (1, 0, -1, -1, -2, 2, 0),
        (1, 1, -11, -2, -4, 0, 0),
    ]
    for eta, h, j, H0, V0, g0, result in expected:
        # (x,y) are R_(j0+j) minus K omega. Start at offset -1.
        x, y = 0, 1-2*eta
        for i in range(-1, j, -1):
            w = (2+i+i*P//Q) % 3
            x -= (w == 0)-(w == 1)
            y -= (w == 2)-(w == 1)
        H, V = y-2*x, 2*y-x
        word = tuple((j-i)*P//Q-(j-i-1)*P//Q for i in range(3))
        g = correction(word, (2+j+j*P//Q) % 3)
        assert (H, V, g) == (H0, V0, g0)
        if h is None:
            t = (H-2*eta) % 3
            d3 = 2*eta+V+D[t]-D[0]-3*D[g]
            e3 = H-2*eta+E[t]-E[0]-3*E[g]
            assert d3 == 3*result and e3 == 0
        else:
            for u in ((2,) if h == 0 else range(3)):
                t = (u-1+H-eta) % 3
                d3 = 3-3*h+eta+V-3*D[g]+D[t]-D[(u-1) % 3]
                e3 = 3-3*h-eta+H-3*E[g]+E[t]-E[(u-1) % 3]
                assert d3 == 3*result and e3 == 0
        print("eta", eta, "h", h, "offset", j, "H,V,g", H, V, g, "result", result, 0)


def vertical():
    table = [[] for _ in range(3)]
    for b in range(2, N+1):
        if b == 3:
            continue
        x, y = prefix(b)
        lengths = [1+(b-k)*P//Q-(k == b) for k in range(4)]
        word = tuple(lengths[k]-lengths[k+1] for k in range(3))
        g = correction(word, (b+lengths[0]-1) % 3)
        for z in range(3):
            d3 = 2*y-x+1 + D[(b-z) % 3]-D[(1-z) % 3]-3*D[g]
            e3 = y-2*x-1 + E[(b-z) % 3]-E[(1-z) % 3]-3*E[g]
            assert d3 % 3 == e3 % 3 == 0
            table[z].append((b, d3//3, e3//3))
    return table


def horizontal(z, L, mask):
    yield 0, z, 0, 0
    dd = ee = 0
    for i in range(1, N+1):
        zz = (z-i) % 3
        k = (1-L+i+mask[i]) % 3
        j = (1-zz) % 3
        t = mask[i]-mask[i-1]
        d = D[(j-1) % 3]-D[j]-D[(k-1-t) % 3]+D[k]+t*(2, -1, -1)[k]
        e = E[(j-1) % 3]-E[j]-E[(k-1-t) % 3]+E[k]+t*(1, -2, 1)[k]
        assert d % 3 == e % 3 == 0 and max(abs(d), abs(e)) <= 3
        dd -= d//3
        ee -= e//3
        yield i, zz, dd, ee


def local():
    count = [0, 0]
    table = vertical()
    for z in range(3):
        for L in range(3):
            for r in sorted(n*Q % P for n in range(N+1)):
                mask = [(n*Q-r+P-1)//P for n in range(N+1)]
                hist = list(horizontal(z, L, mask))
                for m in range(2*N+5):
                    for i, zz, dd, ee in hist:
                        d, e = -1+dd, m+ee
                        if i and ((d == -1 and e >= 0) or (d <= -1 and e-d == 1)
                                  or (zz == 2 and d == e and d <= -1)):
                            count[0] += 1
                            break
                        if any(d+t == 0 and e+v >= 1 and 27*2**i > 20*3**b
                               for b, t, v in table[zz]):
                            count[1] += 1
                            break
                    else:
                        raise AssertionError((z, L, r, m))
    print("local test: earlier negative or dominating positive", *count)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    assert (1 << P) < 3**Q and (1 << R) > 3**S and Q*R-P*S == 1
    centre()
    small()
    local()
