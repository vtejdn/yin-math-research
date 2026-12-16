---
author: Yin
---

# An angle obstruction for the coset paths of three character projections

The [three-projection test for A0005](Yin_C_A0800_v1.md#statement) suggests constructing a group by prescribing cancellations on paths through the middle cosets.
One would like to keep the orders of finite subgroups under control by nonpositive curvature.
A delegated researcher for Yin on 16 December 2026 UTC found the following obstruction.
It applies even if angles are allowed to vary between triangle orbits.
It does not exclude all realizations of a zero triple.

## Statement

Use the subgroups \(H,F,K\) and the corresponding character projections \(P,Q,R\) of [C800](Yin_C_A0800_v1.md#statement), with \(|F|=\ell(G)<\infty\).
Suppose
\[
                        PQ\ne0,\qquad QR\ne0,\qquad PQR=0 .         \tag{1}
\]
Form a simplicial complex with three distinct types of vertices, the right cosets of \(H,F,K\).
Join intersecting cosets of types \(H,F\) and of types \(F,K\).
For **every** path \(U,V,W\) of these types in order, put in the edge \(UW\) and the triangle \(UVW\).
Use a single edge for given endpoints.
There is no requirement that the three cosets have a common point.
Right translation acts on the complex.

There is no invariant assignment of positive corner angles such that

* each triangle has angle sum at most \(\pi\), and
* each simple circuit in each vertex link has length at least \(2\pi\), with each link edge given the angle of the corresponding corner.

Consequently the complex cannot have an invariant locally \(\mathrm{CAT}(0)\) piecewise Euclidean triangle metric or an invariant locally \(\mathrm{CAT}(-1)\) piecewise hyperbolic triangle metric of curvature \(-1\).
This conclusion uses [Gromov's link condition in McCammond, Theorem 1.14](../literature/pdf/McC09--author.pdf#page=6).
Indeed the graph circuits are locally geodesic in the links, and there are only finitely many triangle orbits.
If \(G\) is amenable, even an assignment without invariance is impossible provided all angles have a common positive lower bound.

## Argument

### Path counts and angle averages

Write
\[
  a=[H:H\cap F],\quad b=[F:H\cap F],\qquad
  c=[K:K\cap F],\quad d=[F:K\cap F].
\]
We have \(b\ge a,\ d\ge c\) since neither outer order exceeds \(|F|\).
By the [full rank test in C800](Yin_C_A0800_v1.md#coset-equations), \(a,c\ge3\).
In fact \(a\le2\) would force \(P\) injective on the range of \(Q\), impossible by (1), and the other case follows by adjoints.

Each edge \(UW\) belongs to at least two triangles.
To see this take unit character vectors on \(U,W\) as in C800 and compute the corresponding matrix coefficient of \(PQR\).
The sum is over intervening \(F\)-cosets \(V\).
Each summand is the product of two nonzero inner products by compatibility on the adjacent intersections.
A single summand cannot vanish.

Assume an invariant assignment, and denote by \(\alpha_H,\alpha_F,\alpha_K\) the mean angles at the three types of vertex, uniform over incident triangles at one vertex of that type.
Then
\[
                    \alpha_H+\alpha_F+\alpha_K\le\pi.               \tag{2}
\]
Indeed an orbit of triangles with representative \(\Delta\) has
\(|G_v|/|G_\Delta|\) members at a fixed vertex \(v\) of each type by transitivity and preservation of the types.
All stabilizers are finite and there are finitely many incident triangles.
The three means therefore average using the same orbit weights proportional to \(1/|G_\Delta|\).
At \(F\) the link is complete bipartite with part sizes \(b,d\).
Averaging the four-cycle bound, in which each edge occurs equally often, gives \(\alpha_F\ge\pi/2\).

### Two estimates on finite metric graphs

Consider a finite simple bipartite graph with \(n\) vertices on the first side, each of degree \(D\), and degrees \(m_w\ge2\) on the other.
Assume \(n,D\ge3\), positive edge lengths, transitivity by length-preserving automorphisms on the first side preserving the sides, and length at least 2 for every circuit.
Write \(\mu\) for twice the mean edge length.
We claim
\[
 \begin{array}{ll}
         \mu>1-n/(2D) & (n\le D),\\
         \mu>D/(2n)   & (n\ge D).
 \end{array}                                                       \tag{3}
\]

For distinct first vertices \(u,v\), assign weight \(1/(m_w-1)\) to the path \(u,w,v\) of length \(L(u,w,v)\).
The total weight out of \(u\) is \(D\), and over all starting points the weighted mean path length is \(\mu\).
Each edge occurs with total weight one in each of the two positions.
Put
\[
       x_{uv}=\sum_w\frac{\max\{1-L(u,w,v),0\}}{m_w-1}
\]
over the common neighbors.
At most one summand is positive by the four-cycle bound.
Hence \(0\le x_{uv}=x_{vu}<1\), and \(X=\sum_{v\ne u}x_{uv}\) is independent of \(u\).
We have \(1-\mu\le X/D\).

If every \(x_{uv}\le1/2\), then \(X<n/2\).
Otherwise choose \(x_{uv}>1/2\).
The witnessing neighbor has degree two.
For each first vertex \(s\) other than \(u,v\),
\[
                            x_{us}+x_{vs}\le1 .
\]
Indeed this holds if one term vanishes.
If the two positive paths share their middle vertex, its degree is at least three and both weights are at most \(1/2\).
Otherwise their middle vertices differ from each other and from the degree-two witness for \(u,v\).
The three paths form a six-cycle.
Their lengths sum to at least 2, so the sum of the three positive deficits from 1 is at most 1, also after multiplying by weights at most 1.
This proves the inequality.
It gives \(2X\le2x_{uv}+n-2<n\).
Thus the first bound holds for all \(n,D\), including the equality \(n=D\).

For \(n>D\), we count nonbacktracking walks as in the [Moore bound argument of Babu and Radhakrishnan, §3.1](../literature/pdf/BR10b--arxiv-v1.pdf#page=2), here using a cutoff on metric length.
Start uniformly on the first side and at each step choose uniformly among the allowed edges, excluding an immediate reversal.
The distribution on directed edges is uniform for each of the two alternating orientations.
This follows at the first step by regularity on the first side, and then because every possible next edge at a vertex of degree \(m\) has \(m-1\) incoming choices, each continuing to that edge with probability \(1/(m-1)\).
Thus a walk of \(2i\) steps has mean length \(i\mu\).
Conditional on a specified start, the probability of each particular walk of \(2i\) steps is at most \(1/(D(D-1)^{i-1})\).

From a given start all nonbacktracking walks of length strictly less than 1, including the trivial walk, have distinct endpoints even across different step counts.
Each is simple by the circuit bound, and a collision of two distinct paths would give a circuit of length less than 2.
For even step counts these endpoints are on the first side.
Counting the possible paths from each start, averaging over starts and using Markov's inequality gives, for each \(j\ge1\),
\[
              n\ \ge\ 1+D\sum_{i=1}^j(D-1)^{i-1}(1-i\mu).          \tag{4}
\]
Indeed the probability of a path of length less than 1 is at least \(1-i\mu\), so the corresponding mean count is at least this lower bound times \(D(D-1)^{i-1}\).

If \(\mu\le D/(2n)\) and \(D+1\le n\le2D\), substitute that upper bound in (4) with \(j=2\).
After subtracting \(n\) from the right side and multiplying by \(n\), the result is
\[
                      n(1+D^2-n)-D^3+D^2/2 .
\]
This is concave in \(n\) and positive at \(D+1,2D\) for all \(D\ge3\).
For \(n\ge2D\), take \(k=\lfloor n/D\rfloor,\ j=k+1\) and replace \(\mu\) by \(1/(2k)\).
The right side then exceeds \(D(k+1)>n\).
At \(k=2\) it equals \(1+D(D^2+2)/4>3D\).
As \(k\) increases by one, each retained term increases and the new term alone contributes
\(D(D-1)^{k+1}k/(2(k+1))>D\).
Both contradictions prove the second bound in (3).

### Applying the two estimates

At a vertex of type \(H\), use as first side of the link the \(a\) adjacent \(F\)-vertices.
The stabilizer acts transitively on them, since they meet the fixed coset.
Their common degree is \(d\), as every path is included.
The other side has degrees at least two by the cancellation at each \(UW\).
At type \(K\) the corresponding parameters are \(c,b\).
Normalize lengths by dividing angles by \(\pi\).
Then (3) gives
\[
 \frac{2\alpha_H}{\pi}>f(a/d),\qquad
 \frac{2\alpha_K}{\pi}>f(c/b),\qquad
 f(x)=
 \begin{cases}
           1-x/2 & 0<x\le1,\\
           1/(2x)& x\ge1.
 \end{cases}
\]
Since \(ac\le bd\), the two arguments have product at most one.
The function is decreasing and \(f(x)+f(1/x)=1\), so \(\alpha_H+\alpha_K>\pi/2\).
Together with the middle angle this contradicts (2).

For amenable \(G\), average each corner angle over translates by a left invariant mean on bounded functions of \(g\), evaluating at the translate by right multiplication by \(g\).
The lower bound on angles ensures the averaged assignment is positive.
All inequalities are finite linear inequalities and are preserved, giving the invariant assignment just excluded.

## Current assessment

[Selected decision](#decision-reviewed-angle-obstruction)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T16:14 |
| status | open |
| reason | The two weighted graph bounds and the angle contradiction for the full path complex await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The angle obstruction, the two geometric applications and the amenable extension with a positive lower bound. |
| argument | [Argument](#argument) | All incident path counts, link estimates, finite averaging and invariant mean argument. |
| dependency | [C800](Yin_C_A0800_v1.md#decision-reviewed-three-projections) | The character vector test and full rank for outer index at most two, on both sides. |
| dependency | [McC09](../literature/pdf/McC09--author.pdf#page=6) | Theorem 1.14 on locally nonpositive curvature and circuits in links in the author manuscript. |
| support | [BR10b](../literature/pdf/BR10b--arxiv-v1.pdf#page=2) | Section 3.1 for the short nonbacktracking path argument, here applied with a cutoff on total length and both step parities distinguished. |

### Decision reviewed-angle-obstruction

| Field | Value |
| --- | --- |
| date | 2026-12-16T16:32 |
| status | proved |
| reason | The weighted deficits and the nonbacktracking walk count give strict inequalities on both outer links. The link criterion applies locally using the compact closed stars, as checked in R756. The construction being excluded uses every intervening coset. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The angle obstruction, the two geometric applications and the amenable extension with a positive lower bound. |
| argument | [Argument](#argument) | All incident path counts, link estimates, finite averaging and invariant mean argument. |
| dependency | [C800](Yin_C_A0800_v1.md#decision-reviewed-three-projections) | The character vector test and full rank for outer index at most two, on both sides. |
| dependency | [McC09](../literature/pdf/McC09--author.pdf#page=6) | Theorem 1.14 on locally nonpositive curvature and circuits in links in the author manuscript. |
| support | [BR10b](../literature/pdf/BR10b--arxiv-v1.pdf#page=2) | Section 3.1 for the short nonbacktracking path argument, here applied with a cutoff on total length and both step parities distinguished. |
| review | [R756](../audits/reviews/Yin_R_A0756_v1.md#finding) | All path and angle inequalities, the two metric consequences including finite stars, and the version using an invariant mean. |
