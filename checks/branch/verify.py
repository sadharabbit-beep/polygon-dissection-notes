"""Standard-library driver. Compile the three C++ programs first, see README."""
import argparse,subprocess,sys,os
from pathlib import Path
here=Path(__file__).resolve().parent
os.chdir(here)
def exe(k):
    return str(here/(k+'.exe' if os.name=='nt' else k))
def run(*args):
    subprocess.run(list(map(str,args)),check=True)
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--full',action='store_true')
    parser.add_argument('--jobs',type=int,default=6)
    parser.add_argument('--keep',action='store_true')
    parser.add_argument('--verify-only',action='store_true',help='Use the raw balls already regenerated here for the six cut checks')
    args=parser.parse_args()
    if not __debug__:raise RuntimeError("Enable Python assertions.")
    run(exe('interval'),'LC',3,'F.cells',1,3,152002,0)
    run(sys.executable,'-B','counter.py','F.cells')
    run(sys.executable,'-B','verify_split.py')
    run(sys.executable,'-B','boundaries.py')
    if not args.full:return
    ranges={'A':('LLLCCC',0,2,2,1),'B':('LCCC',2,1,-6,6),
            'C':('LC',-6,6,7,-2),'D':('LC',7,-2,2,2),
            'E':('LC',2,2,6,0),'F':('LC',1,3,152002,0)}
    expected=[81139,22467,15813,254852,140429,453432]
    for j,(k,(order,*bounds)) in enumerate(ranges.items()):
        print('Group',k,flush=True)
        fn=[k+str(r)+'.bin' for r in (3,5)]
        if not args.verify_only:
            if any(Path(x).exists()for x in fn):raise RuntimeError('Use a fresh extraction folder or --verify-only')
            for r,file in zip((3,5),fn):
                run(exe('search'),order,r,file,*bounds)
        text=subprocess.run([exe('check'),k,fn[1],'5','5' if k=='F' else '4','1',str(args.jobs),'1','0'],
            check=True,stdout=subprocess.PIPE,text=True).stdout
        print(text,flush=True)
        assert 'graphs '+str(expected[j])+' failed 0 ' in text and ' miss 0 ' in text and ' error 0' in text
        if not (args.keep or args.verify_only):
            for x in fn:Path(x).unlink()
if __name__=='__main__':main()
