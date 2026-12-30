"""Run from the unzipped folder. Pass --global to include the interval test.
First compile scalar.cpp (C++17) into scalar.exe on Windows or scalar on Unix.
"""
from pathlib import Path
from subprocess import run
import sys,os
os.chdir(Path(__file__).resolve().parent)
full='--global' in sys.argv
def check(*args):
    run(list(args),check=True)
check(sys.executable,'-B','contacts.py')
check(sys.executable,'-B','switch.py')
check(sys.executable,'-B','compare.py',*(['--targets'] if full else []))
if full:
    exe=Path('scalar.exe' if os.name=='nt' else 'scalar').resolve()
    for i,tag,bounds,ans in [
        (6,'LLLCCC',(0,2,2,1),4),
        (7,'LCCC',(2,1,-6,6),6),
        (8,'LC',(-6,6,7,-2),6),
        (38,'LC',(2,2,6,0),4),
        (46,'LC',(1,3,152002,0),1),
        (48,'LC',(2,2,6,0),1)]:
        print('Testing interval for',i,flush=True)
        s=run([str(exe),tag,'3',str(i)+'.in',*map(str,bounds)],check=True,stdout=-1,text=True).stdout
        print(s,flush=True)
        a=next(t for t in s.splitlines() if ' absent ' in t)
        if int(a.split()[2].split('/')[0])!=ans:raise RuntimeError('D2')
        b=next(t for t in s.splitlines() if t.startswith('test 0:'))
        row=list(map(int,b.split(':')[1].split()))
        if row[3]!={6:2,7:2,8:4,38:3,46:1,48:1}[i]:raise RuntimeError('walk count')
        if row[4]!=ans:raise RuntimeError('moment')
print('Checks passed.')
