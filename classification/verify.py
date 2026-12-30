"""Recompute all finite statements of Pentagon-classification.md from scratch.
Python 3.10+ standard library, 64-bit C++17 with OpenMP, e.g. GCC or MSVC.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse, os, re, shutil, subprocess, sys

BASE = Path(__file__).resolve().parent
# Reduction, lower pair, upper pair, cut radius, star, ball count, test count
CASES = {
    "A": ("LLLCCC",0,2,2,1,4,1,81139,8650149),
    "B": ("LCCC",2,1,-6,6,4,0,22467,2852774),
    "C": ("LC",-6,6,7,-2,4,1,15813,1674588),
    "D": ("LC",7,-2,2,2,4,1,254852,26282661),
    "E": ("LC",2,2,6,0,4,1,140429,10011262),
    "F": ("LC",1,3,152002,0,5,1,453432,28173206)
}
def check(x,what):
    if not x:raise ValueError(what)
def run(*args):
    print(">",*args,flush=True)
    out=subprocess.run(list(map(str,args)),check=True,stdout=subprocess.PIPE).stdout.decode("utf-8","replace")
    print(out,flush=True)
    return out
def build(name):
    exe=Path.cwd()/(name+(".exe" if os.name=="nt" else ""))
    src=BASE/(name+".cpp")
    if shutil.which("cl") and not os.environ.get("CXX"):
        run("cl","/nologo","/O2","/std:c++17","/EHsc","/DNOMINMAX","/openmp",src,"/Fe:"+str(exe))
    else:
        run(os.environ.get("CXX","g++"),"-std=c++17","-O3","-fopenmp","-DNOMINMAX",src,"-o",exe)
    return exe
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cases",default="ABCDEF",help="letters of cases to check")
    p.add_argument("--jobs",default=4,type=int)
    p.add_argument("--skip-lemmas",action="store_true",help="partial verification only")
    p.add_argument("--examples",action="store_true",help="also verify five explicit dissections")
    a=p.parse_args()
    check(a.jobs>0 and set(a.cases)<=set(CASES),'invalid options')
    if not a.skip_lemmas:
        for f in ["necessary.py","paths.py","eight.py"]:
            run(sys.executable,"-B",BASE/f)
        run(build("bypass"))
        o=run(build("outer"),25)
        check("bypass 3:36" in o and max(map(int,re.findall(r"far=(\d+)",o)))<=40,"outer checks")
    if a.cases:
        search,scan=build("search"),build("scan")
        for key in a.cases:
            order,la,lb,ha,hb,rad,star,n,t=CASES[key]
            file=Path.cwd()/"balls.bin"
            s=run(search,order,5,file,la,lb,ha,hb)
            check(int(re.search(r"far (\d+)",s)[1])<=47,"query radius")
            check(int(re.findall(r"sigs (\d+)",s)[-1])==n,"neighborhood count")
            for i,(k,c,m,b) in enumerate(re.findall(r"maxpath=(\d+) maxcluster=(\d+) cycled=(\d+) loops=(\d+)",s)):
                j=order[:i].count("C")
                check(int(k)<=(4 if not j else 2) and int(b)==0,"long chain or cycle")
                check(int(c)<=[20,20,3,2][j] and int(m)<=(20 if j==1 and key in "AB" else 0),"cluster")
            for ext in [".typ",".w"]:
                shutil.copyfile(BASE/(key+ext),key+ext)
            s=run(scan,key,file,5,rad,1,a.jobs,star,0)
            check(f"graphs {n} failed 0 tests {t} " in s and " miss 0 " in s,"flow check")
            file.unlink()
            print("PASS",key,flush=True)
    if a.examples:run(sys.executable,"-B",BASE/"examples"/"verify.py")
    if set(a.cases)==set(CASES) and not a.skip_lemmas:
        print("PASS: all finite checks for the classification")
    else:print("PASS: selected checks only")

if __name__=="__main__":
    prev=Path.cwd()
    with TemporaryDirectory() as d:
        os.chdir(d)
        try:main()
        finally:os.chdir(prev)

