"""Integer checks for the upper resonant convergent of index 229."""
if not __debug__:
    raise SystemExit("Run without -O.")


def logarithm_bounds(B,m):
    power,lower=2*B//m,0
    n=0
    while power:
        lower+=power//(2*n+1)
        power//=m*m
        n+=1
    return lower,lower+n+2

def continued_fraction(a,b):
    while b:
        d,r=divmod(a,b)
        yield d
        a,b=b,r

B=2**1500
a,b=logarithm_bounds(B,3)
c,d=logarithm_bounds(B,5)
ds=[]
for l,h in zip(continued_fraction(b+c,b),continued_fraction(a+d,a)):
 if l!=h:break
 ds.append(l)
u0,v0,u,v=0,1,1,0
for t in ds[:230]:
 u0,v0,u,v=u,v,t*u+u0,t*v+v0
print(u,v,ds[230],u%3,v%3)
assert u*v0-u0*v==1 and u%3==1 and v%3==2 and ds[230]==964
assert 2**380<u<2**381 and v0+3<v and v0>=4
assert 3*v<2*u and 3*u<5*v and v>=5
def singleton(isone,f):
 base=f if isone else (0,0,0)
 return 1,base,tuple(min(0,x) for x in base),tuple(max(0,x) for x in base)
def concat(L,R):
 e,a,b,c=L
 f,d,g,h=R
 k=[(j+e)%3 for j in range(3)]
 return ((e+f)%3,tuple(x+d[i] for x,i in zip(a,k)),tuple(min(y,x+g[i]) for x,y,i in zip(a,b,k)),tuple(max(y,x+h[i]) for x,y,i in zip(a,c,k)))
def allbounds(ds,f):
 l,r=singleton(True,f),singleton(False,f)
 for i,t in enumerate(ds):
  for j in range(t):
   if i%2==0:l=concat(l,r)
   else:r=concat(l,r)
  yield (l if i%2==0 else r)
X=[(-1,-2),(-1,1),(2,1)]
Y=[(-2,-1),(1,-1),(1,2)]
def bounds(x,y):
 f=tuple(x*l+y*m for l,m in X)
 g=tuple(x*l+y*m for l,m in Y)
 L=list(allbounds([0]+ds[:230],f))[-1]
 R0,R=list(allbounds(ds[:230],g))[-2:]
 assert L[0]==R[0]==0
 m,M=L[2][0]-f[0],L[3][0]-f[0]
 n,N=R[2][0]-g[0],R[3][0]-g[0]
 # extend through v+3 and 0 <= a<u
 z=R[1][0]-g[0]
 for i in range(v,v+4):
  h=(i*(u+v)+v-1)//v
  z+=g[(h-1)%3]
  n,N=min(n,z),max(N,z)
 k=list([3*(x+y),-3*x,-3*y,0])
 low,high=m+n+x+y+min(k),M+N+x+y+max(k)
 z=L[1][0]-f[0]
 em,eM=m,M
 for i in range(u,u+5):
  z+=f[(i*(u+v)//u)%3]
  em,eM=min(em,z),max(eM,z)
 edge=(em+x+y-3*max(map(abs,g))+min(k),eM+x+y+3*max(map(abs,g))+max(k))
 z=R0[1][0]-g[0]+x+y
 short=[]
 for i in range(v0,v0+4):
  h=(i*(u+v)+v-1)//v
  z+=g[(h-1)%3]
  if i-v0 in (1,3):short.append((m+z+min(k),M+z+max(k)))
 print((x,y),'bulk',low,high,'edge',edge,'Y row',short)
 return (low,high),edge,short
data=[bounds(*f) for f in [(1,0),(0,1),(1,-1),(-1,2),(2,-1)]]
assert all(abs(x)<=753 for a,b,c in data[:3] for x in a)
assert all(abs(x)<=425 for a,b,c in data[:3] for x in b)
assert data[1][0]==(-750,752) and data[3][0][1]<=1126 and data[4][0][0]>=-1124
assert min(r[0] for r in data[1][2])>=-378
assert max((752-1)//2,1126//3)<=375
assert max(2+750,1,(1124+8)//3)<=752
assert max(375+1,425+3)+752+1+4==1185
assert (3*964-378-2)//2==1256
assert (3*964+753+10)==3655
print("All assertions passed.")
