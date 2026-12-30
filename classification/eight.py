"""Exact identities used in the construction without a starting dissection.
Requires paths.py in this folder. All comparisons are rational in Q(z).
"""
from paths import K, z, phi, tau, h, rho, sqrt5, is_, check, F

one = K(1)
origin = (1+rho)/2
# Divisibility by sqrt(5)/2 is tested after multiplication by 2*sqrt(5)/5.
def lattice(v):
    return all(q.denominator==1 for q in (v*sqrt5*2/5).q)


def area2(poly):
    det=K()
    for x,y in zip(poly,poly[1:]+poly[:1]):
        det+=x.star()*y-y.star()*x
    return (det*is_.star()/2).real()


def pieces(a,u,v):
    # local coordinates with apex a; base vectors u, v
    c = [(K(),u/2,v/2), (v/2,(u+v)/2,v)]
    side = [u/2,3*u/4,u/4+v/2,v/2]
    c += [side,[p+u/4 for p in side]]
    check(all(q+t==p for j,t in [(0,v/2),(2,u/4)]
              for q,p in zip(c[j],c[j+1])), 'translations')
    # In the triangle basis (u,v) the four polygons are the two corner
    # triangles alpha+beta<=1/2 and beta>=1/2, plus the two halves of
    # 0<=beta<=1/2 and 1/2<=alpha+beta<=1 cut at 3/4.
    total=K()
    ref=area2([K(),u,v])
    for l in c:
        check(area2(l)*4==ref,'one quarter of triangle')
        total+=area2(l)
    check(total==ref and ref.sq()>0,'signed area sum')
    return [[a+p for p in poly] for poly in c]


def main():
    check(origin==tau*z/2 and -rho*is_==(1-rho)*origin,'center')
    check(2+phi==sqrt5*phi,'base endpoint')
    check(lattice((1-z)**2/2),'quadratic relation')
    # Linear in r. Any r = j + sqrt(5)*q, q in Z[phi], j an integer
    # representative of r(phi=3) mod 5. Check the two module generators.
    for r in (sqrt5,sqrt5*phi):
        for u in [z-1,(rho-1)/2,-(2+phi)/2]:
            check(lattice(r*u),'residue independence')
    for r in range(5):
        for t,k in [(r*(z-1),-r),(r*(rho-1)/2,-r),(-r*(2+phi)/2,0)]:
            k%=5
            check(sorted((i-k)%5 for i in range(5))==list(range(5)), 'angle permutation')
            for i in range(5):
                rot=rho**((3*k)%5)
                check(rot==z**k and rot*z**((i-k)%5)==z**i,'linear part')
                check(lattice(z**i*t-(1-rot)*origin),'affine map in group')
    A=K(2)
    for V in (2*z,-phi):
        pieces(A,2*rho-A,V-A)
    check(phi**3==1+2*phi and phi*tau==1,'unit and parity')
    check((phi+phi*tau**12)==90*phi-144, 'a4')
    check(phi+phi*tau**12<(34-19*phi)/2, 'tail interval')
    print('PASS: two triangle subdivisions, all five residue cases and the infinite tail.')
if __name__=='__main__':
    main()
