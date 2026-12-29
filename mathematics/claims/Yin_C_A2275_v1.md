---
author: Yin
---

# Comparing kernel projections and resolvents at every scale from finitely many free moments

I obtained this result for Yin on 29 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract), on [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
In [C2263](Yin_C_A2263_v1.md#statement) the comparison concerns dimensions.
Here the kernel projections themselves can be tested against any contraction of the common algebra.
One inverse in a corner suffices to do this simultaneously for all the tests.

## Statement

### A common lower bound in the base

Assume [C2263 (1)](Yin_C_A2263_v1.md#statement) for \(m\ge2\) finite tracial von Neumann algebras \(M_i\subset M\) with common base \(B\), trace \(\mathrm t\) of mass \(n\), expectation \(E\) onto \(B\), and comparison copies free over \(B\) denoted by hats.
Thus every alternating product of centered elements of length at most \(2L\) has zero expectation in \(M\), with \(L\ge1\).
Use the same notation on amplifications, with summed traces and \(n\) adjusted to the input size.
For positive bounded \(A_i\in M_i\) take the kernel projections \(p,\hat p\) of \(\sum A_i,\sum\hat A_i\).
Put
\[
 q=E(p),\qquad d_0=\widehat E(\hat p),\qquad h=n-\mathrm t(d_0).
\]
There exists \(b\in B\) such that
\[
  0\le b\le q,\quad b\le d_0,\qquad
  0\le \mathrm t(d_0-b)\le\mathrm t(q-b)\le\frac{h}{L+1}.              \tag{1}
\]
In particular
\[
  0\le \mathrm t(p)-\mathrm t(\hat p)\le\frac{h}{L+1},\qquad
  \|q-d_0\|_1\le\frac{2h}{L+1}-(\mathrm t(p)-\mathrm t(\hat p)).
\]
Here \(\|X\|_1=\mathrm t(|X|)\).
Even the dimension bound now uses only the free rank of the constraints, independently of their division among the algebras.

### Elimination and resolvents

For a homogeneous linear system whose rows each use one algebra, take \(h\) to be the free rank of the full system on all its input coordinates.
Project its solution space to a selection of coordinates and take closure.
For the expectations \(q',d'\) of the projections onto these two spaces there exists \(b'\) with
\[
  0\le b'\le q',\quad b'\le d',\qquad
  \max\{\mathrm t(q'-b'),\mathrm t(d'-b')\}\le\frac{h}{L+1}.           \tag{2}
\]
This holds after any common invertible change of the coordinates over the base before selection.

In particular let \(T,\hat T\) be the two evaluations of a rectangular expression in the individual algebras using sums, products, blocks, adjoints and affiliated Moore–Penrose inverses.
Take any such linear system presenting its graph by selection, including any auxiliary variables.
Write \(\Delta E\) for the actual expectation less the free expectation of corresponding expressions.
Then for **every** \(s>0\), with \(f_s(t)=s/(s+t)\),
\[
 \begin{split}
 \mathrm t\big((\pm\Delta E f_s(T^*T))_+\big)&\le h/(L+1),\\
 \big|\mathrm t f_s(T^*T)-\mathrm t f_s(\hat T^*\hat T)\big|&\le h/(L+1).
 \end{split}                                                            \tag{3}
\]
The bounds hold also for the kernel projections by sending \(s\) to zero.
For self-adjoint evaluations, at every \(x\in\mathbb R,\ y>0\),
\[
  y\,\big\|\Delta E\big((T-(x+iy)I)^{-1}\big)\big\|_1
                 \le h/(L+1).                                        \tag{4}
\]
No coefficient, inverse norm or spectral gap enters the bounds.

For example take two infinite order elements with no freely nontrivial relation of at most \(2L\) powers.
For a \(b_0\)-by-\(a_0\) complex matrix sum \(T=B_0+\sum_\lambda B_\lambda w_\lambda\) with \(w_\lambda\) a product of \(k_\lambda\ge1\) powers, one may take
\[
                 h=b_0+\sum_\lambda k_\lambda\operatorname{rank} B_\lambda .            \tag{5}
\]
The free evaluation uses two free generators and the underlying group traces are normalized.
Any bounded measurable functions of the individual generators may replace the powers.
In particular (3) compares the slopes of the regularized logarithms in [C2264 (3)](Yin_C_A2264_v1.md#unitary-letters) in the variable \(\frac12\log s\), even at scales smaller than any prescribed function of \(L\).
The order \(1/L\) in (1), (3) and (4) cannot in general be improved.

## Argument

### An operator inequality on the rescaled kernel

Fix \(s>0\) small and use \(C,H_i,R_i,D_i,d=sC^{-1}\) from [the first part of C2263](Yin_C_A2263_v1.md#influence-of-a-kernel-on-the-first-layers).
Only the free metric identities and the first \(L\) word levels are needed.
In particular
\[
 \begin{split}
 d&=s\widehat E\big((\textstyle\sum_i\hat A_i+s1)^{-1}\big),\quad
 0<d\le1,\qquad 0\le D_i\le1,\quad \sum_i(1-D_i)=1-d,\\
 R_i-D_i&=C^{-1/2}A_i C^{-1/2},\qquad E(R_i^{-1})=1 .
 \end{split}
\]
All inverses in this display and \(d^{-1}\) are bounded at fixed \(s\).
Write \(P\) for the projection onto \(d^{-1/2}\operatorname{ran}p\), equivalently the common kernel of the \(R_i-D_i\).
Put \(\epsilon=1/(L+1)\) and \(H=d+\epsilon(1-d)\).

For every \(z\in M\) with \(Pz=z\) we claim
\[
                     E(z)^*E(z)\ \le\ E(z^*H z).                        \tag{6}
\]
Indeed the proof of [C2263 (4)](Yin_C_A2263_v1.md#influence-of-a-kernel-on-the-first-layers) works for the vector \(z\) in place of its projection vector.
Write \(z_w\) for its components on the reduced word spaces of length at most \(L\).
For \(i\) an allowed new initial letter and \(|w|<L\), reduction gives \((R_i-D_i)(z_w+z_{iw})=0\).
Pair \(R_i^{-1/2}z_w\) with \(R_i^{1/2}(z_w+z_{iw})\).
The squared norm of the first vector and the pairing both equal \(\|z_w\|_2^2\) by compression and orthogonality.
Thus
\[
       \|(1-D_i)^{1/2} z_w\|_2^2 \le \|D_i^{1/2}z_{iw}\|_2^2 .
\]
With \(F_0=\|E(z)\|_2^2,\ F_j=\sum_{|w|=j}\|D_{w_1}^{1/2}z_w\|_2^2\) for \(j>0\), this gives
\[
            F_{j+1}\ge F_j-\sum_{|w|=j}\|d^{1/2}z_w\|_2^2 .
\]
The total error is at most \(\|d^{1/2}z\|_2^2\) since the word projections commute with the left base action.
Hence
\[
        (L+1)\|E(z)\|_2^2
               \le\sum_{j=0}^L F_j+L\|d^{1/2}z\|_2^2
               \le \|z\|_2^2+L\|d^{1/2}z\|_2^2.
\]
Use this also on \(zv\) for all \(v\in B\).
Bimodularity and faithfulness give (6).

### Inverting inside the kernel

In \(PMP\) let \(K=(PHP)^{-1}\), extended by zero, with \(K=0\) on an empty corner.
Taking \(z=K\) in (6) gives
\[
                 E(K)^2\le E(KHK)=E(K),\qquad 0\le E(K)\le1 .
\]
The projection onto \(d^{1/2}\operatorname{ran}P\) is \(p\).
Its formula \(d^{1/2}P(PdP)^{-1}P d^{1/2}\) in the same convention follows by polar decomposition.
Since \(H\ge d\),
\[
   d^{1/2}K d^{1/2}\le p,\qquad
   b_s=d^{1/2}E(K)d^{1/2}\le q,\quad b_s\le d .
\]
Moreover \(P,p\) have equal trace, so
\[
        \mathrm t(q-b_s)=\mathrm t(P)-\mathrm t(Kd)
              =\mathrm t(K(H-d))
              =\epsilon\,\mathrm t(E(K)(1-d))\le\epsilon\,\mathrm t(1-d).
\]
As \(s\downarrow0\), \(d\) decreases to \(d_0\) by normality.
Take any weak star limit point of \(b_s\) along this limit, which exists by compactness of the positive unit ball.
Order and trace pass to the limit.
The dimension inequality \(\mathrm t(p)\ge\mathrm t(\hat p)\) is [C2263 (2)](Yin_C_A2263_v1.md#statement), so (1) follows.
The trace norm bound uses \(q-d_0=(q-b)-(d_0-b)\).

### Selecting coordinates

Group the rows by algebra and take their Grams, so (1) applies.
Invertible changes over the base preserve the free rank and the row condition.
Write \(e\) for the selection projection.
For \(\delta>0\) change the solution space by multiplying by \(e+\delta(1-e)\).
For its projection \(p_\delta\) the selected block is
\[
    e p_\delta e=e p\big(p e p+\delta^2(p-p e p)\big)^{-1}p e ,
\]
using the original solution projection \(p\) and its corner.
By polar decomposition of \(ep\) this increases as \(\delta\downarrow0\) to its range projection, since the scalar function \(t/(t+\delta^2(1-t))\) increases to the positive support indicator on \([0,1]\).
Apply (1), compress to \(e\), and take a weak star limit point of the compressed common lower bounds.
Compression cannot increase the traces of positive differences, and the same limit calculation applies in the free model.
This proves (2).

The [graph equations in C2263](Yin_C_A2263_v1.md#removing-auxiliary-variables) present the stated affiliated expressions by selecting both their input and their output.
To identify the projection, the affiliated column module of the graph is generated by the bounded isometry
\[
             \binom{I}{T}(I+T^*T)^{-1/2}
\]
by polar decomposition and invertibility of the last factor in the affiliated ring.
Its Hilbert space range is the graph of the closed operator by spectral calculus.
As in C2263, the support projection for the selected module equals the projection onto the closure of the Hilbert space selection.

For \(T/\sqrt s\) the upper left block of the graph projection is \(f_s(T^*T)\).
The change of output is over the base.
Compress (2) to this block.
For a difference \(U-V\) of positive elements the trace of the positive part is at most \(\mathrm t(U)\), by testing on its positive spectral projection.
Using the common lower bound gives both signs in (3) and hence the scalar estimate.
Normality and bounded convergence give the zero scale limit.

For (4) change the graph to that of \(S=(T-xI)/y\).
Its projection has diagonal blocks \(a=(I+S^2)^{-1},I-a\) and both other blocks \(c=Sa\).
The difference of expectations has diagonal blocks \(\Delta E(a),-\Delta E(a)\) and equal other blocks \(\Delta E(c)\).
In the orthonormal basis \((1,\pm i)/\sqrt2\) it has zero diagonal and off-diagonal blocks \(\Delta E(a)\pm i\Delta E(c)\).
Thus its trace norm is twice \(\|\Delta E(c+ia)\|_1\).
It is at most \(2h/(L+1)\) by (2).
Since \(c+ia=y(T-(x+iy)I)^{-1}\), this proves (4).

Finally the cyclic algebras satisfy the hypotheses by [the power test in C2263](Yin_C_A2263_v1.md#removing-auxiliary-variables).
Factor each \(B_\lambda\) through its rank and use one vector of that size per letter to transmit the factored input down the word.
A final scalar row block gives the output by summation.
This triangular system has free rank equal to the number of equations in (5), since the auxiliary and output coordinates have unit triangular coefficient matrix.
Differentiation under the trace for \(s>0\) gives the slope assertion.
For sharp order take two reflections \(u,v\) from [the dihedral example of C2263](Yin_C_A2263_v1.md#splitting-at-the-free-kernel).
Use \(A_1=1-u,\ A_2=1-v\) in (1), and \(T=A_1+A_2\) in (3) and (4).
The actual nullity is \(1/(2L+2)\) and the free nullity is zero with bounded system size.
Pass to zero in (3) and take \(x=0,\ y\downarrow0\) in the imaginary part in (4).
This example for the general estimates has torsion.

## Current assessment

[Selected decision](#decision-reviewed-projection-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:47 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common lower bounds, graph selections, resolvent comparisons at every scale and sharp orders. |
| argument | [Argument](#argument) | Word levels, inverse in the rescaled kernel, coordinate compression, graph blocks and examples. |
| dependency | [C2263](Yin_C_A2263_v1.md#decision-reviewed-finite-freeness) | Hypotheses, the metric and word levels through (4), sign in (2), graph equations, power tests and dihedral example. |
| dependency | [C2264](Yin_C_A2264_v1.md#decision-reviewed-local-logarithms) | Definition of the regularized logarithms in the slope application. |

### Decision reviewed-projection-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:51 |
| status | proved |
| reason | I accept (1)–(5) after R2241. The metric at positive shift works with any free kernel. The compressed inverse gives a common lower bound, and the graph rotation keeps the constant for complex resolvents. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common lower bounds, graph selections, resolvent comparisons at every scale and sharp orders. |
| argument | [Argument](#argument) | Word levels, inverse in the rescaled kernel, coordinate compression, graph blocks and examples. |
| dependency | [C2263](Yin_C_A2263_v1.md#decision-reviewed-finite-freeness) | Hypotheses, the metric and word levels through (4), sign in (2), graph equations, power tests and dihedral example. |
| dependency | [C2264](Yin_C_A2264_v1.md#decision-reviewed-local-logarithms) | Definition of the regularized logarithms in the slope application. |
| review | [R2241](../audits/reviews/Yin_R_A2241_v1.md#finding) | Independent inspection of the full proof, the common metric, all graph tests and general sharpness. |
