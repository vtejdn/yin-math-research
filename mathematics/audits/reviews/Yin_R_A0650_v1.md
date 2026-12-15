---
author: Yin
---

# Independent review of recovery from three copies over a subgroup

## Finding

At 2026-12-15T22:49 UTC I completed the mathematical inspection for Yin of the [C699 v1 candidate](../../claims/Yin_C_A0699_v1.md#decision-initial) of 2026-12-15T22:37 UTC, Git blob `7aaf3953adf16d8a10ea6190ee866fee295b6ca7`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed input and scope without drafts, development dialogue, author defenses or prior verdicts.
I formed and reported my first findings from the candidate, the [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) and [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) contracts and the necessary mathematical inputs before consulting the earlier independent findings.
I then checked their bindings at the unchanged scopes used below and compared the indicated original passages.

**All three assertions hold with the stated subgroup gap, including the endpoint and sharpness in (2), and the gap follows in both classes under the respective spectral hypothesis.**
The conclusion about the regular closure in a larger group leaves open membership in the original division closure, even for an infinite cyclic subgroup.
The proof gives a consequence of individual determinant class and establishes no lower bound for general integral matrices.
This finding makes no Task completion assessment.

### Disjoint lists and three projections

I checked the operations of C417 with [R359](Yin_R_A0359_v1.md#rank-filtrations).
Right cosets give copies of the smaller left regular representation, preserving supports, relative inverses and the trace at the identity.
Conjugation stability makes the initial group ring a star subring.
Matrix relative inverses therefore remain in its regular closure, and the three terms of C417 (8) give rank continuity over any such field.
For increasing projections the rank distance to their join is the trace difference, so normality gives the asserted closure under joins.

For (4) the permutation argument in [R488](Yin_R_A0488_v1.md#finding) uses only reduced words and square summability entrywise.
A word outside \(H\) moves into infinitely many mutually disjoint sets of factors, whose subgroups meet in \(H\).
Every permutation fixes each projection over \(M_H\).
For such a projection \(U\), faithfulness on the compression by its complement gives \(B\le U\) exactly when \(s(\mathbb E_H B)\le U\).
Thus the invariant join is the expected support even for nonabelian \(H\).
For an input using the entire countable family, embed that family as one block in the amalgam of countably many such families.
Flattening the two indices gives an isomorphism fixing \(H\), so the resulting support lies over (1) in the original group.
This reasoning never requires an unused infinite set of indices in the original input.

On the range of \(Q\), the kernel of \(1-A_i\) is \(A_i\wedge Q\), so the restricted row has rank \(\operatorname{tr}Q-\operatorname{tr}(A_i\wedge Q)\).
Substitution into [C7 v13 (4) as checked in R20 v13](Yin_R_A0020_v13.md#whole-finding) gives (5) with the diagonal sum trace.
A nonzero meet would have expected support of trace at least \(\gamma\), forcing its own trace to be at most zero.
Induction applies to the join on any preceding list since the union of its indices is disjoint from the next list.
This includes equality in the bound and the degenerate amalgam \(G=H\).

The two defects have traces \(\operatorname{tr}P-\operatorname{tr}(P\wedge D_i)\) and \(\operatorname{tr}D_i-\operatorname{tr}(P\wedge D_i)\).
The common range and the common kernel give the kernel of \(P-D_i\), verifying the sum of the defects.
If \(\operatorname{tr}L_i\le\gamma/2\) for each \(i\), the \((1-P)\)-component of every vector in two ranges vanishes by (5).
Inside \(P\) the complement of each pairwise meet is then the join of the corresponding \(F_i\).
If \(\operatorname{tr}F_i\le\gamma/3\) for each \(i\), the triple join and all pairwise joins of the \(F_i\) have additive traces.
By the dimension formula \((F_1\vee F_2)\wedge(F_2\vee F_3)\) has trace \(\operatorname{tr}F_2\) and contains \(F_2\).
The latter meets \(F_3\vee F_1\) trivially, proving (2).
For \(H\) trivial, (1) consists of scalars and the trace gap is one.
In a cyclic group of order \(a\), each character projection has trace \(1/a\), so any rational loss \(1/3<\delta<1/2\) is realizable by choosing \(a\) divisible by its denominator.
The complementary pairs have additive traces \(2\delta<1\), so the three meets span trace at most \(3(1-2\delta)<1\) for rational \(\delta\) arbitrarily close to \(1/3\) from above.

### Affiliated inputs and numbers of copies

The graph calculation uses right affiliated columns as in [R459](Yin_R_A0459_v1.md#finding).
The column \(\binom{I_b}{f}\) has a left inverse selecting the first block.
In the affiliated module the graph intersection projects bijectively to \(\ker(f-g)\), with inverse \(x\mapsto(x,fx)\) there.
The first coordinate map on the intersection thus has right support the meet of the two graph projections and left support the kernel projection of \(f-g\).
Polar decomposition gives equality of their traces even for unbounded \(f,g\).
Hence both one-sided defects equal \(\operatorname{rk}(f-g)\), so the approximation in part 2 meets both bounds even when its graph distance is \(2\gamma/3\).
The recovered projection has invertible affiliated upper left block and taking its relative inverse on the right of the lower left block recovers \(f\) over \(K\).

Each expression in the actual regular closure uses finitely many copies.
For an approximation in the countable amalgam the three finite lists extend to a partition into three infinite lists.
Relabeling onto each list fixes the target over \(H\), and the countable version of (4) just proved puts every required expected support over (1).
The recovered element thus belongs to the actual regular closure, giving equality since this closure lies in its rank closure.
In the extension by \(u\), successive different indices contribute nonzero powers of \(u\) between syllables outside \(H\).
The reduced word survives, and adjoining \(u\) to generators of \(G\) suffices even for infinitely generated \(H\).

For (6), \(A=0\) gives \(V=0\) directly.
Otherwise \(AU=0\) forces \(U\mathbb E_H(A)U=0\), impossible for nonzero \(U\le V\).
If \(J_n=V\), the stack restricted to \(U\) is injective there and all row ranks coincide by permutation, giving \(\operatorname{tr}U\le n\operatorname{rk}(AU)\).
Conversely (4) places \(Q_n\) over (1), and \(B_n\le Q_n\le V\).
The common kernel of the rows \(A_iQ_n\) is \(1-Q_n+B_n\), whose expectation has full support.
Every substack retains full expected kernel support by inclusion, so C7 (4) adds the two ranks at every split, including unequal output sizes.
Thus \(n\operatorname{rk}(AQ_n)=\operatorname{tr}Q_n-\operatorname{tr}B_n\), including \(n=1\).
Every positive defect violates the proposed threshold at \(U=Q_n\).

For finiteness the two defects at size \(m\) belong to separate infinite lists, since (4) supplies \(V\) in each.
Normality permits their traces to be at most \(\gamma/2\).
Their meet is \(V-J_{2m}\) and vanishes by (5).
The finite join uses only the original \(2m\) copies.
When \(\operatorname{tr}V=\gamma\), every eligible nonzero \(U\) equals \(V\) by the gap applied to \(V-U\).
Then \(AV=A\), giving the ceiling in part 3 and exactly \(a\) copies for the cyclic averaging projection of trace \(1/a\) at matrix size one.

### The subgroup gap

I checked [R645](Yin_R_A0645_v1.md#finding) for the implication from C694 (8) to Fourier vanishing in both classes.
The quantifier in (8) concerns injective positive integral Gram matrices on finitely generated members.
A commuting projection with nonzero pairing can live on an arbitrary member, since C694 supplies a finitely generated witness with a positive lower bound on \(j b_B(2^{-j})\).
Individual finiteness implies (8) since the integral on \([2^{-j},2^{-j/2}]\) tends to zero and dominates \(j(\log 2)b_B(2^{-j})/2\).
Every torsion element in a finite subamalgam is conjugate into a vertex, since powers of a cyclically reduced word of length at least two stay reduced.
Every word uses finitely many factors, so the countable amalgams preserve torsion-freeness as required.

A scalar projection over the intersection for \(L\) commutes with every member of \(L\).
All nonidentity Fourier coefficients vanish by infinite order, leaving only a scalar projection.
The support and relative inverse of each element belong to both rings, so every nonzero element has full support and its inverse in the intersection.
Over this field the diagonal sum of an idempotent is an integer by a basis of image and kernel.

I checked the adaptation of the last-column argument in [R491](Yin_R_A0491_v1.md#finding) directly.
The subgroup \(L\) need not be normal.
The left cosets give orthogonal right \(L\)-modules, with \(\mathbb E_L(h_i^{-1}h_j)=\delta_{ij}\).
Expanding \(b=\sum h_i b_i\) therefore gives the stated Gram matrix with lower right entry \(w^*w\).
For any projection over \(M_L\), vanishing of the compression of the expected Gram matrix is equivalent by faithfulness to vanishing before expectation, hence also for the support of the Gram matrix.
This justifies applying (4) to the support and puts \(C\) over the single field for the enlarged group \(J\).
The Gram matrix is the product of \([I_s,w]^*\) and \([I_s,w]\), so the last column of its kernel projection is \(\binom{-w}{1}(1+w^*w)^{-1}\).
Division by the last entry recovers all coefficients in that field.
Applying this to \(P_{ab}h_j\) gives the matrix of \(P\) under the orthogonal coset decomposition.
Each diagonal coset contributes \(\operatorname{tr}P\) by trace preservation and traciality.
The resulting integer \(s\operatorname{tr}P\) proves the asserted gap, including \(s=1\).

### Source coverage and comparisons

The earlier [C150 variational formula](../../claims/Yin_C_A0150_v1.md#statement), checked in [R170](Yin_R_A0170_v1.md#free-copies), already gives (7) at the maximizing projection among all edge projections.
C699 proves the identity directly and uses (4) to restrict (6) to projections over (1), then proves finiteness under the subgroup gap.
This identifies the earlier result for attribution, without adding a premise.
I also confirmed with [R304 v7](Yin_R_A0304_v7.md#whole-finding) that C377 v7 used the trace grid on the ambient enlarged group to bound successive increases.

I found no unresolved source dependency.
I checked the following primary passages for these uses and accepted the established inputs without a new full audit of their proofs.

* [Anantharaman and Popa, author draft, Proposition 2.4.5, p. 37](../../literature/pdf/AP18.pdf#page=43), [Theorem 7.2.8, pp. 105–106](../../literature/pdf/AP18.pdf#page=111) and [Theorem 9.1.2 and Remark 9.1.3, p. 140](../../literature/pdf/AP18.pdf#page=146) give projection comparison, affiliated operations and the faithful expectation for general tracial algebras.
* [Jaikin-Zapirain, journal pp. 476–479](../../literature/pdf/JZ19.pdf#page=13), §§3.1–3.4 and Propositions 3.2 and 3.4, give matrix regularity, relative inverses and finite iteration.
  The abstract ring results apply with the inherited positive definite involution even beyond the countability assumption of the group example.
* [Diekert and Weiß, arXiv v3, pp. 23–25](../../literature/pdf/DW13--arxiv-v3.pdf#page=23), Proposition 3.7, Corollary 3.9, Example 3.11 and Remark 3.13(ii), justify the vertex inclusions and survival of reduced paths.
* [Belinschi, Bercovici and Liu, arXiv v2, pp. 6–8](../../literature/pdf/BBL21--arxiv-v2.pdf#page=6), Theorems 3.2 and 3.5(vii), apply in C7 at zero to the free complementary projections with normalized trace and invertible expected kernel.
  I checked the [preprint corrections](../literature/BBL21/Yin_U001.md#trace-calculation-in-the-preprint), including the sign of \(X_j-b_j\) in the factorization and the trace sum from (iv) and (v).
  Bimodularity forces the shifts to vanish, since they annihilate the meet and its expectation has a bounded inverse.
  Under full support alone C7 first adjoins the same low spectral cut to both projections, bounding the expected meet below by half the cutoff while the trace cost tends to zero.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0699_v1.md#decision-initial) | Fixed input at the stated blob and all declared dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0699_v1.md#statement) | All group, coefficient and matrix quantifiers, the gap, (2) and (3), finite recovery and both spectral cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0699_v1.md#argument) | Whole proof, including both list cardinalities, sharpness, affiliated graphs and the extension by one generator. |
| [Finding](#finding) | [Expected support](../../claims/Yin_C_A0699_v1.md#how-many-copies-recover-an-expected-support) | Both directions of (6), identity (7), finite attainment, minimal trace and absence of a uniform bound. |
| [Finding](#finding) | [Subgroup gap](../../claims/Yin_C_A0699_v1.md#the-gap-on-a-virtually-abelian-subgroup) | The commutative field, extraction without normality and multiplication of trace by the index. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity, subgroup embeddings and projection operations over conjugation-stable fields. |
| [Finding](#finding) | [C417 distance](../../claims/Yin_C_A0417_v1.md#two-copies-give-the-closest-subgroup-subspace) | Kernel and trace formula for differences of projections. |
| [Finding](#finding) | [C545](../../claims/Yin_C_A0545_v1.md#the-expected-support-over-an-abelian-subgroup) | Permutation-invariant join, faithfulness and integer trace over a field. |
| [Finding](#finding) | [C545 normal form](../../claims/Yin_C_A0545_v1.md#conditional-trace-of-the-meet) | Disjoint lists, amalgamated freeness and torsion. |
| [Finding](#finding) | [C7 v13](../../claims/Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Identity (4) with arbitrary base, unequal output sizes and unrestricted expected support. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Graph as a right affiliated module and its support. |
| [Finding](#finding) | [C694](../../claims/Yin_C_A0694_v1.md#statement) | Fourier vanishing at infinite-order elements under (8) in both group classes. |
| [Finding](#finding) | [C548](../../claims/Yin_C_A0548_v1.md#a-rational-equation-at-every-period) | Extraction by the last column of a kernel projection. |
| [Finding](#finding) | [C377 v7](../../claims/Yin_C_A0377_v7.md#recovering-the-support-of-an-edge-expectation-in-a-larger-graph) | Comparison with the ambient trace grid. |
| [Finding](#finding) | [C150](../../claims/Yin_C_A0150_v1.md#statement) | Attribution for the defect identity at the maximizing edge projection. |
