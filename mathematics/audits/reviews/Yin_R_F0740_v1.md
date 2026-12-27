---
author: Yin
---

# Independent review of the prescription with a growing number of levels

## Finding

At 2026-12-27T11:03 UTC an isolated review agent for Yin checked the complete conditional argument of [Yin_C_F0736_v1](../../claims/Yin_C_F0736_v1.md#statement) as submitted at 2026-12-27T10:59 UTC.
The reviewer had no part in developing the proof and received the candidate, its specified mathematical inputs and the review instructions without prior findings, proposer discussion or defenses.

**Verdict.** The conditional prescription follows with the stated cost and simultaneous disk quantifier.
I found no gap in the implication.
The tolerances and fixed dimensions, including the common length bound \(K'\), precede the choice of \(A\).
The simultaneous hypotheses must hold for the resulting \(h\) on one eventual event outside the stated deterministic exceptional sets.
This review leaves their verification to any application and gives no conclusion about spectral convergence or completion of the Task.

### Selection and normalization

A violating disk gives expected incidence count at least \(2\theta hn\) for the chosen assignments.
The upper bound \(hn\) forces probability at least \(\theta\) of reaching \(\theta hn\), which requires at least \(\theta n/2\) sites with at least \(\theta h/2\) incidences each.
In particular the leaf sets are chosen once per site even though its failing levels may vary.

For the determinant construction the support, the span reductions and the exceptions of any one quantile row cost at most \(|P|+(D+1)m\le\beta_n n\).
Scaling annihilators gives \(\mathcal U\subset B\).
Replacing a maximizing row gives \(Q(zA_0)\ge\|z\|_\infty\), hence the lower Gram bound \(m/(2r_0)\) after up to \(m/2\) further site deletions.
The common columns in (1) allow one orthogonal projection losing at most \(gK'\) dimensions, with the same lower bound on the remaining range.
The logarithmic determinant estimate divided by the leverage threshold costs, relative to \(m\), at most
\[
 O\!\left(h^2L^{C_0}(L+L^{C_1})d_n^{-1/2}\right)=o(1).
\]
Thus \(G^{-1}\preceq 2(I+G)^{-1}\) eventually.
For normalized sampling the contribution of one site to any unit quadratic form is at most \(2g d_n^{1/2}/n\) and the contributions sum to one.
Negative correlations give the stated variance bound.
The sphere net costs \(\exp(O(h))=n^{o(1)}\) against \(O(n^{-1/2})\) for each deviation, and extension from the net loses at most \(\lambda_0/16\).
The probability of touching more than \(\theta n/4\) failing centers is at most \(8(k_0+1)\lambda_0/\theta<1/4\).
The induced graph bound then leaves enough centers for \(S\) disjoint from its leaves.
The bound on each \(\Lambda v\) in (3) uses only \(\|A_0v\|\le\sqrt{r_0}E_n\) and \(G_J\succeq\lambda_0 m I/(8r_0)\).
This avoids any lower bound on the conditioning of the target span.

### Uniform sampling

Realification followed by the map \([I,\mathrm i I]\) recovers the complex covariance by congruence.
Each omitted unit real eigenvector has complex norm one, so the discarded positive matrix has trace at most \(2r d_n^{-4a}=o(1)\).
This proves the claimed complex surjectivity and inverse bound for \(U\).
The discarded real covariance bound in (4) controls each scaled coordinate separately.
Using the full reflected vector on a pair preserves the covariance bounds, and the scaled summand bound is \(O(d_n^{-1/4+2a})=O(d_n^{-3a})\).
Thus the coordinate exponential estimate at \(L\) applies to all copies at logarithmic union cost \(O_A(L)\).

For the difference of two independent copies of one summand, the second moment in direction \(t\) is twice the original variance.
The cosine estimate therefore gives Gaussian decay for the product of characteristic functions throughout the frequency box, since \(p\sqrt R=o(d_n^{3a})\).
The squared sinc majorant costs at most \(8/p\) per coordinate before integrating that Gaussian.
Consequently the base in (6) is independent of \(R\).
The occupancy threshold retains the factor \(C_6^R\), and its binomial tail absorbs the grid of logarithmic size \(O_A(L)\).
The scaled lists have squared Euclidean norm at most \(R+2r\).
Their net costs \(O(hnL)=o(nL^2)\) in logarithms, and changing to a net point moves the sums by \(O(n^{-3})=o(1/p)\).
The grid slack covers every translated cube used later.
Independence between rows for fixed lists therefore yields the simultaneous table bound, including lists chosen after sampling.

### Corrections and differential rank

I read bounded sums as having a uniform bound on the sum of absolute coefficients, as required in the reduction to a listed target.
For that target, separation on the constrained ball gives the normalized complex functional by balance.
Its restriction after composition with \(X_i\) has norm at most \(C_9/M_0\) on the constraint kernel.
Subtracting the component in the row span gives (8), also for redundant constraints.
The correction is exact since \(\rho v=1\) and no corrected site is a leaf.
The change of the old side belongs to the span of the individual images.
After applying \(\Lambda\) its norm is \(O(nh r_0\sqrt{n/m}\,E_n/M_0)\), smaller than any fixed negative power of \(n\).
The bounded right inverse of \(U\) gives (10), and the \(k\) remaining coordinates per row carry the entire kernel of \(\Lambda\).

Deleting output rows outside \(I_0\) and input columns outside \(I\) costs at most \(D(n-|I_0|)+D|J|\) in rank.
The variations \(v y\) at the distinct failed slots change the old equations in \(B=\operatorname{ran}P_0+\operatorname{ran}P_1\).
Canceling those changes leaves arbitrary and independent residual rows \(y\) in (8).
This adds \(b_0|\mathcal F|\) to the lower rank bound.
The relaxed event requires rank first on all of \(I\).
Restriction drops at most \(D|I\setminus I_0|\) equations and then deletes only zero columns of the remaining differential.
This order permits the good rows to depend on the whole table while the relaxed event for one word uses only that word.

The affine normalization leaves \(d_*-1+s'\) parameters per failure.
The common matrices and forces cost \(D(R+k+|P|+q_n)\), and the common constraints cost \(hb_0s_0\).
The leaf coefficients are exposed before the rectangle is sampled.
The \(Rg|J|\) list entries can be independent complex variables because their actual values are real at the witnesses.
The discarded lists occur only in witness tests.
Thus (11) includes every variable needed for the common quadratic equations and the evaluation polynomials, with one parameter per axis even for two drives.

### Interpolation and area

At each witness its own list gives the centers for every competing word.
On the strip in the proof, \(p|\Im t|=O(\sqrt h\,d_n^{-a})=o(1)\), and the same bound holds for \(p|t|\) on the diagonal.
The odd multiple angle polynomial therefore has the stated decay and diagonal lower bound.
The one-dimensional squared kernel sum costs \(O(H)\).
Including the occupancy and diagonal normalization, the squared row norm costs at most
\[
 \left[2L^2(4C_6 C_{14}H)^R\right]^{|I_0|}
       =\exp(O(hn\log L)).
\]
The trace bound gives the claimed number of independent columns.
For a common subset of \(q'\) equations, their differentials are jointly onto at every selected witness.
At the least total exponent in a relation the homogeneous Taylor part consequently forces a separate vanishing evaluation combination for each multi-index.
Independence of the columns rules this out.
With degree allowance \(hnp\), \(m'\asymp hn\) and \(0<q'=O(hn)\), the two binomial bounds in (14) have fixed bases after extracting the powers of \(p\).

Division by \(p^{R|I_0|}\) leaves the exponent coefficient
\[
 -c_*|\mathcal F|+k|I_0|+D|I\setminus I_0|+(D+Rg)|J|+\ell_n
     +O(h^2+hq_n).
\]
Dividing by \(hn\) gives at most \(-\gamma+\gamma/8+\gamma/8+\gamma/16+o(1)\).
This includes bounded \(h\) because \(K/h\le K/A\).
The loss \(O(hn\log L)\) is \(o(hns_n)\).
Averaging over words recovers the independent rectangle law for each fixed choice without imposing the preliminary tests on that law.
The single assignment cost \(k_0|S|\log n\) is absorbed by (2), and the failed table probability remains summable after the same unions.
These estimates use only \(s_n/\log L\to\infty\) and \(s_n\le L\) for the count, including the indicated powers \(L^\alpha\) conditional on the same inputs.

At fixed size, normalization of \(\rho\) can use a nonzero coordinate of the chosen target on each of finitely many measurable pieces.
Compact witness boxes and positive lower bounds on a selected minor give the measurable relaxed event by countable union.
Its product area exceeds \(n^{-h}\) with summable probability because \(h\log(nV)=o(nL)\) for fixed \(V>0\).
A chart of zero area contains no tested disk.
Adding the deterministic exceptional area and dividing by the smallest disk product area gives at most \((1+o(1))\pi^{-h}n^{-h/2}\), uniformly over disks.
This contradicts the incidence lower bound without selecting disks measurably or imposing independence between sizes.

### Scope of source checks

I checked the cited local constructions at the interfaces below and verified the dimension estimates directly.
The elementary probability, finite-dimensional separation, linear algebra and integration steps require no additional substantive external input here.
I found no unresolved source dependency in this implication.
This review does not certify the other conclusions of the cited Claims, the simultaneous recovery hypotheses, or any separate choice of regularization for a singular denominator.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0736_v1.md#statement) | All conditional hypotheses and the simultaneous prescription on disks, including the cost and coupling. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0736_v1.md#argument) | Complete proof from the parameter choices and incidence count through the area conclusion. |
| [Finding](#finding) | [Column selection](../../claims/Yin_C_F0736_v1.md#columns) | Quantile, projected Gram estimates, sampling and disjoint centers. |
| [Finding](#finding) | [Row samples](../../claims/Yin_C_F0736_v1.md#table) | Real decomposition, whole-vector tails and small boxes, uniform occupancy and nets. |
| [Finding](#finding) | [Corrected equations](../../claims/Yin_C_F0736_v1.md#equations) | Single-word event, complex variables, rank and restriction to good rows. |
| [Finding](#finding) | [Evaluation rank](../../claims/Yin_C_F0736_v1.md#rank) | Kernel estimates, independent products and both degree bounds. |
| [Finding](#finding) | [Probability and area](../../claims/Yin_C_F0736_v1.md#probability) | Word averaging, assignments, measurability and uniform disk conclusion. |
| [Finding](#finding) | [Task setting](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular finite evaluations as context only. |
| [Finding](#finding) | [Incidences](../../claims/Yin_C_F0725_v1.md#incidences) | Fixed leaf sets with different failed levels. |
| [Finding](#finding) | [Component convention](../../claims/Yin_C_F0727_v1.md#statement) | Signed arrays and identity drives with the new direct raw bound. |
| [Finding](#finding) | [Prescription](../../claims/Yin_C_F0727_v1.md#prescription) | Target list, widths, assignments, measurable solutions and disk quantifiers. |
| [Finding](#finding) | [Leaf equations](../../claims/Yin_C_F0681_v1.md#width) | Postselection and the fixed exposed edge maps. |
| [Finding](#finding) | [Full system](../../claims/Yin_C_F0727_v1.md#full) | Stacking, supported forces and unmasked Gaussian lists. |
| [Finding](#finding) | [Target images](../../claims/Yin_C_F0727_v1.md#images) | Separate drift and noise images used in corrections. |
| [Finding](#finding) | [Quantile](../../claims/Yin_C_F0719_v1.md#gram) | Determinant maximization and surviving directions. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_F0725_v1.md#columns) | Removing the ranges of the common coefficients. |
| [Finding](#finding) | [Real decomposition](../../claims/Yin_C_F0719_v1.md#table) | Nominal Gram decomposition and complex inverse. |
| [Finding](#finding) | [Whole vectors](../../claims/Yin_C_F0727_v1.md#table) | Joint coordinates on each pair and reflected signs. |
| [Finding](#finding) | [Failure rows](../../claims/Yin_C_F0715_v1.md#levels) | Dual normalization and separate exact corrections. |
| [Finding](#finding) | [Differentials](../../claims/Yin_C_F0715_v1.md#equations) | Target variations and the old rank bound. |
| [Finding](#finding) | [Evaluation polynomials](../../claims/Yin_C_F0715_v1.md#rank) | Approximate real points and witness-dependent centers. |
| [Finding](#finding) | [Independent products](../../claims/Yin_C_F0681_v1.md#grid) | Least homogeneous order and monomial multiplier count. |
| [Finding](#finding) | [Area test](../../claims/Yin_C_F0681_v1.md#area) | Existence tests and integration on the product. |
