"""Finite stress tests of the periodicity and rectangle arguments."""
from fractions import Fraction
from certificate import increment_stream


def new_order(p, q, sign, limit):
    rows = [(q*a+p*b, sign*b, a, b)
            for a in range(limit//q + 1)
            for b in range((limit-q*a)//p + 1)]
    rows.sort()
    return {(a, b): d for a, b, d in
            increment_stream((x, y) for _, _, x, y in rows)}


def true_order(max_a, max_b):
    bound = 2**max_a * 3**max_b
    points = []
    power = 1
    b = 0
    while power <= bound:
        for a in range((bound//power).bit_length()):
            points.append((power << a, a, b))
        power *= 3
        b += 1
    points.sort()
    return {(a, b): d for a, b, d in
            increment_stream((x, y) for _, x, y in points)}


def mismatch(grid, dx, dy):
    for (a, b), d in grid.items():
        if (dx and a < 5) or (dy and b < 4):
            continue
        if grid.get((a+dx, b+dy), d) != d:
            return (a, b, d, grid[a+dx, b+dy])
    return None


def rational_value(grid, p, q):
    # For each axis add one periodic block after the finite beginning.
    def weights(base, start, period):
        for i in range(start+period):
            w = Fraction(1, base**i)
            if i >= start:
                w *= Fraction(base**period, base**period - 1)
            yield w
    x = list(weights(2, 5, 3*p))
    y = list(weights(3, 4, 3*q))
    total = sum(v*sum(grid[a, b]*w for b, w in enumerate(y))
                for a, v in enumerate(x))
    return 1 - total/3


def check(p, q, r, s):
    sign = 1 if 3**q > 2**p else -1
    assert sign * (3**s-2**r) < 0 and abs(p*s-q*r) == 1
    assert (p+q) % 3 and 3*q < 3*p < 5*q
    right, top = p+r-1, q+s-1
    true = true_order(right, top)
    limit = max(q*right+p*top, 10*p*q + 5*q + 4*p)
    for direction in (sign, -sign):
        grid = new_order(p, q, direction, limit)
        assert not mismatch(grid, 3*p, 0)
        assert not mismatch(grid, 0, 3*q)
        value = rational_value(grid, p, q)
        assert (2**5 * 3**5 * (8**p-1) * (27**q-1)) % value.denominator == 0
        differences = sum(grid[a, b] != true[a, b] for a in range(right+1)
                          for b in range(top+1))
        if direction == sign:
            assert differences == 0
        else:
            assert differences > 0
        print(f"{p}/{q} tie {direction:+d}, {len(grid)} points, "
              f"rectangle {right+1} x {top+1}, discrepancies {differences}, "
              f"reduced denominator bits {value.denominator.bit_length()}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that assertions are enabled.")
    for pair in [(8, 5, 19, 12), (19, 12, 65, 41), (65, 41, 84, 53)]:
        check(*pair)
    for p, q, step in [(8, 5, 1), (11, 7, 3)]:
        grid = new_order(p, q, 1, 15*p*q)
        example = mismatch(grid, step*p, 0)
        assert example is not None
        print(f"{p}/{q} shift {step*p}, counterexample (a,b,before,after): {example}")
