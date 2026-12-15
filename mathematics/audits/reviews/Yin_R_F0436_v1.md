---
author: Yin
---

# Normalization of one or two approximate kernel columns

<a id="finding"></a>
## Independent finding

At 2026-12-15T19:48 UTC an isolated Codex reviewer for Yin checked the whole [F0432 v1 candidate of 2026-12-15T19:46 UTC](../../claims/Yin_C_F0432_v1.md#decision-basis-candidate).
I did not participate in proof development.
I formed my findings from the candidate, its mathematical inputs and Task scope before comparing the relevant earlier reviews of the inputs.
I received no development discussion or author defense.

The [statement](../../claims/Yin_C_F0432_v1.md#statement) follows with the stated probability and measurability.
The exponential bound covers the set construction and the simultaneous implication.
It gives neither a probability for passing (1) nor a conditional estimate given that those tests pass.
This review covers the normalization result only, without a Task completion judgment.

### Reserved rows and probability

A large combined diagonal requires some active diagonal to exceed \(1/\sum_j|c_j|\) in modulus.
The combined and individual cutoff events therefore have total expected site count \(o(n)\) by (D-trunc).
For the count \(N_*\) of their union, independence across sites gives \(\mathbb E e^{N_*}\le\exp((e-1)\mathbb E N_*)\), enough at the fixed threshold \(m/2\).

I checked the first range of [F0416 (6)](../../claims/Yin_C_F0416_v1.md#choice) directly at fixed fractions.
For fixed support \(F\) of size at most \(6m\), the \(N=|A\setminus F|\ge\sigma n/2\) rows into \(F\) use disjoint unordered pairs.
For inputs with stacked modulus at least \(1/2\) on \(m/10\) sites of \(F\), some color supplies at least \(\theta n/(20g)\) coefficients of modulus at least \(1/(3\sqrt g)\) even after sufficiently close approximation.
On all but \(o(n)\) deterministic rows the translated concentration bound gives probability at most \(1/20\) for a small square of sufficiently small radius proportional to \(\sqrt\theta\), conditioning on the other colors.
The copied count for a selected witness has mean at most \(N/20+o(n)\).
Thus a count at least \(N/2\) can be compared to a copied count at most \(N/4\) at cost at most two.
Independent row swaps cost at most \(\exp(-N/32)\) per pattern for this difference.
The \(2g|F|\) real variables and at most \(8n\) hyperplanes give the stated pattern and support cost, absorbed by choosing \(\theta\) sufficiently small after \(\sigma\).
The strict approximation margins and contraction for equalities apply also to atomic entries.

For these inputs the [leakage bound](../../claims/Yin_C_F0399_v1.md#proof) at fixed fractions leaves at least \(\sigma n/10\) outputs of modulus at least a fixed multiple of \(\sqrt\theta\) whenever the exterior input energy is sufficiently small compared with \(m\).
The enlargement argument preserves this rate.
At the first crossing the final exterior is contained in each witness exterior, including on the reserved rows.
At least \(m/4\) sites have stacked Gaussian second moment at least one, so the individual success probability above \(0.46\) gives a fixed positive probability of \(m/10\) successes by expectation alone.
The expected exterior energy is at most \(5c_\sigma m\), contradicting the scalar test for small \(c_\sigma\).
The Gaussian variables serve only to prove this deterministic implication.
Admissibility itself tests just the rows in \(A\), using countably many dense inputs by continuity.
Hence the first admissible enlargement, with the initial set as fallback, is measurable from the specified data even though the leakage event uses more entries.
No independence after conditioning on the leakage or spread events is required.

### Exterior norms and the basis

Both coefficient lists have squared norm one, and Hermitian symmetry gives the conjugate list for the adjoint.
The exterior energy in F0416 (6) is at most \((1+2(1+R)^2)F_l(v)\) by the residual and the diagonal bound there, giving (4).
For \(T\ne\varnothing\), the adjoint block has the same least singular value and either cross block has norm at most \(n^2\).
Thus
\[
 (1+n^2e^{\rho n})\|v_{T^c}\|
 \ge (e^{-\rho n}-e^{-(a-\rho)n})\|u\|.
\]
The resulting lower bound also holds directly for empty \(T\).
The product of \(1+C_0/l\) through \(m\) is at most \(e^{C_0}n^{C_0}\).
Consequently \(F_m(v)\ge e^{-C_0}n^{-C_0-4}e^{-4\rho n}\|u\|^2/4\), which absorbs the residual and gives (5) for large \(n\), including the trivial zero vector.
The product over the last half is bounded, and \(m b_m^2\le C_0F_m\) yields (6) with a constant allowed to depend on \(\theta\).

The map \(u\mapsto t(Zu)\) is a finite minimum of continuous homogeneous lengths for fixed \(T,Z\).
By (5) its unit sublevel set is compact with an interior ball, and radial contraction approximates every feasible column strictly.
The supremum over strictly feasible rational complex columns is therefore the same positive determinant maximum.
Taking the first such tuple above half this Borel supremum is measurable, with an arbitrary fallback where no such tuple exists.
Replacing column \(j\) by \(u/t(Zu)\) multiplies the determinant by \((H^{-1}u)_j/t(Zu)\) for nonzero \(u\).
This gives the asserted factor two, the bounds on both operator norms and, after scaling by \(\sqrt n\), the \(e^{4\rho n}\) bounds for large \(n\).

For unit \(w\), \(\|w\|_\infty\ge1/\sqrt2\) gives the stated lower bound on \(t(ZHw)\).
Deleting the union of the two half lists from \(T^c\) costs at most \(m\) sites and leaves squared Hilbert–Schmidt norm at most \(2C_2\), giving the upper bound for every \(w\).
Equation (5) now bounds the exterior row norms after scaling by \(O(n^{C_1+1/2})\).
On \(T^c\) outside the union of the full lists the scaled row norms are at most \(\sqrt2 C_2\).
These bounds include width one and ties in the ordered lists.

### Spread and scope

The compact union of the two scalar tuple families satisfies both hypotheses of [F0428](../../claims/Yin_C_F0428_v1.md#statement) because some noise coefficient is nonzero.
Its allowance \(\delta\) at fraction \(\kappa/2\) precedes the cap, so \(3\theta\le\delta\) and \(2\theta\le\kappa/2\) can be imposed before \(C_2\) is known.
For \(v=ZHw\) the full vector \(v/t(v)\) has residual at most \(4e^{-(a-3\rho)n}\).
Off \(T\) and the largest \(m\) remaining sites it has norm one and cap \(C_2/\sqrt n\).
The removed values are unrestricted, so the same event handles all \(w,z,Z\) and either orientation.
If \(h\) is the resulting positive threshold in F0428, taking \(c\le h/(2\sqrt2)\) proves the small-coordinate count after scaling.
The count covers all sites even before restriction to \(T^c\).
For the intended [graph tests](../../claims/Yin_C_F0430_v1.md#statement), the wedge with a unit vector is evaluation at the unit vector \((u_2,-u_1)\).
No graph hypothesis or estimate for the changes of marked sets enters this proof.

### Source scope

I found no missing substantive source for the new argument.
The determinant replacement is direct multilinearity.
I checked the use of [BCH24, arXiv v2, (4.8) and Lemma 4.1](../literature/BCH24/Yin_U001.md#bch24-u001) through the recorded source inspection and the Hermitian row and triangle adaptations.
I compared the applicable independent findings on [row estimates](Yin_R_F0402_v1.md#finding), [uniform leakage](Yin_R_F0403_v1.md#finding), [reserved rows](Yin_R_F0420_v1.md#finding) and [spread](Yin_R_F0432_v1.md#finding).
I used the established inputs at these scopes without a new audit of the original article or unrelated conclusions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0432_v1.md#statement) | All hypotheses, quantifiers, measurability, probability and conclusions for widths one and two. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0432_v1.md#proof) | Whole proof from the fixed-fraction exponential estimate through (3), including (4)–(6). |
| [Finding](#finding) | [Basis](../../claims/Yin_C_F0432_v1.md#basis) | Borel choice, determinant replacement, both norm bounds and simultaneous trimming. |
| [Finding](#finding) | [All combinations](../../claims/Yin_C_F0432_v1.md#spread) | Order of constants, exceptional sites, residual and uniform scalar tests. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, normalization, (L-off) and (D-trunc). |
| [Finding](#finding) | [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scalar linear case of Axis A only. |
| [Finding](#finding) | [Graph tests](../../claims/Yin_C_F0430_v1.md#statement) | Intended two-column interpretation only. |
| [Finding](#finding) | [Reserved rows](../../claims/Yin_C_F0416_v1.md#choice) | First range of (6), fixed fractions, simultaneous color inputs and selection. |
| [Finding](#finding) | [Leakage](../../claims/Yin_C_F0399_v1.md#proof) | Exponential exceptional fraction estimate and Gaussian enlargement. |
| [Finding](#finding) | [Good rows](../../claims/Yin_C_F0398_v1.md#proof) | Translated concentration (6) on fixed supports. |
| [Finding](#finding) | [Triangles and copies](../../claims/Yin_C_F0398_v1.md#spread) | Triangular clipping, copied rows, swaps and hyperplane count. |
| [Finding](#finding) | [Spread](../../claims/Yin_C_F0428_v1.md#statement) | Uniform capped implication for compact scalar tuples with unrestricted exceptional coordinates. |
| [Finding](#finding) | [BCH24](../literature/BCH24/Yin_U001.md#bch24-u001) | Recorded source scope for (4.8) and Lemma 4.1. |
