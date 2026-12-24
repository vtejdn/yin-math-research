---
author: Yin
---

# Superlinear determinant loss approaching the critical growth rate from above

For injective integral pencils with invertible constant term, subexponential growth of the number of nonzero coefficient words after left normalization by that term gives a nonnegative logarithmic determinant.
Even for two partial permutations of square and cube zero, the logarithm can be negative with superlinear magnitude when the growth rate approaches one from above at a power rate.
The group and generating pair stay fixed and the inverses are absolutely summable for every exponential word weight.

I obtained the estimates for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) by combining [C1620](Yin_C_A1620_v1.md#statement) with [C1723](Yin_C_A1723_v1.md#statement).
This tests uniformity in size near the boundary of [C1713](Yin_C_A1713_v1.md#statement).
The construction uses growing sizes and leaves fixed-template finiteness open.

## Statement

There is a fixed finitely presented torsion-free group \(\Gamma=\langle a,b\rangle\) with an epimorphism to \(\mathbb Z\) taking \(a,b\) to \(-3,2\), respectively.
Let
\[
  0<\theta<1,\qquad
  \gamma=7\cdot10^{-7}\min\big(\theta,(1-\theta)/203.45\big),\qquad
  0<\delta<\frac{\gamma}{1+\gamma}.
\]
Put \(\eta=\gamma-(1+\gamma)\delta>0\) and \(\sigma=\theta(1-\delta)\).
At arbitrarily large sizes \(N\) there are boundedly invertible matrices
\[
                  T_N=I_N-P_N a-Q_N b
\]
with zero-one partial permutation matrices \(P_N,Q_N\) satisfying \(P_N^2=Q_N^3=0\).
The graph of \(P_N+Q_N\) is strongly connected.
Write \(\beta_N\) for the upper exponential rate \(\limsup_l b_l^{1/l}\) for the counts of nonzero words on \(P_N,Q_N\), and \(\Phi_N(c)=P_N^*cP_N+Q_N^*cQ_N\).
Then
\[
             \rho(\Phi_N)=\beta_N,\qquad
                     c N^{-\delta}\le\beta_N-1\le C N^{-\delta}.     \tag{1}
\]
With the summed trace \(\mathrm t\),
\[
 \begin{split}
       \mathcal P(T_N)&=\mathrm t\log|T_N|
                                    \le -c N^{1+\eta},\\
       \mathrm t\mathbf1_{(0,\exp(-cN^\sigma)]}(|T_N|)
                                    &\ge c N^{1+\eta-\sigma},\\
                c N^\sigma\le\log\|T_N^{-1}\|_\lambda
                                    &\le C_\lambda N^\sigma
                                         \qquad(\lambda\ge0),        \tag{2}
 \end{split}
\]
where \(\|\cdot\|_\lambda\) denotes the total absolute sum of coefficients weighted by \(\exp(\lambda |w|)\) in word length on \(a,b\) and their inverses.
The same sequence works for every \(\lambda\).
Constants \(c,C>0\) can depend on \(\theta,\delta\), and \(C_\lambda\) also on \(\lambda\).
Every row and column has at most three terms, so \(\|T_N\|\le3\).

## Argument

Take the finitely presented input group of [C1620 (2)](Yin_C_A1620_v1.md#size-depth-and-inverse-norm) with a fixed finite marking and the stated parameter \(\theta\).
For every sufficiently large \(s\) it gives an invertible integral \(B_s\) of size \(s\) with at most three signed terms per row and column, of word lengths at most one.
Use [C1723](Yin_C_A1723_v1.md#statement) with
\[
                  R=\left\lceil s^{\delta/(1-\delta)}\right\rceil .
\]
This construction fixes the output group and the marking once and for all, with the indicated heights by \(a=gh^{-1}g,\ b=g^{-1}h\).
It gives \(N\asymp sR\), hence \(s\asymp N^{1-\delta}\) and \(R\asymp N^\delta\).
Pass to strictly increasing sizes if needed.

C1723 gives equality of the rates and \(\beta_N\le2^{1/R}\).
For the opposite estimate choose one of the negative edges added on the cyclic tour in [the sign construction](Yin_C_A1723_v1.md#a-directed-graph-with-positive-edges).
Its auxiliary vertex has two identity loops.
After the tree expansion these give two closed walks of bounded lengths from that vertex, since the trees have uniformly bounded sizes.
They choose different branches at the split of their two outgoing leaf routes.
After [the long path expansion](Yin_C_A1723_v1.md#long-paths-and-the-two-partial-permutations) both lengths are \(O(R)\).
Start each walk at the departure vertex giving the two different first symbols at that split, by cyclically moving their common initial route to the end.
The two walks in either concatenation order give two closed walks of the same length \(p\le C_0 R\) with distinct first symbols.
Thus there are at least \(2^l\) surviving words of length \(lp\) for each \(l\), so \(\beta_N\ge2^{1/(C_0R)}\).
This gives (1).

The [exact determinant and positive count comparisons](Yin_C_A1723_v1.md#exact-transfer-and-the-inverse-bound) preserve the upper bound \(-c s^{1+\gamma}\) on the logarithm and the lower count \(c s^{1+\gamma-\theta}\) at \(\exp(-c s^\theta)\).
Since
\[
    (1-\delta)(1+\gamma)=1+\eta,\qquad
                   (1-\delta)\theta=\sigma ,
\]
decreasing \(c\) if necessary gives the first two bounds of (2).
The latter implies the inverse operator norm is at least \(\exp(c N^\sigma)\), and every indicated coefficient norm dominates the operator norm.
For the upper bound, [C1723 (4)](Yin_C_A1723_v1.md#statement) and C1620 (2) give
\[
                \log\|T_N^{-1}\|_\lambda
                    \le C_\lambda'\big(\log(1+sR)+R+s^\theta\big).
\]
Here \(\delta/(1-\delta)<\gamma<\theta\), so \(R=O(s^\theta)\).
This proves (2).

## Current assessment

[Selected decision](#decision-reviewed-superlinear-rate)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:16 |
| status | open |
| reason | The joint choice of parameters and quantitative estimates await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Superlinear loss for one fixed pair of group generators with rates tending to one, small singular counts and weighted inverses. |
| argument | [Argument](#argument) | Choice of path length, doubled loops, exact determinant transfer and exponent calculation. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Statement (2) on the finitely presented input group with sparse signed rows and columns. |
| dependency | [C1723](Yin_C_A1723_v1.md#decision-initial) | Exact transfer, size and weighted norm bounds, plus the two auxiliary loops. |

### Decision reviewed-superlinear-rate

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:18 |
| status | proved |
| reason | The two loop routes give the lower rate bound on the same scale as the path upper bound. R1684 checks the exponent conversion and R1683 the exact transfer. The opening comparison specifies normalization by the constant term. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Superlinear loss for one fixed pair of group generators with rates tending to one, small singular counts and weighted inverses. |
| argument | [Argument](#argument) | Choice of path length, doubled loops, exact determinant transfer and exponent calculation. |
| dependency | [C1620](Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Statement (2) on the finitely presented input group with sparse signed rows and columns. |
| dependency | [C1723](Yin_C_A1723_v1.md#decision-reviewed-sparse-rate) | Exact transfer, size and weighted norm bounds, plus the two auxiliary loops. |
| review | [R1684](../audits/reviews/Yin_R_A1684_v1.md#finding) | Independent inspection of the quantitative result and its scope, conditional on C1723. |
