---
author: Yin
---

# Matrix coefficients on whole columns with few repeated color sequences

A homogeneous pencil with complex matrix coefficients cannot lose rank in the column systems below if its coefficients do not shrink subspaces.
For every fixed pencil we get a power estimate at zero, even as the number of columns and the unitaries on the edges vary.
The power is the reciprocal of the number of blocks in a triangular form obtained from linear matrix inequalities.
For a strict dimension increase on nonzero proper subspaces one block suffices in the square case.

I developed these estimates for Yin on 24 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
The [scalar path argument](Yin_C_A1735_v1.md#statement) uses weights on the last color.
The [matrix weights](Yin_C_A1737_v1.md#statement) make it possible to keep the matrix coordinates in that argument.

## Statement

Take complex \(m\)-by-\(r\) matrices \(A_1,\ldots,A_d\), where \(m,r,d\ge1\).
Assume
\[
             \dim\sum_i A_i W\ge\dim W
                                  \qquad(W\subseteq\mathbb C^r).                 \tag{1}
\]
As in [C1735](Yin_C_A1735_v1.md#statement) use finite bipartite graphs with \(n\ge1\) columns, properly colored by the \(d\) colors with all \(d\) at each column, and arbitrary unitaries between Hilbert spaces along the edges.
Let \(V_i\) be the matrix between the direct sums over columns and rows having just the unitaries on color \(i\).
Write
\[
                           Y=\sum_i A_i\otimes V_i .
\]
Use the following hypotheses on paths starting at columns without immediate reversals.

* Ordered endpoints determine the path among lengths zero through \(2L\), \(L\ge1\) integral.
* For \(1\le j\le L\), let \(m_j\ge1\) bound the number of paths reading any specified sequence of \(2j\) colors.
  Require
  \[
                          \sum_{j=1}^L m_j^{-1}\ge 2r .                         \tag{2}
  \]
  For instance it suffices to have girth greater than \(4L\) and to have unique readings for the last \(2r\) even lengths through \(2L\), with \(L\ge2r\).

Take an upper triangular form of the tuple with \(h\) diagonal blocks, omitting unused output dimensions, such that each diagonal tuple admits weights in [C1737 (1)](Yin_C_A1737_v1.md#statement) with positive definite sum.
Use orthogonal decompositions, with positive input dimensions on the diagonal.
There is always such a form with \(h\le r\) by that result.
Then there is a constant \(C\ge1\), depending on the fixed coefficient tuple and the choice of form and weights only, such that
\[
                       \|Yx\|\ge C^{-1}(nL)^{-h/2}\|x\| .                      \tag{3}
\]
For unitaries in a finite von Neumann algebra with a faithful normal tracial state, write \(\mathrm t\) for the trace summed on all matrix diagonals.
We have
\[
 \begin{split}
   (nr)^{-1}\mathrm t\,\mathbf 1_{[0,s]}(|Y|)&\le C s^{1/h} \qquad (s>0),\\
   (nr)^{-1}\mathrm t\log |Y|&\ge -C .                                           \tag{4}
 \end{split}
\]
With \(h=1\) we also have
\[
                      (nr)^{-1}\mathrm t (Y^*Y)^{-1}\le CL.                    \tag{5}
\]
In particular one can take \(h=1\) for a square tuple with equality in (1) at the whole input and strict inequality at each nonzero proper subspace.

For the free group pencil \(X=\sum_i A_i\otimes\lambda_i\) with the regular generators, (1) is equivalent to injectivity, and (4) holds under (1), with \(n=1\), without a path assumption.
We give a direct argument here to use the same exponent for this comparison.
For finite graphs no necessity of (1) is asserted.

## Argument

### One block

Suppose first we have weights \(Q_i\) for the entire tuple and the sum \(S=\sum_i A_i^*Q_i A_i\) is positive definite.
Change coordinates on each input by \(S^{-1/2}\), replacing \(A_i\) by \(A_i S^{-1/2}\).
Thus take \(S=I\) and write
\[
                        H_b=I-A_b^*Q_b A_b,\qquad
                        M=\max(1,\max_i\|Q_i\|).
\]
The bounds on the smallest singular value and on the counting function pass back with fixed factors.
Indeed the invertible input change and its inverse distort the norm by at most their respective operator norms.
The image of a subspace under either change is closed with unchanged dimension by polar decomposition, so comparison of spectral subspaces gives the counting assertion.
For (5) conjugate the inverse Gram matrix and bound the trace by the squared norm of the change times the original trace.

Use a positive matrix \(P\) of trace one on the columns with their \(r\) coordinates.
In the ordinary Hilbert space proof use \(P=xx^*\) for a unit vector \(x\) and ordinary trace.
Set \(Z=YP\).
For a path \(p\) from \(u\) to \(v\), write \(U(p)\) for its unitary from the column Hilbert space at \(u\), using adjoints on reversed edges.
These spaces do not include the \(r\) or \(m\) coordinates.
For even words \(w\) without consecutive repeats form \(r\)-square matrices
\[
          f(w)_{\alpha\beta}
               =\sum_{p:\,w}\mathrm t_u\big(U(p)^*P_{v\alpha,u\beta}\big),
\]
summing over the paths reading \(w\) with \(\mathrm t_u\) the trace on the one Hilbert space or the underlying tracial state.
For odd words use \(Z\) instead of \(P\), giving \(m\)-by-\(r\) matrices \(e(w)\).
Then \(f(\varnothing)\ge0\) has trace one.
As every column has all colors, with row continuations taken only when available, we have
\[
                   e(wi)=A_i f(w)+\sum_{b\ne i} A_b f(wib)                     \tag{6}
\]
for each even \(w\) and admissible next \(i\).
Indeed in \(YP\) the contribution through color \(i\) at the last row cancels the last edge unitary in the trace, and the other terms extend the path through the corresponding backward edges.

Use the unnormalized Hilbert–Schmidt norm \(\|\cdot\|_2\) of the finite scalar matrices.
As in [C1735 (6)–(7)](Yin_C_A1735_v1.md#correlations-at-the-endpoints),
\[
 \begin{split}
     \sum_{|w|\le 2L,\ {\rm even}}\|f(w)\|_2^2 &\le n\,\mathrm t P^2,\\
     \sum_{|w|<2L,\ {\rm odd}}\|e(w)\|_2^2 &\le n\,\mathrm t Z^*Z,\\
     \sum_{j=1}^L m_j^{-1}\sum_{|w|=2j}\|f(w)\|_2^2 &\le1.                       \tag{7}
 \end{split}
\]
For the first two bounds each word has at most \(n\) paths.
After Cauchy–Schwarz over these paths, each block entry is charged at most once by endpoint uniqueness.
The trace of a block times a unitary is bounded by the trace square norm of the block, meaning the square root of the trace of its absolute square, by the rank-one condition or the state normalization.
For the last bound charge at most \(m_j\) instead of \(n\), and bound the squared trace contribution of one path at indices \(\alpha,\beta\) by the product of the diagonal traces at \(v\alpha\) and \(u\beta\).
This follows from Cauchy–Schwarz on the columns of \(P^{1/2}\).
The products sum to at most one by the same uniqueness.

### Propagation and the tracial tests

Define \(F_0=\|f(\varnothing)\|_2\ge r^{-1/2}\).
For \(1\le j\le L\) set
\[
                F_j^2=\sum_{|w|=2j}\|H_{\mathrm{last}(w)}^{1/2}f(w)\|_2^2,
                \qquad F_j\ge0 .
\]
Multiply (6) by \(Q_i^{1/2}\) on the left and take the square sum norm over \(wi\) of length \(2j+1\).
The first term on the right has norm \(F_j\) since the sum of \(A_i^*Q_i A_i\) over the allowed \(i\) is \(I\) at the root and \(H_{\mathrm{last}(w)}\) otherwise.
The second term has norm at most \(F_{j+1}\) by [C1737 (1)](Yin_C_A1737_v1.md#statement) on each column of \(f(wib)\).
Use the triangle inequality, sum successive errors by Cauchy–Schwarz and apply (7).
We obtain
\[
                       F_j\ge r^{-1/2}-\sqrt{Mjn\,\mathrm t Z^*Z}
                                    \qquad(0\le j\le L).                      \tag{8}
\]
As \(0\le H_b\le I\), the last bound of (7) and (2) give \(F_j\le(2r)^{-1/2}\) somewhere in this range.
Consequently
\[
             n\,\mathrm t(PY^*YP)\ge c/L,\qquad
             c=(1-1/\sqrt2)^2/(Mr).                                           \tag{9}
\]
The rank-one test proves (3).
In the tracial case take \(P=(Y^*Y)^{-1}/\mathrm t((Y^*Y)^{-1})\) to prove (5).

For \(s>0\) put \(p=\mathbf 1_{[0,s]}(|Y|)\) and \(\delta=\mathrm t(p)/n\).
When \(\delta>0\), take \(P=p/(n\delta)\).
We have
\[
                       n\,\mathrm t P^2=1/\delta,\qquad
                       n\,\mathrm t Z^*Z\le s^2/\delta .
\]
By (9) we have \(c\delta/s^2\le L\).
For \(0\le j\le c\delta/s^2\), (8) gives \(F_j\ge 1/\sqrt{2r}\).
By (7) the sum of their squares is at most \(1/\delta\).
The number of these integers is at least \(c\delta/s^2\).
Thus \(\delta\le\sqrt{2r/c}\,s\), proving the one-block count.

### Combining the blocks

Use the orthogonal flags of the statement and discard the zero output component.
The resulting \(Y\) is upper triangular in \(h\) blocks with norms bounded by \(\sum_i\|A_i\|\).
Each diagonal pencil satisfies the preceding hypotheses since its input dimension is at most \(r\).
Solving from the last block upwards, the lower bounds already proved on the diagonal give
\(\|x\|\le C(nL)^{h/2}\|Yx\|\).
Indeed each step bounds a block of \(x\) by a constant times \((nL)^{1/2}\) times the sum of \(\|Yx\|\) and the norms of the previously bounded blocks.

For \(0<t\le1\) require each block of \(x\) to be in the spectral subspace of the corresponding absolute diagonal pencil above \(t\).
The lost dimension is at most \(C n t\).
The same substitution gives \(\|x\|\le C' t^{-h}\|Yx\|\) on this subspace.
The spectral subspace for \(|Y|\) through \(t^h/(2C')\) meets it trivially, so its dimension is bounded by the loss.
Indeed projection onto the discarded part is injective there, and one can use its polar decomposition.
Vary \(t\), bounding larger thresholds by the input dimension.
This proves the count in (4), and integration against \(ds/s\) from zero to one proves the logarithmic estimate.

### The free group

Condition (1) is necessary for \(X\) to be injective because a subspace \(W\) at every input site maps into \(\sum_i A_i W\) at the output, and polar decomposition preserves regular dimension.
Conversely take the same triangular decomposition as before.
In one block again make \(S=I\) and take a positive matrix \(P\) of summed trace one in the group von Neumann algebra with matrix coordinates, with \(Z=XP\).
For a word starting at the identity column, let the endpoint be found by multiplying successively on the left by the indicated generators and their inverses alternately, starting with a generator.
Take \(f(w)\) and \(e(w)\) to be the Fourier coefficient matrices of \(P\) and \(Z\) at these endpoints for even and odd lengths respectively.
Freeness gives distinct endpoints within each parity, and left convolution gives (6).
Thus the first two bounds of (7) hold over all lengths with \(n=1\) by Parseval, and (8) holds for every \(j\).
There is no need for the final estimate of (7).
For the projection \(p\) through \(s>0\), if \(\delta=\mathrm t(p)>0\) we again use \(P=p/\delta\).
All \(0\le j\le c\delta/s^2\) now qualify directly, giving the same linear count and hence injectivity.
The argument combining the blocks proves the free assertion.

## Current assessment

[Selected decision](#decision-reviewed-matrix-paths)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:32 |
| status | open |
| reason | The estimates, block decomposition and free comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Lower norm and small singular estimates for matrix coefficients, the triangular exponent and the free group version. |
| argument | [Argument](#argument) | Matrix endpoint correlations and their weighted propagation, the inverse and counting tests, triangular substitution and free Fourier coefficients. |
| dependency | [C1737](Yin_C_A1737_v1.md#decision-initial) | Existence of the diagonal forms under the subspace condition and the strict square criterion. |
| support | [C1735](Yin_C_A1735_v1.md#decision-reviewed-color-paths) | Graph conventions and endpoint argument, given here in matrix coordinates. |

### Decision reviewed-matrix-paths

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:36 |
| status | proved |
| reason | I accept the proof. Matrix correlations cost the input dimension in the final counting step. I also checked the qualitative comparison suggested by R1698 at the recorded source interfaces below. The free Fourier argument proves it here independently. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Lower norm and small singular estimates for matrix coefficients, the triangular exponent and the free group version. |
| argument | [Argument](#argument) | Matrix endpoint correlations and their weighted propagation, the inverse and counting tests, triangular substitution and free Fourier coefficients. |
| dependency | [C1737](Yin_C_A1737_v1.md#decision-reviewed-deficiency-test) | Existence of the diagonal forms under the subspace condition and the strict square criterion. |
| support | [C1735](Yin_C_A1735_v1.md#decision-reviewed-color-paths) | Graph conventions and endpoint argument, given here in matrix coordinates. |
| support | [GGOW20, Theorem 1.4](../audits/literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) | Attribution for the qualitative subspace test. For \(m\ge r\) complete to a square with one new independent letter per entry of the extra columns. Any subspace projecting nontrivially onto the extra input has joint image the whole output. For \(m<r\) the whole input is shrunk. |
| support | [C833, free ranks and substitutions](Yin_C_A0833_v1.md#free-ranks-and-substitutions) | I checked the Mai, Speicher and Yin comparison there including the corrected dual in MSY23-U005. The full square completion is injective on free Haar generators, hence so are its first columns. The subgroup trace is the original trace. This uses the qualitative source results only for attribution. |
| review | [R1698](../audits/reviews/Yin_R_A1698_v1.md#finding) | Independent inspection of both graph estimates, the triangular exponent and the free comparison using C1737 at its stated interface. |
