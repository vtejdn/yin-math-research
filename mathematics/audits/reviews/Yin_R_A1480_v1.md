---
author: Yin
---
# Independent review of tensor coefficients and directional Toeplitz sections

## Finding

At 2026-12-24T00:44 UTC I checked the full statement and argument of [C1521 v1](../../claims/Yin_C_A1521_v1.md#decision-initial) as a separate reviewing agent uninvolved in development.
I read the submission through its initial decision and the mathematical inputs at their invoked scopes, without development discussions, defenses or prior findings on this submission.
The submission contains no separate example.
The argument passes at the stated interfaces.
In particular (1) and (2) stand independently of the scalar tests.
The deduction of (5) passes assuming the stated premises of C1519 and C1520, whose proofs and acceptance are outside this review.

### Tensor coefficients

For any radius larger than \(\|T_i\|\), C1505 (6) on the rescaled operator gives a zero positive logarithmic moment.
Thus C1510 supplies bounded normal coordinates and bounded remainders for the same flags.
Tensor inclusion and diagonal amplification preserve each remainder's normalized Brown law by preservation of the spectral traces of absolute scalar shifts.
Commutativity of the tuple and centrality of the flag algebra modulo the ideal give the required commutators with \(T_j,N_j\).
For coefficients in \(M\bar\otimes D\) the key bound is \(\|d_m(Q_i)\|\le\|Q_i\|\) from orthogonality of the blocks.
The resulting \(2\|Q_i\|\) bound on the commutator map in trace square norm allows approximation by finite tensor sums uniformly in \(m\).
For each fixed sum the compressed commutators converge in measure by C1508, hence in trace square norm by their uniform norm bound.
Consequently each telescoping term can be moved into the form \(Q_i I\) times a matrix modulo the ideal, with both that matrix and the remaining sum commuting modulo the ideal with \(Q_i I\).
This checks both hypotheses for successive removals by C1508 (2) and (3), even with a fixed left polar multiplier.

The polar extension lies in the finite coefficient matrix algebra since equivalent support projections have equivalent complements there.
Indeed a maximal matching of the complements leaves defects with orthogonal central supports by polar decomposition, and the defects have equal traces on every central summand, forcing both to vanish.
The positive comparison operator has Brown law equal to its spectral law.
Product trace expansion on powers of the absolute square determines the averaged singular law by compact support.
Lower clipping therefore gives the full logarithm even at negative infinity, and C1505 (6) compares positive logarithms after rescaling.
Zero padding contributes nothing to this comparison.
For \(r<e^{-1}\) the rank limit is dominated at singular value \(x\) by \(1+\log^+x\).
After subtraction at equal ranks the integrands on \(x>0\) decrease as \(\max(\log x,\log r)\), justifying (2) with divergent negative parts allowed.

### Directional test

Continuous lower clippings give Borel \(F\) with local upper bounds.
For each nonconstant slice admitting a finite value at \(w\), C1513 (3) pushes the nonzero companion mass forward by \(\lambda\mapsto w+1/\lambda\).
The normalization constant is finite since
\[
  (1+|w|)^{-1}\le\max(|\lambda|,|1+w\lambda|)
       \le (1+|w|)(1+|\lambda|).
\]
Restoring the corner trace gives mass at most \(hd_i\), and constant and identically minus infinite slices are allowed.

At \(\xi=1\) every direction gives the same translated product Haar tuple.
Conditioning on all but one coordinate excludes polynomial zero sets by induction on a nonzero coefficient and atomlessness in the last coordinate.
Thus C1512 gives rank \(h\) after restoring the trace, with no assumption that the logarithm there is finite.
For each direction separately the coefficients are bounded, and C1514 (1) applies by (4), even to a constant polynomial using degree bound one.
Phase invariance and lower clipping identify its circular mean at radius \(e^{-t}\) with \(f_a(tv)\), including when some \(v_i=0\).
For the limiting section nullity \(\alpha\), C1514 gives \(f_a(tv)+t\alpha\ge l\) for all \(t\ge0\) and a finite limit at infinity.
Hence \(p_a(v)=\alpha\) and \(f_a(0)\ge l\) is finite.
For the nonempty tuple of C1510 this verifies the entire directional hypothesis of C1520 on \(F-l\).
Its cost is \(\sum_i hd_i c_i\), and (1) applies directly with the corner as coefficient algebra.
No simultaneous choice of lengths or discretization of ranks enters.

The cited project statements and locators cover the substantive inputs at these scopes.
I found no missing source for this deduction and did not re-audit the underlying literature or any Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1521_v1.md#statement) | Both logarithmic comparisons, rank, omitted zeros, and the directional test through (5). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1521_v1.md#argument) | Full deduction with tensor coefficients, polar extension, slice potentials, section limits and product integration. |
| [Finding](#finding) | [C1505](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Equation (6) at exponent one for support and singular comparison. |
| [Finding](#finding) | [C1508](../../claims/Yin_C_A1508_v1.md#decision-reviewed-triangular-ideal) | Centrality, matrix ideal and both removal rules on lifted flags. |
| [Finding](#finding) | [C1510](../../claims/Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Common flags, joint spectral law and Brown laws of the remainders. |
| [Finding](#finding) | [C1511](../../claims/Yin_C_A1511_v1.md#decision-reviewed-matrix-substitution) | Matrix substitution method and polar and rank limits at the enlarged coefficient scope. |
| [Finding](#finding) | [C1512](../../claims/Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Generic rank for translated Haar evaluation in a normalized corner. |
| [Finding](#finding) | [C1513](../../claims/Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | Scalar companion formula at a point of finite logarithm and mass scaling. |
| [Finding](#finding) | [C1514](../../claims/Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Equation (1) for each section family and the finite reduced limit. |
| [Finding](#finding) | [C1519](../../claims/Yin_C_A1519_v1.md#decision-initial) | Classes and tests (1) and (3) as stated premises only. |
| [Finding](#finding) | [C1520](../../claims/Yin_C_A1520_v1.md#decision-initial) | Directional hypotheses and integral bound as stated premises only. |
