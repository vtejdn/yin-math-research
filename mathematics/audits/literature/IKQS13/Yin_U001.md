---
author: Yin
---

<a id="ikqs13-u001"></a>
# Wong sequences for a pair of matrix spaces

## Definition and inspected scope

On 30 December 2026 UTC I read [Definition 4 and its conventions, p. 6](../../../literature/pdf/IKQS13--arxiv-v2.pdf#page=6), the stabilization statements and the comparison using an inverse on the image on pp. 7–9 of [arXiv v2](readme.md#yin).
For finite-dimensional vector spaces \(V,V'\) over a field let \(\mathcal A,\mathcal B\) be linear subspaces of \(\operatorname{Hom}(V,V')\).
For \(U\le V,\ W\le V'\), put
\[
           \mathcal A(U)=\sum_{A\in\mathcal A}A(U),\qquad
           \mathcal A^{-1}(W)=\bigcap_{A\in\mathcal A}A^{-1}(W).
\]
Thus the inverse image requires membership for every map.
In both constructions it suffices to use maps in a spanning set by linearity.
The first Wong sequence of \((\mathcal A,\mathcal B)\) has
\(U_0=V,\ U_{i+1}=\mathcal B^{-1}(\mathcal A(U_i))\).
The second has \(W_0=0,\ W_{i+1}=\mathcal B(\mathcal A^{-1}(W_i))\).
Monotonicity of the image and inverse image gives decreasing \(U_i\) and increasing \(W_i\) by induction, so finite dimension yields stabilization.

For \(\mathcal A\) spanned by one map \(M\), the inverse images \(E_i=M^{-1}(W_i)\) of the second sequence start at \(\ker M\) and satisfy \(E_{i+1}=M^{-1}(\mathcal B(E_i))\).
This is the comparison in [C2541](../../../claims/Yin_C_A2541_v1.md#correcting-lifts-in-the-singular-case).
The source on [p. 9](../../../literature/pdf/IKQS13--arxiv-v2.pdf#page=9) calls a nonsingular extension of an inverse on the image a pseudo-inverse after matching the two dimensions.
The inverse in C2541 is zero off the image and is applied following a separate correction in the cokernel.
No complexity or rank result from the source is used.
I did not check the algorithms or their correctness proofs in full.
