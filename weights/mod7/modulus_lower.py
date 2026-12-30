from pathlib import Path
from certify import merge,load
from collections import Counter
def data():
    T=lambda d:sum(x*x for z in d[1]for x in z[1:])
    J=lambda d:sum(sum(z[1:])**2 for z in d[1])
    E={};V=set()
    for k in 'ABCDEF':
        name=k
        e,v=load(name)
        ids=[E.setdefault((tuple(sorted(map(T,p))),sum(map(J,p))),len(E))for p in e]
        for r in v:V.add(tuple(sorted(ids[j]for j in r)))
    rows,root=merge(sorted(V),len(E))
    assert len(E)==33046
    return list(E),rows,root
def test(m,eq):
    E,rows,root=eq
    n=max(root)+1;rep=list(range(n));lab={}
    def f(j):
        while rep[j]!=j:rep[j]=rep[rep[j]];j=rep[j]
        return j
    for j,(t,x)in zip(root,E):
        k=lab.setdefault((t,x%m),j)
        rep[f(k)]=f(j)
    r,root2=merge(sorted({tuple(sorted(f(j) for j in row))for row in rows}),n)
    return sorted(r),[root2[f(j)]for j in root]

proof=[(6448, -2), (6515, 2), (6517, -2), (6520, 2), (6543, 2), (6552, 6), (6557, -4), (6780, 2), (6788, -2), (6790, 2), (6791, 2), (6794, -2), (6807, -2), (6820, 2), (6829, -2), (6831, -2), (6833, -2), (6880, -6), (6886, 4), (11826, 6), (11828, -6), (11842, -2), (11843, 2), (11950, 2), (11952, -2), (11958, -2), (11960, 2), (11963, -2), (11965, 2), (13043, 2), (13044, -8), (13058, 2), (13060, 2), (13063, -6), (13067, 6), (13069, 2), (13151, -2), (13159, 2), (13160, -2), (13163, 2), (13173, 1), (13174, 4), (13175, 2), (13179, -2), (13274, -2), (13430, -2), (13447, 2), (13448, -2), (13458, -2), (13465, 2), (13466, -1), (13470, -1), (13496, 1), (13507, 2), (13518, -2), (13520, 2), (13521, 1), (13558, -1)]
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    eq=data();E,V,root=eq
    assert sorted(x for t,x in E if t==(360,624))==[4208,4280]
    r,_=test(72,eq)
    fourth={row[0]for row in r if len(row)==4 and len(set(row))==1}
    assert any(len(row)==6 and any(j in fourth and c>=4 for j,c in Counter(row).items())for row in r)
    print('m=72 impossible by 4a=1 and 4a+positive=1, hence every divisor impossible.')
    r,code=test(5,eq)
    coeff=Counter()
    assert sum(y for i,y in proof)==0
    for i,y in proof:
        for j in r[i]:coeff[j]+=y
    assert sorted(y for y in coeff.values()if y)==[2,2,4]
    print('m=5 impossible by 58 merged equations yielding 2x+2y+4z=0.')
    for j,c in coeff.items():
        if c:
            print(c, 'times label',j,'represented by',next(p for p,i in zip(E,code)if i==j))
    assert all(72%m==0 or m in [5,10]for m in [1,2,3,4,5,6])
    print('Conclusion: m >= 7.')

