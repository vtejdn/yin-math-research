---
author: Yin
---

# Equal weights and the logarithmic estimate in C2804

## Finding

At 2026-12-31T20:06 UTC an isolated agent working for Yin independently checked the application to equal weights and the proof of (7) in C2804 v1.
The reviewer had no part in developing the proof and received the fixed mathematical inputs listed below without prior findings, development discussion or assessments.
Taking (1)–(6) of C2804 as given, I find the application valid under the stated C2802 placements and the hypotheses of (7).
The local references supply the required interfaces.
This review does not cover the proofs of (1)–(6), the underlying circuit bounds or external sources, or completion of A0006.

### The common central element

The \(T\) copies in C1108 share the tips \(V_u,W_v\) and have separate original apices and edges.
The common auxiliary apex has simple link by nonrepetition of auxiliary pairs in C1110.
Each auxiliary label has a fixed endpoint, and the matching on each line and the two enlarged incidence graphs give simple links of girth at least eight at the tips.
The original apex links remain simple since the block and sheet differences determine the off-diagonal prime and the point determines its line.
On the longer interval in C2801 one still has \(N<P\) eventually, so two distinct points on a line determine its direction modulo the prime and the same short-cycle deletion applies before adding auxiliary faces.
The point edges connect all original apices to the tips, and any retained auxiliary apex attaches to this same complex.

Thus C787 applies once to the whole complex with central weights \(-\delta_z\) on the diagonal faces and zero elsewhere.
Its proof identifies the quotient by the single infinite cyclic \(Z=\langle\zeta\rangle\) with the free product of the torsion-free fundamental group and a free group.
The further arithmetic repetitions use this same group \(H\).
In particular \(H/Z\) is torsion-free, and \(-(\zeta-1)\xi=\xi(1-\zeta)\) for every original label in C2801 (2).
An arbitrary left translation in \(G\) preserves the order of the factors in \(\xi(1-\zeta)\).

The qualification about larger groups is necessary.
For example, take the restricted direct product of copies \(H_i\) indexed by \(i\in\mathbb Z\) with \(Z_i=\langle\zeta_i\rangle\).
Divide out the kernel of the map on \(\bigoplus_i Z_i\) sending \(\zeta_i\) to \(2^i\) in \(\mathbb Z[1/2]\).
This kernel meets \(H_0\) trivially, so \(H_0\) embeds in the resulting group.
The latter is torsion-free since it maps onto the restricted direct product of the \(H_i/Z_i\) with central kernel \(\mathbb Z[1/2]\).
Here \(Z_0\) is central but \(\zeta_{-1}\) gives order two modulo \(Z_0\).
The shift of indices preserves the kernel, so adjoining this shift by a semidirect product with \(\mathbb Z\) still gives a torsion-free group and now a commensurator element sending \(Z_0\) onto its proper subgroup of squares.

### Denominators and trace

In each copy the rows above the identity have the form \(-V_g/Q_g\) with \(V_g\) integral, including the rows selecting point labels for deleted lines.
Since \(Q_g\mid Q\), the identity rows, all repetitions and the extra rows allowed by C2802 have a common denominator \(Q\).
Translations and sums preserve this bound, so \(D_0 A=Q[W_{j(r)}]_{r=1}^k\) is integral.
The more general localization allowed in C2799 alone would not ensure this denominator bound.

Write \(W\) for the map from \(\ell^2(H)^J\) into \(\ell^2(G)^n\).
The disjoint private identity pairs give \(\|Wv\|\ge\|v\|\), so its range projection \(p\) has \(H\)-trace \(|J|\) and lies under the projection \(q\) onto the \(M\) assigned pairs.
Equation (4) and Cauchy–Schwarz give \(\|Y^{(0)}W\|\le 2\sqrt{|J|}D_0/Q\).
Since \(\log Q\ge P\log 2-\log P\) and the total column count and \(D_0\) are polynomially bounded, this is at most \(e^{-2c'P}\) eventually with \(c'=(\log 2)/4\).
No bound on the number or size of the extra coefficients enters this estimate.

For \(\pi=\mathbf1_{(0,e^{-c'P}]}(|Y^{(0)}|)\), injectivity removes the zero spectral space and gives \(\|(1-\pi)p\|\le e^{-c'P}\).
Consequently
\[
 (1-e^{-2c'P})|J|
 \le \operatorname{Tr}_H(p\pi p)
 \le \operatorname{Tr}_H(q\pi q)
 \le M\operatorname{Tr}_G(\pi).
\]
The middle inequality follows by positivity and cyclicity of the trace in the finite compression to \(q\).
Each pair contributes one diagonal value of \(\pi\) at its representative, equal by right translation to the corresponding diagonal at the identity and bounded by the summed \(G\)-trace.
Thus the magnitude of the negative logarithmic contribution is at least \(c'P(1-e^{-2c'P})|J|/M\).
The positive part is at most \(k\log(2+B)\) because \(n=k\) and the operator norm is at most the coefficient sum.
Left unitary normalization preserves singular values, and (3) transfers the resulting upper bound to \(\mathcal P_G(V)\), proving (7) with \(c=c'/2\).
This is conditional on the transfers and gives no coefficient bound on \(V\).
Each such \(V\) has a bounded inverse \(A\), so the conclusion about an unbounded loss along a family entails no individual divergence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2804_v1.md#statement) | Equal-weight application only, taking (1)–(6) as given. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2804_v1.md#argument) | Only the argument for (7). |
| [Finding](#finding) | [Application](../../claims/Yin_C_A2804_v1.md#application-to-equal-weights) | Common group, quotient, denominators and conditional conclusion. |
| [Finding](#finding) | [Logarithmic estimate](../../claims/Yin_C_A2804_v1.md#the-logarithmic-estimate) | Compression, sign, constants and normalization. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted kernel and distinction between family and individual losses. |
| [Finding](#finding) | [C2802 placements](../../claims/Yin_C_A2802_v1.md#the-equal-weights) | Original and extra positions, coefficient ring and count. |
| [Finding](#finding) | [C2801 columns](../../claims/Yin_C_A2801_v1.md#statement) | Equal weights in (2), common residual and size parameters. |
| [Finding](#finding) | [C2801 construction](../../claims/Yin_C_A2801_v1.md#argument) | Longer interval, repeated blocks, common group and final columns. |
| [Finding](#finding) | [C1108 parameters](../../claims/Yin_C_A1108_v1.md#parameters-and-the-split-weights) | Prime products and sizes. |
| [Finding](#finding) | [C1108 triangles](../../claims/Yin_C_A1108_v1.md#triangles-and-interpolation) | Original links and central exponents. |
| [Finding](#finding) | [C1108 matrix](../../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) | Integral rows, deleted lines and diagonal pivot in (13). |
| [Finding](#finding) | [C1108 copies](../../claims/Yin_C_A1108_v1.md#organizing-all-off-diagonal-terms) | Shared tips, auxiliary faces and group presentation. |
| [Finding](#finding) | [C1108 repetitions](../../claims/Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) | Same group and polynomial batch sizes and multiplier. |
| [Finding](#finding) | [C1110 statement](../../claims/Yin_C_A1110_v1.md#statement) | Nonrepetition, matching and girth guarantees used in the presentation. |
| [Finding](#finding) | [C787 triangle construction](../../claims/Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) | Central generator and torsion-free quotient in the proof. |
| [Finding](#finding) | [C2799 placements](../../claims/Yin_C_A2799_v1.md#original-columns-and-placements) | Distinction between the two extra-row hypotheses. |
| [Finding](#finding) | [C2799 dimension comparison](../../claims/Yin_C_A2799_v1.md#dimension-on-the-assigned-cosets) | Private identity pairs, spectral projection and summed trace. |
