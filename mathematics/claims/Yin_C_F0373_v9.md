---
author: Yin
---

# Physical singular values and the flagged-site determinant for the critical Wigner product

<a id="statement"></a>
## Square-root dimension and the remaining ordinary loss

Use the [critical first-color law](Yin_C_F0373_v1.md#statement) for the [scalar determinant Task](../tasks/Yin_T_F0014_v1.md#contract).
Thus \(X\) has zero diagonal and independent strict upper entries \(M_{ab}/(\sigma\sqrt N)\), where the independent symmetric integers satisfy \(\Pr(|M_{ab}|=k)=k^{-4}/\zeta(4)\), \(k\ge1\), and \(\sigma=\sqrt{15}/\pi\).
The independent symmetric \(Y,Z\) have independent signs divided by \(\sqrt N\) on and above their diagonals.
Let \(P=(2+X)(XY+YX+ZYZ)\), \(U_N(z)=N^{-1}\log|\det(P-z)|\), and \(u(z)=\tau\log|(2+s_x)(s_xs_y+s_ys_x+s_zs_ys_z)-z|\) at free standard semicirculars.

For every fixed \(z\notin\mathbb R\) there are constants \(K_z,c_z,C_z>0\) with the following properties.
At most \(C_z\sqrt N\) singular values of the original physical \(P-z\) are below \(c_z\) with probability tending to one and almost surely eventually along dyadic sizes under each cross-size coupling.
For every deterministic \(b_N\to\infty\) with \(b_N=o(\sqrt N)\), the finite lower-clipped statistic satisfies
\[
  \frac1N\sum_{j=1}^N \log\max\{s_j(P-z),e^{-b_N}\}\longrightarrow u(z)
\]
in probability through all dimensions and almost surely on the dyadics under every coupling.
Equivalently the entire ordinary downward loss, up to a finite error vanishing in those senses, is
\[
  \frac1N\sum_{j=1}^N\log^+(e^{-b_N}/s_j(P-z)),
\]
using infinite loss if an exact zero occurs.
No subtraction of two infinite values is used.
The [three-block determinant](#flagged-determinant) also expresses the ratio to the sound starting determinant on the sites of raw magnitudes exceeding \(K_z\sqrt N\).
It has dimension at most \(6J_T\) with \(J_T\) the number of those edges; its remaining random tail values appear in all of their true occurrences.
The ordinary lower bound at scales deeper than this clip, under every permitted coupling at \(z=i\), remains open.

<a id="argument"></a>

<a id="physical-tail-space"></a>
## The physical determinant on the flagged coordinate space

Fix \(z\notin\mathbb R\) and use the small *fixed* \(K_z\) from the [critical recurrence theorem](Yin_C_F0373_v7.md#critical-recurrence).
Take the original pure \(k^{-4}\) law, \(T=K_z\sqrt N\), \(X_0=X^{[T]}\), \(A_0=2+X_0\), \(B_0=X_0Y+YX_0+ZYZ\), and \(P_0=A_0B_0\).
There are constants \(C_z<\infty\), \(c_z'>0\) such that, with probability tending to one and eventually almost surely on dyadic sizes under every coupling,
\[
        \|P_0\|\le C_z,\qquad s_{\min}(P_0-z)\ge c_z',
        \qquad J_T\le C_z\sqrt N .
 \tag{1}
\]
The norm and count guards follow from the preceding proof at the fixed small multiplier.
For the inverse write \(S_0=|A_0|^{1/2}\), \(Q_0=\mathbf1_{(-\infty,0)}(A_0)\), \(J_0=I-2Q_0\), \(C_0=S_0B_0S_0\), \(R_0=(C_0-z)^{-1}\), \(D_0=I_{Q_0}+2zQ_0 R_0 Q_0\).
The small fixed cutoff was chosen so that \(D_0\) is within \(1/2\) of \(-I_{Q_0}\) on the guards and hence \(\|D_0^{-1}\|\le2\).
In \(Q_0\oplus Q_0^\perp\), \(I+2zR_0Q_0\) is block lower triangular with diagonal \(D_0,I\), and off-diagonal norm at most \(2|z|/|\operatorname{Im}z|\).
Its inverse is uniformly bounded there.
Since \(C_0-zJ_0=(C_0-z)(I+2zR_0Q_0)\), the inverse of \(J_0C_0-z\) is uniformly bounded.
Finally write \(P_0=UV\) with \(U=S_0,\ V=J_0S_0B_0\), giving \(VU=J_0C_0\).
The identity
\[
 (UV-z)^{-1}=-z^{-1}I+z^{-1}U(VU-z)^{-1}V
\]
then proves the physical least-value claim without inverting \(S_0\).

Write \(\Delta=X-X_0\), of rank at most \(2J_T\).
The exact expansion
\[
     P-P_0
      =\Delta B_0 + A_0(\Delta Y+Y\Delta)+\Delta(\Delta Y+Y\Delta)
\]
has its column space contained in the sum of the three ranges \(\operatorname{ran}\Delta,\operatorname{ran}A_0\Delta,\operatorname{ran}A_0Y\Delta\).
Thus \(\operatorname{rank}(P-P_0)\le6J_T\), and no more than \(6J_T\) singular values of the original physical \(P-z\) can be below \(c_z'\) on (1).
For any deterministic \(b_N\to\infty\) with \(b_N=o(\sqrt N)\), write \(s_j=s_j(P-z)\).
Then
\[
       U_N(z)=u(z)-\frac1N\sum_j\log^+(e^{-b_N}/s_j)+o_{\Pr}(1),
 \tag{2}
\]
and the error tends to zero almost surely on the dyadics under every coupling.
In fact outside summable failures \(\|P-z\|\le N^{D_z}\) by the full Hilbert--Schmidt input guards.
Rank interlacing gives difference of normalized log tests clipped to \([-b_N,D_z\log N]\) at most \(6J_T(b_N+D_z\log N)/N=o(1)\) on (1).
The reference clip equals its ordinary value eventually on (1), and the starting ordinary logarithm tends to \(u(z)\) in the two claimed senses.
This proves (2) and applies all the way to within \(o(\sqrt N)\) logarithmic units of the original physical bottom.

<a id="flagged-determinant"></a>
## Exact determinant on the flagged edge sites

There is an exact smaller determinant for the remaining ordinary comparison.
Let \(E\) include the \(s\le2 J_T\) distinct physical sites incident to flagged edges, as an \(N\)-by-\(s\) coordinate isometry, and \(\Lambda=E^{\mathsf T}\Delta E\), so that \(\Delta=E\Lambda E^{\mathsf T}\).
The flags, unflagged first-color values and \(Y,Z\) determine \(E,A_0,B_0\) without the restored integer magnitudes.
On the guards (1) let \(\mathcal U=(E,A_0E,A_0YE)\) and let \(\mathcal V\) have the following three block rows:
\[
 \Lambda E^{\mathsf T}B_0+\Lambda^2 E^{\mathsf T}Y
       +\Lambda(E^{\mathsf T}YE)\Lambda E^{\mathsf T},
 \qquad \Lambda E^{\mathsf T}Y,\qquad \Lambda E^{\mathsf T}.
\]
Multiplication gives exactly \(P=P_0+\mathcal U\mathcal V\).
The matrix determinant lemma yields
\[
   \frac{\det(P-z)}{\det(P_0-z)}
       =\det_{3s}\bigl(I+\mathcal V(P_0-z)^{-1}\mathcal U\bigr).
 \tag{3}
\]
Every independent tail variable here still occurs in all the original places, including \(\Lambda^2\) and the sandwiched term.
The determinant is taken in dimension at most \(6J_T=O(\sqrt N)\) on (1); when no edges are flagged it equals one.
The growth of \(\|\Lambda\|\) costs at most polynomial norms on the original input guards, so the positive part of the normalized log of this smaller determinant is \(o(1)\).
Bounding its negative log on the \(N\)-scale is the remaining obligation for an arbitrary-coupling lower limit.

## Current assessment
[Selected decision](#decision-physical-tail-space-reviewed)

## Assessment history

### Decision physical-tail-space-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:15 |
| status | open |
| reason | A candidate physical-space inverse and rank comparison gives the square-root count, sub-square-root logarithmic clipping limit and exact flagged-site determinant. The remaining small determinant is not estimated. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Physical singular values](#statement) | Critical fixed integer model, every prescribed nonreal shift, fixed lower threshold, varying clipping depth and coupling. |
| argument | [Full proof](#argument) | Uniform physical inverse of the starting matrix, rank comparison, clipped logarithm and exact smaller ratio. |
| support | [Physical inverse and rank](#physical-tail-space) | Cayley compression, cyclic inverse, number of flagged pairs, finite-variation logarithmic comparison and lower excess. |
| support | [Flagged-site ratio](#flagged-determinant) | Three original column ranges, linear and quadratic repeated-entry terms, determinant identity and positive log size. |
| dependency | [Critical small-cutoff estimates](Yin_C_F0373_v7.md#critical-recurrence) | Bounded core and other colors, negative compression close to minus identity, binomial count and ordinary starting log. |
| dependency | [Negative compression](Yin_C_F0358_v3.md#argument) | Original finite-dimensional block factorization at the prescribed nonreal point. |

### Decision physical-tail-space-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:23 |
| status | proved |
| reason | A uniformly invertible smaller-cutoff reference and the rank of the restored physical perturbation give the stated deep-log and flagged determinant reductions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original physical matrix](#statement) | Each specified nonreal point of the pure critical law, square-root bad dimension, deep clipping and arbitrary-coupling dyadic conclusions. |
| argument | [Uniform reference inverse and rank](#argument) | Ordinary starting convergence, cyclic inverse, three true correction ranges and clipped log comparison. |
| support | [Exact flagged determinant](#flagged-determinant) | The same restored integers in all linear and quadratic terms with dimension at most six times the true flag count. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0380_v9.md#physical-tail-whole-proof) | Both probability modes, original normalization and the residual lower-bound problem. |
