---
author: Yin
---
# Independent review of the determinant gap along abelian kernels

## Finding

At 2026-12-22T03:21 UTC a separate agent for Yin independently checked the entire statement and argument of [C1211](../../claims/Yin_C_A1211_v1.md#statement), Git blob `115ccbdd226bcc57da4058f9898d2c6912b1e583`.
The reviewer had no part in proof development and received the fixed claim, scope and governing instructions without development dialogue or a proposed verdict.
The reviewer formed initial findings from the mathematics and necessary inputs before consulting the assessment tables or earlier project reviews.

The proof establishes (1), the constant kernel projection and the stated group and integrability conclusions at their respective hypotheses.
In particular the solvable example allows torsion, and the torsion-free construction starts with a rank obstruction.
Without a determinant bound the proof leaves the individual divergence alternative open.
This finding gives no Task completion verdict.

### The two choices of projection

Right cosets preserve the regular representation with multiplicity, the trace at the identity, and the support and inverse operations on each copy.
Thus C96 part 2 applies by contraposition to the finitely generated support subgroup.
Its alternation argument tests complex combinations in distinct coordinates of a finite power, where multiplication by a common bounded clearing factor preserves linear independence.
A rational matrix of nonintegral rank there rules out a division ring containing the rational group ring inside the affiliated algebra, since elimination by units preserves rank.
In the regular closure both supports belong to the ring by relative inversion.
If every nonzero element had full supports, those relative inverses would be two-sided, proving the contradiction needed for (2).

The stronger choice uses the actual construction of C248 v2.
Two restricted shifts and the solvable direct factor give the interval of nullities in (6) there, including the four free coordinates per component.
For sufficiently small \(\delta\), a finite multiple of \([4\delta,5\delta]\) contains \(1/2\), and the Schur realization preserves the selected nullity.
Appending the free cyclic row in (8) there reduces the nullity from \(1/2\) to zero, so the Gram inverse in (9) exists.
The two complementary scalar ranks add to one in independent free factors, giving the inverse and the half-trace projection in (10).
The [two-row identity](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) applies over the trivial edge, with invertible expected kernel after adjoining the complementary input in a finite-dimensional base.
All groups here are finitely generated and torsion-free.
Finite products, restricted shifts and the indicated free products preserve soficity.
The amenable conclusion only uses the first choice of projection.
For the unconditional example \((1+g)/2\) is already a rational projection of trace \(1/2\).

### First returns and the outer pencil

The first-return argument of C529 needs only \(0<p<1\) and independence in the present setting.
The norm equality in the kernel of \(1-(1-\pi)t\) forces a fixed vector for the infinite shift, so finiteness gives an affiliated inverse.
On \(f_d\) all intermediate visits vanish and the visit at \(d\) cancels the last term of the finite inverse calculation.
Both the initial and final families are orthogonal with trace sum \(p\).
This identifies the bounded return operator on the full corner.
Commutation of \(h\) with the final projections removes all cross terms in (4).

The extra lamp coordinates are independent of the return events.
A return distance divisible by \(n\) gives the zero weight, and at every other distance the lamp ratio is Haar, contributing no further zero mass.
Thus \(\delta_n>0\) at each finite period.
At infinity \(\log|W_\infty|\) has finite second moment because its only singularity in the angle is logarithmic.
The comparison with \(\lvert 1-rz\rvert\) gives dominated convergence of the means to zero.

The outer translates generate a commutative tracial algebra with independent coordinates, and the height trace vanishes at every nonzero degree.
The square window in C836 has full rank at every size, giving injectivity by (2) there.
The full-output formula (6) in C836 applies starting at length one with empty preceding window.
Deleting row \(l\) forces the first \(l\) factors from the upper entries and all remaining factors from the unit entries.
The minor with \(l=0\) guarantees a Gram determinant at least one, even at a zero weight.
This proves the normalization \(1/(2N)\) in (5).

For fixed \(n\) the expected length before the first zero is finite, so the expected logarithm in (5) divided by \(2N\) tends to zero without any uniformity in \(n\).
At infinity the expected absolute value of each centered block sum is at most \(\sqrt b\,\|\log|W_\infty|\|_2\).
The largest individual absolute summand has expectation at most \(\sqrt N\,\|\log|W_\infty|\|_2\).
The two successive limits in the argument consequently remove the fluctuation term while the last product gives the matching mean lower bound.
This yields exactly \(\log M\).

### Integral equations and determinant transfer

The relative inverse graph in C516 fixes the output on the initial support and the image on the final support for every affiliated input.
Consequently \(j_i\kappa_i=0\) even if the remaining coordinates are nonunique.
For the division closure, every inverse gate in the constant specialization of C12 is an actual unit, and adjoining the output to the Schur equations leaves an invertible square auxiliary block.
Clearing denominators changes neither solution set.
Substitution in the top row of (8) gives the coefficient \(-1+(1-h)\pi+V^*hV=-W_s\) of \(Mu\).
Injectivity forces \(x=0\), after which the first auxiliary kernel contributes zero to the second system.
The support calculation of C1076 therefore identifies the Hilbert kernel projection itself as the displayed fixed diagonal projection.

Solvability implies that the range projection of \(D_i\) fixes \(d_i\), so multiplying the lower rows by \(U_i^*\) preserves the whole input Gram matrix.
The auxiliary kernel coordinates are now zero on both sides.
Filling them by the identity replaces zero singular values only by ones.
When both auxiliary logarithms are finite, \(F_i^{-1}\) has integrable positive logarithm and \(R_i\) belongs to the affiliated logarithmic ring entrywise.
Its kernel component vanishes, whence \(D_i R_i=-d_i\) and \(j_iR_i=A_i\).
The two ordered block additions and their inverses lie in the same ring.
Each addition is unitarily conjugate to its inverse, so multiplicativity gives full logarithm zero.
The resulting bounded upper triangular matrix has injective diagonal blocks \(X_s,F_1,F_2\).
Their full logarithms add with the summed trace by HS07, proving (9) without applying multiplicativity to a singular omitted-zero determinant.

Both auxiliary contributions are independent of the level and of \(M\), and are nonnegative under \(D(T)\).
In the unrestricted torsion-free case the square choice makes each \(D_i\) injective, so an infinite negative contribution already gives the claimed divergent integral Gram matrix.
Otherwise their finite sum gives the required constant without a sign restriction.

### Groups and spectral tails

For a nontrivial torsion-free \(K\), an infinite cyclic subgroup in a second coordinate realizes \(K\times\mathbb Z\) inside \(K^2\).
Periodic repetition embeds the folded abelian lamps in the unrestricted shift.
The permanence arguments of C555 apply because finite coordinate tests detect the required nonidentities and box compression in each cyclic power preserves integral entries and limiting polynomial traces.
The sofic tests use finite products and the translated finite tables on the interiors of intervals.
For the group of order two, the product with \(\mathbb Z\) is sofic directly.
The restricted bases and the groups of step functions are directed unions of finite products, preserving amenability and the uniform derived-length bound when applicable.
Projection to the shift coordinates preserves torsion freeness, and killing the order-two lamps leaves torsion-free quotients with elementary abelian kernels throughout the solvable example.

In the two-generator substitution the shifted supports can intersect only at position one, where the commutator is supported at inner position zero with value \(l_i\).
These same words give the embeddings compatibly with every folding map.
The element \(h^{-1}t^n h t^{-n}\) separates periods \(n\) and \(2n\).
Finite supports separate individual elements eventually, and pointwise evaluation gives trivial intersection even for the step functions.
The decreasing kernels therefore give marked convergence.
The left tail and finitely many jumps identify \(S(A_0)\) with a countable free abelian group, so the common normal kernel in the two-generator subgroup is free abelian by the successive cyclic splittings.
The embedded \(T\) survives every folding and preserves all singular laws and kernel projections.

The fixed coefficient bound and stabilized moments give weak convergence on a common compact interval.
Subtracting the equal masses at zero makes the capped positive logarithms converge.
Subtracting (1) leaves at least \(\log M\) in the limiting integral of \(\log(c/t)\) over \(0<t\le c<1\), whereas the limit operator's own tail tends to zero as \(c\downarrow0\).
This proves failure of uniform integrability even with the uniform lower bound for each integral template in the determinant class.
Squaring doubles the logarithms and preserves the kernel, yielding the stated contrapositives.

### Source coverage

The sources suffice at the indicated scopes.
The review checked the two closure conventions against [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) and [MSY23](../literature/MSY23/Yin_U003.md#definitions-47-and-410-two-closures-in-one-ambient-algebra).
For the earlier projection inputs it reused [R132](Yin_R_A0132_v1.md#whole-finding) and [R201 v2](Yin_R_A0201_v2.md#source-checks-and-limits) for the rational division criterion and the free kernel identity, with the [BBL21 hypothesis](../literature/BBL21/Yin_U001.md#general-base-algebra-and-the-a0001-strategy-interface).
The reviewer also checked the geometric subsum comparison against [Kakeya, p. 251](../../literature/pdf/Kak14.pdf#page=2) and the trivial amalgam case of [Elek and Szabó, Theorem 1](../../literature/pdf/ES10--arxiv-v2.pdf#page=2).
ES05 gives the omitted-zero bound by passing to the Gram square, while HS07 gives full determinants on the completed blocks.
The recorded source inspections suffice for those inputs.
The reviewer did not repeat the external proof audits.

The comparison in C855 with [Deninger, Theorem 6, pp. 10–11](../../literature/pdf/Den11--arxiv-v2.pdf#page=10) applies directly to the bounded almost surely nonzero weight at infinity on the ergodic independent shift.
The finite-period complex weight has a zero atom and need not be nonnegative, so that statement does not apply directly there.
The window calculation covers both cases independently.
C845 and the Heisenberg example are comparisons only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1211_v1.md#statement) | All hypotheses and conclusions, including each group class, the injective cases and the dichotomy. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1211_v1.md#argument) | Whole construction and (1)–(9), the embedding, normal chain, determinant and tail conclusions. |
| [Finding](#finding) | [C96](../../claims/Yin_C_A0096_v1.md#decision-alternating-coefficients) | Contrapositive of part 2 on finite direct powers. |
| [Finding](#finding) | [C248](../../claims/Yin_C_A0248_v2.md#decision-reviewed-all-real-nullities) | Half-trace projection through (10) and the precise group operations used. |
| [Finding](#finding) | [C373](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Trace, spectral laws and affiliated operations under inclusions. |
| [Finding](#finding) | [C555](../../claims/Yin_C_A0555_v1.md#decision-reviewed-torsion-free-separation) | Determinant and sofic permanence for products and shifts, and the substitution (5). |
| [Finding](#finding) | [C659](../../claims/Yin_C_A0659_v1.md#free-products-and-amalgamation) | Free products of sofic groups over the trivial edge. |
| [Finding](#finding) | [ES05](../literature/ES05/Yin_U001.md#es05-u001) | Theorem 5 with zero omitted and the summed matrix trace. |
| [Finding](#finding) | [C529](../../claims/Yin_C_A0529_v1.md#a-common-corner-and-first-returns) | First-return inverse and orthogonal partial isometries for an event of intermediate trace. |
| [Finding](#finding) | [C836](../../claims/Yin_C_A0836_v1.md#decision-reviewed-two-windows) | Tracial extension, windows (1), ranks (2) and logarithm formula (6) at full input rank. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graph realization of the relative inverse and possible free auxiliary coordinates. |
| [Finding](#finding) | [C12](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) | Constant rational expressions and invertible square auxiliary blocks. |
| [Finding](#finding) | [C1076](../../claims/Yin_C_A1076_v1.md#dimension-and-the-upper-estimate) | Affiliated column kernels and equality of their Hilbert projections. |
| [Finding](#finding) | [HS07 logarithmic ring](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Positive logarithms of inverse blocks, ring operations and multiplicativity under the variable changes. |
| [Finding](#finding) | [HS07 triangular formula](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Factorization of the bounded matrix after completion and the summed trace weights. |
| [Finding](#finding) | [C855](../../claims/Yin_C_A0855_v1.md#an-integrable-comparison) | Maximal minors and comparison of the logarithm with the largest partial sum. |
| [Finding](#finding) | [C845](../../claims/Yin_C_A0845_v1.md#statement) | Comparison with increasing kernels and a transcendental phase. |
| [Finding](#finding) | [Finite quotients](../../ledger/Yin_L_F0062_v1.md#finite-quotient-counterexample) | Scope of the finite Heisenberg quotient comparison. |
