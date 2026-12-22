---
author: Yin
---
# Independent review of the integral frame formula in C1203 v1

## Finding

At 2026-12-22T02:35 UTC I reviewed the [C1203 v1 proposal](../../claims/Yin_C_A1203_v1.md#decision-initial) for Yin at Git blob `7363c2505fe6bc42996e3d56d0ba0efcf7f77163`.
I worked in a separate agent context and took no part in development or repair.
I formed my first findings from the statement, argument, input locators, applicable conventions and cited mathematics before reading the assessment or earlier reviews of the inputs.
I received no development discussion, author defense or prior verdict.

The argument establishes both infima, the restricted and grouped tests, and the weighted prime criterion, including the case of logarithm \(-\infty\).
The separation from stable finiteness follows for the same group on which the determinant bound fails.
The [conventions of A0008](../../tasks/Yin_T_A0008_v2.md#original-question) and [A0006](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) agree on square matrices.
The finding concerns this Claim only.

### Lower bounds and normalization

Replacing \(X=B^*B\) by \(T=X+\pi\) sends the kernel to spectral value one and leaves \(X\) unchanged on its orthogonal complement.
Thus (8) uses the summed trace on the \(n\) input coordinates, even for rectangular \(B\).
The residual in (9) projects onto \(\pi v\), so the output form dominates the strictly positive form of \(T\) on every nonzero vector.
Rational independence gives complex independence by a nonzero minor of the finite coefficient array.
Both Gram matrices are therefore positive definite, and the traces of the summands in (1) and (5) are \(d_i\) and \(\operatorname{Tr}(P_i^{-1}P_i)=r_i\), respectively.

Congruence by \(P_i^{-1/2}\) and the unitary change preserve the determinant ratio in (10) as the determinant of the transformed output.
The transformed input columns are orthonormal, and the compressed operator is diagonal with strictly positive diagonal entries.
The congruence comparison with this diagonal matrix gives the first inequality.
For the second, the scalar logarithm lies below its tangent at the positive spectral mean, even when its integral is \(-\infty\).
Summing bounded spectral readings uses rectangular trace cyclicity and exactly (5).
For the logarithm cut below, subtracting from a common upper bound permits monotone convergence without a domain assumption on the columns.
Taking \(d_i\) copies of the block of width one cancels its factor \(1/d_i\) in (5) and weights its log ratio by \(d_i\).
This preserves \(c\) and gives the factor \(1/(2c)\) in both formulae.

### Integral measurements and the limit

The signed coordinate terms have norm at most one, so \(y\) has spectrum in \([0,1]\).
The squared deviations in the average for \(I-Y^*Y\) contribute the mean of \(U_l^*U_l\) minus \(Y^*Y\).
The remaining coordinate projections include the full identity for a zero term.
Replication with rational scaling works on both sides of the rectangular matrix.
After removing the even powers, the two odd-\(j\) residual factors \(y\) and \(Y^*(I-YY^*)Y\) have column factors in the rational image of \(B^*\).
For \(j=1\) the intertwining identity moves the remaining powers of \(I-y\) past \(Y^*\).
For \(j\ge2\) the conjugating factor itself maps into that image over the rational group ring.
One common denominator for all columns and witnesses scales the entire identity by its square.
Discarding zero columns leaves a nonempty frame, with the second output square equal to \(d_i\) precisely on the retained zeroth group.

The sum of first output squares in group \(j\) is \(cL\,\mathrm t(yA_j)\), while its input sum is \(c\,\mathrm t(A_j)\).
This proves (12) on every positive-probability outcome.
For \(B=0\) only the zeroth outcome survives and the logarithm is zero.
In general the conditional mean minimizes squared error among functions of \(J_N\), and the competitor \(J_N/N\) has error \(\mathbb E[U(1-U)]/N\).
At \(U=0\) the count is zero surely, and the probability of a zero count on \(U>0\) tends to zero by domination.
Consequently each bounded continuous cutoff \(\log\max(Z_N,\delta)\) has expectations converging to those of the same cutoff of the stated limit.
Letting \(\delta\) decrease to zero gives the upper bound on the limsup by monotone convergence after subtraction from \(\log(L+1)\) for \(0<\delta\le1\).
Combining (8)–(10) with scalar concavity within each group gives
\[
   \frac{2\mathcal P_G(B)}{n}
   \le \frac{1}{nc}\sum_i d_i\log(e_i/d_i)
   \le \mathbb E\log Z_N .
\]
Thus the two objectives, after multiplication by \(n/2\), approach the claimed value even in the divergent case.
A strict negative value forces a finite failing test.

### Prime powers and group quantifiers

Invertible row operations preserve the kernel and invertible column operations induce isomorphisms compatible with reduction.
Minimum valuation gives divisibility for each elimination over \(\mathbb Z_p\).
For diagonal valuation \(b<a\) a kernel coordinate is divisible by \(p^{a-b}\), whereas \(b\ge a\) permits every residue.
Each valuation thus contributes exactly \(b\) to the sum over precisions.
The positive integer determinants ensure finite support and give (7) with the output losses counted positively.
In the trivial-group example the two normalized projections sum to \(I_2\), the valuations at two decrease from three to two, and each determinant ratio is \(5/2\).
The characteristic-polynomial argument covers singular matrices as well, including the empty product.

Coefficient extraction commutes with reduction at each level of the inverse limit in A0008.
The rational frame identity can be checked separately after clearing denominators.
Only the finitely many products and equalities in a test are needed, so a word problem oracle suffices to enumerate failures for a finitely marked group.
Square sizes give exactly (3) and its all-power analogue by exponentiation.
Allowing rectangular matrices gives the same condition since adjoining zero rows or columns changes no positive singular spectral mass.

### Dependency and source scope

I checked the [incidence parameters](../../claims/Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) and [power argument](../../claims/Yin_C_A0755_v1.md#simultaneous-tests) against the [general construction](../../claims/Yin_C_A0754_v1.md#the-finite-complex-and-the-based-words) and [matrix tests](../../claims/Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines).
The projected increments are \(c(1,t,t^2)\), the grid degree is below \(q-1\), and \(n/m\ge32\).
The free kernel and separated quotient give stable finiteness on every power of \(H_p\) over each field.
For that same \(H_p\) the [integral elimination](../../claims/Yin_C_A0753_v1.md#the-integral-logarithm) gives \(am\log p-an\log p<0\).
The diagonal differences of infinite-order shifts have zero logarithm and are injective with dense range, as required by the [product and triangular rules](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant).
This suffices for the separation in C1203.
I verified the applicable independent bindings in [R707](Yin_R_A0707_v1.md#finding) and [R706](Yin_R_A0706_v1.md#finding) and reproduced both reviewed proposal hashes by restoring their initial selectors and omitting later decisions in memory.
I reuse their coverage of the free kernel, stable finiteness and integral logarithm, without a new audit of the general source theorems or the additional geometric and embedding conclusions.

The [measurements of C1201](../../claims/Yin_C_A1201_v1.md#measurements-one-square-and-a-spectral-cutoff) identify the origin of the binomial construction.
C1203 supplies its rational factorization and limiting argument directly.
I found no unresolved mathematical reliance or substantive source omission.
The test leaves sufficiency of all-power evaluation faithfulness and direct-product permanence undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1203_v1.md#statement) | All discrete groups and matrix sizes, both infima, restrictions, finite certificates, completed-ring readings and all powers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1203_v1.md#argument) | Compression, integral factorization, grouped tests, convergence including divergence, prime weights, example, enumeration and separation. |
| [Finding](#finding) | [C755 v1](../../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Stable finiteness on every power and a strictly negative integral logarithm on the same group, used only for the separation. |
