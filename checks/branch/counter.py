"""Exact F obstruction to a single T-pair rule. No LP, no floating point.
Compile interval.cpp, use interval LC 3 F.cells 1 3 152002 0, then python counter.py F.cells
"""
from collections import Counter
import sys

SCALES=((356,-216),(360,-216))  # 4*(phi + tau^10), then 4 more

def pos(a,b):
    # Exact sign of a + b*phi.
    u=2*a+b
    if u*b>=0:return u+b>0
    return u*u>5*b*b if u>0 else u*u<5*b*b

def rowdata(filename,scales=None,flat=False):
    rows={}
    with open(filename) as f:
        for ln in f:
            v=list(map(int,ln.split()))
            if scales:
                l,k,h,j=v[:4]
                if not any(pos(p-l,q-k) and pos(h-p,j-q) for p,q in scales):continue
            it=iter(v[24:])
            def get():
                g=next(it)
                rows=[tuple(next(it) for _ in range(next(it)))for j in range(g)]
                return (tuple(sorted(map(len,rows))),tuple(sorted(t for w in rows for t in w)))
            t=[get() for j in range(v[24]+1)]
            assert next(it,None)==None
            if not flat:t=[sum(h*h for h in B) for A,B in t]
            rows.setdefault((t[0],tuple(sorted(t[1:]))),v[:24])
    return rows

def key(a,b):
    return (min(a,b),max(a,b))

def collapse(rows):
    # Every row has sum 1. An identical remainder after removing
    # k copies of x and k copies of y proves x=y, including k>1.
    parent={}
    def find(x):
        while x in parent:
            x=parent[x]
        return x
    def items(r):
        a,n=r
        return tuple(sorted(find(key(a,b)) for b in n))
    rounds=[]
    while True:
        old=len(parent)
        table={}
        for r in sorted(rows):
            s=items(r)
            for x,k in Counter(s).items():
                rest=list(s)
                for t in range(1,k+1):
                    rest.remove(x)
                    y=table.setdefault((t,tuple(rest)),x)
                    a,b=sorted((find(x),find(y)))
                    if a!=b:
                        parent[b]=a
        if len(parent)==old:break
        rounds.append(len(parent)-old)
    return find,items,rounds

def prove(rows,target):
    find,items,rounds=collapse(rows)
    keys={key(a,b) for a,n in rows for b in n}
    print("root rows, T-pair variables, merged classes:",len(rows),len(keys),len(set(map(find,keys))))
    print("merges each round:",rounds)
    base=(256,(256,256,256,256))
    assert base in rows and target in rows
    a=find((256,256))
    assert items(base)==(a,)*4
    assert items(target).count(a)==5
    print("4a = 1, where a = w(256,256)")
    for b in target[1]:
        print(key(target[0],b), "a" if find(key(target[0],b))==a else "-1/4")
    print("5a + x = 1 forces x = -1/4. Nonnegative weights are impossible.")

def verify_separate(rows,den,p):
    # Newly found, exact individual witnesses. Keys ordered by their first
    # occurrence in the sorted, reduced stars. No prescribed exterior data.
    find,items,_=collapse(rows)
    stars=sorted(set(items(r) for r in rows))
    keys={}
    for r in stars:
        for x in r:keys.setdefault(x,len(keys))
    nums=["0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz".index(x) for x in p]
    assert len(nums)==len(keys) and min(nums)>=1
    assert all(sum(nums[keys[x]] for x in items(r))==den for r in rows)
    print("scale-specific positive normalized weights, denominator",den,"rows",len(rows))

def even_all_flattened_degrees(filename):
    # Retain both the first-step multiset and the entire ungrouped
    # two-step multiset. This includes every endpoint moment at each level.
    rows=rowdata(filename,SCALES,True)
    find,items,rounds=collapse(rows)
    keys={key(v,w) for v,ne in rows for w in ne}
    print('Two scales, both full flattened levels',len(rows),len(keys),rounds)
    z=((4,)*4,(4,)*16)
    assert (z,(z,)*4) in rows
    a=find((z,z))
    T=lambda s:sum(x*x for x in s[1])
    for v,ne in rows:
        if T(v)!=624 or sorted(map(T,ne))!=[328,340,340,360,420,452]:continue
        if all((find(key(v,w))==a)==(T(w)!=452) for w in ne):
            print('Forced -1/4 on a labelled edge with T values 624 and 452')
            return
    raise AssertionError('No contradiction')

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Assertions required")
    print("Full interval")
    prove(rowdata(sys.argv[1]),(656,(360,368,440,440,464,636)))
    print("Two scales only")
    even_all_flattened_degrees(sys.argv[1])
    prove(rowdata(sys.argv[1],SCALES),(624,(328,340,340,360,420,452)))
    verify_separate(rowdata(sys.argv[1],SCALES[:1]),40,"A1J4G4GD7J16EF5J1C8AA5FD7J1E6I2H38C9BG48C2IAAE6J1I23H6EAA5FJ1J16EBIE888AG4IA2J5BED8F3CT1A5515142249a3C1GD1HH6HE3214121A3E3BB71J11J11G4MB18AG821BF2J1C3F2J24H1H1H1A9B58G32C2C6E1X431B6N9221I7K311C1632M66F291B2CAG99FA611A71AHK2E1K4HA1AI11CJ28DD81187D22D2221CE1A72721GD268CJ1G9115TA11A64141144119182911FOJCA2I2717411L2EE1P11111D1D2B217C1CC147121128AG2111E1CA95T11P8114455A18F1A32N111E1161FHVVS3151221661M13F3CA8154812A68A2156165Q1HHI4611E111TA1CG1R28F4HS5DG2151CAG99171AA157QA127A21J4A4E4IDAFEI88ACQ7E81171A212BFC1GC1C8CB")
    verify_separate(rowdata(sys.argv[1],SCALES[1:]),20,"511346829462112219173285519464911726117213773821928283764193782918255556491822835537649135119611611A7767117841B33412A149283715121619955AA12175191361514111A1111919911A11B11B1391222112B54857F411126A92152526698D13611313177172E2424543116196591981424111769B1117593529566517313131545B74132F83175115511354324415512624136415213211277265511919219194132127711133131512A14423391A648B3153626916117994671936157625157114311186997333")


