"""Strict-cut calculations for resonant lower convergents. Integers only."""


def cut(a, b, p, q):
    """Strict prefix at slope p/q, excluding every tied point."""
    c = (a-b) % 3
    lengths = []
    counts = [0]*3
    for j in range(b+a*q//p+1):
        length = a-(j-b)*p//q
        if j < 4:
            lengths.append(length)
        for t in range(length % 3):
            counts[(t-j-c) % 3] += 1
    assert len(lengths) == 4
    diffs = [lengths[j]-lengths[j+1] for j in range(3)]
    if diffs[0] == 2:
        counts[(lengths[0]-1-c) % 3] -= 1
    elif diffs == [1,2,2]:
        counts[(lengths[0]-c) % 3] -= 1
    return tuple(3*(counts[j]-counts[0])+int(c==0)-int((c+j)%3==0)
                 for j in [1,2])


def check():
    # A finite Farey bracket around alpha with both denominators > 201.
    p, q, r, s = 50508, 31867, 125743, 79335
    assert r*q-p*s == 1
    assert (1 << p) < 3**q and (1 << r) > 3**s
    for a in range(5,206):
        for b in (1,3,16,21):
            assert cut(a,b,p,q)==cut(a,b,r,s)
        z = cut(a,1,p,q)
        d = tuple(x-y for x, y in zip(cut(a,3,p,q),z))
        assert d == (2,1) and z == cut(a,16,p,q)
        assert cut(a,3,p,q) == cut(a,21,p,q)
    print("Rows 1,3,16,21. Relative changes (0,0), (2,1), (0,0), (2,1).")
    for T,a,want in [(1,50,(-6,-4)),(2,201,(-6,-7))]:
        assert cut(a,13,p,q)==cut(a,13,r,s)
        A,B=cut(a,13,p,q)[::1 if T==1 else -1]
        assert (A,B)==want
        print("T",T,"point",(a,13),"strict",(A,B),"swap",(A+6,B+18))


def continued_fraction(a,b):
    while b:
        d,r = divmod(a,b)
        yield d
        a,b = b,r


def index8():
    u,v,p,q = 1054,665,24727,15601
    u0,v0,t = 485,306,23
    assert u+v == 3*((u+v)//3) and u%3==1
    assert p*v-u*q == 1 and (t*u+u0,t*v+v0)==(p,q)
    assert 0<v0<v and (1<<p)>3**q and (1<<u)<3**v
    assert (1<<176251)<3**111202
    digits = [1,1,1,2,2,3,1,5,2,23]
    for a,b in [(176251,111202),(125743,79335)]:
        assert list(continued_fraction(a,b))[:10] == digits
    assert list(continued_fraction(p,q)) == digits
    assert list(continued_fraction(u,v)) == digits[:9]
    assert (2*q+v)*176251-(2*p+u)*111202==1
    # Compute unrestricted horizontal and vertical increments.
    horizontal=[(0,0)]
    vertical=[(1,1)]
    for a in range(1,u+5):
        h=(v*a+u-1)//u
        i,j=[(2,1),(-1,1),(-1,-2)][(-a+2*h)%3]
        r,s=horizontal[-1]
        horizontal.append((r+i,s+j))
    for b in range(1,v+4):
        k=1+u*b//v
        i,j=[(1,2),(-2,-1),(1,-1)][(k-2*b)%3]
        r,s=vertical[-1]
        vertical.append((r+i,s+j))
    # Add the relative correction.
    for b in range(1,v+4):
        h=2
        if b>=4:
            z=[1+u*(b-r)//v for r in range(4)]
            d=[z[i]-z[i+1] for i in range(3)]
            if d[0]==2:
                h=(z[0]-1+b)%3
            elif d==[1,2,2]:
                h=(z[0]+b)%3
            else:
                continue
        r,s=vertical[b]
        i,j=[(3,3),(-3,0),(0,-3)][h]
        vertical[b]=(r+i,s+j)
    def norm(a,b):
        x,y=horizontal[a]
        i,j=vertical[b]
        return max(abs(x+i),abs(y+j),abs(x+i-y-j))
    edge=max(norm(a,b) for a in range(5,u+5) for b in range(4))
    bulk=max(norm(a,b) for a in range(u) for b in range(4,v+4))
    M=max(1,edge,bulk)
    assert (edge,bulk,M)==(9,13,13) and t>=M+9
    # Test the two corrections and the positive witness directly at the crossing.
    assert cut(5,1,u,v)==cut(5,16,u,v)
    assert cut(5,3,u,v)==cut(5,21,u,v)
    x=3*p-6*u+50
    assert 2*(p+u)<x<3*(p+u) and x+2*13<3*p-5*u
    A,B=cut(x,13,p+u,q+v)
    assert (A,B+3)==(0,14)
    # Exact numerical margins.
    H=3*p-4*u
    N=(3*t-M-14)*u
    D=2**((M+3)*u+5)*3**((M+3)*v+5)*(2**u-1)*(2**(2*u)*3**v-1)
    assert D < 2**((2*M+10)*u+13)
    assert H < 2**17 and 8*(H+2)**4 < 2**72
    assert u-42-20-72>1
    assert N-(2*M+10)*u-13-72>6200
    print("Index 8. Edge",edge,"bulk",bulk,"t",t,"witness",(x,13),
          "swap",(A,B+3),"H",H,"N",N,"denominator bound", (2*M+10)*u+13)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    check()
    index8()
