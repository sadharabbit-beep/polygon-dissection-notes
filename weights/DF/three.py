from witness import *
import itertools
from collections import Counter
from certify import merge
sums=set()
def edges(v):
    it=iter(v[24:])
    def get():
        g=next(it)
        return tuple(sorted(tuple(next(it) for _ in range(next(it)))for _ in range(g)))
    t=[get()for _ in range(v[24]+1)]
    assert next(it,None) is None
    T=lambda p:sum(x*x for r in p for x in r)
    for w in t[1:]:
        tp=tuple(sorted((T(t[0]),T(w))))
        if tp==(360,624):sums.add(sum(sum(r)**2 for p in (t[0],w)for r in p))
        yield tp if tp==(360,624) else tuple(sorted((t[0],w)))
def check(r):
    s,_=merge(list(r),len(E))
    fourth={row[0] for row in s if len(row)==4 and len(set(row))==1}
    return any(any(j in fourth and c>=4 for j,c in Counter(row).items())for row in s if len(row)>4)
B=[(0,4),(12,0),(-20,16)]
S=[set() for b in B];E={}
for line in open(sys.argv[1]):
    v=list(map(int,line.split()))
    l,k,h,u=v[:4]
    I=[i for i,(p,q) in enumerate(B)if pos(p-l,q-k) and pos(h-p,u-q)]
    if I:
        r=tuple(sorted(E.setdefault(a,len(E))for a in edges(v)))
        for i in I:S[i].add(r)
if not __debug__:raise RuntimeError("Enable assertions.")
r=set.union(*S)
assert sums=={4208,4280}
assert check(r)
print(B,len(r),'(360,624) cannot stay tied. Every divisor of 72 fails.')

