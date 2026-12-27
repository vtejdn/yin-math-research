---
author: Yin
---

# Rationality of the trace at the identity in a twisted group algebra

<a id="pas01-u001"></a>
## Identity trace

Use the [public author manuscript](readme.md#yin).
On [p. 1](../../../literature/pdf/Pas01--author.pdf#page=1), for a field \(K\), a group \(Q\) and a normalized scalar two-cocycle \(\alpha:Q\times Q\to K^\times\), the algebra has basis \(u_q\) with \(u_gu_h=\alpha(g,h)u_{gh}\).
The trace is extraction of the coefficient at the identity.
It is cyclic because the cocycle identity gives \(\alpha(g,g^{-1})=\alpha(g^{-1},g)\).
[Theorem 5(i), p. 4](../../../literature/pdf/Pas01--author.pdf#page=4) gives rationality of this trace for an idempotent when the field has characteristic zero.
There is no torsion, finite generation, selfadjointness or finite-order multiplier hypothesis.
The conclusion is for the algebraic twisted group ring.
It gives no formula for arbitrary projections in a completion.

In [Lemma 3, pp. 2–3](../../../literature/pdf/Pas01--author.pdf#page=2), the presentation records the coincidences of words through the degree of the polynomial, and the twisting is pulled back from the original group.
The resulting algebra map preserves the coefficient sums for the polynomial identity because the word coincidences agree exactly at those lengths.
For [Lemma 4, pp. 3–4](../../../literature/pdf/Pas01--author.pdf#page=3), a finitely generated lift of the finitely presented group has finitely normally generated kernel, which is central and hence finitely generated.
A section then gives only values in this kernel.
These steps allow reduction using a finitely generated coefficient ring even when the initial cocycle took infinitely many values.
I accept Theorem 5(i) as a published input at statement and applicability depth.
I checked the reductions and the use of Theorem 1(i) but did not re-audit the place and number-theoretic arguments referred to [on p. 4](../../../literature/pdf/Pas01--author.pdf#page=4).

### Matrix convention over the complex numbers

For \(n\ge1\) use the ordinary shift \(V e_j=e_{j+1}\) and diagonal \(W e_j=\exp(2\pi\mathrm i j/n)e_j\) on indices modulo \(n\).
The \(V^a W^b\) are a twisted basis on \((\mathbb Z/n)^2\) by their commutation relation and trace orthogonality.
Only the identity has nonzero numerical trace, equal to \(n\).
Tensoring with the normalized basis of the given twisted group algebra thus identifies the matrix ring with a twisted group algebra on \(Q\times(\mathbb Z/n)^2\).
The scalar coefficient trace there is the sum of the original diagonal coefficient traces divided by \(n\).
Consequently Theorem 5(i) also gives rationality for the summed matrix trace.
This last reduction is supplied here for the matrix application.
