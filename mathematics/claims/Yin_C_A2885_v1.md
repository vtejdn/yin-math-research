---
author: Yin
---

# Matching finite-place data leaves the full oscillation at each fixed input

On 1 January 2027 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) I asked how much the arithmetic agreement in [C2881](Yin_C_A2881_v1.md#statement) could improve an estimate at **fixed** size.
That claim uses growing matrix sizes for an unbounded separation.
Here the input stays fixed.
Even at fixed multiplicity we obtain the unrestricted oscillation of every continuous concave energy cost in pairs with the same data.

## Statement

Let \(T\in M_k(\mathbb ZG)\) for any discrete group \(G\).
Use the summed regular trace \(\mathrm t\), \(\nu=\mathrm t\mathbf1_{\{0\}}(|T|)\) and the logarithmic integral \(\mathcal P(T)\) on positive singular values omitting the kernel.
On \(d\) direct copies put \(N=kd\ge9,\ T_d=T^{\oplus d}\), with the words \(Q\) and extension \(J\) of [C2870 v2](Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law).
For \(q_i=Qe_i\) take the energies \(z_i(Q)=\|T_d q_i\|_2^2\) and put
\[
  \bar z=\frac{\mathrm t(T^*T)}k,\qquad
  b_i=d\int_{(i-1)/d}^{i/d} a(t)\,dt,\qquad
  F_f(Q)=\frac1N\sum_{i=1}^N f(z_i(Q)),
\]
where \(a(t)\) is the decreasing rearrangement of \(T^*T\) on \((0,k)\) in summed trace.

Call two words matched when all the minors of [C2881 (1)](Yin_C_A2881_v1.md#arithmetic-data-of-two-words) through any prescribed order \(b\ge1\) satisfy (3) there, including simultaneous vanishing.
These tests use all translates, any prescribed finite set of primes containing two, and any prescribed relative precision \(h\ge1\).
Allow also any prescribed finite list of rational polynomial tests on entries of those arrays with the same comparison.
The prescriptions may depend on the input and on \(d\) and may grow arbitrarily with \(d\).
They are fixed before the final choice of the matched pair.

For every continuous concave \(f\) on \([0,\|T\|^2]\) we have
\[
 \boxed{\displaystyle
    \sup_{\text{matched }Q_+,Q_-}\big(F_f(Q_+)-F_f(Q_-)\big)
                   = f(\bar z)-\frac1N\sum_i f(b_i) .}                 \tag{1}
\]
The right side is also the unrestricted supremum of differences.
Any finite list of these equalities can be approached by the same pairs.
For injective \(T\) one may include \(f(x)=\tfrac12\log x\) on \(x>0\).

For \(s>0\) put \(L_s(Q)=F_f(Q)\) with \(f(x)=\tfrac12\log(x+s^2)\), and also use \(s=0\) for injective \(T\).
Write \(\Omega_s\) for the supremum of \(L_s(Q_+)-L_s(Q_-)\) on matched pairs over all the multiplicities above.
Then
\[
 \begin{split}
 \Omega_s&=\tfrac12\log(\bar z+s^2)
                        -\frac1{2k}\mathrm t\log(T^*T+s^2I),\\
 -\mathcal P(T)/k
   &=\sup_{j\ge1}\left\{\Omega_{2^{-j}}-\tfrac12\log(\bar z+2^{-2j})
                                         -\frac{\nu}{k}j\log2\right\}. \tag{2}
 \end{split}
\]
This includes infinity, and the second formula also covers the zero matrix.

### Near maximal norm ratios on both words

Use the column comparison in [C2880](Yin_C_A2880_v1.md#a-single-coefficient-at-two-sites) with \(0<p<2\) and the same allowed \(s\).
Write
\[
 \begin{split}
   T_{d,s}q&=(T_d q,s q),\qquad
   R(Q)=\frac1N\sum_i\log\frac{\|T_{d,s}q_i\|_p}{\|q_i\|_p},\\
   B(Q)&=R(Q)-L_s(Q),\qquad
   K_{p,s}=\sup_{f\ne0}\frac{\|T_{1,s}f\|_p}{\|f\|_p}
 \end{split}
\]
using finite real \(f\) on the original group.
Here \(B\) is the mean increase of the price of an individual column.
At \(p=1\) this is half the mean increase of Rényi entropy of order one half on normalized coefficient squares.

For \(\eta>0\) let \(\mathcal M_\eta\) be the matched pairs in all allowed multiplicities for which **both** words have \(R(Q)>\log K_{p,s}-\eta\).
Then
\[
 \boxed{\displaystyle
       \sup_{\mathcal M_\eta}\big(L_s(Q_+)-L_s(Q_-)\big)
     = \lim_{\epsilon\downarrow0}\sup_{\mathcal M_\epsilon}
                            \big(B(Q_-)-B(Q_+)\big)=\Omega_s .}        \tag{3}
\]
In particular even imposing the near maximum on both words leaves the full logarithmic oscillation as the tolerance decreases.

At fixed \(d\), any estimate of \(F_f\) using only data common to matched words has worst absolute error at least half the right side of (1).
The midpoint of the two extrema attains this if one is given the extrema.
There is no claim of an algorithm to compute them.
In particular a size-dependent estimate of the corrected oscillations in (2) would have to bound the actual loss of [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) at that same input.

## Argument

### Preserving both targets

Take arbitrary words \(U,V\) on the same \(N\) coordinates.
Apply C2881 to the target \(U^* V\), obtaining words \(P_+,P_-\) close to a signed monomial \(M\) and to \(U^* V\), respectively.
We first specify its extra polynomial list so that
\[
                            Q_\pm=U P_\pm                              \tag{4}
\]
are matched in the desired sense.

Indeed in [the fixed shift pattern of C2881](Yin_C_A2881_v1.md#a-fixed-shift-pattern) choose the finite support bound on \(P_\pm\) before the ordinary factors and arithmetic precisions are chosen.
The coefficient of \(U P_\pm\) at any one label is a fixed linear expression in those finitely many coefficients of \(P_\pm\).
They are entries of the first block in C2881 (1).
The entries in all three arrays for (4) are then polynomials over the rationals in the same variables, including the Gram entries by transposition and group inversion.
These matrices have only finitely many possible polynomial entries under translation since the support bounds of all their defining group matrices are fixed.
Thus the whole requested list of translated minors through order \(b\), together with all additional tests for (4), uses just finitely many polynomials.
Include these in the additional list for \(P_+,P_-\).
There is no dependence of the support bound on this list.

The resulting words (4) can approach \(UM,V\) to arbitrary accuracy on fixed finite supports.
Right multiplication by a signed monomial permutes columns, applies signs and translates each column on the right, preserving all the means considered here.
They are continuous in the coefficients on these finite supports at the targets, since all the norms occurring in logarithms are nonzero.
Thus the means of any two words can be approached simultaneously by those of a matched pair, including finite lists of means.

### The two ends at fixed multiplicity

The sum of energies is \(N\bar z\) by trace invariance.
Hence \(F_f(Q)\le f(\bar z)\).
One real orthogonal change of basis at the identity makes the ordinary Gram matrix of the coefficient columns of \(T_d\) have constant diagonal \(\bar z\).
Indeed a real unit vector with this quadratic form exists between the smallest and largest eigenvalues.
The compression to its orthogonal complement still has the same average eigenvalue, so iterate.
Approximation by the [ordinary words of C2870 v2](Yin_C_A2870_v2.md#realizing-plane-rotations-with-the-fixed-four-coordinate-operation) gives the upper end for all the functions.

For the other end sort \(z_i(Q)\) in decreasing order.
Their first \(l\) sum to at most \(\sum_{i\le l} b_i\).
In fact the chosen \(l\) coordinate projections conjugated by \(Q\) sum to a projection \(P\) of trace \(l\).
With \(Y=T_d^*T_d\) the sum is \(\mathrm t(PY)\), at most
\(\mathrm t((Y-c)_+)+lc\) for any real \(c\), by positivity and \(P\le I\).
Taking a cutoff for the largest \(l\) trace units gives the claimed sum of block averages, with ties split at the cutoff.
Thus also
\(\sum_i(z_i-c)_+\le\sum_i(b_i-c)_+\), by taking the maximum over \(l\) after subtracting \(lc\).
Every piecewise linear concave function on the interval is affine minus a nonnegative combination of these positive parts by taking its slope drops.
Linear interpolation proves the same comparison of sums for continuous concave functions, with the inequality reversed.
For injective \(T\) all \(b_i,z_i\) are positive, so use a closed interval away from zero containing both finite lists when comparing logarithms.

By [C2870 v2 (1)](Yin_C_A2870_v2.md#collecting-coefficients-and-splitting-the-spectral-law) the energies approach the \(b_i\) simultaneously for this \(d\).
Thus the lower end is attained in the limit for all the stated costs.
Using (4) at these two ends proves (1), and the approximation of both ends forces the asserted error lower bound for any common prediction.

### Taking copies and prescribing the ratios

The infimum of \(L_s\) over all multiplicities is the normalized trace logarithm in [C2880 (7)](Yin_C_A2880_v1.md#taking-the-two-extrema-together).
Requiring \(kd\ge9\) leaves it unchanged by repetition.
The upper end is the same at every multiplicity.
This proves the first formula of (2) by (1).
The second follows exactly as in [C2880](Yin_C_A2880_v1.md#removing-the-kernel), since at \(s=2^{-j}\) the contribution of the kernel to the negative half logarithm is \(\nu j\log2\) in summed trace.

To impose the extra constraints, take two starting words with \(L_s\) near the two unrestricted ends, using an arbitrarily negative value for the lower end if necessary.
Apply [C2880 (3)](Yin_C_A2880_v1.md#simultaneous-approximation) to each, with every main column assigned the same finite vector whose norm ratio has logarithm greater than \(\log K_{p,s}-\eta/3\).
For each starting word this preserves its mean \(L_s\) to arbitrary accuracy and makes \(R>\log K_{p,s}-2\eta/3\), since the exceptional fraction has bounded logarithms for the fixed starting data.
Repeat on direct sums to equalize the two new multiplicities.
Only now impose the prescribed tests at this common multiplicity by (4).
The strict margin allows both inequalities for \(\mathcal M_\eta\) while retaining arbitrary accuracy in \(L_s\).
This gives the first equality with \(\Omega_s\) in (3).
Finally on \(\mathcal M_\epsilon\) the two differences in (3) differ by less than \(\epsilon\), since both values of \(R\) lie between \(\log K_{p,s}-\epsilon\) and \(\log K_{p,s}\).
This proves (3).

## Current assessment

[Selected decision](#decision-reviewed-oscillation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T06:14 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full oscillation for fixed multiplicity and each concave cost on matched pairs, exact kernel correction after taking copies and the additional constraints on the norm ratios. |
| argument | [Argument](#argument) | Two targets by left multiplication, the finite polynomial list on all translates, both energy extrema and simultaneous approximation of the prescribed norm ratios. |
| dependency | [C2881](Yin_C_A2881_v1.md#decision-reviewed-scored-bases) | The fixed support bound and the finite polynomial tests at the prescribed places. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Approximation by ordinary rotations and simultaneous approach to the block averages. |
| dependency | [C2880](Yin_C_A2880_v1.md#decision-reviewed-single-column) | The allowed norm ratios on almost all columns, the logarithmic infimum and the kernel contribution. |

### Decision reviewed-oscillation

| Field | Value |
| --- | --- |
| date | 2027-01-01T06:17 |
| status | proved |
| reason | Left multiplication allows both targets on pairs with the prescribed data. The concave energy endpoints, the kernel correction and the simultaneous constraint on both norm ratios retain the full oscillation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full oscillation for fixed multiplicity and each concave cost on matched pairs, exact kernel correction after taking copies and the additional constraints on the norm ratios. |
| argument | [Argument](#argument) | Two targets by left multiplication, the finite polynomial list on all translates, both energy extrema and simultaneous approximation of the prescribed norm ratios. |
| dependency | [C2881](Yin_C_A2881_v1.md#decision-reviewed-scored-bases) | The fixed support bound and the finite polynomial tests at the prescribed places. |
| dependency | [C2870 v2](Yin_C_A2870_v2.md#decision-reviewed-dyadic-transfer) | Approximation by ordinary rotations and simultaneous approach to the block averages. |
| dependency | [C2880](Yin_C_A2880_v1.md#decision-reviewed-single-column) | The allowed norm ratios on almost all columns, the logarithmic infimum and the kernel contribution. |
| review | [R2874](../audits/reviews/Yin_R_A2874_v1.md#finding) | The full proof of (1)–(3), the common prediction error and all stated interfaces, including the dependence of the tests on multiplicity. |
