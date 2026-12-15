---
author: Yin
---

# Prescribed determinant losses under planar perturbations

## Finding

At 2026-12-15T14:09 UTC an isolated Codex reviewer independent of proof development checked the complete [candidate](../../claims/Yin_C_F0392_v2.md#decision-widths-candidate) dated 2026-12-15T14:06.
The reviewer received the fixed mathematics, applicable rules and Task scope, with no development dialogue, proposer defenses or earlier findings before forming an initial judgment.
The claimed losses and limit assertions hold, including the order of the sufficient column threshold up to constants.

### Common hypotheses and limits

The uniform square has coordinate variance \(1/2\), so independence preserves second absolute moment one before division by \(\sqrt n\).
Each real parameter has conditional interval probability \(O(n^{1/2}\delta_n/\epsilon_n)=O(n^{-21/2})\), with orthogonal directions and \(n-1\) usable neighbors.
All diagonals vanish.
The bounded skew entries and the shrinking normalized supports of both sparse models give (L-off) directly.
In the marked model every incident edge costs at most one in the raw Lindeberg sum and only \(O(nr_n)\) edges are incident.
For \(n\ge2\) the determinant at each fixed shift is a nonzero polynomial because its restriction to matrices with constant real off-diagonal \(t\) has leading coefficient \((n-1)(-1)^{n-1}\).
Joint density therefore suffices at each prescribed point.

The scalar noise coefficient \(1\) meets both joint kernel conditions and has no proper nonzero channel subspace.
The weak comparison applies to the selfadjoint input, and the degree-one positive-tail and potential estimates apply with zero diagonal and compact limit.
The semicircle substitution gives zero unweighted mean for \(\log|2\cos\theta|\), while its integral against \(\cos(2\theta)\,d\theta\) equals \(\int_0^\pi\sin^2\theta\,d\theta=\pi/2\) by integration by parts across the integrable singularity.
Thus the free log at zero is \(-1/2\).
The mean squared row norm is \((n-1)/n\), so the array moment transfer applies also at the shift \(3\).
In (1) and (2) a positive lower bound on the correction along a subsequence separates the roots from the free target in probability there.
Conversely, exponentiation and moment transfer give every asserted positive moment limit, including zero when the log tends to \(-\infty\).

### Marked columns

The unmarked edges contribute \(2(n-r_n-1)/n\) to each unmarked column at the stated cutoff and have copy separation of order \(n^{-1/2}\) with fixed positive probability.
All incident edges together are an allowed \(o(n^2)\) exception for that separation test.
The probability of any jump is \(O(n^{-4})\).
Scaling the marked rows and columns on the complementary event multiplies the determinant by \(\epsilon_n^{-r_n}\), leaving exactly the cross factor \(\sqrt{\epsilon_n}\).

Across all nonempty blocks the conditional root exclusions cost \(O(n^{2+1/2-8})\) and the small entry exclusions cost \(O(n^3 n^{-8})\).
For large \(n\) each such block has size at least two and is almost surely invertible by the same polynomial test.
The two coordinate derivatives bound every off-diagonal inverse entry by \(O(n^8)\).
The off-diagonal identity in \(X^{-1}X=I\) then bounds each diagonal entry by \(O(n^{1+8+4-1/2})\), giving ample room in \(n^{20}\) for the norm.
The relative perturbation is \(O(n^{20+1/2-K/2})=o(1)\), uniformly controlling the log per dimension.

For size \(m=n-r_n\sim n\), exponential concentration at fixed tolerances and \(O(m^{-4})\) singular-count failures are summable even with repeated sizes.
For \(m=r_n\ge\sqrt n\) the count failure is \(O(n^{-2})\).
At the natural block scale the dyadic tail above \(O(\log m)\) indices is bounded after normalization by a convergent sum of \(Ct e^{-c\sqrt t}\).
The omitted logs cost \(O(\log^2 n)\) before normalization and the positive logs are \(O(m)\) by the squared entry sum.
This gives clipping for the large block and \(o(n)\) total log for the small one after accounting for \(r_n\log(n/r_n)=o(n)\).
Below \(\sqrt n\) the direct \(O(r_n\log n)\) bound suffices, with zero cost for the empty block.
Consequently (1) gives the exact criterion for convergence **to the free value in this construction**, and the upper limit subtracts the lower limit of the corrections.
A nonzero constant limiting correction would give a different ordinary limit.

### Odd kernel

Opposite signs give separation and all symmetrized differences fit \(4/\sqrt n\) eventually.
The fixed purely imaginary law is eligible on even sizes, where the scalar polynomial lower bound has exponent \(376\).
Using the first even minor at odd sizes costs only a factor \(\sqrt{(n-1)/n}\) and at most two uses per even dimension.
Interlacing on each side of zero leaves exactly one zero at odd sizes.
The all-parity intermediate estimate bounds the normalized negative tail by the integrable majorant \(\log^+(C/x)\) at \(x=i/n\), apart from \(O(\log n)\) nonzero terms of size \(O(\log n)\) and the omitted zero.
Hence the nonzero log sum divided by \(n\) tends to the free value.

With \(A\) enlarged for the normalization, the relative error on the nonzero subspace is \(O(n^{A+1/2}\epsilon_n)\).
The row cancellation bound for the second largest coordinate of a real kernel vector yields a real uniform term of half-width at least \(c n^{-5/2}\) in the quadratic form.
Conditional failure at \(n^{-6}\) is \(O(n^{-7/2})\).
The Schur error divided by \(\epsilon_n n^{-6}\) is \(O(\epsilon_n n^{A+7})=o(1)\), leaving precisely the log correction in (2).

### Sparse components and the inverse

The two edge probabilities \(D_n/n\) and \(k/(9n)\) give the required variances and the differences fit \(3/\sqrt{D_n}\) and \(8/\sqrt k\), respectively.
By the copy density bound, the probability that two copies differ by less than \(n^{-K-2}\) is \(O(n^{-3})\).
An edge changes either component count by at most two.
The conditional exponential estimate therefore works in both directions.
For isolated vertices the exponent at relative error \(1/\log n\) is bounded below by \(c n e^{-2D_n}/((1+D_n)\log^2 n)\), eventually larger than \(\sqrt n\).
Each isolated site loses at least \((K-1)\log n-L\) against the fixed clipped log.
Passing first in size and then in \(L\) proves (3) because \(X_n/n\to0\).
Conversely the smallest-value bound costs at most \((4K+46)\log n+O(1)\) per omitted index.
With no exceptional columns the total is \(o(n)\) for \(cC_*>1\), proving the order comparison at zero for fixed column lower bound and polynomial width.

For \(k=\lfloor(\log\log n)^{1/3}\rfloor\) the center is eventually unique and the missing edges have total probability sum \(O(k^2)\) per proposed star.
The count has mean at least \(n e^{-Ck^2}\) and the lower-deviation exponent is at least \(c n e^{-2Ck^2}/(1+k)\).
The signed star has eigenvalue \(3\), and scaling plus noise moves it by \(O(\epsilon_n^2+\sqrt n\,\epsilon_n)\).
Thus at least a fraction \(e^{-C'k^2}\) of inverse eigenvalues have modulus at least \(n^{K-1}\).
This fraction times \((\log n)^p\) diverges for every \(p>0\) on the same event.
It forces the asserted log loss at \(3\) and uniform divergence of the inverse potential on the disk, where all other terms are bounded below by \(-\log 2\).
The pole has a neighborhood of vanishing limiting mass, so bounded continuous inverse tests still converge to the law of \((3-s)^{-1}\).

### Scope and sources

All failure estimates used for pathwise conclusions are summable or covered by the stated arbitrary-coupling results.
The scalar pencil \(x-z\) and polynomial \(P(x)=x\) give the same examples for both determinant Tasks, including failures on even sizes away from \(P(0)\).
The inverse gives a boundedly invertible free denominator with weak convergence and failure of local potential convergence and logarithmic tests.
These examples do not classify general pencils or rational expressions, and this finding covers no Task completion.
The fixed project inputs below supply the substantive estimates at the indicated scopes.
I checked their applicability and the changed component argument, relying on the established estimates without repeating their full proofs.
I found no missing source for the new deductions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Three scales](../../claims/Yin_C_F0392_v2.md#statement) | All hypotheses, choices of sequences, limits, comparison in order and moment assertions. |
| [Finding](#finding) | [Scaling](../../claims/Yin_C_F0392_v2.md#proof) | Common arguments and entire exceptional-column proof including repeated block sizes. |
| [Finding](#finding) | [Odd loss](../../claims/Yin_C_F0392_v2.md#skew) | Both parities, nonzero spectral sum and scalar Schur complement. |
| [Finding](#finding) | [Sparse components](../../claims/Yin_C_F0392_v2.md#sparse) | Both laws, concentration, clipping, converse estimate and inverse conclusions. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence, Lindeberg and zero diagonal conditions. |
| [Finding](#finding) | [Planar perturbations](../../claims/Yin_C_F0400_v1.md#statement) | Every edge, scalar strictness and the polynomial cost at zero. |
| [Finding](#finding) | [Column estimate](../../claims/Yin_C_F0399_v2.md#statement) | Cutoffs, omitted counts, failure rates and negative tails. |
| [Finding](#finding) | [Separated copies](../../claims/Yin_C_F0399_v2.md#few) | Separation thresholds and permitted exceptional pairs. |
| [Finding](#finding) | [Strict families](../../claims/Yin_C_F0399_v1.md#statement) | Scalar coefficient assumptions inherited by the column estimate. |
| [Finding](#finding) | [Weak comparison](../../claims/Yin_C_F0397_v1.md#weak) | Selfadjoint law, expected convergence and exponential row concentration. |
| [Finding](#finding) | [Planar potentials](../../claims/Yin_C_F0393_v1.md#statement) | Original degree-one inputs, positive logarithmic tails and local norms. |
| [Finding](#finding) | [Root moments](../../claims/Yin_C_F0385_v16.md#array) | Mean squared row norm and transfer to every fixed positive moment. |
| [Finding](#finding) | [Eligibility](../../claims/Yin_C_F0385_v17.md#statement) | Even dimensions of the purely imaginary sign law. |
| [Finding](#finding) | [Least singular value](../../claims/Yin_C_F0187_v33.md#statement) | Even sign matrices, principal minors and normalization change. |
| [Finding](#finding) | [Intermediate values](../../claims/Yin_C_F0187_v32.md#statement) | Linear bound above logarithmic indices on both parities. |
| [Finding](#finding) | [Component exposure](../../claims/Yin_C_F0392_v1.md#isolated-stars) | Counting and concentration with the two new edge probabilities. |
| [Finding](#finding) | [Rational operators](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Bounded free inverse example only. |
| [Finding](#finding) | [Potential modes](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Distinction between original and inverse potentials and tests. |
| [Finding](#finding) | [Pencil limits](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Scalar affine examples for parity and moments. |
| [Finding](#finding) | [Polynomial limits](../../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Identity polynomial at the two prescribed points. |
