---
author: Yin
---

# Integral ranks for affine and unipotent actions and for extensions with a free kernel

## Statement

### Actions on finite-dimensional spaces

Throughout let \(Q\) be a torsion-free sofic group satisfying [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract).
For a finite-dimensional complex representation \(V\) use the following [hypothesis from C426](Yin_C_A0426_v1.md#the-polynomial-ring).

* There is a finite invariant filtration of \(V\) such that each successive quotient embeds equivariantly in a finite direct sum of tensor products, each factor having dimension at most four or finite image.

Call this hypothesis (F).
For a rational representation impose it after complexification.
It allows arbitrary finite dimensions for the whole representation.

For \(V=\mathbb Q^d\) with such a rational action, \(G=V\rtimes Q\) is sofic and satisfies complex strong Atiyah.
In the notation of the [Taylor formula](Yin_C_A0427_v1.md#rank-formula), if \(d\ge1\), every \(m\)-by-\(n\) matrix \(A\) over \(\mathbb CG\) has an integer \(l\) with
\[
  0\le l\le\min(m,n),\qquad \operatorname{rk}_G A=l,\qquad
  0\le l-\frac{c_j}{h_j}=O_A((j+1)^{-1}),\qquad
  0\le l-\frac{a_k}{b_k}=O_A(k^{-1}).                         \tag{1}
\]
Here the constants may depend on the representation.
The ranks use the group trace and the unnormalized matrix trace.

Let \(G\to Q\) now be any epimorphism with kernel \(H\).
Assume that for every \(1\ne h\in H\) there is a finite-dimensional rational representation of \(G\) in which \(h\) acts nontrivially, with a \(G\)-invariant rational filtration on whose successive quotients the action factors through \(Q\) and satisfies (F).
Then \(G\) is torsion-free and sofic and satisfies complex strong Atiyah.
In particular, for any rational representations \(W_0,\ldots,W_s\) of \(Q\) satisfying (F), take \(U\) to be the group of all block upper triangular matrices over \(\mathbb Q\) on their direct sum with identity diagonal blocks.
The conclusion holds for \(U\rtimes Q\), with the block diagonal conjugation action.

### The kernel detected by unipotent representations

In an extension
\[
                        1\longrightarrow H\longrightarrow G
                           \longrightarrow Q\longrightarrow1        \tag{2}
\]
suppose the following two conditions hold.

* For each \(1\ne h\in H\) some homomorphism of \(H\) to the upper unitriangular matrices over \(\mathbb Q\) of some finite size detects \(h\).
* \(V_H=\mathbb Q\otimes_{\mathbb Z}H_{\rm ab}\) is finite-dimensional, and the conjugation action of \(Q\) on it satisfies (F).

Then \(G\) is torsion-free and \(\mathbb CG\) is a domain.
The group \(G/Z(H)\) is sofic and satisfies complex strong Atiyah.
If (2) splits or \(Z(H)=1\), then \(G\) itself is sofic and satisfies complex strong Atiyah.
More generally it suffices to have the representations of the preceding paragraph for each nonidentity element of \(Z(H)\).

In particular, **every** extension (2) by a free kernel of rank two, three or four satisfies complex strong Atiyah, with no restriction on the induced action or splitting.
The same is true for larger finite free rank when (F) holds on rational abelianization.
For free rank one the domain assertion holds unconditionally under the standing hypotheses on \(Q\), and the rank assertion holds in the split case.
Also, for \(H\) as in the first condition with finite-dimensional \(V_H\), a subgroup of \(\operatorname{Aut}(H)\) satisfies complex strong Atiyah and is sofic and torsion-free if its image on \(V_H\) is such a \(Q\) and that image acts on \(V_H\) as in (F).

All group conclusions pass to subgroups.
Wherever complex strong Atiyah is established here, the [zero-divisor assertion](../tasks/Yin_T_A0002_v1.md#contract) follows as well, and [the local commutation test](../tasks/Yin_T_A0003_v3.md#contract) can be deleted on every finitely generated subgroup.
The domain conclusion alone is not being used to infer either of the rank or rationality conclusions.

## Argument

### Operations on the representations

Hypothesis (F) passes to subrepresentations by intersecting with the filtration.
It passes to quotients as well.
Indeed if \(K\subset W\) has dimension \(a\), wedging a lift with a top exterior vector of \(K\) gives the equivariant injection
\[
      W/K\ \longrightarrow\
       \bigwedge^{a+1} W\otimes(\bigwedge^a K)^*.
\]
A vector outside \(K\) gives a nonzero wedge, proving injectivity.
Apply this construction to the successive quotients of the induced filtration, each of which is a quotient of one of the original layers.
Exterior powers embed by antisymmetrization into tensor powers, and the inverse determinant character is one-dimensional.
Each resulting layer therefore has the required embedding.
Here and below finitely many vectors in a tensor product use only finitely many factor vectors, so even for a finite-image factor one may take their finite-dimensional invariant span.

Direct sums, pullbacks by group homomorphisms and extensions of representations preserve (F), by using the indicated filtrations and concatenating them for extensions.
For tensor products filter first in one argument and then on the layers in the other.
The tensor products of the embeddings remain injective and distribute over sums.
Duals also satisfy (F), since for \(b=\dim W>0\),
\[
                     W^*\simeq\bigwedge^{b-1}W\otimes(\det W)^*
\]
by the perfect wedge pairing.
The zero representation is allowed throughout.

### Homogeneous images of the Taylor matrices

Write \(D=D(Q)\), a division ring by the [division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface).
Use [C426](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) with \(V_{\mathbb C}\), and write \(S=S_D(V_{\mathbb C})\), \(S_j=\operatorname{Sym}^j(V_{\mathbb C})\otimes D\) in its grading.
Then \(S\) is a domain, and multiplying a monomial of degree \(j\) on the left by \(g\in Q\) applies \(\operatorname{Sym}^j\rho(g)\) and leaves \(g\) on the right.
The monomials form a right \(D\)-basis.
For \(d=0\) the group is \(Q\), so henceforth \(d\ge1\).

Write \(S_{<k}=S/\bigoplus_{j\ge k}S_j\).
In the coordinates \(T_i=\log(1+z_i)\) of [C427](Yin_C_A0427_v1.md#two-finite-matrices-at-each-order), the Taylor matrix \(\theta_k(A)\) over \(D\) is exactly multiplication on columns over \(S_{<k}\) by the image of \(A\) under
\[
              (a,g)\longmapsto
                     \exp\Big(\sum_i a_i T_i\Big) g .
\]
This follows term by term from the preceding multiplication rule.
The change of basis is over \(\mathbb Q\), and the truncated exponential is a polynomial.
For a matrix over \(\mathbb CQ\) its regular rank equals its rank over \(D\), by elimination over \(D\) inside the affiliated algebra.
Thus \(a_k\) is the right \(D\)-dimension of this image.

Let \(I_j\subset S_j^m\) be the space of degree \(j\) outputs in the order \(j+1\) image having all lower output degrees zero.
Projection of that image onto the order \(j\) image is surjective by lifting inputs.
With zero image at order zero, it follows that
\[
                     \dim_D I_j=c_j=a_{j+1}-a_j .
\]
Moreover \(I=\bigoplus_{j\ge0} I_j\) is a graded right \(S\)-submodule of \(S^m\).
For \(u\in I_j\) lift its input to order \(j+t+1\) and multiply the lifted input on the right by \(v\in S_t\).
By associativity, the new output has no terms below \(j+t\) and has term \(uv\) there.
This verification needs only the indicated finite truncations.

Project \(I\) onto its first coordinate and then repeat with the kernel in the remaining coordinates.
At each step a nonzero image is a graded right ideal \(J\subset S\).
For any nonzero homogeneous element \(p\in J\) of degree \(t\), left multiplication by \(p\) injects \(S_{j-t}\) into \(J_j\), since \(S\) is a domain.
With \(h_i=0\) for \(i<0\), this gives
\[
    h_{j-t}\le\dim_D J_j\le h_j,\qquad
          h_j=\binom{j+d-1}{d-1}.
\]
Count the nonzero images as \(l\), choosing one such \(t_i\) for each.
By dimension additivity in degree \(j\),
\[
       \sum_{i=1}^{l} h_{j-t_i}\le c_j\le l h_j,\qquad
       \sum_{i=1}^{l} b_{k-t_i}\le a_k\le l b_k,                 \tag{3}
\]
where \(b_k=\binom{k+d-1}d\) for \(k\ge1\) and \(b_k=0\) otherwise.
For each fixed shift the binomial ratios tend to one with the errors in (1), including eventual equality for the \(h_j\) when \(d=1\).
Now [C427](Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks) identifies the second limit with the regular rank of \(A\).
This gives (1) and also \(l\le n\).
Soficity follows from the [permutation models there](Yin_C_A0427_v1.md#argument) on the subgroup generated by each finite set of labels and the corresponding translations.
Torsion-freeness follows from that of the additive kernel and \(Q\).

### Block triangular groups and separation of the kernel

For the block group \(U\rtimes Q\) argue by induction on the number of blocks, starting with \(Q\).
Deleting the first block row and column has a splitting and additive kernel
\[
           \operatorname{Hom}_{\mathbb Q}
                    (W_1\oplus\cdots\oplus W_s,W_0).
\]
If a remaining group element has image \(g\in Q\) and acts on the tail by \(P\) (the triangular part times the diagonal part), the action on the kernel is \(X\mapsto\rho_0(g) X P^{-1}\).
This is conjugation by the block diagonal lift with entries \(\rho_0(g),P\).
The tail has a filtration with factors \(W_i\) pulled back from \(Q\).
The preceding operations on representations give (F) for the action on the additive kernel.
The induction hypothesis on the remaining group and (1) prove the assertion for \(U\rtimes Q\).

For a representation as in the separation hypothesis choose a rational splitting of its filtration as vector spaces, listing the subspaces of the flag first.
Let \(M(x)\) be its upper triangular block matrix and let \(\delta(g)\) be the block diagonal action of \(g\in Q\) on the successive quotients.
For \(x\) over \(g\), the map
\[
              x\longmapsto (M(x)\delta(g)^{-1},g)
\]
is a homomorphism to \(U\rtimes Q\) by the conjugation rule.
It detects every element outside \(H\), and detects the chosen \(h\) inside \(H\).
Finite direct sums of these representations, with concatenated filtrations, give one such homomorphism for each finite list.
A trivial representation suffices for an empty list in \(H\).

The target groups are torsion-free, so \(G\) is as well.
Subgroups of the targets are sofic by restricting the finite approximation tests, and have the same regular ranks on supported matrices by [the subgroup representation](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
For each finite marking in \(G\) take the images of its generated subgroup under homomorphisms detecting all nonidentity words of lengths up to \(j\), with \(j\to\infty\).
Their marked limit is the original subgroup.
Taking a finite approximation accurate on each successive ball also gives soficity of the limit.
By [JZ19, Corollary 1.4](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions), the complex regular ranks of fixed word matrices converge.
The ranks are integers at each stage, so the limits are integers.
This proves the separation assertion for arbitrary \(G\) since any matrix has finite support.

### Conjugation and affine actions on the group algebra

Write \(\mathfrak a\) for the augmentation ideal of \(\mathbb QH\), and put \(B_k=\mathbb QH/\mathfrak a^k\) for \(k\ge1\).
The maps \(H\to B_k^\times\) separate elements.
Indeed any separating unitriangular representation of size \(k\) annihilates \(\mathfrak a^k\) on its linear extension, since \(\mathfrak a\) maps to strictly upper triangular matrices.
Unitriangular matrices over \(\mathbb Q\) are torsion-free, since under positive powers the entries on the first occupied diagonal above the main one are multiplied by the exponent.
Thus \(H\) and \(G\) are torsion-free.

For each \(j\ge1\) multiplication gives a surjection
\[
               V_H^{\otimes j}\ \longrightarrow\
                                \mathfrak a^j/\mathfrak a^{j+1}.   \tag{4}
\]
Indeed \(h-1\) modulo \(\mathfrak a^2\) identifies with the abelianization class of \(h\) by the [first moment calculation](Yin_C_A0425_v1.md#the-first-moment-on-the-kernel-of-a-group-quotient), valid verbatim over \(\mathbb Q\).
Products of \(j\) elements of \(\mathfrak a\) span \(\mathfrak a^j\), and changing one factor by an element of \(\mathfrak a^2\) does not affect the displayed image.
In degree zero the quotient is trivial as a representation and one-dimensional.
It follows that each \(B_k\) is finite-dimensional, even without finite generation of \(H\).
The powers of \(\mathfrak a\) give its invariant filtration for the conjugation action of \(G\).
On its layers (4) is equivariant, inner automorphisms of \(H\) are trivial, and (F) holds over \(Q\).

For \(h\in H\setminus Z(H)\) choose \(u\in H\) with \(huh^{-1}\ne u\).
Their images differ in some \(B_k\), so conjugation detects \(h\).
It factors through \(G/Z(H)\) on every \(B_k\), since \(Z(H)\) centralizes \(H\) and is normal in \(G\).
Applying the separation assertion gives the rank and soficity result for \(G/Z(H)\), and also for \(G\) if the stated additional representations detect \(Z(H)\).
When \(G=H\rtimes Q\), use instead the action of \((h,g)\) on \(B_k\) by the automorphism induced by \(g\) followed by left multiplication by \(h\).
This is a representation with the same actions on the layers because \(h-1\in\mathfrak a\).
It detects any given nonidentity \(h\) for some \(k\) by evaluation on the unit.

For the indicated subgroup of \(\operatorname{Aut}(H)\), use the automorphism actions on the \(B_k\).
Their filtration quotients have exactly the required form by (4).
Every nonidentity automorphism changes some \(u\in H\), a difference visible in some \(B_k\).
This proves the assertion by the same separation result.
For a free kernel the [truncated series representations](Yin_C_A0393_v1.md#the-passage-to-free-groups-and-other-separated-groups) provide the first condition.
In rank at least two the center is trivial, since the centralizer of a basis element consists of its powers by reduced words and the cyclic groups of two basis elements intersect trivially.
In ranks up to four (F) is automatic.

### The residual central subgroup and finite zero products

It remains to prove the domain assertion without requiring additional representations of the center.
Set \(A=Z(H)\) and \(P=G/A\).
The group \(P\) has all three properties required of \(Q\) in the affine result.
In \(B_k\) form the maps
\[
             L_k:A\longrightarrow\mathfrak a/\mathfrak a^k,
                  \qquad z\longmapsto
             \sum_{i=1}^{k-1}(-1)^{i+1}(z-1)^i/i .
\]
They are additive on products, since the commuting nilpotent differences satisfy the truncated logarithm identity, and they separate elements of \(A\) by the truncated exponential inverse and separation on \(B_k\).
The maps are \(P\)-equivariant for conjugation.
Write \(A_k=L_k(A)\), \(N_k=\ker L_k\lhd G\).
The rational span of \(A_k\) in \(B_k\) is a \(P\)-subrepresentation satisfying (F), by the preceding filtration pulled back from \(Q\) on its layers.
It identifies with \(\mathbb Q\otimes_{\mathbb Z}A_k\), since a rational relation can be cleared to an integer one.

Use the extension of \(P\) by the torsion-free abelian group \(A_k\) given by \(G/N_k\).
The [leading term rule (11)–(12) of C425](Yin_C_A0425_v1.md#leading-terms-for-an-abelian-kernel) takes a zero product with both factors nonzero in \(\mathbb C[G/N_k]\) to such a product in
\[
                  \operatorname{Sym}(\mathbb C\otimes_{\mathbb Z} A_k)
                                      \rtimes P .
\]
The rule keeps the action of \(P\) and takes only the constant term of the factor from multiplying section representatives.
By [C426](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) this last ring is a domain.
Thus every \(\mathbb C[G/N_k]\) is a domain.
Since \(N_k\) decrease to the identity, the supports of two given nonzero factors inject into some \(G/N_k\).
This precludes a zero product in \(\mathbb CG\).
No assertion of rank convergence from these last quotients is required.

For every group for which we obtained integral ranks, [the division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) embeds the complex group algebra in its affiliated division ring.
The [unrestricted commutator criterion](Yin_C_A0131_v1.md#which-rationality-is-detected) now gives the stated deletion result on any finite marking of a finitely generated subgroup.

### An example with two incompatible prime orders

The triangular construction permits actions of infinite image even when a nonidentity element is killed by every homomorphism to every pro-\(p\) group, with \(p\) allowed to vary.
Use [the principal group \(Q=\Gamma(3)\) in \({\rm SL}_3(\mathbb Z)\)](../ledger/Yin_L_A0001_v2.md#the-containing-pro-three-group), which has the required torsion and rank properties and is sofic by reduction modulo powers of three.
For \(l=2,5\) write \(S_l\) for its finite image modulo \(l\), acted on by left translation.
Take
\[
                   W_0=\mathbb Q[S_2],\qquad W_1=\mathbb Q^3,
                    \qquad W_2=\mathbb Q[S_5],
\]
with the natural middle action.
Use the subgroup of the resulting \(U\rtimes Q\) with integral upper blocks.
The inverse diagonal action preserves this lattice as well.
The action on the block \((0,1)\) has infinite image, as is already seen on the even powers \(q^{2n}\), \(n\ge1\), of \(q=I+3E_{12}\) acting trivially on \(S_2\) but with distinct matrices on the middle dual space.

Write \(e_s\) for a permutation basis vector and \(e_3\) for the third standard vector in the middle block, with stars for the dual basis.
Let \(x,y\) be the identity with respective single off-diagonal blocks
\[
                     e_s e_3^*\ \text{ in }(0,1),\qquad
                     e_3 e_t^*\ \text{ in }(1,2)
                    \quad(s\in S_2,\ t\in S_5).
\]
The orbits under conjugation by \(q\) have sizes two and five respectively, since \(q\) fixes \(e_3,e_3^*\) and has reduction of order \(l\) modulo \(l\).
In any finite \(p\)-group image their orbit sizes also divide a power of \(p\), so at least one of \(x(qxq^{-1})^{-1}\) and \(y(qyq^{-1})^{-1}\) becomes trivial.
Their commutator, in the order \(aba^{-1}b^{-1}\), has sole nonidentity block
\[
                        (e_s-e_{qs})(e_t^*-e_{qt}^*)\ne0
                                     \quad\text{in }(0,2).
\]
It therefore survives in the constructed group and is killed by any homomorphism into a pro-\(p\) group, by projection to its finite \(p\)-group quotients.
This example only distinguishes the direct use of such separating maps.
It makes no assertion about other possible proofs of its integrality.

## Assessment history

### Decision unipotent-extensions

| Field | Value |
| --- | --- |
| date | 2026-12-13T03:25 |
| status | open |
| reason | The passage from Taylor ranks to integers and all consequences for extensions and their centers await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All group and representation hypotheses, (1), the assertions for (2), automorphisms, subgroups, zero products and deletion. |
| argument | [Proof](#argument) | Whole proof including (3)–(4), all separation and filtration arguments, the general central subgroup and the final example. |
| dependency | [Twisted polynomial domain](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Graded domain with right coefficients in the division ring under (F) and its group algebra part. |
| dependency | [Taylor formula](Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks) | Ranks of the truncations, the normalized limit for the full semidirect product and its sofic models. |
| dependency | [First and leading terms](Yin_C_A0425_v1.md#decision-first-order-tests) | The first augmentation quotient and (11)–(12) for the possibly nonsplit abelian extension. |
| dependency | [Separated free groups](Yin_C_A0393_v1.md#decision-reviewed-permutation-products) | Unitriangular representations of a free group. |
| dependency | [Sofic rank approximation](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Corollary 1.4 for limits of the finitely marked images. |
| dependency | [Subgroup representation](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of actual regular ranks. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) with complex coefficients. |
| dependency | [The unrestricted equation](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Deletion on finitely generated torsion-free groups satisfying complex strong Atiyah. |
| dependency | [Congruence group](../ledger/Yin_L_A0001_v2.md#the-containing-pro-three-group) | The example with natural degree three action, including its torsion and integrality hypotheses. |

### Decision reviewed-unipotent-extensions

| Field | Value |
| --- | --- |
| date | 2026-12-13T03:32 |
| status | proved |
| reason | The independent review verifies the homogeneous right module count, all extension and subgroup conclusions and the exact distinction between the central and split cases. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All group and representation hypotheses, (1), the assertions for (2), automorphisms, subgroups, zero products and deletion. |
| argument | [Proof](#argument) | Whole proof including (3)–(4), all separation and filtration arguments, the general central subgroup and the final example. |
| dependency | [Twisted polynomial domain](Yin_C_A0426_v1.md#decision-reviewed-twisted-polynomials) | Graded domain with right coefficients in the division ring under (F) and its group algebra part. |
| dependency | [Taylor formula](Yin_C_A0427_v1.md#decision-reviewed-taylor-ranks) | Ranks of the truncations, the normalized limit for the full semidirect product and its sofic models. |
| dependency | [First and leading terms](Yin_C_A0425_v1.md#decision-reviewed-first-order-tests) | The first augmentation quotient and (11)–(12) for the possibly nonsplit abelian extension. |
| dependency | [Separated free groups](Yin_C_A0393_v1.md#decision-reviewed-permutation-products) | Unitriangular representations of a free group. |
| dependency | [Sofic rank approximation](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Corollary 1.4 for limits of the finitely marked images. |
| dependency | [Subgroup representation](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) | Preservation of actual regular ranks. |
| dependency | [Division criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | LL18 Theorem 2.3(3) with complex coefficients. |
| dependency | [The unrestricted equation](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Deletion on finitely generated torsion-free groups satisfying complex strong Atiyah. |
| dependency | [Congruence group](../ledger/Yin_L_A0001_v2.md#the-containing-pro-three-group) | The example with natural degree three action, including its torsion and integrality hypotheses. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0370_v1.md#unipotent-extensions) | All assertions, all proof branches, example, scope and inputs including both first-order decisions. |

## Current assessment

[Selected decision](#decision-reviewed-unipotent-extensions)
