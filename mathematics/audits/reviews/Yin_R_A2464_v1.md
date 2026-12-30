---
author: Yin
---

# Independent review of common flags and the rank of divided residuals

## Finding

At 2026-12-30T00:27 UTC I found the full statement of [C2492](../../claims/Yin_C_A2492_v1.md#statement) proved at its stated scope.
I reviewed Git blob `8dd3efc1b93a59ea7f826d75df40450a40c6ca14` through the [initial decision](../../claims/Yin_C_A2492_v1.md#decision-initial) in an isolated agent context with no role in developing the argument.
I received the fixed proposal and access to its scoped inputs and the Task contract, without development dialogue, defenses or prior findings on the proposal.

### Uniformity and splitting

Fixing the counterexample tests index by index still allows arbitrary sequences of matrix sizes.
Bounded degrees and finitely many variables give a fixed finite list of coefficients per test in the ultraproduct field.
Reordering fixed words costs finitely many commutator ranks regardless of those coefficients, so negligible rank defines an ideal.
Positive distance forces sizes to tend to infinity along the ultrafilter, since bounded sizes force exact commutation, the equations and invertibility, hence a qualifying common flag.

The ascending chain condition yields an ideal maximal under inclusion among those realized at positive distance.
For each fixed \(j\), the indices passing its finite tests with \(n\ge j\) belong to the ultrafilter, so the largest successful index tends to infinity.
The resulting sequence kills every generator and has distance at least the positive supremum for the chosen ideal.
Maximality excludes any enlargement and gives attainment.

At intermediate rank the image of the kernel under each matrix modulo that kernel has dimension bounded by the corresponding polynomial commutator rank.
Erasing these blocks costs \(o(N)\) and preserves limiting distance and polynomial ranks.
Both block sizes are proportional to \(N\), and each diagonal block's rank defect for the invertibility test is at most the whole defect.
The ideal of the first block strictly contains the original ideal because it contains the splitting polynomial.
Maximality forces that block's distance to vanish, which also guarantees feasibility of the scalar tests on a set in the ultrafilter even with the empty-set convention.
The second distance is at most \(\Delta\), so keeping the upper blocks and concatenating flags costs at most \((1-\theta)\Delta\) in the limit.
This proves the rank dichotomy, and the product rank inequality gives primality.

### Packing and evaluation

Polynomial growth supplies a fixed pair of consecutive filtered dimensions with \(h/b\ge1-\xi\).
Maximizing nullity at each size gives a nonzero coefficient vector over the ultraproduct field because \(b\) is fixed.
Independence modulo the ideal and the dichotomy therefore give the uniform \(e_N=o(N)\).
At termination in the quotient, the appended dependent column vanishes at the maximizing vector.
The linear term of the exterior product thus isolates its variation, even for \(r_0=0\).
Its image on \(E\) modulo the packed span has dimension at most \(r_0\), bounding the unpacked dimension by \(\operatorname{codim}E+e_N+r_0=o(N)\).

For each nonzero combination, contraction to the indicated countable coefficient field preserves primality and keeps both \(p\) and the combination outside the ideal.
Uncountability supplies successive transcendental elements over countable fields, and algebraic closedness lets the embedding extend through the remaining finite extension.
The resulting point satisfies the original ideal since all generators were included.
Only finitely many identities and nonvanishings are needed to transfer a full evaluation basis.
Agreement on the first \(h\) vectors per copy bounds the total error by \(s(\xi+o(1))\), contradicting the selected distance for \(s\xi<\Delta\).
Triangular extensions preserve the diagonal conditions without requiring the final tuple to commute.

### Arithmetic and trace rank

Restriction of scalars preserves a nonzero kernel vector, and one denominator clears the finite list of coefficient multiplication matrices in all sizes.
When \(q\nmid a\), some prime has larger exponent in \(q\) than in the content \(a\).
After dividing out the content's power of this prime, reduction leaves a nonzero polynomial times the identity, whose determinant cannot vanish.
This works for composite moduli and arbitrary orders of the integer matrix products.

The rank sublevel in C128 uses the same bounded rectangular coefficients and summed matrix trace.
It misses zero, permitting a single separating polynomial normalized there.
Scaling preserves commutator ranks, and the common flag gives upper triangular blocks even for noncommuting operator coefficients.
Dimension addition for the kernel projection onto the last input uses the closure of its image, so no closed range assumption is needed.
Telescoping each ordered word costs at most the smaller matrix dimension times the sum of the changed letter ranks, counted with multiplicity.
After division by \(N\) this permits error \(\delta/2\) uniformly, also for constant \(T\).

For both examples the residual labels lie in the union of the product of the fixed support sets and the target support.
The varying modulus here is \(p^m\), with the field size fixed.
Infinite cyclic orbits give trivial square-summable kernel for each difference.
One can take \(2\delta=1-b/n\) in C2484 at fixed ratio below one, and \(2\delta=a-b\) in C2487 with \(N=n_m\) and \(k=a\) in its notation.
The product rank is bounded by the intermediate dimension even for affiliated factors, by the support projections of the factors.
This gives the strict commutator bound for all sufficiently large moduli and all such lifts.
This estimate alone does not resolve the [determinant questions](../../tasks/Yin_T_A0006_v2.md#contract).

### Sources and limits

I checked the cited project results at the interfaces below, including the rank interpolation and fixed support formulas, without repeating the underlying group constructions.
I accept the stated Noetherian theorem after checking its statement and applicability to a finitely generated algebra over a field.
I checked the Elek–Grabowski comparison on printed pages 1060, 1064 and 1070–1071.
Lemma 17 transfers simultaneous diagonal models on regular spaces to their direct sum, with agreement on the smaller spaces.
The comparison supplies no premise here.
I did not audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2492_v1.md#statement) | All quantifiers, prescribed joint diagonals, uniform rank estimate and both fixed support applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2492_v1.md#argument) | Whole proof from maximality through splitting, packing, interpolation, integer exclusion and the trace rank comparison. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Zariski closed sublevels for bounded rectangular matrix polynomials with summed trace. |
| [Finding](#finding) | [The26b](../../literature/pdf/The26b--algebra-20261002.pdf#page=63) | Commutative Algebra, Lemma 31.1, tag 00FN, p. 63, for finite generation of ideals and the ascending chain condition. |
| [Finding](#finding) | [C2484](../../claims/Yin_C_A2484_v1.md#decision-reviewed-fixed-labels) | Infinite-order central element, residue product, fixed supports and constant width ratio in (1)–(2). |
| [Finding](#finding) | [C2487](../../claims/Yin_C_A2487_v1.md#decision-reviewed-diffuse-rank) | Infinite-order elements, repeated diagonal target, supports and intermediate width in (1). |
| [Finding](#finding) | [EG21](../literature/EG21/readme.md#unaudited-discovery-overview) | Theorems 1 and 6 on commuting approximants under adjoint hypotheses and Lemma 17 on regular spaces, for comparison only. |
