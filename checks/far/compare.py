"""Geometric one-sided test. Integer arithmetic only."""
from geo import *
import sys
def enc(d):
    # D1 of the centre is implicit in the degrees of the neighbours.
    return (d[0][0],)+tuple(k for a,b in d[1] for k in (a,*b))
def incident(es):
    return tuple(tuple(sorted(map(enc,e))) for e in es)
def moment(d):
    return sum(t*t for deg,ds in d[1] for t in ds)
def edges_at(i,r):
    d=depth(Q[i])
    return {m:local(d,m,order.get(i,'LC'))[0](r=r) for m in left|right}
def missing(es,a,other):
    return [e for e in es[a] if all(e not in es[m] for m in other)]
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    print('k, number absent / number at root on requested side, r=0 to r=3. Also both directions at r=2.')
    for i in Q:
        a,other=(31,left) if pos[i] else (0,right)
        out=[]
        for r in range(4):
            es=edges_at(i,r)
            out.append('%d/%d'%(len(missing(es,a,other)),len(es[a])))
            if r==2:
                both=[len(missing(es,v,w)) for v,w in [(0,right),(31,left)]]
                if i==47:assert es[6]==es[0] and es[25]==es[31]
                scalar={m:[tuple(sorted((moment(v),moment(w)))) for v,w in E] for m,E in es.items()}
                only=missing(scalar,a,other)
                assert len(only)==len(missing(es,a,other))
                print('  T pairs absent for',i,only)
                if '--targets' in sys.argv:
                    with open(str(i)+'.in','w',encoding='ascii') as h:
                        for e in incident(es[a]):print(*e[0],*e[1],file=h)
        print(i,*out,'   left-only, right-only',*both)

