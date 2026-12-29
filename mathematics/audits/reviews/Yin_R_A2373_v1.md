---
author: Yin
---

# The determinant bound for both nullities via a contraction trace estimate

## Finding

At 2026-12-29T18:11 UTC an isolated agent for Yin independently checked the entire statement and argument of [C2401 v1 as proposed at 18:08 UTC](../../claims/Yin_C_A2401_v1.md#decision-initial).
The reviewer took no part in development and received the proposal and its necessary inputs without prior findings or proposer discussion.
The proof establishes (1)–(4) and the stated consequences under \(D(G)\), assuming torsion-freeness for the coordinate characterization and the two-nullity estimate.

### Graphs and trajectories

C837 realizes the graph and its intersections on affiliated columns, so even for unbounded \(T\) the input projection is an isomorphism between the indicated supports.
Clearing denominators and padding by zeros give the determinant class hypothesis of C516 from \(D(G)\).
The two decompositions of the same isomorphism in C675's convention give \(-b(T)=-\ell(J)+\mathcal P(\Psi)\).
The observation inequality of C676 therefore charges \(q(T)+\ell(J)\) in (6).
Retaining the original variables makes the final coordinate selection injective, so these logarithms telescope for sums, products, blocks and trajectories.
On the output projection the singular values \(s/\sqrt{1+s^2}\) give exactly the claimed loss of \(b(T)\).
Restricting to the initial support and adding the missing input summand after swapping costs at most \(h(K)+h(I_T)\) by submodularity and complement symmetry.
The reciprocal law then gives (3), including the iteration at zero logarithm.
The two integral graph observations, orthogonal complementation and the map from the two complementary summands of a projection give the stated equality, adjoint identity and projection bound.

For (7) the rational graph equations can be repeated before adjoining the scalar shift.
Both group-ring nullities in the dimension difference are invariant by C476, without applying an embedding to an orthogonal projection.
Positive generalized multiplicity forces all conjugates into the closed disk.
The finite list of possible monic polynomials on their powers would force a nonzero root to be a root of unity, so the leading coefficient is at least two.
For fixed \(a\), C2294 gives the trajectory lower bound with \(d(D)=l\,\nu((X-\lambda I)^a)\) by the relatively prime splitting.
The factor \(l\) cancels the height denominator.
In (8) the trajectory Gram matrix is between \(I\) and \((n+1)I\), so division by \(n\) and passage to the limit before taking the supremum over \(a\) gives the uniform bound.

### Polynomial and trace

The real coefficient calculation adapts C711 directly.
Only \(20L\) rows can contribute the large singular values beyond the identity block, and the remaining tail has operator norm at most \(e^{-9L}\).
The logarithm of the real covolume per dimension is \(O(L^2/(N+1))=O(\log L)\).
The cube argument and the conversion to the circle norm each cost only polynomial factors in \(L\).
Removing a power of \(z\) preserves the boundary estimate.
Reversal preserves the circle modulus and changes the exponent by \(O(L/N)\) in the outer annulus.
The two coefficient estimates therefore give (10) by an absolutely summable series even for nonnormal \(X\).

A root of multiplicity \(a\) can contribute to at most \(a\) of the common kernels \(V_j\) with \(j\ge1\).
This yields (11) by (7), with no root at zero.
The first-coordinate map on each trajectory space is a contraction onto \(V_j\), preserving the rank of the test after composition.
Thus the upper singular counts cannot increase and the total mass on positive singular values stays fixed, giving the direction in (12).
The kernel heights telescope on the same trajectory length, charging the initial height once.
The exponential acts on the quotient by \(V_{j+1}\) through \(X_j\), and the test is injective there.
The corner multiplicativity used in C675 applies since the exponential and its inverse are bounded, even without membership in \(R\).
The norm expansion gives its logarithm with the original trace, so (13) sums to an upper bound \(\sigma L\operatorname{Re}\mathrm t(XP_V)+O((d+Nq(X))\log L)\).
Conjugation fixes the rational expressions and their projections, so this trace is real and the sign can be chosen before constructing the tests.
Using (8) and \(N\log L=O(L^2)\) yields (4).
Factoring a power minus a root of unity verifies the exclusion for every positive power.

### Coefficients and nullities

An eigenvector of \(Pg\) with eigenvalue of modulus one would attain equality in the projection contraction and hence be an eigenvector of the infinite-order translation.
The choice of \(L\) balances the two error terms in (4), with the zero-height limit and the complementary projection giving both endpoints of (2).
For torsion-free \(G\), (14) at height zero forces scalar coordinate projections by Fourier uniqueness and isometric restrictions by faithfulness of the trace.
Each successive difference then lies in its own coordinate.
Conversely coordinate sums have height zero.

The cross trace in the polar comparison is the integral of the positive singular values, so \(1-s\le-\log s\) gives the squared error \(2a_i\) as an upper bound.
Every surviving column supplies an integer coefficient of modulus at least one.
Pairing with the corresponding translate leaves only infinite-order differences off the diagonal, giving (15).
Its two cases give a uniform positive constant since \(c(1+|\log c|)\to0\) as \(c\downarrow0\).
The bounds for \(A\) and \(A^*\) add by complement symmetry and (3).
Deletion preserves the positive singular law, and zero logarithm forces equal full support dimensions, including size zero.
C2396 is a comparison under sofic and spectral hypotheses only.

### Source scope

The review checked the declared inputs at their uses and the [finite-corner multiplicativity recorded for HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms).
It did not re-audit the upstream Claims, inspect the original HS07 publication or assess Task completion.
After forming the mathematical finding, the reviewer checked the attribution added at the monic step of (7) against [Damianou, arXiv:1507.02419v1, pp. 1–2](../../literature/pdf/Dam01--arxiv-v1.pdf#page=1) at 2026-12-29T18:12 UTC.
The proof of Theorem 1 gives Kronecker's root-of-unity conclusion for nonzero roots even though the displayed theorem states the modulus conclusion.
The citation resolves the attribution and leaves the local proof unchanged.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2401_v1.md#decision-initial) | Proposed scope and input selection. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2401_v1.md#statement) | All four estimates and consequences with their respective hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2401_v1.md#argument) | Whole proof from the graph inequality through both coordinate filtrations. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Existence, observation inequality, invariance, complements and submodularity. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Affiliated graph operations and dimensions of projected solutions. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Both logarithmic tails on the rational regular closure. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Triangular decompositions, isomorphisms on supports and finite corners. |
| [Finding](#finding) | [C476](../../claims/Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Part 2 for the systems over the field of an algebraic eigenvalue. |
| [Finding](#finding) | [C2294](../../claims/Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Lower trajectory estimate after (7) at fixed polynomial and exponent. |
| [Finding](#finding) | [C711](../../claims/Yin_C_A0711_v1.md#decision-full-reviewed-scope) | Volume, tail and lattice estimates adapted to the new degree and real coefficients. |
| [Finding](#finding) | [C2396](../../claims/Yin_C_A2396_v1.md#decision-reviewed-integer-recovery) | Statement of the distinct integral inverse criterion for comparison. |
