---
author: Yin
---

# Common matrix restrictions and masked Gaussian tests

## Finding

At 2026-12-27T14:13 UTC I found the full argument of [Yin_C_F0763_v1](../../claims/Yin_C_F0763_v1.md#statement) valid, including the zero and rank-deficient cases.
I reviewed it as an isolated agent outside proof development, starting with the fixed candidate and checking the stated mathematical input and the scope of Axis B.
I received no prior findings or development discussion.
The scalar comparison supplies no premise.
The estimates do not settle the singular evaluation or convergence problems of Axis B.

### A single left contraction

Write \(A(c)=\sum_a c_aA_a\).
The scalar lower bound \(\tau t-\eta n\log t\) on each eigenvalue contribution, together with nonnegativity of the first logarithm, confines every nonempty sublevel set to a compact subset of the positive definite cone.
This holds even when the map \(c\mapsto PA(c)\) has a kernel.
For real perturbations in direction \(cc^*\), the first logarithm has derivative \(\operatorname{Tr}(S^2 PA(c)A(c)^*P)\) because \(L(cc^*)=PA(c)A(c)^*P\).
Thus the stationary equation (4) has the stated complex conjugations.
Summing it over the columns of \(G^{1/2}\) gives the trace identity since their outer products sum to \(G\).
Also \(L\) preserves order by the same rank-one formula, so \(cc^*\preceq(c^*G^{-1}c)G\) and \(SL(G)S=I-S^2\preceq I\) imply
\[
  \eta n\|SPA(c)\|^2
  \le \eta n\, c^*G^{-1}c
  =\|SPA(c)\|_{\rm HS}^2+\tau\|c\|^2 .
\]
On \(\ker P\), \(S=I\), so \(\operatorname{Tr}(I-(SP)^2)=r+\operatorname{Tr}(I-S^2)\).
One convergent subsequence of the positive contractions \(SP\) gives the asserted trace bound and the displayed inequality in the limit for every fixed \(c\).
The subsequence is independent of \(c\), and no lower bound on \(\|PA(c)\|\) enters.
For the zero space \(P,I\) work directly.

### The projection, the diagonal and measurability

Each eigenvalue on \(\operatorname{ran}E\) costs more than \(1/2\) in the trace deficit.
The sum of the \(A_a^*\operatorname{ran}E\) has dimension at most \(b'\operatorname{rank}E\).
Its orthogonal complement forces every \(AQx\) into \(\ker E\), where \(K^2\ge I/2\), including the eigenvalue \(1/2\).
This proves the second bound of (2) even for a smaller right projection, with its extra codimension charged separately.
On a retained site, \((AQ)_{ii}/Q_{ii}\) is the stated linear combination, bounded by \(2\|AQ\|\).
Cauchy–Schwarz bounds the multiplier by \(\|e_i^*D_j\|_2/\sqrt{Q_{ii}}\).
These computations require only the full matrix to belong to the space.

Summing \(1-Q_{ii}\) gives the claimed exceptional count.
In the example take the span of \(I+D\), a direct sum of \(m\) all-ones blocks.
Its generator has rank \(m<\eta n\) for \(m>1/\eta\), so (2) forces both \(KA=0\) and \(AQ=0\).
With \(P=I\) and \(4b^2\eta<1\) fewer than \(n\) sites are exceptional.
At every retained site \((DQ)_{ii}/Q_{ii}=-1\) cancels \(u(i)=1\).

For measurability I accept Coste, Theorem 2.6, October 2002 text, printed p. 28, at the scope of the [recorded source check](../literature/Cos00/readme.md#ordered-real-field) used by the real quantifier convention.
I checked the application without re-auditing the source proof.
For fixed sizes the feasible fibers are nonempty compact sets given by real polynomial tests with quantified coefficients and unit vectors.
Lexicographic minimization has a unique output and is first-order by comparison with every feasible tuple.
Preimages of open boxes are therefore semialgebraic, hence the choice is Borel.
The strict spectral cutoff is Borel, and the common right projection is the kernel projection of the stacked maps \(EA_a\), equally using any spanning list.
This also covers changes of rank.

### Conditional Gaussian estimate

Use the actual matrix tuples in \(\mathcal B^{d_n}\) with norm \(h=(n^{-1}\sum_l\|B_l\|_{\rm HS}^2)^{1/2}\).
If this space is zero, (5) follows from the term \(f\) alone.
For \(h=1\), (2) gives \(\sum_l\|B_l\|^2\le 1/\eta\).
Right deletion loses at most \(\operatorname{rank}(I-Z)/\eta\) in squared Hilbert–Schmidt norm and left projection loses at most \(\dim(V)/\eta\) more.
With the stipulated data fixed before the draws, \(T=\sum_l B_l Zg_l\) has covariance \(n^{-1}\sum_l B_l Z B_l^*\).
It and its compression have norm at most \(1/(\eta n)\) and trace at most one, with compressed trace at least \(3/4\).

Diagonalizing either covariance gives the exponential representation by circular Gaussianity, allowing zero eigenvalues.
For the upper and lower squared-norm tails at \(4\) and \(1/4\), the respective deviations from the means are at least \(3\) and \(1/2\).
Using \(u=\pm\eta n/8\) in the centered moment bound gives total failure probability at most \(2e^{-\eta n/32}\) per net point and prescribed subspace.
Real dimension at most \(2bd_n\) gives the stated packing bound.
Since \(bd_n=o(n)\), taking \(c_\eta=\eta/128\) absorbs both the net and the subspace list while retaining the required probability.

The full operator norm is at most \(2/(1-1/32)<3\), so the projected lower bound extends from the net with loss at most \(3/32\).
For \(y=f+T\) projection gives \(h\le4\|y\|\), whence \(\|f\|\le\|y\|+3h\le13\|y\|\).
Thus \(c=1/17\) suffices simultaneously, including tuples chosen after the draws.
The mask and subspace list must still precede the draws.
No unresolved proof or source issue remains within this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0763_v1.md#statement) | All matrix spaces, simultaneous bounds (1)–(3), measurable choices, cancellation and the stated application (5). |
| [Finding](#finding) | [Left contraction](../../claims/Yin_C_F0763_v1.md#argument) | Coercivity, stationarity, trace, order and the common limit including degenerate directions. |
| [Finding](#finding) | [Right projection](../../claims/Yin_C_F0763_v1.md#right) | Rank cost, simultaneous action, diagonal estimates and measurability. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_F0763_v1.md#example) | Block rank, retained sites and cancellation for a zero-diagonal perturbation. |
| [Finding](#finding) | [Gaussian bound](../../claims/Yin_C_F0763_v1.md#gaussian) | Full conditional assertion (5), mask loss, tails, uniformity and constants. |
| [Finding](#finding) | [Real quantifiers](../../claims/Yin_C_F0583_v1.md#convention) | Only the finite-dimensional semialgebraic choice convention. |
| [Finding](#finding) | [Coste, Theorem 2.6](../literature/Cos00/readme.md#ordered-real-field) | Recorded ordered-field statement and applicability to Borel selection. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation and limitation of scope only. |
