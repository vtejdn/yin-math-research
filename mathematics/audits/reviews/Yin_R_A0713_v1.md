---
author: Yin
---

# Independent review of congruent positive matrices and central cuts in C761 v1

## Finding

At 2026-12-16T07:17 UTC I independently checked for Yin the [complete C761 v1 proposal](../../claims/Yin_C_A0761_v1.md#decision-initial) at Git blob `6d169f73e1ce40aead3f855749f086c5770b0026`.
I worked in a separate agent context with no role in developing the argument.
I formed my first findings from the fixed proposal, the relevant portions of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) and [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question), applicable rules, mathematical inputs and the original bounded cocycle theorem before inspecting the independent reviews of the inputs.
No drafts, strategy discussions, author defenses or previous verdict on this proposal entered my assessment.

The three parts hold with finite positive powers, bounded operator inverses for the positive tests and the indicated corner for one layer.
In the height unitary argument I use the unital complex \(*\)-algebra containing \(W\) and \(W^*\), as in the displayed calculation.
For infinite order the analogous assertion with only positive powers allowed is false, as shown below.
The division test leaves the required strict width inequality open.
There is no decision here on evaluation faithfulness of the smaller groups, an infinite negative logarithm for an individual matrix, or a lower bound at fixed coefficient complexity.
This finding concerns the Claim and makes no Task completion assessment.

### Completions, kernels and the common central class

The finite support of every reduction implies that a nonzero family of coefficients in the localization can be rescaled to have minimum valuation zero and some nonzero residue.
Residual finiteness separates the entire support at that precision in one finite quotient, so the resulting product of matrix representations of \(D_r(B)\) is faithful.
The coefficient description also makes multiplication by \(r\) injective before localization.
In the semidirect product the augmentation ideal for \(N\) is invariant under conjugation by \(B\), so the powers of its extension are precisely the extensions of its powers.
Modulo degree \(d\) the substitutions \(n_i\mapsto1+X_i\) and \(X_i\mapsto n_i-1\) are inverse even in infinite rank, since each reduction uses finitely many labels and the truncated inverses are polynomials.
The expansion of each finite Laurent sum is injective before truncation by multiplying by a monomial and translating the variables.
Thus separation holds at each precision.
The low coefficients of \(rx\) at precision \(s+1\) force those of \(x\) to vanish at precision \(s\) whenever \(rx\in F^d\).
This allows a single integral representative of an element of all the localized ideals to lie in every \(F^d\), regardless of the differing denominators in those ideals.
The idempotent reverse defect belongs to each such power by multiplication, proving stable finiteness in both rings and in every finite power by the same hypotheses.
In the affiliated ring a square left inverse forces full initial support and hence full final support by polar decomposition and the finite faithful trace, so the common stable finiteness observation applies there too.

For a fixed finite column support, multiplication by the integral matrix is a finite rational linear system.
A nonzero complex solution would give a nonzero rational solution, impossible for an allowed pivot since geometric series give a two-sided inverse in the completion and the rational group ring embeds in the localization.
With the \(B\)-letters on the left, a product \((b u)(c v)=bc(c^{-1}uc)v\) preserves the lowest degree of \(v\) only through the constant term of \(u\) at that degree.
Thus each monomial coefficient of the lowest nonzero homogeneous part is tested separately by the projected matrix.
This proves the second finite support assertion.
An actual finite rational solution of either indicated system represents the same inverse product in both rings by uniqueness, and its remaining rational product is detected faithfully in both.
Neither argument extends the finite support test to arbitrary Hilbert space kernels.

In C753 each new \(h_i\) is a separate unit multiple of its omitted free module generator.
The map on these generators and all their \(B\)-translates to the common \(z\) is therefore well defined and onto the trivial infinite cyclic module.
For \(M/P\) the full boundary estimate (8) of C753 gives injectivity over every modulus and confines the saturation of the degree \(e\) subgroup to degrees through \(e+2\), exactly as for the retained faces.
The increasing finitely generated saturated subgroups split successively, giving a free abelian quotient.
Lifting its basis splits the new abelian normal subgroup over this quotient as abelian groups, which suffices for the completion argument.
In the Schur elimination the diagonal blocks are \(pI_w\) and \(-tI_d/p\).
The central generator has Haar spectral law and its chord length has integrable logarithm of mean zero, so both blocks are injective with dense range.
The two shears have logarithm zero, giving \((w-d)\log p\) with the summed trace.
On \(\ker V\) of dimension at least \(d-w\) the defining identity gives \(C=-t/p\), while augmentation rules out invertibility of \(t\) modulo \(p\).

Here \(d>8w\) by C753, so disjoint lists of length \(w\) leave a further index even after simultaneous direct repetition.
Invertibility of the indicated minor modulo \(p\) would make \(pC_{I,J}\) invertible in the localization.
The two square factors then have one-sided inverses and hence inverses there.
The ordered elimination gives \(t+pC_{ii}\) equal to a multiple of \(p\) in the integral completion because both off-diagonal factors contribute \(p\) and the inverse cancels only one.
Reduction is impossible since \(z\ne1\), or \(h_i\ne1\) before taking the quotient.
This use of an unused index belongs to the C753 sizes.
The later assumption \(w<d\) alone would not ensure it.

### Division and projection

Decomposition into cosets of the central cyclic subgroup reduces the kernel of projection to evaluation at one on finite Laurent polynomials.
Multiplication by \(1-z\) is injective on each summand, including in characteristic \(p\).
Consequently the exact factorization on \(Q\) gives an integral quotient \(S\) reducing to \(I_{bd}\), with rank at most \(bw+k\) since \(t\) is invertible in the affiliated ring.
Clearing denominators prime to \(p\) multiplies the identity residue by a nonzero scalar and leaves the same rank bound.
In every nonidentity central character the same factorization uses only division by a nonzero scalar.
The moments of \(S^*S\) depend continuously on the character by the finite support formula, and a common bound for the norms comes from the sums of absolute coefficients.
Uniform polynomial approximation gives continuity of the integrals of continuous functions on this compact interval.
The regular rank is their increasing limit for the functions \(u\mapsto\min(1,nu)\), hence lower semicontinuous.
The upper bound survives at the identity character, giving the same failure of the inverse requirement on \(Q\) under the proposed hypothesis.
This reasoning needs no bounded section.

The rational width \(w\) factorization uses division by \(p\), and a triangular factorization alone does not force the projected off-diagonal numerator to vanish.
For the proposed modular column construction both divisions by \(p\) on \(Q\) are integral by the two residue equations.
Lifting instead to characteristic \(p\) on \(H\) gives \(tI_d=tX\widetilde L+t\bar UY\).
Cancellation and augmentation give \(d\le j+w\), with \(bd\le j+bw\) for the corresponding direct sum.
Thus the displayed width estimate cannot certify the strict inequality needed for the test.

### Sharp logarithmic approximation

For distinct coordinates the external products commute across factors.
For the common central label the reversed order of the \(V\)-entries makes each innermost sum a central factor times a Kronecker delta modulo \(p\), so induction gives the same congruence without commuting arbitrary entries.
The resulting difference \(C-Y/p\) factors through \(w^j\) columns, and the sums of absolute coefficients grow at most exponentially in \(j\).
Each \(P_l\) is a positive contraction of normalized trace \(1-1/m\) because only the \(m\) diagonal pairs in the geometric sum contribute to the trace.
The product estimate in (5) uses commutation and holds even when every letter is the same.

The exponent \(a=e(2j+1)\) gives \(p^a=m^{2j+1}\), which includes the extra denominator from \(rs/m\).
For \(1\le u<a\), the valuation of \(u\) is at most \(\lceil\log_p a\rceil\), so \(u\binom Mu=M\binom{M-1}{u-1}\) gives the required divisibility.
Removing the low terms costs at most \(a(2M)^a\) in coefficient sum, and each exact division costs at most \(M+1\) by partial sums.
The shifted Laurent polynomial in the geometric sum has coefficient sum at most \(2m^2\) and degree at most \(2m-2\).
Dividing out its zero at one and substituting \(x^M\) therefore adds only \(O(\log(2m))\) to the logarithmic bound.
The \(j\) factors, the remaining powers of \(p^a\), the factors \((1-x)^a\) and the at most \(2^j\) summands together cost \(O(j^5)\) since \(a,\log M=O(j^2)\).
This verifies (6) also on coincident letters.

Telescoping \(C^a-(Y/p)^a\) in order bounds the rank error by \(aw^j\) before taking squares.
The modulus \(r=n_j c_j\) absorbs the rational denominator in \(K\), and \(K=\delta I+(1-\delta)F^*F\) has the claimed lower bound and logarithmic norm bound.
The two terms of the squared difference give rank at most \(2aw^j\).
Intersecting the high spectral subspace with the kernel of this difference loses at most that dimension and gives an injective projection to the other high subspace, even with an atom at the threshold.
Integrating the two inequalities against \(dv/v\) from \(\delta\) to the common upper bound costs \(O(j^7(w/d)^j)\) after normalization.
The remaining excess is bounded by \(c_j(r+j)/m\le(1+j/r)p^{-2j}\).
Both errors vanish with the stated growth hypothesis.
The infimum for a fixed irrational lower bound follows by taking rational bounds from above after applying the result separately at each fixed rational.

The binary character projections have trace \(1/D_*\), are orthogonal, and yield matrix units with denominators dividing \(D_*\).
The \(t_j\) disjoint copies use trace fraction \(t_jN/D_*\), leaving at most \(N/D_*<1/N\) on the identity complement.
The stronger modulus costs only \(O(j)\) in its logarithm and clears all denominators even at two.
The complement contributes zero logarithm and its lost fraction times \(|\log\delta_j|\) tends to zero.
Functional calculus on the two corners gives (9), and \(\log(\lfloor\sqrt j\rfloor!)=O(\sqrt j\log(2j))\) is admissible in (3).
All inverses here are bounded individually on the regular Hilbert space.

The finite regular representation detects each reduction by the identity column, regardless of the residue characteristic.
It carries the pivot and its completed inverse to the expanded pair and is a unitary rearrangement of the analytic regular action.
Every expanded entry of the rational test is an allowed row and column test over \(L\).
Conversely subgroup restriction preserves the two evaluations by coset decomposition and coefficient inclusion.
For the restricted products the test and its modular inverse involve finitely many coordinates, which suffices at each finite power.
The same argument for a pair of finite matrices proves the group ring stability equivalence.

For (11) the intersection of the two low singular subspaces compares the upper count for a sum with the sum of the upper counts at half the threshold.
Integration gives the factor two in the bound for \(\ell\).
Unitary translations preserve \(\ell\), and integer multiplication costs at most the absolute multiplier.
For each fixed modulus the factorial in (3) eventually contains it, so subtracting that approximation to zero from (9) gives any rational in \((0,1)\) with residue zero.
Integer multiples and finite translated sums give the required rational polynomials, and a fixed integral representative times the approximation to zero restores any chosen residue.
The finite coefficientwise congruences at stage \(k\) are compatible by coprimality.
Real Fourier coefficients allow rational approximation of \(T\delta_1\) in Hilbert norm, which controls \(\ell\) by \(\log(1+t)\le t\) and Cauchy–Schwarz for the probability trace.
Only a fixed finite sum is needed at each stage, so the two errors of size \(1/k\) suffice without any uniform estimate on growing supports.

### Central layers and the adjoint requirement

If \(z\) survived with infinite order in the abelianization, the finitely many labels in the torsion-free abelian image would generate a free abelian group with \(1-z\ne0\) in its Laurent polynomial ring over \(\mathbb F_p\).
Taking fractions in (1) would force \(d\le w\).
Thus some \(z^b\) lies in the commutator subgroup in each central example.

The bounded section hypothesis distinguishes the two central examples.
For the elementary quotient \(H=N\rtimes B\) above, \(N\) is abelian and the image of \(z^b\) vanishes in the coinvariants of \(N\), since projection to those coinvariants extends to a homomorphism on \(H\).
It follows that \(z^b\) is a finite product of \(g_i a_i g_i^{-1}a_i^{-1}\) with \(g_i\in B\) and \(a_i\in N\).
Its \(m\)-th power has the same expression with each \(a_i\) replaced by \(a_i^m\) because the factors lie in the abelian \(N\).
A bounded section would give \(|\phi(xy)-\phi(x)-\phi(y)|\le C\) and \(|\phi(x)+\phi(x^{-1})|\le C\).
Each commutator then has height of absolute value at most \(5C\), so the fixed number of factors bounds the height of that product independently of \(m\).
This contradicts \(\phi(z^{bm})=bm\).
The central extension in C756 has a word-hyperbolic quotient and the required bounded section.

Centrality gives (12) by multiplying section representatives.
Expanding a fixed commutator word for \(z^b\) pairs each \(D_g(\alpha x)\) with \(-D_g(\beta x)\), giving (13) with \(k_i=\beta^{-1}\alpha\).
Subtracting minima does not alter the differences, and conjugation by translations realizes all translated level projections.
The pointwise matching from \(P\oplus I_b\) onto \(P'\) uses only finite Boolean combinations of these projections.
Translation by \(k_i^{-1}\) takes \(P\) to \(P'\), so applying its inverse after the matching and adjoining the identity on the complement gives both rectangular inverse identities.
Padding an arbitrary number of inputs to \(L+rb\) and repeating the compression gives an isometric injection into \(L\) outputs.
Normalized rank or trace would give the impossible inequality \(L+b\le L\).

The single layer statement concerns the corner with unit \(P_0\).
Each compressed \(z^{-m}g\) has initial projection the indicated level set and summation over \(m\) gives the full translation.
In particular a trace cannot assign that layer a finite strictly positive value.
Inversion transfers the assertion to the specified right action.
On a finite interval the compressed shift yields all matrix units from the bottom projection.
One interior layer works simultaneously for the fixed finite list once both margins dominate all its displacements.
Transporting the blocks to the bottom gives the previous corner and copying its rectangular inverse diagonally to every layer gives one for the entire interval unit.
Equivalently the row and column of equivalent orthogonal layer projections identify their diagonal sum with the identity for rank purposes, so the bottom rank is \(1/N\).
This leaves estimates on words of fixed length untouched.

For the height unitary the product with \(W^*\) gives the multiplier \(\omega^{D_g}\), and distinct possible integers differ by at most \(2C\).
The specified order therefore permits polynomial interpolation and the same matching with lifted translations.
Finite periods already give \(W^*\) as a positive power, and the height residue projections give both operators.
For infinite order one must retain the adjoint in this assertion.
Indeed, on the ordinary complex algebra generated by the group translations and \(W\) alone, conjugation by \(\lambda_H(z)\) fixes every translation and multiplies each word with \(k\) occurrences of \(W\) by \(\omega^{-k}\).
The Cesàro averages of this conjugation converge in norm on each polynomial to its degree zero part.
The limit is unital and contractive, and multiplicative there because positive degrees cannot sum to zero.
Composing it with the regular group trace gives a tracial state, also on the norm closure by continuity.
Thus the unrestricted nonselfadjoint interpretation would fail.

The central Fourier transform intertwines translations with \(L_\lambda\) by (12).
The vector state has conjugation invariant coefficients supported on \(\langle z\rangle\), and the commuting right translations span the fiber from the trace vector, making that state faithful.
For the two families their mixed product gives the diagonal powers of \(\lambda/\mu\), so interpolation recovers the levels and removes the twist.
The uniform distance estimate follows by telescoping powers with exponents of absolute value at most \(C\) for section representatives.
Each fixed \(D_g\) has finite range, so differentiation is in operator norm and left multiplication by the adjoint gives exactly \(iD_g\).
These joint algebras contain the rectangular inverse without placing it in either individual fiber or showing any rank jump.

### Source coverage and reuse

I checked the arrangements and bindings of [R420](Yin_R_A0420_v1.md#scalar-determinant-loss), [R533](Yin_R_A0533_v1.md#finding), [R704](Yin_R_A0704_v1.md#finding), [R705](Yin_R_A0705_v1.md#finding), [R706](Yin_R_A0706_v1.md#finding), [R707](Yin_R_A0707_v1.md#finding) and [R708](Yin_R_A0708_v1.md#finding).
Restoring the initial selectors and excluding subsequent decisions in memory reproduced the recorded proposal blobs of C478, C587, C753 for both reviews, C754, C755 and C756 respectively.
I reuse their checks of the binary matrix units, completed coefficient description, full module estimate and omission argument, and the original modular examples with their infinite orders and stated geometric hypotheses.
Restriction of scalars repeats each diagonal label \(a\) times and changes the sizes from \(n,m\) to \(an,am\), so the strict width inequality survives in each application.
Only C756 among the cited geometric examples needs the bounded cocycle theorem here.
The rank axioms and triangular comparison in [C662](../../claims/Yin_C_A0662_v1.md#statement) and the spectral subspace argument of [C698](../../claims/Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) serve as comparisons.
The present estimates do not require the extremal formula or the approximation hypotheses of those Claims.

I checked [Neumann and Reeves, arXiv:math/9507201v1, Theorem 3.1, p. 6](../../literature/pdf/NR97--arxiv-v1.pdf#page=6).
The action on the finitely generated abelian coefficient group \(\mathbb Z\) is trivial, and changing the section by integral powers of \(z\) realizes the integral coboundary giving a bounded representative.
Normalizing at the identity changes the bound by at most a constant.
I checked [Lück, Theorem 14.18(1)–(2), p. 24](../../literature/pdf/Luc22.pdf#page=24) with the [omitted-zero convention](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) for the weak isomorphisms in the Schur calculation.
I accept these external inputs at statement and applicability level without a new review of their original proofs.
The [earlier matrix unit construction](../literature/Ope26a/Yin_U001.md#local-to-global-group-construction-and-packing) is a precedent through C478, with the binary character calculation checked directly.
I found no remaining substantive source attribution gap in these uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C761 v1 proposal](../../claims/Yin_C_A0761_v1.md#decision-initial) | Fixed proposal, full mathematics and declared inputs at the stated blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0761_v1.md#statement) | All three parts, finite powers, operator inverses, single layer corner and adjoint convention. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_A0761_v1.md#separated-powers-in-the-completed-ring) | Every prime, separation, saturation, localization and matrix defects. |
| [Finding](#finding) | [Kernels](../../claims/Yin_C_A0761_v1.md#two-different-tests-for-kernels) | Finite support and rational solutions on either side. |
| [Finding](#finding) | [Central quotient](../../claims/Yin_C_A0761_v1.md#a-central-quotient-and-two-different-uses-of-the-same-matrix) | Common class, free abelian quotient, logarithm and action on the kernel. |
| [Finding](#finding) | [Minor](../../claims/Yin_C_A0761_v1.md#a-saturated-minor-is-impossible) | Disjoint lists and unused index at the actual C753 sizes, including repeated copies. |
| [Finding](#finding) | [Division](../../claims/Yin_C_A0761_v1.md#a-sufficient-test-by-division-in-the-group-ring) | Both coefficient rings, strict width, central characters and rank bound at the projection. |
| [Finding](#finding) | [Columns](../../claims/Yin_C_A0761_v1.md#a-factorization-of-the-projected-columns-which-cannot-give-this-test) | Both lifts, cancellation and width in direct sums. |
| [Finding](#finding) | [Positive tests](../../claims/Yin_C_A0761_v1.md#the-sharp-logarithmic-lower-bound-under-arbitrary-congruences) | Full hypotheses and conclusions (1)–(3), both group choices, rates and infimum. |
| [Finding](#finding) | [Repetition](../../claims/Yin_C_A0761_v1.md#a-repeated-factorization) | Factor order, congruence, coefficient bounds and rank. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_A0761_v1.md#an-integral-substitution-in-commuting-variables) | Trace, powers, divisibility, norm and telescoping in (5)–(7). |
| [Finding](#finding) | [Spectral counts](../../claims/Yin_C_A0761_v1.md#the-positive-matrix-and-the-logarithmic-comparison) | Integrality, lower bound, uniform count comparison and normalized logarithm. |
| [Finding](#finding) | [Scalar](../../claims/Yin_C_A0761_v1.md#a-scalar-on-a-finite-extension) | Character blocks, denominators, trace, norm, (9) and (3). |
| [Finding](#finding) | [Preservation](../../claims/Yin_C_A0761_v1.md#exact-preservation-under-the-added-finite-groups) | Both evaluation clauses, subgroup restriction, finite products and restricted products. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_A0761_v1.md#simultaneous-approximation-by-integral-scalars) | Statement and full proof of (11) for all prime coordinates and the stated bounded real coefficient targets. |
| [Finding](#finding) | [Applications](../../claims/Yin_C_A0761_v1.md#application) | Three smaller groups, two central examples and prescribed precisions. |
| [Finding](#finding) | [Central hypotheses](../../claims/Yin_C_A0761_v1.md#a-bounded-central-cocycle-and-the-cost-of-a-vertical-boundary) | Commutator criterion and distinction between the two central examples. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_A0761_v1.md#an-integer-identity-and-a-rectangular-inverse) | Full statement and proof of (12)–(13), rectangular inverse, rank and trace obstructions. |
| [Finding](#finding) | [Layers](../../claims/Yin_C_A0761_v1.md#a-single-layer-and-periodic-cuts) | Single corner, finite intervals and the height unitary together with its adjoint, including the failure without the adjoint at infinite order. |
| [Finding](#finding) | [Characters](../../claims/Yin_C_A0761_v1.md#two-different-central-characters) | Individual faithful traces, joint interpolation, order threshold, closeness and derivatives. |
| [Finding](#finding) | [C753](../../claims/Yin_C_A0753_v1.md#statement) | Base group and original sizes at each prime. |
| [Finding](#finding) | [C753 separation](../../claims/Yin_C_A0753_v1.md#stable-finiteness-of-both-groups) | Ordinary group rings and arbitrary coefficients for the free abelian filtration. |
| [Finding](#finding) | [C753 degree](../../claims/Yin_C_A0753_v1.md#a-degree-bound-for-the-integral-relations) | Full map and every modulus. |
| [Finding](#finding) | [C753 omissions](../../claims/Yin_C_A0753_v1.md#omitting-the-marked-relations) | Omitted basis and saturation with all faces restored. |
| [Finding](#finding) | [C753 factors](../../claims/Yin_C_A0753_v1.md#the-group-and-the-rectangular-factorization) | Unit multiples of free module generators and modular identity. |
| [Finding](#finding) | [C753 logarithm](../../claims/Yin_C_A0753_v1.md#the-integral-logarithm) | Restriction of scalars, Schur calculation and cyclic measure. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#two-evaluations-of-an-inverse) | Coefficient description and pivot operations only. |
| [Finding](#finding) | [C478](../../claims/Yin_C_A0478_v1.md#a-scalar-with-a-polynomial-coefficient-bound) | Binary matrix units, trace and denominator. |
| [Finding](#finding) | [C754](../../claims/Yin_C_A0754_v1.md#statement) | Infinite-order labels and Euclidean example for (1). |
| [Finding](#finding) | [C755](../../claims/Yin_C_A0755_v1.md#statement) | Hyperbolic diffuse example for (1). |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#statement) | Infinite central generator, strict width and bounded section. |
| [Finding](#finding) | [C756 quotient](../../claims/Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | Word-hyperbolic base and central relation. |
| [Finding](#finding) | [Neumann and Reeves](../../literature/pdf/NR97--arxiv-v1.pdf#page=6) | Theorem 3.1 for the trivial integral action. |
| [Finding](#finding) | [Lück](../../literature/pdf/Luc22.pdf#page=24) | Theorem 14.18(1)–(2) for the Schur elimination. |
| [Finding](#finding) | [C662](../../claims/Yin_C_A0662_v1.md#statement) | Rank axioms and comparison with a triangular hypothesis only. |
| [Finding](#finding) | [C698](../../claims/Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) | Spectral subspace comparison only. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) | Summed logarithm, individual finiteness and coefficient complexity boundaries. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Both evaluation tests, powers, trace conventions and distinction from determinant bounds. |
| [Finding](#finding) | [Restriction](../../tasks/Yin_T_A0008_v2.md#reduction-to-finitely-generated-groups-and-scope-boundaries) | Subgroup inclusion for the two evaluations. |
