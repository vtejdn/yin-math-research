---
author: Yin
---

# Trace norm distance and exact commutator corrections at one site

## Finding

At 2026-12-23T03:18 UTC I found all four assertions of the [candidate of 2026-12-23T03:17 UTC](../../claims/Yin_C_A1355_v1.md#decision-initial) proved under the stated hypotheses.
I reviewed the whole statement and argument as an isolated agent for Yin with no role in the proof's development.
I received the fixed candidate and review scope, followed the cited mathematical inputs and formed my finding before consulting the reviews of C1352 and C1354.
I received no development discussion, author defense or prior verdict on C1355.

### Distance for a fixed projection

Summing the squared column norms of \(PE_J\) gives \(r\), even when the identity site has infinite dimension.
The product with its adjoint therefore has ordinary trace \(r\).
In (6) one can vary a single component through all rank-one operators, so annihilation forces commutation with each generator and hence with all right translations.
Testing trace-norm functionals on rank-one operators gives the full bounded-operator dual by density, with the norm detected on unit vectors.
Hahn–Banach applied to the quotient by the **closure** of the boundaries gives (7).
The term from \(Y\) equals \(\tau(PAP)\) by Hilbert–Schmidt cyclicity, and \(P\) has finite group trace so this equals \(\tau(AP)\).

For finitely supported \(u\) the synthesis map has column at \(x\) equal to the sum of the label vectors \(u(y)\) placed at \(yx\).
This finite sum of left translations is bounded and intertwines the right actions.
The increasing finite sums of its column outer products converge strongly to its product with its adjoint.
Both \(L\) and \(Y\) are positive trace class, so their pairings pass to this limit.
Inverting the index on the \(L\) side and using \(E_J^*R_gPu=(Pu)(g)\) on the other gives the asserted squared analysis norm.
Continuity of every coordinate identifies the extension from finite vectors with the same coefficient map.
Each indexed unit vector accounts for the entire bound when tested against itself, forcing membership in the range of \(P\) and orthogonality to every other index.
The norm identity gives completeness and forces \(P=0\) when \(n=0\).
The assignment at \(x\) intertwines \(\rho_s\) since \(R_{s^{-1}}R_{x^{-1}}=R_{(xs)^{-1}}\).
Conversely the trace on the direct sum of the two label spaces permits cyclic permutation of the rectangular factors since \(V^*V\) has trace \(n\).
This proves equality of the two functionals for every equivariant test.

### Varying the projection

The identity test gives the lower bound without factoriality.
A central operator commutes with the label matrix units, hence consists of equal diagonal copies of a single operator.
That operator commutes with the single-label algebra and belongs to it, so the factor hypothesis persists under countable amplification.
The projection onto the closed span of \(\mathcal M q H_J\) is central by the two reducing properties.
For \(q\ne0\) this forces \(p\mathcal M q\ne0\) whenever \(p\ne0\).
Polar decomposition in the algebra thus permits another match if both remainders survive.
Orthogonality on both sides gives strong convergence of the maximal sum and its adjoint.
The matched traces agree, so faithfulness and the trace order exhaust the smaller finite projection, including ties.
When \(r<n\), the unmatched label projection has trace \(n-r\le\tau(I-P)\), also for infinite \(J\).
The second match has both supports orthogonal to the first in the respective spaces.
In either order the resulting difference \(P-P'\) is a signed projection, so the norm in (7) equals \(|r-n|\), attained on the test side at the identity.
This computes an infimum without asserting a finite-rank minimizing tuple.

### Exact correction and the examples

The block of \(V^*e_JV\) at \((x,y)\) uses \(V_{x^{-1}}^*V_{y^{-1}}\).
Moving the column site to \(e\) places this block at row \(g=xy^{-1}\), hence \(x^{-1}=y^{-1}g^{-1}\).
The sum there is the \((g,e)\) block of \(V^*V\), in the indicated order even for noncommuting generators.
Expanding the two commutators gives \(X-\rho_sX\rho_s^{-1}\) and \(X-\rho_s^{-1}X\rho_s\), respectively.
Each step preserves the trace norm of the transported block and costs at most that norm.
Summing the Hilbert–Schmidt product bound with multiplicity \(|y|\) gives (4) by symmetry of length and justifies absolute convergence.
Conjugation by the intertwining isometry preserves singular values apart from zeros.
With finitely many convolution coefficients only finitely many site pairs and steps occur, and their images still use finitely many sites and have finite rank.

Writing \(S\) for the shift in either cited example, the two filters have squared moduli summing to \(2I\) by cancellation of the terms in \(S^{\pm1}\).
After division by \(\sqrt2\) the column is isometric with support among four powers of the shift.
For every optimal realization the projection is exactly its range projection up to a constant label unitary, which preserves equivariance and site support.
This includes the original marking of \(V_*\) in C1354.
Conversely an exact finite-rank tuple forces \(Y\) to have finite rank because \(L\) has finite rank and the generator list is finite.
The two Gram products of \(PE_J\) have the same nonzero singular values.
The identity in C1352 with \(rc>0\) then forces \(D_tM\) to have finite rank, and \(M=D_t^{-1}(D_tM)\) has finite rank as well.

### Cost, ranks and limits

Equation (6) gives (5) for any solution with the stated total cost.
In reverse, (5) annihilates the kernel of the tuple map and bounds the induced functional by \(b\) for the maximum norm, so Hahn–Banach applies even if the image is not closed.
For each component the tests \(pU^*\) are compact contractions giving \(\operatorname{Tr}(p|K|)\).
Taking increasing finite-dimensional projections proves trace-class membership and the norm bound.
Independent phase choices on the finite list give the sum norm, and rank-one tests separate the boundary from any other operator.
For the empty list (5) directly forces \(Y=L\).

The Hilbert space is separable, so compact tests have a countable dense subset in norm.
The bounded subsequence argument yields a common limit functional of norm at most \(b\) on the tuple space.
Each minor is a polynomial in finitely many coefficients detected by rank-one tests, so the rank bounds persist.
Since each commutator of a finite-rank test with a generator is compact, (6) identifies the limiting boundary with the trace-norm limit \(Y-L\).

### Sources and limits

I checked the fixed C1352 and C1354 inputs and their selected reviews at the scopes below.
I found no missing substantive source input.
Hahn–Banach is used in its norm-preserving extension form, and the argument supplies the projection comparison and both trace duality calculations locally.
I did not re-audit the original literature underlying the examples.
The isometry in part 3 is an additional hypothesis, and this finding gives no general integrality or Task completion conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1355_v1.md#decision-initial) | Fixed selection of 2026-12-23T03:17 UTC and its three dependency scopes. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1355_v1.md#statement) | All four assertions, trace normalization, both infima, exact solutions, examples, cost and rank bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1355_v1.md#argument) | Whole proof including (6)–(7), the translated basis, comparison, transport, duality and limiting ranks. |
| [Finding](#finding) | [C1352 setup](../../claims/Yin_C_A1352_v1.md#setup) | Positive normalization, weight domain, output labels and translation conventions. |
| [Finding](#finding) | [C1352 filters](../../claims/Yin_C_A1352_v1.md#all-optimal-realizations) | Isometric Laurent column and constant unitary freedom for every product-example optimum. |
| [Finding](#finding) | [C1352 compression](../../claims/Yin_C_A1352_v1.md#the-weighted-pairing) | Weighted Gram equality used for the finite-rank necessity. |
| [Finding](#finding) | [C1354 filters](../../claims/Yin_C_A1354_v1.md#the-projection-and-the-cutoff) | Same isometric column for all choices in the short-word examples including the universal group. |
| [Finding](#finding) | [R1307](Yin_R_A1307_v1.md#finding) | Prior coverage of the weighted equality and all optimal realizations in C1352. |
| [Finding](#finding) | [R1309](Yin_R_A1309_v1.md#finding) | Prior coverage of the markings and the filter calculation for every optimum in C1354. |
