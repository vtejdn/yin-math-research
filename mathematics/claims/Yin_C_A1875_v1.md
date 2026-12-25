---
author: Yin
---

# An exact determinant and a vanishing first variation for two partial permutations

For \(P^2=Q^3=0\) the extra term \(Q^2\) in \(I-P-Q+Q^2\) permits an exact cycle calculation.
With signed group labels this gives a nonnegative logarithmic integral even at a kernel and over groups with torsion.
The first variation in the coefficient of \(Q^2\) vanishes between the two kernels.
The resulting concentration estimate at quadratic scale does not require a spectral gap.

I obtained the estimates on 25 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract), [A0004](../tasks/Yin_T_A0004_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
They use the [cycle calculation of C1873](Yin_C_A1873_v1.md#cycles-and-positive-small-singular-values) and concern the same nilpotence orders as [C1723](Yin_C_A1723_v1.md#statement).

## Statement

Let \(\Gamma\) be any discrete group.
A signed partial permutation has at most one entry per row and column, each occupied entry a single signed group element.
Let \(P,Q\) be two such matrices of size \(N\) with \(P^2=Q^3=0\), and set
\[
  T_t=I-P-Q+tQ^2,\qquad
  B=I-PQ,\qquad e=1_{\{0\}}(|B|),\qquad \nu=\mathrm t(e).
\]
Here \(t\in\mathbb C\), \(\mathrm t\) is the summed regular trace on matrices, \(F_D(h)=\mathrm t1_{[0,h]}(|D|)\), and \(\mathcal P\) denotes the logarithmic integral omitting zero.
Put \(f=\tfrac12(I+Q)e(I+Q)^*\).
Then
\[
 \begin{split}
   p_{\ker T_1}&=p_{\ker T_1^*}=f,\quad \mathrm t(f)=\nu,\quad fQ^2 f=0,\\
   \mathcal P(T_1)&=\mathcal P(B)+\nu\log2\ \ge\ \nu\log2,\qquad
                  F_{T_1}(h)-\nu\le4Nh\quad(h\ge0).                \tag{1}
 \end{split}
\]
The projection \(f\) has entries in \(\mathbb Q\Gamma\).
For a torsion-free group, \(\nu\) is the number of cycles of \(PQ\) with return \(+1\).
Each such cycle of length \(m\) contributes \(\log(2m)\) to \(\mathcal P(T_1)\), each with return \(-1\) contributes \(\log2\), and other components contribute zero.

For every \(h>0\) and \(\varepsilon=|t-1|\),
\[
             \nu-4N\varepsilon^2/h\le F_{T_t}(h)
                                   \le \nu+4N(h+\varepsilon).         \tag{2}
\]
If all the nonzero singular spectrum of \(T_1\) is at least \(c>0\), then \(F_{T_t}(\varepsilon^2/c)\ge\nu\).

## Argument

### Paths and cycles

The directed graph of \(PQ\) is a union of paths, isolated vertices and cycles, with the input index followed by the output index.
Multiplication of partial permutations follows the unique possible path, so the two nilpotence conditions forbid every consecutive pair of \(P\)-edges and every consecutive triple of \(Q\)-edges.
A path on \(m\) vertices can have its signs and labels cleared by diagonal conjugation.
Its block of \(B\) has full logarithm zero by triangularity.
Its singular values in increasing order are
\[
           2\sin\left(\frac{(2j-1)\pi}{4m+2}\right),
                               \qquad 1\le j\le m .
\]
Indeed the squared difference matrix for the forward shift has diagonal two except for the last one and adjacent entries \(-1\).
The sine vector at frequency \((2j-1)\pi/(2m+1)\) vanishes at site zero and has equal values at \(m,m+1\), giving the listed squares as distinct eigenvalues.
The first value is at least \(3/(2m+1)\ge1/m\) by the chord on \([0,\pi/6]\), and for \(j\ge2\) the chord on \([0,\pi/2]\) gives \(2(2j-1)/(2m+1)\ge j/m\).
Thus the count up to \(h\) is at most \(mh\).

On a cycle of length \(m\) with return \(\sigma g\), \(\sigma=\pm1\), apply [C1873](Yin_C_A1873_v1.md#cycles-and-positive-small-singular-values).
For \(g\) of infinite order the law of \(PQ\) on this block is Haar, of mass \(m\), giving zero logarithm for \(B\).
For \(g\) of finite order \(d\) it is uniform on the \(md\) roots of \(\sigma^d\), each of mass \(1/d\).
The logarithmic integral for \(B\) on these roots is \(\log(md)/d\) if \(\sigma^d=1\), and \((\log 2)/d\) otherwise, by the derivative at one or evaluation there.
The first case gives fixed dimension \(1/d\) and fixed projection by averaging \(md\) powers on the block.
Hence \(e\) is over \(\mathbb Q\Gamma\), the two kernels of \(B,B^*\) agree, and
\[
                  \mathcal P(B)\ge0,\qquad
                  F_B(h)-\nu\le Nh
\]
by the punctured cycle bound of C1873.

### The two kernel volumes

Direct multiplication gives
\[
             (I+P) T_1 (I+Q)=I-PQ=B.                                \tag{3}
\]
The two outer matrices are invertible with full logarithm zero by triangularity on the paths of \(P,Q\) and [the logarithmic determinant rules of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
Since their norms are at most two and nullities are equal, the singular value comparison of [C1867](Yin_C_A1867_v1.md#logarithms-and-singular-values) gives \(F_{T_1}(h)-\nu\le F_B(4h)-\nu\).

Let \(A\) denote the coordinate set of all cycles of \(PQ\) and \(D\) the set reached from \(A\) by the \(Q\)-step.
The step \(Q\) maps \(A\) bijectively to \(D\), and \(P\) maps \(D\) bijectively to \(A\) in the underlying graphs.
The sets are disjoint by \(P^2=0\).
On \(e\), \(P^*e=Q e\) since \(P Q e=e\) and the image of \(Q e\) lies on the domain of the partial permutation \(P\).
Consequently \((I+Q)e=(I+P^*)e\) is \(\sqrt2\) times an isometry on \(e\).
By (3) its image is both kernels of \(T_1,T_1^*\), with projection \(f\).
Also \(Q^2\) kills \(D\), and its nonzero images from \(A\) lie outside \(A\cup D\).
Indeed an endpoint in \(A\) would give three successive \(Q\)-steps, and an endpoint in \(D\) already has its \(Q\)-predecessor in \(A\).
This gives \(fQ^2 f=0\).

Extend the isometry \((I+Q)e/\sqrt2\) to a unitary \(S\) using the polar part of \((I-f)(I+Q)(I-e)\), invertible between the complementary spaces by (3) and the image description.
Relative to \(e,I-e\), \(S^*(I+P)^{-1}\) is lower triangular and \((I+Q)^{-1}S\) upper triangular, each with first diagonal block \(e/\sqrt2\).
Their full logarithms are zero, so their two complementary diagonal blocks together have full logarithm \(\nu\log2\).
The complementary block of \(S^*T_1 S\) is the corresponding product with the restriction of \(B\) between them.
Multiplicativity in the complementary corner gives (1), including zero dimensional cases by omission.

### Small perturbations

The upper bound in (2) follows by the norm change \(\varepsilon\) and (1).
For \(\varepsilon>0\) put \(s=\varepsilon^2/h\).
Within \(f\) require that \(Q^2\xi\) have zero projection to \(1_{(0,s]}(|T_1^*|)\).
The dimension cost is at most \(4Ns\) by polar decomposition and (1).
Since \(fQ^2 f=0\), on this subspace \(Q^2\xi\) lies entirely in the singular output space above \(s\).
Write \(G\) for the inverse of \(T_1\) from this latter output space to its corresponding input space, extended by zero.
Its norm is at most \(1/s\).
The vectors
\[
           w=\xi-(t-1)G Q^2\xi
\]
form a subspace of the same trace dimension, since the correction is orthogonal to \(f\).
They satisfy
\[
           T_t w=-(t-1)^2 Q^2 G Q^2\xi,\qquad
                   \|T_t w\|\le h\|\xi\|\le h\|w\|.
\]
Projection onto the singular subspace of \(T_t\) up to \(h\) is injective on this space by the strict inequality on the complementary spectral subspace.
This proves the lower bound.
With a gap use the inverse on the whole complementary output space, of norm at most \(1/c\), incurring no dimension cost.
At \(\varepsilon=0\) the claims follow directly from the kernel formula.

## Current assessment

[Selected decision](#decision-reviewed-quadratic-concentration)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:33 |
| status | open |
| reason | The two kernel factors and the quadratic bound without a gap await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cycle formula, kernel projection, linear bound off zero and quadratic concentration inequalities for the perturbation. |
| argument | [Argument](#argument) | Path singular values, two triangular factors, orthogonality of successive steps and a correction on a cutoff subspace. |
| dependency | [C1873](Yin_C_A1873_v1.md#decision-reviewed-inverse-binomials) | Cycle law, punctured counts and Haar calculation. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Triangular factors and determinant multiplicativity. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Singular value bounds under multiplication and perturbation. |

### Decision reviewed-quadratic-concentration

| Field | Value |
| --- | --- |
| date | 2026-12-25T05:37 |
| status | proved |
| reason | I accept the stated determinant and concentration estimates after checking the cycle roots, the two identical kernel lifts, the vanishing compression and the cutoff construction with the independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Cycle formula, kernel projection, linear bound off zero and quadratic concentration inequalities for the perturbation. |
| argument | [Argument](#argument) | Path singular values, two triangular factors, orthogonality of successive steps and a correction on a cutoff subspace. |
| dependency | [C1873](Yin_C_A1873_v1.md#decision-reviewed-inverse-binomials) | Cycle law, punctured counts and Haar calculation. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Triangular factors and determinant multiplicativity. |
| dependency | [C1867](Yin_C_A1867_v1.md#decision-reviewed-circle-powers) | Singular value bounds under multiplication and perturbation. |
| review | [R1838](../audits/reviews/Yin_R_A1838_v1.md#finding) | Independent inspection of the full statement and proof, including torsion, the zero corner and both forms of the estimate. |
