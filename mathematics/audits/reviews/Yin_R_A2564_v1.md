---
author: Yin
---
# Bernoulli determinant bounds from graph colorings

## Finding

At 2026-12-30T18:05 UTC an isolated agent who took no part in developing the proof independently checked the entire statement and argument of C2585 v1.
The inputs were the fixed mathematics, the relevant portions of C2535 v1, the A0006 v2 contract and the cited passages in four papers, with no development discussion or prior review findings.
All three sufficient conditions and the stated consequences hold.

### Finite permutation tests

The presentation gives finite derivations for identity words.
For a nonidentity word each merger preserves its value, so the final word is nonempty and every repeat of a vertex has an intervening nonneighbor.
The finite list of relations and reductions can be fixed before choosing the vertex models.
Repetition and conjugation preserve their normalized Hamming errors, disjoint supports of coordinates give exact commutations, and bi-invariance bounds each accumulated error by the sum of the individual errors.

On a successful partial path the private coordinate excludes all previously exposed tuples at a revisited vertex except its last output.
The intervening nonneighbor has changed a shared coordinate, whose old value cannot recur on that path.
Thus even with adaptive visits the input is fresh.
Conditional on the exposed pairs, the remaining bijection is uniform.
Among at least \(M-2l\) possible model inputs, at most \(\delta M\) are fixed and at most \(2l\) lead to exposed outputs.
After a successful input assignment at least \(M-2l-1\) actual tuples remain, with at most \(d(l+1)M/m\) forbidden by the coordinate histories.
Both errors can be made arbitrarily small in the stated order, uniformly in the starting point.
Success prevents return, so summing the expected fixed fractions over finitely many reduced words yields one simultaneous model.
The empty product needs only one point.

### Paths and measured coefficients

Fix the finite moment expansion, address paths and inverse comparisons before choosing the coloring.
For a syllable with left product \(a\) and final projection \(j\), the letters already applied have projection \(a^{-1}j\).
Applying (1) at \(a^{-1}jx\) gives (2) by invariance.
The number of exceptional events here is independent of the target size.
Orbit copies preserve the vertex groups, and retraction onto each induced subgraph makes identity testing exact under the color embedding.
After the coloring is chosen there are only finitely many color patterns to model.
Distinct \(J\)-positions never coincide, and an inverse product tests equality at the same starting point because inverse instructions are exact permutation inverses.
A finite union bound therefore gives the required simultaneous equalities and inequalities outside a small set of \(x,s\).

At \(g\) the label for \(h\) is \(\omega'_{g^{-1}h}\).
An address path with endpoint \((b,s')\) over \(jx\) ends at \((bj,s')\) from \((j,s)\) over \(x\), so its label is \((j\omega)_{(b^{-1},s')}\).
This gives a measurable diagonal table on the action space.
The good event uses no sampling labels.
Conditionally on \(x,s\) there, equality of all address partitions gives the full joint law, including repeated reads and reversed operations in adjoints.
The factor map supplies the exact \(W\)-coordinates.
The exceptional contribution is bounded by its probability times a fixed sum of products of coefficient bounds.

The regular Bernoulli coordinate ensures essential freeness and splits into the needed independent copies.
Dividing the model trace by \(|S|\) keeps the original column mass and preserves the determinant inequality.
The norm bound is independent of \(|S|\) since each modeled translation is unitary.
Thus each fixed polynomial majorant in C2535 passes to the limit by finitely many Gram moments.
Decreasing to the omitted-zero logarithm gives the sign even with a kernel, with the factor of two for squared singular values.
The same argument applies to the uniformly bounded trace-square approximations by finite translations and by disjointified measurable rectangles with cylinder sections.
Constant coefficients recover the regular trace for rectangular matrices.
For \(W\) a point this gives the claimed Bernoulli conclusion and the zero lower bound on the indicated group classes.
The full A0006 contract asks for conclusions beyond these classes.

### The two constructions

Each selected ordered edge orbit contributes at most the specified stabilizer orbit size to every outgoing list.
Including both possible directions causes no loss since adjacency uses either list.
Distinct names on the finite union of tested sites and their lists exclude all false edges and separate the sites.
Complementing on distinct colors gives the nonedge case, covering complete graphs as well as edgeless graphs for arbitrary actions under the corresponding MDC hypothesis.
With no edges the presentation is the free product, while complete adjacency gives commuting factors with finite support since each word is finite.

For amenable stabilizers the finitely many elements \(t_{jv}^{-1}jt_v\) lie in the appropriate stabilizers.
The probability that the minimum falls outside the intersection is the size of the symmetric difference divided by the union size, hence at most \(\alpha\).
The union bound needs no independence between minima.
All possible lifts of \(P\) lie in a predetermined finite test upstairs, where the free action gives finite outgoing lists and projection preserves adjacency.
Independent label copies for the lifts, coloring and extra regular shift are available from the one Bernoulli factor.
Untested orbits and empty tests impose no further condition.

### Source scope

[CHR14, Theorem 1.1](../../literature/pdf/CHR14--published.pdf#page=2) and [CDH+25b, Proposition 1.2](../../literature/pdf/CDH%2B25b--published.pdf#page=5) cover the finite graph product assertion.
The latter's [proof](../../literature/pdf/CDH%2B25b--published.pdf#page=30) uses the independent permutation conjugations on overlapping coordinate sets of [Theorem 1.1](../../literature/pdf/CDH%2B25b--published.pdf#page=4).
[GKP25 v3, p. 2](../../literature/pdf/GKP25--arxiv-v3.pdf#page=2) concerns set actions.
[GKP26 v1, Definition 1.1](../../literature/pdf/GKP26--arxiv-v1.pdf#page=1) continues with the orbit embedding condition on [p. 2](../../literature/pdf/GKP26--arxiv-v1.pdf#page=2).
Its [Theorem 2.20](../../literature/pdf/GKP26--arxiv-v1.pdf#page=15) assumes transitivity, soficity of the acting group and amenable stabilizers.
Its [Theorem 2.35](../../literature/pdf/GKP26--arxiv-v1.pdf#page=22) uses a common sofic vertex group and a sofic graph action of a sofic group.
The attributions and comparisons are accurate.
The local argument keeps the given \(J\)-action throughout.
This review covers the cited comparisons and C2535 interfaces, without auditing the external proofs, unrelated conclusions of C2535 or priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2585 statement](../../claims/Yin_C_A2585_v1.md#statement) | All three hypotheses, quantifiers and consequences. |
| [Finding](#finding) | [C2585 argument](../../claims/Yin_C_A2585_v1.md#argument) | Whole proof, direct interfaces and source comparisons. |
| [Finding](#finding) | [C2535 definitions](../../claims/Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) | Action ring, Bernoulli splitting and trace convention. |
| [Finding](#finding) | [C2535 action rings and moments](../../claims/Yin_C_A2535_v1.md#action-rings-and-moments) | Constant coefficients, kernel truncation and bounded moment limits. |
| [Finding](#finding) | [C2535 enumerable tests](../../claims/Yin_C_A2535_v1.md#the-enumerable-tests) | Cylinder approximation and its extension with a probability space factor. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Normalization and restricted lower bound only. |
