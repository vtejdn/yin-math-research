---
author: Yin
---

# Independent review of subgroup constraints on graph covers

## Finding

At 2026-12-21T18:10 UTC I found that the [argument of C1132 v1](../../claims/Yin_C_A1132_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1132_v1.md#statement), including (1)–(4).
I inspected the working file with Git blob hash `1441db1dec5bbea9e23ba209fc6a04b0f54055f3` for Yin in an isolated agent context, without participating in proof development.
I formed my initial findings from the statement, proof and mathematical inputs before reading the assessments and the earlier review of C1125.
I make no Task completion judgment.

### Counting and convergence

Each match identifies two incidence labels, including the two slots of a loop.
The matching subgroup therefore has one free label per lifted edge, and its intersection with the vertex subgroup counts exactly the solutions restricted to the chosen edge subgroups.
The set product has size equal to the product of the orders divided by the intersection order, without a normality assumption.
This proves the deterministic lower bound.

For counts \(n_i\) and a competing list \(m_i\) on their support, moving one excess from \(i\) to a deficient \(j\) multiplies the probability by \(m_i n_j/((m_j+1)n_i)>1\).
This verifies the multinomial bounds, since lists outside the support have zero probability.
With the local words fixed, an edge with matching counts admits \(\prod_i n_i!\) of the \(N!\) bijections.
This remains true for a loop even when the words at its ends are correlated.
Counting vertex lists and using the lower multinomial bound in each edge denominator gives exactly the exponent \(c\) in (1) once (2) holds.
The resulting upper tail at \(t=\epsilon N\) is summable for each positive rational \(\epsilon\), independently of the coupling across sizes.
The deterministic bound and boundedness of the normalized logarithms give the asserted almost sure and mean limits and the infimum over covers.

### Conditional entropy and subgroups

Each transformation acts locally on paired copies, so the two ends still have equal joint laws after transformation.
The product and the first factor recover both copies, so the chain rule gives the claimed sum at vertices and edges.
The two edge entropies are \(h_e\pm d_e\).
The mean gain in the perturbed objective is at most \(n^{-3}\), hence \(\sum_e d_e^2\le n^{-2}\).
The perturbation tends uniformly to zero even with varying side alphabets, so the original objectives approach their supremum.

Concavity bounds the entropy of the product below by each factor entropy, so the gain over their mean is nonnegative.
At zero gain, strict concavity forces equality of the translates in each mixture.
The second law is then left invariant under \(H=\langle x^{-1}x'\rangle\) from the first support.
The first support lies in \(xH\), so the right stabilizer of the first law lies in \(H\).
This stabilizer contains every \(y'y^{-1}\) from the second support, forcing that support into \(Hy\).
Left invariance makes the second law uniform there.
This order of multiplication needs no commutativity.
Independence permits averaging out the first random law and selecting the deterministic first arguments in the proof.
Compactness and uniform continuity allow passage to their limit, and the positive minimum away from the finite set of coset laws forces convergence in probability to that set.
One subsequence suffices for all edges.

Boundedness gives the edge entropy limits and vanishing mean error in predicting cosets.
A union bound works at each vertex without independence between its incidences.
For a successful tuple \(z\), right multiplication by \(z^{-1}\) identifies the intersection with \(R_v(H)\).
The binary entropy of failure and the contribution from failed predictions both vanish, proving the upper bound in (2).
If a projection is proper, restricting the other end costs at most the subgroup index because the cosets of the restricted image inject into the ambient coset space.
The first restriction changes nothing even for a loop.
Minimality thus forces all projections onto, and equal fiber sizes give the uniform maximizing laws.
Trivial groups and isolated vertices contribute zero entropy as required.

### Linear systems and ranks

Conditionally on the first matching, reindexing makes it the identity and leaves the other permutations independent and uniform.
The diagonal constraint contributes the order of the intersection of the \(H_i\).
The second constraint contributes \(\prod_i |H_i|/|\sum_i B_i H_i|\), cancelling the edge factors.
Replacing each subgroup by the intersection preserves the numerator and can only shrink the image sum.

I checked the uses of [C1125](../../claims/Yin_C_A1125_v1.md#decision-reviewed-finite-tests) against its proof and the independent coverage of [R1078](Yin_R_A1078_v1.md#finding).
Removing the later assessment and restoring the initial selector in memory reproduces the input hash in R1078.
The image count is normalized since the identity has image \(M\), and projection onto the last output of an upper triangular block matrix leaves at least the first diagonal image in the kernel.
Together with composition and direct sums this verifies the rank hypotheses.
The count modulo \(\operatorname{im} C\) evaluates the projected dimension, and the independent witnesses for the image sum give precisely \(\sum_i B_i V(M)\).
Thus C1125 (2) bounds the free nullity by the maximum over additive subgroups divided by \(\log|M|\).
On a regular quotient of order \(N\) the normalized nullity is \(\log|\ker L_N|/(N\log|M|)\).
The deterministic lower bound and C1125 (1) with error \((3b+a)/j\) tending to zero give the reverse inequality.
Finitely many possible subgroups ensure attainment among projected systems, which yield subspaces over the field acting on itself.

For a pencil, \(N\log|M|\) times the rank deficit equals \(\log|\ker L_N|-ND_B\), giving the sign and the factor \(|M|^{-t}\) in (4).
The auxiliary pivots \(1,x_i\) for positive and inverse letters stay invertible after permutation substitution.
Their rank shifts agree after normalization and the enlarged graph depends only on the fixed matrix.
With no free letters the deficit vanishes and the kernel itself attains the subgroup maximum.

### Source scope

I verified the counting attribution against [Vontobel, arXiv v2, Lemma 29, pp. 14–15](../../literature/pdf/Von13--arxiv-v2.pdf#page=14).
The ratio there is for lift-realizable empirical distributions on labeled covers.
Matching counts permit a bijection for every edge, giving precisely such realizations in that setting.
[Definition 3](../../literature/pdf/Von13--arxiv-v2.pdf#page=5) indexes a local word by a set of incident edges, so I rely on the direct count in C1132 for the two separate slots of a loop.
I checked [Arıkan, arXiv v5, (3) and (5), pp. 2–3](../../literature/pdf/Ari09--arxiv-v5.pdf#page=2) for binary addition and splitting with earlier inputs revealed.
This is a comparison only.
Neither external proof is needed or audited here, and I found no outstanding source issue in the stated uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1132_v1.md#statement) | All graph, entropy, probabilistic, linear and finite module assertions, including inverse words. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1132_v1.md#argument) | Whole proof of (1)–(4), including the conditional extremum, coset argument, convergence and rank comparison. |
| [Finding](#finding) | [C1125](../../claims/Yin_C_A1125_v1.md#decision-reviewed-finite-tests) | Projected system formula (2), finite regular approximation (1) and elimination of positive and inverse letters. |
| [Finding](#finding) | [Von13](../literature/Von13/readme.md#unaudited-discovery-overview) | Lemma 29 on pp. 14–15 of arXiv v2 and the scope of its counting formula. |
| [Finding](#finding) | [Ari09](../literature/Ari09/readme.md#unaudited-discovery-overview) | Binary channel combining and splitting on pp. 2–3 of arXiv v5 for comparison. |
