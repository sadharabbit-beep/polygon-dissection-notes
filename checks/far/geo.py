"""One-sided geometric neighbourhoods. No numerical weights or external tables."""
from functools import cache
from collections import Counter
# Each scalar (a,b) denotes a+b*phi.  Projections of a step are 0,phi,1,-1,-phi.
f=((0,0),(0,1),(1,0),(-1,0),(0,-1))
def sign(a,b):
    u=2*a+b
    if u*b>=0:return (u+b>0)-(u+b<0)
    return (1 if u>0 else -1)*(1 if u*u>5*b*b else -1)

# Third-layer critical roots, indexed by right-hand value.
p=(0,1);R=(-1,2);B=(1,2);C=(0,3)
Q={6:(p,p,(2,0),R,(2,0)),
   7:(p,(5,-2),R,(4,-1),(2,0)),
   8:(p,p,R,(1,1),R),
   38:(B,B,(2,1),(0,2),(2,1)),
   46:(B,B,(3,1),C,(3,1)),
   47:(B,(-2,4),C,C,(-2,4)),
   48:(B,B,C,(2,2),C)}
order={6:'LLLCCC',7:'LCCC'}
pos={6:1,7:1,8:1,38:0,46:0,47:1,48:1}
def depth(q):
    return tuple((a+x,b+y) for (a,b),(x,y) in zip(q,((1,0),(0,3),(2,2),(0,1),(-1,0))))
def add(m,k,sg):
    return tuple(w+sg*((j==k)-(k==4)) for j,w in enumerate(m))
root=(0,0,0,0)
@cache
def cand(m):
    j=(4+2*sum(m))%5
    return tuple(add(m,i,sg) for sg in (-1,1) for i in (j,(j+sg*2)%5))
@cache
def proj(m,i):
    return tuple(sum(x*f[(j-i)%5][k] for j,x in enumerate(m))for k in range(2))
@cache
def threshold(d,m):
    mask=0
    for i,(a,b) in enumerate(d):
        c,e=proj(m,i)
        u=sign(a-c,b-e)
        if u<0:return -1
        if not u:mask|=1<<i
    return mask
def local(d,mask,rule):
    def inside(m):return (threshold(d,m)&~mask)==0
    @cache
    def gone(l,x):
        vs=g(l-1,x)
        return len(vs)==1 or any(len(g(l-1,y))==1 for y in vs)
    @cache
    def walk(l,x,y):
        length=1
        while len(g(l,y))==2:
            x,y=y,next(z for z in g(l,y) if z!=x)
            length+=1
            assert length<=8
        return y,length
    @cache
    def group(l,x):
        todo=[x];cc={x};even=0;odd=set()
        for v in todo:
            for w in g(l-1,v):
                y,k=walk(l-1,v,w)
                if k%2:odd.add(y)
                else:
                    even+=1
                    if y not in cc:cc.add(y);todo.append(y)
        assert even in (2*len(cc),2*len(cc)-2)
        return (min(cc) if even==2*len(cc)-2 else None),tuple(sorted(odd))
    @cache
    def g(l,x):
        if l==0:return tuple(y for y in cand(x) if inside(y))
        if rule[l-1]=='L':return tuple(y for y in g(l-1,x) if not gone(l,y))
        a,odd=group(l,x)
        assert a==x
        return tuple(sorted({b for y in odd if (b:=group(l,y)[0])!=a and b is not None}))
    def image(x):
        for l,c in enumerate(rule,1):
            if c=='L':
                if gone(l,x):return None
            else:
                if len(g(l-1,x))<3:return None
                x=group(l,x)[0]
                if x is None:return None
        return x
    n=len(rule)
    @cache
    def D(x,r):
        if r==0:return len(g(n,x))
        return D(x,r-1),tuple(sorted(D(y,r-1)for y in g(n,x)))
    def edges(x=root,r=2):
        v=image(x)
        if v is None:return ()
        return tuple(sorted(tuple(sorted((D(v,r),D(w,r))))for w in g(n,v)))
    return edges,image,g,D,group

def blocks(n):
    return {sum(1<<((start+i)%5) for i in range(n))for start in range(5)}
left=blocks(0)|blocks(1)|blocks(2)|blocks(3)
right={31^u for u in left}
def show(m):
    return ''.join(str(i) for i in range(5)if m>>i&1) or '-'

