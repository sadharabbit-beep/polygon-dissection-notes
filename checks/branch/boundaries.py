"""The geometric contact examples from Pentagon-far, using the new scalar."""
from geo import *
def score(d):return sum(sum(t)**2 for _,t in d[1])
for k,g,expected in zip((6,7,8,38,46,47,48),'ABCEFFE',(4,6,6,4,1,0,1)):
    present={tuple(map(int,line.split()[:2]))for line in open(g+'.cert')}
    mask=31 if pos[k] else 0
    def pairs(m):
        es=local(depth(Q[k]),m,order.get(k,'LC'))[0]()
        return [tuple(sorted(map(score,e)))for e in es]
    if k==47:
        assert pairs(0)==pairs(6) and pairs(31)==pairs(25)
        both={tuple(map(int,line.split()[:2])) for line in open('E.cert')}
        assert all(e in both and e in present for m in [0,31] for e in pairs(m))
    row=pairs(mask)
    missing=[p for p in row if p not in present]
    print(k,len(missing),'/',len(row),missing)
    assert len(missing)==expected
