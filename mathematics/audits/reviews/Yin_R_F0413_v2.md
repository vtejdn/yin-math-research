---
author: Yin
---

# Frozen polynomial families and arbitrarily small positive thresholds

## Finding

At 2026-12-15T17:58 UTC I completed an independent check of the [candidate dated 2026-12-15T17:51](../../claims/Yin_C_F0409_v2.md#decision-filter-candidate), including the full proof of (1) and the attribution added to (2).
I worked in a separate Codex context outside proof development.
I formed my conclusions from the candidate, the Task, its mathematical inputs and applicable rules before consulting the [independent finding on the fixed-matrix input](Yin_R_F0413_v1.md#finding).
I received no development discussion or proposer defense.

The argument establishes (1) for the given list simultaneously over all the allowed witnesses, real parameters and positive thresholds.
The constant can be chosen before fixing \(L\).
This is an intermediate estimate in probability for [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), with no Task completion conclusion.

### The polynomial count

Write \(d=2+2\sum_i\deg f_i\).
On the closure of each realized strict sign region cut out inside the open ball, the perturbed polynomial takes a value above two thirds of the least selected value.
On its boundary the absolute value is below one third of that value, since either some factor vanishes or the point lies on the sphere.
Compactness gives an interior maximizer for each pattern, and different patterns give different critical points.
Connectedness of a sign region is unnecessary.

At a critical point the equation for coordinate \(j\) is \((d+1)\epsilon x_j^d=-\partial_j H\).
Replacing a factor \(x_j^d\) by \(-\partial_j H/((d+1)\epsilon)\) lowers total degree by at least one in every term.
All polynomial restrictions are thus spanned by at most \(d^a\) monomials.
A linear form separating the finite set of chosen maximizers exists by avoiding finitely many proper hyperplanes.
Univariate interpolation on its values makes the dimension of the restriction space at least the number of maximizers chosen.
This proves (2), including constant tests.

### Parameters and measurable representatives

Put \(N=qn\).
For real parameters the entries of the Gram matrix are polynomials of degree at most \(2e^{An}\), regardless of the finite number of output rows.
The determinant after adding \(r^2 1\) is positive on \(r>0\).
The adjugate product and the determinant have degree at most \(2N(1+e^{An})\).
Each filtered eigenvalue satisfies
\[
         0\le\frac{s^2}{s^2+r^2}\le\frac{s}{2r},
         \qquad \frac{s^2}{s^2+r^2}\ge\frac12\ \Longleftrightarrow\ s\ge r .
\]
Orthogonality of the right singular vectors gives (3), including zero singular values and equality at the threshold.
Vanishing on the columns of \(F\) passes first to the Gram matrix and then to the filter.

At most \(2N^2\) real coordinates are compared with at most \(10e^{(C+2)n}\) levels each.
The sum of the comparison degrees is at most exponential in \(n\), so (2) in dimension \(p+1\) bounds the number of representatives by a deterministic exponential even for \(p=0\).
The coefficients identify the identically zero tests measurably.
For the remaining tests each nonempty strict pattern on \(r>0\) contains a rational point.
The event that the \(k\)-th distinct strict pattern first appears at a given index of the rational enumeration uses finitely many comparisons.
The event of no such index is a countable intersection, permitting measurable zero padding.
Repeating each prescribed \(I\) a deterministic number of times therefore preserves the allowed list and frozen data rules.

The finite union of nontrivial zero sets has empty interior.
Approximating any parameter point with \(r>0\) from its complement and passing to a constant-pattern subsequence puts the image in a retained closed grid box.
A dropped identically zero comparison fixes that coordinate throughout.
Both real components differ by at most the mesh, so the Hilbert–Schmidt norm bounds the operator error by \(2N e^{-(C+2)n}\).
No compactness of the full parameter domain or lower bound on \(r\) is used.
For measurability of the simultaneous assertion itself one can exhaust failures by bounding \(\|x\|,\|u\|,r,1/r\) by integers.
With \(I,E,F\) and the dimensions fixed, each failure uses closed inequalities, including the required lower bound on the ordered singular value when that index exists.
Projection over these compact witness sets preserves closedness in the matrix and coefficient data.

### Transfer to the fixed count

Equation (3) of the fixed-matrix input uses one choice of leading right singular directions for each prescribed matrix, with no norm restriction outside \(E\).
Its hypotheses and uniformity apply to the enlarged list, also for the transpose and adjoint and after conditioning on independent prior specifications.
In particular \(E\) may meet \(F\).
Since \(T-T_0\) vanishes on the columns of \(F\), the replacement costs at most \(2N e^{-2n}\) on \(u\).
For \(\gamma=\gamma_0/10\) the two required bounds are \(\|Mu\|\le\gamma_0/2\) and \(\|T_0u\|\le\gamma_0/20+2N e^{-2n}\le\gamma_0/6\) eventually.
These are sufficient at threshold \(1/3\).
On the subspace for the eigenvalues of \(T\) at least \(1/2\), the replacement has lower bound \(1/2-2N e^{-(C+2)n}>1/3\) eventually.
Thus its count bounds the entire count in (1), with the original strict inequality on the number of singular values.

### Sources

I used the earlier independent coverage for the frozen exclusion, including the [clipped input estimates](../../claims/Yin_C_F0408_v1.md#input) and [row comparison](../../claims/Yin_C_F0399_v1.md#cross), without repeating its external proof audits.
After checking the direct proof I inspected the added attribution against [Milnor (1964), Theorem 3, p. 279](../../literature/pdf/Mil64.pdf#page=5) and [the convention on p. 275](../../literature/pdf/Mil64.pdf#page=1).
For \(a\ge1\) and a nonconstant product the single weak inequality has degree \(D=2\sum_i\deg f_i\).
All chosen points lie in its locus and no factor vanishes there.
The indicators of the relatively clopen sign pieces are independent degree-zero Čech classes over the fixed coefficient field, as seen by restriction to the selected points.
Milnor's total rank bound \((2+D)(1+D)^{a-1}/2\) is at most \((2+D)^a\).
This verifies the attribution.
The direct proof supplies (2) independently, and I did not review Milnor's proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0409_v2.md#statement) | All hypotheses, allowed data, order of constants, simultaneous count and transpose and adjoint cases. |
| [Finding](#finding) | [Polynomial signs](../../claims/Yin_C_F0409_v2.md#signs) | Whole proof starting with the perturbed maxima, degree reduction and interpolation for (2). |
| [Finding](#finding) | [Filter](../../claims/Yin_C_F0409_v2.md#filter) | Equations (3)–(4), dimensions, measurable padding and grid boundaries, erased columns and final transfer. |
| [Finding](#finding) | [Frozen constraints](../../claims/Yin_C_F0409_v1.md#statement) | Input hypotheses, frozen-data rules, exponential list and both half-width tests of (3). |
| [Finding](#finding) | [Milnor, Theorem 3](../../literature/pdf/Mil64.pdf#page=5) | Printed p. 279, one polynomial inequality and the total rank bound for attribution of (2). |
| [Finding](#finding) | [Milnor, convention](../../literature/pdf/Mil64.pdf#page=1) | Printed p. 275, Čech cohomology with coefficients in a fixed field. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization, (L-off) and (D-trunc) at the fixed-count interface. |
| [Finding](#finding) | [Fixed-matrix review](Yin_R_F0413_v1.md#finding) | Prior independent coverage of the exclusion and its simultaneous singular count for the unchanged input. |
