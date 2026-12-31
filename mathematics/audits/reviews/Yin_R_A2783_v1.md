---
author: Yin
---

# Disappearance of logarithmic divergence in the marked limits of C2796

## Finding

At 2026-12-31T19:10 UTC an isolated agent for Yin independently checked the full statement and argument of [C2796 v1](../../claims/Yin_C_A2796_v1.md#statement).
The reviewer had no part in development and received the fixed mathematical inputs listed below without earlier assessments, reviews or development discussion.
The argument establishes all three conclusions, with the nonnegative sign asserted for the specified choices.
The review uses the cited results at their stated scopes and checks their application here.
It does not re-audit their proofs or underlying sources.
Both coefficients have infinite support, so this finding leaves the integral questions in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) open.

The scale lists recover every required acting label, and the two reference lamps generate the retained orbits under the enlarged action, including the two new lines.
Inverse dilations supply all the dyadic roots in the second construction.
Both the expression marks and the optional generating lists have bounded word cost, so C2795 applies to every marked limit and separately to each fixed rational substitution for all sufficiently large starting parameters.
The starting parameter may depend on the substitution.
The stage laws and torsion-freeness persist on restriction to the generated subgroups.
The nontriviality of every fixed nonconstant lamp monomial preserves the torus Haar law in the limit.
Thus the bounded polynomial approximations have the same trace \(L^2\) errors throughout, even for the discontinuous comparison.
Telescoping each fixed Gram moment gives a uniform multiple of those errors, while the polynomial moments stabilize by word tests.
The common norm bound gives weak convergence.
Adding the labels needed at each fixed \(j\) by diagonal extraction preserves the original marked subgroup and its law, so the sign argument applies to every original convergent subsequence.

The depth choice gives \(m\gtrsim(j+j_0)^2\), hence the sixteen clock nullities total \(O((j+j_0)^{-4})\).
Fixed triangular copies with identity diagonal have uniformly bounded inverses.
On the interval, solving backwards from \(\xi_j\) and forwards from \(\eta_0=b+D\xi_0\) gives the displayed powers of \(a\), including the order \(a^jDa^{-j}\) in the last output.
The inverse substitution and output shear cost at most \(C(j+1)\) each, also for the isolated site \(j=0\).
With \(s=C(j+1)^2t\), the identity contribution is at most \(C'(j+1)s^\alpha\) since it vanishes for \(s<1\).
Each closed edge assigns its two outputs to opposite intervals, so the input Gram splits over the intervals.
The summed interval trace already includes the \(j+1\) origin positions, each of probability \(2^{-j-2}\).
Indeed \(\sum_{j\ge0}(j+1)2^{-j-2}=1\).
The weights sum every polynomial loss and preserve an error \(O(j_0^{-4})\) independent of \(t\).
Polar decomposition doubles the entire count for the selfadjoint double of a square.

At both stages of the smooth construction the two shear tails at \(h=t^{-1/3}\ge2\) cost at most \(2a_K(Ct^{1/3})\) since the off-diagonal factors other than \(K^{-1}\) are uniformly bounded.
Each pivot has fixed law, zero kernel and finite negative logarithmic integral, making this term integrable in \(dt/t\).
The same substitution preserves integrability of the preceding bound, leaving the stage error independent of \(t\).
The relatively open interval \([0,2t)\) gives the required upper estimate on the limiting count through \(t\) by the lower limit of the stage counts through \(2t\).
Only after this passage is the error discarded and the bound integrated, excluding a zero atom as well as an infinite negative logarithm.

For the sign choice each separate clock graph uses only its own input, the two mark arrays and the wrapped shift.
Its auxiliary solve gives nullity \(\kappa\) by C2793.
Using separate variables leaves the eliminated guard rows unchanged and keeps the auxiliary pivot triangular of bounded order, so C2793 (3) still gives the same form of count estimate.
The lift in C2619 retains the original inputs and has zero auxiliary residuals, with only a fixed norm factor from clearing denominators.
Conditional on the arrays a maximal nonzero Laurent minor has integral coefficients and generic rank is attained almost everywhere.
The product of positive singular values dominates the absolute minor there.
The circle mean of its logarithm is nonnegative by factorization, including unit roots by dominated convergence using \(|1-rw|^2=(1-r)^2+r|1-w|^2\) for \(1/2\le r<1\).
After averaging with trace divided by \(m\), the truncated logarithm is bounded below by \(\kappa\log\epsilon\).
Taking \(m\to\infty\) before decreasing \(\epsilon\) gives a nonnegative full logarithm for each limiting clock graph.

Retaining those sixteen graphs and all remaining auxiliary rows gives a square on all inputs.
Its remaining triangular diagonal uses identities and differences from infinite-order unitaries up to signs, adjoints and clearing factors of modulus at least one.
Every fixed positive power of each such group label remains nontrivial.
The diagonal blocks are therefore units in the logarithmic ring with nonnegative logarithm.
Adding the omitted rows increases the Gram, and eliminating the identity in the selfadjoint step leaves the negative Gram.
Ordering the interval inputs by descending \(\xi\) and ascending \(\eta\) makes the change to \(v\), descending \(e\), \(b\) and ascending \(f\) triangular with unitary diagonal.
Thus the copies, interval operations and doubling preserve nonnegativity.
The uniform interval norm and the summable weighted dimensions control the positive logarithms, which in turn bound the negative parts interval by interval.
This justifies integration of the limiting mixture.

Finally \(MVy=MUx\) retains the exact bounded lift \(y=r(u,v)x\) and the old residual while contributing \(\log M+\ell(V)\) per auxiliary pivot.
The six-lamp law fixes this cost and the conjugation relations persist, so one integer suffices throughout.
Repetition in the polarization changes only the fixed size and constants.
The final diagonal pivots remain conjugates of the same coefficient with logarithm zero, and their inverses and the eliminating shears belong to the logarithmic ring.
These choices preserve the stage divergence and give the claimed sign at the limit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2796 statement](../../claims/Yin_C_A2796_v1.md#statement) | All hypotheses, choices, quantifiers and conclusions. |
| [Finding](#finding) | [C2796 argument](../../claims/Yin_C_A2796_v1.md#argument) | Entire proof and the interfaces below. |
| [Finding](#finding) | [C2795 statement](../../claims/Yin_C_A2795_v1.md#statement) | Marks, local indicability, fixed rational substitutions and finite count (2). |
| [Finding](#finding) | [C2795 scale choices](../../claims/Yin_C_A2795_v1.md#word-cost-in-a-finite-system) | Direct circuit depth and padding. |
| [Finding](#finding) | [C2793 statement](../../claims/Yin_C_A2793_v1.md#statement) | Clock nullity, trace and auxiliary equations. |
| [Finding](#finding) | [C2793 transfer](../../claims/Yin_C_A2793_v1.md#the-full-stack) | Inequality (6), cutoffs and shear tails. |
| [Finding](#finding) | [C513 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Inversion, multiplicativity and block shears. |
| [Finding](#finding) | [C2619 clock](../../claims/Yin_C_A2619_v1.md#reading-the-position-by-two-finite-sums) | Polynomial graph and independent wrap. |
| [Finding](#finding) | [C2619 finite system](../../claims/Yin_C_A2619_v1.md#the-ordered-product-and-its-actual-positive-trace) | Sixteen guards, auxiliary pivots, bounded format and lifts. |
| [Finding](#finding) | [C2620 statement](../../claims/Yin_C_A2620_v1.md#statement) | Stage group, comparison and divergent system. |
| [Finding](#finding) | [C2620 argument](../../claims/Yin_C_A2620_v1.md#argument) | Scale embeddings, interval equations, weights and final copies. |
| [Finding](#finding) | [C2622 statement](../../claims/Yin_C_A2622_v1.md#statement) | Stage divergence and smooth coefficient properties. |
| [Finding](#finding) | [C2622 lamps](../../claims/Yin_C_A2622_v1.md#operations-on-the-lamps) | Group extension, conjugations and quotient (6). |
| [Finding](#finding) | [C2622 diagonal construction](../../claims/Yin_C_A2622_v1.md#inserting-the-comparison-and-obtaining-a-single-diagonal-coefficient) | Auxiliary lifts, polarization and diagonal pivots. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and distinction from the integral questions only. |
