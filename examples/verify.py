"""Exact certificate checker, Python 3.10+ standard library.

A vertex [a,b,c,d,h] means (a+b*t+(c+d*t)*z)/h, where
z=exp(2*pi*i/5), t=z+1/z.  We clear all denominators with a common
positive scale.  The basis (1,z) is positively oriented.
"""
import json
from collections import Counter
from math import lcm,gcd
from pathlib import Path

def require(test, message):
    if not test:
        raise ValueError(message)

def plus(p,q):
    return tuple(a+b for a,b in zip(p,q))

def minus(p,q):
    return tuple(a-b for a,b in zip(p,q))

def mul(x,y):
    # t^2 = 1-t
    a,b=x
    c,d=y
    return a*c+b*d,a*d+b*c-b*d

def det(p,q):
    return minus(mul(p[:2],q[2:]),mul(p[2:],q[:2]))

def sign(x):
    # 2*(a+b*t) = 2a-b + b*sqrt(5)
    a,b=x
    w=2*a-b
    v=w if w*w>5*b*b else b
    return (v>0)-(v<0)

def rot(p,k=1):
    # z^2 = t*z-1
    a,b,c,d=p
    for _ in range(k%5):
        a,b,c,d=-c,-d,a+d,b+c-d
    return a,b,c,d

def mirror(p):
    a,b,c,d=p
    return a+d,b+c-d,-c,-d

def edges(poly):
    return zip(poly,poly[1:]+poly[:1])

def read(data, expected):
    require(data['rotation_steps']==2,'Wrong turn')
    raw=data['convex_cells']
    coords=[q for f in raw for q in f]+[data['center']]
    require(all(len(q)==5 and all(type(x) is int for x in q) and q[4]>0 for q in coords),'Bad coordinates')
    u,v,h=expected
    scale=lcm(h,*(q[4] for q in coords))
    def parse(q):
        return tuple(x*(scale//q[4]) for x in q[:4])
    c=parse(data['center'])
    require(c==(0,0,u*scale//h,v*scale//h),'Wrong center')
    pent=[rot((scale,0,0,0),i) for i in range(5)]
    return scale,pent,c,[[parse(q) for q in f] for f in raw]

def images(cell,c):
    moved=[plus(c,rot(minus(p,c),2)) for p in cell]
    return (cell,moved,[mirror(p) for p in cell[::-1]],[mirror(p) for p in moved[::-1]])

def slope(p,q):
    # Projective direction over Q(t). Additional slopes may occur on
    # internal diagonals used only to subdivide a single colour.
    a,b,c,d=minus(q,p)
    if a==b==0:
        return None
    norm=a*a-a*b-b*b
    u,v=mul((c,d),(a-b,-b))
    g=gcd(norm,u,v)*(1 if norm>0 else -1)
    return (u//g,v//g,norm//g)

def check(data,expected):
    scale,pent,c,cells=read(data,expected)
    total=(0,0)
    jumps=Counter()
    def record(f,w):
        for p,q in edges(f):
            j=slope(p,q)
            jumps[j,p]+=w
            jumps[j,q]-=w
    for f in cells:
        require(len(f)>=3 and len(set(f))==len(f),'Repeated or missing vertex')
        for p,q in edges(f):
            for r in f:
                if r!=p and r!=q:
                    require(sign(det(minus(q,p),minus(r,p)))>0,'Cell is not convex CCW')
            total=plus(total,det(p,q))
        for g in images(f,c):
            record(g,1)
    pentarea=(0,0)
    for p,q in edges(pent):
        pentarea=plus(pentarea,det(p,q))
    require(tuple(4*a for a in total)==pentarea,'Incorrect area')
    record(pent,-1)
    # At a fixed point and direction there is exactly one supporting line.
    # These signed endpoint events are the jumps of its directed edge count.
    # Zero jumps and finite support imply zero directed count on every line.
    # Winding numbers now give multiplicity one in the pentagon and zero
    # outside it, away from edges. Closedness supplies the boundary points.
    bad=[(e,s) for e,s in jumps.items() if s]
    require(not bad,'Non-cancelling jumps: '+str(bad[:6]))
    print('PASS | %d convex cells per copy, common denominator %d' % (len(cells),scale))
    print('PASS | one template has exactly one quarter of the pentagon area')
    print('PASS | all directed edge jumps cancel after subtracting the pentagon')
    print('PASS | exact tiling with four congruent copies, pivot', data['center'])

PIVOTS = {2: (3, 1, 20), 3: (10, 7, 76), 4: (5, 3, 36)}

def verify(index):
    import gzip
    path = Path(__file__).with_name(f"m{index}.json")
    if index == 4:
        path = path.with_suffix(".json.gz")
        with gzip.open(path, "rt", encoding="utf-8") as stream:
            data = json.load(stream)
    else:
        data = json.loads(path.read_text(encoding="utf-8"))
    print("Checking", path.name, flush=True)
    check(data, PIVOTS[index])

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("index", nargs="?", type=int, choices=(2,3,4), default=2)
    verify(parser.parse_args().index)
