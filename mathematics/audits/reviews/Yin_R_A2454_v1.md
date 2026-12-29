---
author: Yin
---

# Independent review of the two-sided cut bound for negative factors

## Finding

At 2026-12-29T23:34 UTC an isolated agent for Yin independently checked the entire statement and argument in the [initial decision of C2482 v1](../../claims/Yin_C_A2482_v1.md#decision-initial).
The reviewer had no part in development and received the fixed proposal and its necessary inputs without development discussions, author defenses or prior findings on the proposal.
The argument establishes all three uniform bounds, both one-sided estimates and the conditional conclusion on cancellation.

**Integral representatives.**
By polar decomposition, an injective square matrix has dense range in this finite tracial setting.
Thus no nonzero scalar row kills all coefficient columns, including for the adjoint of a suffix.
The determinant of a selected maximal minor changes by the factor \(\det T\), giving (5).
In the adjugate construction the selected minor occurs \(k\) times and each replacement uses a distinct set of column indices.
The sum of absolute values is therefore at most \(k\) times the sum of squares of all maximal minors, since the entries are integral.
Under (3), taking independent rows from the suffix coefficients selects a subsum of the squared mass, and taking rows from the adjoint prefix coefficients does the same for the adjoint suffix because \((B_h A_g)^*=A_g^*B_h^*\).

**Changes of coordinates.**
The first linear system has the witness \(A\mapsto T_j A T_i^{-1}\).
Its rank is at most \(k^4\), so the relevant minors, including those with a replaced column, are bounded by \((k^4)!(HM^d)^{k^4}\) independently of the number of labels.
Density of the range of \(Z_i\) fixes the output \(E\) of any solution on \(D\).
Summing the coefficient estimates costs at most a dimensional constant times \(M^d\) beyond the bound on the solution.
After clearing the common denominator, the second system again has bounded rank.
Scaling the free-variable solutions gives integral vectors spanning the rational solution space.
The determinant product is nonzero at \((T_j,T_i)\), so interpolation on the proposed grid gives a nonsingular pair with bounded entries and, by integrality, bounded inverses as in (6).
For each eigenvalue the intertwining identity gives an injection of the right generalized eigenspace into the left one.
The closure of its image has the source trace by polar decomposition, and the total multiplicity on each side is \(k\).
Hence the determinant ratio is exact even when the full logarithm of \(D\) is \(-\infty\).

**Drift and sparse times.**
The average \(F_s(D_i)/s\) is nonincreasing in \(s\).
At length \(k-u\), C565 (8) thus gives \(F_{k-u}(D)\le-bd\) for the product of the original factors.
The scalar full logarithms sum to the logarithm of the absolute determinant ratio.
The two discarded tails together cost at most \(2u C_0d\log(2H)\).
This error and the bound \(\log(k!H^k)\) from (5) each cost at most \(bd/4\) for the specified gaps.

In C2480 (5) the new parameters give \(\beta=b/(4k)\) and \(\eta=u/(16kH^2)\).
Since \(1/u=O(\log(2H))\), (8) of C2482 follows, including \(a=2\) for \(H=1\).
Each merger preserves the represented maps on the retained indices and retains at least a fraction \(\eta\) of them.
At most \(H-1\) mergers leave at least \(a\eta^{H-1}\ge2\) indices.
The gap inequalities persist on sublists.
For the first retained gap \(d\), (7) forces trace at least \(u\) below or at the spectral threshold \(e^{-\beta d}\).
Pulling back this space under \(Z_i\) loses no lower bound on dimension, since its complement in the target has trace at most \(k-u\).
At all retained points from \(j\) onward the growth from \(j\) is at most \((M')^{d/r}\le e^{\beta d/2}\).
The merged column is injective because its translate at \(i\) is \(Z_i\).
On the closure of the image of the common space under this column the average Gram matrix compresses to at most \(H e^{-\beta d}I\le I/2\).
Its squared tracial distance from the identity is at least \(u/4\), whereas the off-diagonal ratio frequencies after dropping \(i\) are at most \(2\eta\), giving at most \(u/8\).
This uses no growth estimate at unselected times.

**Counting and cancellation.**
The dyadic subdivision of C2480 excludes a list shorter by one in each subinterval by prepending the first point, giving the one-sided estimate per type.
Reversal and adjoints preserve the singular functions and exchange prefixes with adjoint suffixes.
In the two-sided subdivision, a child of width \(w=s/(4(r+1))\) has distance at least \((s-w)/2\ge\max(d_0,rw)\) from one extreme when \(s\ge4d_0\).
The corresponding longest list extends in the parent and the other length cannot decrease there.
This proves the induction, including singleton children.
The factor \((H+1)^{4k^2}\) for type pairs and replacement of \(H\) by \(kH\) both fit (2) after increasing \(C\).
Distinct labels or agreement of signs preserve the coefficient sum on collection.
In (4) the squared mass is bounded by the square of the uncollected sum, at most \((K+J)^2\).
For fixed parameters and \(K,J\), division by \(n+1\) gives the asserted probability limit.

**Sources and scope.**
The coset decomposition and convergence of leading integrals in C2480 apply to each embedding of a fixed negative example, whose coefficient sum is also preserved.
The source identification and hypothesis check in C565 for Fack and Kosaki, Theorem 4.2(ii), printed p. 286, cover bounded operators with the unnormalized finite trace used here.
The review reused that source check and found no unresolved source use in the proposal.
It did not re-audit the external proof, the unrelated conclusions of the input Claims or a Task completion argument.
The result allows a short final product with large intermediate cancellation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2482 statement](../../claims/Yin_C_A2482_v1.md#statement) | All three uniform cut bounds, one-sided counts and the cancellation conclusions under the stated hypotheses. |
| [Finding](#finding) | [C2482 argument](../../claims/Yin_C_A2482_v1.md#argument) | Whole argument from integral representatives through the two-direction subdivision, including the dependence on the threshold. |
| [Finding](#finding) | [C2480](../../claims/Yin_C_A2480_v1.md#decision-reviewed-prefix-count) | Embedded copies, selection and compression on retained indices, parameters and one-sided counting. |
| [Finding](#finding) | [C565](../../claims/Yin_C_A0565_v1.md#singular-values-and-brown-projections) | Product inequality (8) for bounded matrices at the same leading trace. |
