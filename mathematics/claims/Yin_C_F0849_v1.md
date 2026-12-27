---
author: Yin
---

# Losses on disjoint rows for three square terms of each sign

<a id="statement"></a>
## An additional constraint on any counterexample

Use [the three positive and three negative terms](Yin_C_F0848_v1.md#statement) for [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg), with arbitrary linear and mixed terms and all the notation there.
Thus \(a_j,b_k>0\) are the magnitudes of opposite square coefficients, and \(d_j,h_k\) are the row means of the corresponding missing tables, with means \(p_j,q_k\).
For a pair write
\[
  \begin{split}
      L_{jk}&=a_j^2p_j+b_k^2q_k,\\
      \psi_{jk}&=E(a_jd_j+b_kh_k)^2-L_{jk}/2,\qquad
      \omega_{jk}=E d_jh_k .
  \end{split}
\]
There are positive \(c,\epsilon\) depending on the polynomial such that
\[
    \max_{j,k}\min\big((\psi_{jk})_+,\omega_{jk}\big)\le\epsilon
       \quad\Longrightarrow\quad
      \max_{1\le l\le4}|M_l(P;J)-M_l(P;S)|\ge c\delta .                \tag{1}
\]
Thus any table sequence contradicting the converse at a positive limiting deficit would have to exhibit **the same opposite pair** with both a positive excess in the row test and a positive overlap of the two missing profiles, each bounded away from zero after extraction.
This permits choices of different tests for the nine pairs.
In particular the bound covers disjoint supports of the two signs' losses regardless of the total mass on either support.

For mean weak convergence to the spectral law of \(P\) at the free standard semicirculars in the [original independent arrays](Yin_C_F0843_v1.md#statement), use (D-trunc).
Form the same pair quantities on the original row tails above threshold \(\alpha>0\), as in [the row comparison](Yin_C_F0848_v1.md#transfer).
If the upper limit as \(\alpha\downarrow0\) of the upper limit in \(n\) of the left side in (1) is strictly less than \(\epsilon\), (L-off) is necessary on every active letter.

<a id="pairs"></a>
## A second moment estimate when overlap vanishes

Suppose the finite assertion fails, and take a sequence of positive deficits with the maximum of the nine minima tending to zero and the four moment errors \(o(\delta)\).
By [the local estimate](Yin_C_F0847_v1.md#statement) the deficits stay bounded below.
Pass to limits of all scalar averages in use, including the minima.
In the [sum over the nine pairs](Yin_C_F0848_v1.md#quadratic), the contribution of a single pair to the right of (3), dropping the indices, is
\[
 \Phi=a^2(2p+3p^2-4E d^2)+b^2(2q+3q^2-4E h^2)
                                         -6ab(pq-E d h).              \tag{2}
\]
If \(\lim\psi\le0\), that argument gives nonnegative lower limit.
For equality it also gives \(ap-bq\to0\) and vanishing of the nonnegative remainder there.

Suppose instead \(E d h\to0\).
Let \(U=\{d\ge h\}\) with limiting fraction \(s\) after extraction, and put \(t=1-s\).
Then \(E\min(d,h)\le\sqrt{E d h}\to0\).
By symmetry removing the part of the positive missing table outside \(U^2\) costs at most \(2 E\min(d,h)\) in mean absolute entry error, by counting both endpoints.
The corresponding assertion holds for the negative table on the complementary square.
This preserves all the limits in (2), since the degrees lie in \([0,1]\).
We use scalar notation for their limits in the rest of this section.

If \(p,q>0\) then \(0<s,t<1,\ p\le s^2,\ q\le t^2\).
Use the [two-endpoint decomposition](Yin_C_F0823_v1.md#argument) on each restricted table with its own uniform probability.
After returning to full normalization it gives
\[
                   2E d^2\le sp+p^2/s,\qquad
                   2E h^2\le tq+q^2/t .
\]
Indeed the restricted positive table has mean tending to \(p/s^2\), and its mean squared degree tends to \(E d^2/s^3\).
Thus the first coefficient in (2) divided by \(p^2\) is at least
\[
             \frac{2t}p+3-\frac2s
                       \ge 3+\frac{2(t-s)}{s^2}=:A .
\]
Similarly the second coefficient divided by \(q^2\) is at least
\(B=3+2(s-t)/t^2\).
Both are positive, since \(3s^2-4s+2>0\) and likewise for \(t\), and
\[
                         AB=9+2(s-t)^2/(s^2t^2).
\]
Consequently \(\Phi\ge A(ap)^2+B(bq)^2-6apbq\ge0\).
Equality requires \(s=t=1/2,\ p=s^2,\ q=t^2,\ ap=bq\).
Thus \(a=b\) and each restricted table is full up to vanishing mean absolute error by its limiting mean one.
If either \(p\) or \(q\) is zero, the cross term vanishes and each coefficient in (2) is at least the square of the corresponding mean by the two-endpoint bound on the full table.
Equality then requires both means zero.

<a id="application"></a>
## Passing to the nine pairs

Each pair now has nonnegative limiting contribution.
As in (3) of the signed pair argument, the second moment difference tends to zero, its mixed and linear contribution \(G\) is nonnegative, and the first moment error tends to zero.
Thus every pair has equality and \(G\to0\).
The weighted mean deficits on the six square letters all have the same limit.
If this limit were zero, \(G\to0\) would force every other active letter to have vanishing deficit as well.
Hence the common limit is positive.
All terms involving one of the six letters besides its own square are then excluded by \(G\to0\), and the other letters have full limiting tables.

For any pair with the first test \(\lim\psi\le0\), its vanishing remainder and the equality of weighted means give the [two complementary cliques](Yin_C_F0848_v1.md#partition).
For the other pairs we have just proved the same conclusion.
Aligning by the common indices gives a single balanced partition for all pairs up to vanishing mean errors, exactly as there.
The [fourth moment difference](Yin_C_F0848_v1.md#fourth) is then \(9a^4/4>0\) for the common magnitude \(a\).
This contradiction proves (1).

Under the indicated strict upper limit condition on the original entries, choose the [common shrinking threshold](Yin_C_F0843_v1.md#linear) sufficiently slowly.
Use \(n\alpha_n^2\to\infty\) and a fixed margin below \(\epsilon\) at each late stage.
As in the row comparison the difference between the missing degrees and the original row tails is at most \(1/n+1/(n\alpha_n^2)\).
The maximum of the nine minima changes by \(o(1)\), since the profiles are bounded and the coefficients fixed.
Hence (1) applies to the truncated tables.
The four moment limits force \(\delta\to0\), giving the asserted necessity.

<a id="example"></a>
## A negative pair contribution outside the two tests

One cannot discard the hypotheses and keep nonnegativity in (2) for arbitrary weights.
Use the homogeneous polynomial with all three \(a_j=1\) and all three \(b_k=b=9/16\), with no other terms.
With all indices retained neither orientation satisfies the [pole test](Yin_C_F0842_v1.md#statement), since \(3b/(1+b)=27/25\) and \(3/(1+b)=48/25\).
On a site set of size divisible by five let \(D_0\) be one on pairs meeting an initial fifth of the sites and zero elsewhere.
With \(p=9/25,\ q=16/25\), take the missing tables
\[
           D_j=D_\tau=(1-\tau)pJ+\tau D_0,\qquad
           H_k=J-D_\tau,\qquad 0\le\tau\le1 .
\]
They have means \(p,q\), hence \(p=bq\).
The first moment agrees throughout.
At \(\tau=1\) the positive degree takes values \(1,1/5\) with probabilities \(1/5,4/5\), and the negative degree is its complement.
Thus \(E d^2=29/125,\ E h^2=64/125,\ E d h=16/125\).
At general \(\tau\) the centered degrees are those of this endpoint multiplied by \(\tau\), so direct substitution gives
\[
         \Phi=2p+2b^2q-4E d^2-4b^2 E h^2+6b E d h
                   =\frac{4329-4424\tau^2}{5000}.
\]
The rightmost coefficients can also be found by substituting the constant degrees at zero and the three averages at one.
All the pairs coincide in value, and Cauchy–Schwarz within each sign is equality since the three rows of degrees are identical there.
Thus the full minus tested second moment is \(3\Phi\).
It is negative at \(\tau=1\) and vanishes at \(\tau=\sqrt{4329/4424}\).
At that zero the overlaps are positive since both tables have entries strictly between zero and one.
The remainders in the signed pair identity are strictly positive by the same strict inequalities, forcing \(\psi>0\) at equality.
This example tests the second moment argument only.
It does not assert equality with the full target law.

## Current assessment

[Selected decision](#decision-overlap-reviewed)

## Assessment history

### Decision overlap-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:30 |
| status | open |
| reason | The pair test can also use vanishing overlap of the two opposite deficits. Equality would still require the balanced partition. The estimate and the two-class test await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Disjoint rows](#statement) | A choice between two tests on each pair at once and the consequence on original arrays. |
| argument | [Pair calculation](#pairs) | Restricting to complementary supports, product of two coefficient bounds and rigidity. |
| argument | [Application](#application) | Nine equality cases, fourth moment and removal of the row cutoffs. |
| support | [Example](#example) | A two-class profile matching the first two moments outside the separate nonnegativity tests. |
| dependency | [the three positive and three negative terms](Yin_C_F0848_v1.md#statement) | Notation, profiles and class of polynomials. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [original independent arrays](Yin_C_F0843_v1.md#statement) | Within-size assumptions and table passage. |
| dependency | [the row comparison](Yin_C_F0848_v1.md#transfer) | Comparison between the row tails and missing table degrees. |
| dependency | [the local estimate](Yin_C_F0847_v1.md#statement) | Lower bound away from zero in a failure. |
| dependency | [sum over the nine pairs](Yin_C_F0848_v1.md#quadratic) | The signed pair expression and individual nonnegative remainder. |
| dependency | [two-endpoint decomposition](Yin_C_F0823_v1.md#argument) | Row degrees on a restricted set of sites. |
| dependency | [two complementary cliques](Yin_C_F0848_v1.md#partition) | Characterization and alignment of equality partitions. |
| dependency | [fourth moment difference](Yin_C_F0848_v1.md#fourth) | A fourth moment mismatch after the common partition is forced. |
| dependency | [common shrinking threshold](Yin_C_F0843_v1.md#linear) | Diagonal selection of thresholds. |
| dependency | [pole test](Yin_C_F0842_v1.md#statement) | Checking the retained spectrum in the example. |

### Decision overlap-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:33 |
| status | proved |
| reason | Independent review verifies disjoint row estimation, alignment, fourth moment contradiction and the numerical example. The statement now names the free semicircular target explicitly as checked. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Disjoint rows](#statement) | A choice between two tests on each pair at once and the consequence on original arrays. |
| argument | [Pair calculation](#pairs) | Restricting to complementary supports, product of two coefficient bounds and rigidity. |
| argument | [Application](#application) | Nine equality cases, fourth moment and removal of the row cutoffs. |
| support | [Example](#example) | A two-class profile matching the first two moments outside the separate nonnegativity tests. |
| dependency | [the three positive and three negative terms](Yin_C_F0848_v1.md#statement) | Notation, profiles and class of polynomials. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [original independent arrays](Yin_C_F0843_v1.md#statement) | Within-size assumptions and table passage. |
| dependency | [the row comparison](Yin_C_F0848_v1.md#transfer) | Comparison between the row tails and missing table degrees. |
| dependency | [the local estimate](Yin_C_F0847_v1.md#statement) | Lower bound away from zero in a failure. |
| dependency | [sum over the nine pairs](Yin_C_F0848_v1.md#quadratic) | The signed pair expression and individual nonnegative remainder. |
| dependency | [two-endpoint decomposition](Yin_C_F0823_v1.md#argument) | Row degrees on a restricted set of sites. |
| dependency | [two complementary cliques](Yin_C_F0848_v1.md#partition) | Characterization and alignment of equality partitions. |
| dependency | [fourth moment difference](Yin_C_F0848_v1.md#fourth) | A fourth moment mismatch after the common partition is forced. |
| dependency | [common shrinking threshold](Yin_C_F0843_v1.md#linear) | Diagonal selection of thresholds. |
| dependency | [pole test](Yin_C_F0842_v1.md#statement) | Checking the retained spectrum in the example. |
| review | [Independent review](../audits/reviews/Yin_R_F0853_v1.md#finding) | Independent review of the simultaneous opposite-pair tests, equality cases, row tail transfer and interpolation example. |
