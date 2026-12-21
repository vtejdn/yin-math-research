---
author: Yin
---
# Places of division rings and a graph test for the free group division ring

## Finding

At 2026-12-21T17:13 UTC I found that each argument establishes its whole statement.
I inspected [C1121 v1](../../claims/Yin_C_A1121_v1.md#statement) at Git blob `a579ca570f0ff3843444df937ef163ad3a3a98dd` and [C1122 v1](../../claims/Yin_C_A1122_v1.md#statement) at `98ae134656d7c852944ff6cca29e18ee5e0aa155`.
I worked for Yin in a separate agent context and took no part in developing or repairing the arguments.
I received the fixed candidates, human objective, review scope and applicable rules without proposer discussion or defenses.
I formed my initial findings from the statements, arguments and mathematical inputs before consulting assessment decisions and earlier reviews.
The test in C1122 applies to the specified extension of the free group algebra.
I make no Task completion judgment.

### Recovering a place from a graph law

The generator test in C1111 applies first to every finite set of elements with zero vertical dimension and then to the entire resulting subalgebra.
This proves the assertion about the finite part even for the quotient of sequences in C1122.
In a division ring, a scalar graph of vertical dimension one exhausts the vertical axis by faithfulness.
Exchanging coordinates makes the inverse horizontal.
Thus under the endpoint hypothesis every nonzero element outside the finite part has inverse in it, and every nonzero nonunit inside has value zero.
A unit has invertible value, so the kernel consists exactly of the nonunits, including zero.
Conversely a one-sided inverse inside a subring of a division ring is two-sided.
This gives absorption of nonunits by both left and right multiplication.
Totality permits factoring a sum of two nonzero nonunits on the left by one of them, proving additive closure.
The involution preserves units and hence the ideal.

For column normalization the comparison uses \(b a^{-1}\), which is transitive by multiplication in this order.
The remaining rectangle after pivoting has full column rank because the other columns vanish in the pivot row.
The final clearing of the first column uses right coefficients in \(O\) and leaves its pivot unchanged.
The identity rows of the two choices recover both transition matrices over \(O\), so reduction preserves their common column image.
The reduced column map is split injective on affiliated columns, and projecting its image to either block gives the rank of that block by elimination over the residue division ring.
Rank subtraction gives both dimensions in (2), including empty blocks.
The orthogonality identity survives multiplication by the two changes of basis and reduction since \(K\) has scalar entries.
Taking range supports therefore gives the required identity for the projections.

Permuting the identity rows to the top gives a graph over \(O\).
The scalar map rule in both directions fixes the whole projection after this permutation, so all joint moments are determined.
Conversely any lifts of a finite list of residue matrices recover their joint graph moments.
These two operations are continuous and affine for fixed \(O\).
Prescribing the endpoint masses at all scalars defines a face by affinity and the bounds zero and one.
This argument needs no conjugation invariance of \(O\).

### Perturbation and the fractional dimension

The perturbing unitaries have diffuse laws because each level of the exponential of the scaled cosine has Haar measure zero.
They lie in separate free factors, so the scalar incidences in C1008 have zero conditional atoms.
Its greatest rank agrees with the Haar rank on the whole coproduct.
The substitution \(x_j\mapsto u_jx_j\) has inverse \(x_j\mapsto u_j^*x_j\) with the coefficients fixed, so pullback preserves this greatest rank.
Restriction to the group letters gives the integral rank from C977.
In the Schur system of C347 v3, the auxiliary pivot is invertible at each actual inverse gate.
Invertible block shears give the output rank as the whole rank less the pivot size, including for rectangular affiliated outputs.
Thus integrality and agreement of all zero tests persist at each finite stage of division generation.
The group restrictions of the resulting ordinary laws converge by norm convergence of each polynomial matrix and its bounded graph resolvent.
Compactness of the moment space supplies a joint extension.

On a unitary graph the equality of input and output lengths rules out a vertical vector.
Consequently the finite list of relations defining the example can be tested by continuous nonnegative affine moments using the lower left graph entries.
Conjugation changes the sign of each nonscalar reduced word among \(u,w,uw\), fixing the tracial law.
The two spectral projections of \(u\) are exchanged by \(w\), so coordinate exchange gives vertical dimension \(1/2\) at \((u-1)^{-1}\) in \(D_F\).
The minimal compact face argument gives an extreme point of the full spectrum because a real or imaginary moment separates any two distinct laws.
For a barycenter in this fiber all the finitely many nonnegative tests vanish simultaneously almost surely.
The fractional dimension then excludes concentration on the classified laws even though ordinary laws approximate a member of the fiber.

### Coefficients and the sequence of graph observations

For each finite coefficient list the tail in C1119 is free from the list even after adjoining \(w\).
The comparison with \(h\) uses only lists omitting \(w\), as required for freeness of \(h\).
The Cayley transforms are diffuse and their inverse formulas have full denominators.
C1008 with scalar incidence gives equality of ranks over the full affiliated coefficient algebra and hence over the group algebra of the finitely many listed letters.
C977 gives greatestness at the semicircular evaluation over this smaller algebra and integrality from its free Haar coefficients.
The invertible affine substitution fixes that algebra and permutes competitors.
This verifies the rank equality giving \(\iota\) and the separate integrality needed for the common division ring.

The shift and its inverse preserve both coefficient division rings over \(J\).
The characters rotating \(u\) fix these coefficients.
For a positive degree polynomial the first companion coordinate recovers the kernel vector, and finite interpolation makes the eigenspaces for distinct phases independent.
Their summed dimensions cannot exceed the degree, excluding positive nullity at every phase.
For degree zero the coefficient is already a unit.
The right multiples by polynomials of degrees zero through \(n\) have dimension \(n+1\) for each nonzero multiplier in a common space of dimension \(n+O(1)\).
This justifies common right denominators and the claimed inclusions in one division ring of affiliated operators.
For C158 v2 the amalgam has one omitted edge with division closure \(\mathbb C(u)\).
The exponent action on \(\mathbb Z\) restricts to free translations on that edge and its intervals satisfy the required Følner condition for each finite list.
Thus \(R_K\cap L^0(\mathcal N(G))=R_G\), giving (3) since both division closures are division rings.

In the sequence quotient a change of rank \(\eta\) leaves a common subgraph of codimension at most \(\eta\) in each graph.
The projection difference therefore has rank at most \(2\eta\).
For a vanishing relation with scalar matrix \(C\), the product of projections with \(C\) inserted has vanishing rank and norm at most \(\|C\|\).
This yields the identities on the entire quotient along a further joint moment subnet without changing any prescribed cluster law on \(E\).
On all rows except the last, \(2^{-j}2^{j+1}=2\) gives the covariance of \(s\) and the conjugation of the next \(w\)-entry gives the present one.
The exceptional row has rank at most \(1/N\).
In the averaged trace the squared \(L^2\)-norm of the representative of \(s\) is at most \(4/(3N)\).
The same bound holds for \(s\phi(x)-\operatorname{Re}W\) since \(\|x\|\le1\).
Nonzero shift exponents eventually give zero diagonal, while exponent zero gives the trace of the free family of \(J\) in each row after commuting the shift past \(W\) in the quotient.
Uniform bounds justify polynomial approximation of the graph resolvents on this list.
Thus the indicated images generate the tracial copy of \(\mathcal N(K)\) in every cluster law.

### Valuation and separation

The value \(h\) of \(sx\) is an affiliated unit, so exchange of graph coordinates puts its inverse in the finite part.
Conjugation by \(sx\) agrees with conjugation by \(x\) on the coefficient generators in \(D^0\).
The injectivity of \(\iota\) ensures that each successive nonzero denominator has invertible value.
In (4) only the last power survives, proving independence of Laurent powers of \(x\) over \(D^0\).
The polynomial is now nonzero in \(E\), so its image and the power of \(s\) multiplying it are both units in the quotient.
Its value is invertible too.
Common right multiples apply again, and \(h\) normalizes \(L_0\), giving the asserted right factor \(h^{d(a)}\) for fractions.

In (5) moving \(s^d\) left through \(u^i\) gives \(2^{-id}\) for either sign of each exponent.
The surviving coefficients lie in \(D_J\), so independence of the powers of \(u\) prevents cancellation.
Commutation of \(u\) with \(h\) in the limit puts the common power of \(h\) on the right.
In (6) the inverse factor is \(s^{-e}\delta^{e-d}(Q^{-1})\), and \(s^{d-e}\delta^{e-d}(Q^{-1})=Q^{-1}s^{d-e}\).
The twist rescales each coefficient by a nonzero scalar, preserving its degree.
These identities check the order of factors in both the fraction and product formulas.

No negative power of \(s\) can be finite since multiplying by the opposite power would give \(1\) with value zero.
Thus the normalizing exponent is unique, and the finite exponents form the indicated upper interval.
The interval gives the sum inequality, the product formula gives additivity, and the adjoint introduces only the degree-preserving twist.
The value \(\nu(x)=-1\) gives the full integer value group.
At degree zero the common right powers of \(h\) cancel in the ratio.
The residue contains the displayed generators of \(L\) and fixes \(D_G\) through all inversions.
At negative degree the value is zero and at positive degree the inverse has value zero.
C1121 now applies to \(E\), determining every joint matrix graph law independently of the subnet.
Compactness and uniqueness of the cluster point imply convergence of the entire sequence.

For \(y\notin D_G\), (3) excludes equality with any finite residue \(b\in L\).
The common division ring makes \(y-b\) an affiliated unit, forcing zero intersection of the graphs.
The same intersection conclusion holds for the vertical axis by the definition of an ordinary graph.
The trace formula for meet and join gives full join, hence zero kernel of the difference and summed rank two.
For \(y\in D_G\) the two projections agree by fixed reduction.
The linear tests make the difference orthogonal to \(P_y\) by entrywise Fourier density in \(L^2(\mathcal N(G))\).
Both projections have squared \(L^2\)-norm one, forcing equality.
Finally C131 detects \(R_G=D_G\) with the same existential fraction pair and finite-rank witnesses as in equation (1) of A0003, including for unbounded \(y\).

### Evidence and source scope

I checked the cited arguments and their uses against [R1067](Yin_R_A1067_v1.md#finding), [R966](Yin_R_A0966_v1.md#finding), [R935](Yin_R_A0935_v1.md#finding), [R239](Yin_R_A0239_v1.md#bounded-outputs-through-arbitrary-actual-inverses), [R1073](Yin_R_A1073_v1.md#finding) and [R172 v2](Yin_R_A0172_v2.md#whole-finding) at the scopes below.
Restoring the initial selectors and omitting the later decisions in memory reproduced the reviewed blobs of C1111 and C1119.
The use of C347 concerns only elimination at actual inverses.
For C131 I checked the equalizer and commutator calculation with the [JZ19 inspection of Propositions 4.2 and 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization) and consulted [R165](Yin_R_A0165_v1.md#group-algebra-criterion), a self-review.
Epicity applies inside the generated regular closure and the dominion assertion applies to its inclusion in the affiliated ring.
Negating the balanced tensors after clearing the outer denominators gives the required sign \(sP_e b-aP_e t\).
The converse uses finite sums of tensors with \(L^2\) factors and cancellation of the same two units.

I accept the recorded [spectral and affiliated operations](../literature/AP18/readme.md#central-spectral-variables) in finite tracial amplifications and the [rank conventions](../literature/JZ19/Yin_U001.md#epic-rank-linearization) at the inspected scopes.
The extreme point argument in C1121 is the existence step of Krein–Milman in [Hanche-Olsen, version 1.6, Theorem 21, pp. 12–13](../literature/Han04/readme.md#yin), as checked in [R601](Yin_R_A0601_v1.md#finding).
The moment coordinates embed the compact convex face in a locally convex Hausdorff product of real lines.
This is attribution for the direct argument in C1121.
I found no outstanding source issue at these uses and did not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1121 statement](../../claims/Yin_C_A1121_v1.md#statement) | All places and graph laws in (1), facial topology, rectangular dimensions, arbitrary unitary limits, extreme point and barycenter exclusion. |
| [Finding](#finding) | [C1121 argument](../../claims/Yin_C_A1121_v1.md#argument) | Whole proof from the finite part through pivoting, reduction, incidence, recovery, perturbation and facial tests. |
| [Finding](#finding) | [C1122 statement](../../claims/Yin_C_A1122_v1.md#statement) | Whole sequence, valuation and residue, all matrix graphs, separation ranks and both equivalent tests on the specified division ring. |
| [Finding](#finding) | [C1122 argument](../../claims/Yin_C_A1122_v1.md#argument) | Whole proof including comparison of coefficients, common division ring, descent, sequence quotient, normalized fractions and separation. |
| [Finding](#finding) | [C1111](../../claims/Yin_C_A1111_v1.md#decision-reviewed-graphs) | Scalar incidence, graph equations, generator test, endpoint masses, inversion, joint moments and compactness in both claims. |
| [Finding](#finding) | [C1008](../../claims/Yin_C_A1008_v1.md#decision-reviewed-atom-order) | Greatest rank for diffuse free unitary families with scalar incidences, including the Cayley comparisons. |
| [Finding](#finding) | [C977](../../claims/Yin_C_A0977_v1.md#decision-reviewed-internal-free-ranks) | Integral free Haar ranks over scalars and greatest semicircular rank over the finite list of group letters with integral ranks. |
| [Finding](#finding) | [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Schur elimination and rank subtraction at actual inverses. |
| [Finding](#finding) | [C1119](../../claims/Yin_C_A1119_v1.md#decision-reviewed-free-boundary) | Free tails, equality of the two group closures, skew fractions, actual sections and extension modulo vanishing rank. |
| [Finding](#finding) | [C1121 classification](../../claims/Yin_C_A1121_v1.md#places-and-graph-laws) | Recovery of all matrix graphs from the finite part and residue law on the division ring in C1122. |
| [Finding](#finding) | [C1121 finite part](../../claims/Yin_C_A1121_v1.md#reading-the-finite-part) | Ordinary representation on the finite subalgebra of the sequence quotient without a division hypothesis. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Regular closure descent from the amalgam to the free group vertex over the omitted infinite cyclic edge. |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regular closure detected by the unrestricted equation for all affiliated elements of the marked free group. |
| [Finding](#finding) | [A0003 equation](../../tasks/Yin_T_A0003_v3.md#contract) | Witnesses, sign and domain of equation (1) only. |
| [Finding](#finding) | [Hanche-Olsen](../literature/Han04/readme.md#yin) | Attribution for the existence of an extreme point by a minimal compact face, Theorem 21. |
