---
author: Yin
---
# Fixed weights in the three-term descent and ordered products

## Finding

At 2026-12-24T01:00 UTC I independently checked the full [C1526 proposal](../../claims/Yin_C_A1526_v1.md#decision-initial) of 2026-12-24T00:59 UTC.
I worked in a separate agent context without involvement in the proof, using the fixed proposal, its mathematical prerequisites and the applicable rules.
I received no development discussion, defense or earlier review of this proposal.
Both conclusions hold, including the asserted uniformity and the integral specialization.

### Terminal comparisons

The first hypothesis supplies the selection itself.
The [induced entries and comparison](../../claims/Yin_C_A1499_v1.md#induction-and-homogeneous-binomials) need only the coset coordinates, invariance of level comparisons under right translation by the preimage and normality of \(K\), as checked in [C1501](../../claims/Yin_C_A1501_v1.md#consequences-of-the-selection).
These conditions hold even when the selected subgroup is nonnormal.
Each edge preserves its individual logarithm while induction scales the trace of the sum by the index.
Switching a cycle matching reverses the return up to conjugacy, so either choice leaves a binomial of infinite order degree and hence full rank and nonnegative logarithm under the respective hypotheses.
Each column contributes one matched label.
Under the second hypothesis the [C1503 selection](../../claims/Yin_C_A1503_v1.md#selecting-a-term-or-reducing-the-triple) applies again after every replacement since the translated degrees remain distinct and generate a nontrivial subgroup of \(Q\).
In the ordered case at least two cosets differ, so one extreme can be made the unique maximum.
In both cases the labels, levels and matching can all be fixed before choosing the extension, block size or coefficients.
The affiliated conclusion also follows directly from the rank comparisons, including the [dimension growth argument](../../claims/Yin_C_A1503_v1.md#finite-products-and-rank) on an infinite branch.

### Weight calculation

In the order \(A,B,C\) of [C1502](../../claims/Yin_C_A1502_v1.md#the-four-finite-graphs), I get the signed occurrence matrices
\[
 M_1=\begin{pmatrix}1&0&0\\0&-1&2\\-2&2&1\end{pmatrix},
 \qquad
 M_2=M_3=M_4=\begin{pmatrix}0&0&1\\-1&2&0\\2&1&-2\end{pmatrix},
\]
where the subscripts here number the four table rows.
Counting isolated edges, the identity matching of the extra cycle in row 2 and the backward pivots gives, in order,
\[
 b^{\mathsf T}=(3,1,0),\quad (4,3,2),\quad (2,0,2),\quad (1,1,2).
\]
Adding the corresponding \(b^{\mathsf T}\) to any row of its matrix gives nonnegative counts of total \(5,10,5,5\), respectively.
The [regularized comparison](../../claims/Yin_C_A1502_v1.md#quantitative-comparison) keeps exactly this pivot contribution at the same \(t\), before taking a minimum.
Translations and subgroup restriction preserve the spectral laws, and permutations preserve both norms used in the proof.
The absolute column sums are three, giving both the maximum norm contraction of the transpose divided by the index and the factor three for the \(1\)-norm of the logarithm column.

Subtracting \(\Phi_j(\eta)^{\mathsf T}l_j\) from \(L_t(S_j)\) in (3) leaves at least \((L_t(S_{j+1})-\eta^{\mathsf T}l_{j+1})/n_j\).
This gives the claimed composition order and a nonnegative terminal remainder for a finite sequence.
For an infinite sequence the nested images shrink to one point for the chosen sequence.
At fixed \(0<t\le1\) the numerator of the remainder is bounded below by \(r\log t-3^k\|l_0\|_1\).
This lower bound is nonpositive, so dividing it by \(5^k\) still gives a valid lower bound tending to zero.
Only after this limit does one remove \(t\), by decreasing convergence with the integrable upper bound from \(S_0\) at \(t=1\).
The argument therefore gives one vector for all inputs without requiring uniqueness across different choices of covers.

### Ordered products and sources

The column permutation of \(C\) leaves only \(A_d\) and negative identities on the triangular diagonal.
Together with a common lift in each homogeneous diagonal this gives the three required units.
The lower block equations give \(v_j=T_{j-1}\cdots T_1v_1\) for \(2\le j\le d\), so the first row contributes \(A_jT_j\cdots T_1\) in precisely the stated order.
The Schur elimination uses a unit triangular block, and at \(d=1\) the displayed matrix already equals \(R\).
With summed traces the last two summands have logarithms \(\ell(A_d)+\sum_j\ell(X_j)\) and \(\ell(A_d)+\sum_j\ell(Y_j)\).
Thus the leading coefficient receives weight \(\theta_x+\theta_y=1-\theta_0\).
Integral group-ring intermediates are bounded and enter no lower bound, so the nonnegative case follows even when some weights vanish.

The cited interfaces suffice.
I checked the trace and logarithmic conventions against [C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) and its [HS07 source record](../literature/HS07/Yin_U001.md#affiliated-logarithms), and the level comparison against [C1425 (5)](../../claims/Yin_C_A1425_v1.md#levels-and-ordered-cosets).
[C1513](../../claims/Yin_C_A1513_v1.md#factoring-at-one-regular-point) supplies only the companion pattern.
The calculation here needs no commutation or tensor hypothesis.
I found no missing source input at this scope.
I used the established prerequisites at their invoked interfaces without reauditing the original literature or rerunning the finite classification behind C1501.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1526_v1.md#statement) | Both alternatives, uniform weights, affiliated units, ordered products and the integral case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1526_v1.md#argument) | All terminal comparisons, four signed count tables, finite and infinite pullbacks, ordered elimination and the cited interfaces. |
