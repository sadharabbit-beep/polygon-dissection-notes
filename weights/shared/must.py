"""A one-type obstruction. Does not read the table or use any cut inequalities."""
from certify import load,merge
from collections import Counter
def check():
    lab={};rows=set()
    T=lambda d:sum(x*x for z in d[1]for x in z[1:])
    for k in 'ABCDEF':
        e,v=load(k)
        code=[]
        for p in e:
            t=tuple(sorted(map(T,p)))
            label=t if t==(360,624) else p
            code.append(lab.setdefault(label,len(lab)))
        for r in v:rows.add(tuple(sorted(code[j] for j in r)))
    r,_=merge(sorted(rows),len(lab))
    fourth={row[0] for row in r if len(row)==4 and len(set(row))==1}
    found=[row for row in r if len(row)==6 and any(j in fourth and c>=4 for j,c in Counter(row).items())]
    assert found
    print('Only (360,624) kept tied, forced weight 1/4 on at least four entries of a six-term equation.')
    print('Example compressed row',min(found),'quarter labels in this row',sorted(set(min(found))&fourth))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    check()

