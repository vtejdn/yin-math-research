---
author: Yin
---

# Independent review of the three-position estimate and the scalar support reduction

## Finding

At 2027-01-02T08:58 UTC, an isolated agent for Yin who had no part in developing the proof checked the full statement and argument of C3059 v1.
The agent read the fixed claim and the contract of A0006 v2, then the relevant mathematical sections of the fixed inputs below, without development discussions, assessments or previous reviews.
I found no gap in the proof, including its uniformity and the explicit first-moment bound.
I checked the applicability of the upstream results and the changes to their arguments, taking the upstream results as given.

### Restriction and counting

The first restriction in C3056 preserves the diagonal and the quadratic inequality.
The block references give the identity among the positions after merging, so a single common central part must be trivial.
In this case the remaining position supports use only sites whose stabilizers have finitely many conjugates.
The pointwise stabilizer of the union of any selected ratio supports, intersected with the normal coefficient kernel, still has finitely many conjugates.
It has finite index in the corresponding ratio stabilizer inside that kernel, by the permutation action on the finite union.
Thus iterating a conjugate inclusion until the smaller finite-index subgroup is normalized forces equality by comparison of the indices.

The extra hypothesis of C2985 on the action of \(J\) is unnecessary in this part of its proof.
The subgroup \(D_f\) is intrinsic to the action of \(\Gamma\) as the set of lamps with finite orbit, so \(J\) acts on \(D/D_f\) and preserves its \(W\)-fixed subgroup.
The preimage \(L_W\) in C3059 contains \(K\), and a translated ratio is fixed modulo \(D_f\) exactly when fixed in \(D\), since it uses only infinite-orbit sites.
Bimodularity over \(\mathcal N(K)\) therefore retains or removes each pair intact.
The normal permutation kernel fixes every translated coefficient as an operator, which gives constancy on the cosets used in C2984.
The same compression applies to all three forms, and decreasing \(W\) only joins blocks, with an added ratio forcing strict descent.
These checks justify the counting induction and the unchanged estimate on averages of translates in C2985.
The empty word supplies the average with the stated \(\beta\).
The ranges defining \(B_1\) include the actual width, position count and kernel index, also for a single position with no ratios.

### Uniform scalar test

For each fixed size the unit coefficient sphere is compact.
Stabilizing relations separately in the two coordinates preserves torsion-freeness, equality patterns and distinctness of pairs.
Testing words in the product gives convergence of moments on \([0,1]\), even if the pairs generate a proper subgroup of that product.
For thresholds decreasing to zero, the upper limit of the masses is bounded by the limiting law on every closed interval \([0,\epsilon]\), hence by its atom at zero.
The limiting coefficient vector has norm one.
After discarding zero entries, the largest remaining coordinate in the finitely generated free abelian factor selects a nonzero sum on at most \(h\) distinct elements of \(U\).
The right coset order in C1425 comes from this factor, and translating the selected coefficient by a group unit preserves its rank.
Thus the upper bound \(\rho_h\) holds for the limiting small spectral mass, as required in C3055.

The arrays in C3056 work for all \(L,n\) with the same \(\lambda\) and additive cost independent of \(n\).
The strict rate condition therefore suffices uniformly after separating the finitely many sizes.
With at least two distinct central parts the largest class has size at most \(m-1\).
A two-term scalar sum reduces to a nonzero linear polynomial on an infinite cyclic subgroup, with zero kernel trace, and a single nonzero term is invertible.
This proves the asserted range of all \(q>0\) for \(m\le3\).

### Constants and original forms

The projection used for C3058 has torsion-free kernel, and the two orbit requirements follow from nonempty finite supports on infinite-orbit sites.
The stabilizer of the new coefficient tuple has index at most \(b_0\).
For a unit vector in the lower cut of \(P'\), its image under the column of coefficient adjoints has squared norm at least \(\kappa\).
Applying the translated matrix tensored with the width identity gives squared norm at most \(r'e^{2d}\exp(-2^{-l}t)\) for \(t\ge0\).
The stated lower spectral projection of \(M^*M\) tensored with that identity is therefore injective on the column image.
Comparing support traces gives the factor at most \(mw/k\).
Since \(C_*\ge\|M\|^2\), integration against the summed trace gives \(2^l(r'\log C_*-2\mathcal P(M))\) before that factor.
This yields \(B_2\), and C2983 (4) gives exactly the allowed enlargement in (5).

For \(Y=E_KX\), distinct cosets give \(X\le mY\).
The common kernel and invariant normalization in C2987 through (6) require neither of its extra hypotheses.
Filling at one existing position and factoring through the invariant injective operator preserve the position choices and do not increase the orbit size.
The permutation kernel index at most \(b_0!\) gives the displayed lower bound at width \(w+k\).
C2986 then compares the nonzero moment orders and bounds \(D_0\) at order one, including when both omitted logarithms are \(-\infty\).
The summed traces give \(kD_0\) and squaring singular values gives the factor two, also for rectangular inputs by zero padding.
Restriction can only decrease the coefficient sum of \(AA^*\), already bounded by \(\|A\|_{\ell^1}^2\).
For the injective scaled identity the normalization preserves the polar loss, and integrability makes the normalized tail times \(t\) tend to zero.
C2980 v2 (7a) thus forces \(\eta=d\), excluding equal initial projections and hence square factors for \(d>0\).
The quadratic inequality, site bound and remaining logarithm over \(K\) limit the conclusion for A0006 v2.
This review covers no general lower bound or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3059 v1 statement](../../claims/Yin_C_A3059_v1.md#statement) | All hypotheses, orders, larger supports, original forms and explicit bounds. |
| [Finding](#finding) | [C3059 v1 argument](../../claims/Yin_C_A3059_v1.md#argument) | Whole proof and all uses of the fixed inputs below. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace convention and limits of the application. |
| [Finding](#finding) | [C3056 v1](../../claims/Yin_C_A3056_v1.md#argument) | First restriction, arrays, scalar laws and return to the original forms. |
| [Finding](#finding) | [C2983 v1](../../claims/Yin_C_A2983_v1.md#statement) | Kernel, cuts and moment transfer. |
| [Finding](#finding) | [C2985 v1 bounds](../../claims/Yin_C_A2985_v1.md#statement) | Tail and constants in (2)–(3). |
| [Finding](#finding) | [C2985 v1 counting](../../claims/Yin_C_A2985_v1.md#argument) | Operator coefficients and orbit estimates after restriction. |
| [Finding](#finding) | [C2984 v1](../../claims/Yin_C_A2984_v1.md#argument) | Coset induction with the replacement subgroups. |
| [Finding](#finding) | [C1425 v1](../../claims/Yin_C_A1425_v1.md#statement) | Scalar rank comparison at the largest coset. |
| [Finding](#finding) | [C3055 v1](../../claims/Yin_C_A3055_v1.md#statement) | Family test (4) and strict rate in (3). |
| [Finding](#finding) | [C3058 v1](../../claims/Yin_C_A3058_v1.md#statement) | Translated matrix, length, injectivity and logarithm. |
| [Finding](#finding) | [C3058 v1 cut](../../claims/Yin_C_A3058_v1.md#argument) | Adaptation to the given contraction and diagonal bound. |
| [Finding](#finding) | [C2987 v1](../../claims/Yin_C_A2987_v1.md#argument) | Kernel, normalization through (6) and trace conversion. |
| [Finding](#finding) | [C2986 v1](../../claims/Yin_C_A2986_v1.md#statement) | Relative loss and comparison of moments off zero. |
| [Finding](#finding) | [C2980 v2](../../claims/Yin_C_A2980_v2.md#statement) | Inverse word average and (7)–(7a). |
| [Finding](#finding) | [C2980 v2 normalization](../../claims/Yin_C_A2980_v2.md#argument) | Preservation of polar loss and exclusion of equal initial projections. |
