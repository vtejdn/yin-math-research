---
author: Yin
---

# Rational subprojections and angular contractivity

## Finding

At 2026-12-16T20:06 UTC I reviewed the [initial C831](../../claims/Yin_C_A0831_v1.md#decision-initial), Git blob 351b88d951dc71cf0c09add4c1506d5685b09296, for Yin.
I worked in isolation outside proof development and formed my initial findings from the statement, argument and relevant mathematical inputs before consulting the assessment and earlier findings.
I found no error in the three deductions given the cited inputs.
This is a partial review because verification of the supporting evidence is incomplete.

On the restricted graph the first block \(H\) has initial support \(b\), so \(H^*H+I-b\) is an affiliated unit and Gram elimination gives the rational inverse.
Thus \(HT\) is a subprojection of \(p\) of trace \(\operatorname{tr}b\), with \(CHT=KT\).
For (2) the kernel of the coordinate map is precisely the auxiliary kernel, including when there are no auxiliary columns.
The upper compression bound for \(X\) and lower bound for \(X'\) give the displayed boundary loss.
The successive coordinate losses sum to \(\dim_N W\).
After the rational cut on the chosen leading projection, right translation sends every later degree strictly above the identity.
The lifted columns are still killed by \(X\), so \(PB=B=Ab\) and the image of \(A b A^{-1}\) lies in the image of \(P\).
The rational range projection retains the full trace of the cut, giving the claimed estimate and the Følner limit.
Finite expressions suffice for directed unions.

In (3) the first possible nonzero cross term has degree at least \(m\).
If all cross terms through degree \(2m-1\) vanish, the term \(C_m^*C_m\) survives at degree \(2m\), including when \(B_{2m}=0\).
It is positive and nonzero, so in the latter case no contractive sequence can approach zero.
Otherwise the bounded compression of the nonzero \(B_h\) gives a nonzero quadratic form and confines limiting directions to the inverse image of a closed semicircle under the power map.
Compactness bounds the upper limiting probability by one half.
Rationality of \(e\) permits constant-series descent for \(fe\), while \(Ve+f_0(I-e)\) supplies the converse for a fixed \(e\).

In (4) Schur elimination gives the rank of the difference in excess of \(2n\).
The full scalar parameter space includes singular pencils, so the descending closed sublevels are taken on a single affine space.
I checked the finite type hypothesis and statement of [The Stacks Project, Lemma 10.31.3](https://stacks.math.columbia.edu/tag/00FM).
Stabilization gives a gap above \(2n\) independent of \(u\).
Each agreement has rank distance from \(V\) bounded by its trace deficit even for a nonrational projection, so the two strict deficit bounds imply uniqueness.
Arbitrarily small deficits then give equality by faithfulness.
The lamplighter argument uses a locally finite base and the infinite cyclic quotient, and its separation example has torsion.

I read the cited argument passages and checked the interfaces listed below.
I did not finish comparing the supporting reviews and original source inspections for the regular closure and tensor criterion, affine realizations, formal specialization, measure topology and polynomial rank sublevels.
In particular the lamplighter separation in C788 relies on [C173](../../claims/Yin_C_A0173_v1.md#statement), whose obstruction and supporting review remain to be verified here.
This finding leaves those checks open and supplies no completion review for [A0003](../../tasks/Yin_T_A0003_v3.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0831_v1.md#statement) | All three parts, quantifiers and scope of the example, subject to the outstanding evidence checks. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0831_v1.md#argument) | Deductions from the named inputs through (2)–(4) and the torsion example, with the limits above. |
| [Finding](#finding) | [C830](../../claims/Yin_C_A0830_v1.md#decision-reviewed-ordered-approximation) | Compression bounds, leading coordinates, positive degrees and rational range projection. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Projected kernel and auxiliary dimension in (8). |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#argument) | Gram elimination for an affiliated unit. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted equation and membership in the regular closure. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Affine pencil operations for finite rational expressions. |
| [Finding](#finding) | [C174](../../claims/Yin_C_A0174_v1.md#decision-angular-contractivity) | Graph recovery, closed order and angular probability argument. |
| [Finding](#finding) | [C141](../../claims/Yin_C_A0141_v1.md#statement) | Lift and constant-series descent. |
| [Finding](#finding) | [C143](../../claims/Yin_C_A0143_v1.md#statement) | Evaluation, asymptotic expansion and exceptional sets. |
| [Finding](#finding) | [C128](../../claims/Yin_C_A0128_v1.md#decision-rank-strata-at-fixed-support) | Closed sublevels for bounded polynomial matrices. |
| [Finding](#finding) | [Noetherianity](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) | Lemma 10.31.3 for the polynomial ring of scalar parameters. |
| [Finding](#finding) | [C788](../../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Use of (4) in the binary lamplighter example, conditional on the obstruction cited there. |
