---
author: Yin
---

# Independent review of the product tests for torsion-free determinant bounds

## Finding

At 2026-12-22T23:05 UTC I found that the [argument of C1325 v1](../../claims/Yin_C_A1325_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1325_v1.md#statement) under the [initial decision](../../claims/Yin_C_A1325_v1.md#decision-initial) of 2026-12-22T23:01 UTC.
I was the isolated reviewing agent for Yin and took no part in development or repair.
For this initial review I received the fixed proposal, its required mathematical inputs, the applicable rules and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope.
I checked the proposal without proposer dialogue, author defenses or prior findings on C1325.
After forming my findings I also checked the clarified same-ring inequality and the added JZ19 comparison in the paragraph following the bordered realization.
The earlier findings cited below apply only to the corresponding unchanged dependencies.

### The cone and the strength of the test

Taking sufficiently many copies of the unit in the nonvanishing hypothesis excludes every positive characteristic.
In (6) one first clears the denominators of the ratio and of all the nonnegative cone coefficients.
The remaining discrepancy has torsion class in the abelianization.
Multiplying all exponents by its order leaves the ratio unchanged and permits lifting with a product of commutators on the right, with no bound on its length.
The involution acts on the abelianization, so changing a representative preserves the symmetric class and hence the supremum.

Write \(e=e_2\).
The identity \(2=1+1^*1\) gives \(e\in C\).
The group embedding makes \(1-g\) invertible, and the Gram comparison in C1324 bounds both \(w\) and \(c\) above by multiples of \(e\).
Thus the lower set for \(-z\) is nonempty even though (2) permits an empty set for general \(x\).
Finiteness from above for this test excludes \(-e\in C\).
Consequently the comparisons on the line through \(e\) give its usual rational order.
Every rational lower bound on \(z\) is at most \(\alpha\), and every upper bound is at least \(\alpha\).
These are precisely the two sign cases for positivity on the span, including consistency if \(z\) is a multiple of \(e\).

For \(w\le K e\) the lower bound \(z-K e\le c\) already lies in the span.
At every extension the two bound sets are nonempty and their values are ordered across the sets, so their intervening real interval is nonempty and finite at both ends.
Every vector of \(V_b\) has such bounds from the original line.
The union at a limit preserves positivity since each tested vector occurs at some stage.
The domain is invariant under the involution and the latter fixes the two Gram classes, so averaging and scaling give exactly (7).
This uses a functional for each full matrix and requires no positive extension to all of \(V\).

### Ranks and the logarithmic formula

I checked [C1324](../../claims/Yin_C_A1324_v1.md#argument) with [R1277](Yin_R_A1277_v1.md#finding).
Its rational regularizations belong to \(V_b\), and finiteness at \(c\) eliminates the trivial character by its \(\log t\) term.
The identity test therefore supplies the regular rank upper bound simultaneously for all rectangles.
For each full \(A\), the additional value at \(w\) excludes a kernel and a divergent negative logarithm.
Since \(\chi(c)\le0\), (7) gives precisely the sign and factor two of (4).

Pivoting adds one to the rank of the Schur complement and adjoining its pivot row and column lifts an invertible minor.
The resulting minor has full regular rank.
Left compression decreases the high singular counts by the low subspace comparison in C448, and taking adjoints gives right compression with the same positive law by polar decomposition.
Thus the whole matrix has rank at least that of the minor, giving equality and faithfulness.
The positive masses now agree, so integrating \(\log\max(t,\epsilon)\) on the positive half-line preserves the comparison, including its constant part.
Decreasing \(\epsilon\) gives the claimed inequality by monotone convergence after subtraction from a common upper bound.
Rank zero contributes zero.

At \(p=I\) in C399 v4 (8) both nullities are integral for the initial ring \(\mathbb Q\Gamma\), as checked for arbitrary unital star subrings in [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations).
Each nonzero scalar has positive support traces at most one, hence both equal one.
Its relative inverse is an inverse.
The division closure lies in this regular closure and is then itself a star division ring, giving equality by minimality.
Elimination on affiliated modules preserves dimension via the two supports of each isomorphism.

In the product realization the off-diagonal inverse block is \(T^{-1}d b'(T')^{-1}\).
The bordered pivot has Schur complement \(-bT^{-1}d\), so its rank detects each inversion gate and also equality by testing differences.
This works successively in both rings, including adjoints, and gives the asserted identification over the group ring.
For \(x^{-1}=bT^{-1}d\) with border \(M\), both \(T,M\) are full.
The sign of the Schur complement cancels in the Gram class, giving
\[
 [x^*x]=[T^*T]+c+[x_M^*x_M].
\]
Thus every rational lower bound \(q e\) on the left gives \((q-s)e\le[x_M^*x_M]\) for the stated upper bound \(s e\) on the first two terms.
This verifies the reduced tests within the same \(D\).

By C516 (1) the actual units and inverses have integrable positive logarithms.
The reciprocal law and HS07 give a finite additive logarithm on products, also for invertible matrices after multiplying the normalized logarithm by the size.
The positive factors in (3) have spectrum in \([1,\infty)\).
A shear is conjugate to its inverse, and permutation matrices are unitary, so only diagonal entries contribute.
Infinite order gives the Haar law and the [circle formula](../literature/Luc22/Yin_U001.md#the-determinant-excludes-the-kernel) gives \(m(1-g)=0\).
For this logarithm \(m(x_A^*)+m(x_A)=-2\mathcal P_\Gamma(A)\), proving equality in the generated ring by (8).
For arbitrary \(m\), commutators vanish and positive factors contribute nonnegatively, which suffices for (8) without adjoint invariance.
The implication from condition 1 to 3 uses the actual closure and makes no assertion extending \(m\) to a prescribed larger ring.

### The two global quantifiers

I used the conditional matrix of C1114 with [R1068](Yin_R_A1068_v1.md#finding).
Failure of complex rank integrality supplies an injective positive integral matrix on a torsion-free group whose lower tail dominates \(a t^{-1+10^{-10}}\) at \(e^{-t}\).
Integration diverges, contradicting global individual finiteness.
The converse uses only the countable cyclic HNN steps of C562.
Both cyclic edge maps are injective, and each finite cyclic subgroup of the extension fixes a vertex of the tree, hence is trivial.
Every pair occurs in some round and countable unions preserve the inclusions and torsion-freeness.
The trivial support group can start inside the infinite cyclic group.
Right cosets preserve the regular law, also for a matrix originally on an uncountable group.

A uniform bound for each template implies individual finiteness, so the actual closure of \(\Gamma_*\) is available.
The graph equations of C516 and [R459](Yin_R_A0459_v1.md#finding) use one finite system for each fixed expression, including the relative inverse equations and denominator clearing.
On the prescribed domain all inverses agree with the actual ones.
Padding by zeros preserves the logarithmic parts, and the coefficient bound controls the positive part of the integral system.
Its lower bound therefore controls the negative part, bounding \(m(x)\) above.
Testing the adjoint expression separately gives (5) by (8) even for a general homomorphism meeting the uniform test.

Conversely every nonzero generated element is a defined evaluation.
There are finitely many minors and pivot orders for a fixed template.
Each successful choice yields a fixed expression, with \(g\) allowed as one extra input, so (4) and compression give one lower bound on all evaluations in \(\Gamma_*\), including rank zero.
For an arbitrary marking, each finite path of C1322 uses finitely many word tests, including nonidentity restrictions and all coefficient coincidences.
The positive-root closure in C413 is enumerable and killed by the original marking, preserving all required inequalities in the quotient.
By [R355](Yin_R_A0355_v1.md#conjugacy-orbit) the universal group contains this recursively presented torsion-free quotient for every finite number of generators.
Apply C1322 (2), checked with [R1275](Yin_R_A1275_v1.md#finding), on the finitely generated image subgroup, using coset invariance for the bound from \(\Gamma_*\).
For \(n\) inputs and formal coefficient sum \(M\), a path ending with energy \(E\) gives \(\exp(2\mathcal P)\le E(1+M^2)^{n-1}\).
Hence no column infimum can approach zero and their finite product is uniformly positive.
At bounded integral coefficient sum and fixed size there are finitely many coefficient patterns after assigning fresh labels to occupied terms.
The equivalence gives no computable rate.

### Source coverage and limits

The recorded source checks suffice for these uses.
I checked the Dieudonné conventions via [C517](../../claims/Yin_C_A0517_v1.md#constant-matrices-and-row-operations), the [spectral calculus](../literature/AP18/readme.md#central-spectral-variables), [regularity and relative inverses](../literature/JZ19/Yin_U001.md#regular-closure-definitions), and the HS07 unit on Lemmas 2.3–2.4 and Propositions 2.5–2.6.
The identification by equal ranks is also the division-ring case of [Jaikin-Zapirain, Theorem 6.3, pp. 492–493](../literature/JZ19/Yin_U001.md#epic-rank-linearization), since the two generated rings are epic star-regular envelopes with faithful rank.
The proposal gives the bordered argument directly.
For the group inputs I used the recorded checks of DW13 v3 on normal forms and the tree action, and Chiodo v4, Theorem 3.9 on p. 6, at the scopes in C377 v5 and C413.
I did not re-audit the original external proofs or the entire earlier constructions behind the cited findings.
I found no unresolved input at these uses.
The equivalences leave existence of the required embeddings open and give no Task completion verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1325_v1.md#statement) | All of (1)–(5), reduced and uniform tests, rank and ring conclusions and equality in the generated ring. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1325_v1.md#argument) | Whole argument through (6)–(8), separation, both rank bounds, logarithms, global equivalences and every declared dependency at its use. |
| [Finding](#finding) | [C1324 classes](../../claims/Yin_C_A1324_v1.md#scalar-classes) | Rationalized classes, involution, cone and bounded domain. |
| [Finding](#finding) | [C1324 comparison](../../claims/Yin_C_A1324_v1.md#the-values-on-the-group) | Equations (3)–(7) for the identity and separate full matrices. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Equation (8) at identity and affiliated dimensions. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold) | Threshold comparison for coordinate compressions. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Equation (1), positive logarithms and fixed rational instructions. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring and product formula on affiliated logarithmic units and matrix trace conversion. |
| [Finding](#finding) | [C587](../../claims/Yin_C_A0587_v1.md#interpolation-with-one-infinite-cyclic-coordinate-at-every-site) | Infinite cyclic circle integral. |
| [Finding](#finding) | [C1114](../../claims/Yin_C_A1114_v1.md#statement) | Conditional torsion-free matrix and divergence of its logarithm. |
| [Finding](#finding) | [C562](../../claims/Yin_C_A0562_v1.md#adding-conjugators-in-the-sofic-case) | Countable iteration of cyclic conjugators alone. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | HNN inclusion and action without inversions. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup invariance of spectral laws. |
| [Finding](#finding) | [C1322](../../claims/Yin_C_A1322_v1.md#energy-and-accumulated-cost) | Finite legal paths and the product in (2). |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Recursive torsion-free quotient, finite patterns and the universal group. |
