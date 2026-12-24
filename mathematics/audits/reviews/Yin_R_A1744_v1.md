---
author: Yin
---

# Independent review of the kernel estimates at a negative square

## Finding

At 2026-12-24T22:09 UTC I independently checked the full [C1782 v1 proposal](../../claims/Yin_C_A1782_v1.md#decision-initial) dated 2026-12-24T22:07 UTC.
I had no part in developing the argument.
In an isolated context I read the proposal and then its mathematical inputs at the uses below, with no development discussion, author defense or prior assessment of this proposal.
Both port arrangements pass, including the conditional upper bound and the case of negative divergence.

The difference between internal column and row counts equals the number of row ports used minus the number of column ports used in each attachment.
Both exponents occur for each label, forcing one port per attachment in the first arrangement and both or neither in the second.
Thus [C1777's matching tables](../../claims/Yin_C_A1777_v1.md#two-matching-tables-on-the-negative-square) apply also with disconnected interiors.
Moving the second mark to the column incidence of the second diagonal pair leaves its exponent unchanged.
The determinants of the two central coefficient tables are \(-2\) and \(-1\), so the four nonzero attachment factors give a nonzero coefficient determinant.
Deleting the marked row and column forces the two unmarked ports in the first arrangement and leaves only \(H_{21}\) at the center in the second.
In particular \(|\det P|=|p_0q_0|\) in both, even though the second table has constant entry \(-2\).

The full commuting determinant is nonzero and the two marked terms occupy distinct rows and columns.
In the [cross pivot](../../claims/Yin_C_A1776_v1.md#the-two-cross-minors) the factor \(V\) carries \(a\) and \(U\) carries \(b\), so the mixed product in \(Z-VP^{-1}U\) is \(ab\).
The scalar corner \(T/k\) determines the nullity and contributes \(\mathcal P(T)-\rho(T)\log|k|\), while the pivot contributes \(\log|k|\).
The two [shear corrections](../../claims/Yin_C_A1776_v1.md#cost-at-a-singular-corner) are exactly the half traces of the logarithms of the Gram operators in (4).
Indeed the inverse right shear maps the last kernel to the graph of \(-P^{-1}U\) and the inverse adjoint left shear gives the graph of \(-(VP^{-1})^*\).
The first change preserves the range, so the second uses \(\ker T^*\).
Both Gram operators are bounded below by the identity and bounded above for the fixed matrix.
The corrections are finite and vanish on zero corners.

For the first arrangement the nonzero deleted-row minors of \(Y\) give full column rank and a cofactor relation on its equations.
The two incident terms have coefficient moduli \(|q_1|,|q_0|\), giving central norms \(\|h\|,Q_1\|h\|\) because the label acts unitarily.
For the second arrangement the entry through \(Y\) uses the cofactor deleting the incident row and column, giving norm \(Q_1\|h\|\) at the column next to \(R_2\).
The central equations bound the remaining ends by \((1+Q_1)\|h\|\) in the first arrangement and successively by \((1+Q_1)\|h\|\) and \((2+Q_1)\|h\|\) in the second.
The adjoint uses the corresponding minors of \(X^{\mathsf T}\), starting at \(R_1\) and reaching \(R_2\) or the row next to \(C_1\), respectively.
The adjoint labels preserve norms as well.

Consequently, for either initial vector \(v\) and corresponding ratio \(s=Q_1\) or \(P_1\), the squared maximum end norm lies between \((1+s^2)\|v\|^2/2\) and \(5(1+s^2)\|v\|^2\).
Even distances from a central end and odd distances from a port with an internal end supply at least \(\lfloor m/2\rfloor\ge m/3\) equal norms along the chosen stretch, including for \(m=2\).
The upper estimate uses all \(N\) coordinates and requires the stated bound on both kernels.
The resulting scalar bounds on the Gram operators pass to their trace logarithms, each with corner trace \(\nu(T)\) by polar decomposition.
Multiplication by \(|k|\) restores exactly \(L\), giving admissible constants \(c=1/6\) and \(C=5\).

The cited project inputs suffice at these interfaces.
I checked the [metric identity](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) used in C1776 against the retained [bounded product formula](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
On each nonzero support corner rescaling the normalized trace to the inherited trace preserves the logarithmic identity, including at \(-\infty\).
I found no missing source at the inspected uses and did not re-audit the original article or assess either broader Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1782_v1.md#statement) | Both pairings, all four coefficients, nullity, lower bound, injective equality, simultaneous finiteness and conditional upper bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1782_v1.md#argument) | Whole proof including the two matching expansions, cross determinant, ordered scalar, both kernel metrics, endpoint estimates and propagation. |
| [Finding](#finding) | [C1776](../../claims/Yin_C_A1776_v1.md#decision-reviewed-two-terms) | Full square with nonzero coefficient determinant, ordered cross pivot and singular logarithmic corrections. |
| [Finding](#finding) | [C1777](../../claims/Yin_C_A1777_v1.md#decision-reviewed-two-ratios) | Signed matching tables on the negative square and placement of the second mark. |
