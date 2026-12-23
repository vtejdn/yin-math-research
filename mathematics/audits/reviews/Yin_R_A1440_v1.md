---
author: Yin
---
# Cubic bipartite covers with prescribed girth and a uniform spectral gap

## Finding

At 2026-12-23T21:30 UTC I independently checked the full [proposal of 21:28 UTC](../../claims/Yin_C_A1483_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
I received the fixed proposal and consulted its mathematical inputs at their uses, without proposer discussions, defenses or prior findings on this submission.
I found the construction and (1)–(4) valid, including the comparison for singular inputs.
Here simultaneous finiteness means that one integral is finite if and only if the other is, as the proof explicitly allows simultaneous divergence.
This finding concerns the Claim alone.

### Equations and degree completion

The cyclic identity pairs connect all old vertices even for a zero matrix, with repeated incidences allowed when \(n=1\).
Moving two terms to a defining row replaces the old row vertex by two rows joined through the new column by signed identities.
This preserves the spanning identity subgraph and all original occurrences, and the adjoint operation gives the same conclusion for column splitting.
In each round the old excessive degrees drop by one, the new vertices have degree at most three and degrees on the opposite side do not increase.
There are at most \(L+4+2r\) rounds in each direction and each round at most doubles the size.
The simultaneous pivots are signed identities with connecting matrices of bounded absolute row and column sums, so both triangular eliminations and their inverses have bounds independent of \(n\).
The choice of occurrences need never depend on evaluating a label.

With \(l\) new row-column pairs the path equations give sign \((-1)^l\), positive for \(l=2\) and negative for \(l=3\).
Their triangular pivots and inverses have bounded size and entries.
I checked that the five-by-five matrix has determinant \(9\), that \(D(0,0,-2,2,1)^{\mathsf T}=3e_1\) and that all its vertices are connected.
Its two deficient vertices receive exactly the indicated attachments, whose Schur correction vanishes even with a noncommuting label.
Each path supplies two distinct pairs of deficient vertices.
After those pairs are used the residual deficits agree by squareness, and their number is linear in the current size.
All these blocks attach to the identity subgraph on the column side.
The first two path rows are joined through the second path column by identities, so the two walks at a common row realize the two free letters up to inversion.
Every old vertex meets a path and every new block meets a path or an old vertex, giving an absolute distance bound before lengthening.

### Girth, connectivity and the spectral estimate

The initial \(J_4-I_4\) has eigenvalues \(3,-1,-1,-1\) and its side-preserving permutations are transitive on edges.
In each homology cover the odd edges of a closed walk form an even-degree subgraph.
If the walk returns to its sheet this subgraph lies in a tree and is empty.
This invariant criterion makes the lifts of automorphisms well defined, and sheet translations then give edge transitivity.
A projected cycle is nonbacktracking and uses every edge of its support at least twice, proving the girth bound.
With \(d\) sheet generators the augmentation ideal has zero \((d+1)\)-st power by the commuting square-zero differences.
The same holds for matrices over the ideal, so inversion modulo the ideal lifts and the ordinary determinant stays odd.

The common inverse entry \(q\) on edges satisfies \(3q=1\).
Deleting one edge gives determinant factor \(1-q\) and inverse entry \(q/(1-q)=1/2\).
The deleted edge belonged to a cycle, and any remaining path between its endpoints has length at least \(g-1\).
Disjoint copies on the \(3m\) incidences counted from the rows separate even parallel edges, restore degree three and give \(m+3ml_g\) vertices on each side.
A cycle leaving a copy must use both attachments.
Each copy has an identity attachment, and every former identity connection persists.
The surviving generator labels thus produce a connected regular cover, where projection preserves nonbacktracking.
Free product normal forms and adjoining two generators with no new relations give the asserted group properties.

Paths inside each copy may be chosen of length at most \(2l_g-1\), a bound depending only on \(g\).
Transport to the two walks and back conjugates their products by the same element, so their joint orbits are four-regular trees.
The weighted edge estimate contributes \(3/\sqrt3+\sqrt3=2\sqrt3\) per vertex to the adjacency bound.
For \(R=R_g\) a fixed edge can be reached from at most \(2(1+3(2^R-1))\) starting types by the degree bound.
Each start uses it at most \(2R\) times, and telescoping costs another factor \(R\).
Thus the positive tree energy \(4-2\sqrt3\) gives a gap depending only on \(g\), also at the lower end by bipartite symmetry.

### Spectral comparison and logarithms

The last Schur complement multiplies each old term by \(-1/2\).
All pivot inverses at each stage are direct sums of uniformly bounded blocks, and the connecting operators have bounded absolute row and column sums.
Combining the finitely many stages gives (2) with the indicated dependence after enlarging \(C\).
Right cosets give copies of the original left convolution with the trace vector in the subgroup copy.
Writing \(S=T\oplus I_{N-n}\), the two invertible factors preserve rank and give
\[
 \mathrm t1_{(Ct,\infty)}(|B|)\le \mathrm t1_{(t,\infty)}(|S|),
 \qquad
 \mathrm t1_{(Ct,\infty)}(|S|)\le \mathrm t1_{(t,\infty)}(|B|).
\]
Indeed the low spectral subspace for the middle operator pulls back through the right factor with its dimension unchanged and the two norm bounds cost at most \(C\).
Subtracting from the common rank and using \(Ct<1\) gives (3), including atoms at the counting thresholds.
The positive singular quantiles therefore differ by factors in \([1/C,C]\), so their logarithms differ by at most \(\log C\) over mass at most \(N\).
This yields the claimed finiteness equivalence and linear error, including the zero input.
Polar decomposition identifies the positive distributions of the two adjacency blocks in absolute value, and equal sizes give equal nullities.

For injective inputs the ordinary logarithm equals the integral omitting the kernel.
Conjugating a unit triangular factor by diagonal powers shrinking its strict part preserves its determinant and gives norm convergence to the identity for each fixed size.
The only nonzero corrections are \(p\log 9\), \(3m\log|\det D_g|\) and the scalar contribution \(-m\log 2\) on the remaining \(m\) coordinates.
All are finite, so multiplicativity also covers zero ordinary determinant and logarithm \(-\infty\).

### Sources and limits

I checked the cited sparse construction and diagonal conjugation at their stated scopes and the product estimate and determinant law in their fixed arguments.
I also checked the corresponding passages in the prerequisite findings [R732](Yin_R_A0732_v1.md#finding), [R1435](Yin_R_A1435_v1.md#finding), [R1264](Yin_R_A1264_v1.md#finding) and [R456](Yin_R_A0456_v1.md#finding).
The [Haagerup–Schultz source record](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [Proposition 2.5, p. 7](../../literature/pdf/HS07--author.pdf#page=7) give the needed product law since bounded operators have integrable positive logarithm and the summed log trace scales the normalized one by matrix size.
I accept that theorem at this scope.
The two direct attributions match the originals.
The homology construction begins on p. 5 with the explicit sheet rule on [p. 6](../../literature/pdf/AGS12--arxiv-v2.pdf#page=6), and Kesten's (4.6) at \(h=2\) gives \(\sqrt3/2\) before multiplication by four.
The proposal proves the needed graph and tree estimates directly.
I found no outstanding source issue at these interfaces and did not re-audit the full external proofs or unrelated parts of the prerequisite Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1483_v1.md#statement) | All graph, group, uniformity, spectral and logarithmic assertions with the summed trace. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1483_v1.md#argument) | Whole construction, both finite matrices, all eliminations, homology covers, walk estimates, (1)–(4) and the singular case. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Product tails for multiplication by bounded invertible factors in both directions. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary determinant multiplicativity, including determinant zero, on bounded square matrices. |
| [Finding](#finding) | [C781](../../claims/Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Precedent for splitting kernel equations with triangular auxiliary pivots. |
| [Finding](#finding) | [C1478](../../claims/Yin_C_A1478_v1.md#decision-reviewed-prescribed-section-limits) | Diagonal scaling of unit triangular factors and continuity at the identity. |
| [Finding](#finding) | [AGS12, §2.3](../../literature/pdf/AGS12--arxiv-v2.pdf#page=5) | Parity cover with one coordinate per edge outside the spanning tree, pp. 5–6. |
| [Finding](#finding) | [Kes59, Theorem 3](../../literature/pdf/Kes59.pdf#page=12) | Symmetric walk for two free generators on p. 347 and its unnormalized adjacency bound. |
