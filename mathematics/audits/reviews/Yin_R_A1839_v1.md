---
author: Yin
---

# Independent review of the polynomial construction at a quadratic splitting

## Finding

At 2026-12-25T05:39 UTC I checked the entire statement and argument of [C1876 v1 through its initial decision](../../claims/Yin_C_A1876_v1.md#decision-initial).
I was an isolated reviewing agent outside proof development.
I received the fixed proposal first and followed its mathematical inputs and comparison at the cited scope, without proposer discussion, defenses or prior findings on this submission.
The proof establishes (1)–(4) with the stated distinction between signed and complex weights.
I found no mathematical gap or necessary correction.

### Construction and the coefficient at zero

The departure and arrival positions are separate even for a term on the diagonal.
Every new path uses two private vertices and three more per power, so repetitions, degree zero and empty lists respect the size formula and the edge bounds.
Neither kind of edge can branch in either direction.
The targets of \(P\) emit no \(P\), and every two-step \(Q\) path ends at a vertex with no outgoing \(Q\).
Cutting at the retained vertices leaves the departure segments before the private paths and the arrival segments after them.
No shortcut from \(Q^2\) traverses a cut internally.
Thus elimination uses a unit triangular block even over the noncommutative polynomial ring.
The departure contributes \(u\), the label acts on the left by \(-b\), each repeated block contributes \(u\), and the arrival adds \(u E_j\) to the preceding \(D\)-value.
The closing subtraction gives \(+u^{j+2}b\), with no division by a coefficient or test on a label.

The cycles of \(PQ\) run on the \(A\)'s with identity return, and every other edge ends at an \(E\) with no successor under \(PQ\).
On a cycle \(I-PQ\) has gap \(2\sin(\pi/m)\), and on an isolated signed edge its inverse \(I+PQ\) has norm at most two.
The two factors in [C1875 (3)](../../claims/Yin_C_A1875_v1.md#the-two-kernel-volumes) therefore give the claimed quarter bound by singular comparison.
Identity returns use the order-one case of its [cycle calculation](../../claims/Yin_C_A1875_v1.md#paths-and-cycles) even if \(\Gamma\) has torsion.
Each cycle contributes \(\log m\) and its two kernel lifts together add \(\log 2\).
The common lift is constant on exactly the \(2m\) coordinates of that cycle and its \(Q\)-image.

### Kernel projections and logarithms

For \(u\ne0\), \(J\) on \(p\) and \(E^*\) on \(f\) are inverse maps and preserve trace dimension by polar decomposition.
Their squared lower bounds are \(1\) and \(\|J\|^{-2}\), respectively.
Both displayed projection formulas thus use positive invertible denominators after adjoining the complementary identity.
The [scalar Gram pivots](../../claims/Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) used by C132 apply directly in the ambient algebra since these matrices and their successive positive pivots are bounded below.
No countability or division ring assumption is needed.

In [C1725 (3)](../../claims/Yin_C_A1725_v1.md#the-determinant-correction) only the unit triangular pivot and shear restrictions enter the equality.
The right shear preserves the range of the middle block, so the left shear uses exactly the adjoint kernel \(q\) of the small block.
The inverse right shear and inverse adjoint left shear restrict to \(J\) and \(J'\), respectively.
The [metric formulas](../../claims/Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) give (5) with inherited traces, also at negative divergence.
Both Gram matrices dominate the identity and have upper bounds from the fixed finite path expressions, including for complex weights.
Scaling contributes \(2r\log|u|\) on the support alone.
Zero corners cost zero, and this includes the injective case since both kernel dimensions coincide.

### Uniformity and thresholds

At zero the maps \(I-a_0 E F^*\) and \(I-a_0 F E^*\) each have norm at most \(1+a_0\).
Thus \(\|K(0)^{-1}\|\le (1+a_0)^2/c_d\), independently of the number and length of paths.
The perturbation has norm at most \(|u|\), so both graph maps differ from \(a_0 F\) by \(O_d(|u|)\).
Every spectral value \(\lambda\) of either compressed Gram matrix on its corner satisfies \(|\lambda-2m|\le C(d)|u|\).
Taking logarithms and using the common corner trace gives the stated error proportional to \(\nu(B(u))\), even when that trace varies with \(u\).

In the orthogonal decomposition both off-diagonal blocks vanish at zero because the kernels agree.
The complementary block stays bounded below by \(c_d/2\) with bounded inverse.
Eliminating its output gives the left factor \(I/a_0+O_d(|u|)\) in the identity for \(S F^*J\).
On the right, \((F^*J)^{-1}=I/a_0+O_d(|u|)\), giving the second factor and the scale \(1/(2m)\).
The relative errors multiply the small block, so the comparison requires no lower bound for its positive singular values.
With \(M=1+C_d|u|\), the two applications of [C1867](../../claims/Yin_C_A1867_v1.md#logarithms-and-singular-values) test the diagonal sum at \(x/M\) and \(Mx\) for \(x=|u|^2h/(2m)\).
Both thresholds stay strictly below \(c_d/2\) for \(h\le 2d\) after shrinking \(c'_d\).
Taking complements of strict upper tails and removing the equal nullities keeps atoms at the indicated upper endpoints.
The row and column bounds give \(\|B(u)\|\le d\) for \(|u|\le1\), so with \(M\le2\) the tested range covers its entire positive spectrum.

### Sources and limits

The cited interfaces suffice.
I checked bounded determinant multiplicativity and triangular factorization against the retained [FK52 finite-tracial adaptation](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and [HS07 Proposition 2.24](../literature/HS07/Yin_U001.md#bounded-triangular-factorization), using the inherited trace after rescaling each nonzero corner.
I found no missing source at the invoked scope and did not repeat the primary-source audits.
[C1723](../../claims/Yin_C_A1723_v1.md#statement) supplies the indicated comparison with two labels and a growth bound in an overgroup.
No step requires its construction or asserts that growth bound here.
This finding covers C1876 and its interfaces only, with no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1876_v1.md#statement) | All hypotheses and conclusions (1)–(4), including the exact scope of complex weights and uniformity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1876_v1.md#argument) | Whole construction, both eliminations, projections, graph metrics and singular counts. |
| [Finding](#finding) | [C1875](../../claims/Yin_C_A1875_v1.md#decision-reviewed-quadratic-concentration) | Factorization at zero, common kernel and cycle contributions for identity returns. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#decision-maximal-fiber) | Matrix inversion by scalar pivots in the division closure. |
| [Finding](#finding) | [C1725](../../claims/Yin_C_A1725_v1.md#decision-reviewed-branch-cost) | The two shear costs in (3) for a unit triangular pivot, including negative divergence. |
| [Finding](#finding) | [C1867](../../claims/Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Singular distribution comparison under invertible left and right multipliers. |
