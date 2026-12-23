"""Independent integer check. No imports from the paper repository."""
from fractions import Fraction
from itertools import combinations
from math import gcd
from decimal import Decimal, localcontext

# -ln(1-1/m) = sum 1/(k*m^k) obtained by integrating the geometric series.
# Evaluate the truncation in reverse by Horner, with scale 2^N.
# The step floor((floor(S/k)+u)/m) is exactly floor((S/k+u)/m).
# Prior errors contract by m, so total rounding loss < 2 units.
# Analytic tail after N terms scaled by S is < 1 unit.
def horner(m,N):
    S = 1 << N
    u = 0
    for k in range(N,0,-1):
        u=(S//k+u)//m
    return u

def slopes():
    N = 160321
    u,w = (horner(m,N) for m in (2,3))
    # ln 2 in (u,u+3) and ln(3/2) in (w,w+3), in units of 2^-N.
    interval = [(u+3+w,u+3),(u+w+3,u)]
    keys=(46296,46304,46309,46458)
    a,b = 2*u+2*w+6, 2*u+3
    # Matrices M_i=prod [[a_j,1],[1,0]].
    P,L,Q,R = 1,0,0,1
    selected=[]
    for i in range(keys[-1]+2):
        k=a//b
        a,b=b,a-k*b
        P,L,Q,R=P*k+L,P,Q*k+R,Q
        if i in keys:
            assert Q>=4 and 3*Q<3*P<5*Q
            print("row",i,P.bit_length(),Q.bit_length(),a//b,(P+Q)%3,flush=True)
            selected.append((P,Q))
    # Check enclosing cylinder at the final digit. All interior points share every digit.
    assert abs(P*R-L*Q)==1
    for x,y in interval:
        assert (P*y-Q*x)*((P+L)*y-(Q+R)*x)<0
    print("Both endpoints strictly within the cylinder through digit",i,flush=True)
    for (p,q),(r,s) in combinations(selected[:3],2):
        print("gcds",gcd(p,r),gcd(q,s),flush=True)

def minimum(t):
    lengths=[]
    colors=[0,0,0]
    while t:
        n=t.bit_length()
        j=len(lengths)
        lengths.append(n)
        for c in range(3):
            first=(c-2*j)%3
            colors[c]+=(n+2-first)//3
        t//=3
    a,b,c,d=(lengths+[0]*4)[:4]
    if b==a-2:
        colors[(a+2)%3]-=1
    if (b,c,d)==(a-1,a-3,a-5):
        colors[a%3]-=1
    return min(colors)

def check_fraction():
    N=90
    A=1<<N
    ts=sorted(3**b<<a for b in range(N+1) for a in range(N+1) if 3**b<<a<=A)
    print("points t<=2**64",sum(t<=1<<64 for t in ts),flush=True)
    # Summation by parts over exact t, direct per-t colour counts.
    deficit=sum(minimum(t)*(Fraction(1,t)-Fraction(1,u)) for t,u in zip(ts,ts[1:]))
    rho_hi=1-(deficit+Fraction(minimum(A),A))/3
    rho_lo=rho_hi-Fraction(2*N+3,3*A)
    M=6**5*7*26
    with localcontext() as ctx:
        ctx.prec=27
        for x in (M*rho_lo,M*rho_hi):
            print("M*rho endpoint",Decimal(x.numerator)/Decimal(x.denominator),flush=True)
            assert Fraction(36,100)<x%1<Fraction(37,100)
    assert M*rho_lo//1==M*rho_hi//1

if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that assertions are enabled.")
    check_fraction()
    slopes()
