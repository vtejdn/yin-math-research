---
author: Yin
---
# Independent review of normal subgroup coefficients and graph rank denominators

## Finding

At 2026-12-23T09:35 UTC I found the full argument of [C1385 v1](../../claims/Yin_C_A1385_v1.md#decision-initial) correct as submitted at 2026-12-23T09:32 UTC.
This covers both transfers, the graph theorem on every subgroup, the separate sufficient test for one subgroup and the examples.
I found no required correction.

I reviewed the proposal in a separate agent context with no role in its development.
I received the fixed proposal and access to its mathematical inputs, applicable rules and neutral standards.
I used no development discussions, defenses or prior findings on the submission.
I checked the cited project results at the interfaces below, taking their established conclusions as inputs.
This finding concerns the Claim alone and makes no Task completion assessment.

### Transfer of agreement

Normality of \(D\) identifies the stabilizers at each incidence of the ray with \(L\le D\).
In particular \(L\lhd H\) and \(B_L=B\cap U_L\) is rank closed, regular and invariant under \(H\).
Conjugation invariance makes the transported rings independent of the representatives.
The graph image supplies \(\mathbb CN\) and hence every \(N\)-translate of each chosen vertex ring, accounting for all generators of \(C\).
C1126 applies to the rank closure of this graph and gives (7) on \(C\) itself.

The common left denominator is a unit in the coefficient ring by regularity, so normalization preserves the affiliated kernel.
The bound \(c-c^2\) makes the normalized terms bounded, so orthogonality at the identity proves directness.
The window blocks remain over \(C\) even after choosing representatives in \(H\) on the cosets meeting it.
Right translation preserves the span over all windows by normality of \(N\).
Both compression bounds use the original summed trace per coset, so the Følner limit forces the span projection to equal the full kernel projection by faithfulness.

On a selected coset the restriction is exactly to \(h_qL\).
Compression of the selected image projection \(W\) gives \(\mathbb E_L W\), whose support is the projection onto the closure of the restriction.
The lifted columns in the proposal generate its closed right \(H\)-span.
The arbitrary join lies over \(E(H;B_L)\) because increasing finite joins converge in rank by normality of the trace.
Taking coordinate images commutes with restriction after closing the images, giving (8) by the finite systems formula.
The projections before rank closure use finitely many copies and include the meets on disjoint lists required by C421.
For a limiting projection over \(M_H\), the error of the closest projection from C417 is at most twice the approximation error.
This avoids a continuity assumption on expected supports.
Permutation invariance of the largest optimizer forces Fourier support in \(H\), so the nested maxima agree and C1126 gives (2).

### Transfer of dimensions and external inputs

The finite systems formula gives the same rank group before and after regular closure of \(S_K\).
The test at the trivial subgroup of \(V/K\) gives a positive lower bound for nonzero projection traces on \(R(K;B)\), so splitting off minimal right ideals terminates.
Thus this ring is semisimple Artinian and right Noetherian.
I checked [KLM88, p. 675](../../literature/pdf/KLM88.pdf#page=1) directly.
The graded units and the polycyclic-by-finite quotient meet the crossed product hypotheses for right Noetherianity and Theorem 1.1 on \(G_0\) of finitely generated right modules.

For a matrix over \(S_K\), the normalized window projections lift to kernel columns over \(S_K\) because all output cosets are retained.
Their images on the identity coset generate the window kernels.
The range projection of a finite matrix of right kernel generators therefore contains the dense family of windows, and the reverse inclusion follows from the kernel relation.
Relative inversion gives equality of the corresponding affiliated modules even for unbounded generators.
This proves injectivity after scalar extension for submodules of finite free modules and then for submodules of their quotients by taking both preimages.
Consequently dimension is additive on \(G_0\).
Induction followed by extension to \(U_V\) uses the same finite presentation over the restricted crossed product inside \(R(W;B)\), yielding exactly the claimed rank group inclusion.

I checked [LS07, arXiv math/0403229v5, p. 7](../../literature/pdf/LS07--arxiv-v5.pdf#page=7) directly for the hierarchy and the finite subgroup preimage property in the proof of Lemma 2.5.
A finite regular expression on a lifted preimage needs only finitely many labels modulo \(D\), including when its coefficients have infinite support in \(D\).
Thus the preceding stage supplies the same denominator \(b\) throughout the successor step.
The reverse inclusion follows by subgroup inclusion, and discreteness then gives rank closedness in (3).
I accept both cited source inputs at these scopes without a new audit of their underlying proofs.
I found no unresolved source issue in the invoked passages.

### Graphs and examples

The finite coset formula of C1369 puts each directional field at a commensurable incidence inside the ring generated by the common intersection field and the edge group.
It gives the prescribed full cyclic field on a mixed nontrivial edge.
After intersection with an edge stabilizer the two indices remain finite.
For vertex stabilizers the new quotient embeds in the old one and the rational rank of the mark cannot increase, so (4) passes to subgroups.
For a finite \(F\), grouping cosets after right multiplication gives entries in the smaller span even for a nonnormal Sylow subgroup \(P\).
The rank denominator divides \(|F|\) and multiplication by \([F:P]\) preserves its \(p\)-part.
This proves sufficiency of (6), including the lift criterion.
The torsion-free quotient leaves only the trivial test.
In rational rank at most one, the finite set of directions and representatives lies in a finitely generated \(W\) whose finite-index intersection with \(D'\) is trivial or infinite cyclic.
By C1368 the denominator of its rank divides \(\ell(W)\), which divides \(\ell(K)\).

Finite connected subgraphs with the required tree paths suffice both for choosing the hyperbolic vertex rings and for applying C1126 and C398 (2).
The integer stabilization preserves the denominator bound.
Finite subgroup averages force reverse divisibility and cover the infinite case.
For torsion-free \(K\), full rank of every nonzero scalar in the regular closure makes it a division ring, yielding equality of closures and the stated finitely generated application of C131.

In the Klein bottle group \((b^jt^{2k+1})^2=t^{4k+2}\).
The two indicated quotients are respectively infinite cyclic and infinite dihedral.
A common abelian mark containing nonzero powers of both generators would have rank at least two and finite nontrivial quotient.
For \(\mathbb Z[1/m]\rtimes\mathbb Z\) the indicated normal subgroup has infinite cyclic quotient, and the extra HNN incidences satisfy exactly the required commensurability.
Trivial marks on both sides impose no edge restriction between elementary amenable vertices.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1385_v1.md#statement) | Both transfer statements, all graph and subgroup hypotheses, conclusions (2)–(6) and consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1385_v1.md#argument) | Entire proof including the coefficient changes, stabilizer tests, sharpness and examples. |
| [Finding](#finding) | [C1126](../../claims/Yin_C_A1126_v1.md#decision-reviewed-graph-coefficients) | Agreement, expected supports, matching enlarged rings and the ray of copies. |
| [Finding](#finding) | [C421](../../claims/Yin_C_A0421_v1.md#decision-reviewed-crossed-product-filtrations) | Tracial comparison and dense projection test (8)–(9). |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank continuity, complete projection lattices and closest projection (13). |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#decision-reviewed-relative-graph-quotients) | Tree presentations and transported stabilizer inclusions. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Finite systems (8), trace groups, semisimplicity and coset trace scaling. |
| [Finding](#finding) | [C411](../../claims/Yin_C_A0411_v1.md#decision-reviewed-amenable-actions) | Finite window restriction, coordinate compression and lifting in (8)–(9). |
| [Finding](#finding) | [C1175](../../claims/Yin_C_A1175_v1.md#decision-reviewed-twisted-transfer) | Normalization, window estimate (5), kernel generation, exactness and induction at the changed coefficients. |
| [Finding](#finding) | [KLM88](../../literature/pdf/KLM88.pdf#page=1) | Printed p. 675, right Noetherian crossed products and the induction map in Theorem 1.1. |
| [Finding](#finding) | [LS07](../../literature/pdf/LS07--arxiv-v5.pdf#page=7) | Version 5, p. 7, hierarchy and finite subgroup preimages in the proof of Lemma 2.5. |
| [Finding](#finding) | [C1369](../../claims/Yin_C_A1369_v1.md#decision-reviewed-abelian-directions) | Directional fields and agreement (1)–(2), finite extension ring (5). |
| [Finding](#finding) | [C1368](../../claims/Yin_C_A1368_v1.md#decision-reviewed-cyclic-edges) | Cyclic fields, hyperbolic subgroup coefficients, virtually cyclic bounds and finite subgraphs. |
| [Finding](#finding) | [C398](../../claims/Yin_C_A0398_v1.md#decision-reviewed-graph-localization) | Hypothesis (H) and stabilized rank factorization (2). |
| [Finding](#finding) | [C131](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted equation for finite markings when the two closures agree. |
| [Finding](#finding) | [C129](../../claims/Yin_C_A0129_v1.md#decision-parity-certificates) | Semidirect product description in the Klein bottle example. |
