---
author: Yin
---

# Entropy and monotone logarithm recovery from finite group ring powers

For Yin on A0006 v2 along S49, I considered on 2 January 2027 UTC the consecutive differences now available in C3077.
The resulting probability law costs only rational power traces at each finite cutoff.
Its entropy and the relative entropy of the circle law have opposite scale corrections as in C3076.
The omitted logarithm itself has an increasing approximation after a change of sign, even when the kernel is unknown.

## Statement

### Finite observations

Let \(A\in M_k(\mathbb ZG)\), \(k\ge1\), on any discrete group have at most three signed terms per row and column counting multiplicities.
Take the finite group ring unitary \(U\) of C2207 on \(G\times\mathbb Z^4\), of order \(128k\) as a matrix, with \(4096U\) integral.
Use regular left convolution, trace summed on matrix diagonals as \(\mathrm t\), summed nullity \(\nu\) and logarithmic integral \(\mathcal P\) omitting zero.
Put
\[
  t_n=\mathrm t(U^n)/(128k),\quad p_n=t_{n-1}-t_n\quad(n\ge1),
             \qquad t_0=1,\quad \alpha=\nu(A)/(4k).
\]
All \(p_n\) are strictly positive rationals.
They give a probability law for \(N\in\{1,2,\ldots,\infty\}\) on adding mass \(\alpha\) at infinity.
Write \(h_0=0,\ h_n=\sum_{j=1}^n1/j\).
The quantities
\[
  C_m=\sum_{n=1}^m p_n h_{n-1}
             =\sum_{j=1}^{m-1}(t_j-t_m)/j,\qquad
  B_m=C_m+(5t_m-7/2)\log2
\]
satisfy
\[
       B_{m+1}>B_m\quad(m\ge18),\qquad
             \sup_{m\ge18} B_m=-\mathcal P_G(A)/(4k).                 \tag{1}
\]
The right side may be infinite.
Only the rational \(t_0,\ldots,t_m\) are needed to form the two coefficients in \(B_m\), with no nullity input.
A strictly increasing rational lower approximation is also available using these traces.

### The two entropies

Let \(\omega\) be the probability measure in C3077 (2) and let \(s\) have law \(\omega\).
Set \(\ell=\log(1/s)\) on \(s>0\), \(\ell=0\) on \(s=0\), and
\[
     D=\mathbb E\ell=-\frac{\mathcal P(A)}{4k}+(1/4-\alpha)\log4 .
\]
Let \(J=\lfloor\ell\rfloor\) on \(s>0\) and \(J=\infty\) at zero.
Write \(H\) for discrete Shannon entropy with natural logarithms and the convention \(0\log0=0\).
Let \(\mu\) be Haar probability on the circle, \(\rho=(\mu+\delta_1)/2\) and \(\gamma\) the law of \(U\) under normalized trace.
The relative entropy \(K\) of \(\gamma\) with respect to \(\rho\) is the integral of \(f\log f\) with \(f=d\gamma/d\rho\) against \(\rho\).

If \(D<\infty\), these entropies are finite and
\[
    |H(N)-D-H(J)|\le 15,\qquad |K-D+H(J)|\le 15,\qquad
                          H(J)\le 2+\log(2+D).                         \tag{2}
\]
Always
\[
     H(N)\ge D-3,\qquad K\ge D/2-2,\qquad
     H(N)=\sup_{m\ge1}\left(-\sum_{n=1}^m p_n\log p_n-t_m\log t_m\right).
                                                                         \tag{3}
\]
Thus both entropies are infinite if \(D=\infty\).
The reference atom in \(\rho\) permits all singular inputs.
For injective inputs it can be dropped, subtracting \(\log2\) from \(K\).

For every given group or class the individual lower bound of A0006 is equivalent to finiteness of either entropy for all the indicated sparse inputs on that group or class.
The uniform assertion is equivalent to boundedness of either entropy at fixed \(k\) there, with effective bounds passing both ways.
Equivalently one may use the finite observations of (1) or (3) with bounds independent of \(m\).
In particular no additional rank test is required.
The input of C2209 has strictly decreasing rational traces at all successive powers and infinite values of both entropies, while retaining the congruences in C2209 (3).
It uses a group with torsion.
The torsion-free lower bounds remain open.

## Argument

### Recovering the logarithm

By C3077,
\[
       t_n=\int K_n(s)\,d\omega(s),\qquad
                   \omega=(4k)^{-1}\mu_{|A/4|}+\tfrac34\delta_1 ,
\]
where the input spectral law uses summed trace.
This proves the formula for \(D\), including the correction \(\operatorname{rk}(A)/(4k)=1/4-\alpha\).
C2207 gives rational traces.
At fixed \(s>0\) the kernel \(K_n(s)\) decreases strictly from one to zero by C3077.
We can therefore take \(\Pr(N>n\mid s)=K_n(s)\) for \(s>0\) and \(N=\infty\) for \(s=0\).
Since \(\omega\) charges one, \(p_n>0\).

For \(s>0\) the same circle series as in C2207 (3) yields
\[
          \mathbb E(h_{N-1}\mid s)=\sum_{j\ge1}K_j(s)/j
                                 =\ell+3\log 2 .                       \tag{4}
\]
Indeed use the symmetric angle of absolute value \(2\arcsin(s b)\), where \(b=\prod_{i=1}^4 b_i\) is the product in C3077.
At radius \(a<1\), integrating the series with terms \(a^j\cos(j\phi)/j\) gives the mean of \(-\log|1-ae^{i\phi}|\).
Let \(a\) tend up to one.
The averaged terms are nonnegative.
The logarithms are bounded below by \(-\log 2\) and above for \(a\ge1/2\) by \(-\log(2sb)+(\log2)/2\), integrable since \(\mathbb E[-\log b_i]=\log2\).
This gives (4) by nonnegative summation on the left and dominated convergence on the right.

Now \(C_m\) integrates \(h_{N-1}\) on \(N\le m\).
Expand the harmonic sum there to get the second formula for \(C_m\).
Taking the limit gives \(D+3(1-\alpha)\log2\), while \(t_m\to\alpha\).
The increment of \(B_m\) is \((h_m-5\log2)p_{m+1}\), positive from \(m=18\) since \(h_{18}>3.49\) and \(\log2<0.694\).
This proves (1).
For rational bounds use the series \(\log2=\sum_{j\ge1}2^{-j}/j\), with tail at most \(2^{-l}/(l+1)\) after \(l\) terms.
From stage \(18\) use the lower endpoint for a positive coefficient and the upper for a negative one.
Take \(l\ge m\) sufficiently large that the possible error is below \((h_{m-1}-5\cdot0.694)p_m/2\) at \(m>18\), and use \(l=18\) at the initial stage.
Each new bound exceeds even the previous exact \(B_{m-1}\).
This procedure is relative to the given rational traces, without any word problem assumption.

### Discrete estimates on the positive part

Condition on \(s>0\) and use subscripts \(+\) for all laws and means in this conditional calculation.
Thus \(D_+=\mathbb E_+\ell\).
Use the elementary entropy comparisons of C3076 with integer reference probabilities.
For every \(n\), the difference of the two cosines in \(p_n\) at a fixed \(s,b\) is at most \(2sb\) in absolute value by the angle subtraction formula.
Hence
\[
           \Pr(N=n\mid s)\le2e^{-\ell},\qquad
           \Pr(\log N<\ell-b_0\mid s)\le 2 e^{-b_0}\quad(b_0\ge0).
\]
Since \(\log n\le h_{n-1}\), (4) gives
\[
       \mathbb E((\ell-\log N)_+\mid s)\le1+\log2,\qquad
       \mathbb E((\log N-\ell)_+\mid s)\le1+4\log2 .
\]
Thus \(\mathbb E_+|J-\lfloor\log N\rfloor|\le3+5\log2<7\).
The conditional entropy \(H_+(J\mid N)\) is at most \(7+\log3<9\), by shifting \(J\) by the observed integer and using the signed integer comparison of C3076.

At \(J=j\) each point probability of \(N\) is at most \(2e^{-j}\).
For the upper entropy bound compare with probabilities proportional to \((1+n e^{-j})^{-2}\) for \(n\ge1\).
The normalizing sum is at most \(e^j\) by integration.
Also
\[
          \log(1+n e^{-j})\le\log2+1+(\log n-\ell)_+
                    \quad(j\le\ell<j+1).
\]
This gives
\[
            j-\log2\le H_+(N\mid J=j)\le j+12 .
\]
Indeed \(2(\log2+1+1+4\log2)<12\).
Thus \(H_+(N)\ge D_+-1-\log2\) by concavity, even at infinity.
For finite \(D_+\), \(H_+(J)\le1+\log(2+D_+)\) by the nonnegative integer comparison.
Factor the joint probabilities in both orders as in C3076 to obtain
\[
                   |H_+(N)-D_+-H_+(J)|\le 12 .                        \tag{5}
\]

### Circle estimates on the positive part

Conjugation by the last involution makes the spectral law symmetric about the real axis.
The formula for \(|\arg U|\) in C3077 thus realizes it by choosing either sign with equal probabilities for the angle used in (4).
Fix \(s>0\) and the first three factors, and let \(t=s b_1 b_2 b_3>0\).
The fourth factor has density \(2/(\pi\sqrt{1-v^2})\) for \(0<v<1\).
The resulting density with respect to \(\mu\) is
\[
          g_t(e^{i\phi})=
           \frac{\cos(\phi/2)}{\sqrt{t^2-\sin^2(\phi/2)}}
                      \quad(0<|\phi|<2\arcsin t),
\]
and zero outside up to null sets.
This follows by changing variable from \(v=|\sin(\phi/2)|/t\) and splitting the signs.
In particular \(\gamma_+\) is absolutely continuous, and it is equivalent to Haar measure since \(s=1\) has positive mass and the first three factors can all approach one.
At a sampled angle,
\(\log g_t\le-\log t-\tfrac12\log(1-b_4^2)\).
The last term has expectation \(\log2\) by the same circle law as for \(b_4\), using a half turn in the underlying circle variable.
Hence by convexity the entropy integral of the angle density at \(J=j\) relative to Haar measure is at most \(j+1+4\log2\).

Let \(K_+\) denote the entropy integral of \(\gamma_+\) relative to \(\mu\).
Use \(Z=\lfloor\log(\pi/|\phi|)\rfloor\) as in C3076.
From \(2s b\le|\phi|\le\pi s b\) we get
\[
                Z\ge J,\qquad
         \mathbb E_+(Z-J)\le1+\log(\pi/2)+4\log2<5 .
\]
Thus \(H_+(J\mid\phi)\le H_+(Z-J)\le 5+\log3\) and
\(H_+(Z)\le H_+(J)+5+\log3\).
For finite \(D_+\) use the mixture identity from C3076, averaging the entropy integral in the bins of \(J\), subtracting \(H_+(J)\) and adding \(H_+(J\mid\phi)\).
The averaged integral is finite by the preceding bound, so the integrability justification there applies.
This gives \(K_+\le D_+-H_+(J)+11\).
Averaging on bins of \(Z\) instead gives
\[
         K_+\ge\mathbb E_+ Z-H_+(Z)-\log(1-e^{-1})
                        \ge D_+-H_+(J)-8 .
\]
In all cases the truncated exponential comparison for \(Z/2\) in C3076 gives
\(K_+\ge\mathbb E_+ Z/2-\log 2\ge D_+/2-2\).

### Restoring the kernel

Write \(\beta=1-\alpha\ge3/4\) and \(h=-\alpha\log\alpha-\beta\log\beta\).
The value at infinity in each of \(N,J\) and the atom at one on the circle have the same mass \(\alpha\).
Therefore
\[
 \begin{split}
      H(N)&=h+\beta H_+(N),\qquad H(J)=h+\beta H_+(J),\\
      K&=\log2-h+\beta K_+,\qquad D=\beta D_+ .
 \end{split}
\]
For \(K\) the density at the atom of \(\rho\) is \(2\alpha\), and off it the density is the conditional density times \(2\beta\).
These formulas give (2) and the lower bounds of (3), using \(\beta\log(2+D/\beta)\le\log(2+D)\) by concavity.
The finite entropies in (3) increase upon splitting off each new point, and the remaining term tends to \(-\alpha\log\alpha\) by continuity at every \(\alpha\).

Finally the sparse reduction of C2206 preserves both lower-bound assertions over the original group, with computable changes of budgets, even for nonzero nullity.
For each sparse input \(D\) differs from \(-\mathcal P(A)/(4k)\) by a number between zero and \((\log4)/4\).
The comparisons prove the stated equivalences.
C2209 uses precisely this four-phase unitary for a divergent injective input.
Its algebraic congruences are unchanged, so (2)–(3) and C3077 give the additional properties claimed.

## Current assessment

[Selected decision](#decision-reviewed-finite-observations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T11:13 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Increasing recovery of the omitted logarithm from finite rational power traces and entropy tests on arbitrary groups with a reference atom. |
| argument | [Argument](#argument) | Conditional harmonic sum, discrete differences, the fourth phase density, the scale comparison of C3076 and restoration of the zero space. |
| dependency | [C3077](Yin_C_A3077_v1.md#statement) | Strict decrease, normalized law and phase kernel for every positive scale. |
| dependency | [C2207](Yin_C_A2207_v1.md#decision-reviewed-positive-powers) | Finite matrix, rationality, symmetry, phase factors and circle series (3). |
| dependency | [C3076](Yin_C_A3076_v1.md#decision-reviewed-opposite-corrections) | Integer comparisons, entropy mixture identity, truncated exponential comparison and the proof by estimating the scale. |
| dependency | [C2206](Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Sparse reduction on the original group with quantitative bounds. |
| dependency | [C2209](Yin_C_A2209_v1.md#decision-reviewed-integral-unitary-functions) | An injective sparse input with divergent logarithm retaining the stated congruences. |

### Decision reviewed-finite-observations

| Field | Value |
| --- | --- |
| date | 2027-01-02T11:18 |
| status | proved |
| reason | The differences give positive probabilities. Counting finite outcomes gives the kernel correction without a rank input. The two entropy errors follow from the common integer scale. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Increasing recovery of the omitted logarithm from finite rational power traces and entropy tests on arbitrary groups with a reference atom. |
| argument | [Argument](#argument) | Conditional harmonic sum, discrete differences, the fourth phase density, the scale comparison of C3076 and restoration of the zero space. |
| dependency | [C3077](Yin_C_A3077_v1.md#decision-reviewed-consecutive-powers) | Strict decrease, normalized law and phase kernel for every positive scale. |
| dependency | [C2207](Yin_C_A2207_v1.md#decision-reviewed-positive-powers) | Finite matrix, rationality, symmetry, phase factors and circle series (3). |
| dependency | [C3076](Yin_C_A3076_v1.md#decision-reviewed-opposite-corrections) | Integer comparisons, entropy mixture identity, truncated exponential comparison and the proof by estimating the scale. |
| dependency | [C2206](Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Sparse reduction on the original group with quantitative bounds. |
| dependency | [C2209](Yin_C_A2209_v1.md#decision-reviewed-integral-unitary-functions) | An injective sparse input with divergent logarithm retaining the stated congruences. |
| dependency | [C2179](Yin_C_A2179_v1.md#decision-reviewed-prime-intervals) | Order of the generator at site zero in the first marking for the prime two. |
| review | [R3073](../audits/reviews/Yin_R_A3073_v1.md#finding) | Independent check of recovery, constants, singular inputs, entropy bounds and both directions, with the example source checked separately below. |

After R3073 the same isolated reviewer checked C2179 at \(p=2,N=1\) on 2 January 2027 UTC.
I also checked the [two elements](Yin_C_A2179_v1.md#two-elements-of-order-p) and the [six marks](Yin_C_A2179_v1.md#an-input-at-one-distance).
The generator \(g\) of the cyclic factor of \(K_2\) has order two.
The element \(g_0\) in the second wreath product retains its order under the coordinate inclusion and the subsequent direct product of C2209.
This addresses the example description left outside the initial review.
