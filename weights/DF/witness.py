"""Check raw interval.cpp leaves from F without any weight table.
Run interval LC 3 F.cells 1 3 152002 0 first, then python witness.py F.cells.
"""
import sys
def pos(a,b):
    """Strict positivity of a + b phi."""
    u=2*a+b
    if u*b>=0:return u+b>0
    return (u*u>5*b*b) if u>0 else (u*u<5*b*b)
def read(line):
    v=list(map(int,line.split()))
    it=iter(v[24:])
    def get():
        g=next(it)
        rows=[tuple(next(it) for _ in range(next(it)))for _ in range(g)]
        return sum(x*x for z in rows for x in z),sum(sum(z)**2 for z in rows),tuple(sorted(sum(z)for z in rows))
    t=[get()for _ in range(v[24]+1)]
    assert next(it,None) is None
    for w in t[1:]:
        (a,b,c),(d,e,f)=sorted((t[0],w))
        yield (a,d),(b,e),(c,f),v[:4]
def check(path):
    cases=[((0,4),(750,828),((3326,4272),(3508,4004)),86),
           ((12,0),(349,402),((1353,2194),(1345,2202)),0),
           ((12,0),(360,624),((1800,2408),(1872,2408)),72)]
    needed={t for _,t,_,_ in cases};found={}
    with open(path)as f:
        for i,line in enumerate(f,1):
            for t,j,branches,bounds in read(line):
                if t not in needed:continue
                for b,typ,pair,_ in cases:
                    if typ!=t or j not in pair:continue
                    l,k,h,u=bounds;p,q=b
                    if pos(p-l,q-k) and pos(h-p,u-q):
                        found.setdefault((b,t,j),(i,branches,bounds))
            if len(found)==6:break
    for b,t,pair,delta in cases:
        for j in pair:print('b',b,'T',t,'J',j,'sum',sum(j),'line,branch sums,bounds',found[b,t,j])
        assert abs(sum(pair[0])-sum(pair[1]))==delta
        print('difference',delta)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    check(sys.argv[1])

