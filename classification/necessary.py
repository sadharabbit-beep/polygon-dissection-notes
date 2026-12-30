"""Check four Hall obstructions on 1 <= a < phi, using integers only.

Numerical witnesses from OpenAI Codex and Cinna Davis, https://itsdavis.com/
https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md
https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/partners.py
The final coefficient of each normalized tuple is zero and omitted.
"""
from fractions import Fraction as Q

WITNESS = {
    6: [
        (-1,-1,0,-1), (-1,-1,1,-1), (-1,0,0,0), (-1,0,1,0),
        (0,0,0,-1), (0,1,2,0),
    ],
    8: [
        (-1,0,0,0), (-1,1,0,-1), (0,0,0,-1), (0,1,0,0),
        (0,2,1,0), (0,2,2,1), (1,2,1,1), (1,2,2,0),

    ],
    22: [
        (-5,-1,0,-3), (-4,-1,-1,-3), (-4,-1,-1,-2), (-4,-1,0,-2),
        (-4,0,-1,-1), (-4,0,0,-3), (-4,0,0,-1), (-4,1,1,-3),
        (-3,-1,-1,-3), (-3,-1,-1,-2), (-3,1,-1,-3), (-3,1,0,-3),
        (-3,1,1,-1), (-3,2,1,-2), (-2,0,-1,-2), (-2,0,-1,-1),
        (-2,1,-1,-2), (-2,2,0,-2), (-2,2,1,-2), (-2,2,2,-1),
        (-1,2,0,-1), (-1,2,2,-1),
    ],
    26: [
        (-4,-1,-1,-2), (-4,-1,0,-2), (-4,0,-1,-1), (-4,0,0,-1),
        (-3,-1,-1,-3), (-3,-1,-1,-2), (-3,1,-1,-3), (-3,1,1,0),
        (-3,2,1,-2), (-3,2,1,0), (-2,0,-1,-2), (-2,0,-1,-1),
        (-2,1,-1,-2), (-2,1,2,0), (-2,2,0,-2), (-2,2,1,-2),
        (-2,2,2,-1), (-2,2,2,0), (-1,0,0,0), (-1,1,0,-1),
        (-1,1,1,0), (-1,1,2,1), (-1,2,0,-1), (-1,2,2,-1),
        (-1,2,2,0), (0,0,0,-1),
    ],
}

# Every coordinate is encoded as (p + q*phi)/240.
def number(p=0, q=0):
    u, v = Q(p)*240, Q(q)*240
    if u.denominator != 1 or v.denominator != 1:
        raise ValueError("unrepresentable coordinate")
    return int(u), int(v)

def sign(x):
    # 480*x = u + v*sqrt(5).  Opposite signs require comparing squares.
    a, b = x
    u, v = 2*a+b, b
    if u*v >= 0:
        return (u+v > 0) - (u+v < 0)
    return (1 if u > 0 else -1) * (1 if u*u > 5*v*v else -1)

def sub(x, y):
    return x[0]-y[0], x[1]-y[1]

def coordinates(scale, left, right):
    a, b = scale
    vals = [left, right]
    for _ in range(3):
        p, q = vals[-1]
        vals.append(sub((2*b+q-p, 2*(a+b)+p), vals[-2]))
    return vals

def neighbors(m):
    k = 2*sum(m)
    for move in (-1, 1):
        for i in (k, k+2*move):
            v = list(m)+[0]
            v[i%5] += move
            yield tuple(t-v[4] for t in v[:4])

def boundary(m):
    for j in range(5):
        a,b,c,d,e = (m+(0,))[j:] + m[:j]
        yield number(c-d, b-e)

def check(count, triple, *limits):
    d = [coordinates(*args) for args in (triple,)+limits]
    def signs(m):
        for j, cut in enumerate(boundary(m)):
            yield [sign(sub(row[j], cut)) for row in d]

    nodes = set(WITNESS[count])
    if len(nodes) != count:
        raise ValueError("duplicate vertices")
    for m in nodes:
        if not all(s[0] > 0 and min(s) >= 0 for s in signs(m)):
            raise ValueError(("vertex may leave pentagon", m))

    candidates = {v for m in nodes for v in neighbors(m)}
    # A discarded neighbor needs a single outside half-plane throughout.
    keep = {v for v in candidates if not any(
        s[0] < 0 and max(s) <= 0 for s in signs(v))}
    if len(keep) != count-1:
        raise ValueError(("unexpected neighbor bound", count, len(keep)))
    print("PASS", count, "points,", len(candidates), "candidates, at most",
          len(keep), "possible partners")

def main():
    n = number
    one, start2, edge1 = n(1), n("5/4"), n("1/2","1/2")
    mid, start4, phi = n("3/2"), n("25/16"), n(0,1)
    check(6, (one,n("77/20"),n("17/5")), (edge1,n(2,2),n(1,2)))
    check(8, (start2,n("11/2"),n(5)), (mid,n(1,3),n(1,3)))
    check(22, (mid,n("19/3"),n("19/3")))
    check(26, (start4,n("13/2"),n("13/2")), (mid,n(3,2),n(0,4)),
          (phi,n(2,3),n(2,3)))
    # Strict at the test and weak at each limit gives a strict result
    # along the entire affine segment except at its limit endpoint.
    # Thus [1,edge1), [start2,mid), {mid}, (mid,phi) cover [1,phi).
    ordered = [one,start2,edge1,mid,start4,phi]
    if any(sign(sub(y,x)) <= 0 for x,y in zip(ordered,ordered[1:])):
        raise ValueError("interval order")
    print("PASS continuous cover of [1, phi), including a=3/2")

if __name__ == "__main__":
    main()

