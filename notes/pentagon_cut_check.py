"""Unit propagation and necessary cut budgets for the 144-degree pentagon.
Parts I and II reproduce the earlier pentagon_propagation.py. Part III
tests the full interval of forced regions, then tabulates the arithmetic
lower bounds. It never needs the coordinates of a completed dissection.
Run with Python 3.10 or later. No packages or input files needed.

Setup and scope
---------------
z = exp(2 pi i/5), phi = (1+sqrt(5))/2, h = phi/2, s = sin(pi/5).
Use a pentagon with vertices a*z**j and the fixed maps S(x)=conjugate(x),
R(x)=z**2*(x-i*s). In unit circumradius coordinates the pivot is d*z
where d=(phi-1)/(2a). Four copies T, RT, ST, SRT must cover exactly once
away from edges. Disconnected templates are allowed. No template is read.

For a generic point the partner in the paired copy must be one of
R, inverse(R), SRS, S inverse(R) S applied to that point. Each permitted
pair forces its mirror. The simultaneous deletion rule is ordinary unit
propagation for exactly one incident edge (at least one and pairwise at most
one), with no extra clauses. Start symmetrically and the mirror is automatic.
Neither membership on seams nor other encodings of SAT are being tested.

Geometry used by the exact sweep
--------------------------------
D_j(x) = (a*h + Re(z**(-j)*x))/s**2. Inside iff every D_j>0.
Each open cell consists of five lower and five upper bounds. For a fixed
a, the half-planes have just five normal axes. By planar Helly, nonemptiness
is decided by pairs and triples. Opposing normals give the pair tests.
The only other obstructions, up to cyclic order and overall sign, are
  D_(j-1) + D_(j+1) - (phi-1)*D_j = 2*a*phi
  D_j + D_(j+1) + phi*D_(j+3) = 2*a*phi**3.
These exhaust the positive dependencies of three normals (ten triples of
axes, with two choices of sign). Applying the lower bounds in each identity
gives the open parameter interval in proj(). Boundary lines have zero area
at EVERY fixed a. The algorithm never samples the parameter or the plane.
All comparisons use integer pairs in Z[phi]. Floating point is for display.

Part I follows the forced pairs until no further move is forced. Each new
round removes both endpoints, or reports no partner / competing forced
claims. A parameter already contradicted can be ignored thereafter. For
convenience such slices are processed too. Their later results cannot
change the cumulative failure set. Part II uses *one* additional Boolean
decision on a finite obstruction, then plain unit propagation in both
branches. Exclusion does not prove attainability of the endpoint.

Source for the 144-degree setup, geometric upper bound, and 22/26 point
partner obstructions: Cinna Davis and OpenAI Codex, https://itsdavis.com/
https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md
Here the points are regenerated as walks based at the binary decision.
The continuous sweep, pivot choices and branch checks are separate tests.
"""
from itertools import combinations
from functools import lru_cache
from collections import Counter


# Arithmetic in Z[phi]. A threshold for the parameter encodes 2*a.
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def neg(x):return (-x[0],-x[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def phi(x):return (x[1],x[0]+x[1])
def tau(x):return (x[1]-x[0],x[0])
def approx(x):return x[0]+1.618033988749895*x[1]
def sign(x):
    a,b=x
    u=2*a+b
    if u*b>=0:return (u+b>0)-(u+b<0)
    t=u*u-5*b*b
    return (1 if u>0 else -1)*((t>0)-(t<0))
def gt(x,y):return sign(sub(x,y))>0
def mx(x,y):
    if x is None:return y
    if y is None:return x
    return x if gt(x,y) else y
def mn(x,y):
    if x is None:return y
    if y is None:return x
    return y if gt(x,y) else x
Z=(0,0); O=(1,0); F=(0,1)
# A region is the conjunction d_j>p[j], -d_j>p[j+5]. None means no bound.
P=(Z,)*5+(None,)*5

@lru_cache(maxsize=100000)
def proj(p):
    lo,hi=Z,None
    for j in range(5):
        if p[j] is not None and p[j+5] is not None and sign(add(p[j],p[j+5]))>=0:return None
    for s in (0,5):
        for j in range(5):
            u,v,w,m=p[s+j],p[s+(j+1)%5],p[s+(j+3)%5],p[5-s+j]
            if u is not None and v is not None and w is not None:
                t=tau(tau(tau(add(add(u,v),phi(w)))))
                if s==0:lo=mx(lo,t)
                else:hi=mn(hi,neg(t))
            l=p[s+(j-1)%5]
            if l is not None and v is not None and m is not None:
                t=tau(add(add(l,v),tau(m)))
                if s==0:lo=mx(lo,t)
                else:hi=mn(hi,neg(t))
    if hi is None or gt(hi,lo):return lo,hi
    return None
def half(p,i,x):
    if x is None or (p[i] is not None and not gt(x,p[i])):return p
    return p[:i]+(x,)+p[i+1:]
def cap(p,q):
    r=tuple(map(mx,p,q))
    return r if proj(r) else None
def split(p,q):
    # Returns p intersect q and partitions the remainder, disregarding faces
    if cap(p,q) is None:return None,[p]
    out=[]
    for i,x in enumerate(q):
        t=half(p,i,x)
        if t is p:continue
        r=half(p,(i+5)%10,neg(x))
        if proj(r):out.append(r);p=t
    return p,out
def minus(ps,qs):
    for q in qs:
        ps=[r for p in ps for r in split(p,q)[1]]
        if not ps:break
    return ps

# map 0=R, 1=R^-1, 2=SRS, 3=SR^-1 S
def mirror(p):
    return tuple(p[s+(-i)%5] for s in (0,5) for i in range(5))
def move(p,k):
    if k>=2:return mirror(move(mirror(p),k-2))
    w=(Z,F,O,neg(O),neg(F))
    def one(s,i):
        j=(i-2)%5 if k==0 else (i+2)%5
        b=p[s+j]
        if b is None:return None
        f=w[j] if k==0 else w[i]
        return sub(b,f) if (s==0)==(k==0) else add(b,f)
    return tuple(one(s,i) for s in (0,5) for i in range(5))
def inv(p,k):return move(p,k^1)
def partition(ps,deleted,first):
    for k in range(4):
        qs=[inv(q,k) for q in deleted]
        out=[]
        for p,ks in ps:
            if not ks&(1<<k):out.append((p,ks));continue
            if first:
                good,bad=split(p,inv(P,k))
                out.extend((r,ks^(1<<k)) for r in bad)
                if good:out.append((good,ks))
            else:
                keep=[p]
                for q in qs:
                    rem=[]
                    for r in keep:
                        bad,good=split(r,q)
                        if bad:out.append((bad,ks^(1<<k)))
                        rem+=good
                    keep=rem
                    if not keep:break
                out.extend((r,ks) for r in keep)
        ps=out
    return ps

def demand(test, message):
    if not test:
        raise ArithmeticError(message)


def waves():
    """Synchronously delete all forced pairs, working for all 2*a>0."""
    ps = [(P, 15)]
    deleted = []
    for t in range(5):
        ps = partition(ps, deleted, t == 0)
        leaves = [(p, k.bit_length()-1) for p, k in ps if k.bit_count() == 1]
        failures = [p for p, k in ps if k == 0]
        mates = [(move(p, k), k) for p, k in leaves]
        for (p, i), (q, j) in combinations(mates, 2):
            if i != j:
                intersection = cap(p, q)
                if intersection:
                    failures.append(intersection)
        yield ps, leaves, mates, failures
        deleted = [p for p, k in leaves + mates]
        targets = [p for p, k in mates]
        ps = [(r,k) for p,k in ps if k.bit_count() >= 2
              for r in minus([p], targets)]


def prove_union(boxes, expected):
    """The union of open intervals is exactly (0, expected), no missing endpoints."""
    spans = set(proj(p) for p in boxes)
    end = Z
    for low, high in spans:
        demand(high is not None and not gt(high, expected), "excess interval")
        if low == Z:
            end = mx(end, high)
    while gt(expected, end):
        old = end
        for low, high in spans:
            if gt(end, low):
                end = mx(end, high)
        demand(gt(end, old), "gap between open intervals")
    demand(end == expected, "incorrect cutoff")


def check_sweep():
    print('PART I    end of open failure interval in 2a, and lower cutoff in d')
    thresholds = [(2,0), (-1,2), (-4,4), (-7,6), (3,0)]
    failed = []
    for k,(ps,leaves,mates,fs) in enumerate(waves(), 1):
        if k == 1:
            prove_union([p for p,m in ps if not m], thresholds[0])
            print('wall    ', thresholds[0], '  d > %.12f' % (approx((-1,1))/2))
        failed.extend(fs)
        limit = thresholds[min(k,4)]
        prove_union(failed, limit)
        print('round', k, limit, '  d > %.12f' % (approx((-1,1))/approx(limit)))
        if k == 5:
            demand(all(not gt(proj(p)[1], (3,0)) if proj(p)[1] is not None
                       else False for p,_ in leaves), 'a new forced pair after round 4')
            demand(any(m.bit_count() >= 2 and proj(p)[1] is None for p,m in ps),
                   'missing residual core')
            print('No further unit step at 2a >= 3, including equality.')


# Branch certificate. A reference point u ranges over the box in D coordinates.
# Each word is read left to right, one move per digit (see move()).
# Use every even-length prefix, including the empty word, as a demand point.
# A prefix is a map u -> z**j*(u+i*s*sum m[k]*z**k), j=-2*sum(m) mod 5.
# m[4] is normalized to zero. Distinct tuples are distinct maps because
# the only rational linear relation of the five roots is their sum.
# Choose generic u in the open box: there are no accidental coincidences.
# For measurable exact covers a.e., a finite union of exceptional null sets
# can also be avoided. Every extra candidate allowed below weakens the test.
BASE = (0,0,0,0)
LONG = ('12211112222111','30033330000333')
CASES = [
    (22, LONG + ('31','0331','2113','1331'),
     ((2,0),(0,2),(4,0),(2,1),(0,2),(-3,0),(-2,-1),(-1,-2),(-1,-2),(-2,-1)),
     ((-10,8),(8,-3)), [1,3,14]),
    (26, LONG + ('2113','133000','311222','033113'),
     ((3,0),(2,1),(2,1),(2,1),(0,2),(0,-2),(1,-3),(-1,-2),(-1,-2),(-2,-1)),
     ((3,0),(0,2)), [1,6,14])
]


def neighbors(m):
    k = 2*sum(m)
    for j, delta in ((k,-1),(k+2,1),(k,1),(k-2,-1)):
        w = [*m,0]
        w[j % 5] += delta
        yield tuple(t-w[4] for t in w[:4])


def pullback(m):
    """Five thresholds for the image point to be in the pentagon."""
    v = m+(0,)
    return tuple((v[(i+2)%5]-v[(i-2)%5], v[(i+1)%5]-v[(i-1)%5])
                 for i in range(5))


def propagate(g):
    """Each row must take one place. Each place can be used at most once."""
    while True:
        forced = [k for k,row in g.items() if len(row) <= 1]
        if not forced:
            return g
        used = {v for k in forced for v in g[k]}
        if len(used) < len(forced):
            return None
        g = {k:row-used for k,row in g.items() if k not in forced}


def check_paths(g):
    """A two-option row is drawn as an edge joining its two available seats."""
    start,end = sorted(g[BASE])
    graph = {}
    for u,v in g.values():
        graph.setdefault(u,[]).append(v)
        graph.setdefault(v,[]).append(u)
    demand(len(graph[start]) == len(graph[end]) == 3, 'wrong hubs')
    used = {start,end}
    lengths = []
    for p in graph[start]:
        prev, length = start, 1
        while p != end:
            demand(p not in used and len(graph[p]) == 2, 'not disjoint paths')
            used.add(p)
            nxt, = [x for x in graph[p] if x != prev]
            prev, p, length = p, nxt, length+1
        lengths.append(length)
    demand(used == set(graph) and sum(lengths)==len(g), 'unused edges')
    return sorted(lengths)


def check_pentagon():
    """Prove the fourth collision is a reversed regular pentagon, up to seams.

    Set c=-(phi-1)/2 and Delta=3/2-a. The five upper bounds below are
    D_i(c) evaluated at a=3/2. They specify x in c-Delta*P. Each identity
    follows by substituting cos(2*pi*i/5) = 1, (phi-1)/2, -phi/2, ...
    The other bounds are redundant on 3-phi <= a < 3/2. The verification
    is by subtracting cell unions in both directions and projecting exactly.
    """
    u = [(1,1),(0,2),(1,2),(1,2),(0,2)]
    small = (None,)*5 + tuple(map(neg, u))
    lower, upper = (6,-2), (3,0)

    def active(q):
        l,r = proj(q)
        return (r is None or gt(r,lower)) and gt(upper,l)

    for t, (_,ls,ms,fs) in enumerate(waves(),1):
        if t < 4:
            demand(not any(active(q) for q in fs), "premature conflict")
            continue
        excess = minus(fs, [small])
        missing = minus([small], fs)
        demand(not any(active(q) for q in excess+missing), "wrong collision region")
        for k in [0,2]:
            missing = minus([small], [q for q,j in ms if j==k])
            demand(not any(active(q) for q in missing), "not doubly forced")
        break
    print("Fourth-round collision: c-(3/2-a)*P, 3-phi <= a < 3/2.")
    print("Unit circumradius: center -d, radius 3*phi*d-1.")


def check_branch():
    print('PART II   exact geometric witnesses with one binary decision')
    spans = []
    for n, words, box, interval, target in CASES:
        demand(proj(box)==interval, 'wrong range for witness')
        spans.append(interval)
        sites = {BASE}
        for word in words:
            m = BASE
            for i,c in enumerate(word,1):
                m = list(neighbors(m))[int(c)]
                if i%2 == 0:
                    sites.add(m)
        demand(len(sites)==n, 'wrong number of sites')
        g = {}
        for x in sites:
            for i,v in enumerate(pullback(x)):
                demand(proj(half(box,5+i,neg(v))) is None, 'site might be outside')
            g[x] = {u for u in neighbors(x) if cap(box,pullback(u)+(None,)*5)}
        seats = set.union(*g.values())
        demand(len(seats)==n-1 and not seats.intersection(sites), 'wrong seats')
        h = propagate(g)
        demand(h and all(len(row)==2 for row in h.values()), 'wrong core')
        lengths = check_paths(h)
        demand(lengths==target, 'wrong path lengths')
        for choice in h[BASE]:
            forced = dict(h)
            forced[BASE] = {choice}
            demand(propagate(forced) is None, 'branch did not fail')
        print('%d sites, %d seats -> %d binary rows. Paths %s. Both choices fail.'
              % (n,n-1,len(h),lengths))
        print('    %.12f < a < %.12f' % tuple(approx(x)/2 for x in interval))
    demand(gt((3,0),spans[0][0]) and gt(spans[0][1],(3,0))
           and spans[1]==((3,0),(0,2)), 'uncovered threshold')
    print('PASS. With one branch: impossible for d > (3-sqrt(5))/4.')
    print('Equality is not part of this last geometric exclusion.')


if __name__ == '__main__':
    check_sweep()
    check_pentagon()
    check_branch()



# PART III: pressure from the walls vs. the size of a completed dissection.
# Check A (continuum, strict inequalities off seams) uses only waves() above.
# Check B (integers) evaluates the Davis / OpenAI Codex Centers.md theorem;
# it does not prove that theorem, produce templates, or verify existence.
# https://itsdavis.com/
# https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md
from math import isqrt
from decimal import Decimal, localcontext

def forced_profile():
    """For 2a >= 2phi, compute the exact parameter intervals
    of the individual positive-area forced cells, including their mates.
    The counts refer to this decomposition; they are not minima.
    """
    base=(0,2)
    switch=(2,1)
    # Each list holds upper endpoints of intervals clipped to [2phi, infinity).
    expected=[[None,None], [switch,switch], [switch,switch,(5,-1)], [], []]
    for number,(_,leaves,mates,conflicts) in enumerate(waves(),1):
        def live(q):
            low,high=proj(q)
            if high is not None and not gt(high,base):
                return False
            demand(gt(base,low),'unexpected lower endpoint')
            return True
        demand(not any(live(q) for q in conflicts),'early contradiction')
        totals=[]
        for group in [leaves,mates]:
            present=[p for p,k in group if live(p)]
            endpoints=[proj(p)[1] for p in present]
            demand(Counter(endpoints)==Counter(expected[number-1]),'unexpected parameter span')
            totals.append(sum(sum(v is not None for v in p) for p in present))
        print('wave',number,'open upper ends in 2a:',expected[number-1],
              '  raw half-plane tests (leaves, mates):', totals)
    demand(gt((5,-1),base) and gt(switch,(5,-1)),'bad ordering')
    print('For 0 < d <= d*, nonempty forced waves: 1 up to and including')
    print('d = (phi-1)/(2+phi), then 3. Never a contradiction on this range.')

def AR(m):
    """a_m = A+B*phi. Repeatedly multiply phi by -3+2phi."""
    a,b=0,1
    for _ in range(m):
        a,b=-3*a+2*b,2*a-b
    return a,b+1

def cut_bound(A,B):
    F=2*abs(A+B)+2*abs(A+2*B)+abs(4*A+2*B)+2*abs(A-2*B)+2*abs(A+3*B)-1
    demand(F+1>=12*abs(B),'triangle inequality')
    # (9 M + 20)^2 >= 180 F - 500. Use integers even at a perfect square.
    M=max(0,(isqrt(max(0,180*F-501))-20)//9+1)
    cap=lambda n:(100+40*n+9*n*n)//20
    demand(cap(M)>=F and (M==0 or cap(M-1)<F),'rounding mistake')
    return F,M

def table(mmax=20):
    with localcontext() as ctx:
        ctx.prec=50+2*mmax
        phi=(1+Decimal(5).sqrt())/2
        ds=(3-Decimal(5).sqrt())/4
        print('m      d_m                A      B      F       M_lower      d*-d_m    r_lower(wall only)    forced(%)')
        for m in range(mmax+1):
            A,B=AR(m)
            demand(not A%2 and not B%2,'parity')
            gap=ds/(1+phi**(3*m))
            F,M=cut_bound(A,B)
            r=max(0,(2*abs(B)+4)//5-1)
            d=ds-gap
            frac=8/Decimal(5).sqrt()*(d*d+max(0,(1+3*phi)*d-1)**2)
            print(f'{m:2} {d:.15f}   {A}  {B}  {F}  {M}   {gap:.6E}   {r}   {100*frac:.8f}')
        print(f'd* {ds:.19f}   A=0, B=1  (odd B, impossible)')

if __name__=='__main__':
    print('PART III   exact unit propagation profile and integer cut bounds')
    forced_profile()
    table()



def shape_certificate():
    """Exact, uniform for 2*a >= 2*phi. The pairs are indicated by move IDs.
    D_j > L encoded by p[j]=L, D_j < H by p[j+5]=-H.
    No restriction to the inside of the pentagon is made in listing
    the simple shapes: the two differences below also verify containment.
    """
    def cell(terms):
        x=[None]*10
        for j,r in terms:x[j]=r
        return tuple(x)
    def mirror_pair(terms):
        x=cell(terms)
        return [(x,2),(mirror(x),0)]
    fs=[
      mirror_pair([(0,Z),(1,Z),(5,(-1,0)),(6,(0,-1))]),
      mirror_pair([(0,O),(6,(0,-1)),(9,(0,-3))]),
      mirror_pair([(1,Z),(5,(-1,-2)),(7,(0,-1))])
    ]
    def active(q):
        if q is None:return False
        interval=proj(q)
        return interval is not None and (interval[1] is None or gt(interval[1],(0,2)))
    total=[]
    for i,(_,leaves,mates,failures) in enumerate(waves()):
        if i>=3:break
        pairs=fs[i]
        for k in range(4):
            expected=[p for p,j in pairs if j==k]
            actual=[p for p,j in leaves if j==k and active(p)]
            for b,c in [(actual,expected),(expected,actual)]:
                demand(not any(active(q) for q in minus(b,c)), 'shape mismatch')
        for q,j in pairs:
            r=move(q,j)
            demand(not any(active(t) for t in minus([q,r],[P])), 'outside')
            total.extend((q,r))
    for q,r in combinations(total,2):
        demand(not active(cap(q,r)), 'double count')
    count=sum(sum(v is not None for v in p) for p in total)
    demand(len(total)==12 and count==40, 'shape count')
    print('Verified: four parallelograms, then two sets of four triangles')
    print('when positive in area. Sum of side counts <= 40. No interior overlap.')
    print('Forced fraction = 8/sqrt(5) * (d^2 + max(0,(1+3phi)d-1)^2).')

if __name__=='__main__':
    shape_certificate()

