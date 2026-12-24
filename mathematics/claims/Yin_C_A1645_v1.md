---
author: Yin
---
# Determinant and finite relation tests on a sampled support graph

A stationary choice of rows and columns at the trace rank gives a bipartite graph by retaining each nonzero entry between them.
Cutting this graph into finite pieces at arbitrarily small vertex cost suffices for a lower bound on the logarithm of an integral matrix.
The bound includes the entropy cost of the selection.
When the graph already has finite components, one can also solve finite right sides in the closed range by finite vectors and generate the Hilbert kernel by finite relations.

I obtained these tests for Yin on 24 December 2026 UTC along [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S3](../strategies/Yin_S_A0003.md#route) for [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).
The group can be any countable group.
Compare the cutting hypothesis for a quotient with central projections in [C519](Yin_C_A0519_v1.md#definition-of-the-random-graph).
Here the two selections are governed by the actual support projections of one operator.

## Statement

### Graph and determinant

Take a complex group-ring matrix \(T\) on \(n\) input and \(m\) output types, with supports \(P,Q\) of \(|T|\) and \(|T^*|\) respectively.
Use the [trace, logarithm and selections of C1632](Yin_C_A1632_v1.md#a-submatrix-on-the-support-dimension).
In particular \(E,F\) are the diagonal projections for determinantal samples of \(P,Q\), with **any** stationary coupling.
Their separate entropies are \(h_E,h_F\) with independent uniform priorities and trivial original background.
The graph has as vertices the selected column and row sites, with an edge for each nonzero matrix entry of \(B=FTE:E\to F\).
Write \(r=\mathrm t(P)\), and let \(D\) bound the numbers of entries in each row and column of \(T\) that are nonzero.

Assume that for each \(\epsilon>0\) one can delete vertices of total density at most \(\epsilon\) so that every remaining component is finite almost surely.
Density means the sum of the probabilities at the root sites, and the deletions and selections must be jointly stationary, allowing extensions.
For integral \(T\) this implies
\[
  \boxed{\quad \mathcal P(T)\ge \tfrac12(h_E+h_F)
    \ge \tfrac14\left(\sum_{i\text{ input root}} H(P_{ii})
                      +\sum_{j\text{ output root}} H(Q_{jj})\right).\quad}  \tag{1}
\]
Here \(H\) is the binary entropy with natural logarithms and zero boundary values.
In particular the first lower bound is positive if the trace rank is nonintegral.

If the components are already finite, let \(N_i\) be the number of input sites in the component of a selected input \(i\), with zero at omitted sites.
For \(L>1\) with \(L\ge\|T\|\) and integers \(k\ge1\),
\[
 \int_{(0,L^{1-k})}\log(1/t)\,d\mu_{|T|}(t)
 \ \le\ \log L\sum_{i\text{ input root}}\mathbb P(N_i>k).             \tag{2}
\]
The same bound holds for the positive singular values of \(B\).
Thus tightness of these sizes at a common upper norm bound and fixed dimensions suffices for uniform integrability at zero.

### Relations and right sides

Return to arbitrary complex coefficients and allow infinite components.
Write \(c_{00}\) for the finitely supported vectors in the appropriate space.
Put
\[
  \kappa(T)=\dim_G\ker T-
                    \dim_G\overline{\ker T\cap c_{00}},
\]
where the dimensions use the summed group trace.
Call an omitted column bad if one of its nonzero entries meets a selected row in an infinite component.
Then
\[
   \kappa(T)\le\sum_{i\text{ input root}}\mathbb P(i\text{ bad})
     \le D\sum_{j\text{ output root}}
             \mathbb P(j\text{ selected in an infinite component}).  \tag{3}
\]
The corresponding result holds for \(T^*\) with the sides exchanged.

If all components are finite almost surely, then
\[
 \overline{\ker T\cap c_{00}}=\ker T,\qquad
             T(c_{00})=Q\ell^2\cap c_{00},                            \tag{4}
\]
where \(Q\ell^2\) is the closed range space \(\overline{\operatorname{ran}T}\).
In fact the selected columns form an algebraic basis of \(T(c_{00})\) and restriction to the selected rows identifies this space with all finitely supported vectors there.
Both properties hold simultaneously almost surely.
Equations (4) also hold for the adjoint.
For integral \(T\), rational finite relations suffice for the closed complex span, and rational finite right sides in \(Q\ell^2\) admit rational finite preimages.

If the component sizes have a deterministic common bound almost surely, there is a group-ring matrix \(V\) with
\[
                     TVT=T,\qquad r=\mathrm t(VT).                  \tag{5}
\]
Its coefficients may be taken in the field generated over the rationals by those of \(T\).
The orthogonal projection onto \(\ker T\) has entries in the division closure of \(\mathbb C G\) among the affiliated operators.

## Argument

### Cutting at small cost

By [C1632 (2)](Yin_C_A1632_v1.md#a-submatrix-on-the-support-dimension) the operator \(B\) is injective with dense range on the indicated spaces.
Any finite component therefore gives a square nonsingular block since both \(B\) and its adjoint are injective on their respective domains.
To implement deletions, first drop the specified input vertices.
Drop also all selected input neighbors of the specified output vertices, retaining all outputs.
The total lost input density is at most \((1+D)\epsilon\), by transporting a unit from each deleted output to each of its selected input neighbors.
Invariant transports have equal expected sums sent and received over all root types, by changing the translating index in each term as in [C1414](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths).
The resulting graph still has only finite components, since the deleted output vertices now stand isolated.
The restriction \(B_\epsilon\) to the remaining input is injective there.

On each of its finite blocks with at least one input the Gram determinant is a positive integer.
Thus the sum of the logarithms of the singular values in the block is nonnegative.
To pass to the expected trace, distribute each input diagonal of each of the positive and negative parts of the logarithm equally to all inputs of the same block.
These are nonnegative transports.
The positive sum is bounded by the input density times \(\log^+\|T\|\), with \(\log^+0=0\).
The negative sum is at most the positive sum after the redistribution, proving \(\mathcal P(B_\epsilon)\ge0\).

On the original input space put zeros on omitted columns.
The expected trace of \((B-B_\epsilon)^*(B-B_\epsilon)\) is at most \(\|T\|^2(1+D)\epsilon\).
By telescoping moments, Cauchy–Schwarz and polynomial approximation, the singular value laws converge weakly on a common compact interval as \(\epsilon\downarrow0\).
One can compare each pair on its own probability space since the law of \(B\) is fixed.
Subtract their atoms at zero, which converge by the trace bound on removed inputs and injectivity on retained inputs.
In the remaining measures integrate \(\log\max(t,a)\), \(0<a<1\), and then decrease \(a\) to zero.
This gives \(\mathcal P(B)\ge0\), hence the first inequality in (1) by C1632.

By [C1632 (1)](Yin_C_A1632_v1.md#projection-sampling), \(h_E\) equals minus the trace logarithm of \(EPE\) on \(E\).
At each selected input the spectral measure of that positive contraction in the coordinate vector has mean \(P_{ii}\).
Jensen's inequality for the logarithm and the single site probabilities give
\[
                      h_E\ge\sum_i -P_{ii}\log P_{ii}
\]
over the input roots.
Apply this also to the complement, which is determinantal with kernel \(1-P\) by [the pattern formula](Yin_C_A1631_v1.md#finite-probabilities) and has the same entropy.
Averaging the two bounds and repeating the argument on the output proves (1).

For (2), when the graph already has only finite components, a block on \(l\) inputs has product of singular values at least one, so its smallest singular value is at least \(L^{1-l}\).
Only blocks with \(l>k\) can contribute.
On each such block the negative sum is at most \(l\log L\), giving the bound for \(B\) by the same redistribution.
The comparison \(b_T\le b_B\) in [C1632 (3)](Yin_C_A1632_v1.md#a-submatrix-on-the-support-dimension) gives the result for \(T\) by integration of the nonnegative decreasing function on the positive half line in (2).

### Finite relations from inversion

For every good omitted column \(i\), meaning one that is not bad, \(FT\delta_i\) meets only finitely many finite components.
Invert their square blocks to find \(w\) finitely supported on \(E\) with
\[
                         FTw=FT\delta_i.
\]
By [C1632 (1)](Yin_C_A1632_v1.md#projection-sampling) applied to \(Q,F\) and taking adjoints, \(F\) is injective on \(Q\).
Thus \(\delta_i-w\in\ker T\cap c_{00}\).
The projection of the closed space generated by finite relations onto the omitted sites has closure containing the entire coordinate space of good omitted columns.
These spaces and maps are covariant in the enlarged probability space.
By polar decomposition its image dimension is at most that of the source.
The latter dimension equals \(\dim_G\overline{\ker T\cap c_{00}}\), since this source is deterministic.
The omitted sites have density \(n-r=\dim_G\ker T\).
Subtracting gives the first inequality in (3), and counting neighbors by transport gives the second.

When all components are finite this proves the kernel identity by faithfulness of the trace.
For any finite right side \(y\in Q\ell^2\), invert the finitely many blocks meeting \(Fy\).
Again injectivity of \(F\) on \(Q\) gives \(Tw=y\).
The same construction starting with arbitrary finite data on \(F\) and injectivity of \(B\) show the two basis assertions.
All the arguments hold on a single event of probability one.
Rationality follows from inversion of the finite nonsingular rational blocks and, for the kernel, by ordinary rational elimination on each finite input support.

### An algebraic inner inverse

With a common component size bound let \(W\) be the block inverse extended by zero on unselected outputs and with image on selected inputs.
The inverse entries come from a finite list, since \(T\) has a finite alphabet of entries.
The degrees and sizes give finite propagation in a fixed list of group displacements by following paths inside each block.
This gives a uniform operator bound.
The calculation of preimages gives \(TWT=T\).
Taking expectation gives (5) with \(V=\mathbb E W\) a group-ring matrix by invariance and finite propagation.
Indeed \(VT\) is idempotent with kernel \(\ker T\).
In the orthogonal decomposition by its range and the orthogonal complement its diagonal blocks are the identity and zero.
The range has trace dimension \(r\) by polar decomposition, proving the trace assertion.
The equation \(TVT=T\) on this fixed displacement list is a finite linear system over the field of the coefficients, so a solution over that field exists.

In fact if all components are finite and \(Q\) is the identity, even without a size bound one may solve for the finitely many output root vectors using (4) and extend the finite preimages by translation to get \(TV=I\).
The adjoint gives the corresponding conclusion when \(P\) is the identity.

Finally set \(J=I-VT\).
The orthogonal projection onto the range of this idempotent, namely \(\ker T\), equals
\[
             JJ^*\left(I+(J-J^*)^*(J-J^*)\right)^{-1}.
\]
This follows by writing \(J\) in block form with first row \((I,X)\) and second row zero on the range and its orthogonal complement.
The positive matrix being inverted is bounded below by the identity.
Elimination with positive invertible diagonal pivots gives its inverse over the division closure, since the successive Schur complements are still bounded below by the identity by minimization.
Thus the asserted projection entries belong to this closure.
No integrality of the trace of an arbitrary group-ring idempotent is used.

## Current assessment

[Selected decision](#decision-reviewed-graph-cuts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:47 |
| status | open |
| reason | The cutting, graph inversion and division closure conclusions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arithmetic bounds from cutting the selected graph, tail estimates by block size, finite relations and group-ring inner inverses. |
| argument | [Argument](#argument) | Column deletion, transfer of logarithmic costs, inversion on finite components and the projection formula. |
| dependency | [C1632](Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | Projection restriction, entropy cost, injectivity, density and comparison of positive singular counts. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite pattern probabilities and the complement law. |
| dependency | [C1414](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) | Stationary trace and transport. |

### Decision reviewed-graph-cuts

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:51 |
| status | proved |
| reason | I accept the proof after independent inspection of the cut comparison, the integral tail estimate, the finite right sides and the construction of group-ring inverses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Arithmetic bounds from cutting the selected graph, tail estimates by block size, finite relations and group-ring inner inverses. |
| argument | [Argument](#argument) | Column deletion, transfer of logarithmic costs, inversion on finite components and the projection formula. |
| dependency | [C1632](Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | Projection restriction, entropy cost, injectivity, density and comparison of positive singular counts. |
| dependency | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Finite pattern probabilities and the complement law. |
| dependency | [C1414](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) | Stationary trace and transport. |
| review | [R1605](../audits/reviews/Yin_R_A1605_v1.md#finding) | Independent inspection of the full statement and proof, including both one-sided conclusions and the projection formula. |
