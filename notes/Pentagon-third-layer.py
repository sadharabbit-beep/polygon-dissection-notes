"""第三圈極值的閉式計算。只用整數算 Z[φ]，不抽樣尺度、位置或格圖。"""
from dataclasses import dataclass
from functools import total_ordering

@total_ordering
@dataclass(frozen=True)
class Z:
    a:int=0
    b:int=0
    def __add__(self,v):
        return Z(self.a+v.a,self.b+v.b)
    def __neg__(self):
        return Z(-self.a,-self.b)
    def __sub__(self,v):
        return self+-v
    def __mul__(self,v):
        a,b,c,d=self.a,self.b,v.a,v.b
        return Z(a*c+b*d,a*d+b*c+b*d)
    def __lt__(self,v):
        u=self-v
        x,y=2*u.a+u.b,u.b
        if y==0: return x<0
        if y<0: return x<0 or x*x<5*y*y
        return x<0 and x*x>5*y*y
    def __str__(self):
        a,b=self.a,self.b
        if not b:return str(a)
        return (str(a) if a else '')+('+' if b>0 and a else '-' if b<0 else '')+('' if abs(b)==1 else str(abs(b)))+'φ'
    def __float__(self):
        return self.a+self.b*((1+5**.5)/2)

F=Z(0,1)
t=F-Z(1)
R=F+F-Z(1)
H=F+Z(1)
T=F+F
A=F+Z(2)
B=T+Z(1)
C=T+F
LEVELS=(F,Z(2),R,H,Z(3),T,A,B,C)
# Middle step -0. Tuples give the nontrivial depth requirements (index,level).
types={
  '11':[(0,T)],'12':[(0,H),(1,T)],'13':[(1,H)],'14':[],
  '22':[(0,Z(2)),(1,C)],'23':[(1,B),(2,H)],
  '24':[(1,R),(2,Z(2))],'33':[(1,A),(2,B)],
  '34':[(2,A)],'44':[(2,Z(3)),(3,R)]}
def check_types():
    # Verify the table directly by the projections, including accessibility of a parent.
    f=[Z(),F,Z(1),Z(-1),-F]
    for key,conditions in types.items():
        a,c=map(int,key)
        end=lambda i:f[(a-i)%5]+f[(c-i)%5]-f[-i]
        d=[max(F,end(i)) for i in range(5)]
        assert [(i,e) for i,e in enumerate(d) if e>F]==conditions
        assert any(all(f[(k-i)%5]-f[-i]<=d[i] for i in range(5)) for k in [a,c])
def layers():
    # At contact set q0=x, q4=e. Solve q_i>=v for b. None means impossible.
    ans=[None]*51
    for x in LEVELS:
        for e in LEVELS:
            def price(i,v):
                if i in (0,4):return Z() if (x if i==0 else e)>=v else None
                if i==1:return Z(2)+t*(v+e-t*x)
                if i==3:return Z(2)+t*(v+x-t*e)
                return Z(2)+t*t*t*(F*v+x+e)
            base=max(price(i,F) for i in range(5))
            vals=[]
            for j in range(5):
                for row in types.values():
                    terms=[price((i+j)%5,v) for i,v in row]
                    if None not in terms:vals.append(max([base]+terms))
            for k,v in enumerate(sorted(vals),1):
                if ans[k] is None or v<ans[k][0]: ans[k]=(v,x,e)
    return ans

def jumps():
    check_types()
    ans=layers()
    out=[]
    for k,(v,x,e) in enumerate(ans[1:],1):
        if k==50 or ans[k+1][0]!=v:
            q=[x,F*(v-Z(2))+t*x-e,t*(F*F*F*(v-Z(2))-x-e),F*(v-Z(2))+t*e-x,e]
            assert min(q)>=F
            assert all(q[i-1]+q[(i+1)%5]==F*(v-Z(2))+t*q[i] for i in range(5))
            assert k==sum(all(q[(i+j)%5]>=limit for i,limit in row) for row in types.values() for j in range(5))
            out.append((v,k,q))
    assert all(u[0]<v[0] for u,v in zip(out,out[1:]))
    return out
def cross_check():
    # 另一種計算。三個接觸面決定五個深度。用格步直接走，逐點去重，
    # 不使用上面的十列計數式或兩面排序式。接觸值的 >= 表示右極限。
    from itertools import product
    f=[Z(),F,Z(1),Z(-1),-F]
    best=[None]*51
    for x,e,z in product(LEVELS,repeat=3):
        q=[x,x+t*(z-e),z,e+t*(z-x),e]
        if min(q)<F: continue
        b=Z(2)+t*t*t*(x+e+F*z)
        seen=set()
        for a in range(5):
            for j in range(5):
                if j==a:continue
                remain=[q[i]-f[(a-i)%5]+f[(j-i)%5] for i in range(5)]
                if min(remain)<Z():continue
                for c in range(5):
                    if c!=j and all(remain[i]>=f[(c-i)%5] for i in range(5)):
                        seen.add((j,min(a,c),max(a,c)))
        for k in range(1,len(seen)+1):
            if best[k] is None or b<best[k]:best[k]=b
    assert best[1:]==[v for v,x,e in layers()[1:]]
    return True
def gaps(seq):
    powers={}
    val=Z(1)
    for i in range(1,8):
        val=val*t
        powers[val]=i
    return [powers[w-v] for (v,_,_),(w,_,_) in zip(seq,seq[1:])]
if __name__=='__main__':
    from collections import Counter
    import sys
    if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding="utf-8")
    seq=jumps()
    for v,k,q in seq:
        print(f'{str(v):>8} {float(v):.7f}  {k:2d}  '+', '.join(map(str,q)))
    print('gap exponents:',gaps(seq))
    print('gap counts:',sorted(Counter(gaps(seq)).items()))
    if '--check' in sys.argv:
        if not __debug__:raise RuntimeError('Please enable Python assertions.')
        if cross_check():print('Both formulas agree at all 50 ranks.')

