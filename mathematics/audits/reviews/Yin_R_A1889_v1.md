---
author: Yin
---

# Independent review of local uniqueness and deletion of a movable term

## Finding

At 2026-12-26T08:24 UTC I independently verified the full [statement](../../claims/Yin_C_A1924_v1.md#statement) and [argument](../../claims/Yin_C_A1924_v1.md#argument) of C1924 v1 for Yin.
I worked in an isolated agent context and took no part in developing the proof.
I formed my findings from the fixed mathematics, the [original question](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary mathematical inputs, without development dialogue, drafts or prior review conclusions.
I then checked the selected dependency decisions and the scope and bindings of their reviews.
The proof is correct at the stated scope, including the three final projection assertions.
The number of auxiliary equations depends on the solution, and the argument leaves complete deletion of the local test open.

### The fixed witnesses

In the trace pairing, precomposition by right multiplication by \(g\) takes the second factor \(r\) to \(gr\).
Thus the minus sign in the normalized tensors gives \(\delta u\) in (2), and independence of the second factors in each minimal decomposition gives exactly the normalized ranges.
The isomorphism \(E\to sE\) respects the relevant translations.
Left clearing the images of a basis preserves nonvanishing and gives a map into \(H\) which extends by zero on \((sE)^\perp\).
Conversely a test operator restricted to \(sE\) gives the affiliated map by precomposition.
Contraction of (2) puts \(u\) in \(E\), and multiplication after application of the map kills every boundary, forcing \(\phi(u)=0\).

Prefixing zero to a row annihilating \(F_0\) gives exactly the consistent values on the basis of \(E\).
Vanishing on \(V\) forces vanishing on all its first translates, so the image complement \(I-F_0F_0^{[-1]}\) has every row zero.
This proves the required surjectivity even when the residual target has dimension zero.
After matching the other coordinates, multiplication sends the discrepancy \(1\otimes z\) to \(z\) and kills both sides, proving (3).
In reverse, the same multiplication after a local map forces vanishing on each basis vector.
The range restriction in (4) fixes precisely the first tensor space after division by \(s\).
For \(v_2=u\), precomposition by left multiplication by \(h_0\) replaces \(t\) by \(th_0\) and preserves the ranges since \(h_0H\) is dense and the outputs have finite rank.
For existence, both positive inequalities for \(c\) bound the two outer products for every listed factor.
Left and right multiplication by \(c\) are invertible on \(U\), so the new tensors have the original ranks and give the prescribed space \(cV\).
The prescribed-space criterion applies in both directions, including the empty marking.
Restricting the second factors to \(V\) is stronger on a free basis, since for \(xyx\) the unique representation of \(\delta(xy)\) requires \(y\) outside the span of \(1,x,xy\).

### Three minima

The identity \(Bw=0\) recovers the first column from the rest.
For \(e=e_1\), the differences between solutions of \(lB'=e^*\) are exactly the rows fixed by \(P\).
The relative inverse of \(Pe_i\) gives all of \(Up_i\) in coordinate \(i\).
For \(t\in U\) the adjoint of the remaining equations gives
\[
 E_i e t=0
 \quad\Longleftrightarrow\quad t^*l_i\in Up_i
 \quad\Longleftrightarrow\quad y_i^*t=0 .
\]
Hence \(E_i e\) has right support \(q_i\), and orthogonal projection off the image of \(A_i\) gives (5) with the unnormalized matrix trace.
At minimum total rank \(y_i=0\) would allow deletion after clearing.
At a movable position its rank is at most \(1-\tau(p_i)<1\).
The prescribed-list construction with \(\alpha=e\) has first factor \(-e^*E_i e\) of support \(q_i\) and second factor \((1-q_i)t'\).
The indicated outer inverses give \(q_i\otimes(1-q_i)\), and reversing a label costs no additional term.

A nonzero local restriction changes at least one coordinate since \(1,l_i\) span \(V\).
After orienting each inverse pair, dependence of the right factors at one label would shorten the original solution by combining first factors at that representative.
Thus the homogeneous tuple obtained from the local map survives orientation and clearing.
On a freely generating set every block between two left cosets would vanish by free homogeneous injectivity.
The identity cannot occur at a minimum and a single remaining generator has infinite order, so at least two distinct labels up to inversion are necessary.
If every deletion excludes rank one, all \(Pe_i\) vanish and \(B'\) has full row rank.
Adjoint reversal changes both boundary signs and inverts the labels.
It preserves minimality and the exclusion, giving the other dimension bound.
Factoring the complex tensor of rank two through \(2k\) coordinates gives \(a+b\le 2k+2\), hence both dimensions are \(k+1\) and Gram inversion applies.

For either separate dimension minimum, the kernel of projection from \(\operatorname{im}K\) onto \(\operatorname{im}K_0\) is exactly \((u,-1,0,\ldots)^{\mathsf T}U\) by \(vK=0\) and the displayed value of \(Kr\).
The rank therefore drops by one.
A nonzero value \(z\bar f_i\) implies \(P_0\bar f_i\ne0\).
Full column rank would give a left inverse, hence a row supported on \(P_0\) sending \(\bar f_i\) to \(-l_i\).
The resulting linear map fixes \(1,u\) and respects every listed edge.
Both original spaces contain the nonzero \(l_i\) in its kernel, and recombining terms leaves both new spaces inside the respective images.
This proves strict decrease for either choice of minimum.
For integral rank of \(K_0\), quotienting the augmented image by the adjoined direction and then by the remaining constant column when nonzero subtracts only integers and removes position \(i\).
For fractional rank, the first fractional increase following \(h\) unit increases needs only \(h+1\le k-1\) columns, since zero increases preserve the affiliated image.
Both cases give the proper sublist.

### Threshold and projections

Grouping repeated labels and reorienting inverses cannot increase total input rank.
Thus a minimum at most \(m\) precludes failure, including \(m=\infty\), and a scalar has minimum zero.
For \(u\notin D_G\), if a dimension minimizer had \(\operatorname{rk}_G K_0\le m-1\), the first fractional increase would occur on at most \(m-1\) retained columns.
If all increases were integral, those retained columns and \(\bar f_i\) would give a forbidden fractional constant augmentation.
This proves (6) and \(a,b\ge m+2\) by reversal.
At \(k=m+1\) the endpoint inequality forces equality on both sides.
The nonzero annihilating rows on the two sides give strict upper bounds \(m\).
The complementary constant maps have ranks \(m,m+2\) and zero product.
Thus \(\ker(-\bar J,\bar F)=\operatorname{im}\binom C D\) over \(U\).
Parameterizing its intersection with the graph of \(\operatorname{diag}(g_i)\) by the graph coordinate and then by the input of \(\binom C D\) gives
\[
 k-\operatorname{rk}_G K_0=b-\operatorname{rk}_G B .
\]
Here \(Bw=0\) removes column one, while \(lB'=e^*\) separates column two from the rest with full increment one.
This gives (7).

Every nonzero affine polynomial evaluated at an infinite-order label is an affiliated unit by the bilateral shift calculation.
Thus a zero endpoint pair in the quotient would recover \(u\) rationally, and a one-dimensional pair would remove a unit direction, leaving fractional rank below \(m-1\).
The first fractional increase would again require fewer than \(m\) columns.
Independence in the quotient rules out a nonzero functional annihilating all opposite endpoints except one pair by contraction of (2).
Consequently the constant coefficient span of \(A_i\) has dimension \(m+1\).
In the block identity of C1920, taking \(d=m\) and \(m+1\) independent constant rows gives complementary rank \(\operatorname{rk}_G A_i-1\) on \(m\) inverse labels.
Fractional rank would again be below \(m-1\) on this complementary list.
Since \(\operatorname{rk}_G A_i\ge m-\gamma\), it equals \(m\).
No minimization over other markings enters this identity.

Every coordinate projection is therefore injective on \(\ker (B')^*\), with image \(p_iU\) by adjunction, so \(\tau(p_i)=\gamma\).
Quotienting \([A_i,e]\) by \(eU\) gives \(H_i\), hence (8) and the strict interval for every deletion on either side.
The injective map \(A_i\) identifies \(\ker H_i\) with \(e(1-q_i)U\) by the kernel calculation above.
The matrices \(A_i^{[-1]}e(1-q_i)\) and \(A_i\pi_{\ker H_i}\) have right supports \(1-q_i\) and \(\pi_{\ker H_i}\), respectively.
For either rational input support, the supported Gram inverse recovers the other image projection, proving the equivalence.
Inserting the missing zero yields \(z^*B'=(1-q_i)e^*\), hence \(-z^*B_1=(1-q_i)u\).
Equality of the two ranks in the second assertion would give the same image for \([A_i,e]\) and \(A\) by inclusion and faithfulness.
Its projection is the orthogonal sum of \(I-E_i\) and the range projection of \(E_i e\).
Rationality of \(q_i\) would then give \(A^{[-1]}\) by applying the formula to \(A^*\), recovering all of \(u\).
Finally a zero meet would make \(\sum_i(1-q_i)\) injective by positivity, so rationality of all the projections would recover \(u\) once more.

### Source scope

I found no missing source input in the inspected argument.
The first C131 decision has self-review, and the other eight selected dependency findings have independent review at the interfaces used below.
I checked those interfaces directly and used the recorded [Linnell and Lück theorem](../../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) for the strong Atiyah comparison over complex coefficients in the original regular representation.
I did not re-audit external proofs or assess completion of A0003.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A1924_v1.md#decision-initial) | Fixed proposal dated 2026-12-26T08:21 UTC with the nine inputs below. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1924_v1.md#statement) | All four assertions with fixed witnesses, separate minima, fixed marking and threshold quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1924_v1.md#argument) | Entire proof through (2)–(8), adjoint reversal and the three rationality assertions. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Tensor sign and rank, both outer denominators and the scope of the unrestricted equation. |
| [Finding](#finding) | [C131 v4](../../claims/Yin_C_A0131_v4.md#decision-prescribed-space) | Both directions for the prescribed space and free homogeneous injectivity on coset blocks. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#decision-maximal-fiber) | Gram inversion of square affiliated units over the division closure, including the support correction. |
| [Finding](#finding) | [C137](../../claims/Yin_C_A0137_v1.md#decision-two-vanishing-tests) | Consistent local maps and the image and row kernel identities over the affiliated ring. |
| [Finding](#finding) | [C157](../../claims/Yin_C_A0157_v1.md#decision-rank-one-separation) | Rank-one exclusion on one marking and complex strong Atiyah for a torsion-free group. |
| [Finding](#finding) | [C167 v2](../../claims/Yin_C_A0167_v2.md#decision-prescribed-list-rank-increments) | Both rank equivalences, multiplicities and the two output factors after deletion. |
| [Finding](#finding) | [C171](../../claims/Yin_C_A0171_v1.md#decision-witness-range-tensors) | Restricting the second factors and the free word example. |
| [Finding](#finding) | [C189](../../claims/Yin_C_A0189_v1.md#decision-low-witness-ranks) | Complex endpoint inequality and cyclic affine units. |
| [Finding](#finding) | [C1920](../../claims/Yin_C_A1920_v1.md#decision-reviewed-completions) | Only the rank identity from the two block eliminations in (5) with full constant row rank. |
