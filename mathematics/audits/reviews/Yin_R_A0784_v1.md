---
author: Yin
---

# Rank approximation over ordered amenable and elementary amenable quotients

## Finding

At 2026-12-16T19:58 UTC I checked the whole [initial version of C830](../../claims/Yin_C_A0830_v1.md#decision-initial), Git blob 357af0d9d2587476f7b1d4e7951901448ed178e4.
As an isolated agent outside proof development, I formed my findings from the statement, proof, necessary mathematical inputs and applicable requirements before consulting the assessment and dependency declarations.
No prior project verdict was used to establish a step.
The argument proves (1)–(3) and the stated additional conclusions.

For an idempotent \(j\), the supports of \(jj^*\) and \((1-j)^*(1-j)\) are complementary on affiliated columns.
Their sum is \(1+(j-j^*)^*(j-j^*)\), so the projection formula needs only the positive inverses obtained by Gram elimination and rank continuity.
If \(BCB=B\), compressing \(C\) from the range of \(B\) to the initial support of \(B\) thus gives \(B^\dagger\) in the same ring.
In particular this step uses no assumption of regularity of \(L_G\).

The common right factor \(B\) in the proof of (5) makes each coefficient bounded since \(\sum_{q>1} (A_qB)^*(A_qB)=I-B^2\).
The injectivity of \(B\) persists on each coset by normality.
Right invariance gives \(qh>h\) for \(q>1\), so the first nonzero input coordinate survives.
The finite restriction therefore has full input rank.
For a global projection the diagonal coset traces agree by right translation, and the kernel and closed range projections of the restriction are dominated by the corresponding compressions.
These comparisons require only boundedness and finite quotient propagation.
The upper bound divided by the size of the input set, followed by the left Følner limit, forces full global rank.
Keeping the constant term fixed preserves this argument for every coefficient approximant, so their inverses converge by (4).

Successive input kernels lose precisely \(\operatorname{rk}_N C_u\) at row \(u\), including zero loss for a redundant row.
The largest loss is at least \(|F|r/|SF|\) by the lower compression bound.
The lift satisfies \(Pp=P\), and right invariance again gives \(wu^{-1}>1\) at every later row.
Thus \(XP=Ap\) with \(A\) invertible by (5).
Now \(XV=ApA^{-1}\) has image inside the image of \(X\) and acts there as an idempotent with image equal to that of \(Y\).
Also \(VXV=V\), so \(V\) and \(XV\) have equal rank.
The complementary image on the image of \(X\) is exactly the image of \(X-Y\).
This gives the rank difference in (2), including \(r=0\), and the three terms of C417 (8) give the claimed factor three.

In the Schur reduction, if \(T X W=\operatorname{diag}(Z,C_0)\), then \(W^{-1}X^\dagger T^{-1}\) is an inner inverse of the diagonal matrix.
Its first diagonal block suffices for \(Z\).
Finite expressions justify the reduction for arbitrary groups.
Rank continuity extends the result to \(L_G\), while the stronger conclusion over \(D_G\) uses both \(D_N=R_N\) and attainment for every group matrix.

For finite index the coset representation multiplies traces by the index, hence preserves full rank and extends to fractions.
The first column of each \(g_u v_u\) has sole possible nonzero block \(v_u\) in row \(u\).
A zero first column passes to the right support, whose trace then vanishes.
This proves recovery without normality.
Directed unions preserve membership in the rank closure because each regular expression uses finitely many labels.
Lifting the locally preceding stage through the quotient and then adjoining cyclic factors inside an abelian subgroup of finite index proves the successor step.

The radical estimate gives \(\operatorname{rk}(1-va)<1\), impossible for a unit.
In C131 v1 the two outer denominators clear finitely many tensor factors and the negative of the commutator tensor gives the sign in the [Task equation](../../tasks/Yin_T_A0003_v3.md#contract).
Thus the solution set is \(R_G\).
For a fixed \(v\), the kernel projection of \(u-v\) maximizes trace among projections satisfying \(ue=ve\), giving \(1-\operatorname{rk}(u-v)\).
This yields the equivalence with equality of the closures, and the rank gap gives closedness at finite denominator.
For the torsion example, the lamplighter is elementary amenable, while the [two-run obstruction](../../claims/Yin_C_A0173_v1.md#argument) forces a kernel projection outside \(D_G\) by the unbounded ranks of the diagonal array of bordered determinants.
The proof leaves the general torsion-free deletion question open.

The cited sources suffice for these uses.
I checked the hierarchy in the proof of Lemma 2.5 of LS07, arXiv v5, printed and PDF p. 7, independently of the Ore-domain assertion.
I also checked the regular closure and tensor interfaces against [JZ19](../literature/JZ19/Yin_U001.md#epic-rank-linearization) and the journal statements of Propositions 3.4, 4.2 and 6.1.
The regular ring in the dominion argument is \(R_G\) itself.
I accepted those established inputs at statement and applicability level without a new audit of their original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0830_v1.md#statement) | All hypotheses and conclusions, including the exactness alternatives and example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0830_v1.md#argument) | Whole proof from positive inversion to approximation of solutions. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Subgroup inclusions, matrix regularity, relative inverse continuity and the finite denominator gap. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#argument) | Gram elimination for affiliated units over the division closure. |
| [Finding](#finding) | [C775](../../claims/Yin_C_A0775_v1.md#lifting-compressed-kernels-from-a-coamenable-subgroup) | Both trace inequalities in (8) and their extension in C830. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Finite block realizations of legal rational operations. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Unrestricted finite-rank equation and tensor equalizer. |
| [Finding](#finding) | [C788](../../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) | Radical unit test and binary lamplighter separation. |
| [Finding](#finding) | [LS07](../../literature/pdf/LS07--arxiv-v5.pdf#page=7) | Hierarchy in the proof of Lemma 2.5. |
| [Finding](#finding) | [C134](../../claims/Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Schur representation, finite windows and scope of kernel column density. |
| [Finding](#finding) | [C456](../../claims/Yin_C_A0456_v1.md#ranks-over-an-elementary-amenable-quotient) | Comparison of the hierarchy steps only. |
