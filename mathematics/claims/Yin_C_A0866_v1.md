---
author: Yin
---

# Which similarity costs occur on the projective line?

The [directional test](../tasks/Yin_T_A0009_v1.md#flexible-milestones) for commuting elements has two potential losses.
A linear combination can identify different spectral points, and the change of metric for the pair can be too large for tracial \(L^2\).
We determine the possible costs simultaneously in all directions of a pair.

## Statement

For commuting bounded \(X,Y\) in a von Neumann algebra with a faithful normal tracial state, write
\[
            f([a:b])=v(aX+bY),\qquad V=v(X,Y),
\]
using the minimum tracial \(L^2\) similarity cost of [C862](Yin_C_A0862_v1.md#a-single-direction), with \(+\infty\) allowed.
The function is well defined since nonzero scaling preserves normality.

Exactly the following pairs \(V\in[1,\infty]\), \(f:\mathbb P^1(\mathbb C)\to[1,\infty]\) occur.

1. \(f\le V\), and for each finite \(r<V\) the set \(\{f\le r\}\) is finite.
2. If \(f(c)=1\) at some point \(c\), then \(f(b)=V\) for every \(b\ne c\).

In particular \(V=\sup f\).
When \(V=\infty\), finiteness of the individual tests can occur at an arbitrary countable set of directions provided the finite costs have only finitely many entries below any fixed finite level and satisfy condition 2.
In the finite case the deficits from the generic cost can decay arbitrarily slowly.

Every permitted pair occurs for commuting contractions in the **same hyperfinite type \(\mathrm{II}_1\) factor**.
One can arrange a common affiliated similarity \(S\) to bounded normal elements with
\[
                    \tau(|S|^p)+\tau(|S^{-1}|^p)<\infty
                              \qquad(0<p<2).                        \tag{1}
\]
When \(V\) is finite one can take this \(S\) minimizing at \(p=2\).
For \(V=\infty\) no common similarity with both second moments finite exists.

## Argument

### Necessity

By [C865](Yin_C_A0865_v1.md#sublevel-sets-and-convergence), at each finite level \(r<V\) the sublevel in \(\mathbb C^2\) is a finite union of proper linear subspaces.
Here it is proper since a sequence of distinct projective directions gives convergence of the costs to \(V\).
Pass to projective points to obtain condition 1, using the common upper bound from C862.
It also follows that \(f=V\) except possibly at countably many points, by taking a countable sequence of levels approaching \(V>1\).
If \(V=1\) this holds everywhere.

Cost one at \(c\) means its linear combination \(Z\) is normal.
Let \(T\) denote any independent combination and suppose \(v(T)\) is finite.
Since \(T\) commutes with \(Z\), it commutes with the orthogonal spectral measure of \(Z\) by [C860](Yin_C_A0860_v1.md#consequences-at-all-matrix-levels).
Those projections also commute with \(T^*\) and hence with the entire \(W^*(T)\).
The intrinsic positive optimizer for \(T\) is affiliated with this algebra.
It leaves \(Z\) unchanged under conjugation, so it works for the pair using the invertible change of coordinates.
Thus \(v(T)=V\).
If \(v(T)=\infty\), the common cost is already infinite.
This proves condition 2.

### Matrix factors

For \(k\ge1\) put \(u=\sqrt{k^2-1}\) and use
\[
      Q(k)=\begin{pmatrix}1&u\\0&0\end{pmatrix},\qquad
      S(k)=\frac{1}{\sqrt{k}}\begin{pmatrix}1&u\\0&k\end{pmatrix}.
\]
The two rank-one idempotents \(Q(k),I-Q(k)\) both have ordinary trace norm \(k\).
The similarity \(S(k)\) conjugates \(Q(k)\) to the first coordinate projection.
Its squared singular values are \(k\pm\sqrt{k^2-1}\), by the determinant and trace of its Gram matrix.
Thus both \(S(k)\) and its inverse have squared normalized \(L^2\) norm \(k\) and operator norm at most \(\sqrt{2k}\).

Use a finite tensor product of such factors with \(Q_l=Q(k_l)\) acting in factor \(l\).
For a combination \(\sum_l \lambda_l Q_l\), call an index active when its coefficient is nonzero.
Suppose all subset sums of the active coefficients are distinct.
The spectral idempotents are then tensor products, with one of \(Q_l,I-Q_l\) at each active index and the identity at every other index.
The sum of their normalized trace norms is
\[
                             \prod_{l\ {\rm active}} k_l .           \tag{2}
\]
This follows by multiplication of singular values under tensor products, including the identity factors.
In particular it holds for an empty active set.

We will use rows indexed by \(n\), each a finite tensor product of this kind with coefficients given by bounded measurable functions on a probability space.
Use normalized matrix traces integrated over each row, and combine the rows by positive weights \(p_n\) summing to one in a direct product of von Neumann algebras.
For a fixed direction, if the active subset is constant almost everywhere in each row and the distinctness assumption holds almost everywhere, the cost is exactly the weighted sum of (2), allowing infinity.

Here are the details of this last assertion.
The constant tensor product of the \(S(k_l)\) in a row gives a boundedly invertible similarity in that row.
The row measure is the corresponding pointwise spectral integral, a finite sum of measurable idempotents times indicators of the eigenvalues belonging to the test set.
It is unique by C860.
Any global finite-variation resolution restricts to that one in each row since the restriction has norm on \(L^1\) at most \(1/p_n\).
Partitions by successively refined square grids on a fixed bounded region containing the spectrum of the combination separate all the finitely many distinct eigenvalues at each point eventually.
Use half-open cells and include the complement.
The finite sums of pointwise normalized trace norms increase under refinement by the triangle inequality and converge to (2).
By monotone convergence, after integration and summation these give the asserted weighted sum as a lower bound for variation.
Conversely when the sum is finite the assembled measure has at most that variation.
It is countably additive in trace norm by rowwise additivity with tails bounded by the remaining weighted sum.
It is multiplicative in the affiliated algebra and integrates to the element row by row.
The exact cost now follows from [C859](Yin_C_A0859_v1.md#idempotents-of-finite-variation) and [C860](Yin_C_A0860_v1.md#two-tests-on-the-regularized-inverse).

### A normal direction

If \(V=1\), take both elements zero.
If \(V>1\) and \(f(c)=1\), choose a nonzero vector \((d_1,d_2)\) in the kernel of the linear functional represented by \(c\).
Use \(X=d_1 Z,\ Y=d_2 Z\) with \(Z\) bounded of cost \(V\).
For finite \(V\) take \(Z=Q(V)/V\).
For infinite \(V\) take rows \(n\ge1\) of weights \(p_n=2^{-n}\), with \(Z_n=Q(2^n)/2^n\).
The sum of the costs diverges, while (1) follows using \(S(2^n)\) and \(\sum_n 2^{-n}2^{np/2}<\infty\).
Scale the vector to make both elements contractions.
Condition 2 gives the requested function.

### Allocating the exceptional values

Assume now \(V>1\) and every \(f(c)>1\).
List the exceptional directions \(c_j\) with \(v_j=f(c_j)<V\) in nondecreasing order of \(v_j\), starting with \(j=1\).
The list may be empty, finite or countably infinite.
Condition 1 permits this ordering and forces \(v_j\to V\) in the infinite case.
In particular the infimum of all \(f(c)\) is greater than one.

Choose \(1<s_0<\inf f\) finite.
Use \(u_j=v_j\) for existing indices and \(u_j=V\) beyond a finite list.
For \(n\ge1\) set
\[
      s_n=s_0+\frac{n}{n+1}\big(\min(u_{n+1},s_0+n)-s_0\big).
\]
Then the \(s_n\) strictly increase to \(V\) and \(s_{j-1}<v_j\) at every listed point.
Put \(W_0=s_0,\ W_n=s_n-s_{n-1}>0\) for \(n\ge1\).

For every listed \(j\) choose numbers \(a_{nj}\in(0,1]\) equal to one for \(n<j\) and satisfying
\[
                      \sum_{n\ge0}W_n a_{nj}=v_j .                 \tag{3}
\]
For \(V<\infty\) take the constant \((v_j-s_{j-1})/(V-s_{j-1})\) for \(n\ge j\).
For \(V=\infty\) put \(L_j=v_j-s_{j-1}>0\).
Take \(a_{nj}\) for \(n\ge j\) to be the average of \(e^{-(t-s_{j-1})/L_j}\) over the interval \([s_{n-1},s_n]\).
The total integral over this tail is \(L_j\), proving (3).

Let \(J_n\) consist of the listed indices at most \(n\) and write
\[
                      R_n=W_n\prod_{j\in J_n}a_{nj}.
\]
Choose for \(n\ge1\)
\[
       0<p_n\le \min(R_n,2^{-n^2-2}(1+W_n)^{-n}),\qquad
       p_0=1-\sum_{n\ge1}p_n .
\]
Then \(p_0>0\) and \(p_0\le R_0=s_0\).
In row \(n\) take the tensor factors of (2) indexed by \(J_n\cup\{0\}\), with
\[
                      k_{nj}=a_{nj}^{-1},\qquad k_{n0}=R_n/p_n .
\]
All are at least one.
Their product is \(W_n/p_n\).

### Realizing the losses with one pair

In row \(n\), for each \(j\in J_n\) choose a unit vector \(d_j\in\mathbb C^2\) annihilated by \(c_j\) in the complex bilinear pairing.
Let \(D_j\) be that vector times a scalar uniform on \([0,1]\).
Also take \(D_0\) with two coordinates uniform on \([0,1]\).
All the real uniform variables in a row are independent.
Use their product Lebesgue space for the center of that row.
Define the two coordinates simultaneously by
\[
           (X_n,Y_n)=
             \sum_{j\in J_n\cup\{0\}} 2^{-j-1} k_{nj}^{-1} D_j Q_j .
\]
They commute and have norm at most one by the choice of coefficients and \(\|Q_j\|=k_{nj}\).

Fix any nonzero direction \(c\).
The index zero is active almost surely, since \(c\cdot D_0\) has no atoms.
Among the other indices only the one with \(c=c_j\) projectively, if present, is inactive almost surely.
The active coefficients are independent and atomless, so every nonempty signed sum using signs \(1,-1\) vanishes with probability zero by conditioning on the other terms.
There are only finitely many potential subset collisions in each row.
Formula (2) therefore applies for this \(c\).
The null set may depend on \(c\), which is sufficient since the cost in each direction integrates over that same fixed row probability.
The operators and trace are fixed for all directions.

For any unlisted direction the weighted cost in row \(n\) is \(W_n\), giving total \(V\).
For \(c_j\) the weighted row cost is \(W_n a_{nj}\), including rows \(n<j\), so (3) gives exactly \(v_j\).
This gives the required function.
The cost of the pair is its supremum by C862, or directly by the lower bound in any unlisted direction and the common similarity below.

### Integrability and the ambient factor

Let \(S\) be the affiliated unit given in row \(n\) by the tensor product of its \(S(k_{nj})\).
The rowwise inverse is affiliated as well, and both conjugated coordinates are bounded diagonal functions by the same coefficient bound.
Each of the two squared normalized \(L^2\) norms in the row is \(\prod_j k_{nj}=W_n/p_n\).
This gives optimality with equal norms when \(V<\infty\).
For \(0<p<2\) each weighted \(p\)-th moment is at most
\[
                 2^{(n+1)p/2} W_n^{p/2}p_n^{1-p/2}.
\]
It is summable because for large \(n\) the exponent \(n(1-p/2)\) is at least \(p/2\), absorbing the power of \(W_n\) and leaving quadratic exponential decay.
This proves (1).

Finally use the [infinite tensor product of two-by-two matrix algebras with normalized trace](../literature/pdf/AP18.pdf#page=28), in its tracial representation as in AP18, Section 1.6.
The diagonal algebra of the even factors supplies independent fair bits, since the finite cylinder probabilities are the products.
Splitting these bits into countably many infinite subsequences and using binary expansions supplies independent uniform variables, by testing dyadic intervals.
Use one variable to select the disjoint row intervals of lengths \(p_n\), and the rest for the row centers.
The odd factors supply arbitrarily many independent matrix tensor factors commuting with that diagonal algebra.
Thus the row algebras embed in the corresponding corners using the first required odd factors in each, with the indicated traces.
The normal inclusion of their product is the sum on disjoint projections of total trace one.
The sum preserves the trace by the product trace and normality, and the inclusion is faithful.
All the one-direction costs and the joint cost are preserved by [C864](Yin_C_A0864_v1.md#a-mixed-test-and-its-cost).
The affiliated similarity and its moments carry over by spectral truncation.
This realizes every allowed function in the specified factor.

## Current assessment

[Selected decision](#decision-reviewed-cost-functions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T04:58 |
| status | open |
| reason | Check necessity and the simultaneous construction in one factor, including infinite cost, finite nonempty exceptions and arbitrarily slow convergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The exact functions of similarity cost on the complex projective line and realizations satisfying every moment bound of order below two. |
| argument | [Argument](#argument) | Normal and generic directions, tensor idempotents, measurable eigenvalues, allocation of positive weights, integrability and a trace-preserving inclusion. |
| dependency | [C865](Yin_C_A0865_v1.md#decision-reviewed-directional-sampling) | Deterministic convergence and finiteness of the subspace cover at each strict level. |
| dependency | [C864](Yin_C_A0864_v1.md#decision-reviewed-family-integration) | Cost invariance under normal trace-preserving inclusions and finite-cost optimizers. |
| dependency | [C862](Yin_C_A0862_v1.md#decision-reviewed-common-direction) | Common cost and cost of directions, including equality off the exceptional subspaces. |
| dependency | [C860](Yin_C_A0860_v1.md#decision-reviewed-resolvent-variation) | Individual intrinsic optimizers, affiliated commutation and uniqueness of representing measures. |
| dependency | [C859](Yin_C_A0859_v1.md#decision-reviewed-minimal-metric) | Minimum and variation of a finite or measurable spectral resolution. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=28) | Section 1.6, printed pp. 22–24, concrete infinite tensor product model of the hyperfinite factor. |

### Decision reviewed-cost-functions

| Field | Value |
| --- | --- |
| date | 2026-12-20T05:02 |
| status | proved |
| reason | Finite sublevels and a normal direction give the necessary restrictions. The row weights and independent continuous coefficients realize every permitted choice with all moments below order two in one fixed factor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The exact functions of similarity cost on the complex projective line and realizations satisfying every moment bound of order below two. |
| argument | [Argument](#argument) | Normal and generic directions, tensor idempotents, measurable eigenvalues, allocation of positive weights, integrability and a trace-preserving inclusion. |
| dependency | [C865](Yin_C_A0865_v1.md#decision-reviewed-directional-sampling) | Deterministic convergence and finiteness of the subspace cover at each strict level. |
| dependency | [C864](Yin_C_A0864_v1.md#decision-reviewed-family-integration) | Cost invariance under normal trace-preserving inclusions and finite-cost optimizers. |
| dependency | [C862](Yin_C_A0862_v1.md#decision-reviewed-common-direction) | Common cost and cost of directions, including equality off the exceptional subspaces. |
| dependency | [C860](Yin_C_A0860_v1.md#decision-reviewed-resolvent-variation) | Individual intrinsic optimizers, affiliated commutation and uniqueness of representing measures. |
| dependency | [C859](Yin_C_A0859_v1.md#decision-reviewed-minimal-metric) | Minimum and variation of a finite or measurable spectral resolution. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=28) | Section 1.6, printed pp. 22–24, concrete infinite tensor product model of the hyperfinite factor. |
| review | [R822](../audits/reviews/Yin_R_A0822_v1.md#finding) | Independent check of both directions of the classification, finite and infinite variation, realization on one probability space, and the factor inclusion. |
