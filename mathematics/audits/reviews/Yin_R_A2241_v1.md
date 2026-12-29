---
author: Yin
---

# Kernel projections and resolvents from finitely many free moments

## Finding

**Pass.**
At 2026-12-29T06:49 UTC I independently checked the entire statement and argument of [C2275 v1 as proposed](../../claims/Yin_C_A2275_v1.md#decision-initial) for Yin.
I worked in an isolated agent context outside proof development, with the fixed proposal, necessary mathematical inputs and governing instructions.
I received no development discussion, author defenses or prior findings.

### The common lower bound

The fixed-\(s\) metric used in C2263 applies even when the free kernel is nonzero.
I checked [C1613 (4)](../../claims/Yin_C_A1613_v1.md#the-easy-direction-and-the-common-metric) for this point.
It requires bounded positive Grams free over the base, and trace preservation identifies each individual expectation in the two models.
The rescaling is consistent since \(d^{-1/2}=s^{-1/2}C^{1/2}\).

The word spaces through level \(L\) need moments only through \(2L\).
The reducing pairs in C2263 give the same Cauchy–Schwarz estimate for every vector supported on the left by \(P\).
Summing over admissible initial letters gives \(1-d\) at the root and \(D_{w_1}-d\) elsewhere.
Each error enters the sum of the \(L+1\) level bounds at most \(L\) times, including when \(L=1\).
Testing on \(zv\) for all \(v\in B\) therefore gives exactly (6) by faithfulness.

Since \(H\ge\epsilon 1\), the corner inverse \(K\) is bounded and \(KHK=K\).
Thus (6) makes \(E(K)\) a positive contraction.
Inversion reverses the order of the two compressions to \(P\), giving the bound by \(p\) after conjugation by \(d^{1/2}\).
The trace calculation uses \(\mathrm t(KH)=\mathrm t(P)=\mathrm t(p)\) and bounds \(\mathrm t(E(K)(1-d))\) by \(\mathrm t(1-d)\) without assuming commutation.
The zero corner gives the same identities.
Normality and weak star compactness give both limiting order bounds.
The sign in C2263 (2) orders the two trace deficits, whose sum yields the stated trace norm estimate.

### Elimination and examples

Amplification preserves the moment condition entrywise, and invertible base changes preserve the free rank by polar decomposition.
The spectral multiplier for \(pep\) in the selected block tends increasingly to the support indicator, including value zero at zero.
This identifies the closed image even for nonclosed range, while compression bounds both trace deficits separately.

For each input \(x\) the affiliated inverse equations in C2263 require \(y\) to lie in the initial support of \(T\) and \(Ty\) to be the range projection of \(T\) applied to \(x\).
These conditions determine \(y=T^\dagger x\) uniquely.
Selecting input and output together gives the graph module, whose bounded isometry has range the closed operator graph because \((I+T^*T)^{-1/2}\) maps onto the domain of \(T\).
Output scaling and the affine change for the self-adjoint case are invertible base operations at each positive scale.
Testing the compressed differences on their positive spectral projections gives both signs of (3).
The bounded decreasing limit also gives the kernel estimates.
The rotated graph difference in (4) has adjoint off-diagonal blocks of equal trace norm because \(\Delta E(a)\) and \(\Delta E(c)\) are self-adjoint.
One block is \(-i\Delta E(c+ia)\), with trace norm \(y\) times that of the resolvent difference after expectation.
This accounts for the factor two with summed traces.

The power test extends to bounded measurable letters by separate normality.
The triangular witness and output block has full row rank (5).
Differentiating the half trace logarithm of C2264 in \(\frac12\log s\) gives \(\mathrm t f_s(T^*T)\) at each \(s>0\).
In the dihedral example the graph size stays bounded and the zero-scale trace gap is \(1/(2L+2)\), also detected by the scaled imaginary resolvent at zero.
This verifies the claimed general sharpness, with torsion.

### Sources and limits

The cited project inputs cover the uses checked here.
I found no missing substantive source at these interfaces.
This review accepts the underlying project results at their stated scopes and does not re-audit their full proofs, external sources or any Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2275_v1.md#statement) | All hypotheses and conclusions (1)–(5), kernel limits, slopes and general sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2275_v1.md#argument) | Whole proof including (6), the corner inverse, coordinate selection, graph comparisons and examples. |
| [Finding](#finding) | [C2263 v1](../../claims/Yin_C_A2263_v1.md#decision-reviewed-finite-freeness) | Moment assumptions, free metric and reducing pairs, nullity sign, graph equations, power test and dihedral example. |
| [Finding](#finding) | [C2264 v1](../../claims/Yin_C_A2264_v1.md#decision-reviewed-local-logarithms) | Regularized logarithm and trace normalization in the slope assertion. |
| [Finding](#finding) | [C1613 v1](../../claims/Yin_C_A1613_v1.md#the-easy-direction-and-the-common-metric) | Applicability of the metric in (4) without free injectivity. |
