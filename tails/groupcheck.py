"""Independent finite tests of the shell estimate and the displacement lemma."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from certificate import increment_stream
from strips.crosscheck import walks


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    n = 230
    data = sorted((3**b << a, a, b) for b in range(n+1) for a in range(n+1)
                  if 3**b << a <= 2**n)
    p, q = walks(n)
    pairs = increment_stream((a,b) for _,a,b in data)
    lo = count = ones = worst = tests = 0
    bits = []
    for (m,a,b), (x,y,h) in zip(data, pairs):
        assert (a,b) == (x,y)
        bits.append(h)
        if b >= 4:
            assert h == int(p[a][0] < q[b][0] and p[a][1] < q[b][1])
            tests += 1
        count += 1
        ones += h
        while 2*data[lo][0] <= m:
            count -= 1
            ones -= bits[lo]
            lo += 1
        worst = max(worst, abs(3*ones-count))
        assert worst <= 5
    print("ordered points and shells",len(data),"strict tests",tests,
          "max absolute shell discrepancy",worst)
    # Finite analogue with smaller drops. This does not certify any asymptotic threshold.
    p, q = walks(2048)
    for name,w,start in [("P",p,0),("R",[(-u,-v) for u,v in q[4:]],4)]:
        for length in (32,128,512):
            worst = min(max(min(w[s][i]-w[t][i] for i in (0,1))
                            for s in range(j,j+length//2)
                            for t in range(s+1,j+length//2))
                        for j in range(0,len(w)-length+1,length))
            print(name,"first index",start,"disjoint windows",len(w)//length,
                  "length",length,"minimum of best simultaneous drops",worst)


if __name__ == "__main__":
    main()
