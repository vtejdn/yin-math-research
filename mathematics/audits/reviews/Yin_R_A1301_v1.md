---
author: Yin
---

# Independent review of determinant class on graphs and products of trees

## Finding

At 2026-12-23T02:06 UTC I independently reviewed for Yin the [open C1347 v1 candidate](../../claims/Yin_C_A1347_v1.md#decision-initial) registered at 2026-12-23T02:02 UTC.
I was a separate AI reviewer with no role in developing the proof.
I read the statement and argument, the relevant [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the necessary inputs before using earlier findings on supporting results.
I received no previous finding on this candidate, proposer discussion or defense.
I checked the whole argument, including the uses of C1346 v1 under separate review.

Conclusions 1 and 2 are supported.
Conclusion 3 is supported with a **positive** common multiple of the stabilizer denominators, including the stated application to uniformly bounded finite stabilizers.
Its wording “divide a single integer” also admits a literal reading with zero, under which the finite denominator conclusion is false.
I cannot endorse that broader reading.
The positive interpretation gives individual finiteness for integral matrices at the specified scope.
This review makes no uniform estimate or Task completion judgment.

### The common multiple in conclusion 3

Take the graph of groups on a ray with vertex group cyclic of order \(n\) at vertex \(n\ge1\) and trivial edge groups.
Its fundamental group acts on its Bass–Serre tree without inversions, with stabilizers conjugate to the vertex groups.
Each is in \(\mathcal B\) by finite index from the trivial group and has denominator \(n\), since ordinary matrix ranks are divided by \(n\) and the averaging projection has trace \(1/n\).
All those denominators divide zero.
Each averaging projection retains its trace in the fundamental group, so no finite denominator exists there.
This is already a one-factor obstruction.
In the proposed induction, divisibility by zero supplies no finite bound on the least common multiple at the graph step.
The same example meets conclusion 2, which asks only for determinant class.

### Rank and logarithmic inputs

The rank group in C399 v4 contains \(1\), and rank plus nullity is the number of inputs.
Thus its finite denominator agrees with the least positive common denominator used here.
When \(d=1\), the trace of the averaging projection rules out every nontrivial finite cyclic subgroup.
This identifies the initial stages exactly.
The structural assertion of C399 v4 applies before any determinant argument.
At stage zero the tree stabilizers embed into the given group and inherit integral ranks and rank agreement for every subgroup.
The graph rank theorem gives integral ranks and the kernel acts freely on the tree, hence is free.
The image belongs to the subgroup-closed class \(\mathcal R\), so extension closure gives membership there.
At a graph successor the preimages of vertex stabilizers retain injectivity on their stabilizers in the original tree.
Preimages also preserve directed covers and finite index, and limits introduce no new groups.
The one-vertex action therefore gives subgroup closure at each stage.

For C1346 (1) at stage zero take \(N=1\) and \(Q=G\).
The kernel has determinant class by finite-dimensional linear algebra, and the total group's integral ranks are given.
I checked the quotient induction supplying this implication.
The locally indicable case uses [C513](../../claims/Yin_C_A0513_v1.md#singular-matrices-and-the-group-consequences) with the actual division ring of the torsion-free integral-rank kernel by the [division criterion](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).
The finite quotient uses the trace calculation below.
For a fixed quotient the transfer for all extensions precedes the ascent of logarithmic agreement.
Indeed rank agreement in the kernel follows from logarithmic agreement by C1345 v2, and C399 v3 (4) gives ambient rank agreement.
The division and regular rings coincide for these integral-rank groups.
The graph rank formula gives integral ranks on the amalgam of copies.
The kernel of the quotient map after folding has incidence pairs conjugate to \(H\cap N\le N\), so C1345 v2 gives determinant class on that kernel.
Transfer at the fixed quotient now applies to the amalgam.
In the graph successor of the quotient induction, the preimages of incident edges contain the original kernel, so only this ascent for lower-stage vertex quotients is needed.
Directed covers use finite support and extensions use two lower-stage quotients successively.
There is no dependence on the hierarchy claim being reviewed.

For C1346 (3) the rank agreement needed at each end of every edge of the ray follows from C399 v4, conclusion 3, for \(H\le G\).
The graph formulas (2) and (3) there give \(d(\Omega)=d(G)\) and \(R_\Omega\cap U_H=R_H\) even with torsion.
On a conjugate of a copy the fold is the copy isomorphism followed by conjugation by the image of the conjugator.
The structural assertion thus puts \(\Omega\) in the same stage.
Once determinant class holds for **all** finite-denominator groups of that stage, it holds for both \(G\) and \(\Omega\).
For each metric sequence over \(H\), finite permutations preserve the compressed logarithms, traces and trial lattice of C1344.
Even at a tie the largest maximizer is fixed.
Moving the indices of a reduced word to disjoint lists gives an infinite orbit off \(H\), so square summability forces the projection entries to be supported on \(H\).
The intersection formula puts them over \(R_H\).
The same projection maximizes on the intermediate lattice for one copy and dominates every maximizer there.
This proves the required direction of (3) for every parameter, including \(H=G\) where the orbit argument is vacuous.

### All stages and arbitrary graphs

For subgroup matrices the right cosets carry identical copies, and the identity coset gives the unchanged trace and singular law.
Hence each subgroup denominator divides the ambient finite one and any finite matrix on a directed union is handled on a single member.
At index \(m=[G:L]\), decompose by left cosets \(g_iL\).
Left multiplication by \(g\) from block \(i\) to block \(j\) uses \(g_j^{-1}gg_i\in L\) when \(gg_iL=g_jL\).
The matrix stays over \(\mathbb C L\), and every diagonal coset contributes the same trace on spectral projections by right translations.
Thus the entire singular law, including the atom at zero, is multiplied by \(m\).
This verifies the finite-index transfer for left convolution, complex coefficients and singular rectangular matrices without normality, and gives \(d(G)\mid m d(L)\) when \(d(L)\) is finite.

At a graph successor each vertex embeds, so the preceding stage yields both determinant class and logarithmic agreement for each incident image.
The fixed assertion of C1345 v2 applies with \(k=\mathbb C\).
In particular its constant rings contain all labels and coefficients, and each matrix needs only finitely many paths.
This proves determinant class before the same-stage argument with copies.
A limit group is already at an earlier stage.
For conclusion 2 the argument uses conclusion 1 solely at the vertices, so it needs no uniform denominator on them.
C399 v3, conclusion 1, with trivial kernel gives the initial stage for locally indicable groups, and the finite-index calculation applies separately at each virtually locally indicable vertex.

### Actions on products

Let \(D>0\) be the common multiple and \(l\) the number of factors.
The permutation kernel \(G_0\) has finite index and its old tuple stabilizers inherit membership and the divisor bound by restriction.
Subdivision prevents inversions because it preserves the distinction between old vertices and midpoints.
For a new tuple stabilizer \(S\), replacing its midpoint coordinates by endpoints gives an invariant nonempty set of \(r\le2^l\) old tuples.
The kernel \(K\) of this action lies in each of their stabilizers.
Hence \(K\in\mathcal B\), \(d(K)\mid D\) and \([S:K]\mid r!\).
Finite index gives \(S\in\mathcal B\) and \(d(S)\mid D(2^l)!\).

With no permutations or inversions, the empty tuple has stabilizer the whole group.
Fixing a vertex in the first factor leaves precisely the full tuple stabilizers as stabilizers on the remaining product.
Induction therefore gives the same positive common multiple for all first-factor vertex groups.
The supremum of their least stages suffices by monotonicity, also for an infinite quotient graph.
The tree presentation gives membership at the next stage.
Rank agreement at each incidence now follows from C399 v4 at the vertices, so (2) there gives a denominator dividing that common multiple.
Finally \(d(G)\mid [G:G_0]D(2^l)!\) and finite index gives membership in \(\mathcal B\).
For finite stabilizers of orders at most \(b\in\mathbb N\), the integer \(b!\) works for the original tuples.

### Source coverage and limits

I found the source identifications adequate at these uses.
I checked [Diekert and Weiß, arXiv v3, pp. 25–31](../../literature/pdf/DW13--arxiv-v3.pdf#page=25), including Remark 3.13(ii), the coset and incidence descriptions, Lemma 3.17, Theorem 3.19 and Corollary 3.20.
The tree presentations allow infinite quotients and actions with kernel.
I also checked the retained source units for [Luc22](../literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) and [JZLA20, Proposition 6.5](../literature/JZLA20/Yin_U001.md#atiyah-proof).
I accept the established source results at these scopes without a new full audit of their proofs.
For unchanged supporting arguments I used the applicable independent coverage of [R341 v3](Yin_R_A0341_v3.md#whole-finding), [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations), [R456](Yin_R_A0456_v1.md#finding), [R1297](Yin_R_A1297_v1.md#finding) and [R1299](Yin_R_A1299_v1.md#finding).
My check of C1346 v1 covers the implications used here and does not decide its separate assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1347_v1.md#decision-initial) | Open proposal of 2026-12-23T02:02 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1347_v1.md#statement) | All three conclusions, with the obstruction to allowing zero in conclusion 3. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1347_v1.md#argument) | Whole proof, including the stage order, arbitrary graphs and all tree actions with the required positive bound. |
| [Finding](#finding) | [C1345 v2](../../claims/Yin_C_A1345_v2.md#a-single-graph) | Fixed complex graph theorem, rank implication and exact incidence condition. |
| [Finding](#finding) | [C1346 v1](../../claims/Yin_C_A1346_v1.md#statement) | Quotient class, (1) at trivial kernel and reverse direction of (3) with finite denominator. |
| [Finding](#finding) | [C1346 v1 proof](../../claims/Yin_C_A1346_v1.md#argument) | Permutations and largest maximizers, transfer induction and the relative ascent it uses. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#statement) | Conclusions 1–3, formulas (2)–(4) and the tree application. |
| [Finding](#finding) | [C399 v4 iteration](../../claims/Yin_C_A0399_v4.md#the-iteration) | Structural closure within a stage and the rank argument with copies. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) | Tree actions, hierarchy and closure for the quotient class. |
| [Finding](#finding) | [C399 v3 conclusions](../../claims/Yin_C_A0399_v3.md#conclusions) | Integral ranks for locally indicable groups and relative rank agreement in C1346. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Subgroup restriction and spectral measures. |
| [Finding](#finding) | [Luc22 U1](../literature/Luc22/Yin_U001.md#transfers-and-finite-group-calculations) | Index factor for the spectral trace and finite group normalization. |
| [Finding](#finding) | [Diekert and Weiß](../../literature/pdf/DW13--arxiv-v3.pdf#page=25) | Pages 25–31, tree presentation, stabilizers and normal forms. |
| [Finding](#finding) | [C1344](../../claims/Yin_C_A1344_v1.md#a-finite-flag-and-a-measurement) | Symmetries and largest maximizers at every parameter. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#statement) | Transfer at a locally indicable quotient with division kernel. |
| [Finding](#finding) | [L1](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Division criterion for torsion-free groups with integral complex ranks. |
