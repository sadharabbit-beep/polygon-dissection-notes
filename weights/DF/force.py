from collections import Counter
from math import gcd
from heapq import heappush,heappop
def eliminate(A,b,n):
    active=[set()for i in range(n)]
    for i,row in enumerate(A):
        for j in row:
            if j<n:active[j].add(i)
    pq=[]
    def schedule(j):
        if j<n and active[j]:heappush(pq,(len(active[j]),j))
    for j in range(n):schedule(j)
    ret=[]
    while pq:
        t,j=heappop(pq)
        if len(active[j])!=t:continue
        i=min(active[j],key=lambda i:(abs(A[i][j])!=1,len(A[i]),abs(A[i][j]),i))
        row=A[i];v=row.pop(j);ret.append((j,v,b[i],row));A[i]=None
        touched=set(row)
        for k in row:
            if k<n:active[k].remove(i)
        active[j].remove(i)
        for x in sorted(active[j]):
            u=A[x].pop(j)
            g=gcd(u,v)
            l,r=v//g,u//g
            a=A[x];touched.update(a)
            if l!=1:
                for k in a:a[k]*=l
            b[x]=b[x]*l-b[i]*r
            for k,coef in row.items():
                d=a.get(k,0)-r*coef
                if d:
                    a[k]=d
                    if k<n:active[k].add(x)
                else:
                    del a[k]
                    if k<n:active[k].remove(x)
            if not a:assert not b[x]
            else:
                z=gcd(b[x],*a.values())
                if z>1:
                    b[x]//=z
                    for k in a:a[k]//=z
        active[j].clear()
        for k in touched:schedule(k)
    return ret,[(a,t)for a,t in zip(A,b) if a]
from obstruction import *
from fractions import Fraction as F
def projected(k,mod):
    if mod==-1:
        e,v=load(k);rows=[tuple(sorted(t))for t in v]
        code={name(p,5):i for i,p in enumerate(e)}
        n=len(e)
    else:
        rows,g,src=stars(k,mod)
        n=len(set(g.values()))
        code={(t,s%5):j for (t,s),j in g.items()}
    cols=[code[((396,433),2)]]
    if k=='F':cols.append(code[((420,604),1)])
    A=[dict(Counter(row))for row in rows]+[{j:1,n+i:-1}for i,j in enumerate(cols)]
    _,res=eliminate(A,[1]*len(rows)+[0]*len(cols),n)
    return [(tuple(row.get(n+j,0)for j in range(len(cols))),b)for row,b in res]
if __name__=='__main__':
    for mod in [5,-1,100000]:
        for k in 'DF':
            print(mod,k,projected(k,mod),flush=True)

