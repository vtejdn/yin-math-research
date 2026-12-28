---
author: Yin
---

# Scalar logarithms with a common kernel and slow spectral decay

## Finding

At 2026-12-28T12:59 UTC I independently checked for Yin the entire statement and proof selected by [C2197 v1, initial decision](../../claims/Yin_C_A2197_v1.md#decision-initial).
I worked in an isolated agent context, took no part in development and formed my findings from the fixed proposal, its required inputs and the governing rules without proposer discussion or prior verdicts on the proposal.
I find the argument valid, including the three equivalences with [A0002](../../tasks/Yin_T_A0002_v2.md#contract).
The constructions assume failure of A0002.

### Reading the two indices

Both tuples in [C1402](../../claims/Yin_C_A1402_v1.md#decision-reviewed-scalar-windows) have sum strictly below one, giving all three positive scalars on one group.
The finite Gram argument gives integrability even with kernel, since the truncated logarithm with value zero at zero is upper semicontinuous for \(\delta<1\).
In particular \(tF_B(t)\le 2\int_{t/2}^{t} F_B(v)\,dv\to0\).

On the cylinder of \(n\) intervening zeros the [weighted return](../../claims/Yin_C_A2196_v1.md#decision-reviewed-ineffective-decay) contributes \(n+1\) powers before the correction.
Both shifts commute with their respective weights and the two resulting readings commute with the cylinder projections.
The [array product](../../claims/Yin_C_A0395_v1.md#decision-reviewed-powers) remains associative by bilinearity in three dimensions and simultaneous translations preserve the index difference.
Equation (5) follows on each pair of cylinders even for an arbitrary zeroth slice.
The central coordinate stays infinite cyclic even for the empty array.
The circle integral for its difference from one is justified by the stated integrable bound.
The extensions preserve amenability and torsion-freeness, and the shifts generate all required translates of finitely many lamps.

For cut probability \(q>0\), the [interval calculation](../../claims/Yin_C_A1093_v1.md#decision-reviewed-universal-tails) assigns weight \(q^2(1-q)^{r-1}\) to the summed trace on \(r\) sites.
Its first moment is one, so the positive and negative logarithms of the triangular blocks have uniformly bounded integrals, also for the unitary weights in (4).
For \(Y_e\) the first reading is fixed under the outer shift, while the second readings are independent across sites.
Exactly the uncut sectors contribute \(\log 2\) per unit trace, including the complement of the first marker.
Counting one positive singular value per block of length at least \(N\) gives the geometric tail in (8) without a factor of \(r\).

### Elimination and compression

The [HS07 ring and product rule](../literature/HS07/Yin_U001.md#affiliated-logarithms) apply after normalization and rescaling of each finite corner trace.
All inverse gates have pivots with both logarithmic parts finite.
Prescribing the old output leaves the old input as the last unknown with pivot \(\pm T\) after eliminating the old auxiliary block.
Each [shear](../../claims/Yin_C_A1753_v1.md#decision-reviewed-sparse-difference) has logarithm zero since conjugation by a diagonal sign change gives its inverse.
Thus no inverse gate changes the logarithm.
In (9) each discarded \(1-b\) is annihilated on both sides, and on the retained summand the pivot \(a^2\) contributes \(2\mathcal P(a)\) and restores the original bit.
The remaining system has full rank, proving the exact common kernel and (10).
For the graph restriction the input map has full affiliated image on the chosen spectral summand and kernel dimension \(m/2\).
Only the selected output survives, so subtracting that same kernel dimension in the spectral bound preserves the punctured mass.

The rotated supports are disjoint at the position of \(h_0\).
The row partial isometry therefore transports the same input kernel for every index, adding a fixed orthogonal complement.
The positive product measure has factors of mass \(r\) and \(\rho\), giving the two coefficients \(2\rho\) and \(4r\) after squaring.
The threshold is uniform because \(2\log 2>1\) and \(h\) is fixed.
Together with \(Nq\ge1/2\) this gives \(c_1=\rho/(8\exp(1))\).
The chosen subsequence then gives ratios exceeding \(c_1 2^{l+1}\) eventually.

### Computability and limits

The unused negative slice reads \(X\) without changing (6), and bounded simulation and finite lamp operations give the converse word problem reduction.
Only \(w^e\) varies in the word.
The binary sums fill \([0,1/2]\), and both possible digit sequences at a dyadic ambiguity are individually computable.
The difference assertion requires only this individual degree equality.
The known kernel masses permit exact subtraction of the regularized zero contributions in the upper approximations to \(D_0\).
Enumeration gives upper approximations to the other summand in (1), so the jump computes their sum by deciding strict threshold crossings.
When the two upper approximations add to within \(\eta\) of a known lower bound for the sum, each individual excess is at most \(\eta\).
This yields the reverse reduction in (3) without assuming \(D_0\) computable in \(X\).
A rate cutoff \(M\) excludes first stages \(j\ge J_*\) with \(2^{j+2}\ge M\), so finite simulation decides the jump.
In the other direction [C2189](../../claims/Yin_C_A2189_v1.md#decision-reviewed-two-letters) leaves only zero squares with nonzero kernel under A0002.

I checked the cited inputs at their stated interfaces, including the recorded HS07 source scope.
[C1235](../../claims/Yin_C_A1235_v1.md#decision-reviewed-coded-periods) serves only as a comparison with binary coding using torsion.
The original source proofs, the full dependency chains and Task completion lie outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2197_v1.md#statement) | All quantifiers, common kernel, interval and tail bounds, degree assertions, rates and three equivalences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2197_v1.md#argument) | Whole proof, including equations (1)–(10), all declared input interfaces and the computational reductions. |
