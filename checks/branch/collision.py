from counter import pos,SCALES
from fractions import Fraction
from itertools import combinations
def label(r):
    return sum(sum(z)**2 for z in r)
def flat(r):
    return tuple(sorted(map(len,r))),tuple(sorted(i for j in r for i in j))
def tag(r):
    return sum(x*x for x in flat(r)[1])
def key(v,w):
    return tuple(sorted([v,w],key=lambda x:(flat(x),x)))
def pairs():
    E={}
    with open("F.cells") as f:
        for ln in f:
            v=list(map(int,ln.split()))
            l,k,h,j=v[:4]
            which=[i+1 for i,(p,b) in enumerate(SCALES) if pos(p-l,b-k) and pos(h-p,j-b)]
            if not which:continue
            it=iter(v[24:])
            def get():
                g=next(it)
                return tuple(sorted(tuple(next(it)for _ in range(next(it)))for j in range(g)))
            r=get()
            for _ in r:
                a=key(r,get())
                S=E.setdefault(tuple(map(flat,a)),{})
                S.setdefault(a,set()).update(which)
    return E
def run():
    E=pairs();wts={}
    for line in open('F.cert'):
        a,b,c,d=map(int,line.split());wts[a,b]=Fraction(c,d)
    w=lambda a:wts[tuple(sorted(map(label,a)))]
    out=[]
    for s in E.values():
        for a,b in combinations(s,2):
            if w(a)==w(b):continue
            if 1 not in s[a]|s[b] or 2 not in s[a]|s[b]:continue
            q=tuple((u,v)for u,v in zip(a,b) if u!=v)
            out.append((len(q),sum(sum(map(len,u))for u,v in q),-abs(w(a)-w(b)),q,a,b,s[a],s[b]))
    print('keys',len(E),'alternatives',len(out))
    for _,_,_,q,a,b,x,y in sorted(out)[:4]:
        print('different',*q)
        print('T',*map(tag,a),'R',*map(label,a),*map(label,b),'b',x,y,'wt',w(a),w(b))
if __name__=='__main__':
    run()

