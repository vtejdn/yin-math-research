---
author: Yin
---

# Negative moments at the last free Schur complement

When elimination consumes exactly the available rank and some ambient coordinates are discarded, a square root singularity can occur even for a projection as input.
More generally the negative moment threshold transforms by a fractional linear map after truncation at one.
There is an exact integral test at the resulting exponent.
When the final block has spare dimension the positive spectra are comparable up to constant factors at zero.

I obtained the estimates for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Use the notation of [C1694](Yin_C_A1694_v1.md#statement), including the scalar traces \(\tau,\tau_F=\tau/c\), the rank \(p\) of \(H\), the block traces \(a,c\) and \(B\) from its formula (2).
Assume \(a<p\le a+c\).
For a positive operator \(A\) write \(\mu_A\) for its probability law in the indicated state and
\[
  N_A(x)=\mu_A((0,x]),\quad
  f_A(x)=\int_{(0,\infty)}\frac{x}{t+x}\,d\mu_A(t),\quad
  \beta_A=\sup\bigg(\{0\}\cup
       \bigg\{s>0:\int_{(0,\infty)}t^{-s}\,d\mu_A(t)<\infty\bigg\}\bigg).
\]
All three quantities omit zero.

If \(p<a+c\) or \(p=a+c=1\), there is a constant \(C\ge1\) such that for every sufficiently small \(x>0\),
\[
                N_H(x/C)\le cN_B(x)\le N_H(Cx).                    \tag{1}
\]
In particular finiteness of any negative moment is equivalent for \(H\) and \(B\) in these cases.

If \(p=a+c<1\), \(B\) is injective and for small \(x>0\),
\[
    c f_B(z(x))=f_H(x),\qquad
    z(x)= x f_H(x)\,
               \frac{p-f_H(x)}{(1-p+f_H(x))(c-f_H(x))}.             \tag{2}
\]
For \(0<s<1\) one has the exact test
\[
    \int_{(0,\infty)} t^{-s}\,d\mu_B(t)<\infty
        \quad\Longleftrightarrow\quad
    \int_0^1 x^{-s} f_H(x)^{1-s}\,\frac{dx}{x}<\infty .             \tag{3}
\]
Consequently
\[
             \beta_B=\frac{\min(1,\beta_H)}{1+\min(1,\beta_H)} ,
             \qquad \int_{(0,\infty)}t^{-1/2}\,d\mu_B(t)=\infty.   \tag{4}
\]
If \(f_H(x)\sim L x^\gamma\) with \(L>0\) and \(0<\gamma\le1\), then
\[
     f_B(z)\sim c^{-1} L^{1/(1+\gamma)}
              \left(\frac{c(1-p)}{p}\right)^{\gamma/(1+\gamma)}
                               z^{\gamma/(1+\gamma)} .              \tag{5}
\]
This includes \(\gamma=1\) for a finite first inverse moment on the support, with \(L\) that moment.
For example \(H\) a projection of trace \(p\) gives \(L=p\) and \(f_B(z)\sim\sqrt{(1-p)/c}\sqrt z\).

## Argument

### Comparison off the critical boundary

Let \(Q=\operatorname{supp}H\) and \(P=E+F\) as in C1694.
When \(p<a+c\), apply [C1342 (6)](Yin_C_A1342_v1.md#the-bottom-of-a-sum-of-free-projections) to \(P,I-Q\) and compress to \(Q\).
It gives \(QPQ\ge h Q\) for \(h=(\sqrt{1+a+c-p}-1)^2>0\).
When \(a+c=p=1\) take \(h=1\).
Thus
\[
                     hH\le H^{1/2}P H^{1/2}\le H.
\]
In the original trace the middle term has the same positive law as \(PHP\) by polar decomposition.
All three have the same support trace \(p\).

Recall that positive order implies order of the masses of \((x,\infty)\), by spectral subspace comparison as in [C1681](Yin_C_A1681_v1.md#removing-the-bounds).
With equal support traces this gives the reversed order for \((0,x]\).
An invertible congruence with factor \(V\) preserves the support trace and changes the positive spectral scales by at most the factors \(\|V^{-1}\|^{-2},\|V\|^2\).
Indeed compare \(A^{1/2}VV^*A^{1/2}\) with scalar multiples of \(A\), using its equality of positive law with \(V^*AV\).
Use the bounded triangular congruence of C1694 to pass from \(PHP\) on the \(P\) corner to the direct sum \(EHE\oplus B\).
For small \(x\) the first summand has no mass in \((0,x]\).
The second has mass \(c N_B(x)\) in the original trace.
Combining the comparisons proves (1), and integrating the tails gives the negative moment assertion.

### Exact criterion at equality

Suppose \(p=a+c<1\).
Then \(\alpha=1\) in C1694, so \(B\) is injective.
Take \(t=1-f_H(x)/c\in(0,1)\) for small \(x>0\).
Then \(a+ct=p-f_H(x)=d_H(x)\).
The inverse formula in [C1694 (1), (3)](Yin_C_A1694_v1.md#statement) gives \(x_B(t)=z(x)\) as in (2), and \(1-d_B(z(x))=f_H(x)/c\).
This also shows that \(z(x)\) increases continuously from zero.
As \(x\downarrow0\),
\[
                       z(x)\sim\frac{p}{c(1-p)}x f_H(x).            \tag{6}
\]

For \(0<s<1\), finite inverse moment of order \(s\) is equivalent to finiteness of \(\int_0^1 z^{-s} df_B(z)\).
Indeed integrate against \(t(t+z)^{-2}dz\) for each \(t>0\) in the positive law.
On \((0,\infty)\) the result is \(t^{-s}\int_0^\infty u^{-s}(1+u)^{-2}du\) and the part \(z\ge1\) costs at most one.
These identities use only nonnegative integrals.

By (2) and (6), the test near zero becomes
\[
           \int_0^\epsilon x^{-s} f_H(x)^{-s}\,df_H(x)
              =\frac{1}{1-s}\int_0^\epsilon x^{-s}\,d(f_H(x)^{1-s})
                       <\infty .
\]
Use \(x^{-s}=\epsilon^{-s}+s\int_x^\epsilon u^{-s}du/u\), then interchange the nonnegative integrals.
Since \(f_H(0+)=0\), this gives precisely (3), the choice of finite upper endpoint being immaterial.

For \(0<x\le1\) one has \(f_H(x)\ge px/(\|H\|+1)\), so (3) fails for \(s=1/2\).
If \(s/(1-s)<\min(1,\beta_H)\), take \(\lambda\) strictly between them.
Then \(f_H(x)\le x^\lambda\int_{(0,\infty)} t^{-\lambda}\,d\mu_H(t)\), which suffices for (3).
Conversely, finiteness in (3) implies \(x^{-s}f_H(x)^{1-s}\to0\) by integrating on \([x,2x]\) and using monotonicity of \(f_H\).
As \(N_H(x)\le2 f_H(x)\), every inverse moment of \(H\) of order strictly below \(s/(1-s)\) is then finite by tail integration.
This proves (4), including \(\beta_H=0\) or infinity.

Finally substitute \(f_H(x)\sim Lx^\gamma\) into (6) and invert the increasing relation to obtain (5) using (2).
For the first inverse moment the stated asymptotic follows by monotone convergence of \(f_H(x)/x\).

## Current assessment

[Selected decision](#decision-reviewed-critical-schur-moments)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T15:02 |
| status | open |
| reason | The two regimes, the moment endpoint and the constants in the inverse relation await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive spectral comparison away from a critical truncation, exact inverse moment test at equality, threshold transformation and leading resolvent coefficient. |
| argument | [Argument](#argument) | Use a projection gap and triangular congruence off the boundary, then invert the Schur transform and integrate the exact resolvent relation at equality. |
| dependency | [C1342](Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Gap for a free pair of projections with total trace over one. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Monotonicity of spectral tails for positive order. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Bounded leading inverse, support of the pivot, elimination and affine restriction formula. |

### Decision reviewed-critical-schur-moments

| Field | Value |
| --- | --- |
| date | 2026-12-24T15:05 |
| status | proved |
| reason | I accept the proof after verifying the comparison by invertible congruence, the inverse-variable substitution, endpoint integrability and the coefficient in the projection example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive spectral comparison away from a critical truncation, exact inverse moment test at equality, threshold transformation and leading resolvent coefficient. |
| argument | [Argument](#argument) | Use a projection gap and triangular congruence off the boundary, then invert the Schur transform and integrate the exact resolvent relation at equality. |
| dependency | [C1342](Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Gap for a free pair of projections with total trace over one. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Monotonicity of spectral tails for positive order. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Bounded leading inverse, support of the pivot, elimination and affine restriction formula. |
| review | [R1656](../audits/reviews/Yin_R_A1656_v1.md#finding) | Both regimes of the final Schur complement, every threshold endpoint and the stated resolvent asymptotics. |
