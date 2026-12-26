---
author: Yin
---

# Independent review of the finite odd nullity test

## Finding

At 2026-12-26T13:47 UTC an isolated agent for Yin reviewed the complete statement and argument of [the finite test](../../claims/Yin_C_F0612_v1.md#statement), version 1 as submitted in the decision dated 2026-12-26T13:42.
The reviewer had no part in development and used the fixed candidate, its specified mathematical inputs and the linked definitions, without development discussions, author defenses or prior review findings.
The argument proves the stated minimum, size bounds, last-site conditions, rank formula and invariance under the indicated real diagonal enlargement.
I found no mathematical gap requiring repair.

### Attainability and scope

Setting all raw diagonal laws to zero preserves the hypotheses of the [fixed-law theorem](../../claims/Yin_C_F0385_v17.md#statement), including the nonshrinking condition on the tuple with drift.
Every even size is eligible, even if the change creates an obstruction.
Eventual invertibility on those sizes gives an admissible regular tuple for each sufficiently large even size.
All normalizing factors may be absorbed into the real entry coordinates, including when different sizes are combined.

Size one gives \(0\le k\le p\).
For a minimizer of size \(m\), the direct sum with a regular zero-diagonal tuple of size \(N-m\) supplies a nonzero minor of order \(pN-k\) with zero last diagonal for each sufficiently large odd \(N\).
On the same real coordinate space there is a separate witness to a nonzero prefix determinant at size \(N-1\).
Their product is a nonzero polynomial and cannot vanish on that whole real space.
This is necessary because the appended tuple need not itself have a regular prefix.
Elimination at a simultaneous witness gives \(\operatorname{rank} S=p-k\).

Conversely a higher rank anywhere on the affine span would give a nonzero higher minor on the open positive orthant of some basis of attainable increments, at least at one point.
Such points are attainable by concatenating stars scaled by real square roots, since the inverse on the old direct sum is block diagonal.
This proves the maximum formula on the unrestricted span.
It requires no assertion that every point or every lower rank on the span is attainable.

### Polarization, ordering and reversal

The reflected last row supplies \(\bar\gamma_j\) on the left of \(G_{uv}\) and the upper column supplies \(\gamma_l\) on the right.
Polarization exchanges both site and direction in the second term.
Coincident coordinates give twice the square coefficient apart from the shared normalization and sign.
Planar coordinates range freely in the algebraic test, irrespective of dependence in their law.

Writing \(\theta(Z)=\operatorname{Re}(\theta(Z)-\mathrm i\theta(\mathrm i Z))\) exhibits the complex-linear functional inside the real part.
At a fixed ordered pair \(u,v\) the four inverse blocks used are
\[
 G_{uv},\qquad (G_{vu})^{\mathsf T},\qquad
 \overline{G_{uv}},\qquad (G_{vu})^* .
\]
Transposing channel indices in the scalar coefficients recovers the reversed site term and its conjugate.
Each scalar combination of channel entries uses one copy per observed row of a \(p\)-square symbol, giving \(4p^2\) channels in total.
This accounts for reversal within the observation before any complex combinations of link coefficients.

Order the copies by any linear extension of the oriented path and read the output at the path endpoints in path order.
Relabeling entire copies back to path order preserves all internal base matrices and the site coordinates of each indicated link.
The walk between distinct endpoints using each variable once must cross each cut forward exactly once.
Hence the reflected link cannot supply an additional walk in that block.
A diagonal variable must occur on the single visit to its vertex, including either endpoint or a chain with no links.
The signs of the inverse coefficients are \((-1)^e\) without the insertion and \((-1)^{e+1}\) with it.
For zero links the constant observation vanishes already at \(T\).

The oblique determinant is \(4\mathrm i\operatorname{Re}\gamma_j\operatorname{Im}\gamma_j\ne0\), and the planar pair has determinant \(-2\mathrm i\).
Axial phases are nonzero and the signed imaginary reflection agrees off the diagonal with the original letter.
Every choice across the links is realizable because the underlying graph is a path.
Complex multilinearity of the expanded four-symbol expression therefore isolates all the desired matrix units and coefficients in (3) and (4).

### Matrix base and the marked letters

Rows grow by right multiplication by \(LR\) and columns by left multiplication by \(RL\).
Either span stabilizes at the first equality of successive spans, hence by length \(da\), including a zero initial span.
The row span annihilates \(u_a\) by (3).
Testing both generating lists in (4) costs at most \(2da\) links and \(a(2da+1)\) sites, since the diagonal costs no new copy.

In the row recurrence, right multiplication by \(A(T)\) cancels the last inverse.
The products with \(A_j\otimes E_{rs}\) put every \(r\)-slice times \(A_j\) at any \(s\), yielding exactly the asserted amplified space with channel factor \(U_0\).
Subtracting the noise terms shows that each slice times the drift belongs to \(U_0\) as well.
Thus the entire amplification of \(W_0\) maps injectively into that of \(U_0\), while its subspace \(\mathscr W\) already maps onto it.
This proves equality.
Transposition exchanges \(r,s\) over the full set of matrix units and proves the column version, with no minimality or scalar regularity assumption.

For a marked color the actual diagonal has opposite signs in \(X_j\) and \(Y_j=-\bar W_j\).
Pairing the two amplified spaces at the same site gives \(W_0D_jV_0=0\), so arbitrary pairs of sites are allowed there.
Taking half the specialized coefficient minus half the difference coefficient isolates \(A_{Y_j}\) at one occurrence.
The unreduced inverse and all the letters preserve the two summands.
That occurrence selects the second family throughout the product, even at every other marked position.
Thus all second-family words involving marked letters vanish individually, mixed products between families vanish by block support, and separation leaves the zero specialized sum unchanged.

At every amplification size \(n\), the inverse expansion converges near the common regular base.
Clearing determinants extends its vanishing to all regular increments.
For each formal letter with base matrix \(T_j\) the increment \(I_a\otimes X_j-T_j\otimes I_n\) gives \(a\) copies of the desired evaluation, so this detects even a target size where no base of that size was used.
Arbitrary real diagonals in real-axis colors still satisfy the shared-letter relation.
Consequently every real functional annihilating the smaller bounded span annihilates the enlarged unrestricted span.
The reverse inclusion of annihilators follows from inclusion of the original sets, giving equality and the same maximum for both conventions.

A basis needs at most \(2p^2\) increments, so the positive orthant argument costs at most \(2p^2 b\) old sites.
The zero span admits the empty prefix and adjoining a disconnected \(T\) costs \(a\) sites when needed.
The search for a suitable \(a\) terminates by even regularity, after which coefficient tests of minors through \(B\) suffice with exact real data.

### Sources and limits

The fixed-law theorem is an accepted input here.
I checked the required implication and hypotheses without re-auditing its probabilistic proof.
The cited last-site formulas, formal letters and row recurrence supply the indicated interfaces, which I checked directly.
I found no missing substantive source for the remaining elementary deductions.
This establishes an algebraic witness for the denominator problem.
The review makes no claim of attainment on random supports, probabilistic rank bounds or completion of Axis B.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0612_v1.md#statement) | All hypotheses, size bounds, odd minimum, last-site witnesses, formula (1) and diagonal invariance. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0612_v1.md#argument) | Whole proof, including simultaneous polynomial nonvanishing and the attainable cone. |
| [Finding](#finding) | [Ordered copies](../../claims/Yin_C_F0612_v1.md#pairing) | Polarization, reversal, four symbols, path order and independent directions. |
| [Finding](#finding) | [Diagonal insertion](../../claims/Yin_C_F0612_v1.md#mark) | Length bound, row and column spaces and arbitrary site units. |
| [Finding](#finding) | [Formal substitution](../../claims/Yin_C_F0612_v1.md#formal) | Separation, all finite sizes, annihilators, witness cost and tests. |
| [Finding](#finding) | [Last-site setting](../../claims/Yin_C_F0607_v1.md#statement) | Admissibility, normalization and Schur formula at last diagonal zero. |
| [Finding](#finding) | [Paired matrices](../../claims/Yin_C_F0607_v1.md#symbols) | Real-linear observations and their four inverse blocks. |
| [Finding](#finding) | [Formal families](../../claims/Yin_C_F0607_v1.md#gsymbols) | Signs, specialization, path order and the direct sum before enlargement. |
| [Finding](#finding) | [Matrix base](../../claims/Yin_C_F0607_v1.md#independence) | Last-letter recurrence and slice dimensions without the minimal reduction. |
| [Finding](#finding) | [Fixed-law theorem](../../claims/Yin_C_F0385_v17.md#statement) | Application to existence of all sufficiently large even zero-diagonal regular tuples. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation and limits of the algebraic denominator witness only. |
