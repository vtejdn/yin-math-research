---
author: Yin
---

# Small singular values when a path is determined by its colors

To encode a large system by one scalar convolution one can place the input variables on different cosets of a subgroup.
An output can then contain a sum of variables with coefficients in the subgroup.
If the colors read on moderately long paths identify the paths and the graph has sufficiently large girth, such a system has at worst linear small singular mass, uniformly in its size.
Even arbitrary unitary coefficients in place of the subgroup elements give this bound.

I obtained the estimates on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
For contrast, the [cubic covers of C1484](Yin_C_A1484_v1.md#statement) have large girth and no such uniform estimate.
The extra requirement here concerns repetitions of colors.
We work with the whole column, including every equation the column reaches.

## Statement

Take a finite bipartite graph with parts \(I,J\), called columns and rows, with \(n=|I|\ge1\).
Color the edges properly with \(d\) colors, using every color at every column.
Thus each color gives an injection \(I\to J\).
Allow isolated rows.
Use nonzero complex numbers \(a_1,\ldots,a_d\) with \(\sum |a_i|^2=1\).
Let \(Y\) have a term \(a_i U_e\) at each edge \(e\) of color \(i\), with \(U_e\) any unitary from the Hilbert space of its column onto that of its row.
Use the Hilbert direct sums at input and output.
A path below is oriented and never immediately reverses an edge.
It starts at a column and its length counts edges.

Fix an integer \(L\ge2\).
Suppose the following conditions hold.

1. For paths of lengths at most \(2L\), the two endpoints in order determine the path, including its length.
   Include length zero.
   Girth greater than \(4L\) suffices.
2. Each color sequence of length \(2L-2\) is read on at most one path of that length.
   This also holds for all greater lengths by proper coloring.

Then
\[
                    \|Yx\|^2\ \ge\ (24nL)^{-1}\|x\|^2.             \tag{1}
\]
Suppose the coefficients are in a finite von Neumann algebra with a tracial state, using the summed trace \(\mathrm t\) on matrices.
The conclusions below use a faithful normal tracial state, or its tracial representation with the resulting faithful normal trace.
Put \(D(s)=n^{-1}\mathrm t\,\mathbf 1_{[0,s]}(|Y|)\).
Then
\[
 \frac1n\mathrm t\,(Y^*Y)^{-1}\le24L,\qquad
 D(s)\le \min(24Ls^2,10s),\qquad
 \frac1n\mathrm t\log |Y|\ge-1-\log 10.                            \tag{2}
\]
For \(D\) the variable is \(s\ge0\).
The bounds hold even if the group on the edges has torsion.
Multiplying all coefficients by \(c>0\) replaces \(s\) by \(s/c\) in the counting bound and adds \(\log c\) to the lower bound for the logarithm.

Here is a version allowing repetitions.
Assume condition 1 and replace condition 2 by the following, with \(1\le k\le L\).
For \(k\le j\le L\), let \(m_j\ge1\) bound the number of paths reading any given sequence of length \(2j\).
If
\[
                            \sum_{j=k}^L \frac1{m_j}\ge2,          \tag{3}
\]
all conclusions still hold.
For a sum \(A>1\) in (3) the same proof gives (1) and the inverse trace bound with \(24\) replaced by \(2/(1-A^{-1/2})^2\).

For a coset application take any subgroup \(H\le G\), a finite nonempty set \(I\) of left cosets \(xH\), and the convolution by \(\sum_i a_i g_i\) for distinct \(g_i\in G\).
Join \(xH\) to \(g_i xH\) with color \(i\) in a separate row set.
Use all the rows reached and restrict the input to \(I\).
Under the path conditions (1) and (2) apply to this restriction, with \(\mathrm t\) from \(H\).
In particular these sections cannot give losses per column tending to infinity for a fixed scalar template.
No assumption on determinants over \(H\) is needed.

## Argument

### Weights for one step

Write \(w_i=|a_i|^2\).
We want numbers \(q_i\ge0\) of sum one, with \(h_i=1-q_i\), satisfying
\[
       q_i/w_i\le2,\qquad
       \frac{q_i}{w_i}\left|\sum_{b\ne i} a_b z_b\right|^2
                         \le\sum_{b\ne i} h_b|z_b|^2.              \tag{4}
\]
If some \(w_i\ge1/2\), put all weight on that \(i\).
The other \(h_b\) equal one, so (4) holds by Cauchy–Schwarz.

Otherwise choose \(c>0\) so that one can take
\[
                           q_i(1-q_i)=c w_i .
\]
Indeed start with all smaller roots as \(c\) increases from zero to \(1/(4\max w_i)\).
If the sum does not reach one, change to the larger root at a maximum index \(i\) and go back toward zero.
The new sum is \(1+c(1-2w_i)+O(c^2)>1\) for small positive \(c\).
At a choice of sum one we have \(c=1-\sum q_i^2\), so \(q_i/w_i=c/(1-q_i)\le1+q_i\).
Also
\[
                \frac{q_i}{w_i}\sum_{b\ne i}w_b/h_b=1.
\]
This proves (4).

### Correlations at the endpoints

We use two kinds of positive matrices \(P\) on the columns.
For a unit vector \(x\) take the rank-one projection onto \(x\) and use ordinary operator traces.
For the tracial calculation take any bounded \(P\ge0\) in the column matrix algebra with \(\mathrm t P=1\).
Write \(\mathrm t\) in both cases and put \(Z=YP\).
Use the corresponding trace on individual diagonal blocks.

For a path \(p\) from \(u\) to \(v\), let \(U(p)\) carry the space at \(u\) to that at \(v\), using \(U_e\) from a column and \(U_e^*\) from a row.
For each even color word \(w\) without consecutive repeats set
\[
             f(w)=\sum_{p:\,w}\mathrm t_u\big(U(p)^*P_{v u}\big).
\]
Here \(p:\,w\) means that \(p\) reads \(w\), and \(\mathrm t_u\) denotes the trace on the block at \(u\).
Use the same formula with \(Z\) instead of \(P\) for odd words and call the result \(e(w)\).
Thus \(f(\varnothing)=1\).
For an even word \(w\) and a color \(i\) different from its last color, or any \(i\) at the empty word,
\[
                     e(wi)=a_i f(w)+\sum_{b\ne i} a_b f(wib).       \tag{5}
\]
Indeed every path for \(w\) continues uniquely along \(i\).
The \(i\)-term in \(Z\) cancels the last unitary in the trace and the other terms are exactly the available forward extensions, since the path then traverses an edge backwards.

There are at most \(n\) paths reading any given word.
For a single path the squared absolute value of its contribution is at most \(\mathrm t_u(P_{vu}^*P_{vu})\), or the corresponding quantity for \(Z\).
In the ordinary case the block has rank at most one, and in the tracial case use Cauchy–Schwarz with \(\mathrm t_u(1)=1\).
Condition 1 and Cauchy–Schwarz over the paths of each word give
\[
       \sum_{|w|\le 2L,\ {\rm even}} |f(w)|^2\le n\,\mathrm t P^2,
       \qquad
       \sum_{|w|<2L,\ {\rm odd}}|e(w)|^2\le n\,\mathrm t Z^*Z.      \tag{6}
\]
For \(f\) another bound for the squared contribution of a single path is \(p_u p_v\), where \(p_u=\mathrm t_u(P_{uu})\).
Use Cauchy–Schwarz on the two block columns of \(P^{1/2}\), with the unitary identification of the spaces.
Since \(\sum p_u=1\), condition 1 gives
\[
                \sum_{j=k}^L \frac1{m_j}\sum_{|w|=2j}|f(w)|^2
                         \le1.                                    \tag{7}
\]
For condition 2 take \(k=L-1\) and \(m_{L-1}=m_L=1\).

### Propagation and the inverse bound

Set \(F_0=1\), and for \(j>0\) let
\[
             F_j^2=\sum_{|w|=2j} h_{\mathrm{last}(w)}|f(w)|^2,
             \qquad F_j\ge0 .
\]
For \(0\le j<L\) take (5) over all \(w,i\) at length \(2j+1\) and use the square norm with weights \(q_i/w_i\).
The norm of the first term on the right is \(F_j\), since the allowed \(q_i\) sum to \(h_{\mathrm{last}(w)}\) or one at the empty word.
The remaining sum has norm at most \(F_{j+1}\) by (4).
The triangle inequality thus gives
\[
       F_{j+1}\ge F_j-\left(2\sum_{|v|=2j+1}|e(v)|^2\right)^{1/2},
       \qquad
       F_j\ge1-\sqrt{2jn\,\mathrm t Z^*Z}                          \tag{8}
\]
where the second assertion through \(L\) uses (6) and Cauchy–Schwarz.

By (7) some \(F_j\) with \(k\le j\le L\) is at most \(A^{-1/2}\).
Thus for \(A\ge2\),
\[
                n\,\mathrm t(PY^*YP)
                       \ge\frac{(1-2^{-1/2})^2}{2L}>\frac1{24L}.
                                                                    \tag{9}
\]
This proves (1) by the unit vector choice.
In a faithful Hilbert space representation (1) gives a bounded inverse for \(Y^*Y\).
Taking \(P=(Y^*Y)^{-1}/\mathrm t((Y^*Y)^{-1})\) in (9) gives the inverse trace bound.

### The linear estimate

The inverse bound gives \(D(s)\le24Ls^2\) by spectral calculus.
For \(\delta=D(s)>0\) take \(P\) equal to the small spectral projection divided by \(n\delta\).
Then \(n\,\mathrm t Z^*Z\le s^2/\delta\) and \(n\,\mathrm t P^2=1/\delta\).
By (8) we have \(F_j\ge1/2\) for every \(0\le j\le\delta/(24s^2)\), since this range is within \(0\le j\le L\).
By (6) their squared sum is at most \(1/\delta\).
There are at least \(\delta/(24s^2)\) such integers, so \(\delta^2\le96s^2\).
Integration of \(\min(1,10s)\,ds/s\) from zero to one gives the logarithmic estimate.

Finally for the coset assertion use fixed representatives \(x_u\).
When \(v=g_i u\) the block unitary is left translation on \(\ell^2(H)\) by \(x_v^{-1}g_i x_u\).
This gives exactly the stated model.

## Current assessment

[Selected decision](#decision-reviewed-color-paths)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:24 |
| status | open |
| reason | The two path bounds and their spectral consequences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Girth and color repetitions, operator lower bound, tracial inverse and counting estimates and the coset application. |
| argument | [Argument](#argument) | Weights for arbitrary scalars, endpoint correlations, propagation of their squared norms and the normalized spectral projection test. |
| support | [C1484](Yin_C_A1484_v1.md#statement) | Comparison only, large girth without the requirement on repetitions. |

### Decision reviewed-color-paths

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:26 |
| status | proved |
| reason | I accept the proof. The two endpoint bounds use different trace estimates, and the same weights propagate correlations for arbitrary complex coefficients. The inverse test and the shorter spectral test give the two scales uniformly. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Girth and color repetitions, operator lower bound, tracial inverse and counting estimates and the coset application. |
| argument | [Argument](#argument) | Weights for arbitrary scalars, endpoint correlations, propagation of their squared norms and the normalized spectral projection test. |
| support | [C1484](Yin_C_A1484_v1.md#statement) | Comparison only, large girth without the requirement on repetitions. |
| review | [R1695](../audits/reviews/Yin_R_A1695_v1.md#finding) | Independent review of both path conditions, the weights, all constants, the repetition variant and the subgroup application. |
