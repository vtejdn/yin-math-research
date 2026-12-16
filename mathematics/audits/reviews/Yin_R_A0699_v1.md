---
author: Yin
---

# Stable finiteness for the HNN extension and its quotient on finite powers

## Finding

At 2026-12-16T05:06 UTC I independently reviewed for Yin the entire [C748 v1 proposal](../../claims/Yin_C_A0748_v1.md#decision-initial) at Git blob `e27ff7b7e8208142d083543a98e6f54f7e3b0750`.
I worked in a separate context and took no part in developing the proof.
I formed my initial findings from the fixed proposal, the relevant [A0008 v2 question](../../tasks/Yin_T_A0008_v2.md#original-question), the rules, necessary upstream mathematics and original sources before consulting earlier independent findings.
I excluded development discussions, drafts and author defenses.

**The argument proves all the stated implications and the necessity assertion at its specified scope.**
For the HNN data the conclusion about \(P\) uses the constructed quotient \(W\).
The conclusions for \(W\) itself use only (1) and the respective ring and quotient hypotheses.
In positive characteristic the implication from stable finiteness on all powers of \(G\) to stable finiteness on one copy of \(W\) and \(P\) requires no negative vanishing.
The equivalence on all powers uses (10).
This gives a transfer of the corresponding prime-field tests for A0008, with (10) at each prime for the equivalence.
There is no conclusion about the determinant bound, evaluation faithfulness or a separating example, and I did not review Task completion.

### Tree actions and ring extensions

The graph map \(a\mapsto(a,\theta(a))\) is injective by the first coordinate, including for trivial \(\theta\).
The relation \(as=sa\theta(a)\) makes the endpoint of the positive edge independent of its representative.
Taking \(N\)-orbits gives the cosets by \(D\) and \(A\) in \(Q\), with the incidences of its tree.
Thus lifting the whole quotient tree leaves no stable letters for \(N\), and the trivial edge stabilizers impose no relations between the vertex groups.
This identifies \(N\) with the free product of the chosen copies of \(G\).
Conjugation by \(P\) sends distinct factors to \(N\)-conjugates of distinct factors.
Their images commute in the restricted direct product, since inner conjugation there preserves each site.
Consequently \(B\) is normal in \(P\) and meets every vertex stabilizer trivially.
The free action gives a free kernel, and the original base provides both the section over \(D\) and the commuting copy \(G_o\).

For a normal subgroup with augmentation ideal \(J\), the kernel ideal of the quotient on group rings has powers \(\bigoplus_t J^a t\) over coset representatives \(t\), by conjugation invariance.
The reverse defect is idempotent and hence belongs entrywise to every such power once it vanishes in the quotient.
[C744 v2](../../claims/Yin_C_A0744_v2.md#separated-powers) gives separation for every free rank by expanding alternating products of differences, with coefficients in the additive group of \(R\).
This also permits replacing one factor at a time in a product.

The characteristic subgroups \(B_j\) lie successively in \(Q_{a-j}\) by restriction of the next quotient map, so the construction reaches \(1\) even for a merely subnormal series.
A finite family of free images separates the distinct labels of any given support in \(B_j/B_{j+1}\).
For \(u\) such images, the tensor product of the quotients by \(J_i^b\) kills augmentation degree \(u(b-1)+1\).
It remains injective on the tensor product of the chosen finite-dimensional subspaces for large \(b\), since the intersections there stabilize at zero.
Tensoring over the field with \(R\) preserves the argument, including for noncommutative \(R\).
Single labels survive augmentation, and \(d=0\) starts with the inclusion \(R\subseteq R[G]\).
This proves the required stable finiteness also for products of the quotients, by adjoining their series successively.

### Tuple tests and the section at a nonempty tuple

The action of \(D\) preserves \(I\setminus\{o\}\) as a set and fixes \(G_o\) pointwise.
Thus \(\pi_o\) is multiplicative, and cancellation of the intermediate representative gives (3).
In the chosen identifications a kernel element contributes its actual site values and a general lift conjugates by its site labels.
In (4) the labels multiply in that order on a free right module, with left coefficient multiplication commuting with all group labels.
At a fixed last label \(b\), the output positions covering the kernel supports distinguish the finitely many kernel elements by right cancellation of the common labels of \(w_b\).
The group basis separates different \(b\)'s even at the same entry.

In (5) injectivity of the tuple prevents an unassigned position from seeing a prescribed site.
The expansion by differences is simultaneous on all subsets because terms using absent positions vanish.
After smaller terms have disappeared, the coefficient at row \(r\), column \(b^{-1}r\) and last label \(b\) determines the coefficient for that full assignment by cancelling a group unit on the right.
Thus only finitely many entries survive at the first possible size.
The empty tuple gives the quotient, and impossible tuples contribute no test.

For nonempty \(T\) the stabilizer lies in a conjugate of \(D\), giving \(\sigma_0\).
The function \(a\) is a homomorphism because the positions are fixed individually.
Conjugation by \(\sigma_0(b)\) sends \(a(b')^{-1}\) to \(a(b)a(b')^{-1}a(b)^{-1}\), so the correction in (6) gives \(a(b')^{-1}a(b)^{-1}\sigma_0(bb')\) in the product.
This proves the section identity without interchanging noncommuting factors.
The corrected section centralizes the selected sites, proving (7).
Transports adjusted at the output positions have trivial labels there, as do the inverse transports in the opposite direction by (3).
They reduce a last label to \(b_r^{-1}bb_{r'}\) and leave the site labels intact.
Orthogonal assignment projections kill mismatched intermediate tuples, while equal transports cancel, giving the matrix homomorphism even for infinite orbits.

### Stabilization and products

The product \(D(X)D(Y)D((YX)^{-1})\) has lower block \(X^{-1}Y^{-1}YX=I\).
The displayed block transvections factor into elementary matrices, which lift across any surjective unital ring map.
Thus an equality of stabilized classes lifts the required block sum after finitely many identity additions.
For the empty tuple, stable finiteness in (2) first makes the image of \(U\) invertible.
Only the class of this image needs a positive multiple in the image of \(K_1\).
For products, field idempotents split by a basis change and field units and group elements lift individually.

At every subsequent size the union of the two finite supports gives a common finite block with no cross terms.
Stable finiteness of the ambient coefficient ring gives the reverse equality there.
For a tuple meeting all factors the product section lifts the differences from the identity.
Multiplicativity preserves the equation \(A+B+AB=0\) and its reverse for these differences, so the two lifted matrices with identity added are mutual inverses.

When a factor is missing, evaluation in (9) is multiplicative because \(e_z\) singles out one row and column at \(T\).
The adjusted lift of each \(b\) is a corner unit commuting with the lifted \(C\).
This lifts the automorphism \((I_j-e)+eb\) in (8) and its inverse, with no simultaneous section required.
For the alternative list the occupied factors lift their whole coefficient ring \(C[L_*]\) by (6)–(7), and lifts in missing factors commute with that ring.
Either list therefore gives the required torsion cokernel.

For a nonempty finite subset \(Y\) of one orbit the transports identify the corner with matrices over the corner at \(z\).
The inverse map recovers entry \((r,r')\) of a corner element \(F\) as \(e_z\lambda(u_r)^{-1}F\lambda(u_{r'})e_z\) by orthogonality.
The two inverse blocks have size \(n|Y|\) over \(C[L]\) after this identification.
Choose a common multiple of the copy numbers for the finitely many blocks, then increase the outer identity size \(a\) until \(a|Y|\) covers each required stabilization.
The extra identities lift, as do permutations of the finite index sets.
Orthogonality allows all blocks to be combined with the identity on the complement, and no other component of size at most \(|T|\) sees a change.
Replacing the pair by \(H^{-1}U,VH\) conjugates the forward product and leaves the reverse product unchanged.
Reverse equality on a stabilized direct sum implies it on each original block.
Finitely many steps suffice separately for each \(S\), so separation requires no bound uniform in \(S\).

### Low degrees and necessity

In [C747 v1](../../claims/Yin_C_A0747_v1.md#statement) the quotient class contains arbitrary free ranks by directed unions, then each \(Q_i\), their product and \(L\) by extensions and subgroups.
Taking \(R=C\) in (ii) gives precisely (8) under rational negative vanishing, with the field calculation sufficient for the empty tuple.
Localization kills the quotient by the listed classes, giving an individual integer multiplier over \(\mathbb Q\) or a power of \(p\) under the stronger vanishing over \(\mathbb Z[1/p]\).
The base inclusions on powers give both converses to the transfers from \(G\).

The HNN quotient retracts onto the infinite cyclic group via its stable letter.
For fixed \(d\ge1\) and \(r\ge2\), the \(d\) base sites and \(r\) missing factors give \(D^d\times Q^r\) with retract \(\mathbb Z^r\).
Retraction preserves (8) with the same \(k[G^d]\).
In [C747 (14)](../../claims/Yin_C_A0747_v1.md#necessity-for-the-proposed-list-of-generators) the first boundary kills the constants and all earlier variables, and the second kills the extended projective class from the last variable.
Surjectivity of the composite forces rational vanishing in degree \(1-r\), covering every negative degree.
This necessity concerns the original list on all powers, without ruling out other lifts or proving any necessity for stable finiteness.

### Independent coverage and source attribution

I checked the relationships and bindings in [R695 v2](Yin_R_A0695_v2.md#finding) and [R698 v1](Yin_R_A0698_v1.md#finding).
Restoring each initial selector and omitting the later decision in memory reproduced both reviewed proposal blobs.
I reuse their unchanged independent coverage for C744 part 1 on free kernels and for C747 parts (ii)–(iii), including their supporting calculation, closure properties and field case.
[C701](../../claims/Yin_C_A0701_v1.md#statement) supplies the comparison with split extensions admitting deletions.
The proof here does not invoke that criterion.

I directly checked and accept [Diekert and Weiß, arXiv:1307.8297v3, pp. 23–24](../../literature/pdf/DW13--arxiv-v3.pdf#page=23), Definition 3.6, Corollary 3.9 and Example 3.12, with the initial edge subgroup \(A\) and terminal subgroup the graph of \(\theta\) in \(P\).
The [cosets and incidence maps on p. 26](../../literature/pdf/DW13--arxiv-v3.pdf#page=26) give both actions without inversions.
[Lemma 3.17 and Theorem 3.19, pp. 29–30](../../literature/pdf/DW13--arxiv-v3.pdf#page=29) apply to the connected tree and its \(N\)-action without a finiteness hypothesis.
[Corollary 3.20, p. 31](../../literature/pdf/DW13--arxiv-v3.pdf#page=31) applies to \(B\).
I checked the stable abelianization convention in [Lück, Section 3.1.1, pp. 120–121](../../literature/pdf/Luc02--book-manuscript.pdf#page=133) and the attribution of the elementary subgroup identity to Whitehead's lemma in [Cohn, Section 7.10, Exercise 7, p. 500](../../literature/pdf/Coh06.pdf#page=524).
The latter holds for arbitrary rings and the required direction is proved locally.
I found no unresolved reliance or known attribution gap within this scope.
I did not re-audit the external proofs or conduct a priority search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0748_v1.md#statement) | All quantifiers, both generation hypotheses, both coefficient regimes and exact necessity scope. |
| [Finding](#finding) | [Free kernel](../../claims/Yin_C_A0748_v1.md#the-free-kernel-and-the-site-groups) | Both trees, quotient (1), free kernel and transfer in separate factors. |
| [Finding](#finding) | [Free quotients](../../claims/Yin_C_A0748_v1.md#subnormal-series-with-free-quotients) | Characteristic series and separated powers for arbitrary free ranks over field algebras. |
| [Finding](#finding) | [Matrix stabilization](../../claims/Yin_C_A0748_v1.md#lifting-a-matrix-after-stabilization) | Commutators, elementary lifts, copy numbers and identity additions. |
| [Finding](#finding) | [Representations](../../claims/Yin_C_A0748_v1.md#representations-on-ordered-tuples) | Labels, coefficient order and separation in (3)–(4). |
| [Finding](#finding) | [Projections](../../claims/Yin_C_A0748_v1.md#adjoining-coordinate-projections) | Simultaneous expansion (5) and finite support. |
| [Finding](#finding) | [Nonempty tuples](../../claims/Yin_C_A0748_v1.md#lifting-all-finite-matrices-on-a-nonempty-tuple) | Adjusted section, commuting lifts and orbit transports in (6)–(7). |
| [Finding](#finding) | [One group](../../claims/Yin_C_A0748_v1.md#normalization-for-one-group) | Initial lift, finite blocks, normalization and recovery of the reverse equality. |
| [Finding](#finding) | [Products](../../claims/Yin_C_A0748_v1.md#lifting-when-some-tuples-are-empty) | Factorwise positions, stable finiteness of coefficient rings, empty and fully occupied tuples. |
| [Finding](#finding) | [Corner](../../claims/Yin_C_A0748_v1.md#the-corner-at-one-tuple) | Surjectivity of (9) and lifting both lists. |
| [Finding](#finding) | [Simultaneous stabilization](../../claims/Yin_C_A0748_v1.md#simultaneous-stabilization) | Matrix corners, common multiples, common outer sizes and orthogonal assembly. |
| [Finding](#finding) | [Low degrees](../../claims/Yin_C_A0748_v1.md#the-low-degree-input) | Positive characteristic, single and all powers, both localizations and necessity for (8). |
| [Finding](#finding) | [Sources](../../claims/Yin_C_A0748_v1.md#source-checks-and-limits) | Editions, conventions, applicability and limits of reliance. |
| [Finding](#finding) | [C744 v2](../../claims/Yin_C_A0744_v2.md#separated-powers) | Normal subgroups and free groups of arbitrary rank. |
| [Finding](#finding) | [C747 v1](../../claims/Yin_C_A0747_v1.md#statement) | Parts (ii)–(iii) with the full coefficient algebra and pointwise stabilizer. |
| [Finding](#finding) | [C747 generators](../../claims/Yin_C_A0747_v1.md#iterating-the-theorem) | Formula (13) with arbitrary projective classes. |
| [Finding](#finding) | [C747 groups and fields](../../claims/Yin_C_A0747_v1.md#free-products-and-field-coefficients) | Arbitrary free ranks, products and field generators. |
| [Finding](#finding) | [C747 necessity](../../claims/Yin_C_A0747_v1.md#necessity-for-the-proposed-list-of-generators) | Retracts and Laurent boundaries (14). |
| [Finding](#finding) | [DW13 presentation](../../literature/pdf/DW13--arxiv-v3.pdf#page=23) | Definition 3.6, Corollary 3.9 and Example 3.12. |
| [Finding](#finding) | [DW13 tree](../../literature/pdf/DW13--arxiv-v3.pdf#page=26) | Cosets, incidence and absence of inversions. |
| [Finding](#finding) | [DW13 action](../../literature/pdf/DW13--arxiv-v3.pdf#page=29) | Lemma 3.17 and Theorem 3.19 for the quotient tree. |
| [Finding](#finding) | [DW13 freeness](../../literature/pdf/DW13--arxiv-v3.pdf#page=31) | Corollary 3.20 for the kernel action. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Prime-field stable finiteness tests only. |
