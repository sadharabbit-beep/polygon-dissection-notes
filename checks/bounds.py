"""Reproduce the heptagon witness and the three conditional nonagon bounds.
All endpoints are rational. See notes/Polygon-pairing-and-area.md.
"""
from fractions import Fraction as Q
from math import ceil, isqrt

def bracket(f, lo, hi):
    if not f(lo) < 0 < f(hi):
        raise ValueError("invalid signs")
    for _ in range(100):
        mid = (lo+hi)/2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    return lo, hi

def heptagon():
    # c = 2 cos(2 pi/7) is the only root in (1,2).
    a, b = bracket(lambda c:c**3+c**2-2*c-1, Q(1), Q(2))
    l, u = 2-b*b, 2-a*a
    d_lo, d_hi = 1/(4*(b-l**3)), 1/(4*(a-u**3))
    if not (0 < l < u < 1 and (1-l*l/2)*u/2 < d_lo < d_hi < l/2):
        raise ValueError("heptagon separation")
    print("PASS n=7: new upper bound < d_7,3 < old upper bound")

def nonagon():
    # x = sin(10 degrees). The polynomial is increasing on [0,1/4].
    a,b = bracket(lambda x:6*x-8*x**3-1, Q(0), Q(1,4))
    def root_floor(z):
        return Q(isqrt((z.numerator << 200)//z.denominator), 1 << 100)
    def report(n, lo, hi, expected):
        if not lo <= hi or ceil(lo) != expected or ceil(hi) != expected:
            raise ValueError((n, lo, hi))
        print(f"PASS n=9: N={n:,}, conditional segment lower bound {expected:,}")
    # t=(r-1)/N gives N cos(20 deg)/cos(10 deg) - 9x.
    c_lo = root_floor(1-b*b)
    c_hi = root_floor(1-a*a) + Q(1,1<<100)
    report(60,60*(1-2*b*b)/c_hi-9*b,60*(1-2*a*a)/c_lo-9*a,56)
    # t=w^2/N gives N-(2N+9)x by the triple-angle identity.
    for n, expected in [(231705285,151234883),(43327034652720,28279713430405)]:
        report(n,n-(2*n+9)*b,n-(2*n+9)*a,expected)

if __name__ == "__main__":
    heptagon()
    nonagon()
