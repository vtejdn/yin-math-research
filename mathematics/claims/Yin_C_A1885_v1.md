---
author: Yin
---

# A sharp comparison with the line at a spectral edge

A positive convolution operator with nonpositive real entries off the diagonal has a sharp inverse trace bound from any single edge of infinite order.
The comparison operator is the Laplacian on the integer line with that edge weight.
It gives a square root bound at zero, even when positivity holds only in the regular representation.
After eliminating other types, the same argument applies to finite matrices, including complex Hermitian matrices dominated in absolute off-diagonal entries.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use first visits as in [C1883](Yin_C_A1883_v1.md#positive-inverses) and quantify the self-adjoint case of [C1884](Yin_C_A1884_v1.md#statement).

## Statement

### Scalar bound

Let \(A\) be a bounded positive operator in the group von Neumann algebra of a discrete group \(\Gamma\), with nonpositive real entries off the diagonal in the regular basis.
Suppose \(A_{g,1}=-a<0\) for some infinite order \(g\).
For \(t>0\) and the group trace \(\tau\),
\[
 \begin{split}
 \tau((A+tI)^{-1})&\le (t^2+4at)^{-1/2},\\
 \tau\log(A+tI)&\ge
             \log\frac{t+2a+\sqrt{t^2+4at}}{2}.                      \tag{1}
 \end{split}
\]
Both bounds are attained by \(a(2-g-g^{-1})\).
In particular \(A\) is injective with full logarithm at least \(\log a\), and \(\tau 1_{[0,h]}(A)\le\sqrt{h/a}\) for \(h>0\).

### Matrix bound

Let \(D\) be a strictly positive diagonal on \(k\) types with entries at most \(H\ge1\).
Let \(W\) be a self-adjoint group-ring matrix with nonnegative real weights, and assume \(D-W\ge0\) in the regular representation.
An edge of weight \(w>0\) and label \(g\) from type \(i\) to \(j\) denotes a term \(wg\) in row \(j\), column \(i\).
For a Hermitian \(Z\) with absolute coefficients bounded by the corresponding ones of \(W\), put \(T=D-Z\).
Then \(T\ge0\).
Suppose a walk of length \(l\) starts and ends at type \(i\), with no interior visit to that type and with infinite order label product.
For the product \(b\) of its weights one has
\[
  \tau\big(((T+tI)^{-1})_{ii}\big)
            \le \frac{1}{\sqrt{t^2+4t b/(H+t)^{l-1}}}.              \tag{2}
\]
Group labels multiply in order of action, the last on the left.

For a torsion-free group, suppose each component has a directed cycle of nonidentity return and every positive weight in \(W\) is at least one.
With the summed trace \(\mathrm t\),
\[
             \mathrm t1_{[0,h]}(T)\le k(H+1)^{k-1}\sqrt h
                            \qquad(0<h\le1).                         \tag{3}
\]
The components here are those of \(W\), with both directions available.
The exponent \(1/2\) cannot increase, and at bounded \(H\) the dependence on \(k\) can be exponential even for integral Gram matrices.
For Gram matrices (3) gives a linear bound in the singular value threshold of the original matrix.

## Argument

### Two sites on a cyclic subgroup

Let \(G=(A+tI)^{-1}\), \(r=\tau(G)\), \(s=G_{g,1}\).
The inverse has nonnegative entries.
Indeed for \(M>\|A+tI\|\) the matrix \(I-(A+tI)/M\) has nonnegative entries and norm less than one.
The same applies after compression to any set of sites.
The norm convergent geometric series also gives
\[
                        G_{zy}\ge G_{zx}G_{xy}/G_{xx}
\]
by first visits at \(x\) as in [C1883 (4)](Yin_C_A1883_v1.md#positive-inverses).
This argument allows infinite rows since each entry is a nonnegative sum and the series converges in norm.

The compression of \(G\) to \(1,g\) has diagonal \(r\) and off-diagonal \(s\), with \(0\le s<r\).
Its inverse is the Schur complement of \(A+tI\) at these two sites.
Elimination subtracts a matrix with nonnegative entries, since both couplings have nonpositive entries and the complementary inverse has nonnegative entries.
Hence
\[
                 \frac{s}{r^2-s^2}\ge a .
\]
Put \(u=s/r\).
First visits and translation invariance give \(G_{g^n,1}\ge r u^{|n|}\) for all integers \(n\), using symmetry also for negative powers.
All those sites are distinct, so
\[
       -r'(t)=\|G\delta_1\|^2
              \ge r^2\frac{1+u^2}{1-u^2}
              =r^2\sqrt{1+\frac{4u^2}{(1-u^2)^2}}
              \ge r^2\sqrt{1+4a^2 r^2}.
\]
Therefore \(\sqrt{r^{-2}+4a^2}\) has derivative at least one.
Its lower limit at zero is at least \(2a\), proving the first bound of (1).
The derivative of the proposed logarithmic lower bound equals the inverse trace bound, and both logarithmic expressions are \(\log t+o(1)\) at infinity.
Integration gives the second bound.
Decreasing \(t\) to zero proves the claim on the full logarithm by monotone convergence after subtraction from a constant upper bound.
The spectral inequality follows by taking \(t=h\) and using \(1_{[0,h]}(x)\le 2h/(x+h)\).

On the line the inverse column is \(r u^{|n|}\), with \(u\) the smaller positive root of \(a(u+u^{-1})=t+2a\) and \(r=(t+2a-2au)^{-1}\), by the three-term recurrence.
This gives equality in both bounds.
Fourier transformation gives the symbol \(2a(1-\cos\theta)\) with normalized uniform angle, so the mass up to \(h\) is of order \(\sqrt{h/a}\) near zero.

### Eliminating the other types

Write \(B=D-W\).
The inequality \(\langle T\xi,\xi\rangle\ge\langle B|\xi|,|\xi|\rangle\) with entrywise absolute values proves positivity.
The real nonnegative matrix \(K=(D+tI)^{-1/2}W(D+tI)^{-1/2}\) has norm less than one.
Indeed \(I-K\ge t/(H+t)I\) and absolute vectors bound the absolute Rayleigh quotient of \(K\) by its upper spectral edge.
The normalized matrix with \(Z\) in place of \(W\) has all powers dominated in absolute entries by the powers of \(K\).
The inverse series thus gives entrywise domination of \((T+tI)^{-1}\) by \((B+tI)^{-1}\) in absolute value.

Keep type \(i\) in \(B+tI\) and eliminate the remaining types.
The Schur complement \(S\) satisfies \(S\ge tI\), by minimizing the original form with fixed retained input.
Its inverse is the \(ii\) block of \((B+tI)^{-1}\).
In \(S\) every off-diagonal entry is nonpositive.
In fact one subtracts all walks from \(i\) to \(i\) with no intermediate visit to type \(i\), using the product of their weights divided by the product of the shifted diagonal entries at the intermediate types.
This follows by the same norm convergent expansion for the complementary inverse, with direct edges supplied by \(W_{ii}\).
At the return site of the prescribed walk the magnitude is therefore at least \(b/(H+t)^{l-1}\).
Apply (1) to the positive group von Neumann algebra element \(S-tI\) at this fixed \(t\), and use the inverse domination to get (2).

In each component choose a simple directed cycle of nonidentity return, which exists by deleting closed subwalks if necessary.
From any type \(i\) use a shortest path to the cycle, go around once and return along the reverse path with inverse labels.
This is a first return to type \(i\) and the label product is conjugate to the cycle return.
If the cycle length is \(m\), the walk length is at most \(2(k-m)+m\le2k-1\).
Torsion-freeness gives infinite order.
Thus (2) with \(t=h\) and the scalar spectral inequality prove (3).

### Size dependence

On the infinite cyclic group generated by \(g\) use the square matrix \(L\) with rows
\[
           2x_j-x_{j-1}\quad(2\le j\le k),\qquad (1-g)x_k,
                               \qquad k\ge2 .
\]
Then \(T=L^*L\) itself has the required form \(D-W\), with adjacent entries \(-2\), last diagonal \(6-g-g^{-1}\), first diagonal one and intermediate diagonals five.
Thus \(H=6\) works and there is a nonidentity loop.
On the graph \(x_j=2^{1-j}x_1\) the norm ratio for \(L\) is at most \(2^{2-k}\).
This graph has trace dimension one, and projection to \(1_{[0,4^{2-k}]}(T)\) is injective there by the strict inequality on the complementary spectral space.
Hence even for this fixed \(H\) the constant multiplying \(\sqrt h\) must sometimes be at least \(2^{k-2}\).

## Current assessment

[Selected decision](#decision-reviewed-line-bound)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:16 |
| status | open |
| reason | The scalar differential inequality and the multitype estimates await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp line bounds for the scalar inverse trace and logarithm, the matrix first-return estimate and size dependence. |
| argument | [Argument](#argument) | Two-site Schur complement, first visits to powers of one group element, an inverse differential inequality and elimination of the other types. |
| dependency | [C1883](Yin_C_A1883_v1.md#decision-reviewed-directed-edges) | First-visit inequality for a nonnegative geometric series, also proved here for general bounded kernels. |

### Decision reviewed-line-bound

| Field | Value |
| --- | --- |
| date | 2026-12-25T06:19 |
| status | proved |
| reason | I accept the bounds after R1848 checked the Schur comparison, the inverse differential inequality and both the line equality and the exponential example. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Sharp line bounds for the scalar inverse trace and logarithm, the matrix first-return estimate and size dependence. |
| argument | [Argument](#argument) | Two-site Schur complement, first visits to powers of one group element, an inverse differential inequality and elimination of the other types. |
| dependency | [C1883](Yin_C_A1883_v1.md#decision-reviewed-directed-edges) | First-visit inequality for a nonnegative geometric series, also proved here for general bounded kernels. |
| review | [R1848](../audits/reviews/Yin_R_A1848_v1.md#finding) | Independent inspection of the full statement and proof, including the first-visit identity and the matrix spectral count. |
