---
author: Yin
---

# Independent review of annular sampling and comparison on algebraic sheets

## Finding

At 2026-12-16T00:44 UTC a separate Codex reviewer for Yin, outside proof development, checked the complete [F0492 v1 candidate](../../claims/Yin_C_F0492_v1.md#decision-sheets-candidate) dated 2026-12-16T00:42 UTC.
The initial findings used the candidate, its mathematical inputs, the Task scope and applicable rules, without prior review conclusions, strategy notes, development dialogue or proposer defenses.
The reviewer then checked the proposal attribution and the relevant scopes of [R0427](Yin_R_F0427_v1.md#finding), [R0453](Yin_R_F0453_v1.md#finding) and [R0473](Yin_R_F0473_v1.md#finding) for the unchanged analytic inputs.

The proof establishes the sampling and mean estimates and correctly reduces both counting conclusions to the stated F0491 results.
This review takes F0491 at its interface and leaves its proof to the separate review.
There is no gap in the new argument or unresolved source identification in the inspected scope.
The argument uses the cited project inputs and direct calculations.
This finding does not assess Task completion.

### Uniformity on small disks

For a nonzero scalar expression the multiplication matrix on the fixed basis has a common denominator \(Q^m\).
Clearing it gives polynomial entries of degree \(O(m+1)\), since lower monomials are padded with powers of \(Q\).
The multiplication determinant is nonzero in the base field.
On the intermediate disk the denominator never vanishes and the determinant is the product of holomorphic sheet values, so its numerator counts at least the multiplicity of each zero on the selected sheet.
The monic factor therefore has degree \(O(m+1)\).
Each log distance has bounded absolute integral there by polar integration inside unit distance and bounded diameter outside.
The singleton area estimate applies on the compact closure with the same normalization throughout.
After removing the zeros, the normalized log remainder is harmonic with absolute integral \(O(m+1)\).
The fixed positive margin gives a uniform bound of that order by disk means.
Its oscillation and the scale-invariant polynomial mean deficit add to bound the deficit on every subdisk, even one approaching the chart boundary.

For a nonzero vector function a norming functional at a maximum on the closed subdisk gives a scalar expression with the same degree bound, equal supremum and no larger modulus pointwise.
The closure lies in the larger chart.
This proves the vector estimate without dependence on dimension or norm and works also at a maximum on \(2D\) for (1).
Identically zero functions satisfy (1) and (2) directly with \(\log 0=-\infty\).

At least a fraction \(\delta/2\) of the radii have passing area at least \(3\pi R^2\delta/2\).
This occupies fractions at least \(\delta/6\) and \(3\delta/32\) of the respective disks of radii \(3R\) and \(4R\) in the argument.
The former gives the contraction by log submean, and the latter gives the initial \(O_\delta(m+1)\) bound by the mean deficit.
The good radii are separated by factors at least four, the smallest is at least \(4r\), and their number is at least a positive multiple of \(\log n\).
Monotonicity across skipped radii thus gives a power saving down to \(2D\).
For nonzero \(P\), taking \(B=\log\|P\|_D-\xi g\) contradicts any fixed positive failure probability in (2) since \((m+1)n^{-c}=o(g)\) for \(m\le C_1n\).
All constants can be made uniform on the fixed finite chart collection.

### Common polynomial tests

The numerator disks shrink and the denominator disks expand as \(a\) increases, so the label sets are nested with the stated endpoints.
Both sampling ratios equal \(n^{\gamma/L}\).
For fixed \(L\) the two lower estimates use (2) with \(\xi=1/(8L)\), and the upper bounds hold by containment.
Their joint failure probability is \(o(1)\) separately per label, sufficient for F0491.
Even a merely pointwise description by real lists suffices.
Partition the pair of draws by the finitely many truth patterns of the displayed norm bounds, which are measurable by continuity.
Choose one pair of lists for a representative of each cell of positive probability and assign it the cell mass to obtain the required random point.
The singleton case uses just one such choice.

Squaring costs \(g/(4L)\) in the lower estimates.
For membership at step \(a\) this gives \(P'\le e^{-3g/(4L)}v\|Q(z_Q)\|^2\).
Outside step \(a+1\) it gives \(v\|Q(z_Q)\|^2\le e^{-3g/(4L)}P'\) and a strictly positive deterministic lower bound for \(P'\) on success.
Taking \(w\) from the finite minimum as prescribed makes \(Q'/P'\le e^{-3g/(4L)}+e^{-g/L}\) in the latter case and ensures \(Q'>0\) even at simultaneous zeros in the former.
The empty minimum imposes no constraint.
Both ratios meet the required \(e^{-100}\) separation eventually, with no division by a vanishing norm.

Fixed Gram matrices preserve polynomiality in real coordinates.
The two lists and the variables \(v,w\) give
\[
 (2d+2)(1+\log(2D_0+1))\le 4(1+\log 3)d(1+\log D_0)
\]
for \(d,D_0\ge1\), so \(c_1\) needs only the stated dependence.
The polynomials are fixed across witnesses and the tests allow the disk and scale to vary with a common witness.
The ordered word bound therefore applies with repetitions.
Under the cited independent marking hypotheses, disjointness gives the factor \((b_n/n)^{rk}\) and division by \(k!\) counts unordered collections.
The extra factor after the word bound has logarithm \(O(k(1+\log b_n))=o(k\log n)\) for the specified \(k\), giving the claimed exponent.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0492_v1.md#statement) | All quantifiers of (1), (2) and the normalized mean deficit, including arbitrary finite dimensions and norms. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0492_v1.md#comparison) | Both tests, complexity condition, common witnesses, marked objects and singleton case. |
| [Finding](#finding) | [Subdisk proof](../../claims/Yin_C_F0492_v1.md#deficit) | Entire zero count, harmonic estimate, scalarization and iteration. |
| [Finding](#finding) | [Two samples](../../claims/Yin_C_F0492_v1.md#test) | All steps of the comparison reduction, separation, degree and probability bounds. |
| [Finding](#finding) | [Algebraic area](../../claims/Yin_C_F0423_v1.md#statement) | Singleton normalization on the fixed intermediate closure. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_F0423_v1.md#curve) | Regular sheets and the determinant identity with multiplicities. |
| [Finding](#finding) | [Multiplication](../../claims/Yin_C_F0423_v1.md#basis) | Common denominator and degree after padding. |
| [Finding](#finding) | [Propagation](../../claims/Yin_C_F0423_v1.md#propagation) | Applicability of the log integral to the chosen sheet. |
| [Finding](#finding) | [Polynomial deficit](../../claims/Yin_C_F0449_v1.md#transfer) | Factor estimate after rescaling a disk. |
| [Finding](#finding) | [Annulus law](../../claims/Yin_C_F0469_v1.md#statement) | Radius distribution and admissible enlargements. |
| [Finding](#finding) | [Contractions](../../claims/Yin_C_F0469_v1.md#proof) | Positive part submean and iteration with the new initial bound. |
| [Finding](#finding) | [Word count](../../claims/Yin_C_F0491_v1.md#statement) | Stated interface only, including per-label probability, degree, dimension and word fraction. |
| [Finding](#finding) | [Marking](../../claims/Yin_C_F0491_v1.md#marks) | Marking and size hypotheses and deduction from the word bound. |
| [Finding](#finding) | [Sheet proposal](../../ledger/Yin_L_F0080_v13.md#sheets) | Provenance only, consulted after forming initial findings. |
| [Finding](#finding) | [F0012 v4](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Intended application only. |
