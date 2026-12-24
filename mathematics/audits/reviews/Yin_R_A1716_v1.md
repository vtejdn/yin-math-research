---
author: Yin
---

# Independent review of determinant ranges on iterated products

## Finding

At 2026-12-24T19:42 UTC I reviewed the [initial submission of C1756](../../claims/Yin_C_A1756_v1.md#decision-initial) for Yin as a separate agent who took no part in developing the proof.
I received the fixed proposal and checked its statement and complete argument against the mathematical inputs below in isolation from development discussions, defenses and prior findings on the submission.
The proof establishes all the stated conclusions.

The replacement of ordinary inverses preserves the values on the original domain and permits both comparisons on the same pair of graphs even outside the restrictions.
In C1753 the unit used for the graph acts by one on the kernel of \(X\) and by \(X^*X\) on its support.
This accounts for both the omitted zero and the factor of two with summed trace.
C1754 applies to each bounded border separately, giving finite absolute logarithms, integer ranks and a common power bound after taking the union of the test lists.
Single letters are unitary and scalar entries change by at most the Euclidean slot displacement, so a common integer \(D\) follows even by summing the entry norms.

At fixed coefficients, deleting trivial syllables in a free product never increases the total word length, and projection to any central tuple uses exponents bounded by that length.
Thus the trace expansions agree up to Gram degree \(\lfloor L/2\rfloor\), including the common input width at degree zero.
The fixed-coefficient rank tests give equal zero masses.
Taking the geometric mean in the scaled tail bound costs a factor \(h^{-1/2-\beta/4}\le h^{-1}\).
Consequently C1755 applies in both directions with \(k=1\), \(\alpha=\beta/2\) and \(m=1+\lfloor L/2\rfloor\).
The scaling corrections cancel.

At a fixed marking the two matrices act on common spaces, as required for the spectral comparison of C1750.
If the ranks differ, the higher rank loses at least one unit of mass by threshold \(d\), so \(w\le A d^\beta\).
This gives \(w^{-1/2}\le\sqrt A\,w^{-1}d^{\beta/2}\), enough to absorb both absolute logarithmic bounds.
For equal ranks, \(s_B(u)>t\) exactly when \(u<r_t(B)\) by right continuity, including at atoms.
The two spectral comparisons bound the quantile displacement by \(d\), and rank zero gives an empty integration interval.
For \(0<d<1\) the clipping cost integrates \(b_B(t)/t\) up to \(d\), and the negative moment costs at most \(n+\alpha A w^{-1}/(\beta-\alpha)\).
These bounds give the same exponent as the marking comparison.
For \(d\ge1\) the absolute logarithms suffice, and \(d=0\) gives equality at a fixed marking.

The saturated subgroups form a closed space of relation answers, and each is determined by a finite basis of its rational span.
This gives countability.
C1754 realizes each admissible finite pattern in a cyclic group, using the trivial group when every answer is positive.
The cutoff separates the zero and two nonzero signs of each weight polynomial and bounds the slot norm.
Hence every allowed Boolean restriction is relatively closed, and (1) gives continuity on the cutoff and at fixed slots.
This proves compactness and the stated density even with restrictions.
The Gaussian integer assertion uses integral real tests and the convention of C1754 that scalar constants are included as slots.

For the effective assertions, the boxes and patterns cover all admissible points, and each occupied part admits an algebraic sample under the stated algebraicity assumptions.
Indeed, after projecting onto one coordinate by real elimination, each nonempty sign condition contains an algebraic root or a rational point in a complementary interval.
Fixing a sample coordinate preserves algebraic data for the remaining projections.
For a cyclic realization the exponents suffice to compute moments to any required order, independently of the cutoff on relation questions.
The known kernel correction in C1755 and the convergent logarithm series with argument of modulus less than one give the remaining numerical precision.
The two error allowances therefore control the whole sampled range and both extrema.

The cited inputs suffice at the scopes below.
I used the recorded source check of Coste's October 2002 text for rational elimination, with algebraic constants specified by equations and isolating intervals.
I found no missing source for the argument.
This review covers the applications of the accepted inputs without a fresh audit of their underlying proofs or any Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1756_v1.md#statement) | Weighted estimate, rank and domain agreement, Gaussian specialization, constrained ranges, cyclic density, effective samples and extrema. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1756_v1.md#argument) | Entire proof from the bounded graph reduction through the two changes of parameters, compactness and sample evaluation. |
| [Finding](#finding) | [C1754](../../claims/Yin_C_A1754_v1.md#decision-reviewed-iterated-powers) | Allowed tree and slots, finite relation and scalar tests, cyclic representatives, integral ranks, weighted powers and absolute logarithms. |
| [Finding](#finding) | [C1753](../../claims/Yin_C_A1753_v1.md#decision-reviewed-sparse-difference) | Exact difference (1) and the bounded sparse graphs for rectangular expressions. |
| [Finding](#finding) | [C1755](../../claims/Yin_C_A1755_v1.md#decision-reviewed-sharp-moments) | Polynomial error (1) with known kernel and matching moments (2) at equal kernel masses. |
| [Finding](#finding) | [C1750](../../claims/Yin_C_A1750_v1.md#decision-reviewed-lower-counts) | Comparison of strict upper counts under a norm perturbation, including threshold zero. |
| [Finding](#finding) | [Cos00](../literature/Cos00/readme.md#elimination-with-rational-coefficients) | Rational real elimination for integral sign tests, feasibility and algebraic sampling. |
