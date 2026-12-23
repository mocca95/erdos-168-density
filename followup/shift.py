"""Finite witness tables in First inversions, Sections 3 and 4. Integers only."""
from itertools import product


def floor_alpha(t):
    if t < 0:
        return -(3**(-t)).bit_length()
    return (3**t).bit_length()-1


def add(v, j, count=1):
    v[j % 3] += count


def row(v, start, length):
    """Add a row, disregarding equal changes to all three counts."""
    for j in range(length % 3):
        add(v, start+j)


def normalize(v):
    return tuple(x-min(v) for x in v)


def correct(v, lengths, c):
    dif = [lengths[j]-lengths[j+1] for j in range(3)]
    if dif[0] == 2:
        add(v, lengths[0]-1-c, -1)
    elif dif == [1, 2, 2]:
        add(v, lengths[0]-c, -1)


def equal(P, Q, a, b):
    """P and Q here are residues, not the full numerator and denominator."""
    c = P+a-b
    v = [0]*3
    for j in range(b):
        row(v, -c-j, P+a+1+floor_alpha(b-j))
    for j in range(Q):
        row(v, -c-b-j, P+a)
    j = 0
    while floor_alpha(j) < a:
        row(v, -c-b-Q-j, a-floor_alpha(j))
        j += 1
    lengths = [P+a-floor_alpha(j-b) for j in range(4)]
    correct(v, lengths, c)
    before = normalize(v)
    indicator = lambda: int(v[0] < min(v[1:]))
    old = indicator()
    add(v, -1 if b == 1 else 0)
    return before, indicator()-old


def state(D, M, a, d):
    """Three corrected counts relative to X at b=n+d, for T=2."""
    C = (1-sum(M)) % 3

    def phase(j):
        return 1+floor_alpha(j)-(D if j == 0 else 0)

    v = [-e for e in M]
    for j in range((d+2-C) % 3):
        add(v, -C-a+d-j)
    if d >= 0:
        for j in range(d+1):
            add(v, 1+phase(j)+j, -1)
    else:
        for j in range(d+1, 0):
            add(v, 1+phase(j)+j)
    assert sum(v) % 3 == 0
    x, y, _ = [e-sum(v)//3 for e in v]
    result = [x, x+y, 0]
    t = 0
    while floor_alpha(t) < a:
        row(result, -2-a-t, a-floor_alpha(t))
        t += 1
    correct(result, [1+phase(d-j) for j in range(4)], -d)
    return normalize(result)


def check(D, M, a, d):
    s = state(D, M, a, d)
    assert s[0] == s[1] == 0 < s[2] and -4 <= d <= 1 and 0 <= a <= 7
    print("D", D, "M", tuple(M), "offsets", (a, d), "counts", s)


def tables():
    for P, a, b, counts, delta in (
            (1, 0, 1, (0, 1, 0), 1), (1, 2, 1, (0, 1, 0), 1),
            (2, 0, 1, (0, 1, 1), 0), (2, 1, 1, (0, 1, 1), 0),
            (2, 2, 1, (0, 0, 0), 0), (2, 0, 2, (0, 1, 1), -1)):
        assert equal(P, 3-P, a, b) == (counts, delta)
        print("P", P, "position", (a, b), "counts", counts, "delta", delta)

    for D in (0, 1):
        for M in ((1, -1, 0), (1, 0, 0), (2, 0, 0) if not D else (1, 0, 1)):
            check(D, M, 0, -2)

    offsets = (
        ((0, 0), (0, 1)), ((0, 0), (2, 1)), ((0, 1), (0, -4)),
        ((1, 0), (0, 0)), ((0, -1), (0, 0)), ((0, 1), (6, 1)),
        ((0, -4), (7, -4)), ((0, 0), (0, 0)), ((0, -1), (0, 1)))
    index = 0
    for r in range(3):
        for e, f in product(range(2 if r else 1), repeat=2):
            B = (e, 2*r//3+f-e, r-2*r//3-f)
            for total in (0, 1):
                M = [1, total-1, 0]
                for i, count in enumerate(B):
                    add(M, 1-i, -count)
                print("B", B, "J+K", total, end=" ")
                check(1, M, *offsets[index][total])
            index += 1
    assert index == len(offsets)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    tables()
