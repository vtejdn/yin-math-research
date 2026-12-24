---
author: Yin
---

# Independent review of nullity and truncated logarithms for free measurements

## Finding

At 2026-12-24T04:41 I found the full statement and argument of [C1576 v1](../../claims/Yin_C_A1576_v1.md#decision-initial) valid, including the terminating choice of tests and the uniform bound at all depths.
I reviewed the proposal dated 2026-12-24T04:39 as a separate agent who took no part in its development.
I used the proposed mathematics, the initial statement and proof of C1575 v1, their mathematical prerequisites at the scopes below and the applicable rules.
I saw no development dialogue, defense or earlier review findings.
This finding concerns the stated stack theorem alone.

### Finite tests

I checked the algorithm in C1575 through its termination proof.
The transfers on fixed elements are inverse lattice isomorphisms by the composition and diagonal identities.
Every fixed class in the quotient of ground terms is represented by its own transferred meet.
Equality guesses determine inclusion through the meet term, leaving rational linear feasibility after replacing each scaled dimension by a variable.
Comparing lower and upper bounds, strictly if either is strict, eliminates each variable even with open endpoints.
Any actual failure of the output inequality would realize the selected finite constraints.

If all stages were feasible, the strict violation at zero would force \(a>0\) in the ordered field.
The gap after division by \(a\) bounds the height by \(n/\delta\).
Below a maximal proper element \(U\) the dimension list is finite by induction, and every remaining dimension is a dimension from that interval plus \(n-d(U)\).
The additive quotient by values bounded by a standard multiple of \(e\) kills the test error and preserves every fixed strict violation, since its excess exceeds \([j]e\), also when \(e=0\).
Bounded scalars act on the quotient because they preserve this subgroup.

The cofinal dimension argument of C1344 applies to each restricted interval.
Above a threshold for all noncofinal dimensions, failure of containment between trials of least and greatest cofinal dimensions would put both their meet and join below the threshold in objective value, contradicting supermodularity.
This gives attainment by descent in height, and joins give a largest maximizer.
For distinct parameters the gain from the join and meet is strictly positive in case of noncontainment, since a positive comparable dimension gap has a bounded reciprocal.
Thus each chain is finite, and its crossing parameters exist in the quotient even if differences of incomparable dimensions are infinitesimal.
The largest unrestricted maximizers are fixed and agree on the common lattice.
Joining a restricted maximizer with the unrestricted one shows containment in the latter.
Summing the winning line decreases between crossings gives the claimed upper bound by a common term, contradicting strict violation.
If \(a\) vanishes in the quotient, the increment bound already forces every volume to vanish.
This proves termination independently of any numerical implementation.

### Regularization and addition

For the positive pair I followed C1287 (3) back to the resolvent calculation in C515.
For \(E_i\) the expectation onto \(W^*(\mathcal B,A_i)\), the conditional resolvent at \((-s+\mathrm i\varepsilon)I\) tends in norm to \(-E_i((T+sI)^{-1})\) for each \(s>0\).
Since \(E_i((T+sI)^{-1})\ge(\|T\|+s)^{-1}I\), inversion in BBL21 (3.7) places the limiting shifts in the norm-closed base.
The order bounds, the sum identity from \((T+sI)(T+sI)^{-1}=I\), and the trace derivative with zero integration constant at infinity use no finite dimensionality of the base.
Congruence by the square root of an invertible base shift preserves the expectation identities and adds the same net trace logarithm on each side.
Grouping the last summands preserves amalgamated freeness by centering alternating words.
The grouped shift cancels on substitution, leaving \(\sum_i(C_s-H'_i)=C_s-sI\), including the singleton case.
Thus the total trace derivative cost is at most \(\mathrm t(I-sC_s^{-1})\le n\).

The ambient trace is modular on projections by polar decomposition of \((I-P)Q\).
The metric \(D\) belongs to the fixed base, so the compressed negative logarithms agree and are invariant.
The inverse compression formula puts every Schur complement for an inclusion between \(s'I\) and \(I\), giving the required increment bound.
For addition the signed diagonal is isometric and its first pivot is \(D_V\).
Minimizing over its translates gives \(A_0^*D_U A_0\le 2S\), leaving one copy of \(S\) for the floor \(s'I\).
Since \(D_U^{1/2}A_0\) is injective with dense range, its polar isometry identifies both full corners, including the contribution of the floor.
Factoring out \(D_U^{1/2}\) on both sides leaves \(A_0 A_0^*+s'D_U^{-1}\ge A_0 A_0^*+s'I_U\).
The positive singular values of \(A_0\) agree with those of the extended row, with total mass \(r\le n\).
The extra depth costs at most \(r\log M\) after doubling, and the factor three costs \(r\log 3\).
This verifies the second test with the stated \(e\), also for zero corners and nonclosed ranges.

### Kernel and logarithmic integral

Truncating each Gram at one preserves its kernel and its individual integral.
The sum decreases on the unchanged support, so its lower spectral masses increase by the dimension comparison of spectral projections.
This permits the original stack on the upper bound side for the regularized logarithm.
The complementary pivot at each kernel dominates the positive part of the Gram plus \(sI\) there, so only positive singular values contribute to its loss.
The iterated dimension inequality gives \(0\le\beta\le\nu\le n\) and bounds every base trial by \(\nu\).
The constant terms in the two logarithm bounds sum to \(n+mn\log M+\beta\log M\) before applying \(\beta\le n\).
Consequently (6) holds and, for example, \(1+c+n(3cM+M^2+1)\) suffices for \(C\).
The lists and this integer are independent of depth and measurement norms.
For each fixed row or measurement the integrand divided by \(u>0\) is bounded by one and tends to zero off the kernel.
Dividing (6) by \(u\) therefore forces the kernel trace \(\nu\) to equal the finite maximum \(\beta\), even for infinite logarithmic losses.
Monotone convergence then includes infinite depth, and at zero all truncated integrals vanish.

### Source scope

I found the recorded sources sufficient for the invoked interfaces.
I used the checked source units for BBL21, arXiv v2, p. 8, (3.7), FK52, pp. 522–524, and HS07, author edition, Proposition 2.24, pp. 22–23.
Only the interior bounded subordination identity and bounded determinant and corner formulas enter, with the normalized trace scaled back by the actual mass of each corner.
I checked their application from those units without a fresh inspection of the original papers or a review of the analytic foundations.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1576 statement](../../claims/Yin_C_A1576_v1.md#statement) | All hypotheses, first-list tests, both maxima and the uniform estimate including both endpoints. |
| [Finding](#finding) | [C1576 argument](../../claims/Yin_C_A1576_v1.md#argument) | Whole proof through (6), the computable constant and both limiting arguments. |
| [Finding](#finding) | [C1575 initial input](../../claims/Yin_C_A1575_v1.md#decision-initial) | Finite inequality (3) with the actual traces, actions, gaps and common error. |
| [Finding](#finding) | [C1575 statement](../../claims/Yin_C_A1575_v1.md#statement) | Shared fixed lattices, lists of terms and uniformity in both parameters. |
| [Finding](#finding) | [C1575 argument](../../claims/Yin_C_A1575_v1.md#argument) | Ground search, quotient, maximizing flags, finite sums and termination. |
| [Finding](#finding) | [C1344 attainment](../../claims/Yin_C_A1344_v1.md#why-the-maximum-exists-without-completeness) | Cofinal dimensions and ordered optimizers in intervals. |
| [Finding](#finding) | [C1344 finite sums](../../claims/Yin_C_A1344_v1.md#the-finite-sums-in-the-ordered-group) | Crossing and restriction arguments as adapted to bounded scalars. |
| [Finding](#finding) | [C1287 pair](../../claims/Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) | Identity (3) over an arbitrary tracial von Neumann base. |
| [Finding](#finding) | [C515 derivation](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Negative-axis limit, shifts, derivative and constant in (4). |
| [Finding](#finding) | [C1345 v2](../../claims/Yin_C_A1345_v2.md#subordination-on-a-fixed-list-of-inputs) | Cost in (2) and its extension to the finite stack. |
| [Finding](#finding) | [BBL21](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior conditional expectation onto each generated algebra. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Traced derivative and multiplicativity for bounded invertibles. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Triangular elimination in corners with inherited trace weights. |
