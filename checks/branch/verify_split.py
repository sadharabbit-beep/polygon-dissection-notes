"""Two-scale separation, Python 3 standard library only."""
from collision import *
from collections import Counter
def dataset():
    E={};R=set();flatsets={}
    with open("F.cells") as f:
        for ln in f:
            v=list(map(int,ln.split()))
            l,k,h,j=v[:4]
            if not any(pos(p-l,b-k) and pos(h-p,j-b) for (p,b) in SCALES):continue
            it=iter(v[24:])
            def get():
                g=next(it)
                return tuple(sorted(tuple(next(it)for _ in range(next(it)))for j in range(g)))
            r=get()
            codes=[key(r,get()) for _ in r]
            row=tuple(sorted(E.setdefault(c,len(E)) for c in codes))
            R.add(row)
    for a,b in E.items():flatsets.setdefault(tuple(map(flat,a)),[]).append(b)
    return list(E),sorted(R),[s for s in flatsets.values() if len(s)>1]
def buckets(data):
    E,R,_=data
    t=[tuple(sorted(map(tag,c)))for c in E]
    group={}
    for i,q in enumerate(t):group.setdefault(q,[]).append(i)
    keys={p:j for j,p in enumerate(group)}
    codes=[keys[p]for p in t];anchor=keys[(256,256)]
    def lifted(s):
        ids=codes[:]
        for i in s:ids[i]=len(keys)
        return sorted(set(tuple(sorted(ids[i]for i in row))for row in R))
    def impossible(rows):
        root=list(range(len(keys)+1))
        def find(i):
            while root[i]!=i:i=root[i]
            return i
        assert (anchor,)*4 in rows
        while True:
            pairs={};changes=0
            for row in rows:
                z=tuple(sorted(map(find,row)))
                if len(row)>4 and z.count(find(anchor))>=4:return True
                for j,x in enumerate(z):
                    if j>0 and x==z[j-1]:continue
                    k=j
                    while k<len(z) and z[k]==x:
                        k+=1
                        a=find(x);b=find(pairs.setdefault((k-j,z[:j]+z[k:]),x))
                        if a!=b:root[max(a,b)]=min(a,b);changes+=1
            if not changes:return False
            rows=sorted(set(tuple(sorted(map(find,r)))for r in rows))
    for k,l in group.items():
        for i in range(1,1<<(len(l)-1)):
            s=tuple(x for j,x in enumerate(l) if (i>>j)&1)
            yield k,s,lifted(s),impossible(lifted(s))

def certified(E,R,path,lo,hi,signal):
    num={}
    for line in open(path):
        x,y,i,p,q=map(int,line.split())
        assert 0<p<q and (x,y,i) not in num
        num[x,y,i]=Fraction(p,q)
    def code(c):
        a,b=sorted(map(tag,c))
        return a,b,int((a,b)==(lo,hi) and signal in (label(c[0]),label(c[1])))
    ids=list(map(code,E))
    assert set(num)==set(ids) and len(num)==1681
    assert all(sum(num[ids[i]]for i in row)==1 for row in R)
    assert sum(t[:2]==(lo,hi) for t in ids)==2
    print('Exact solution',path,len(num),'split weights',num[lo,hi,0],num[lo,hi,1])
    if lo==360:
        for c,t in zip(E,ids):
            if t[:2]==(lo,hi):
                y=next(s for s in c if tag(s)==360)
                print('  T 360, branch sums',sorted(map(sum,y)),'square sum',label(y))
def verify():
    if not __debug__:raise RuntimeError("Do not disable assertions")
    data=dataset()
    E,R,_=data
    assert len(E)==1807 and len(R)==2078
    print('Distinct full edge and vertex keys',len(E),len(R))
    certified(E,R,'single.txt',360,624,1872)
    certified(E,R,'other.txt',353,634,2340)
    count=0;possible=[]
    for p,s,rows,flag in buckets(data):
        count+=1
        if not flag:possible.append(p)
    print('One-key splits considered',count,'surviving',possible)
    assert count==138 and sorted(possible)==[(353,634),(360,624)]
if __name__=='__main__':verify()

