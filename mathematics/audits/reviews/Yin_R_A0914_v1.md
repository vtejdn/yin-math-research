---
author: Yin
---

# Independent review of the simultaneous interpolation in C956

## Finding

At 2026-12-20T13:55 UTC I completed an initial independent review for Yin of the [C956 v1 revision](../../claims/Yin_C_A0956_v1.md#decision-initial) registered at 2026-12-20T13:51 UTC.
I worked in a separate agent context and took no part in developing the proof.
I received the statement, argument, named inputs and applicable rules, with the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I inspected the claim and the needed arguments of C950, C954 and C955 before consulting their existing findings.
I received no proposer discussion, defense or earlier finding on C956.

**Mathematical finding.**
The whole argument works under the opening assumptions, including weak convergence for each list.
In the assertion about uniformity I read “(1) on its own” as imposing the pointwise zero-set tests on the individual list under those standing assumptions.
Weak convergence cannot be dropped from that reading.
For example, let \(\mu\) be uniform on \([0,1]\) and take all \(j\) entries of each list equal to \(1/j\).
Every fixed nonzero holomorphic polynomial vanishes at only finitely many of the distinct sites \(1/j\), so (1) holds, yet \(p_j(z)=z-1/j\) gives a discrepancy of one.
These empirical laws converge weakly to \(\delta_0\).
The finding concerns the classical approximation problem and gives no completion assessment for A0009.

### Restrictions and countable families

For a fixed closed zero set, domination of each subsequential limit of the empirical restrictions by \(\mu\) follows by testing nonnegative continuous functions.
Support on the set and equality of masses by (1) force equality with the restriction of \(\mu\).
Compactness gives convergence along the full sequence.
Products handle finite unions, and inclusion-exclusion of their indicators gives convergence against continuous tests on every finite Boolean combination.
This uses (1) beyond the particular degree chosen for the decomposition.

At dimension \(r\), two distinct \(r\)-spaces intersect in dimension less than \(r\), hence their inverse images have null intersection for the residual measure.
At most \(k\) of those images can have residual mass at least \(1/k\), by taking finite subfamilies.
Removing the resulting countable union leaves every space of dimension at most \(r\) null for the residual measure.
The last dimension exhausts the mass, and each part selected at dimension \(r\) annihilates every proper subspace of its own space as in (3).

An exhaustion can interleave the lists for different dimensions, retaining the order within each dimension.
At a finite cutoff the set assigned to a fixed included label is its inverse image less the union of the included predecessors in dimension priority.
It decreases to the desired set even when infinitely many lower dimensional labels precede it.
For each cutoff \(b\) a tail threshold works simultaneously for the two lists, the current labels and the first \(b\) continuous tests, comparing with the restrictions of \(\mu\) at that cutoff.
Taking the thresholds strictly increasing and using continuity from above for the limiting restrictions gives the claimed weak convergence to each \(\beta_i\).
The constant test and a finite collection of limiting masses summing to more than \(1-\epsilon\) bound the entire remaining empirical mass by \(\epsilon+o(1)\), including unassigned sites.

### Varying coefficients and ranks

If the restriction of \(p\) to \(W_i\) is zero, the zero-set discrepancy on that label equals the discrepancy of its total masses.
Otherwise take a subsequential limit \(\ell\) of unit normalized restrictions.
On labeled sites the error in evaluating these functionals is bounded by the dual norm error times \(\sup_x\|v(x)\|\) on the compact ball.
For every \(\delta>0\) the moving zeros eventually belong to the closed strip \(\{x:|\widetilde\ell(v(x))|\le\delta\}\) for a fixed extension of \(\ell\).
Weak convergence bounds their upper mass by the \(\beta_i\)-mass of this strip.
As \(\delta\) decreases to zero this bound vanishes by (3), since \(\ell\ne0\) on \(W_i\).
The finite collection and remainder estimate therefore give uniformity, even with no coefficient bound.

For degree bound \(D\), rank below \(k\) requires all \(N_k\) minors of order \(k\) to vanish.
Every union in inclusion-exclusion is a product zero set of degree at most \(N_k kD\), including identically zero minors.
Summing the complementary probabilities over \(k\) gives the rank integral.
In the joint diagonal basis the rectangular evaluation splits into the point evaluations, giving normalization by \(n_j\) with no further column factor.

### A single map for every coordinate

The dimension bound grows polynomially in \(L\) for fixed \(d\), so the ratio test from \(b_0=1\) works on every positive part.
A nontrivial combination of basis representatives is nonzero somewhere on \(E_{W_i}\), hence defines a nonzero functional on \(W_i\).
For any fixed previous independent rows, a proper row span is contained in a hyperplane of zero sampling probability by (3).
The rank events are measurable by minors, so successive integration gives full rank almost surely.
This includes \(m=1\).

Both counts divided by \(n_j\) tend to the same positive mass.
Truncating to the smaller count rounded down to a multiple of \(m\) loses \(o(n_j)\) on each side and preserves the normalized weak limits.
The [matching in C950](../../claims/Yin_C_A0950_v1.md#necessity-and-a-matching-observation) works in \(2d\) real dimensions by choosing each grid cut away from atoms of its coordinate marginal.
For fixed mesh the unmatched proportion tends to zero and the ball bounds its cost.
Decreasing the mesh gives mean square distance tending to zero, hence the diagonal pair limit by uniform continuity.

For \(N\) retained pairs in one part, sampling with replacement differs from sampling without replacement by at most \(\binom m2/N\) in event probabilities, by conditioning on distinct indices.
The product limit is supported on diagonal pairs and almost surely has invertible evaluation matrix.
The good event is open by continuity of inversion there and contains these limiting samples almost surely since the ratio is the identity.
This needs no uniform bound on the inverses of the evaluation matrices.
Each block of a random permutation has that same sampling law, so linearity of expectation gives a deterministic grouping with vanishing bad fraction.

On a good block, invertibility at \(y\) makes evaluation injective on the degree \(a\) restriction space.
For every representative \(q\) of degree at most \(a-1\), the common restriction identities give
\[
  S q(y)=q(x),\qquad S Y_l q(y)=S(z_l q)(y)=(z_l q)(x)=X_l S q(y).
\]
Thus the same lower degree space of dimension \(b_{a-1}\) lies in every kernel, and the rank loss is at most \(m-b_{a-1}\le\epsilon m\).
Only finitely many parts are needed at fixed \(\epsilon\).
Their discarded sites, bad groups and all unused parts together leave equally many positions on the two sides, of proportion at most \(\epsilon+o(1)\).
The direct sum with the identity there has relative error at most \(2\epsilon+o(1)\) in rank and distance at most \(\epsilon\) in norm from the matched unitary after both basis changes.
Its singular values lie in \([1-\epsilon,1+\epsilon]\).
Successive tail thresholds for decreasing \(\epsilon\) give (2) and the condition number limit.
With the additional tests the same proof applies to the lifted lists \((z,\bar z)\), which converge weakly by continuity and have the required zero-set tests in \(2d\) variables.
This gives simultaneous control of adjoints without replacing the similarity by its polar unitary.

### Application and source assessment

I checked the compactly supported polynomial criterion and disk approximation in [C954](../../claims/Yin_C_A0954_v1.md#argument) and the two shifts and assembly in [C955](../../claims/Yin_C_A0955_v1.md#argument).
The disk mixtures use common weights for the centers and boundary laws.
At each fixed mixture the rank cost of replacing the cyclic shift by the weighted shift is \(O(\sqrt m)\) per block of size \(m\), and its commutator norm tends to zero.
Fixed polynomial substitution preserves these limits.
The norm quotient gives the disk upper bound at each fixed matrix size.
Increasing finite tests on successive tails allow the prescribed sizes \(n_j\), and changing the outlying normal sites costs only \(o(n_j)\) in rank.
Thus the constructed normal partners \(C_j\) have weak limit \(\mu\) and satisfy the required rank comparison with \(B'_j\).

The closed set bound gives (1) for \(X_j,C_j\) since every nonzero holomorphic polynomial has null zero set and the zero polynomial has full mass.
The identity
\[
   (X_{j,i}-B_{j,i})S_j=(X_{j,i}S_j-S_jC_{j,i})+S_j(C_{j,i}-B'_{j,i})
\]
gives the rank bound.
Simultaneous similarity preserves the joint triangular list with multiplicities and exact commutation.
Since \(S_j^{-1}-U_j^*=S_j^{-1}(U_j-S_j)U_j^*\), boundedness gives norm convergence of each change from the unitary conjugate of \(B'_j\).
Telescoping fixed words transfers the star moments, commutators and rectangular bounds (4).
On \(\widehat K\) the holomorphic norm limits are the maxima on \(K\) by testing between two unit vectors.
No norm convergence of the original \(X_j\) is required.

For [C950's relative inverses](../../claims/Yin_C_A0950_v1.md#what-the-rank-comparisons-preserve), the annihilations \(Y^*(I-YY^\dagger)=0\) and \((I-X^\dagger X)X^*=0\) make the two projection terms factor through the adjoint difference.
Together with the first term this costs at most three times the difference rank per inversion.
Telescoping and finite block sums therefore give the comparison with \(X_j\) for fixed expressions, without asserting convergence of their ranks to the limiting model.

The cited inputs suffice at these uses.
I used [R908](Yin_R_A0908_v1.md#finding), [R912](Yin_R_A0912_v1.md#finding) and [R913](Yin_R_A0913_v1.md#finding) at their unchanged scopes, including the recorded checks of [DK01, Theorem 4.2 (1)](../literature/DK01/readme.md#yin) on balls, [DF12, Theorem 1.1](../literature/DF12/readme.md#yin) on connected open components and AP18, Appendix A.1, for the normal contraction in the quotient.
[Bac26 v3, Theorem 1.1](../literature/Bac26/Yin_U001.md#domain-hypothesis) concerns finitely generated amenable algebras without zero divisors and serves only as a comparison.
I relied on the recorded source inspections without a new audit of the original external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C956 statement](../../claims/Yin_C_A0956_v1.md#statement) | All conclusions under the standing weak convergence and boundedness, including individual uniformity, conjugate tests and the application on a law charging no proper polynomial zero set. |
| [Finding](#finding) | [C956 argument](../../claims/Yin_C_A0956_v1.md#argument) | Whole argument including finite cutoffs, varying coefficients and ranks, simultaneous interpolation, both limits and transfer of the prescribed laws. |
| [Finding](#finding) | [C950](../../claims/Yin_C_A0950_v1.md#decision-reviewed-eigenvalue-limits) | Finite cell matching of bounded lists and rank comparisons for fixed expressions with relative inverses. |
| [Finding](#finding) | [C955](../../claims/Yin_C_A0955_v1.md#statement) | Commuting realization at the prescribed sizes, normal partners, rank, moments, adjoint commutators and bounds (3) and (4). |
| [Finding](#finding) | [C954](../../claims/Yin_C_A0954_v1.md#decision-reviewed-hull-tests) | Order on the compact set, polynomial hull criterion and disk endpoints for the realization. |
| [Finding](#finding) | [Bac26 U001](../literature/Bac26/Yin_U001.md#domain-hypothesis) | Theorem 1.1 as a comparison at the recorded domain hypothesis. |
