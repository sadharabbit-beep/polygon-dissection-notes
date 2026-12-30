"""Fivefold obstruction from the fourth-wave triangle. Python 3.10+.

No template, list of preselected sites, or data file. The four moves are
R: rotation by 144 deg, B: its inverse, C: S R S, D: its inverse.
A word here is read in order of application. RB means first R then B.
H_j are the five normalized side coordinates in the proof.
All integer pairs (p,q) represent p+q*phi, WITHOUT using floating point.

For Q and W use four vertices: their common parameter L=0 (collapse)
and each of the three corners at L=2-phi. For the direct Q variant
use two more simplices meeting at L=(2-phi)/5. Every test is affine.
"""
from collections import Counter

Z=(0,0); E=(1,0); F=(0,1)
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def mul(n,x):return (n*x[0],n*x[1])
def sub(x,y):return add(x,mul(-1,y))
def ph(x):return x[1],x[0]+x[1]
def sg(x):
    a,b=x
    u=2*a+b
    if u*b>=0:return int(u+b>0)-int(u+b<0)
    return (1 if u>0 else -1)*int(u*u>5*b*b)+(1 if u<0 else -1)*int(u*u<5*b*b)

def require(ok,msg):
    if not ok:raise ArithmeticError(msg)

def pos(values):
    # The three base weights are positive. Zero apex weight is allowed.
    signs=[sg(t) for t in values]
    return min(signs)>=0 and max(signs[1:])>0

M=(2,-1)
def triangle(L,r,t,scale=4):
    # H(q) times scale, r=xi, t=gamma. Inputs are also scaled.
    eta=sub(sub(L,r),t)
    return (sub(mul(scale,(1,2)),r),add(mul(scale,E),ph(t)),sub(mul(scale,F),eta),
            sub(mul(scale,(2,2)),add(add(r,ph(eta)),ph(ph(t)))),
            sub(mul(scale,(2,3)),add(add(ph(r),eta),ph(ph(t)))))

def mirror(q):return q[:1]+q[1:][::-1]
def update(g,q,scale=4):return tuple(val(g,i,q,scale) for i in range(5))
def samples():
    db=walk(I,'DB')
    l=mul(4,M)
    q=tuple(triangle(*args) for args in ((Z,Z,Z),(l,Z,Z),(l,l,Z),(l,Z,l)))
    start,A,U,_=(update(db,b) for b in q)
    average=tuple(add(add(x,y),add(r,s)) for x,y,r,s in zip(A,mirror(A),U,mirror(U)))
    require(all(a%4==b%4==0 for a,b in average),'scale')
    mid=tuple((a//4,b//4) for a,b in average)
    return q,(start,A,mirror(A),mid)

# A transform stores H_i(image)=H_(i+shift)(root)+offset_i.
I=(0,(Z,)*5)
f=[Z,F,E,(-1,0),(0,-1)]
steps='RBCD'
def walk(start,word):
    j,offs=start
    for k in word:
        b=-2 if k in 'RD' else 2
        offs=tuple(add(offs[(i+b)%5],mul(b//2,f[(i+b)%5] if k in 'RC' else f[i]))
                   for i in range(5))
        j=(j+b)%5
    return j,offs

def val(g,i,base,scale=4):
    shift,offs=g
    return add(base[(i+shift)%5],mul(scale,offs[i]))

def inside(g,bases):
    return all(pos([val(g,i,q) for q in bases]) for i in range(5))

def outside(g,bases):
    return any(pos([mul(-1,val(g,i,q)) for q in bases]) for i in range(5))

def fits(g,bases,allowed):
    require(inside(g,bases),'demand outside')
    for k in steps:
        v=walk(g,k)
        if k in allowed:require(inside(v,bases),'wanted seat not inside')
        else:require(outside(v,bases),'unexpected seat')

def construct():
    Q,W=samples()
    for j,(lo,hi) in enumerate([((3,0),(0,2)),((0,2),(2,1)),((2,1),(1,2)),
                                ((2,1),(1,2)),((0,2),(2,1))]):
        require(pos([sub(v[j],mul(4,lo)) for v in W]),'open box lower')
        require(pos([sub(mul(4,hi),v[j]) for v in W]),'open box upper')
    # Chain from q. Each row gives the actual neighbors before any deletions.
    for word,allowed in [('', 'CD'), ('DD','CD'), ('CCB','RB'), ('CCBBD','C')]:
        fits(walk(I,word),Q,allowed)
    print('PASS: fourth-wave triangle Q, four-step chain, and gap triangle W.')
    # On the orange side use xi+gamma<min(L,(M-L)/4). The two parameter
    # simplices have an apex at L=0 or L=M, a shared face at M/5.
    # Multiply by 20 temporarily to keep the vertices integral.
    for apex in [Z,mul(20,M)]:
        r=mul(4,M)
        qs=[triangle(l,x,t,20) for l,x,t in [(apex,Z,Z),(r,Z,Z),(r,r,Z),(r,Z,r)]]
        wvals=[update(walk(I,'DB'),v,20) for v in qs]
        for j,(lo,hi) in enumerate([((3,0),(0,2)),((2,1),(-1,3)),((2,1),(1,2)),
                                    ((2,1),(1,2)),((0,2),(2,1))]):
            require(pos([sub(v[j],mul(20,lo)) for v in wvals]),'orange lower')
            require(pos([sub(mul(20,hi),v[j]) for v in wvals]),'orange upper')
    print('PASS: direct use of q in Q, w=B D q, throughout the open interval.')
    rows={}
    def row(g,allowed,tag):
        require(g not in rows,'duplicate demand')
        fits(g,W,allowed)
        rows[g]=(tag,{walk(g,k) for k in allowed})
    row(I,steps,'w')
    # The two two-step blockages are mirror copies.
    for word,k in [('RD','CD'),('RDDB','R'),('CB','RB'),('CBBD','C')]:
        row(walk(I,word),k,word)
    # y=C^2 B w, G=D R.  The second identity joins the other central option.
    y=walk(I,'BCC')
    require(walk(y,'RD'*5)==y and walk(I,'RD'*5)==I,'G^5')
    require(walk(y,'RD'*3)==walk(I,'DRR'),'bridge')
    ring=set()
    for i in range(5):
        v=walk(y,'RD'*i)
        require(pos([sub(val(v,0,Wj),(4,0)) for Wj in W]),'low band')
        require(pos([sub((0,4),val(v,0,Wj)) for Wj in W]),'high band')
        for k,opts in [('B','RB'),('D','CD')]:
            for l in [1,3]:
                source=walk(v,k*l)
                row(source,opts,'G^%s %s'%(i,k*l))
                ring.update(rows[source][1])
    require(len(ring)==20,'ring size')
    require(walk(I,'B') in ring and walk(I,'D') in ring,'missing central alternatives')
    seats=set.union(*(edges for tag,edges in rows.values()))
    require(len(rows)==25 and len(seats)==24 and not set(rows)&seats,'25/24')
    print('PASS: fivefold return, two blocked central choices, and all open half-plane signs.')
    return rows

def matching_check(rows):
    # Every proper subfamily has a full assignment to distinct seats.
    graph={x:s for x,(label,s) in rows.items()}
    for skip in rows:
        take={}
        def augment(v,used):
            for t in graph[v]:
                if t in used:continue
                used.add(t)
                if t not in take or augment(take[t],used):
                    take[t]=v
                    return True
            return False
        require(all(augment(v,set()) for v in rows if v!=skip),'redundant demand')
    print('PASS: 25 demands, 24 seats. Row degree counts:',dict(Counter(map(len,graph.values()))))
    print('PASS: removing any one demand allows distinct seats for all remaining demands.')
    print('The theorem covers d* < d <= 1/(3 phi). Outside this interval see the note.')

if __name__=='__main__':
    matching_check(construct())

