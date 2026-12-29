---
author: Yin
---

# Review of the overlap and degree bounds for two products

## Finding

I independently checked the full statement and argument of [C2224](../../claims/Yin_C_A2224_v1.md#statement) at Git blob `9ecfd80ead3e9a7b83efacd716a280673f12813d` on 2026-12-29T02:17 UTC.
I worked as an isolated agent outside proof development, reading the proposal and then the cited mathematics and Task contract without proposer discussion or prior review findings.
The proof establishes (4), (7) and (8) under their respective hypotheses.
For the consequence \(h>d\), a nonempty system means that at least one column is present.
If every \(E_t=0\), then (8) is vacuous and \(h=d=0\).
Both applications have nonzero columns.

### Compression and degree

Each diagonal block of \(L^*L\) is the identity by isometry, so subtracting the identity before reversal gives exactly (5).
The path \(R(I-s\mathscr P)\) is Hermitian and invertible throughout \([0,1]\) since \(s\mathscr P\) has spectral radius below one.
At the endpoint the operator is \(2P_+-L^*L\), where \(P_+\) projects onto \(H_+\).
A vector in \(H_-\cap\ker L\) would be in its kernel.
Thus \(L|_{H_-}\) admits an inverse on its image, making the shift by \((L|_{H_-})^{-1}(I-\Pi)Lz_+\) legitimate.
The negative block exhausts the negative index, so the remaining block is positive definite.
For compatible \(Q\), orthogonality to \(LH_-\) gives \(\Pi Q=Q\) and \((\Pi L|_{H_+})^*Q=L^*Q\).
The strict norm bound therefore gives (8) even for nonselfadjoint \(Q\).

Reversal makes \(d\) integral.
Testing the identity gives \(h\ge d+1\) on either side, and the invertible middle map in (6) loses at most \(2d-h_X\) dimensions of the right image.
Rank two forces \(h_X=h_Y=d+1\).
The compressed layer projection is a positive contraction of trace \(s\le2\), whether or not the two constants belong to the span.
Reversal preserves each class size, hence the compressed blocks agree and each has trace and Hilbert–Schmidt norm \(\pi_t\).
Consequently \(\mathfrak b(I,Q)=s-D_X\) and \(\mathfrak b(I,I)=1\).
Cauchy–Schwarz and \((D_X-2)_+\le |D_X-s|\) give (7), with strict degree bound since some \(\pi_t>0\).
The same calculation applies to \(Y\).

### Scalar columns and coincidences

Nonzero coefficients exclude singleton parts in (1).
For (2), equality of \(xy^{-1}\) gives exactly one common right translation between distinct tagged pairs in the same part.
Only identity loops are omitted, and torsion-freeness excludes self-inverse remaining letters.
Group automorphisms preserve the coefficient norms, and constant moduli give the claimed indicator domination by the triangle inequality.
In (10) the target masses undo both column normalizations and the minus sign removes the other terms of the part.
The two disjoint rank-one blocks have total rank two, with every intervening weight nonzero.

The scalar comparison uses only symmetry and entrywise nonnegativity of \(F\) and the strict test.
Since \(Ff=Rf-\mathbf1\), the upper estimate for \(\operatorname{Tr}Z^2\) equals \(d-\sum_t w_t^2/f_t<d\).
This yields \(\|Z-P_H\|_{\rm HS}^2<1\).
Pairing with \(P\) and using \(\operatorname{Tr}(P P_H)\le2\) and \(\|P\|_{\rm HS}=\sqrt2\) proves (9).
Reversal conjugates both overlaps, and \(w_t/p_{\bar t}+w_{\bar t}/p_t\ge1/\max(p_t,p_{\bar t})\).
This allows separate weights on the two sides before Cauchy–Schwarz over inverse pairs.
Restoring both orientations gives the factor two in (4).

The four ordered layer sums count every ordered pair of distinct members of a part exactly once, with the rectangle for \(t\) contributing \(A_t\overline{B_t}\).
The diagonal self-contribution is one in each layer.
Proportionality gives off-diagonal modulus \(\sqrt{m_0m_1}\) even when both masses vanish.
As a function of \(m_1\) the middle expression has successive slopes \(-(r-1)^2,r^2+2r-1,(r+1)^2\) across \(r^{-2},1\).
This verifies the minimum including \(r=1\) and the threshold \(7/(8(2+\sqrt2))>0.256\) at \(r=2\).

### Sources and limits

The linked MD26 source unit records Theorem 8.1 and Corollary 8.2 for incidence columns with inverse-symmetric frequencies and inverse-closed active support.
C396 supplies the matrix test and the single-product comparison.
C605 (9) supplies the scalar estimate, whose extension to complex columns is justified locally.
I found no missing source for these uses.
I used the recorded MD26 inspection without reauditing the paper.
C2222 concerns balanced products of full factors and supplies motivation only.
These necessary conditions neither construct such a multiplier nor decide the [determinant questions](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2224_v1.md#statement) | All hypotheses and conclusions, including the group realization, class weights and general isometries. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2224_v1.md#argument) | Full proof from reversal and rank through both projection estimates and the coincidence sums. |
| [Finding](#finding) | [MD26](../literature/MD26/Yin_U001.md#proof-check) | Section 8 incidence rank comparison and active support hypotheses. |
| [Finding](#finding) | [C396](../../claims/Yin_C_A0396_v1.md#matrix-spaces-and-classes) | Reversal, class coordinates and strict matrix test. |
| [Finding](#finding) | [C396 products](../../claims/Yin_C_A0396_v1.md#collected-products-and-column-ranks) | Single-product coincidence and rank argument. |
| [Finding](#finding) | [C605](../../claims/Yin_C_A0605_v1.md#proof-of-the-frequency-bound) | Positive vector comparison in (9). |
| [Finding](#finding) | [C2222](../../claims/Yin_C_A2222_v1.md#ordinary-products) | Scope of the motivating ordinary product equality. |
