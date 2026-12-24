---
author: Yin
---
# Rational identities under atomless replacement of an infinite-support lamp

## Finding

At 2026-12-24T08:32 UTC I found the full statement and argument of [C1611 v1 through the initial decision](../../claims/Yin_C_A1611_v1.md#decision-initial) correct.
I reviewed the proposal as an isolated agent with no part in its development.
I read the fixed submission and then the mathematical inputs at the scopes below, without proposer discussion, defenses or previous findings on this submission.

### Polynomial ranks

Moving every shift to the right in a word leaves a polynomial in commuting site variables and a single net shift.
Both traces vanish for a nonidentity shift, even if that shift fixes every site of \(X\).
For the identity shift the product trace agrees with integration over independent coordinates, with the same variable used at repeated sites.
Right translation permutes the coordinates in law, so the expected diagonal trace is independent of the row site.
Uniform boundedness of each fixed polynomial matrix permits continuous approximation followed by bounded spectral limits for its kernel and range projections.

The adjoint of the retained rows has all its outputs on \(S^{-1}I\).
Extending by zero puts its kernel and range inside the corresponding global spaces.
Compressing their projections bounds the expected kernel dimension by \(|I|(m-\rho)\) and the expected range dimension by \(|S^{-1}I|\rho\), which gives both sides of (5).
For finite \(H\) one can take \(I=H\).
Otherwise left Følner sets suffice.
The largest size of a nonzero polynomial minor bounds every rank, with bound zero if there is no such minor.
Conditioning on successive independent coordinates shows that a chosen nonzero minor of maximal size remains nonzero almost surely for the atomless law.

### Rational identities

For (6) the Schur construction uses only the supplied inverse operations.
At an inverse step the old polynomial border is invertible in the affiliated algebra, since its pivot and Schur complement are units.
Polynomial rank comparison preserves full rank, so elimination in the substituted border gives the inverse there too.
Subtracting the common pivot size proves rank comparison for the entire expression and reflects zeros.

For the other direction, \(R(f)=0\) gives \(\dim\ker M=l\).
Projection onto the last \(l\) inputs is injective there because \(a\) is injective.
The range projection of \(JP\) therefore has trace \(l\) by polar decomposition.
The same bounded spectral limits used above apply first to \(P\) and then to \(JP(JP)^*\).
The complementary projection has nonnegative diagonal entries of expectation zero at every site.
Countability and positivity force the complement to vanish on almost every fiber.

On such a fiber write the finite section as \([B_I\ C_I]\) in auxiliary and free inputs.
For every prescribed free input \(v\) on \(I^+\), density gives global kernel vectors whose free restrictions converge to \(v\).
Their equations on \(I\) put \(C_Iv\) in the closed finite-dimensional image of \(B_I\), regardless of the size of the auxiliary restrictions.
This proves (7), including the empty pivot case.
Each larger minor vanishes on the full finite product of the original supports by continuity.
Infinite support makes it a polynomial identity by successive univariate tests, even for a purely atomic law.
Thus (5) bounds the substituted border rank by \(j\) in the limit.
Elimination proves the required zero, with no use of fiberwise inverses.

Applying both directions to differences gives the claimed injective unital \(*\)-homomorphism.
For any square matrix invertible in the affiliated algebra, the first \(k\) columns have a left inverse.
Their Gram matrix has zero kernel by polar decomposition, so its scalar Schur pivots are affiliated units and scalar division closure suffices for matrix inversion.

### Idempotents and coincidences

The displayed involution conjugates the two complementary idempotents to the identity and zero in the stated order.
Their ranks therefore sum to the matrix size in both rings, forcing equality term by term.
Factoring through the complement of a kernel projection or through a range projection then rules out either projection in the ring when rank increases.
For locally indicable \(H\), a nontrivial finitely generated subgroup of \(G\) maps onto \(\mathbb Z\) through its image in \(H\) or is itself nontrivial free abelian.
The trivial normal subgroup has denominator one over \(\mathbb C\), so C1436 applies.
Subtracting the pivot size preserves integrality, and every nonzero scalar image is an affiliated unit.
This excludes zero divisors in the original ring without requiring inversion there of every nonzero element.
For finite spectral support the asserted polynomial interpolation follows directly on the finite spectrum.

In (3) the perturbation has absolute value at most \(a(1-a)/2\), strictly less than both distances to the endpoints for \(0<a<1\).
The positive interior mass thus contributes an atomless component, and both endpoint projections persist.
Subgroup inclusion preserves actual inverses by the decomposition into copies of the regular representation.
The coefficients are rational, and a finite-order element of the wreath product must lie in its base, which is torsion-free when \(K_0\) is.

I checked the scalar calculation of C1603 at both lamps.
The bilateral shift has no nonzero invariant vector, giving injectivity of the denominator by the norm equality.
The energy identity gives the contraction and confines equality to the endpoint conditions.
The map from an occupied mark to the next mark minus \(k\) is strictly increasing and preserves the modulus of the input.
A nonfixed orbit contradicts square summability, while a fixed point forces \(k>0\), \(\lambda=1\) and zero intermediate values.
The finite sum of shifts supplies the converse.
The product trace is \(\theta^2\theta^{k-1}\), including the empty intermediate product for \(k=1\).
At \(h\) the endpoint at one has mass zero, so the substituted difference is a unit.
Injectivity now excludes nonzero rational right annihilators, and the strictly intermediate traces exclude projection recovery in \(\mathcal D_f\) and its subring generated by \(F,V,V^{-1}\) with adjoints and actual inverses.
The conclusion leaves extensions by additional lamp letters open.

### Source scope

The cited inputs cover their stated uses.
I checked the [finite-trace invertibility convention](../literature/MSY23/Yin_U004.md#msy23-u004) and the [scalar Gram recursion](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) underlying the local arguments.
I used the proved denominator theorem of C1436 at (1) without reauditing its underlying literature.
The window estimate is justified here directly, and C429 supplies motivation only.
I found no outstanding source issue at this scope.
This finding does not assess Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1611 statement](../../claims/Yin_C_A1611_v1.md#statement) | All hypotheses and conclusions in (1)–(4), the finite-support comparison and both recovery restrictions. |
| [Finding](#finding) | [C1611 argument](../../claims/Yin_C_A1611_v1.md#argument) | Entire proof including (5)–(7), both directions of zero transfer, actual inverses, idempotents and both lamp laws. |
| [Finding](#finding) | [C12 v1](../../claims/Yin_C_A0012_v1.md#decision-reviewed-compatible-specialization) | Schur recursion and inverse border in (13)–(19) over bounded polynomial coefficients. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#decision-maximal-fiber) | Gram elimination for actual square inverses in a scalar adjoint-closed division closure. |
| [Finding](#finding) | [C1436](../../claims/Yin_C_A1436_v1.md#decision-reviewed-finite-denominator) | Applicability of (1) over the complex numbers with trivial kernel and locally indicable quotient. |
| [Finding](#finding) | [C1603](../../claims/Yin_C_A1603_v1.md#decision-reviewed-single-moving-power) | Scalar formulas (3) and (4), the projection of the auxiliary kernel and the proof by marked intervals. |
| [Finding](#finding) | [C411](../../claims/Yin_C_A0411_v1.md#decision-reviewed-amenable-actions) | Compression in (8) as applied to the adjoint in random numerical sections. |
| [Finding](#finding) | [C429](../../claims/Yin_C_A0429_v1.md#decision-reviewed-recovery-in-overgroups) | Comparison with rational rank monotonicity in (5), without importing its parameter model. |
