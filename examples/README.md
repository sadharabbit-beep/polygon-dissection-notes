# Three outward pivots for the regular pentagon

**All three finite constructions can be checked without relying on the classification argument.** The question here is how far the pivot can move along a fixed ray. No cut count is claimed optimal.

Let $z=e^{2\pi i/5}$, $\varphi=(1+\sqrt5)/2$ and $\tau=\varphi-1$. The vertices are $z^j$ for $j=0,\ldots,4$. The four parts are $T,R_dT,ST,SR_dT$, with

$$
R_d(x)=dz+z^2(x-dz),\qquad S(x)=\overline{x}.
$$

A part is a finite union of closed polygons, possibly disconnected. Shared boundaries are allowed. One isometry acts on the whole of each copy.

[OpenAI Codex and Cinna Davis, Radii.md](https://github.com/1337isnot1337/pentagon-dissection/blob/07c81cb6766727b7646cdd8455f4b54f67afec15/Radii.md) use $a=\tau/(2d)$. Their reference pivot has $a=2$ and their four additional pivots have $a>2$. Each of the following certificates has $\varphi<a<2$.

| $m$ | Exact distance $d$ | Approximation | Convex cells per copy | Certificate |
|---:|---|---:|---:|---|
| 1 | $\tau/4$ | 0.1545084972 | — | Reference only |
| 2 | $(3+\tau)/20$ | 0.1809016994 | 4,809 | [m2.json](m2.json) |
| 3 | $(10+7\tau)/76$ | 0.1885031305 | 46,170 | [m3.json](m3.json) |
| 4 | $(5+3\tau)/36$ | 0.1903917213 | 661,886 | [m4.json.gz](m4.json.gz) |

![The four copies for m = 2](../images/outward.svg)

The illustration is rounded for display. Use the JSON for exact coordinates. [High-resolution PNG](../images/Pentagon-17.png)

## Run one example

From the repository root with 64-bit Python 3.10 or newer, standard library only, run

```sh
python -B examples/verify.py 2
```

The output should include `PASS` for 4,809 cells, common denominator 40, exact area, edge cancellation and pivot `[0, 0, 3, 1, 20]`. Substitute `3` or `4` for the larger examples. The last test reads gzip transparently and may use several GB of RAM. The checker takes a single template and reconstructs the other three copies itself.

## What exactly is checked?

A vertex `[A,B,C,D,H]` represents $((A+B\tau)+(C+D\tau)z)/H$ with $H>0$. The file stores a center, a rotation step count and the list `convex_cells`. [verify.py](verify.py) checks the specified center and uses $\tau^2=1-\tau$ and $z^2=\tau z-1$ throughout.

1. Strict positive determinants check the orientation and convexity of each cell. The area of the template is compared with one quarter of the pentagon using exact arithmetic.
2. Reorient the reflected cells counterclockwise. Sum the directed edges of all copies and subtract the counterclockwise boundary of the pentagon.
3. At each endpoint, for each unoriented direction, record starts minus ends. A direction and an endpoint specify a line. The resulting events are the jumps of the signed coverage on each such line. Every jump vanishes. Finite support forces the signed coverage to be zero everywhere between endpoints, including along subdivided edges.
4. Winding numbers now give total multiplicity one inside the pentagon and zero outside, away from the edges. All cells are nondegenerate and closed. Thus there are no exterior points or overlapping interiors, and closedness fills in all remaining boundary points.

## Cross-check with an existing implementation

The following counts came from running [the upstream analyzer](https://github.com/1337isnot1337/pentagon-dissection/blob/07c81cb6766727b7646cdd8455f4b54f67afec15/exact/verify.py) locally through [this adapter](../checks/compare_radii.py). They describe these particular layouts. The original authors have not been asked to endorse them.

| $m$ | Interior segments | Supporting lines | Interior regions per color | Convex cells per color |
|---:|---:|---:|---:|---:|
| 2 | 3,284 | 345 | 629 | 4,809 |
| 3 | 52,378 | 985 | 8,028 | 46,170 |

These columns count different objects. A single connected region can be represented by many convex cells. We ran the bundled checker only for the largest example. To repeat the extra check for the first two, supply a trusted local checkout of `1337isnot1337/pentagon-dissection` at commit `07c81cb6766727b7646cdd8455f4b54f67afec15`. The adapter imports its `analyze()` function. No third-party code is fetched by this repository.

```sh
python -B checks/compare_radii.py ../pentagon-dissection 2
python -B checks/compare_radii.py ../pentagon-dissection 3
```

## How the pivots are related

Let $d_*=(3-\sqrt5)/4$. For these examples

$$
d_m=\frac{d_*}{1+\varphi^{-3m}},\qquad
a_m=\varphi(1+\varphi^{-3m}).
$$

In particular $a_2=6\varphi-8$. Since $\varphi^3=1+2\varphi$ is a unit congruent to $1$ modulo $2$, all $a_m$ belong to $2\mathbb Z[\varphi]$. This explains the arithmetic of the sequence. The three files alone do not prove existence for arbitrary $m$. The [classification draft](../classification/Pentagon-classification.md) addresses that separate question.
