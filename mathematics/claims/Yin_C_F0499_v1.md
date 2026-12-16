---
author: Yin
---

# Sampling a short list of directions for labeled edge tests

<a id="statement"></a>
## Bases for the marked observations

For pairs \(i,l\in[n]\) use independent marks with probabilities at most \(b_n/n\), where \(b_n\to\infty,\ b_n\le\log n\).
This includes a deterministic allowed bipartite graph with centers and leaves on disjoint subsets.
At each pair prescribe at most \(n^C\) possible coefficient vectors \(c\in\mathbb C^n\), for some fixed \(C\ge1\).
The lists are fixed before the marks are drawn.
Use a fixed integer \(d\ge1\) and constants \(0<\chi<1/4,\ A,\gamma>0\).
Put \(g=n/(\log n)^A\).

Use [regular charts, generators and disks](Yin_C_F0492_v1.md#statement) with \(D^+=n^\gamma D\), or the single point case.
Give center \(i\) a list of \(h_i\le 2\log n\) direction functions \(a_{iu}\) on the chart, \(1\le u\le h_i\), and each leaf \(l\) one function \(Y_l\).
These functions take values in \(\mathbb C^d\) and have polynomial expressions of degree at most \(C_1 n\) in the generators, for any fixed \(C_1\).
Use columns and bilinear transpose in
\[
             f_{iulc}(z)=a_{iu}(z)^{\mathsf T}
                              \left(Y_l(z)-\sum_{v=1}^n c_vY_v(z)\right).
\]
The directions, functions, disk and any real \(t\) may be chosen after all marks are known.
Norms with a disk subscript are suprema there.

There exists \(\kappa>0\) depending only on \(d,C,\chi\) such that for every fixed \(0<\delta<1\) the following holds, except with probability at most \(\exp(-c' n b_n\log n)\) for some \(c'>0\), simultaneously over the above choices with
\[
                       \sum_i h_i\le\kappa\delta n b_n .               \tag{1}
\]
There is a set \(S\) of at most \(\lceil n^{2\chi}\rceil\) direction indices \((i,u)\).
At each leaf \(l\), retain from \(S\) precisely the directions with
\[
               \|f_{iulc}\|_D\le e^{-t+g}
                               \quad\text{for some listed }c.          \tag{2}
\]
Also include the \(d\) columns \(e^{-t}e_j\) at every leaf, with \(e_j\) the standard basis.
Write \(H_l(z)\) for a matrix of \(d\) such retained or included columns maximizing the absolute determinant at \(z\).
Every maximizing matrix is invertible by the included standard columns.

Outside relative area at most \(n^{-\chi/2}\) in \(D\), fewer than \(\delta n b_n\) **marked pairs** admit any \(u,c\) with
\[
                \|f_{iulc}\|_{D^+}\le e^{-t},\qquad
                       \|H_l(z)^{-1} a_{iu}(z)\|
                                            \ge\sqrt d\,e^g .          \tag{3}
\]
The pairs can vary with \(z\), and ties in choosing the maximizing matrices can be broken arbitrarily.
One can use any prescribed probability measure on \(D\) in place of relative area, also the unit mass for a single point.
The choice of \(S\) may depend on that measure.
The exceptional probability is uniform in the deterministic coefficient lists.
No union over different initial lists is asserted.

Thus many marked tests on one direction per group can use the [common direction test on the leaves](Yin_C_F0498_v1.md#statement) with just a short list of possible basis columns.
The number of marked observations supporting a direction can be chosen after the polynomial bound on the menu size as in the [ordered grids](Yin_C_F0497_v1.md#statement).
This is for the [almost-sure question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="test"></a>
## A simultaneous comparison with a second test at one point

First fix the counts \(h_i\).
Take all \(n^2\) ordered pairs as objects and \((u,c)\) as labels at each.
In place of the second test in (3) take \(r_{iul}\ge\sqrt d\,e^g\), with
\[
                r_{iul}=\|B_l v_{iu}\| ,
\]
using arbitrary complex \(d\)-square matrices \(B_l\) and complex \(d\)-vectors \(v_{iu}\).
The weak test is (2) for that label together with \(r_{iul}\ge 2\sqrt d\).
We claim that, except with the indicated probability, at least \(\delta n b_n\) distinct marked pairs passing the two strong tests force more than \(n^{2-\chi}\) pairs passing the two weak tests.
The choices of \(B_l,v_{iu}\) are simultaneous as well.

Use the [labeled count and marking consequence](Yin_C_F0491_v1.md#statement) with word length \(\lfloor\delta n b_n\rfloor\), increasing its constant for object and label sizes to \(C+4\).
Use the resulting fixed number \(L\) of steps.
As in the [sampling comparison](Yin_C_F0492_v1.md#test), put \(D_j=n^{\gamma(1-j/L)}D\).
At step \(0\le j\le L\) use the increasing passing sets given by
\[
              \|f_{iulc}\|_{D_j}\le e^{-t+jg/L},\qquad
                      r_{iul}\ge 2\sqrt d\,e^{(1-j/L)g/2} .
\]
At step zero the norm threshold here is no larger than the required strong threshold for large \(n\).
For \(j<L\) take one draw \(z'\) from the annulus law on the scale between \(D_{j+1}\) and \(D_j\).
Separately for each label, by the [lower sampling bound (2)](Yin_C_F0492_v1.md#statement), except with probability tending to zero uniformly,
\[
             e^{-g/(8L)}\|f_{iulc}\|_{D_{j+1}}
                     \le |f_{iulc}(z')|\le \|f_{iulc}\|_{D_j} .
\]
The degree bound here is \(2C_1 n\).
For one point use that point directly.

Use the polynomial comparison of
\[
   P=4d\, e^{(1-(j+1/2)/L)g}
         +w r_{iul}^2 |f_{iulc}(z')|^2,\qquad Q=r_{iul}^2 ,
         \qquad w=e^{2t-(2j+1)g/L}.
\]
The variables are the real and imaginary components of the values at \(z'\) of all the directions and \(Y_l\), the entries of all \(B_l,v_{iu}\), and the real number \(w\).
The degree is bounded by an absolute constant and the polynomials are fixed before choosing any witness.
Passing at step \(j\) implies \(P\le 2e^{-g/(2L)} Q,\ Q>0\).
Failure at \(j+1\) gives \(Q\le e^{-g/(2L)}P,\ P>0\) from the first term for a failed norm test and the second term for a failed residual test.
The assertion also holds at \(Q=0\).
These meet both separated tests for large \(n\).

The variable count is at most \(C_d(n+\sum_i h_i)\).
Since \(b_n\to\infty\), (1) with \(\kappa\) sufficiently small ensures the degree and dimension hypothesis in the [marked word estimate](Yin_C_F0491_v1.md#marks).
Its exponential probability absorbs the union over at most \((1+2\log n)^n\) choices of the counts.
This proves the claim with the stated dependence of \(\kappa\).

<a id="sample"></a>
## The effect of one more sampled direction

Work on the successful marking event just proved.
For fixed functions and choices in the statement let \(h=\sum_i h_i\).
If \(h=0\) take \(S\) empty.
Otherwise sample \(N=\lceil n^{2\chi}\rceil\) indices independently and uniformly with replacement from the \(h\) directions.
Use their set for \(S\).
Consider a fixed \(l,z\) and sample one more independent direction.
If it meets (2) at \(l\) and for **some** maximizing basis \(H_l(z)\) has
\[
                      \|H_l(z)^{-1}a_{iu}(z)\|\ge 2\sqrt d ,
\]
then its inclusion strictly increases the largest absolute determinant.
Indeed some coordinate in that basis has modulus at least two and one can replace the corresponding column.
The probability of a strict increase is at most \(d/(N+1)\).
Among all \(N+1\) draws at most \(d\) can have removal strictly lowering the maximum, since each such draw must occur in every maximizing selection of columns.
Here the same test (2) filters each draw independently of the rest, and the standard columns are always available.
Use exchangeability.

Thus the expected number of pairs \(i,l\) passing the two weak tests with \(v_{iu}=a_{iu}(z)\) and \(B_l=H_l(z)^{-1}\), even allowing any maximizing choice per pair, is at most \(n h d/(N+1)\).
Integrate in \(z\) using the prescribed probability measure.
These are finite tests of measurable functions, also with all ties allowed.
Some fixed sample gives at most this integrated count.
Consequently the measure of points with count above \(n^{2-\chi}\) is at most
\[
                           2d(\log n)n^{-\chi}\le n^{-\chi/2}
\]
eventually.
At every other point the preceding comparison precludes the marked count in (3) reaching \(\delta n b_n\), proving the result.

## Current assessment

[Selected decision](#decision-sampling-reviewed)

## Assessment history

### Decision sampling-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:31 |
| status | open |
| reason | Separated polynomial comparisons and a determinant replacement test supply a short common list despite the large menus at individual pairs. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A short list](#statement) | All simultaneous functions, auxiliary measures, thresholds and marked counts. |
| argument | [Two tests](#test) | Full proof beginning with the one-point norm test and disk residual. |
| support | [Exchangeability](#sample) | Sampling the directions and handling basis ties. |
| dependency | [Regular charts, generators and disks](Yin_C_F0492_v1.md#statement) | Regular charts, degrees and lower sampling inequality. |
| dependency | [Common direction test on the leaves](Yin_C_F0498_v1.md#statement) | Subsequent application only. |
| dependency | [Ordered grids](Yin_C_F0497_v1.md#statement) | Order of choices in the application. |
| dependency | [Almost-sure question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Research scope. |
| dependency | [Labeled count and marking consequence](Yin_C_F0491_v1.md#statement) | Word test hypotheses and allowable variable count. |
| dependency | [Sampling comparison](Yin_C_F0492_v1.md#test) | Annular interpolation of the thresholds. |
| dependency | [Marked word estimate](Yin_C_F0491_v1.md#marks) | Independent marks and exponential probability. |

### Decision sampling-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:37 |
| status | proved |
| reason | An additional direction outside the stated coefficient bound strictly improves every maximizing basis that misses it. Independent inspection confirmed the simultaneous comparison and exchangeability argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A short list](#statement) | All simultaneous functions, auxiliary measures, thresholds and marked counts. |
| argument | [Two tests](#test) | Full proof beginning with the one-point norm test and disk residual. |
| support | [Exchangeability](#sample) | Sampling the directions and handling basis ties. |
| dependency | [Regular charts, generators and disks](Yin_C_F0492_v1.md#statement) | Regular charts, degrees and lower sampling inequality. |
| dependency | [Common direction test on the leaves](Yin_C_F0498_v1.md#statement) | Subsequent application only. |
| dependency | [Ordered grids](Yin_C_F0497_v1.md#statement) | Order of choices in the application. |
| dependency | [Almost-sure question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Research scope. |
| dependency | [Labeled count and marking consequence](Yin_C_F0491_v1.md#statement) | Word test hypotheses and allowable variable count. |
| dependency | [Sampling comparison](Yin_C_F0492_v1.md#test) | Annular interpolation of the thresholds. |
| dependency | [Marked word estimate](Yin_C_F0491_v1.md#marks) | Independent marks and exponential probability. |
| review | [Independent review](../audits/reviews/Yin_R_F0503_v1.md#finding) | All interpolation, dimension, sampling and tie assertions including arbitrary measures. |
