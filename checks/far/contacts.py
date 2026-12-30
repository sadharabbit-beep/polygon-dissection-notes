"""Exact proofs of the radii and a finite test over the full displacement lattice.
Usage: python contacts.py     (Python >=3.9, no third-party libraries).
Each (a,b) is a+b*phi. Coordinates in Z^5/<(1,1,1,1,1)> have last entry 0.
"""
from geo import Q, depth, sign, proj, root, cand, threshold, add
from itertools import product

def plus(u,v):
    return u[0]+v[0],u[1]+v[1]
def sub(u,v):
    return u[0]-v[0],u[1]-v[1]
def F(u):
    return u[1],sum(u)
def tau(u):
    return sub(F(u),u)

# Cross-check all five depths from b, corner index, and tangential displacement.
parameters={
    6:((2,1),1,(0,0)),   7:((-6,6),1,(5,-3)),  8:((7,-2),1,(0,0)),
    38:((2,2),2,(0,0)),  46:((1,3),2,(0,0)),  47:((14,-5),2,(-3,2)),
    48:((6,0),2,(0,0))}
def corner(b,k,Y):
    w=(0,1) if k==1 else (1,2)
    t=F(sub(b,(2,0)))
    r=sub(t,tau(tau(w)))
    p=sub(F(t),tau(plus(w,w)))
    return (w,plus(w,Y),plus(r,tau(Y)),sub(p,tau(Y)),sub(r,Y))
# Each entry is a list of three simultaneous contacts from y.
certs={
    6:{0:'-4+2',1:'-2-0+2-0+2+2',3:'-2-0+2+4-2+4'},
    7:{0:'-4+2',2:'+4+3-1+3+3',4:'+1'},
    8:{0:'-4+2',2:'+4+3-1+3+3',3:'+4-1+4'},
    38:{0:'-4+2-4+2',1:'-4-0+2-0+2+2',3:'-2+4+4'},
    46:{0:'-4+2-4+2',1:'-4-0+2-0+2+2',3:'-2+4-2+4'},
    47:{0:'-4+2-4+2',2:'+4+3+3-0-1+3+3',3:'-2+4-2+4'},
    48:{0:'-4+2-4+2',1:'-4-0+2-0+2+2',3:'+4-1+4-1+4'}}
def path(x,w):
    yield x
    for a,i in zip(w[::2],w[1::2]):
        assert a in '+-' and i in '01234'
        y=add(x,int(i),1 if a=='+' else -1)
        assert y in cand(x)
        x=y
        yield x
def balanced(hit):
    return any(all((hit>>(k%5))&1 for k in [j-1,j,j+2])for j in range(5))
def radius(d,x=root,cap=7):
    assert threshold(d,x)==0
    wave={x};seen=set(wave);hit=0
    for r in range(1,cap+1):
        wave={w for v in wave for w in cand(v) if w not in seen and threshold(d,w)>=0}
        seen.update(wave)
        for v in wave:hit|=threshold(d,v)
        if balanced(hit):return r
    return cap+1
def verify():
    x=(-1,-1,0,0)
    for i,(b,k,Y) in parameters.items():
        q=corner(b,k,Y)
        assert q==Q[i]
        d=depth(q)
        for j in range(5):
            assert plus(plus(d[j-1],d[j]),F(d[(j+2)%5]))==F(F(F(b)))
        v=list(path(x,'+0+4+1-4'))
        assert v[-1]==root and all(threshold(d,u)==0 for u in v)
        assert balanced(sum(1<<j for j in certs[i]))
        for j,w in certs[i].items():
            v=list(path(root,w))
            assert all(threshold(d,u)>=0 for u in v)
            assert threshold(d,v[-1])&(1<<j)
        R=radius(d)
        assert R==max(map(len,certs[i].values()))//2
        print('level',i,'scale',b,'R =',R)
    # A different third-layer threshold b=4, level 13, also has R=6.
    assert radius(depth(corner((4,0),1,(0,0))))==6

def inverse(p,q):
    # Inverse of proj(m,0), proj(m,1)
    a,b=p;c,d=q
    return a+c-d,b,a+c,c
def rotate(m,j):
    u=m+(0,)
    return tuple(u[(k-j)%5]-u[(4-j)%5]for k in range(4))
def candidates(i):
    # Every balanced triple contains a pair of adjacent faces. Any contact
    # within six steps consumes a positive depth with |a|+|b| <= 6.
    D=depth(Q[i])
    V={(a,b)for a,b in product(range(-6,7),repeat=2) if abs(a)+abs(b)<=6 and sign(a,b)>0}
    assert len(V)==42
    out=set()
    for j in range(5):
        k=(j+1)%5
        for u,v in product(V,repeat=2):
            p,q=sub(D[j],u),sub(D[k],v)
            m=rotate(inverse(p,q),j)
            assert (proj(m,j),proj(m,k))==(p,q)
            out.add(m)
    return out
def necessary(i,x):
    d=depth(Q[i])
    if threshold(d,x)!=0:return False
    return balanced(sum(1<<k for k in range(5) if sum(map(abs,sub(d[k],proj(x,k))))<=6))
def select():
    indices=[6,7,8,38,46,48]
    A=candidates(6)
    print('initial candidates',len(A))
    A={x for x in A if all(necessary(i,x)for i in indices)}
    print('after projection test',len(A))
    for i in indices:
        A={x for x in A if radius(depth(Q[i]),x,6)<=6}
        print('after level',i,len(A))
    assert len(A)==11
    assert min(max(radius(depth(Q[i]),x,6)for i in indices)for x in A)==6
    # All 11 are strictly inside at 47.
    assert all(threshold(depth(Q[47]),x)==0 for x in A)
    A={x for x in A if radius(depth(Q[47]),x,6)>6}
    assert A=={root}
    print('after excluding 47 (relative to y)',A)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    verify();select()
