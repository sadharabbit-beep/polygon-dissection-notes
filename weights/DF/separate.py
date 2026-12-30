"""Verify six independent tables by structural labels and optional full cut scan. No optimisation library."""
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
from obstruction import name
def test():
    for k in reg:
        tab={}
        for line in open('local'+k+'.cert'):
            a,b,m,u,v=map(int,line.split())
            key=((a,b),m)
            assert key not in tab and v>0 and 0<=m<5
            tab[key]=F(u,v)
        e,rows=load(k)
        labs=[name(p,5)for p in e]
        assert set(labs)==set(tab)
        w=[tab[j]for j in labs]
        assert min(w)>F(9,10000) and max(w)<F(1,2)
        assert all(sum(w[j]for j in row)==1 for row in rows)
        with open(k+'shared.cap','w')as f:
            for x in w:print(x*1000000//1,file=f)
        print(k,'mod 5',len(tab),'keys',len(rows),'stars','min',min(w),float(min(w)),flush=True)
def main():
    if not __debug__:raise RuntimeError("Enable assertions.")
    parser=argparse.ArgumentParser()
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
    test()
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

