"""Only unweighted neighbourhoods are used."""
from certify import load,merge
from collections import Counter
def name(p,m):
    t=tuple(sorted(sum(n*n for z in d[1]for n in z[1:]) for d in p))
    w=sum(sum(z[1:])**2 for d in p for z in d[1])
    return t,w%m
def stars(g,m):
    labels={};r=set();source={}
    for k in g:
        e,v=load(k)
        names=[name(p,m)for p in e]
        ids=[labels.setdefault(x,len(labels))for x in names]
        for row in v:
            t=tuple(sorted(ids[i]for i in row))
            r.add(t);source.setdefault(t,(k,[names[i]for i in row]))
    R,f=merge(sorted(r),len(labels))
    return sorted(R),{t:f[i] for t,i in labels.items()},{tuple(sorted(f[i]for i in row)):p for row,p in source.items()}
def check():
    if not __debug__:raise RuntimeError('Enable assertions.')
    r,code,src=stars("F",72)
    quarter={row[0]for row in r if len(row)==4 and len(set(row))==1}
    assert any(any(x in quarter and c>=4 for x,c in Counter(row).items())for row in r if len(row)>4)
    print("F only: every divisor of 72 fails, including 1,2,3,4,6.")
    r,code,src=stars("DF",5)
    a=code[((256,256),3)];b=code[((393,604),2)];c=code[((328,604),2)];x=code[((420,604),1)]
    assert len({a,b,c,x})==4
    s1,s2,s3=(tuple(sorted(s))for s in [(a,)*4,(a,a,a,b,c,x),(a,a,b,b,c,c)])
    for s in (s1,s2,s3):
        assert s in r
        print('After merging',s,'from',src[s])
    left=Counter(s2+s2);left.subtract(s1+s3)
    assert +left==Counter({x:2})and not -left
    print('Twice row 2 minus rows 1 and 3 forces 2x=0, with x=w(420,604;1).')
if __name__=='__main__':check()

