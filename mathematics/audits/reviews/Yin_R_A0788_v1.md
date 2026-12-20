---
author: Yin
---

# Division ranks and bounded observations on a torsion-free amalgam

## Finding

At 2026-12-20T01:40 UTC a separate agent for Yin independently checked the entire statement and argument of [C834, initial decision of 2026-12-20T01:32](../../claims/Yin_C_A0834_v1.md#decision-initial).
I had no role in proof development.
I received the fixed claim, its mathematical inputs, the applicable rules and the [A0009](../../tasks/Yin_T_A0009_v1.md#completion-criteria) and [A0004](../../tasks/Yin_T_A0004_v2.md#contract) scope requirements.
I formed my findings without proposer discussion, prior verdicts on C834 or the outcome of the separate check of C833.
I then checked the clarifications in C834 on coordinate directions, integer parameters, the vertex inclusions and the tolerance convention, along with the added Powers attribution.
I confirmed the applicable inputs when C833 received its [reviewed decision](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair).

**Mathematical finding.**
The argument establishes the two trace characterizations, greatestness in the stated tracial classes, the simultaneous alternatives for integers \(k\ge1,\ q\ge2\) and the separation for the specified observations.
I found no remaining mathematical gap at that scope.
The order comparison concerns ranks and need not identify traces having a given rank.
The example compares tracial realizations on the same abstract group algebra.
It leaves the canonical nullities integral and does not settle the general conjecture in A0004 or verify the six axioms for a proposed construction in A0009.

### The group and the positive tests

The translation part of \(ab\) is \((1/2,0,-1/2)\).
The squares of \(a,b,ab\) therefore generate the lattice, and reducing by it gives exactly the four linear parts.
This verifies the parity map and its triviality on \(T\).
In each nonidentity coset the square translates the fixed axis by an odd integer.
The basis translations each go to their inverse under conjugation by \(a\) or \(b\), so their images in the abelianization have order at most two.
The finite multiplication table gives normal forms over the lattice and the action on the free generators adds no relation between them.
In particular the amalgam, finite presentation, finite abelianization and torsion-free extension hold simultaneously.
The free normal subgroup has elementary amenable quotient \(H\), as required for the affiliated division ring in Linnell's theorem.
Elimination preserves the summed trace rank, including for rectangular matrices.

For a cyclically reduced word the two excluded choices for \(s\) prevent cancellation on both sides of every nonzero power, including negative powers.
Consecutive distinct conjugating indices then leave a nonzero intervening \(u\)-power between words with \(v\)-ends.
On each right coset of the resulting subgroup, the noncancelling outputs start with distinct letters of its free basis and the cancelling inputs start with distinct inverse letters.
The two bounds of \(\sqrt l\) thus give convergence of the averages to zero in reduced norm.
Once \(F\) is regular, odd parity gives the distinct abelianizations \([w]+2[x]\) as \([x]\) varies.
For even parity with \(w\ne e\) the free conjugates suffice.
Traciality cancels the last \(h\) in each pairing, so the common trace is bounded in absolute value by \(l^{-1/2}\).
Regularity on the edge handles the remaining terms.
For the other test, regularity at a vertex makes precisely its off-edge group elements centered among the group basis.
The reduced amalgam forms of all words outside the edge therefore show that the alternating test and regular vertex traces force regularity on the whole group.

For the comparison on \(K=F\times T\), conjugating \(wh\notin K\) by powers of a moved translation \(t\) adds the distinct lattice factors \(n(t-hth^{-1})\) in additive notation.
They give the same orthogonality using only regularity on \(T\).
The coset action has no diagonal terms off \(K\), and on \(K\) its diagonal entries are conjugates.
Thus for every rectangular matrix the enlarged summed rank must be divided by four, by applying the trace identity to powers of the positive square and then the support projection.
Conditioning onto the central \(T\) in the restriction to \(K\) gives one conull set for the countable positivity and trace tests.
Continuity of each finite coefficient form gives the complex tests there, and the group basis acts by unitaries in every resulting tracial representation.
For each fixed matrix the sums of absolute coefficients give common norm bounds for integration and approximation of the support indicator.
The free rank bound applies pointwise to these Laurent evaluations, with all generator pivots invertible.
This proves greatestness even with only the lattice restriction.

### Simultaneous tests

I checked [C833](../../claims/Yin_C_A0833_v1.md#argument) at all its uses here.
Its balanced limits retain fullness by the dimension inequalities, while lower semicontinuity retains any fixed positive rank loss.
The four-dimensional model therefore gives exact bounded ranks by discreteness in quarters, uniformly in the coefficients.
Specializing the larger model to a sum of phase twists gives the lower bound on ranks, and substitution from the regular pair gives the upper bound.
The frequency bound for \(f(V)^N\) survives repetition of a short cyclically reduced word since every junction has the same intervening exponent on repetition.
For \(w-z\) at arbitrary length, scalar tests cover nonzero exponent sums and also zero sums with \(z\ne1\).
For zero sums with \(z=1\), a phase on the duplicated \(SU(2)\) pair gives \(U'f(V')^{-N}\) an eigenvalue one while preserving the absence of that eigenvalue for \(w(U',V')\).
In the alternating calculation a run of length at least \(q\) costs at least \(q-1\) contractions, so at most one such run survives below the threshold, also for \(q=2\).
The reflection symmetry of the angular substitution supplies equivariance for the automorphism inverting both marked generators, with the same norm bound.
These properties hold for one pair.

The \(H\)-components remain orthogonal after substitution, proving injectivity and faithfulness and giving the product trace on \(K\).
In the matrix of multiplication by a word, the two coset representatives belong to \(H\).
Moving them past free letters only changes signs.
Consequently the single bound \(4k\) covers the enlarged dimensions and the free word length at every lattice character, even as the complex coefficients vary.
Nontrivial \(H\)-components stay nontrivial in every nonzero power.
For centered vertex factors, moving the edge elements to the right preserves alternation and nonzero exponents.
Separate normality permits centering and passage to the vertex closures one variable at a time.
With \(a\) denoting the scalar parameter of C833, its formula (1) gives the nonzero edge coefficient \(a^{Nq}(1+3(-1/3)^q)/4\) at length \(2q\).
The square Schur border is already over the free subgroup, so restriction preserves its two nullities \(0\) and \(1/4\) without an extra coset factor.

For abelian \(A\), the coset calculation uses the actual index \([A:A\cap K]\).
The projection of \(A\cap K\) to \(F\) acts faithfully by translations on one axis if nontrivial.
The projection therefore lies in an infinite cyclic subgroup \(\langle w\rangle\), with any nonidentity \(w\) allowed if the projection is trivial.
On the dual of \(\langle w\rangle\times T\) both measures are products of atomless measures, so each nonzero Laurent minor vanishes on a null set by successive one-variable evaluation.
This gives equality for each finite matrix with no common complexity restriction.

### The affiliated closure and extremality

In the size \(4q\) model of C833 the fixed line of \(h_q\) and its translates give algebraic matrix units by the full column rank test there.
The first diagonal idempotent \(e\) need not be orthogonal.
The corner argument only uses \(e^2=e\).
At each new lattice variable the Vandermonde test in that division corner has finitely many exceptional scalars.
Adding \(1-e\) tests invertibility in the whole ring.
The common full pivot for the finitely many coefficients can be formed before adjoining the variable by [C814](../../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units).
Haar integration thus applies to a bounded border and a constant full pivot, without integrating unbounded inverses.
The common multiple calculation has \(l+m+2\) unknowns against \(l+m+1\) coefficients on either side, and degree additivity rules out a zero common multiple from a nonzero solution.
The resulting fractions belong to the rational closure.
Conversely elimination over the new division ring detects any failure of full rank already by a nonzero algebraic kernel, so no additional affiliated matrix inversions enlarge it.

The quotient characters separate the four summands and fix the entire coefficient closure.
In a minimal support ideal element with identity component, any other component acts nontrivially on some lattice coordinate.
Its commutator coefficient survives multiplication by the difference of distinct lattice monomials, a central unit, whereas the identity coefficient disappears.
This proves simplicity.
The representatives normalize the coefficient ring, so the four summands give finite length on both sides.
An ambient invertible matrix thus acts injectively and hence surjectively on its finite-length column module.
This verifies equality with the rational closure.
In any proper convex decomposition each rank is full at every square matrix inverted for the tracial rank.
Both ranks extend to that localization, where the bordered formula forces their average with the given weights to be the extended tracial rank.
Positivity makes both descend through the zero-rank ideal.
Equivalent primitive idempotents and elimination in the simple Artinian quotient force equality on every matrix, even for summands without tracial realizations.

### Observation bounds

The exact vertex data are the two marked vertices with their edge inclusions under the individual trace-preserving identifications.
Their joint position is tested only through the specified observations.
Centering reduces mixed expectations of bounded length to shorter products and the alternating tests.
Bounded Schur operations with full pivot tests and bounded truncation orders require only bounded enlargements of the matrices.
One can first cover these bounds by \(k\) and then let \(2q\) exceed the alternation length while \(q\) tends to infinity.
For a square pencil of size \(n\), the derivative on the dilation uses \(\mathrm t_{2n}/(2n)\) after normalization.
The resolvent bound therefore gives \(\|\Delta L\|/\epsilon\) uniformly in \(n\).
The resolvent identity gives convergence at each fixed derivative order for bounded coefficient and direction norms and \(\epsilon\ge\epsilon_0>0\).
The finite adaptive claim uses acceptance of the exact regular replies and soundness for every reply within its positive tolerance.
The same transcript remains admissible for one alternative.
With exact data, the cyclic Taylor coefficient formula and the constant variations on padded sums of the graph in [C832](../../claims/Yin_C_A0832_v1.md#recovering-the-marked-law) recover all marked moments.
The known matrix size undoes normalization, and the last diagonal block of the graph projection is bounded below by \(1/5\) for the four unitaries.

### Source checks

I found the source support adequate for the inspected uses.
I accepted [Lin93, Theorem 1.3](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) at the recorded scope, including the [affiliated rank convention](../literature/Lin93/Yin_U001.md#affiliated-closure-and-rank-conventions).
The [historical statement in BKKO17, p. 36](../../literature/pdf/BKKO17--published.pdf#page=2) confirms the Powers attribution for the free group on two generators.
The reduced-norm implication has its own proof.
For C833 I checked the corrected [free Haar dual](../literature/MSY23/Yin_U005.md#proposition-63-the-haar-example-and-its-sign), [linear fullness](../literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed), [free-field rank](../literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences), [finite substitutions](../literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) and [Hall's Theorem 1](../../literature/pdf/Hal35.pdf#page=2) for the indexed column supports.
[Li, Theorem 2.4](../../literature/pdf/Li21--arxiv-v2.pdf#page=4) and [Theorem 8.4](../../literature/pdf/Li21--arxiv-v2.pdf#page=28) apply to the square full maps of finite free modules since both identity ranks equal the matrix size.
[De la Salle, Lemma 3.3](../../literature/pdf/dlS10--journal.pdf#page=24) matches the marked-law identifications with faithful normal traces.
I checked the statements and their applicability using the cited source audits and passages, without a new full review of the external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C834 statement](../../claims/Yin_C_A0834_v1.md#statement) | Fixed group, positive tests, simultaneous alternatives and exact versus stable observations. |
| [Finding](#finding) | [C834 argument](../../claims/Yin_C_A0834_v1.md#argument) | Whole argument including the lattice disintegration, finite extension, extremality and observation bounds. |
| [Finding](#finding) | [C833 statement](../../claims/Yin_C_A0833_v1.md#statement) | One inversion-equivariant pair at complexity at least four times the requested bound, with all its tests and the nullity witness. |
| [Finding](#finding) | [C833 argument](../../claims/Yin_C_A0833_v1.md#argument) | Free substitution bound, simultaneous construction, matrix units and simple Artinian extremality at the uses in C834. |
| [Finding](#finding) | [C832 decision](../../claims/Yin_C_A0832_v1.md#decision-reviewed-normal-logarithm) | Relative logarithm, finite truncation matrices, cyclic Taylor coefficients and padded graph variations. |
| [Finding](#finding) | [C814 decision](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Common bordered presentations and extension of ranks across full square matrices. |
| [Finding](#finding) | [Lin93 theorem](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) | Theorem 1.3 for the regular representation of this torsion-free extension of the free group. |
