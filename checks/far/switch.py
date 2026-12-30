"""Exact one-sided checks for the four-step endpoint, levels 46, 47 and 48.

Run with python -B switch.py beside geo.py.  Use the LC reduction throughout:
remove leaves and their neighbours once, then contract the even chains.  A
mask bit x_i admits the vertices exactly on face i.  The 32 Boolean inputs
also include formal patterns that a small displacement cannot realize.  The
identities are checked on the whole cube.  Only geo.left and geo.right are
used to test which patterns have a geometric realization on either side.

All distances start at the four-step endpoint y, except for the reduced
branch distances, which start at z = image(y + e_1).  The raw coordinates in
geo are relative to y and are normalized by setting coordinate 4 to zero.
"""
from collections import Counter
from functools import cache
from geo import Q, add, cand, depth, left, local, proj, right, root, show, threshold


Z = add(root, 1, 1)
U = {1: (-2, 2, 2, 1), 2: (-2, -1, 1, 3)}


def formula(k, m):
    """Walk counts S_j for y and z. S_0 = degree, S_{j+1} = sum over neighbours."""
    a, b, c, d, e = [(m >> j) & 1 for j in range(5)]
    if k == 47:
        return ((4, 20, 96-3*d, 458-a-10*d),
                (6, 29, 145+2*a, 694+13*a-2*c-a*d))
    if k == 48:
        return ((4, 16, 77+2*a-2*d), (4, 20+2*a, 90+11*a+b-3*a*b))
    assert k == 46
    if e:
        return ((4, 16, 79+2*a-2*d), (4, 20+2*a, 92+11*a+b-3*a*b-2*d))
    return ((4, 20, 96-3*d), (6, 29, 144+3*a+b-a*b))


def distances(start, neighbours, radius):
    dist = {start: 0}
    queue = [start]
    for x in queue:
        if dist[x] >= radius:
            break
        for v in neighbours(x):
            if v not in dist:
                dist[v] = dist[x]+1
                queue.append(v)
    return dist


def raw_check(k, depths, i):
    """The two outward arms have the same projection phi on face i."""
    u = U[i]
    j = i-1
    assert (4+2*sum(u)) % 5 == j
    assert threshold(depths, u) == 0

    def gap(face):
        return tuple(x-y for x, y in zip(depths[face], proj(u, face)))

    assert gap(i) == (0, 1)
    assert gap(j) == ((1, 0) if i == 1 else (-5, 4))
    # U-A and U-B stay inside when the switch functions.  U-P and U-Q
    # are gained together. For i=1, Q and A also touch face 0.
    p, a, b, q = cand(u)
    assert (p, a, b, q) == (add(u, j, -1), add(u, (j-2) % 5, -1),
                           add(u, j, 1), add(u, (j+2) % 5, 1))
    corner = int(i == 1)
    assert [threshold(depths, v) for v in (p, a, b, q)] == [
        1 << i, corner, 0, (1 << i) | corner]
    _, _, g, _, _ = local(depths, 31, 'LC')
    # Translate the shortest certificate along face i to the two arms.
    # e_(i-1) + e_(i+1) = (phi-1)e_i.  In the normalized basis this means
    # (x+y*phi)e_i = y*e_(i-1) + (x+y)*e_i + y*e_(i+1).
    moves = ('-4-0+2-0+2-0' if i == 1 else '+4-1+4+3-1+3-1')
    v = root
    for sign, digit in zip(moves[::2], moves[1::2]):
        w = add(v, int(digit), 1 if sign == '+' else -1)
        assert w in g(0, v)
        v = w
    assert threshold(depths, v) == 1 << i

    def shift(v, x, y):
        return add(add(add(v, i-1, y), i, x+y), i+1, y)

    assert p == (shift(v, 2, -1) if i == 1 else shift(v, 0, 3))
    assert q == shift(p, -1, 1)
    dist = distances(root, lambda v: g(0, v), 7+i)
    nearest = min(r for v, r in dist.items() if threshold(depths, v) & (1 << i))
    assert dist[v] == nearest == len(moves)//2
    assert (nearest, dist[u], dist[p], dist[q]) == (5+i, 6+i, 7+i, 7+i)
    print(f'{k}: face {i}, nearest touch {nearest}, U at {dist[u]}, '
          f'outward touches at {dist[p]} and {dist[q]}')


def switch_check(k, i, m, lo, hi):
    """Compare LC with just the i-th bit flipped.  Return the affected radius."""
    _, image, g, D, _ = lo
    _, image2, h, D2, _ = hi
    u = U[i]
    p, a, b, q = cand(u)
    if i == 1 and not m & 1:
        # A is outside, so U cannot join A to B. Do not take image(A).
        assert (g(0, u), h(0, u)) == ((b,), (p, b))
        return None

    # U survives L.  Before the flip A-U-B is contracted by C.  Afterwards
    # U has four neighbours and the two old ends have distinct images.
    for level in (0, 1):
        assert g(level, u) == (a, b) and h(level, u) == (p, a, b, q)
    old, new = image(a), image2(a)
    assert image(u) is None and image2(u) is not None
    assert old == image(b) == image2(b) and old != new
    assert (D(old, 0), D2(new, 0)) == (6, 4)
    z = image(Z)
    assert z == image2(Z)
    r = 3 if k == 47 or (k == 46 and not m & 16) else 2
    pre = distances(z, lambda v: g(2, v), r)
    post = distances(z, lambda v: h(2, v), r)
    assert pre[old] == post[new] == r

    # Exactly one parent at distance r-1 redirects an edge to the new end.
    # Other ends visible on the last layer keep their degrees.  Even if a
    # second shortest path to the old group exists, it remains unchanged.
    assert {v for v in pre if pre[v] < r} == {v for v in post if post[v] < r}
    changed = []
    for v, length in pre.items():
        if length == r:
            if v in post:
                assert D(v, 0) == D2(v, 0)
            continue
        before, after = set(g(2, v)), set(h(2, v))
        if before != after:
            assert length == r-1 and before-after == {old} and after-before == {new}
            changed.append(v)
    assert len(changed) == 1
    paths = Counter({z: 1})
    for _ in range(r-1):
        paths = Counter(w for v in paths.elements() for w in g(2, v))
    assert paths[changed[0]] == 1
    assert D(z, r-1) == D2(z, r-1) and D(z, r) != D2(z, r)
    return r


def verify(k):
    i = 2 if k == 47 else 1
    r = i+1
    depths = depth(Q[k])
    raw_check(k, depths, i)
    models = [local(depths, m, 'LC') for m in range(32)]
    target = tuple(sorted(formula(k, 31)))
    required = {46: 27, 47: 13, 48: 11}[k]  # face sets 0134, 023, 013
    radii = Counter()
    shallow, deep = {}, {}
    for m, (edges, image, g, D, _) in enumerate(models):
        y, z = image(root), image(Z)
        assert z in g(2, y)

        @cache
        def walks(v, j):
            if j == 0:
                return len(g(2, v))
            return sum(walks(w, j-1) for w in g(2, v))

        def counts(v):
            return tuple(walks(v, j) for j in range(r+1))

        sy, sz = counts(y), counts(z)
        assert (sy, sz) == formula(k, m)
        # Check every incident edge, both orientations, against the target.
        hit = [w for w in g(2, y) if tuple(sorted((sy, counts(w)))) == target]
        assert hit == ([z] if m & required == required else [])
        shallow[m], deep[m] = edges(r=r-1), edges(r=r)
        if not m & (1 << i):
            t = switch_check(k, i, m, models[m], models[m | (1 << i)])
            radii[t] += 1

    # Compare full endpoint recursions, not just walk counts.  At 47 every
    # radius-2 root edge ignores all face bits except 0 and 3.
    if k == 47:
        assert all(shallow[m] == shallow[m & 9] for m in range(32))
    assert {e for m in right for e in shallow[m]} <= {e for m in left for e in shallow[m]}
    assert set(deep[31]) - {e for m in left for e in deep[m]}
    assert not any(m & required == required for m in left)
    print('  LC endpoint counts', target, 'require faces', show(required))
    print('  reduced distance from z (None means A absent):', dict(radii))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Use an ordinary Python run with assertions enabled.')
    for level in (46, 47, 48):
        verify(level)
    print('All LC checks passed.')
