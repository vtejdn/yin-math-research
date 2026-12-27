---
author: Yin
---

# Simultaneous matrix bounds and testing a diagonal after a projection

<a id="statement"></a>
## Two restrictions on the same matrix space

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) the entries at exceptional pairs of a letter can enter a second equation as a full matrix multiplying an independent column.
One then needs an estimate on a matrix space in place of the [estimate for scalar functions](Yin_C_F0757_v1.md#profiles).
We give such an estimate, including a way to read a diagonal after restricting the output of the equation.
The result is finite dimensional.

Fix \(b\ge 1\) and a complex linear space \(\mathcal A\) of \(n\)-square matrices of dimension at most \(b\).
Let \(P\) be an orthogonal projection of codimension \(r\), and fix \(0<\eta<1\).
There are a positive semidefinite contraction \(K=PKP\) and an orthogonal projection \(Q\) such that
\[
  \operatorname{Tr}(I-K^2)\le r+b\eta n,\qquad
  \operatorname{rank}(I-Q)\le 2b(r+b\eta n),                         \tag{1}
\]
and simultaneously for \(A\in\mathcal A\),
\[
 \|KA\|\le\frac{\|KA\|_{\rm HS}}{\sqrt{\eta n}},
   \qquad
 \|AQ\|\le\sqrt 2\,\|KA\| .                                          \tag{2}
\]
Here \(\operatorname{Tr}\) is the unnormalized trace and \(\|\cdot\|\) without a subscript is the operator norm.
One may further decrease \(Q\) to any subprojection in (2), charging its additional rank in (1).
All selections can be measurable from \(P\) and a specified spanning list.
In particular no estimate on the conditioning of this list is needed.

For any \(A\) in the space given as
\[
            A=\operatorname{diag}(u)
                 +\sum_{j=1}^g\operatorname{diag}(v_j)D_j ,
\]
where the \(D_j\) are prescribed, use the same \(Q\) on the right in every term.
For each site \(i\) with \(Q_{ii}\ge 1/2\) put
\[
          \lambda_j(i)=\frac{(D_jQ)_{ii}}{Q_{ii}} .
\]
Then
\[
   \left|u(i)+\sum_j v_j(i)\lambda_j(i)\right|
                 \le \frac{2\sqrt 2}{\sqrt{\eta n}}\,\|KA\|_{\rm HS},
       \qquad
   |\lambda_j(i)|\le \sqrt 2\,\|e_i^*D_j\|_2 .                       \tag{3}
\]
This only requires membership of the sum in the space.
Trying to bound \(u(i)\) by itself can fail even if each \(D_j\) has zero diagonal, as [the example below](#example) shows.

We also prove a [Gaussian estimate](#gaussian) for using the same left contraction with a small set of masked probes.
The right restriction in (2) is needed in (3) and is not placed on the random columns of the original equation.

<a id="argument"></a>
## A left contraction for all directions

Take a basis \(A_a,\ 1\le a\le b'\), of the space, with \(b'\le b\).
For \(b'=0\) take \(K=P,\ Q=I\).
Otherwise put \(B_a=PA_a\).
For a positive definite Hermitian \(b'\)-square matrix \(G\) write
\[
             L(G)=\sum_{a,c}G_{ac}B_aB_c^* .
\]
This linear map takes positive semidefinite matrices to positive semidefinite matrices, by factoring \(G\).
For \(\tau>0\) minimize
\[
        \log\det(I+L(G))-\eta n\log\det G+\tau\operatorname{Tr}G .
\]
The minimum exists.
Indeed the first term is nonnegative, and the sum of the last two terms is a sum of scalar functions of eigenvalues, each bounded below and diverging at zero and at infinity.
Let \(S=(I+L(G))^{-1/2}\) at a minimizer.
For \(c\in\mathbb C^{b'}\) put \(B(c)=\sum_a c_aB_a\).
Differentiating along \(cc^*\) gives
\[
                \|SB(c)\|_{\rm HS}^2+\tau\|c\|^2
                         =\eta n\, c^*G^{-1}c .                      \tag{4}
\]
For the columns of \(G^{1/2}\) sum these equalities.
Since \(S L(G) S=I-S^2\), this gives
\[
          \operatorname{Tr}(I-S^2)+\tau\operatorname{Tr}G=b'\eta n .
\]
Also \(cc^*\preceq(c^*G^{-1}c)G\) by Cauchy–Schwarz.
Consequently \(SB(c)B(c)^*S\preceq(c^*G^{-1}c) I\).

The matrix \(S\) commutes with \(P\) and is identity on its orthogonal complement.
Take a limit \(K\) of \(SP\) along a subsequence as \(\tau\downarrow0\).
The trace inequality in (1) follows.
By (4) the operator bound gives the first assertion of (2) for the limit for every \(A=\sum c_a A_a\) with fixed \(c\).
The compactness is only on the matrices \(SP\).
Even if some eigenvalues of \(G\) diverge, this one choice of \(K\) works on the whole space.

<a id="right"></a>
## Changing sides and reading the diagonal

Let \(E\) be the spectral projection of \(K^2\) onto eigenvalues below \(1/2\), of rank at most \(2(r+b\eta n)\).
Take \(Q\) to project onto the orthogonal complement of
\(\sum_a A_a^*\operatorname{ran}E\).
This gives (1) and \(EAQ=0\) for the entire space.
Hence for every \(x\)
\[
     \|AQx\|^2\le 2\|KAQx\|^2\le 2\|KA\|^2\|x\|^2 .
\]
The diagonal of \(AQ\) divided by \(Q_{ii}\) gives (3) since \(\|Qe_i\|=\sqrt{Q_{ii}}\).
At most \(2\operatorname{rank}(I-Q)\) indices fail \(Q_{ii}\ge 1/2\).

For measurability one can choose \(K\) directly among the compact feasible contractions for its trace and the first assertion of (2).
For each fixed size their tests are real polynomial inequalities with finite dimensional quantifiers, using squared norms on arbitrary unit vectors and all coefficients of the given spanning list.
Minimize successive real coordinates in fixed order by the [real quantifier convention](Yin_C_F0583_v1.md#convention).
The spectral projection and the indicated orthogonal complement are measurable as well.

<a id="example"></a>
### A cancellation with zero diagonal

For \(n=m^2\), partition the sites into \(m\) sets of \(m\) sites.
Let \(D\) equal one on distinct sites in a common set and zero elsewhere.
It has zero diagonal and only \(O(n^{3/2})\) nonzero entries.
But \(A=I+D\) has rank \(m\).
For \(m<\eta n\), (2) forces \(KA=0\), since a matrix of rank at most \(m\) has squared Hilbert–Schmidt norm at most \(m\) times its squared operator norm.
Hence \(AQ=0\), and on the sites in (3) the diagonal contribution from \(D\) is exactly \(-1\).
One can take \(P=I\) and \(\eta\) small at fixed \(b\) so there are such sites for all sufficiently large \(m\).
This is a deterministic matrix example about the bound.
It makes no assertion about the probability of such an entry pattern in the original problem.

<a id="gaussian"></a>
## Keeping a lower bound in the presence of masked Gaussian columns

Here is a further consequence for the family \(\mathcal B=K\mathcal A\).
Take any list of at most \(\exp(c_\eta n)\) subspaces \(V\subset\mathbb C^n\) of dimension at most \(\eta n/8\), and let \(Z\) be a common diagonal projection deleting at most \(\eta n/8\) coordinates.
Take independent centered circular Gaussian \(n\)-columns \(g_l\) of covariance \(I/n\), with \(1\le l\le d_n\), \(b d_n=o(n)\) for fixed \(b,\eta\).
All preceding data, including \(Z\) and the subspaces, are fixed before these Gaussian draws.
With conditional probability at least \(1-e^{-c_\eta n}\) for all sufficiently large sizes, simultaneously for every such \(V\), every \(B_l\in\mathcal B\) and \(f\in V\),
\[
 \left\|f+\sum_{l=1}^{d_n}B_l Z g_l\right\|
             \ \ge\ c\left(\|f\|+
                     \left(\frac1n\sum_l\|B_l\|_{\rm HS}^2\right)^{1/2}
                             \right).                                 \tag{5}
\]
Here \(c>0\) is absolute and \(c_\eta>0\) may be taken sufficiently small.
In particular the deletion can be determined by earlier tests before the probe draws.

For the proof normalize \(\sum_l\|B_l\|_{\rm HS}^2=n\).
Writing \(V^\perp\) also for the corresponding projection, we have
\[
            \sum_l\|V^\perp B_l Z\|_{\rm HS}^2\ge 3n/4 .
\]
Indeed the deletion and projection cost at most the sum of their codimensions times \(\sum_l\|B_l\|^2\le 1/\eta\).
For the random sum and its projection onto \(V^\perp\), the covariance matrices have operator norm at most \(1/(\eta n)\).
Their traces are at most one, and that of the projection is at least \(3/4\).
The squared norms are sums \(\sum_j t_j E_j\) of independent mean-one exponentials with weights the respective covariance eigenvalues.
For \(|u|\le\eta n/2\), the centered logarithmic moment generating function is at most \(2u^2\sum_j t_j^2\le 2u^2/(\eta n)\), by expanding \(-\log(1-u t_j)\).
Taking a sufficiently small positive or negative fixed multiple of \(\eta n\) shows that the norm of the sum is at most two and the norm of its projection at least \(1/2\), except with probability at most \(2e^{-c_0\eta n}\) for an absolute \(c_0>0\).

Use a \(1/32\)-net of the unit sphere of the coefficient space with norm
\((n^{-1}\sum_l\|B_l\|_{\rm HS}^2)^{1/2}\).
If the space is zero there is nothing to prove.
The net has size at most \(65^{2 b d_n}\) by packing disjoint balls.
The norm bound on the net gives an upper bound of three for the operator on that space by taking a nearest net point.
The lower bound on the projected net then gives at least \(1/4\) on the whole unit sphere.
The union over the stated subspaces fits the probability bound by decreasing \(c_\eta\).
For arbitrary coefficients projection gives a lower bound of \(1/4\) times their norm even after adding \(f\).
The upper bound of three and the triangle inequality then control \(\|f\|\), proving (5).

## Current assessment

[Selected decision](#decision-matrix-space-reviewed)

## Assessment history

### Decision matrix-space-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:11 |
| status | open |
| reason | The construction uses a regularized determinant on the coefficients and removes common preimages of exceptional output directions on the right. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Matrix restrictions](#statement) | Common contraction, orthogonal right projection, diagonal reading and the Gaussian application (5). |
| argument | [Simultaneous left estimate](#argument) | Regularized minimization and the limit in all directions. |
| argument | [Diagonal reading](#right) | Common exceptional directions and measurability. |
| argument | [Cancellation](#example) | Deterministic sparse matrices in (3). |
| argument | [Masked columns](#gaussian) | Uniform lower bound over subspaces prescribed before the Gaussian data. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation from evaluations at singular sizes. |
| support | [estimate for scalar functions](Yin_C_F0757_v1.md#profiles) | Scalar analogue for comparison only. |
| dependency | [real quantifier convention](Yin_C_F0583_v1.md#convention) | Measurable choice by real quantifiers. |

### Decision matrix-space-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:15 |
| status | proved |
| reason | The independent review verifies the common limits even for degenerate coefficient lists, the right restriction, diagonal cancellation and the Gaussian estimate for masks and subspaces preceding the draws. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Matrix restrictions](#statement) | Common contraction, orthogonal right projection, diagonal reading and the Gaussian application (5). |
| argument | [Simultaneous left estimate](#argument) | Regularized minimization and the limit in all directions. |
| argument | [Diagonal reading](#right) | Common exceptional directions and measurability. |
| argument | [Cancellation](#example) | Deterministic sparse matrices in (3). |
| argument | [Masked columns](#gaussian) | Uniform lower bound over subspaces prescribed before the Gaussian data. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation from evaluations at singular sizes. |
| support | [estimate for scalar functions](Yin_C_F0757_v1.md#profiles) | Scalar analogue for comparison only. |
| dependency | [real quantifier convention](Yin_C_F0583_v1.md#convention) | Measurable choice by real quantifiers. |
| review | [Independent review](../audits/reviews/Yin_R_F0767_v1.md#finding) | Independent review of simultaneous matrix restrictions, diagonal readings and masked Gaussian tests. |
