---
author: Yin
---

# Independent review of the sharp denominators in C1368

## Finding

At 2026-12-23T06:37 UTC I independently checked the full statement and argument of [C1368 v1 at its initial decision](../../claims/Yin_C_A1368_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
I received the fixed target and review instructions in isolation and inspected the necessary dependencies without proposer discussion or earlier findings on this target.
I find the proof valid for all the stated graphs and all subgroups, with the scope of the final illustration specified below.

### Cyclic fields and hyperbolic vertices

The [field and intersection assertions of C1367](../../claims/Yin_C_A1367_v1.md#the-rank-assertion) apply to each enlarged group taken as a single ordinary vertex.
Every nonidentity element of the preceding group remains allowed, which gives inclusion at each stage of the coefficient construction even when a primitive element acquires roots.
Signed powers after passing to a common factorial denominator implement every rational rescaling.
A character killing a nonzero cyclic subgroup takes each rational generator to a root of unity, so the rotation hypothesis suffices.
For \(C=\langle x^r\rangle\), the twist with phase \(e^{2\pi i v/r}\) on \(x^v\) fixes the largest optimizer and eliminates all Fourier coefficients off \(C\).
The same calculation with the \(k\) rotations on \(c\) splits a measurable entry into eigensummands.
Multiplication of summand \(j\) by \(c^{-j}\) leaves a function of \(c^k\) still in \(B_C\), hence in \(B_{C'}\).
This verifies (5)–(6) without any assumption of rationality of the functions.

Each root extension fits [C1366](../../claims/Yin_C_A1366_v1.md#geometry-of-the-tree) with trivial finite kernels and one leaf per conjugacy class.
At the successive leaves the exponent \(j+1\ge2\) gives a unique fixed vertex for each new generator and separates their conjugacy classes.
Any element of \(A_\infty\) with finite conjugation orbit under the prescribed generator centralizes a nonzero power already in a finite stage.
The centralizer of that power in the stage is precisely the corresponding primitive cyclic group.
This proves the Fourier support restriction for the bounded entries of the largest optimizer.
For (7), the bounded transform and its inverse recover the intersection of affiliated algebras from the intersection of Fourier supports.
Taking the union of the primitive intersections of C1367 now gives exactly (4).
A finite matrix over the union occurs at a single stage and has integral rank.
Nonzero scalar differences have rank one, ensuring closedness.
Conjugating back and restricting to a subgroup vertex preserves both containment of the edge field and equality of the maxima by nesting.

### Virtually cyclic vertices

In the [coset representation of C399 v4](../../claims/Yin_C_A0399_v4.md#coset-matrices-and-finite-index), the first column recovers the coefficients even for affiliated entries.
Normality of \(C\) and invariance under inversion put all columns of (8) over \(B_C\).
Every nonzero minor over this field is nonzero almost everywhere because it has a measurable inverse.
Thus field rank equals almost-everywhere rank, and the Gram inverses on independent columns and rows give the actual support projections and relative inverse over the field.
First-column recovery proves regularity, and the normalized discrete rank bound proves closedness.

The averaged exponent is additive since the second factor permutes the coset indices.
Restriction to \(C\) determines a homomorphism to \(\mathbb Q\) by taking powers.
Thus a reversing element \(g\) negates the exponent and its own square has exponent zero.
Since \(g\) normalizes \(F\) and \(g^2\in F\), the subgroup \(F\cup gF\) has order \(2|F|\).
In either orientation case each finite subgroup has order dividing \(\epsilon |F|\), and this order is attained.
Refining (8) to a normal core inside \(\langle t\rangle\) and regrouping by (6) gives the sharp index \(\epsilon |F|\).
Right multiplication by each representative preserves (8), so the first-column computation applies to every column even when \(\langle t\rangle\) is not normal.

For \(C\) normal, the diagonal conjugate optimizers realize the full field optimum by [C417](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice), with both trace terms scaled by the same index.
For \(C\le H\le V\), conjugating the coset matrix by the representatives changes a group element \(h\) into \(h\) times its permutation matrix.
The constant line therefore reduces the input.
After a scalar unitary change of basis, the direct sum rule recovers the largest optimizer for the original input in the constant block over \(B_H\).
Every infinite \(H\) admits such a core and finite \(H\) already contains the input projection in its ring.

### Graphs, consequences and sources

The [larger-ring argument of C1126](../../claims/Yin_C_A1126_v1.md#matching-the-coefficients) requires agreement for every input size and parameter, as just verified.
The shared rings contain the requisite regular closures by regularity and inclusion of the group algebras.
Their naturality under the edge isomorphisms gives both copies required for [C398 (2)](../../claims/Yin_C_A0398_v1.md#conclusions), including loops.
Subtracting the integer stabilization leaves the vertex denominator bound unchanged.
Each matrix uses finitely many letters and connecting tree paths, so the bound needs no global choice of compatible auxiliary rings.
Restricting the tree action to \(K\) preserves the vertex and edge classes.
Finite subgroups fix vertices by taking the center of the finite hull of an orbit and using absence of inversions.
Their averaging projections force every order to divide any common denominator, also settling the unbounded case.

At denominator one, [C399 v4 (8)](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) forces full support on both sides for every nonzero scalar of the regular closure.
Consequently the division closure is closed under relative inversion, giving equality, the domain assertion and the [criterion of C131](../../claims/Yin_C_A0131_v1.md#statement) for each finite generating tuple.
The HNN example (2) permits all nonzero signed exponents.
I read the separate amalgam illustration with the preceding \(|m|,|n|>1\) restriction.
The common power is central in the cyclic amalgam and both vertex indices permit continued nonbacktracking paths.
If either index is one, that subtree has diameter at most two.
The [comparison with C1356](../../claims/Yin_C_A1356_v1.md#a-scaling-relation) is accurate.

I found the source coverage adequate at these uses.
I checked [JMN08 via L99](../../ledger/Yin_L_A0099_v1.md#the-orbits-of-the-two-cyclic-subgroups) against arXiv v3, p. 3, Fact 2.4 and Lemma 2.5, and [DW13 via C399 v2](../../claims/Yin_C_A0399_v2.md#inputs-and-the-induction) against arXiv v3, pp. 25–31, especially the coset action and Theorem 3.19 for actions without inversions.
I accept these established inputs and the cited proved project results at their inspected interfaces.
This review does not certify their full underlying proofs or completion of any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1368_v1.md#statement) | All graph and subgroup hypotheses, sharp denominators, torsion-free consequences and examples with the indicated exponent ranges. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1368_v1.md#argument) | Whole proof, including the cyclic field, root extensions, virtually cyclic coefficients, optimizer comparisons, graph rank formula and applications of the stated dependencies. |
