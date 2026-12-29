---
author: Yin
---

# Independent review of scaling with disjoint cyclic directions

## Finding

At 2026-12-29T08:21 UTC I found the full argument of [C2289 v1](../../claims/Yin_C_A2289_v1.md#decision-initial) valid for all three cases and for the stated closure criterion.
I reviewed the proposal of 2026-12-29T08:16 UTC, Git blob `ad4b8e9605a37a8af7ec41c4bdb8d191446ef675`, for Yin as a separate agent who took no part in developing the proof.
I read the statement and argument through the initial decision, then checked the listed inputs at the uses below.
I had no proposer discussion, defense or earlier finding on this proposal.

**The uniform estimate.**
The two lists in (2) may include repetitions and their sets may have holes.
Only the containing lines matter.
For a periodic line the stabilizer under left translation by powers of \(a\) has index \(p\), and each translated direction is commensurable with \(\langle a\rangle\) by conjugation by a power of \(a\).
Two hits on a \(c\)-orbit would therefore give a common nonzero power of \(a,c\).
When the largest period \(p\) is removed, the opposite list bounds the number of exceptional points on the orbit under consideration by \(Mp\), including the point being estimated.
Hence a preceding good point is within \(Mp\) steps.
Every removed line on this side has spacing at least \(p\), so the additional cost is at most \(M(M+1)\) even counting all nonperiodic lines.
Increasing the threshold preserves the opposite assertion.
The initial threshold \(M\) and at most \(2M\) removals give (3) without any bound on the periods.

**Closure and the splitting.**
Passing to common powers keeps the poles simple at one.
In C2251 (8) the stabilizer monomial has value one there, giving precisely the permutation action modulo the group ring.
Finite generation restricts the cocycle to finitely many orbits, both in this quotient and after subtracting a lift.
C2259 (1) removes the free orbits, and an invariant remainder in \(U\) is zero by invertibility of a nontrivial difference.
If \(D\) has finite index in its commensurator \(K\), then \(K\) is cyclic.
A nontrivial intersection of \(K\) with a conjugate has finite index in both, forcing the conjugating element into \(K\).
Grouping over \(L/K\) thus satisfies C2259 (1) with its allowed actions on fibers.

For infinite index in the commensurator, the finite \(r\)-orbits in \(K/D\) provide an entire orbit avoiding the support of \(u(r^{-1})\).
Comparing \(r^p x=xr^q\) in the two identities for \(f\) gives \(q u(r^{-1})_D=0\) with \(q\ne0\).
On \(L/D\), eventual constancy with value \(b\) would give \(u(s)=(1-s)(b-f)\).
Removing the finite set of changing edges must therefore leave at least two infinite components, giving the required cut under inversion.
The group is finitely generated and one-ended by the hypotheses and C2259.
A splitting over a finite group here would be over the trivial group and contradict one-endedness.
Thus the large commensurator and the cut meet the remaining hypotheses of Scott and Swarup, Theorem 8.3, with Hirsch length one.
The edge group is torsion-free and virtually infinite cyclic, hence cyclic.

The tree argument in C2259 applies to this nontrivial splitting.
For a fixed end, a lift of the positive generator of the shifts moves a sufficiently late ray edge through a cofinal subsequence, giving exactly (4).
In the reflection case, conjugation on the cyclic kernel fixes a nonzero power of \(z\) for each lift, so both lifts centralize \(z\).
The map from the presented group onto \(L\) induces an isomorphism modulo \(\langle z\rangle\) and is injective on \(\langle z\rangle\) since \(z\) has infinite order.
The normalized height is nonzero on \(z\), so its kernel injects into the dihedral quotient and lies in the translations by torsion-freeness.
The displayed element in that kernel projects to a nonzero translation.
This proves (4) also in this case, without asserting failure of closure whenever (4) holds.

**Functions and operators.**
For commuting labels the direct test cancels the invertible product of the two differences.
For a finite expansion the common orientations in C2286 supply zeros on both kinds of orbit, independently of any conjugate intersection hypothesis.
C2251 (3) supplies this expansion entrywise for nonamenable \(L\) under (1).
In the remaining torsion-free case a single entry failing closure gives (4) for the same \(L\) in every entry.
The sign chosen by height is stable under left \(L\)-translation and restriction to every residue class of a right ray, since shifting its start by a power of its generator preserves the conjugated powers.
The principal coordinates still recover the operator, and each orbit meets each ray at heights bounded below.

For a forward step \(l_i=g l_{i-1}\), the increment is \(l_i^{-1}X\) evaluated at the base vertex.
The reverse step has the opposite sign, and the same check holds for \(h\).
The telescoping sum for a loop vanishes since left multiplication is free.
At height \(N\) the path for \(t^j e^m t^{-j}\) starts by descending \(j\) steps, so substitution of fixed generator words incurs only a bounded excess over \(N\).
This permits subtraction of a single constant sufficiently far down each orbit.
If one generator has zero height, the embedding of the increasing cyclic union into \(\mathbb Q\) makes the conjugates in \(c^r a^{-2r}\) have one strict sign for \(r>0\).
Heights force any equality with a power of \(a\) to use exponent \(2r\).
Thus (3) applies with two disjoint directions of nonzero height and at most \(3B^2\) terms per side.

For changed coefficients a common primitive suffices because the represented translates of the differences are faithful.
Each common left multiple kills every entry of \(P Q-\lambda Q P\), hence its range projection \(p\) by boundedness of the multiple.
For \(s=g,h\) there are \(|H|-o(|H|)\) choices of \(l\) with \(l,ls\in H\) along the right Følner sequence.
For each fixed \(s\) the resulting vectors \(l(1-s)\) are independent since right multiplication by \(1-s\) is injective.
Thus each span has codimension \(o(|H|)\) in the space on \(H\).
Their intersection has the same estimate.
The compression of right multiplication by \(p\) annihilates this intersection and is a positive contraction, so its trace satisfies \(|H|\tau(p)\le o(|H|)\).
Faithfulness gives \(p=0\), even when the entry itself is unbounded.

**Uniformity and sources.**
The finite expansion case uses the piece equations of C2286, which realize every allowed new assignment by genuine fractions and finitely many point masses.
In the height case the preceding trace argument needs no piece equations.
The bounded sums, differences and comparisons use finitely many rational polynomials for fixed \(n,B\), regardless of the labels, number of pieces or orbit normalizations.
Both numerators have full rank at the original point, so C128 and countable avoidance give a dense simultaneous full locus on any component through that point.
The diagonal differences and their full Schur systems then meet C2222 for the balanced word \(P Q P^{-1}Q^{-1}\).
Finiteness on that locus forces constancy on the component.
Taking constant values from all components of all the rational systems preserves finiteness and invariance under complex field automorphisms, giving algebraicity.

The declared sources cover the uses above.
I relied on the fixed Claims at their indicated scopes and the accepted statement and conventions in SS03 U001, Git blob `dce3c59035a01986d723c0874109933093b45b55`.
I did not re-audit the original splitting theorem or the full dependency chains of the cited Claims.
This review covers neither a specific multiplier exclusion nor completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2289_v1.md#statement) | All three uniform finiteness cases, automatic expansion under (1) for nonamenable \(L\), and the closure criterion with exception (4). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2289_v1.md#argument) | Entire proof from the period estimate through splitting, heights, integration, recovery of operator identities and uniform algebraicity. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Generic full rank for both polynomial numerators on the same component. |
| [Finding](#finding) | [C2222](../../claims/Yin_C_A2222_v1.md#decision-reviewed-balanced-products) | Fixed balanced Schur word, countable avoidance and automorphism argument for rational systems. |
| [Finding](#finding) | [C2251](../../claims/Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Principal coordinates (8) and entrywise closure (3) with simple poles at one. |
| [Finding](#finding) | [C2259](../../claims/Yin_C_A2259_v1.md#decision-reviewed-amenable-cyclic-differences) | Ends, virtual cyclicity, (1) on free and grouped fibers, and the splitting tree alternatives. |
| [Finding](#finding) | [C2286](../../claims/Yin_C_A2286_v1.md#decision-reviewed-moving-denominators) | Oriented coefficients, zeros on orbits, disjoint pieces and Schur presentations. |
| [Finding](#finding) | [SS03 U001](../literature/SS03/Yin_U001.md#ss03-u001) | Ends of a pair and the hypotheses and conclusion of Theorem 8.3 for infinite cyclic \(D\). |
