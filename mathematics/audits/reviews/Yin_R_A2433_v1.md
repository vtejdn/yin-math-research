---
author: Yin
---

# Independent review of the determinant bound across ordered cuts

## Finding

At 2026-12-29T21:31 UTC I found the full argument of [C2462 v1](../../claims/Yin_C_A2462_v1.md#decision-initial) valid through its initial decision, Git blob `c3054686afbadf3aafc3eebfb97fcd95718be0bc`.
I reviewed it as an isolated agent with no role in developing the proof.
I read the proposal, checked its cited inputs at the scopes below and compared the conclusion with the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
I received no proposer discussion or prior review conclusions about the proposal.
This finding covers the criterion, including the block extension, with the established inputs used at their stated interfaces.
It does not re-audit their full proofs or establish that the required orders approximate the rank for general matrices.

### Stationarity and the logarithm

Right translation by \(g\in G\) carries the entire block at \(x\) to the block at \(x\rho(g)\).
It intertwines \(B\), the past projections for the translated order and the corresponding compressed inverses.
Thus the normalized columns assemble covariantly on the original row space over \(G\).
Past orthogonality makes the resulting operator an isometry, and faithfulness and finiteness of the stationary trace make it a unitary \(U\).
The vector at \(1\in G\) in each coordinate gives exactly the \(N\)-trace on its root block.

Both terms involving \(W_r'\) in \(M_r'\) vanish because \(W_r'\) takes values in the past.
Since \(M_r\ge I\), the differentiated logarithm under the trace has an integrable resolvent bound proportional to \((1+s)^{-2}\), uniform on the parameter interval.
The derivative is the block trace of the \(r,r\) entry of
\[
                U^*B^{-1/2}AA^*B^{-1/2}U .
\]
Taking the expected root sum gives the derivative of \(\mathrm t\log B\), proving (4) from the common zero value.
Every earlier row annihilates the extended \(K\) since any such row touching its columns lies in the same cut component.
The minimum therefore dominates \(I+tD_rD_r^*\).
The fixed output widths bound the normalized logarithms for \(t\ge2\) up to a constant depending on \(\|A\|\), which gives the rank inequality in (2).

### Changes of components and heights

For any realized nontrivial finite component, its rows and the exterior columns adjacent to them must be included.
Its columns and the exterior rows adjacent to them must be excluded.
These conditions suffice and give a unique lifetime from the last required inclusion to the first required exclusion, even in a dense order.
The two lists are finite and nonempty.
Transport between these two events accounts for every creation and destruction, including splits and mergers.
Right invariance equates the expected outgoing and incoming sums over all types at the root.
With bounded component sizes these sums are finite by bounded degree and the successive row estimate for the height.
Rank changes are \(d_r\) and \(-d_c\) since the kernel dimensions drop by \(d_r\) and \(\dim H_c\), respectively, while the column event also removes \(\dim(c)\) input dimensions.

In (1) changing the section gives separate kernel translations, and moving the sites gives a common conjugation up to these translations.
Conjugating a single row back by \(\sigma(y)\) leaves the multiplier \(\sigma(q)\sigma(x)\sigma(y)^{-1}\in N\) on the input side of each \(a_e\).
Distinct terms use distinct column sites, so these unitaries transport the restricted domain and kernel without changing heights.
The remaining coordinate selection and zero insertion are free in C2356 (1).
Thus (4) of that claim charges at most \(p(T_i)\) once for this row and zero for the column projection.
The projections needed for the height belong to the regular closure by taking kernels and closed ranges.
Removing a zero coordinate preserves height by direct sum additivity.
Consequently the two kernel height changes cancel in expectation, leaving the column contribution \(h(H_c)-\mathcal P(F_c)\ge0\).
Isolated sites have zero changes.
The zero-price examples use C676 by restriction of an ambient height, or for \(N=1\) by the integer Gram coefficient.

### Truncation and consequences

The initial segments form a closed subset of the compact product.
At each site, absence and each specified finite component are determined by finitely many coordinates, so a finite subcover bounds component sizes there.
A connected finite witness containing the site with every row before every column makes the threshold test measurable and equivariant.
Deleting edges at sites exceeding the threshold leaves each fixed event component unchanged eventually and only restricts individual rows.
Ranks are bounded by site widths.
For heights, the joint nonnegative sum of the two image heights, \(-\mathcal P(F_c)\) and \(\dim(i)\log^+\|A\|-\mathcal P(D_r)\) over the respective roots has expectation at most \(a+\sum_i\dim(i)\log^+\|A\|\).
Fatou's lemma gives both finiteness and the first inequality of (3) without a moment assumption on sizes.

On the positive spectrum, subtracting the rank term replaces the integrand by \(\log(t^{-1}+s^2)\), decreasing to \(2\log s\).
At equal ranks this yields the full first-line bound for \(\mathcal P(A)\).
For rank approximation, first take the sequence limit at fixed \(t\) in the second line of (3).
The zero-price sign conclusion for \(N=1\) inherits this rank condition.
If \(\mathcal P(A)<0\), one fixed \(t>1\) gives the uniform positive lower bound \(r(A)-\Phi_A(t)/\log t\) on the gap.
For scalar sites with \(N=1\), the earlier rows relevant to linear dependence are confined to the finite component.
Independence at every row gives full rank in the square case and hence injectivity by faithfulness.
For example, over the trivial group with all rows first, the upper triangular \(3\times3\) matrix with ones on and above the diagonal has this independence despite the singular matched minor on rows \(1,2\) and columns \(2,3\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2462_v1.md#statement) | All site and cut hypotheses, rank counts, logarithmic bounds, finiteness, rank approximation, gap and scalar case. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2462_v1.md#argument) | Whole proof through the initial decision, including block covariance, differentiation, component lifetimes, heights, truncation and spectral limits. |
| [Finding](#finding) | [C512](../../claims/Yin_C_A0512_v1.md#decision-reviewed-matching-bounds) | Finite algebra of bounded covariant fields and faithful trace from the expected root diagonal. |
| [Finding](#finding) | [C2356](../../claims/Yin_C_A2356_v1.md#decision-reviewed-iterated-cost) | Prices in (1), height axioms and restriction inequality (4) on the actual regular closure. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Zero-price height existence, subgroup restriction, coordinate translations and inner conjugations in the examples. |
| [Finding](#finding) | [C1630](../../claims/Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Positive interpolation in the proof of (7) for a stationary order, with the block argument checked separately here. |
