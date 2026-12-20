---
author: Yin
---

# Independent review of the explicit observation radius for complex ranks

## Finding

At 2026-12-20T18:09 UTC I reviewed the full statement and argument of [C1002 v1, registered at 2026-12-20T18:06 UTC](../../claims/Yin_C_A1002_v1.md#decision-initial) for Yin.
I was the separate agent conducting the initial review and took no part in developing the proof.
I received the fixed claim, its mathematical inputs, the applicable rules and [A0009](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed my findings from the argument and its inputs before consulting the reviews of the dependencies.
I received no proposer discussion, defense or earlier finding on C1002.
I find the bound, the sofic application and the effective construction valid throughout the stated scope.

### Mixed tests and slices

I checked [C1001, (2)–(3)](../../claims/Yin_C_A1001_v1.md#comparing-two-inputs) and its iteration against [R959](Yin_R_A0959_v1.md#finding).
The two vertex arrays and two arrow arrays in [C997, (1)](../../claims/Yin_C_A0997_v1.md#two-representations) occupy distinct input positions within each equation of the respective maps.
The pencil and direct sums in C1001 therefore preserve the single-entry description, including \(d=1\) and vanishing leading terms.
Each of the at most two pencils has sum of dimensions at most \(2dn_i\), giving the next size bound \(8d^2n_i^2\).
The independent estimate of [C1000](../../claims/Yin_C_A1000_v1.md#all-independent-pairs), reviewed in [R958](Yin_R_A0958_v1.md#finding), applies with first arrow \(I_q\).
The resulting graph has the same kernel dimension as the substituted polynomial.
Only this first step uses division by \(q\), and neither test involves the additional algebra.
The recurrence costs at most \(16d\) at each cube root, giving exponent \(3^{-s}\) on \(D_s/n_s\) and at most \(3/2\) on \(16d\).
The direct sum contributes the factor two on recovering the difference.
Equal widths \(b\), or \(bq\) before division, cancel for ranks.

With the direct sum trace weighted by \((I,-I)\), the signed functional is well defined on the joint image with the maximum norm, even when the word map is noninjective.
The opposite operation is linear and isometric, and the real signs survive adjunction.
For \(A=\sum_i a_i\otimes b_i\), compression between residual unit vectors \(\xi,\eta\) gives \(\sum_i\langle b_i\xi,\eta\rangle a_i\) with norm at most \(\|A\|\), taking the inner product linear in its first slot.
This belongs to the first word space, so the sliced operator has norm at most \(\delta_R\|A\|\).
Subsequent slices stay in the remaining algebraic tensor spaces and yield the power \(m=2^s\).

On every summand an actual test of size \(r\le n_s\) has norm at most \(rH\le B\).
Products and reversed products in \(Q_j\) use words of length at most \(2jL\) per leg.
Each diagonal compression of \(Q_j-I/2\) has norm at most \(1/2\).
The identity vanishes under the product functional, whose mixed coefficients are \(2^{-m}(-1)^{\sum\omega_i}\).
The summed diagonal therefore costs at most \(r\delta_{2jL}^m/2\) for each sign.

### Kernel cutoff and the model traces

For the mass \(a\) on \(0<u\le B j^{-1/4}\), (1) implies
\[
  0\le \int_{(0,B]}\log u\,d\mu(u)
       \le r\log B-a(\log j)/4 .
\]
This holds even if the cutoff exceeds one.
The multiplier at zero is one and above the cutoff it is bounded by \((1-j^{-1/2})^j\le e^{-\sqrt j}\).
The absolute values of the mixed weights sum to one per sign.
Adding both errors and both diagonal bounds and dividing by \(n_s\) gives exactly the quantity inside the power in (2), including for zero tests.
This uses the polynomial cutoff of [C498](../../claims/Yin_C_A0498_v1.md#an-effective-radius-from-determinant-class) with (1) supplying the small-mass estimate directly.

In [C458](../../claims/Yin_C_A0458_v1.md#general-approximations), \(x_a w^{-1}=h x_b\) gives the entry \(h^{-1}\) from column \(a\) to row \(b\).
The representative vector state detects \(a=b\) and \(h=e\), equivalent to \(x_aw=x_a\).
Commutation makes this independent of the representative.
For a fixed word polynomial each pattern thus supplies the same scalar in either model wherever it occurs, of modulus at most one under the joint norm constraint.
The half difference is bounded by half the sum of absolute differences of pattern probabilities.
Overlap of mass at least \(1-\eta\) gives the bound \(\eta\), and agreeing regular markings give identical point masses.

Transposition of the orbit indices with complex linear inversion of the group elements identifies the opposite algebra and preserves the trace.
After expanding the orbit indices the divisor is \(\prod_i |H_{\omega_i}\backslash D_{\omega_i}|\), leaving the test diagonal summed.
For the finitely generated coordinate groups needed by any support, product permutation sets test all relations by a finite union bound and detect every nonrelation on some factor.
This also works for repeated factors.
The positive Gram eigenvalues have product equal to the absolute first nonzero coefficient in ascending order of the characteristic polynomial, including the empty product one.
Half the logarithm divided by the permutation set size gives a nonnegative integral before orbit normalization.
Word moments give weak convergence on a common compact interval for the lifted matrix.
The truncated logarithm with value zero at zero is upper semicontinuous, so the limiting integral dominates the upper limit for each truncation.
Monotone convergence of the negative parts proves (1).

### Effective choice and source coverage

In [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns), the conditions \(y=X^*w\) and \(X^*(Xy-v)=0\) impose initial support and \(Xy=XX^\dagger v\), hence the unique output \(X^\dagger v\).
The first equation admits a witness on that whole support over affiliated columns.
For a graph system \(S\) with output map \(C\), the rank is \(\nu(S)-\nu(\binom{S}{C})\) by [the dimension formula](../../claims/Yin_C_A0837_v1.md#dimension-and-a-quantitative-two-scale-limit).
Auxiliary witnesses need not be unique.
The finite recursion, pushing adjoints inward and treating conjugates as additional slots, works also at singular specializations.
Specializing related slots together can only reduce the supremum.

The syntax supplies integer upper bounds, allowing dummy slots and positive bounds for constant or zero expressions.
For each polynomial system the factor \(n_0\) restores the absolute error.
Rational upper bounds with final excess at most \(1/j\) tend to zero along with the expression, so the strict search terminates.
For the maximum radius \(R\), restriction of the prescribed pattern preserves a good fraction at least \(1-1/R\) and \(1/R\le1/j\) for each chosen \(j\).
Adding the allotted errors for the two kernels and taking the maximum over the list proves the rank assertion of [C974, part 2](../../claims/Yin_C_A0974_v1.md#local-comparison) effectively.

I checked the orbit and inverse conventions against [JZ19, Section 6.3](../literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) and [Proposition 3.2](../literature/JZ19/Yin_U001.md#regular-closure-definitions), and the omitted zero against [Lück, Definition 14.14](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant).
I used [R400](Yin_R_A0400_v1.md#general-approximation), [R791](Yin_R_A0791_v1.md#finding) and [R393](Yin_R_A0393_v1.md#sofic-groups-and-source-applicability) at those interfaces, including the latter's identification of the sofic determinant theorem.
I found no missing source input at these uses and did not re-audit external proofs.
The result gives no procedure to find finite models, no rate for slopes or unregularized logarithms, and no Task completion conclusion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1002_v1.md#statement) | All of (1)–(2), both normalizations, independent substitution, sofic models, pattern laws and effective radii for the fixed templates. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1002_v1.md#argument) | Whole proof including the opposite slices, mixed signs, spectral cutoff, product determinants, graph systems and effective search. |
| [Finding](#finding) | [C1001](../../claims/Yin_C_A1001_v1.md#decision-reviewed-two-integral-tests) | Entry and size bounds, alternating sum, exponent, factor two and independent last matrix. |
| [Finding](#finding) | [C458](../../claims/Yin_C_A0458_v1.md#general-approximations) | Representative coordinates, orbit divisor and logarithmic cutoff. |
| [Finding](#finding) | [C451](../../claims/Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Product permutations, integral Gram matrices and truncation at zero. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Projected dimensions and graph equations for all operations on affiliated columns. |
| [Finding](#finding) | [C498](../../claims/Yin_C_A0498_v1.md#an-effective-radius-from-determinant-class) | Polynomial approximation of the kernel projection only. |
| [Finding](#finding) | [C974](../../claims/Yin_C_A0974_v1.md#local-comparison) | Model conventions and the rank portion of the common radius assertion. |
