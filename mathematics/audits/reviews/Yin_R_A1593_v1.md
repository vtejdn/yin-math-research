---
author: Yin
---
# Prescribed trace dimension in the variational Cauchy–Binet formula

## Finding

At 2026-12-24T10:34 UTC I independently inspected the full statement and argument of [C1633 v1 through its initial decision](../../claims/Yin_C_A1633_v1.md#decision-initial) for Yin.
I had no role in developing the proof and received the fixed proposal and its mathematical inputs without proposer discussion, defenses or prior findings on this proposal.
The argument passes at the stated interfaces.
I took [C1632 v1](../../claims/Yin_C_A1632_v1.md#decision-initial) at statement scope, so acceptance depends on the separate verification of its invoked results.

The order in C1633 can differ from the uniform order in C1632.
For \(Z=RD+(1-R)(1-D)\), the two blocks of \(ZZ^*\) are \(RDR\) on \(R\) and \(1-R-(1-R)D(1-R)\) on \(1-R\).
The positive spectral laws of \((1-R)D(1-R)\) and \(D-DRD\) coincide by polar decomposition.
Thus the second block contributes the logarithm of \(DRD\) on \(D\), since unmatched unit eigenvalues contribute zero.
This equals the logarithm of the first block because \(\mathrm t(D)=\mathrm t(R)=n\), including the kernel masses.
Consequently \(\ell(Z)=2\ell(DU)\), even at negative infinity.
The input bit flip preserves past information, so C1631 applies with the full order in the conditioning and gives equality for graph sampling.
Its one-site means give the required trace balance.

Right multiplication by \(C\) and the bounded left shear preserve injectivity and density, reducing both to the diagonal block \(FBE\).
The polar isometry of an injective dense map identifies its two corners without changing the summed trace.
Multiplicativity there, the unit shear determinant and scaling on \(E\) give \(2\ell(DU)=2\mathcal P(FTE)+x\mathrm t(E)-\Psi(x)\), with only finite correction terms.
Compression cannot increase range dimension, so admissibility forces \(d\le r\).
For the graph sample the positive singular counts of \(DU\) equal those of \(RD:D\to R\).
Passing to \(DV\) increases the output square in form order, with full support in both cases.
On restriction to \(E\), a low spectral subspace intersects the full strict high subspace trivially, giving the claimed count comparison even at atoms.
The cutoff for \(FBE\) is \(e^{x/2}s\), which gives the coefficient in (3).
The graph blocks and inclusion–exclusion on the input yield the two marginal kernels.

The derivative of the logarithmic integrand lies in \([0,1]\), and increases strictly on positive singular values.
Thus the graph dimensions exhaust the interior for \(r>0\), and equality at the matching parameter attains the infimum.
The empty pair handles zero, including \(r=0\).
At \(r\), subtracting the decreasing integrand \(\log(t^2+e^{-x})\) from its value at zero parameter permits monotone convergence even for a divergent logarithm.
Conditional independence makes the other field's past redundant in each entropy.
C1631 permits changing the two restricted orders to uniform orders, giving exactly the marginal costs in C1632 (2).
The lower bound by \(L(r)\) for \(x\ge0\) and the upper bound at every fixed parameter give convergence without exchanging a limit and an infimum.
The entropy bound transfers uniform lower bounds in both directions and also suffices along a sequence tending to infinity.

The recorded [HS07 triangular formula](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) and [multiplicativity](../literature/HS07/Yin_U001.md#affiliated-logarithms) cover the bounded factors after normalizing any nonzero corner trace.
An empty shear block gives the identity.
I used those source inspections without repeating the original proofs.
The finite comparison in [C1391](../../claims/Yin_C_A1391_v1.md#coordinate-bases-of-a-subspace) indeed assigns squared absolute minors to coordinate bases.
I found no missing source at the inspected scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1633_v1.md#statement) | All prescribed dimensions, attainment, order independence, endpoint values, marginal laws, small singular counts and lower bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1633_v1.md#argument) | Full graph restriction, entropy and determinant calculations, optimization, limit and family comparisons. |
| [Finding](#finding) | [C1631](../../claims/Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Conditional sampling, entropy comparison and equality for the joint and restricted orders. |
| [Finding](#finding) | [C1632](../../claims/Yin_C_A1632_v1.md#decision-initial) | Statement (1) on the graph projection and (2) on the two supports, with their hypotheses checked. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Unit determinant of a bounded shear on the output corner. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity after isometric identification of equivalent corners. |
| [Finding](#finding) | [C1391](../../claims/Yin_C_A1391_v1.md#decision-reviewed-sign-determinants) | Finite coordinate basis comparison only. |
