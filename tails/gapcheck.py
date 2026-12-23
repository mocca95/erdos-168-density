"""Finite witness for separation of reflected futures, by integer arithmetic."""
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from certificate import increment_stream

def bounds(j, k):
    # floor(log_{2}(3^j)) or floor(log_{3}(2^j)) for nonnegative j.
    if k == 2:
        return (3**j).bit_length()-1
    n = 0
    while 3**(n+1) <= 1 << j:
        n += 1
    return n

def possible_counts(a, b):
    # Actual counts in colour order relative to the arriving point.
    result = [0]*3
    for j in range(b + bounds(a, 3) + 1):
        for i in range(a + 1 + (bounds(b-j, 2) if j<=b else -1-bounds(j-b, 2))):
            result[(i-j-a+b)%3] += 1
    return result

def correction(v, L, b):
    d = tuple(L[i]-L[i+1] for i in range(3))
    if d[0] == 2:
        v[(L[0]-1+b)%3] -= 1
    elif d == (1, 2, 2):
        v[(L[0]+b)%3] -= 1

def digit(a, b, delta):
    # Keep the new point in the counts, extending the lengths at the low rows.
    L = [1+(bounds(b-i, 2) if b>=i else -1-bounds(i-b,2)) for i in range(4)]
    v = possible_counts(a, b)
    v[0] += delta
    w = v.copy()
    w[0] -= 1
    correction(v,L,b)
    if b<4:
        L[b] -= 1
    correction(w,L,b)
    return min(v)-min(w)

def main():
    if not __debug__:
        raise SystemExit('Run without -O')
    cols, rows = 20, 14
    pts = sorted((2**a*3**b,a,b) for a,b in product(range(64),range(42))
                 if 2**a*3**b < 2**64)
    changes = []
    for a,b,h in increment_stream((a,b) for _,a,b in pts):
        if h != digit(a,b,0):
            changes.append((a,b,h-digit(a,b,0)))
    assert changes == [(0,1,1)]
    print('edge corrections (a,b,h-extended)', changes)
    for sign in (-1,1):
        diff = [sum((digit(a,b,sign)-digit(a,b,0)) << (cols-1-a)
                     for a in range(cols)) for b in range(rows)]
        print('shift',sign,'differences scaled by',2**(cols-1),diff)
        scale = 2**(cols-1)*3**(rows-1)
        values = [abs(sum(3**(rows-1-b)*diff[b] for b in range(1,rows)
                          if (mask >> (b-1)) & 1))
                  for mask in range(1 << (rows-1)) if mask & 255]
        # Omitted columns and rows contribute at most 2^-cols + 3^(1-rows).
        assert len(values)==8160
        assert min(values) * 2**cols > scale*3 + (1 << (2*cols-1))
        print('masks checked',len(values),'minimum numerator',min(values),
              'denominator',scale,'absolute gap > 2^-19')

if __name__ == '__main__':
    main()
