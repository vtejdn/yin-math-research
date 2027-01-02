---
author: Yin
---

# Comparing equidistributed singular laws under a change of metric with a weighted logarithm

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S117](../strategies/Yin_S_A0117.md#route), I considered on 2 January 2027 UTC a weakening of the integrable comparison in C3048.
In testing the two successors one would like to allow even their relative logarithm to have infinite absolute integral.
A common sequence of truncations still detects the trace of the polar product when the relative changes obey the weight \(1/\log(e+t)\), and a weaker weight suffices on the original matrix.

## Statement

### Truncating relative changes

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state.
For units of its affiliated algebra write
\[
  L(Z)=\log|Z|,\quad F_Z(t)=\tau\mathbf1_{(t,\infty)}(|L(Z)|),\quad
  \ell_s(Z)=\tau f_s(L(Z)),\qquad f_s(u)=\max(-s,\min(s,u)).
\]
For \(\alpha\ge0\), let
\[
     \mathcal G_\alpha
        =\left\{ Z:\int_0^\infty
                \frac{F_Z(t)}{(\log(e+t))^\alpha}\,dt<\infty\right\}
\]
among these units.
Each \(\mathcal G_\alpha\) is a group closed under adjoints and unitary factors.
On \(\mathcal G_0\) put \(\ell(Z)=\tau L(Z)\).

Take any finite list of pairs \(A_i,B_i\) of affiliated units with
\[
  |A_i|,\ |B_i|\ \text{of equal trace law},\qquad
  B_i\in\mathcal G_\beta,\qquad
  R_i=A_i B_i^{-1}\in\mathcal G_1                                  \tag{1}
\]
for some finite \(\beta\ge0\).
There is a common sequence \(s\to\infty\) such that
\[
                     s F_{R_i}(s)\to0,\qquad \ell_s(R_i)\to0
                                                        \quad\text{for all }i.
                                                                        \tag{2}
\]
In particular, form a finite product of these relative changes, their adjoints and inverses, and arbitrary factors in \(\mathcal G_0\).
If the product belongs to \(\mathcal G_0\), its \(\ell\) equals the sum of the \(\ell\) of just the inserted \(\mathcal G_0\) factors, with multiplicity.
No commutation is required.

For every \(\alpha>1,\ \beta>1\), replacing \(\mathcal G_1\) by \(\mathcal G_\alpha\) in (1) can invalidate (2), already for one pair of positive contractions related by a probability preserving transformation.

### A consequence for two successors

Take the exact identity of C3048 with \(X\) positive injective, \(d>0\), \(U,V\) of any common finite width,
\[
               X=e^d U V^*,\qquad UU^*=aX,\qquad VV^*=bX ,
\]
using the normalized matrix trace.
Suppose \(X\in \mathcal G_\beta\) for some finite \(\beta\ge0\) and
\[
                 (bX)^{1/2}(aX)^{-1/2}\in\mathcal G_1 .               \tag{3}
\]
Then \(\eta=d\) for the loss \(\eta=-\tau\log|W_U W_V^*|\) of the two polar coisometries of C3048.
Thus square factors and equal initial projections of the polar factors are excluded.
The criterion may also be applied after invariant normalization as in C2980 v2.

## Argument

### Three estimates with cutoffs

Adjoint and inverse preserve \(F_Z\) by polar decomposition.
The high singular mass for a product above \(e^t\) is at most the sum of the corresponding masses for the factors above \(e^{t/2}\), by the intersection argument of C1311.
Apply this also to the inverse for the other sign.
Hence \(F_{YZ}(t)\le F_Y(t/2)+F_Z(t/2)\), proving the group assertions by substitution.
The functional \(\ell\) on \(\mathcal G_0\) is additive by C1681 (2), as in C3048.

Write \(Z_s\) for the unit with the polar unitary of \(Z\) and absolute value \(\exp(f_s(L(Z)))\).
Then \(\ell(Z_s)=\ell_s(Z)\), and \(\operatorname{rk}(Z-Z_s)\le F_Z(s)\).
For arbitrary units \(Z,W\) we use
\[
 \begin{split}
        |\ell_t(Z)-\ell_t(W)| &\le 2t\operatorname{rk}(Z-W),\\
        |\ell_t(ZW)-\ell_t(W)| &\le \tau |L(Z)|.
 \end{split}                                                         \tag{4}
\]
The first follows from C1192 (5) by integrating upper tails between \(-t,t\).
The second follows from its rearrangement estimate (3) and the Lipschitz constant one of \(f_t\).
Both apply with the algebra trace here and require no integrability of \(L(W)\).

For \(0<s<t\) we also have
\[
  |\ell_t(Z_s W)-\ell_t(W)-\ell_s(Z)|
                             \le s F_W(t-s).                          \tag{5}
\]
First take \(W\) bounded with bounded inverse.
The decreasing rearrangements of \(L(Z_s W)\) and \(L(W)\) differ by at most \(s\) pointwise almost everywhere, from
\[
              e^{-2s}W^*W\le W^* Z_s^*Z_s W\le e^{2s}W^*W
\]
and the dimension comparison of spectral projections.
Their integrated difference is \(\ell_s(Z)\) by additivity.
Clipping both rearrangements at \(\pm t\) changes their difference only where the second is outside \([-(t-s),t-s]\).
There the change has magnitude at most \(s\), because \(u-f_t(u)\) is also 1-Lipschitz.
This proves (5) in this case.
For a general unit replace \(W\) by \(W_v\) and send \(v\to\infty\).
The rank errors for \(W\) and its left multiple are at most \(F_W(v)\to0\), and \(F_{W_v}(t-s)\le F_W(t-s)\).

In (1) we have \(\ell_t(R_i B_i)=\ell_t(B_i)\).
First replace \(R_i\) by \((R_i)_t\), at cost \(2t F_{R_i}(t)\) by rank.
Then replace it by \((R_i)_s\).
The relative multiplier between those two replacements, with the polar unitary canceled up to conjugation, has absolute logarithmic integral
\[
          \tau|f_t(L(R_i))-f_s(L(R_i))|
                               =\int_s^t F_{R_i}(u)\,du .
\]
Thus (4) and (5) give
\[
     |\ell_s(R_i)|
           \le 2t F_{R_i}(t)+\int_s^t F_{R_i}(u)\,du
                         +s F_{B_i}(t-s).                            \tag{6}
\]

### Finding the common sequence

Put \(F=\sum_i F_{R_i}\), \(h=\beta+2\), and \(s=s(t)=t/(\log t)^h\) for large \(t\).
Since \(B_i\in\mathcal G_\beta\), integrating its decreasing tail on \([v/2,v]\) gives
\[
           F_{B_i}(v)\le C_i(\log(e+v))^\beta/v.
\]
Thus \(s F_{B_i}(t-s)\to0\).
For a sufficiently large \(t_0\) we claim
\[
    \int_{t_0}^\infty
      \left(t F(t)+\int_{s(t)/2}^t F(u)\,du\right)
                    \frac{dt}{t\log t\log\log t}<\infty .             \tag{7}
\]
The first term follows directly from \(\mathcal G_1\).
For the second, interchange the integrals.
When \(s(t)/2\le u\le t\), one has \(\sqrt t\le u\), hence
\[
             u\le t\le 2u(2\log u)^h .
\]
On that interval the integral of \(dt/t\) is at most \(C_h\log\log u\).
The remaining denominator is at least \(\log u\log\log u\).
Consequently this part is bounded by a constant times \(\int_{\sqrt{t_0}}^\infty F(u)\,du/\log u\), proving (7).
The measure in (7) has infinite mass.
Both nonnegative terms in parentheses therefore tend to zero along one sequence \(t\to\infty\).
Use \(s=s(t)\) on that sequence.
Since \(sF(s)\le2\int_{s/2}^s F(u)\,du\), this proves (2) by (6).

### Products and the polar factors

For a fixed product \(P\) of \(r\ge1\) indicated factors \(Z_j\), replace each \(Z_j\) by \((Z_j)_s\).
The product changes by rank at most \(\sum_j F_{Z_j}(s)\), by telescoping.
The clipped product and its inverse have norm at most \(e^{rs}\), so (4) and additivity give
\[
           \left|\ell_{rs}(P)-\sum_{j=1}^r\ell_s(Z_j)\right|
                      \le 2rs\sum_{j=1}^r F_{Z_j}(s).
\]
Adjoints preserve the clipped trace and inverses negate it.
For \(\mathcal G_0\) factors the clipped traces converge to their traces and \(sF_{Z_j}(s)\to0\) by integrability.
This proves the product assertion when \(P\in\mathcal G_0\).

Now put \(A_g=(gX)^{1/2}\), \(R_g=A_g A_e^{-1}\), \(T=W_U W_V^*\).
By C2980 v2 (7a), \(T\in\mathcal G_0\) with \(\ell(T)=-\eta\).
As in C3048, the exact identity gives
\[
          |R_a^{-1}|^2=e^d T A_b A_a^{-1}.
\]
Thus by (3), \(R_a\in\mathcal G_1\), since the absolute logarithm of \(|R_a^{-1}|^2\) is twice that of \(R_a^{-1}\).
Also \(R_b=(A_b A_a^{-1})R_a\in\mathcal G_1\).
The pairs \(A_a,A_e\) and \(A_b,A_e\) have equal laws within each pair by trace preservation, and \(A_e\in\mathcal G_\beta\) by scalar calculus.
Use the product assertion on
\[
                      T=e^{-d}(R_a^{-1})^* R_b^{-1}.
\]
It gives \(\ell(T)=-d\).
The last exclusion and invariance of \(\eta\) under the normalization follow from C2980 v2.

### Failure with a smaller weight on the relative change

Choose \(0<\lambda<\beta-1\).
Let \(u_2=1\), \(r_k=\lceil k^\lambda\rceil\), \(u_{k+1}=r_k u_k\) for \(k\ge2\).
Use one cycle of \(r_k+1\) points \(j=0,\ldots,r_k\) for each \(k\).
Give each point of this cycle mass \(a/u_{k+1}\) with a single normalizing constant \(a>0\).
This is possible since \(r_k\ge2\) and \((r_k+1)/u_{k+1}\le2/u_k\).
On the cycle let \(B(j)=\exp(-j u_k)\) and let \(A(j)\) be the value of \(B\) at the next point, including the return to zero.
These define positive contractions invertible in the affiliated algebra and equally distributed.
Then \(L(A B^{-1})\) is \(-u_k\) at \(r_k\) points and \(u_{k+1}\) at the last one.

For any \(\gamma\ge0\), integrating \((\log(e+t))^{-\gamma}\) up to \(x\) costs at most \(C_\gamma x/(\log(e+x))^\gamma\) for \(x\ge1\), by splitting at \(\sqrt x\).
The contribution of cycle \(k\) to the integral for \(A B^{-1}\) at \(\alpha\) is at most a constant times \(1/(\log(e+u_k))^\alpha\).
For \(B\) at \(\beta\), use \(j u_k\le u_{k+1}\) to bound the contribution by a constant times \((r_k+1)/(\log(e+u_{k+1}))^\beta\).
Both series converge since \(\log u_k\ge (k-2)\log 2\).
But for \(s\ge1\)
\[
 \ell_s(A B^{-1})
    =a\sum_{k\ge2}
           \left(\frac{\min(s,u_{k+1})}{u_{k+1}}
                        -\frac{\min(s,u_k)}{u_k}\right)=-a .
\]
The series comes from a bounded clipping and telescopes at each fixed \(s\).
This disproves (2) with the altered hypothesis.
It concerns the general criterion on pairs, without imposing the polar product equation.

The local and external search on logarithmic changes under automorphisms, truncation and cocycles gave no direct result for the weights in (1).
The proof uses the fixed rearrangement and rank estimates and separates the two truncation levels in (6).

## Current assessment

[Selected decision](#decision-reviewed-common-cuts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:19 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A common sequence of vanishing clipped traces for equidistributed pairs, its use in finite products and in the two-successor identity, and sharpness for the comparison of pairs. |
| argument | [Argument](#argument) | Compare two levels of truncation and average over the larger one. Then use rank errors for products and a family of finite cycles for sharpness. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Singular rearrangement estimate (3) and rank perturbation estimate (5). |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Low spectral intersection estimate for products. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Trace additivity on units with absolutely integrable logarithms. |
| dependency | [C3048](Yin_C_A3048_v1.md#decision-reviewed-successor-swap) | Two-successor identity, relative changes and polar product. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Integrability of the logarithm of the polar product, normalization and exclusion when the initial projections agree. |

### Decision reviewed-common-cuts

| Field | Value |
| --- | --- |
| date | 2027-01-02T08:23 |
| status | proved |
| reason | The paired cutoffs control displacements of the ordered logarithms and the rank errors at different scales. R3047 verifies the common vanishing sequence, its use in an integrable product, the polar comparison and the example for any smaller weight in the stated scale. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A common sequence of vanishing clipped traces for equidistributed pairs, its use in finite products and in the two-successor identity, and sharpness for the comparison of pairs. |
| argument | [Argument](#argument) | Compare two levels of truncation and average over the larger one. Then use rank errors for products and a family of finite cycles for sharpness. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Singular rearrangement estimate (3) and rank perturbation estimate (5). |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Low spectral intersection estimate for products. |
| dependency | [C1681](Yin_C_A1681_v1.md#decision-reviewed-relative-logarithm) | Trace additivity on units with absolutely integrable logarithms. |
| dependency | [C3048](Yin_C_A3048_v1.md#decision-reviewed-successor-swap) | Two-successor identity, relative changes and polar product. |
| dependency | [C2980 v2](Yin_C_A2980_v2.md#decision-reviewed-coset-count) | Integrability of the logarithm of the polar product, normalization and exclusion when the initial projections agree. |
| review | [R3047](../audits/reviews/Yin_R_A3047_v1.md#finding) | Independent check of both trace estimates, the choice of common cuts, product ordering, polar conclusion and range of the cycle example. |
