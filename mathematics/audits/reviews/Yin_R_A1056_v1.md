---
author: Yin
---
# Independent review of computable descriptions and the field of group-ring ranks

## Finding

At 2026-12-21T14:15 UTC I found that the [argument of C1099 v1](../../claims/Yin_C_A1099_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1099_v1.md#statement) with the indicated hypotheses.
I inspected the [initial candidate](../../claims/Yin_C_A1099_v1.md#decision-initial) with Git blob ID `46dc68f9fb0789746df940c4506510fb37d3a71a`.
This finding covers the Claim alone.

I worked for Yin in a separate agent context and took no part in development or repair.
I received the objective, fixed input, scope and instructions without proposer dialogue, defenses or prior verdicts on C1099.
I formed my initial findings from the statement, proof and necessary mathematics before consulting the candidate assessment and the previous findings on the direct inputs.

### Delayed presentations and the weight

The [half projection](Yin_R_A1050_v1.md#the-projection-and-the-ambient-groups) needs only one fixed finite expression after failure of the finitely presented assertion.
In [the comparison of C1095](Yin_R_A1052_v1.md#a-fixed-integral-test-on-recursively-presented-groups), the cutoff and similarity enter the estimate alone.
I checked [the matchings and free lists](../../claims/Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) and [both uses of the lists](../../claims/Yin_C_A0491_v1.md#a-sequence-of-instructions).
Copies and routing work on formal occurrences, even with repeated or cancelling words.
The first lists centralize the required bit group and cyclic factor, and the second lists have trivial fixed subgroup.
Projection onto the fresh free letters proves injectivity for either list without testing any input word.
Enumerating the normal closure after substitution thus suffices throughout, including the final restriction to the fixed marking.
An index for this enumeration exists uniformly before the description returns, giving a free group if it never returns.

The change of variable \(t=R^2u^2\) gives \(du/u=dt/(2t)\) on the lower interval, and the upper interval contributes at most \(n d_n\log(16d_n)=O(H(n))\).
In a product each block retains its trace by right cosets, and the summed trace adds the integrals.
The fixed template has bounded cost per block, so (6) can be iterated with common constants.
The last sequence satisfies [the interval hypotheses](Yin_R_A1050_v1.md#the-two-random-matrices), with weight \(2^{-m-2}\), and its integral system has finite loss by the square Gram test.
All sums are nonnegative.
For \(\ell\in I_j,\ j\in I_m\), the three block sizes are \(2^\ell,2^j,2^m\).
Beyond \(2^\ell(1+\ell)^2\) and logarithms, the cost is \(2^j 2^{2m}\le(1+\ell)(1+j)^2\).
Since \(j\le\log_2(1+\ell)\), all remaining logarithmic factors fit in \(O_\epsilon((1+\ell)^\epsilon)\), including the singleton blocks by changing the constant.

### Finding and evaluating a small polynomial

The good choices from the lists at \(2N\) approach each fixed input within \(2^{-2N}\).
Local Lipschitz bounds, including inversion away from zero, give the requested precision eventually and the finite exceptions can be hardcoded.
The sparse binary example has at most \(\log_2\log_2 N\) free digits through position \(N\) for large \(N\), with distinct infinite choices and the stated tail bound.
Passing from the list field to its algebraic closure preserves algebraic independence.

For fixed support and coefficient bound, graded reduction has bounded branching and depth \(O(d^n)\).
The quotient and remainder estimates therefore hold uniformly even for candidates with large rational denominators.
The nondivisible monomials lie in a fixed union of slabs of bounded width, giving \(O(d^{n-1})\) coordinates, also for \(n=1\).
The base-two logarithm of the box count divided by \(hd^n\) is at most \(C_f c+o(1)\), whereas the input count gives a limit \(1/n!\) on this scale.
For sufficiently small fixed rational \(c\), the collision search uses exact rational arithmetic.
The two real coordinate errors give complex magnitude less than \(2^{-cdh}\).
For a good tuple the quotient contribution has exponent at most \(-d^2h+h+O_f(d^n)+O_x(d)\).
The remainder then gives the upper bound in (9), while independence over the rationals excludes zero.

The digit positions \(Mi+r\) cover exactly \(0,\ldots,h-1\), and \(d^nM=D\) makes the left array square.
The [seven products](Yin_R_A0430_v1.md#cost-in-signed-gates) act on vectors by integer linear combinations, with leaf multipliers bounded by \(D\).
Their \(O(D^{\log_2 7}\log(2D))\) cost fits in \(O(Dh)\) since \(7^7<2^{20}\).
The shifts of binary weight cost \(O(Dh)\), and recombination and Horner evaluation require \(O_n(D^2)\).
Each multiplication by \(x_i\) has a fixed graph system over \(U*\mathbb F_2\), which is finitely presented and torsion-free.
The [auxiliary kernel](Yin_R_A1050_v1.md#keeping-the-auxiliary-kernel-in-both-counts) contributes equally to the lifted subspace and to the nullity.
Clearing denominators only in the equations leaves the output threshold unchanged, including the atom at \(|P(x)|\).
Zero padding preserves the positive mass \(D\) as a lower bound.

The good candidate has ordinal at most \(N^{o(1)}=2^{o(q)}\), regardless of the waiting time.
The code distinguishes different \(q\), and no test of accuracy occurs in the partial map.
Since \(H(n_p)=O_x(Dh(1+q)^6)\), the corresponding terms of (1) at \(\epsilon=1\) grow at least as \(2^{q-o(q)}\) divided by a fixed polynomial in \(1+q\).
This contradicts convergence and proves the required independence.

### Field extension, rank and projection limits

The [exact scalar and descent arguments](Yin_R_A0984_v1.md#the-factor-input-and-exact-scalars) supply finite regular expressions, subgroup inclusion and equations over \(kF(G)\) for every rectangular rank sublevel.
For a finite subset of \(\overline{F(U)}\) only finitely many coefficients from \(F(U)\) are needed.
After choosing the independent tuple from these coefficients, the remaining extension over \(k(x)\) is finite separable.
A monic factorization of the primitive element's minimal polynomial over \(K(x)\) would specialize to one over \(k(x)\), since inverting one nonzero coefficient per denominator preserves every denominator as a nonzero polynomial and monicity preserves degrees.
Clearing the common denominator of a finite list in the power basis now reduces its relations to the kernel of a matrix over \(k\).
Elimination preserves that kernel under scalar extension, yielding (3) also for empty \(x\).
An element outside \(k\) in the intersection would contradict independence of the pair consisting of one and that element.

Expanding each sublevel equation in a \(k\)-basis of its coefficient span separates its values at \(a\) by (3).
This gives the maximum on all of \(V_a\).
In the approximation step, the same localization works for every relation because division by a monic polynomial introduces no new denominators.
The nearest specialized root approaches the chosen root by the product bound, so the resulting algebraic tuples approach \(a\) inside \(V_a\).
For every sequence in \(V_a\) tending to \(a\), [lower semicontinuity](Yin_R_A1031_v1.md#spectral-measures-and-arbitrary-inverses) and the maximum force rank convergence.
This gives the algebraic supremum and applies simultaneously to \(S\) and the stack.
The [two deficits](Yin_R_A1033_v1.md#trace-norm-at-independent-scales) converge at fixed scales by norm continuity of the resolvents and convergence of both ranks.
Choosing scales first at the limiting tuple controls the errors eventually for all larger \(u\) and smaller positive \(v\le1\).
The fixed-scale matrices converge in norm on the same finite tracial algebra, which gives the claimed trace norm limits by the triangle inequality.
Under \(\mathsf D_U\) the integrality implication follows by closedness of the integers in the failure case and by subgroup inclusion in the other case.

### The unconditional obstruction

The [commutator calculation](../../claims/Yin_C_A0248_v2.md#a-group-recording-a-set-of-lengths) has exponent \(\mathbf1_\Lambda(e-0)\) and an infinite-order central generator, as used in [C414](Yin_R_A0356_v1.md#selecting-marked-groups).
Only the forced bits enter the enumerated presentation.
Its universal torsion-free quotient maps to the chosen realization, keeping \(a\ne1\), and embeds in \(U\).
The finitely many relators of \(U\) carry every forced equality to all quotient markings in the neighborhood.
In an enumeration covering unbounded radii, waiting for the first pattern deciding each \(v_e\) would compute a total binary function disagreeing at its own index.
The patterns need only be individually realizable inside this neighborhood.
For \(g\ne1\), the uniform circle law gives positive measure where \(0<|1-e^{\mathrm i\theta}|<1\).
For \(g=1\) all mass is omitted.
Enumeration of the strict test together with that of trivial words would therefore decide the word problem of \(U\).

### Evidence and limits

I checked all ten dependency decisions against the invoked arguments and their selected review scopes.
Restoring the initial selector and omitting the later decision reproduced the reviewed blob IDs for C1093, C1095, C488, C476, C783, C1074 and C1076.
The C1025 and R984 files match commit `eb06ce26`, and C413, C414 and their reviews match `95a91d58`.

For attribution I used [R430](Yin_R_A0430_v1.md#source-coverage) for Strassen, §2, pp. 354–355.
I reused [R418](Yin_R_A0418_v1.md#source-scope) for Stacks Tag 030N on finite separable extensions, [R735](Yin_R_A0735_v1.md#sources) and [the residue field statement](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) for Tag 00FV, and [R355](Yin_R_A0355_v1.md#source-completeness-and-limits) for Chiodo v4, Proposition 3.8 and Theorem 3.9 on countably generated recursive presentations.
I accepted the recorded source evidence at these uses without a new audit of external proofs.
I found no unresolved mathematical or substantive source issue.
Neither determinant class on \(U\) nor the truth value of the finitely presented Atiyah assertion is determined here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1099_v1.md#statement) | Both descriptions, all quantifiers and hypotheses, (1)–(4), the examples, both limits, integrality and unconditional obstructions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1099_v1.md#argument) | All six sections, including delayed enumerations, all weights, effective division, circuit and graph estimates, specialization, rank and trace norm limits. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_A1099_v1.md#limits-of-effective-selection) | Quotient markings, diagonal avoidance, realizable patterns and strict positivity. |
| [Finding](#finding) | [C1093](../../claims/Yin_C_A1093_v1.md#decision-reviewed-universal-tails) | Half projection, graph comparison at the endpoint and interval combination on uniformly recursive markings. |
| [Finding](#finding) | [C1095](../../claims/Yin_C_A1095_v1.md#decision-reviewed-marked-control) | Fixed template, threshold in (4) and presentation construction before effective selection. |
| [Finding](#finding) | [C488](../../claims/Yin_C_A0488_v1.md#decision-reviewed-one-parameter) | Seven products for a known digit matrix acting on vectors and the signed addition count. |
| [Finding](#finding) | [C1025](../../claims/Yin_C_A1025_v1.md#decision-reviewed-single-group-field) | Actual scalar expressions, subgroup inclusion, free product and equations for rank sublevels. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Primitive elements and power bases for the finite separable extensions. |
| [Finding](#finding) | [C783](../../claims/Yin_C_A0783_v1.md#decision-reviewed-scalar-extension) | Specialization into the algebraically closed base preserving finitely many nonzero constants. |
| [Finding](#finding) | [C1074](../../claims/Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Fixed-scale trace formulas and rank as the increasing limit. |
| [Finding](#finding) | [C1076](../../claims/Yin_C_A1076_v1.md#decision-reviewed-two-errors) | Visible affiliated solutions and monotone trace norm error bounds at independent scales. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Recursive universal torsion-free quotient and universal embedding. |
| [Finding](#finding) | [C414](../../claims/Yin_C_A0414_v1.md#decision-reviewed-fixed-word-problem) | Torsion-free realization of opposite bits with a nontrivial central letter. |
| [Finding](#finding) | [Str69](Yin_R_A0430_v1.md#source-coverage) | Recorded identification of the seven products and recombination in §2, pp. 354–355. |
