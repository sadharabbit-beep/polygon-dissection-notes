"""Check the seven geometric contacts and the original certificate dictionaries.
All order comparisons use Z[phi].  A strict one-sided limit at zero is used for ties.
Python 3.10+ standard library. No global search for a new weighting is performed.
"""
from pathlib import Path
from functools import lru_cache as cache
import runpy
base=Path(__file__).resolve().parent
mod=runpy.run_path(str(base.parents[1]/'notes'/'Pentagon-third-layer.py'))
Z,F,t,jumps,cross_check=(mod[n] for n in ('Z','F','t','jumps','cross_check'))
if not __debug__: raise RuntimeError("Run Python without -O.")
T=Z(1)
f=[Z(),F,T,-T,-F]
def power(n):
    z=T
    for _ in range(n): z=z*t
    return z

# Width in b. A b-shift of tau^12 changes all depths by tau^9/(2+phi).
def gap(p):
    if p!=Z():
        assert (Z(2)+F)*max(p,-p)>=power(9), str(p)

seq=jumps()
def spec(i):
 X=Y=Z()
 b=seq[i-1][0]
 if i==3:Y=t*t*t*t
 if i==27:Y=t*t*t
 L=[t+X,t+Y]
 for j in range(3):L.append(F*b-Z(1)+t*L[-1]-L[-2])
 return [h+v for h,v in zip(L,[Z(1),F,Z(1),Z(),Z()])]
def read(tag):
 items=iter(map(int,(base.parents[1]/'classification'/(tag+'.typ')).read_text().split()))
 return tuple({tuple(next(items) for j in range(next(items))):k for k in range(next(items))}for _ in range(4))
def add(m,i,sg):
 return tuple(x+sg*((j==i)-(i==4))for j,x in enumerate(m))
root=(0,0,0,0)
def probe(d,side,tag,k):
 ids1,ids2,eids,rids=read(tag)
 order={'A':'LLLCCC','B':'LCCC'}.get(tag,'LC')
 f=[Z(),F,Z(1),Z(-1),-F]
 @cache(None)
 def inside(m):
    for i in range(5):
        p=d[i]-sum((Z(a)*f[(k-i)%5] for k,a in enumerate(m)),Z())
        gap(p)
        if p<Z() or (p==Z() and side<0):return False
    return True
 @cache(None)
 def gone(l,x):
    n=g(l-1,x)
    return len(n)==1 or any(len(g(l-1,y))==1 for y in n)
 @cache(None)
 def walk(l,x,y):
    k=1
    while len(g(l,y))==2:
        x,y=y,next(a for a in g(l,y) if a!=x)
        k+=1
        assert k<=6
    return y,k
 @cache(None)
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
 @cache(None)
 def g(l,x):
    if l==0:
        j=2*sum(x)%5
        return tuple(y for sg in (-1,1) for k in [j,(j+sg*2)%5] if inside(y:=add(x,k,sg)))
    if order[l-1]=='L':return tuple(y for y in g(l-1,x) if not gone(l,y))
    a,odd=group(l,x)
    return tuple(sorted({b for y in odd if (b:=group(l,y)[0])!=a and b is not None}))
 @cache(None)
 def proj(x):
    for l,c in enumerate(order,1):
        if c=="L":
            if gone(l,x):return None
        else:
            if len(g(l-1,x))<3:return None
            x=group(l,x)[0]
            if x is None:return None
    return x
 n=len(order)
 @cache(None)
 def c1(x):
    return ids1.get((len(g(n,x)),*sorted(len(g(n,y)) for y in g(n,x))),-1)
 @cache(None)
 def c2(x):
    return ids2.get((c1(x),*sorted(c1(y) for y in g(n,x))),-1)
 @cache(None)
 def kind(x):
    ed=tuple(sorted(eids.get(tuple(sorted((c2(x),c2(y)))),-1)for y in g(n,x)))
    u=rids.get(ed,-1)
    return (1 if c1(x)<0 else 2 if c2(x)<0 else 3 if -1 in ed else 4 if u<0 else 5),len(ed),ed
 # Same four moves in the unfolded indexing of the matching graph.
 v=(-k,-k,-2*k,-k)
 assert inside(v)
 for sg,j in [(1,0),(1,4),(1,1),(-1,4)]:
    w=add(v,j,sg)
    assert w in g(0,v)
    v=w
 assert v==(1-k,1-k,-2*k,-k)
 a=proj(v)
 return None if a is None else kind(a)

def layer(i,k):
 # Directly count the unrepeated three-step endpoints.
 d=spec(i)
 L=[p-u for p,u in zip(d,[T,F,T,Z(),Z()])]
 for _ in range(k):
    for s,j in [(1,4),(-1,2)]:
        L=[v-Z(s)*f[(j-l)%5] for l,v in enumerate(L)]
        assert min(L)>Z()
 q=[v-F for v in L]
 assert min(q)>=F
 b=seq[i-1][0]
 h=F*(b-(Z(2)+F if k==1 else T+Z(3)*F))
 y=power(4) if i==3 else power(3) if i==27 else Z()
 shift=Z() if k==1 else T+F
 assert q==[v+shift for v in (F,F+y,Z(2)+h+t*y,Z(2)*F-T+F*h-t*y,Z(2)+h-y)]
 pts=set()
 for a in range(5):
    for j in range(5):
        if a==j: continue
        q2=[q[l]-f[(a-l)%5]+f[(j-l)%5] for l in range(5)]
        for z in q2:gap(z)
        if min(q2)<Z():continue
        for c in range(5):
            if c==j:continue
            q3=[q2[l]-f[(c-l)%5] for l in range(5)]
            for z in q3:gap(z)
            if min(q3)>=Z():pts.add((j,min(a,c),max(a,c)))
 assert len(pts)==seq[i-1][1]
 assert seq[i][0]-b>=power(12) and b-seq[i-2][0]>=power(12)
 return len(pts)

# Counts below are missing incidences, not the number of distinct keys.
trials=[(2,1,'A',4),(3,1,'B',6),(4,1,'C',6),(21,-1,'E',4),
        (26,-1,'F',1),(28,1,'E',1),(27,1,'E',0),(27,-1,'F',0)]
def main():
 assert cross_check()
 print('Rank data checked by both third-layer formulas.')
 for i,side,tag,missing in trials:
    k=1 if i<=4 else 2
    n=layer(i,k)
    d=spec(i)
    on=probe(d,side,tag,k)
    assert on and on[2].count(-1)==missing
    if not missing: assert on[0]==5
    normal=probe(d,-side,tag,k)
    assert normal is None if i in (2,3) else normal and normal[0]==5
    print(str(seq[i-1][0]),seq[i-2][1],'=>',n,tag,'+' if side>0 else '-',on[2],
         'opposite side:',None if normal is None else normal[2])
 print('PASS. Nonzero comparisons bounded for 0 < |b-b0| < tau^12.')
if __name__=='__main__':main()

