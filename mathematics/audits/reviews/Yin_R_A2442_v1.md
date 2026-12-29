---
author: Yin
---

# Independent review of the repeated phase in widths one to three

## Finding

At 2026-12-29T22:29 UTC an isolated agent for Yin independently checked the full statement and argument of [C2470 v1, initial decision](../../claims/Yin_C_A2470_v1.md#decision-initial).
The reviewer had no part in proof development and received the proposal and its necessary inputs without development discussion, author defenses or prior review findings.
After forming the initial findings the reviewer reread the proposal with the quantifier after (3) made explicit.
The maximum ranges jointly over extensions and scalars, with attainment in the wreath product.
The argument establishes the stated conclusions.

### Intersection and attainment

The bounded transforms and projections have countable Fourier support.
Including a proposed finite subgroup when checking a lower bound preserves countability, and right coset decomposition preserves the supports and traces in both group inclusions.
Right invariance of \(D,E\) makes their coset extensions independent of representatives.
The local dimension is constant almost surely by the minors test, and averaging the \(h\) diagonal blocks gives \(\rho_H/h\).
On \(\bar D\cap Z\bar E\), projecting to the complements of the required subspaces inside \(\bar D\) and \(Z\bar E\) costs at most the sum of the two codimensions.
This proves the lower bound in every width.
The addition map gives the identity for \(j\), so the zero and full choices respectively attain equality if \(i=0\) or \(j=0\).

For \(ij>0\) the two stacked operators have bounded convolution coefficients and the single rational lamp \(u^*\), with repetitions allowed in C1376 (4).
All finite observation dimensions are thus deterministic simultaneously after the countable reduction.
Changing only \(z_x\) makes the difference of the two vanishing inner products a nonzero scalar times the local inner product for distinct phases.
For almost every exterior the rational observation projection of \(J_x\) is continuous at almost every original phase, so the orthogonality persists there.
Both local dimensions are positive by the diagonal traces, forcing one to be one for \(d\le3\).

On the \(I\) side, equality of the adjoint observation lines is detected by the two-site rank.
Right invariance gives the classes \(Hx\), and compression to any nonempty finite subset \(F\) of a class has rank one and norm at most one, giving \(|F|i\le1\).
An exterior site adds a second independent observation, so each value on the class lifts with zero there.
Resampling that site preserves these lifts, and finite dependence removes the exterior phases.
The resulting expected projections commute with right translations by \(H\).
This handles stabilizers directly where C1379 used torsion-freeness.

Intersecting the conull set of replacements with its negative permits both signs in (7).
The first entries agree and the second entries have opposite signs, so the pairs span \(D\oplus E\).
For almost every original field, Fubini gives these lifts for almost every replacement on each class while retaining the containments on all classes.
They lie in the fixed domain of (8) and their original discrepancies vanish off that class.
Consequently their linear combinations realize the entire local sum, and matching local pairs recover exactly the observation line.
Density over the classes gives the claimed closed image without requiring uniform bounds on lifts.
The normalized graph identifies the kernel with \(I\), giving equality by rank-nullity.
For a line on the \(J\) side the complement identities change the objective by \(\dim_G V+\dim_G W-d=i-j\) and give \(h\le1/j\).
Either bound implies the stated bound on \(h\).

### Ranks and eigenvalues

For trivial \(H\) the cost saved by using \(D\cap E\) twice covers both dimension losses.
Relative inverses on supports give \(r(RuC)=r(C)-i\) for the stated kernel and image, and projection choices recover the converse.
Splitting by \(P_D\) bounds every scalar substitution since the scalar commutes with the coordinate projections.
In width two the line \((1,\lambda)\) has complementary row proportional to \((-\lambda,1)\), giving exactly the two shifted ranks.
The endpoint costs are one and the vertical cost is two.
Disjoint eigenspaces for distinct eigenvalues exclude two positive excesses, and the indicated kernel inclusion attains the excess.
For the five-cycle the two double eigenvalues have mass \(2/5\) each, while the skew matrix has a nonzero four-site path minor almost surely and hence normalized nullity \(1/5\).

### Logarithmic estimates

Since \(\tau(1-p)\ge\tau q\), C2449 (4) gives injectivity on \(q\) and logarithm at least \(-\log 2\) for the compression.
Contractivity gives the upper bound zero.
The triangular factorization uses a bounded shear whose inverse is unitarily conjugate to it, so its logarithm vanishes by additivity.
The diagonal and shear have finite logarithmic tails on their supports.
Hence \(L_+(L)+L_-(L)=2L_+(L)-\mathcal P(L)\le2\log 2\) by the norm and rank bounds.
Adjoints, unitary factors and lamp inversion preserve the needed bounds.

The right factor maps onto \(q_X\oplus q_Y\) on affiliated columns, with kernel \(u^*\ker X\cap\ker Y\).
The left factor has source \(p_X\oplus p_Y\), so both compositions preserve rank \(a\), including the endpoints zero and one.
C2452 (6) requires finite tails only for the multiplying factor.
The two differences therefore add on the same rank interval with signed integral in \([-2\log 2,0]\) and absolute integral at most \(4\log 2\), even if both tails of the middle logarithm diverge.
Taking negative parts gives the uniform bound in either direction by direct sum additivity, and finite positive parts give (6) including the value \(-\infty\).
The integral specialization uses only the shifted coefficients, their direct sum and the original difference in the comparisons.

### Sources and limits

The cited inputs cover the uses below, with no unresolved source dependency identified.
The review checked their applicability and the adaptations in C2470, taking the established input results at their indicated scopes.
It did not independently audit their complete proofs, repeat the underlying literature inspections or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2470_v1.md#statement) | All hypotheses and conclusions (1)–(6), the maximum over extensions, the torsion example and uniform finiteness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2470_v1.md#argument) | Whole proof including the finite subgroup construction, both orientations, scalar substitution and logarithmic estimates. |
| [Finding](#finding) | [C764](../../claims/Yin_C_A0764_v1.md#linear-relations-with-cyclic-functions) | Affiliated operations, relative inverses and subgroup inclusion with the original trace. |
| [Finding](#finding) | [C1376](../../claims/Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Fourier field, covariance, trace and finite observation projections in (4). |
| [Finding](#finding) | [C1379](../../claims/Yin_C_A1379_v1.md#decision-reviewed-lamp-parts) | Partition and resampling mechanism adapted to nontrivial finite stabilizers. |
| [Finding](#finding) | [C2449](../../claims/Yin_C_A2449_v1.md#decision-reviewed-random-rows) | Scalar projection rank and logarithm in (4) for arbitrary groups. |
| [Finding](#finding) | [C2452](../../claims/Yin_C_A2452_v1.md#decision-reviewed-scalar-pivots) | Composition estimate (6) on matching supports in both orders. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Orthogonal corner decomposition and shear calculation with the original trace. |
