---
author: Yin
---

# Independent review of the extra coordinate at the observed site

## Finding

At 2026-12-27T06:41 UTC an isolated Codex reviewer for Yin checked the [complete claim](../../claims/Yin_C_F0704_v1.md#statement) and its proof as submitted at 2026-12-27T06:33.
The reviewer had no part in development and received the fixed candidate, its listed inputs and the applicable rules without prior findings or proposer discussion.

**Verdict.** The argument proves all the stated finite-dimensional conclusions.
I found no gap requiring repair.
The link to Axis B identifies the intended application.
This review establishes no result on the occurrence of singular evaluations or convergence of their eigenvalue measures.

### Minimum and dual equations

Write \(d_s=\dim E_s=\dim G_s\), so \(d_o=l+1\) and \(d_s=l\) otherwise.
The drift embeds the rational rows in \(R_s\) into \(Q_s\) by multiplication, giving a finite list of possible complex dimensions.
For \(a\) independent entries, \((h_{k+1}-h_k)/h_k=a/(k+1)\), so the required degree exists.
In the full trial, rows of length \(d_s\) and degree at most \(k\) map under each noise to rows of length \(l\) and degree at most \(k+1\).
Appending zero places these in the observed row space.
The trial value is at most \((l+v_o)(h_{k+1}-h_k)<v_o h_k\).

The rectangular first noise at \(o\) has a nonzero left kernel.
Even for \(g=1\), if \(N=0\) then \(R_o A_{o,0}\cap S=0\), since a row in this intersection is \(f b\) with \(f b A_{o,0}^{-1}A_{o,1}=0\) and the last row of the generic product is nonzero.
Thus \(\dim Q_o-\dim R_o\ge h_k\), contradicting the trial bound because the ordinary contributions are nonnegative.
This also verifies the cost of the proposed competitor with only \(S\) retained.

Shrinking to \(N\) and \(Nq+S\) preserves the old noise conditions on every \(R_s\).
Only the corresponding drift can lose rows, at most the codimension imposed on its target.
The least total dimension therefore forces equality at every site.
The dual noise stack separates \(N^*\) because the noise images span \(N\).
Restriction to \(Nq\) is onto its dual, and a functional vanishing there vanishes throughout \(Q\) if it kills either \(R_o A_{o,0}\) or \(S'\).

For the observed replacement one has
\[
  (S+\operatorname{ann}_{Q}J_o)\cap Q=\operatorname{ann}_{Q}J_o
\]
because \(J_o\) kills \(S'\).
Since \(Q+S=Q_o\), the codimension in \(Q_o\) is \(\dim J_o\).
The observed drift uses this intersection, and the common noise test on a row \(w\in N\) pairs \(wq\) with \(J_o\), equivalently \(w\) with \(\pi J_o\).
Consequently the codimension lost in each \(R_s\) is precisely the image dimension in (3).
The new total input row dimension is strictly smaller for every nonzero test, so the weighted objective must strictly increase.

### Specialization and detection

Avoiding the finitely many basis denominators and the zero set of a nonzero entry of \(N\) gives a dense set in the full parameter space.
Evaluation on \(wq\) and \(f b\) gives the two restriction identities, and multiplication gives both remaining equations.
Common normalization preserves (4).
At a compatible point a subsequence converges on the compact unit sphere of the product of map spaces.
The equations are continuous there, even if the compatible locus lies entirely in an excluded zero set.

For auxiliary order \(n_s\), \(M_s\) carries \(\ker Y_s\otimes\mathbb C^{n_s}\) into \(\ker Z_s\otimes\mathbb C^{n_s}\), using \(Yq=\pi Y_o\) at \(o\).
Equal input and output dimensions give \(\operatorname{rank}Z_s\le\operatorname{rank}Y_s\).
If \(u=0\), normalization and these bounds make the range test nonzero, while (4) gives only nonpositive gains.
Thus \(u\ne0\).
For \(Y\ne0\) and \(J_o=0\) the observed image lies in \(\operatorname{ran} Z_o\), of dimension at most \(l+1\).
A rank loss at an ordinary site \(s\) would bound (3) above by \((l+1)v_o-v_s<0\).
For \(Y=0\) ordinary rank equality already follows from the rank bounds.

The ordinary amplified inclusions are now equalities, so each ordinary \(F_{s,ac}A_{s,j}\) with \(j>0\) preserves \(K=\ker Y\).
The shared auxiliary matrices and both identities for \(q'\) give
\[
 (q\otimes I)M_o^{-1}=M_p^{-1}(q'\otimes I).
\]
For \(x\in K\) and \(j>0\) the coordinates \(y_a=F_{o,ac}A_{o,j}x\) therefore satisfy \(qy_a\in K\).
Applying \(Z_o\) in each output coordinate of the substitution kills the right side and all noise terms by (4).
The identity auxiliary drift gives \(D_oY_o y_a=0\) for each \(a\).
Also \(\pi Y_o y_a=0\), so \(Y_o y_a=0\) and \(u b y_a=0\).
Since \(u\ne0\), the initial row in (2) vanishes on \(K\), including the case of no further factors.
Ordinary invariance and the span of \(E^*\) force \(K=0\), ruling out \(Y=0\).
Ordinary rank equality then gives all ordinary output injections.
By (4) and injectivity of \(Y,u\), we have \(\ker Y_o\subseteq\ker q\cap\ker b=0\).
No injection of \(Z_o\) is needed.

### Uniformity and sources

For each system the normalized solution set over a compact family is closed in a compact product.
The least singular values of the specified maps have positive minima there.
The argument needs witnesses for the hypotheses at each limit tuple and requires no convergence of auxiliary matrices.
Finitely many dimension lists give a positive margin on a neighborhood of each weight with (1) still strict.
A finite subcover gives a common positive margin and finite choices of systems.
The cited passages of the earlier finite system supply the indicated procedures, with the dimension and compatibility changes checked above.
I found no unresolved source dependency or attribution issue in this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0704_v1.md#statement) | All hypotheses and conclusions, including every normalized solution and both compactness assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0704_v1.md#argument) | Whole proof from the generic minimum through the finite cover. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_F0704_v1.md#specialization) | Passage to compatible data, amplification, ordinary products and recovery of the extra coordinate. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Context of the rational evaluation question only. |
| [Finding](#finding) | [Earlier formulation](../../claims/Yin_C_F0699_v1.md#statement) | Finite site conventions, joint kernels and uniform margin. |
| [Finding](#finding) | [Earlier minimum](../../claims/Yin_C_F0699_v1.md#minimum) | Finite dimension lists, full trial and shrinking with fixed noise images. |
| [Finding](#finding) | [Earlier duality](../../claims/Yin_C_F0699_v1.md#dual) | Restriction maps and annihilator codimensions. |
| [Finding](#finding) | [Earlier specialization](../../claims/Yin_C_F0699_v1.md#specialization) | Evaluation of rational rows and normalized limits. |
| [Finding](#finding) | [Earlier weight argument](../../claims/Yin_C_F0699_v1.md#weights) | Neighborhoods with positive margin and the finite subcover. |
