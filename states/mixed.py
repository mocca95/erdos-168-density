"""Finite mixed-sign tests. Summarize lower mechanical words by concatenation."""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from certificate import logarithm_bounds
from two import D, E, correction

ROOTS = ((1, 0), (0, 1), (-1, -1))
P = 516953297105243726377334761586514
Q = 326161216350563845551964374972875


def rotate(x, y, k):
    return ((x, y), (-y, x-y), (y-x, -x))[k % 3]


def unit(step):
    return (step, 1, ROOTS[-(step+1) % 3], (step,), (step,), {})


def join(left, right):
    p, q, (x, y), pre, suf, first = left
    r, s, (u, v), start, end, last = right
    z = p+q
    data = first.copy()
    # Interior records of the right child. Each transformed key is unique.
    for (X, Y, w, word), i in last.items():
        a, b = rotate(X, Y, -z)
        data.setdefault((x+a, y+b, (w+z) % 3, word), i+q)
    # Records at the join and at the first three steps after it.
    X, Y = x, y
    steps = suf+start
    for j in range(min(4, s)):
        if q+j >= 4:
            key = X, Y, z % 3, steps[len(suf)+j-3:len(suf)+j+1]
            data[key] = min(data.get(key, q+j), q+j)
        z += 1+start[j]
        a, b = ROOTS[-z % 3]
        X += a
        Y += b
    a, b = rotate(u, v, -p-q)
    return p+r, q+s, (x+a, y+b), (pre+start)[:4], (suf+end)[-3:], data


def power(word, n):
    assert n >= 1
    if n == 1:
        return word
    half = power(word, n//2)
    result = join(half, half)
    return join(result, word) if n % 2 else result


def build(p, q):
    # Consecutive mediants in the Stern-Brocot tree, grouped into runs.
    left, right = unit(1), unit(2)
    while True:
        a, b = left[:2]
        c, d = right[:2]
        assert b*c-a*d == 1
        m, n = c*q-d*p, b*p-a*q
        if m == n:
            assert m == 1
            candidate = join(left, right)
            assert candidate[:2] == (p, q)
            return candidate
        if n > m:
            left = join(left, power(right, (n-1)//m))
        else:
            right = join(power(left, (m-1)//n), right)


def literal(p, q):
    data = {}
    x = y = w = 0
    steps = ()
    for i in range(q):
        step = (i+1)*p//q-i*p//q
        steps = (steps+(step,))[-4:]
        if i >= 4:
            data.setdefault((x, y, w % 3, steps), i)
        w += 1+step
        a, b = ROOTS[-w % 3]
        x += a
        y += b
    return data


def record(table, key, value):
    table[key] = min(table.get(key, value), value)


def prepare():
    p, q, _, pre, _, data = build(P, Q)
    print("slope", p, q, "interior records", len(data))
    hor = [{} for _ in range(3)]
    ver = [{} for _ in range(3)]

    def parse(x, y, w, word, i):
        f = p*i//q
        assert (i+f) % 3 == w and (x+y-i) % 3 == 0
        if i == 2 or i >= 4:
            g = correction(word[2::-1], w)
            for z in range(3):
                d3 = 2*y-x+1+D[(i-z) % 3]-D[(1-z) % 3]-3*D[g]
                e3 = y-2*x-1+E[(i-z) % 3]-E[(1-z) % 3]-3*E[g]
                assert d3 % 3 == e3 % 3 == 0
                record(ver[z], (d3//3, e3//3), i)
        for a in range(f+1 if i else 0, f+word[3]+1):
            for j in range(3):
                z = (1-j+a) % 3
                d3 = 2*j+2*y-x-2 + D[(1-z) % 3]-D[(1-a-i) % 3]
                e3 = j+y+x+2 + E[(1-z) % 3]-E[(1-a-i) % 3]
                assert d3 % 3 == e3 % 3 == 0
                record(hor[j], (z, d3//3, e3//3), a)

    for (x, y, w, word), i in data.items():
        parse(x, y, w, word, i)
    x = y = w = 0
    for i in range(4):
        parse(x, y, w % 3, ((0,)*3+pre)[i:i+4], i)
        w += pre[i]+1
        a, b = ROOTS[-w % 3]
        x += a
        y += b
    return hor, ver


def frontier(table):
    # At equal first coordinates a smaller e cannot improve an earlier record.
    data = defaultdict(list)
    for (*key, e), i in sorted(table.items(), key=lambda x: x[1]):
        row = data[tuple(key)]
        if not row or row[-1][0] < e:
            row.append((e, i))
    return data


def extrema(hor, ver):
    neg, pos = {}, {}
    ver = list(map(frontier, ver))
    for j, entries in enumerate(hor):
        for (z, d, e), a in entries.items():
            for k in ((-1-d)//2, e-d-1, e-d):
                f, g = d+2*k, e+k
                if f == -1 and g >= 0 or f <= -1 and g == f+1:
                    record(neg, j+3*k, (a, 1))
                elif z == 2 and f == g and f <= -1:
                    record(neg, j+3*k, (a, 3))
        for (z, d), row in frontier(entries).items():
            for (u,), col in ver[z].items():
                if (u+d) % 2:
                    continue
                k = -(d+u)//2
                for e, a in row:
                    for t, b in col:
                        if e+k+t >= 1:
                            record(pos, j+3*k, (Q*a+P*b, a, b))
                            break
    return neg, pos


def small(J):
    # Direct signs for the four small J, using (4)-(6) of two.md.
    def walk(i):
        x = y = 0
        for t in range(1, i+1):
            a, b = ROOTS[-(t+P*t//Q) % 3]
            x += a
            y += b
        return x, y

    total = Fraction()
    for a in range(16):
        i = a*Q//P
        x, y = walk(i)
        z = (1-J+a) % 3
        d = 2*J+2*y-x-2+D[(1-z) % 3]-D[(1-a-i) % 3]
        e = J+y+x+2+E[(1-z) % 3]-E[(1-a-i) % 3]
        assert d % 3 == e % 3 == 0
        d, e = d//3, e//3
        if d == -1 and e >= 0 or d <= -1 and e == d+1:
            total -= Fraction(1, 3 << a)
        u, v = d+(z == 1), e+(z != 0)
        if u <= -1 and v == u+1:
            total -= Fraction(1, 27 << a)
        for b in [2]+list(range(4, 13)):
            u, v = walk(b)
            g = correction(tuple((b-t)*P//Q-(b-t-1)*P//Q for t in range(3)), (b+b*P//Q) % 3)
            f = 3*d+2*v-u+1+D[(b-z) % 3]-D[(1-z) % 3]-3*D[g]
            l = 3*e+v-2*u-1+E[(b-z) % 3]-E[(1-z) % 3]-3*E[g]
            if f == 0 and l >= 3:
                total += Fraction(1, 3**b << a)
    assert total+3*(Fraction(1, 2**16)+Fraction(1, 3**13)) < -Fraction(1, 64)
    print("J", J, "sum on 16 x 13", total)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    l, L = logarithm_bounds(1 << 512, 3)
    v, V = logarithm_bounds(1 << 512, 5)
    assert P*L < (L+v)*Q and (l+V)*Q**2 < (P*Q+1)*l
    for p, q in ((8, 5), (19, 12), (485, 306), (50508, 31867)):
        assert literal(p, q) == build(p, q)[-1]
    for J in range(-3, 1):
        small(J)
    neg, pos = extrema(*prepare())
    for J in range(-154, -3):
        n, b = neg[J]
        gap = (n+1).bit_length()+10
        assert b == 1 and n+gap <= P
        assert pos.get(J, (P*Q,))[0] >= (n+gap)*Q
        assert 4*(2*(n+gap+1)+3) < 2**gap
    for J in range(1, 100):
        n = neg.get(J, (P, 0))[0]
        value, a, b = pos[J]
        assert value*Q+b <= (n-1)*Q**2
    print("151 negative tests and 99 positive tests passed")
    print("J=-154 negative at", neg[-154], "J=99 positive at", pos[99][1:])
