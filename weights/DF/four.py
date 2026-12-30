from force import eliminate,Counter
from certify import merge
from witness import pos,read
import sys
def read_cells(fn,targets,m=5):
    data=[set()for _ in targets]
    for i,line in enumerate(open(fn),1):
        a,b,c,d=map(int,line.split(maxsplit=4)[:4])
        J=[j for j,(u,v) in enumerate(targets)if pos(u-a,v-b) and pos(c-u,d-v)]
        if not J:continue
        row=tuple(sorted((t,sum(p)%m)for t,p,h,bounds in read(line)))
        for j in J:data[j].add(row)
    return data
def proj(rows,k):
    g={}
    A=[tuple(sorted(g.setdefault(t,len(g))for t in row))for row in sorted(rows)]
    r,f=merge(A,len(g))
    n=len(set(f))
    if ((396,433),2) not in g:return []
    cols=[f[g[((396,433),2)]]]
    if k=='F':
        if ((420,604),1)not in g:return []
        cols.append(f[g[((420,604),1)]])
    A=[dict(Counter(row))for row in r]+[{j:1,n+i:-1}for i,j in enumerate(cols)]
    _,res=eliminate(A,[1]*len(r)+[0]*len(cols),n)
    return list(set((tuple(row.get(n+j,0)for j in range(len(cols))),b)for row,b in res))
def main():
    if not __debug__:raise RuntimeError('Enable assertions.')
    D=[(-8,8),(-176,112)]
    F=[(20,-8),(12,0)]
    for fn,k,tc,expected in [(sys.argv[1],"D",D,(4,)),(sys.argv[2],"F",F,(4,-2))]:
        rows=set.union(*read_cells(fn,tc))
        print(k,'scales',tc,'stars',len(rows))
        p=proj(rows,k);print('exact projection',p)
        assert any(b and r==tuple(b*j for j in expected) for r,b in p)
    print('D forces 4w=1. F forces 4w-2x=1. A common mod 5 rule forces x=0.')
if __name__=='__main__':main()

