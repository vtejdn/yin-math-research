---
author: Yin
---

# Which negative logarithmic moments allow a change of rank on a torus

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route), I investigated on 2 January 2027 UTC how to test for changes of rank beyond the quasianalytic range of C1994.
A loss of rank on a set of positive measure forces many small positive singular values in the region of maximum rank.
The distance estimate of C3064 gives a criterion even when the ratios of consecutive derivative bounds have arbitrarily large jumps.

## Statement

### Variable rank

Let \(M\) be a [weight sequence](../audits/literature/Rai22/Yin_U001.md#weight-classes) with \(\mu_j=M_j/M_{j-1}\), \(a_j=1/\mu_j\), \(j\ge1\).
On the torus \(\mathbb T^d\), \(d\ge1\), use angles of period \(2\pi\), maximum distance in the circle metrics and Haar probability \(m\).
Use the Roumieu bound for smooth functions
\[
           \|\partial^\alpha f\|_\infty\le C R^{|\alpha|}M_{|\alpha|}
                            \quad(\alpha\in\mathbb N^d)                 \tag{1}
\]
with some \(C,R>0\).
For a finite rectangular matrix \(A\) of such functions set
\[
 \begin{split}
 b_A(x)&=\int \#\{i:0<\sigma_i(A(y))\le x\}\,dm(y),\\
 J_q(A)&=\int\sum_{i:\sigma_i>0}(\log^-\sigma_i(A(y)))^q\,dm(y),
                 \qquad \log^- u=\max(0,-\log u)\quad(u>0),
 \end{split}
\]
counting singular values with multiplicity.
For each \(q>0\) the following two assertions are equivalent.

* Some such matrix has rank not constant almost everywhere and \(J_q(A)<\infty\).
* The series
  \[
                          \sum_{j\ge1} j^q a_j                         \tag{2}
  \]
  converges.

If \(\sum_j a_j=\infty\), every matrix has constant rank almost everywhere and \(b_A(x)\le C_A x^\gamma\) on \(0<x\le1\) for some \(\gamma>0\).
If \(\sum_j a_j<\infty\), a single nonnegative scalar on this torus can have varying rank and satisfy \(J_q<\infty\) **exactly** at those \(q>0\) for which (2) converges.
For \(M_j=(j!)^s\), \(s\ge1\), the criterion for existence at order \(q\) is \(s>q+1\).

### The size of the region in question

Suppose \(\sum_j a_j<\infty\) and use \(W_M(t)\) of C3064 (1).
For nonempty proper closed \(E\subset\mathbb T^d\) put
\[
      D_E(y)=\operatorname{dist}(y,E),\qquad
      V_E(w)=m\{0<D_E\le w\}.
\]
For a matrix \(A\) with maximum rank \(r>0\) take \(E\) to be the set where **all** its \(r\)-minors are flat, including vanishing of the values.
This is a closed subset of the locus of smaller rank, and the difference is null.
If \(E\ne\varnothing\), then for some \(c>0\)
\[
                 b_A(e^{-t})\ge V_E(c W_M(rt))
                    \qquad(t\text{ sufficiently large}).              \tag{3}
\]
If \(E\) is empty there is a power estimate as above.

Conversely, take **any** nonempty proper closed \(E\), allowing measure zero.
For every nonincreasing \(U(t)>0\) on \(t>0\) with \(U(t)\to0\) and \(U(t)\ge W_M(t)\), there is a scalar \(b\) satisfying (1), \(0\le b\le1\), with zero set \(E\), flat at every point of \(E\), such that
\[
 \begin{array}{ll}
   D_E(y)\le c_0 U(t) &\Longrightarrow b(y)\le e^{-t},\\
   D_E(y)> C_0 U(t) &\Longrightarrow b(y)\ge c_0 e^{-t}
 \end{array}
                  \qquad(t\text{ sufficiently large}).               \tag{4}
\]
One can arrange that \(b\) is a fixed positive constant on a neighborhood of any given compact subset of the complement.
In dimension one with \(E\) symmetric under inversion one can take \(b\) even.
The constants in (1), (4) and the constant region can be fixed independently of \(U\), with \(M,E,d\) and the given compact set fixed.
The starting threshold may depend on \(U\).
For \(U=W_M\) this gives
\[
                  b_b(e^{-t})\asymp V_E(W_M(t)) .                       \tag{5}
\]
Here \(b_b\) denotes the positive singular count of the scalar \(b\).
For arbitrary \(E\) the integrability of \(t^{q-1} V_E(W_M(t))\) at infinity is therefore necessary and sufficient for some matrix with this prescribed set of flat maximal minors to have finite \(J_q\).
The assertions concern pointwise matrix rank before integration, with no division by a group index.

## Argument

### Elementary properties of the neighborhoods

For a fixed \(K\ge1\), \(V_E(Kw)\le C_{K,d}V_E(w)\) for small \(w>0\).
Here one needs control of the measure **outside** \(E\), even for a thick \(E\).
Take a maximal \(w\)-separated set in \(\{w<D_E\le K w\}\).
It is finite by compactness, and balls of radius \(2w\) about it cover this set.
From each center follow a shortest path to \(E\) to a point with \(D_E=w/2\), moving at most \(K w\).
Balls of radius \(w/4\) there are contained in \(\{0<D_E\le w\}\).
Their overlap is bounded in terms of \(K,d\) because the original centers are \(w\)-separated and all centers contributing at a point lie in a ball of radius \((K+1)w\) about it.
Comparing volumes of balls proves the estimate, using the original portion \(0<D_E\le w\) as well.
Hence fixed positive multipliers of the argument of \(V_E\) give comparable values.

If \(0<m(E)<1\), then \(V_E(w)\ge c_E w\) for small \(w\).
Indeed the average over translations \(z\) of \(m((E+z)\setminus E)\) is \(m(E)(1-m(E))\).
Take a translation attaining at least half the average and divide its shortest representative into \(\lceil\pi/w\rceil\) equal steps.
The measure gained in the final translate relative to \(E\) is at most the sum of the gains in consecutive steps.
Each of these is at most \(V_E(w)\) by translation invariance.
This gives the lower bound.

### Maximal minors and the integral criterion

Products satisfy (1) with changed constants, since \(M_i M_j\le M_{i+j}\) by monotonicity of the ratios and \(M_0=1\).
Apply this to each minor.
At a nonflat zero of some \(r\)-minor, some real directional derivative of a real or imaginary part of positive order is nonzero.
A neighborhood has a power bound for the sublevel measure of that minor, by the segment and divided difference argument of C1994 in the proof of its endpoint assertion (2).
A countable subcover shows that the lower rank locus outside \(E\) is null.
When \(E\) is empty a finite cover, including neighborhoods with a minor bounded away from zero, gives the global power estimate.
Indeed at a point of rank \(r\) a positive singular value at most \(x\) bounds every \(r\)-minor by \(x\|A\|_\infty^{r-1}\), by the exterior power norm.
The identically zero matrix has zero positive count.
If \(\sum a_j=\infty\), (7) of C3064 and its level argument exclude a flat point of any nonzero minor.
In fact along a unit segment direction in maximum norm the derivative bounds are \(C(d R)^j M_j\).
Normalize by \(C\) and rescale distance by \(d R\).
The cost of crossing the levels from zero is infinite, so every line from a flat point would have zero restriction.
The proof of that comparison only needs nondecreasing \(\mu_j\).

Now let \(\sum a_j<\infty\).
Apply C3064 (2) along shortest segments from a nearest point of \(E\), with the same normalization.
For all \(r\)-minors together use common constants and take level parameter \(r t+B\) with \(B\) fixed large.
On \(D_E\le c W_M(rt)\), each such minor has absolute value at most \(C e^{-rt-B}\) for large \(t\), choosing \(c>0\) small by the fixed-shift property in C3064.
Choose \(B\) large enough for the norm of the matrix of \(r\)-minors to be at most \(e^{-rt}\).
At rank \(r\) this bounds the product of the positive singular values, so the smallest is at most \(e^{-t}\).
This proves (3).

For the weight calculation put
\[
           n(u)=\#\{j:a_j>u\},\qquad
           \Phi(u)=\sum_j\log^+(a_j/u)
                        =\int_u^\infty n(v)\,\frac{dv}{v}.
\]
Then \(W_M(t)=\int_0^{s(t)} n(v)\,dv\), where \(\Phi(s(t))=t\).
Integrating nonnegative functions in the other order gives
\[
 \begin{split}
 \int_0^\infty t^{q-1}W_M(t)\,dt
       &=\frac1q\int_0^\infty n(v)\Phi(v)^q\,dv\\
       &=\frac1{q(q+1)}\int_0^\infty \Phi(u)^{q+1}\,du .               \tag{6}
 \end{split}
\]
Indeed \(\Phi(u)^{q+1}=(q+1)\int_u^\infty n(v)\Phi(v)^q\,dv/v\) by local absolute continuity away from zero.

Put \(p=q+1\).
We have \(\Phi(u/2)\ge(\log2)n(u)\), while
\[
        \Phi(u)=\int_1^\infty n(u v)\,\frac{dv}{v}
          \quad\Longrightarrow\quad
        \int_0^\infty\Phi^p\le p^p\int_0^\infty n^p.
\]
For the last implication use Jensen's inequality for the probability density \(v^{-1-1/p}/p\) on \([1,\infty)\), with integrand \(p v^{1/p} n(uv)\), and integrate in \(u\).
Finally,
\[
           \int_0^\infty n(u)^p\,du
                   =\sum_{j\ge1} a_j(j^p-(j-1)^p)
                   \asymp_p\sum_{j\ge1} j^q a_j
\]
by telescoping and integration, allowing infinite values.

By integration over levels,
\(J_q(A)=q\int_0^\infty t^{q-1}b_A(e^{-t})\,dt\).
Open or closed upper endpoints give the same integral.
If the rank varies on sets of positive measure, \(0<m(E)<1\).
Thus (3), the neighborhood bounds and (6) prove necessity of (2) after the change of variable \(t\mapsto r t\).
For a prescribed nonempty \(E\) the same reasoning gives necessity of the integral test using \(V_E\).

### Constructing a function for an arbitrary closed set

Choose \(w_0>0\) less than \(\sum_j a_j\) and so small that the given compact set, if nonempty, is contained in \(\{D_E>4w_0\}\).
Require also that this open set is nonempty and \(w_0<1\).
Set \(w_k=2^{-k}w_0\) for \(k\ge0\).
Let \(t_k>0\) satisfy \(W_M(t_k)=w_k\), possible uniquely by C3064 (1) and continuity, since the width goes from \(\sum a_j\) to zero.
Write \(s_k=s(t_k)\), and let
\[
           T_k=\inf\{t>0:U(t)<w_k\}.
\]
Then \(t_k\le T_k<\infty\).

We adapt the maximum norm construction of [Rai22, Proposition 3.11, pp. 14–15](../literature/pdf/Rai22--arxiv-v2.pdf#page=14).
At this scale use **truncated** lengths
\[
                    l_{k,j}=\min(a_j,s_k)/8,\qquad j\ge1 .
\]
They sum to \(w_k/8\).
The convolution density of [Lemma 3.3](../literature/pdf/Rai22--arxiv-v2.pdf#page=12), shifted to be centered, is even, has integral one and support in \([-w_k/16,w_k/16]\).
The evenness holds for the sum centered at half the total length by taking limits of the centered finite convolutions.
The integral norm of its \(n\)-th derivative is at most \(2^n/(l_{k,1}\cdots l_{k,n})\), also for \(n=0\) with empty product.
Take the product density in \(d\) coordinates.
By monotonicity of the lengths the same integral bound holds for every derivative of total order \(n\).
Indeed the product of the initial segments of lengths in the denominators is at least the product of the first \(n\) lengths.
Thus the bound is at most
\[
                16^n M_n \prod_{j=1}^n\max(1,a_j/s_k)
                       \le 16^n M_n e^{t_k}.                          \tag{7}
\]

Convolve the indicator of \(3w_k/4\le D_E\le9w_k/4\), lifted periodically, against this product probability density with ordinary Lebesgue measure.
Write \(b_k\) for the result.
It is between zero and one, is one on \(w_k\le D_E\le2w_k\) and has support in \(w_k/2\le D_E\le3w_k\), by the distance inequality.
Its derivatives satisfy (7) by differentiating the kernel.
Using the scale zero kernel also form \(b_*\) from the indicator of \(D_E\ge3w_0/2\).
It vanishes for \(D_E\le w_0\) and equals one for \(D_E\ge2w_0\).
Set
\[
                   b=\frac18\left(b_*+\sum_{k\ge0}e^{-T_k} b_k\right).
                                                                         \tag{8}
\]
At most four of the scale supports meet at any given point since their possible widths have ratio at most six.
Thus \(0\le b\le1\), and \(b=1/8\) for \(D_E>3w_0\).
Every point outside \(E\) is covered by a region where at least one summand before weighting equals one.
In dimension one the required inversion symmetry follows from evenness of the density and of the indicators.

For every fixed order \(n\) the derivatives of the weighted scale terms tend to zero uniformly.
Indeed the sharper bound from the first expression of (7), after multiplication by \(e^{-T_k}\), is at most \(16^n e^{-t_k}s_k^{-n}\) once \(s_k<a_n\) for \(n\ge1\).
For \(n=0\) use the weights themselves.
By the definition of \(t_k\), for large \(k\) we have
\(e^{-t_k}\le s_k^{n+1}/(a_1\cdots a_{n+1})\).
Since \(s_k\to0\), bounded overlap gives uniform convergence in each derivative.
Each term vanishes in a neighborhood of \(E\), so all jets vanish there in the limit.
The last bound of (7) and \(T_k\ge t_k\) give (1) uniformly in \(U\), including the fixed contribution from \(b_*\).

For large \(t\), when \(D_E\le U(t)/2\), the far term vanishes and all contributing scales have \(w_k\le U(t)\), whence \(T_k\ge t\).
This gives \(b\le e^{-t}\).
When \(D_E>2U(t)\), either the far term equals one or some scale satisfies \(w_k\le D_E\le2w_k\) with \(w_k>U(t)\).
Then \(T_k\le t\).
This proves (4), for example with \(c_0=1/8,\ C_0=2\).
It avoids any continuity assumption on \(U\).

For \(U=W_M\), the lower estimate of the count follows from the first line of (4), excluding \(E\).
For the upper estimate use the second line at \(t-\log(2/c_0)\), so outside the resulting neighborhood the value is at least \(2e^{-t}\).
The shift property and the comparison of the \(V_E\)'s prove (5).
This gives the sufficiency assertion for each prescribed \(E\).
For the existence statement with varying rank take \(E\) to be the product of a nondegenerate proper closed arc with the remaining circles.
Then \(V_E(w)=w/\pi\) for small \(w\).
Equations (5) and (6) prove the simultaneous criterion for all \(q>0\).
For \(M_j=(j!)^s\), use \(a_j=j^{-s}\) in (2).

The construction uses the finite-order cutoffs for flat zeros in C925 as motivation.
The estimate (7) uses the full sequence of lengths to control every derivative order with two constants.
The comparison with C1994 is confined to the abelian part.
No passage from the pointwise rank criterion to integral rank on passing to a finite group extension is used here.

## Current assessment

[Selected decision](#decision-reviewed-variable-rank)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T09:59 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A series criterion for the existence of variable pointwise rank with a given finite logarithmic moment, and estimates with a prescribed closed set and a variable neighborhood width. |
| argument | [Argument](#argument) | Small maximal minors near flat points, integration of the distance formula, and construction on successive neighborhoods using truncated lengths. |
| dependency | [C3064](Yin_C_A3064_v1.md#decision-reviewed-levels) | The distance bound in (2), its normalized derivative argument including (7), the definition of the width and its stability under bounded shifts. |
| dependency | [Rai22, Lemma 3.3 and Proposition 3.11](../literature/pdf/Rai22--arxiv-v2.pdf#page=12) | The density estimates and the construction using maximum norm neighborhoods on pp. 11–15, with the truncation and summation proved here. |
| dependency | [C1994](Yin_C_A1994_v1.md#decision-reviewed-shear-weights) | The finite derivative argument in the proof of (2) for a local power estimate. |
| support | [C925](Yin_C_A0925_v1.md#decision-reviewed-smooth-interval) | Approximation away from flat zero sets on the line. |

### Decision reviewed-variable-rank

| Field | Value |
| --- | --- |
| date | 2027-01-02T10:05 |
| status | proved |
| reason | Maximal minors give a neighborhood of small positive values outside their common flat set. Integrating the width replaces its inverse function by the series in (2). The truncated interval lengths realize the required exterior volumes with one derivative bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A series criterion for the existence of variable pointwise rank with a given finite logarithmic moment, and estimates with a prescribed closed set and a variable neighborhood width. |
| argument | [Argument](#argument) | Small maximal minors near flat points, integration of the distance formula, and construction on successive neighborhoods using truncated lengths. |
| dependency | [C3064](Yin_C_A3064_v1.md#decision-reviewed-levels) | The distance bound in (2), its normalized derivative argument including (7), the definition of the width and its stability under bounded shifts. |
| dependency | [Rai22, Lemma 3.3 and Proposition 3.11](../literature/pdf/Rai22--arxiv-v2.pdf#page=12) | The density estimates and the construction using maximum norm neighborhoods on pp. 11–15, with the truncation and summation proved here. |
| dependency | [C1994](Yin_C_A1994_v1.md#decision-reviewed-shear-weights) | The finite derivative argument in the proof of (2) for a local power estimate. |
| support | [C925](Yin_C_A0925_v1.md#decision-reviewed-smooth-interval) | Approximation away from flat zero sets on the line. |
| review | [R3060](../audits/reviews/Yin_R_A3060_v1.md#finding) | Independent check of the moments, both directions, the prescribed closed set, and the constants for arbitrary profiles and dimensions. |
