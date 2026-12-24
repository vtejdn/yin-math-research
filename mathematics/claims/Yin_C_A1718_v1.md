---
author: Yin
---

# Integer rank and a uniform singular value bound below two nonperiodic orbits

A single nonperiodic orbit suffices to connect two singular periodic parts.
Below the threshold of two such orbits, a one-variable calculation gives integer rank, a power estimate for all positive singular values and membership of the Moore–Penrose inverse in the division closure.
The power depends on the actual rank even when the polynomial equivalence used to isolate the orbit has much larger size.

I obtained the threshold result for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract).

## Statement

Take a complex matrix pencil
\[
           T=A_0-\sum_{i=1}^q A_i g_i,\qquad
           A_i\in M_n(\mathbb C),\qquad \det A_0\ne0
\]
over any torsion-free discrete group \(\Gamma\), with arbitrary labels \(g_i\).
Let \(b_k\) count words of length \(k\) with nonzero product of the normalized matrices \(A_0^{-1}A_i\), \(1\le i\le q\).
Suppose
\[
                           \liminf_{k\to\infty} b_k/k<2 .            \tag{1}
\]
More generally, it suffices to have subexponential growth and at most one nonperiodic orbit in [C1715](Yin_C_A1715_v1.md#statement).

Then \(r=\operatorname{rk}T\) for the trace \(\mathrm t\) summed on diagonals is an integer and is determined by finitely many tests of group words for equality with \(e\), fixed by the coefficients.
The Moore–Penrose inverse \(T^\dagger\) and the two kernel projections for \(T,T^*\) have entries in the division closure \(D_\Gamma\) of \(\mathbb C\Gamma\) in the affiliated ring.
For \(r>0\),
\[
             \mathrm t\mathbf1_{(0,s]}(|T|)\le C s^{1/r}
                      \qquad(0<s\le1),                             \tag{2}
\]
where \(C\) depends only on the list of coefficient matrices, uniformly in the labels and the torsion-free group.
The exponent is sharp for each positive rank.
The omitted-zero logarithmic determinant satisfies \(\mathcal P(T)\ge-Cr\), including value zero at \(r=0\).
For integral coefficients one can choose a uniform \(C\) for bounded size and bounded total sum of the entrywise absolute values over the whole coefficient list.

## Argument

### A single affine label

Condition (1) gives the more general hypothesis by C1715.
Thus in [C1717 (1)–(3)](Yin_C_A1717_v1.md#statement) the residual matrix has the form \(Z=Z_0+Z_1 v\), allowing \(Z_1=0\).
If \(v=e\), take its ordinary complex rank \(k\).
Otherwise take \(k\) to be the rank of \(Z_0+xZ_1\) over \(\mathbb C(x)\).
Indeed the law of \(v\) is Haar on the circle, since it has infinite order.
A nonzero minor of size \(k\) stays nonzero outside a finite set and all larger minors vanish identically, giving \(\operatorname{rk}Z=k\) in the trace sense.
The zero matrix case is immediate.
It follows that
\[
                         r=n-h_1-h_2+k                              \tag{3}
\]
is integral and involves only the periodic product tests and possibly one additional word test for each of the finitely many possible choices.
For \(k>0\) choose a \(k\)-square submatrix \(L\) invertible in this calculation.
The inverse of \(L\) has entries in \(D_\Gamma\) by the adjugate formula.
Embedding that inverse back with exchanged row and column selections and zeros elsewhere gives an inner inverse of \(Z\), by ordinary elimination at full rank over the constant or rational function field.
In the latter case evaluation is valid because every nonzero polynomial in \(v\) is injective.
For \(k=0\) the zero matrix is an inner inverse.
The [inner inverse argument of C1717](Yin_C_A1717_v1.md#inner-inverses) now gives the assertion for \(T^\dagger\), and subtraction of the two support projections from the identity gives that for the kernels.

### Keeping the exponent in the original rank

A size \(l>0\) invertible affine polynomial matrix on a single Haar label has inverse upper tail \(O(t^{-1/l})\) for \(t\ge1\).
Here invertibility is in the affiliated ring.
In fact the adjugate is uniformly bounded on the circle, and the nonzero determinant polynomial has degree at most \(l\).
Near a zero on the circle it is bounded below in modulus by a positive constant times angular distance to the power of that zero's multiplicity.
The resulting arc length estimate gives the assertion, including the case of no zeros by boundedness.
This applies to \(L\) of size \(k>0\), with an ordinary bounded inverse when \(v=e\).
Likewise the inverse of each \(Q_b\) in C1717 (2) has upper tail \(O(t^{-1/d_b})\) if \(d_b>0\), by summing the estimates on its diagonal blocks.
For \(d_b=0\) use the identity bound.

In the matrix \(B\) of C1717 (2) keep the rows and columns belonging to \(Q_1,Q_2\), the \(k\) rows selecting \(L\) in the second block row and the \(k\) columns selecting \(L\) in the fourth block column.
After permuting columns the compression is upper triangular with diagonal \(Q_1,L,Q_2\), omitting empty parts.
All off-diagonal entries are uniformly bounded.
This square compression has size \(\operatorname{rk}B\) by the elimination in C1717 and is injective.
For \(k=0\) the same assertion uses just \(Q_1,Q_2\).

Let \(d=d_1+k+d_2\).
Every path through the inverse of the compression uses each of the three inverses at most once.
For \(d>0\) apply the sum and product comparisons of [C1710 (3)](Yin_C_A1710_v1.md#elementary-tail-comparisons) using thresholds \(t^{d_1/d},t^{k/d},t^{d_2/d}\) on the factors of positive exponent and norm bounds on the rest.
This gives an inverse upper tail \(O(t^{-1/d})\) at a constant multiple of \(t\), hence also at \(t\).
For \(d=0\) the inverse is uniformly bounded.
By C1717 (3) and (3) here, \(d\le r\).

The positive singular count of \(B\) at \(s\) is at most that of the compression, since their ranks agree and the upper tail of the compression is bounded by the upper tail of \(B\) by contraction on both sides.
The compression estimate follows from its inverse tail at \(1/(2s)\) for small \(s\), using polar decomposition.
All stable changes taking \(T\) to \(B\) have uniformly bounded norms and inverse norms.
They likewise compare the positive singular counts at constant changes of threshold by rank equality and the same upper tail inequality.
Identity summands contribute nothing below one.
This gives (2) after increasing the constant for thresholds away from zero.
Only finitely many matrices and choices of minors enter for fixed coefficients.

Integrating (2) against \(ds/s\) from zero to one bounds the negative logarithmic part by \(Cr\).
For integral data, deleting identically zero coefficient letters does not affect the word counts or evaluated matrix.
The bounded size and total coefficient sum then leave only finitely many ordered coefficient lists.

Finally take \(I-J_r(1)g\) for a single generator of infinite order.
There is just one surviving word at each length, and the [Jordan example in C1710](Yin_C_A1710_v1.md#failure-of-the-second-moment-and-sharpness) gives the matching lower count.

## Current assessment

[Selected decision](#decision-reviewed-one-orbit)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:57 |
| status | open |
| reason | The rank dependence, sharpness and three applications await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integer rank and finite tests, division closure, sharp power in the rank and uniform logarithmic bound. |
| argument | [Argument](#argument) | Cyclic residual, compression of full rank and inverse tails with dimension weights. |
| dependency | [C1715](Yin_C_A1715_v1.md#decision-reviewed-orbit-count) | Condition on the word count giving at most one nonperiodic orbit. |
| dependency | [C1717](Yin_C_A1717_v1.md#decision-initial) | Stable matrix, dimension control, rank and inner inverses. |
| dependency | [C1710](Yin_C_A1710_v1.md#decision-reviewed-critical-words) | Elementary tail comparisons (3) and sharp Jordan example. |

### Decision reviewed-one-orbit

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:59 |
| status | proved |
| reason | Full-rank compression retains exactly one affine label between the cycle blocks. The degree estimate controls its inverse paths by the original rank. R1678 verifies the threshold, the division closure assertion and sharpness with the input checked by R1677. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integer rank and finite tests, division closure, sharp power in the rank and uniform logarithmic bound. |
| argument | [Argument](#argument) | Cyclic residual, compression of full rank and inverse tails with dimension weights. |
| dependency | [C1715](Yin_C_A1715_v1.md#decision-reviewed-orbit-count) | Condition on the word count giving at most one nonperiodic orbit. |
| dependency | [C1717](Yin_C_A1717_v1.md#decision-reviewed-crossing-pencil) | Stable matrix, dimension control, rank and inner inverses. |
| dependency | [C1710](Yin_C_A1710_v1.md#decision-reviewed-critical-words) | Elementary tail comparisons (3) and sharp Jordan example. |
| review | [R1678](../audits/reviews/Yin_R_A1678_v1.md#finding) | Independent inspection of the full threshold theorem and sharpness, conditional on C1717. |
