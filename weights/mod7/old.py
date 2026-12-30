"""Verify a common table by structural labels and optional full cut scan. No optimisation library."""
from certify import load
from fractions import Fraction as F
from collections import Counter
import sys, os, argparse, subprocess
from pathlib import Path
here=Path(__file__).resolve().parent
os.chdir(here)
def exe(k):
    return str(here/(k+'.exe' if os.name=='nt' else k))
reg={'A':('LLLCCC',0,2,2,1),'B':('LCCC',2,1,-6,6),
     'C':('LC',-6,6,7,-2),'D':('LC',7,-2,2,2),
     'E':('LC',2,2,6,0),'F':('LC',1,3,152002,0)}
expect=[81139,22467,15813,254852,140429,453432]
def run(*a):
    subprocess.run(list(map(str,a)),check=True)
def test(cert):
    T=lambda d:sum(x*x for z in d[1] for x in z[1:])
    data={k:load(k) for k in reg}
    labels=sorted(set(t for e,v in data.values()for t in e))
    idx={p:i for i,p in enumerate(labels)}
    w={};group={}
    J=lambda d:sum(sum(z[1:])**2 for z in d[1])
    table={};used=set();nr=0
    for line in open(cert):
        a,b,num,den,*tail=map(int,line.split())
        assert 0<a<=b and den>0 and len(tail)%2==0
        t=a,b
        x=F(num,den);assert F(9,10000)<x<F(1,2)
        part=group.setdefault(t,set());assert x not in part
        part.add(x);nr+=1
        for pair in list(zip(tail[::2],tail[1::2])) or [None]:
            key=t,pair
            assert key not in table
            table[key]=x
    for p in labels:
        t=tuple(sorted(map(T,p)))
        key=(t,None) if len(group[t])==1 else (t,tuple(sorted(map(J,p))))
        w[p]=table[key];used.add(key)
    assert used==set(table)
    # Check that a single residue can choose among the subtypes.
    residues={}
    for p in labels:
        t=tuple(sorted(map(T,p)))
        if len(group[t])==1:continue
        h=sum(map(J,p))%43
        assert residues.setdefault((t,h),w[p])==w[p]
    sums=[(tuple(sorted(map(T,p))),sum(map(J,p)),w[p])for p in labels]
    for modulus in range(1,43):
        seen={}
        assert any(seen.setdefault((t,s%modulus),q)!=q for t,s,q in sums)
    print('For this fixed table, the least working modulus for sum J is 43.')
    stars=set()
    for k,(e,v) in data.items():
        for row in v:
            assert sum(w[e[j]] for j in row)==1
            stars.add(tuple(sorted(idx[e[j]] for j in row)))
        with open(k+'shared.cap','w') as out:
            for p in e:print(w[p]*1000000//1,file=out)
    assert (len(labels),len(group),len(stars))==(33084,31124,34101)
    assert min(w.values())>=F(465,100000) and nr==31191
    spl={k:len(s)for k,s in group.items()if len(s)>1}
    print('D2',len(labels),'T',len(group),'stars',len(stars),'min',min(w.values()),float(min(w.values())))
    print('split types',len(spl),'sizes',sorted(Counter(spl.values()).items()),'extra',sum(spl.values())-len(spl),'table size',sum(map(len,group.values())))
    print('split list',sorted(spl.items()),flush=True)
    return spl
def main():
    if not __debug__:raise RuntimeError("Enable assertions.")
    parser=argparse.ArgumentParser()
    parser.add_argument('--cert',default='shared.cert')
    parser.add_argument('--full',action='store_true')
    parser.add_argument('--reuse',type=Path)
    parser.add_argument('--jobs',type=int,default=8)
    args=parser.parse_args()
    if args.full:
        for k,(order,*bounds)in reg.items():
            if args.reuse:
                file=args.reuse/(k+'3.bin')
            else:
                file=Path(k+'3.bin')
                if file.exists():raise RuntimeError('Please use a fresh extraction directory')
                run(exe('search'),order,3,file,*bounds)
            run(exe('rows'),k+'-regen.rows',file)
            e1,r1=load(k+'-regen');e2,r2=load(k)
            assert set(e1)==set(e2)
            ei={p:i for i,p in enumerate(e2)}
            assert {tuple(sorted(ei[e1[j]]for j in r))for r in r1}=={tuple(sorted(r))for r in r2}
    test(args.cert)
    if not args.full:return
    total=0
    for j,(k,(order,*bounds))in enumerate(reg.items()):
        print('Group',k,flush=True)
        if args.reuse:
            file=args.reuse/(k+'5.bin')
        else:
            file=Path(k+'5.bin')
            if file.exists():raise RuntimeError('Please use a fresh extraction directory')
            run(exe('search'),order,5,file,*bounds)
        text=subprocess.run([exe('checker'),k+'shared',str(file),str(args.jobs)],check=True,stdout=subprocess.PIPE,text=True).stdout
        print(text,flush=True)
        assert 'graphs '+str(expect[j])+' failed 0 'in text and ' miss 0 'in text
        total+=int(text.split(' tests ')[-1].split()[0])
    print('full verification passed, graphs',sum(expect),'tests',total)
    assert total==77154596
if __name__=='__main__':main()

