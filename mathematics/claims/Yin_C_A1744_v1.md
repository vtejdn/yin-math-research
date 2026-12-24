---
author: Yin
---

# Exact determinant tests with variable coefficients over a free group

The tree formula for the characteristic series can be evaluated at every strictly positive imaginary part.
The condition of negative imaginary part on each return block selects the solution by polynomial inequalities.
This gives a finite procedure for actual determinants, including the omitted-zero convention at a singular matrix and even evaluations involving unbounded inverses.

I developed this argument on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
It uses [C1743](Yin_C_A1743_v1.md#statement) for the quotient of ordinary determinants and [C1740](Yin_C_A1740_v1.md#statement) for logarithmic integrability on the support.

## Statement

Fix a free group \(F_d\) of finite rank and a finite rectangular matrix expression \(P\) made from its complex group algebra by sums, products, block formation, adjoints and two-sided inversions of square matrices.
Treat every complex scalar input as two real parameters.
Evaluate in the affiliated algebra of the regular representation, requiring all indicated inverses to exist there.
Use the group trace \(\mathrm t\) summed over the matrix diagonal, and set
\[
  \Delta_+(P)=\exp\int_{(0,\infty)}\log v\,d\mu_{|P|}(v),
       \qquad
  \Delta(P)=\exp\big(\mathrm t\log |P|\big)
\]
where the second expression includes zero and is used for square matrices.
The measure \(\mu_{|P|}\) uses the input trace.

1. The domain, the rank, \(\Delta_+(P)\), and for square \(P\) also \(\Delta(P)\), are semialgebraic over the rationals, using graphs for functions.
   Quantifier-free descriptions can be computed from the expression.
   On this domain \(0<\Delta_+(P)<\infty\), and \(\Delta(P)>0\) exactly for full square rank.
   In particular the determinant values for algebraic coefficients are real algebraic numbers and admit exact comparisons.
2. In the same sense the functions
   \[
         (P,s)\longmapsto
          \Delta(P^*P+s I),\qquad
         (P,s)\longmapsto
          \mathrm t\big(s(P^*P+s I)^{-1}\big) \qquad(s>0)               \tag{1}
   \]
   are effectively semialgebraic.
   Here \(P\) in the arguments stands for all its scalar parameters.

The finite procedure makes no efficiency assertion.
It permits arbitrary relations among the parameters by substitution or restriction to a semialgebraic subset, with any additional constants then included in the field of definition.

## Argument

### Selection in the upper half-plane

Take a bounded selfadjoint \(m\)-square matrix
\[
                 A=A_e+\sum_b A_b b,\qquad A_{\bar b}=A_b^* ,
\]
where \(b\) ranges over the signed letters and \(\bar b=b^{-1}\).
Let \(z\) have imaginary part \(y>0\).
Put \(X=zI-A_e\) and define
\[
      H_a^{-1}=D_a=X-\sum_{b\ne a} A_b^* H_{\bar b} A_b ,
         \qquad D=X-\sum_b A_b^* H_{\bar b} A_b.                       \tag{2}
\]
There is a unique solution with every \(Q_a=-\operatorname{Im}H_a>0\), using \(\operatorname{Im}B=(B-B^*)/(2i)\).

For existence take \(H_a\) to be the root block of the resolvent of the compression of \(A\) to the root component of the tree with the edge to \(a\) removed.
Taking the imaginary part of this resolvent gives strict negativity by the resolvent identity.
Schur complementation at the root, translating the subtrees by right multiplication, gives (2).
It also gives \(D^{-1}\) as the root block for the full tree.
All these blocks are holomorphic, and \(D,D_a\) have imaginary parts at least \(y I\).

For uniqueness take two such solutions, marking the second by tildes.
For each one
\[
   Q_a=H_a\left(yI+\sum_{b\ne a} A_b^*Q_{\bar b} A_b\right)H_a^*
      =H_a^*\left(yI+\sum_{b\ne a} A_b^*Q_{\bar b} A_b\right)H_a .
\]
Thus the row with blocks \(Q_a^{-1/2} H_a A_b^* Q_{\bar b}^{1/2}\), \(b\ne a\), has norm strictly below one.
The column with blocks \(\widetilde Q_{\bar b}^{1/2} A_b\widetilde H_a\widetilde Q_a^{-1/2}\) also has norm strictly below one.
Put \(E_a=Q_a^{-1/2}(H_a-\widetilde H_a)\widetilde Q_a^{-1/2}\).
Subtracting inverses in (2) shows \(E_a\) is the product of this row, the diagonal of the \(E_{\bar b}\) for \(b\ne a\), and this column.
Taking the maximum norm over the finite list proves equality of solutions.
For \(d=0\) the list is empty and \(D=X\).

### An actual determinant

Write
\[
             K_b=\begin{pmatrix}D_b&-A_b^*\\-A_b&D_{\bar b}\end{pmatrix}.
\]
It is invertible by (2) and the edge Schur complement.
In the upper half-plane
\[
       \exp\left(\int_{\mathbb R}\log(z-v)\,d\mu_A(v)\right)
                   = \frac{\prod_{b>0}\det K_b}{(\det D)^{2d-1}},           \tag{3}
\]
using arguments in \((0,\pi)\) and one chosen positive letter per inverse pair.
For large \(|z|\) the left side is \(z^m\chi_A(1/z)\).
The series of [C1743 (1)](Yin_C_A1743_v1.md#statement) for the return blocks converge there by the geometric series for each compressed resolvent.
Its \(D\) and \(K_b\) at \(1/z\) are the blocks here divided by \(z\), giving the factor \(z^m\).
Holomorphic continuation on the upper half-plane proves (3).
Taking the absolute value gives \(\Delta(zI-A)\).

We use [real quantifier elimination with rational coefficients](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients).
Complex arithmetic in real coordinates, inversion on its domain, definiteness by principal minors, and absolute value are all specified by polynomial conditions.
Thus (2) with the sign condition and (3) give \(\Delta(zI-A)\) by a first-order formula over the rationals, jointly in all coefficients and in \(z\).
The same applies to a finite one-sided limit of any such function, using its quantified limit definition.

Take an arbitrary square affine matrix \(B\) supported on the identity and signed letters.
For
\[
                         A=\begin{pmatrix}0&B\\B^*&0\end{pmatrix}
\]
we have \(\Delta(i y I-A)=\Delta(B^*B+y^2 I)\) by squaring the absolute value and using the identical spectral measures of \(B^*B\) and \(BB^*\).
The limit as \(y\downarrow0\) is \(\Delta(B)^2\) by monotone convergence after subtracting the integrand from a common upper bound for \(y\le1\).
This gives \(\Delta(B)\), including when it vanishes.

### Polynomial and rational borders

Use the [logarithmic ring and determinant multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), with summed traces.
For a block shear in this ring the determinant is one, since conjugation by a diagonal sign takes it to its inverse.
When \(W\) and \(W^{-1}\) are in the ring, Schur elimination therefore gives
\[
             \Delta\begin{pmatrix}W&V\\U&B\end{pmatrix}
                =\Delta(W)\Delta(B-UW^{-1}V)                            \tag{4}
\]
for other blocks in the ring.

Every square group polynomial \(P\) has an affine border with unit triangular pivot and Schur complement \(P\).
For a term \(c b_1\cdots b_j\) in position \((i,h)\), \(j\ge2\), use a unit upper triangular block of size \(j-1\) with superdiagonal \(-b_2,\ldots,-b_{j-1}\).
Use \(-c b_1\) on its first coordinate in row \(i\) of \(U\) and \(b_j\) on its last coordinate in column \(h\) of \(V\).
Take the direct sum of these blocks and put the terms of length at most one in \(B\).
Then (4) computes \(\Delta(P)\) by the affine case, as a unit triangular pivot is a product of shears.
For a square group polynomial, injectivity in the regular representation is equivalent to affiliated invertibility by polar decomposition and finiteness.
In this case [C1740](Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) gives finite negative logarithm, so \(\Delta(P)>0\) and the inverse belongs to the logarithmic ring.
A nonzero kernel forces \(\Delta(P)=0\).

Now use the [polynomial borders of C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions).
On the domain of its constituent inversions each rational expression has a representation \(B-UW^{-1}V\) with polynomial blocks and an affiliated invertible polynomial pivot.
This construction works for a rectangular output by solving the auxiliary linear equations for each input.
Use separate auxiliary systems for sums and block assembly, substitution of outputs into inputs for products, and the adjoint border for adjoints.
A new inversion requires exactly that the previous square output be invertible.
By Schur elimination this is equivalent to affiliated invertibility of its polynomial border on the previous domain.
It is tested by positivity of the full determinant of the border, and the inverse output is its corresponding inverse block.
All operations preserve a uniform finite description with the scalar coefficients as variables.

The domain is thus effectively semialgebraic, every expression is in the logarithmic ring and (4) computes the full determinant for every square output.
Every affiliated invertible square output has inverse in that ring by the same construction, proving the positivity criterion.

### Rank and the omitted-zero determinant

By the [free division closure of C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions) the entries lie in a division ring and the regular rank is the rank there.
Indeed elimination over the division ring is also invertible row and column reduction over the affiliated ring and preserves the trace dimension.
Thus the rank is the largest size of a square submatrix of positive full determinant, allowing size zero.
This computes it by a finite test.

Put \(Z(s)=\Delta(P^*P+s I)\) for \(s>0\).
The full determinant calculation applies and \(Z(s)>0\).
Under the logarithmic integral the derivative at a fixed positive \(s\) is locally bounded by \(2/s\).
Hence
\[
             s Z'(s)/Z(s)=\mathrm t\big(s(P^*P+s I)^{-1}\big).
\]
Difference quotients give a first-order formula for this derivative, proving (1).

Let \(n\) be the input size and \(r\) the rank.
The positive singular mass near zero has integrable logarithm.
Here is a proof by the range projection.
For \(H=P^*P\), choose a division-ring basis for the kernel, with columns \(V\).
The orthogonal kernel projection is
\[
                  E=V(V^*V)^{-1}V^*,
\]
taking \(E=0\) for the empty basis.
Indeed the column map has a left inverse, so \(V^*V\) has zero kernel by polar decomposition and is invertible over the division ring by full rank.
The displayed matrix is a selfadjoint idempotent killed by \(H\), of the full kernel dimension.
Then \(H+E\) is invertible and its inverse is in the logarithmic ring.
This proves the assertion and gives
\[
          \Delta_+(P)^2=\Delta(H+E)
                    =\lim_{s\downarrow0}s^{-(n-r)}Z(s) .               \tag{5}
\]
Indeed the kernel contributes exactly \(s^{n-r}\), and on the positive spectrum the logarithms decrease to an integrable limit, dominated above for \(s\le1\) by \(\log(1+H)\) in the spectral calculus.
Formula (5) covers \(P=0\) and computes \(\Delta_+\) separately on each of the finitely many rank sets.

Finally a singleton in one real coordinate given by rational polynomial sign tests consists of a real algebraic number, since otherwise the signs of all nonzero polynomials in the tests would be locally constant.
Algebraic scalar inputs can themselves be given by rational polynomials and isolating intervals in the real coordinates.
Elimination therefore allows exact comparisons of the resulting determinants.

## Current assessment

[Selected decision](#decision-reviewed-exact-determinants)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T18:59 |
| status | open |
| reason | The physical branch, semialgebraic formulas and unbounded inversions await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Effective semialgebraic descriptions for arbitrary complex matrix expressions, full and omitted-zero determinants, ranks and the two positive-scale tests. |
| argument | [Argument](#argument) | Unique upper half-plane branch, quotient (3), polynomial borders, logarithmic ring, kernel projection and parameter elimination. |
| dependency | [C1743](Yin_C_A1743_v1.md#decision-initial) | Identity (1) at infinity used for (3). |
| dependency | [C1740](Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Positive determinant for a full polynomial matrix. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free division closure, ranks and the construction of polynomial borders. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity for its matrices. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Theorem 1.9, rational coefficient remark and Theorem 2.6. |

### Decision reviewed-exact-determinants

| Field | Value |
| --- | --- |
| date | 2026-12-24T19:02 |
| status | proved |
| reason | I accept the proof after R1704 verified the branch, borders and limit formulas and R1703 confirmed C1743. The tests apply pointwise to arbitrary related inputs. Semialgebraicity in new variables uses semialgebraic substitution. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Effective semialgebraic descriptions for arbitrary complex matrix expressions, full and omitted-zero determinants, ranks and the two positive-scale tests. |
| argument | [Argument](#argument) | Unique upper half-plane branch, quotient (3), polynomial borders, logarithmic ring, kernel projection and parameter elimination. |
| dependency | [C1743](Yin_C_A1743_v1.md#decision-reviewed-edge-quotient) | Identity (1) at infinity used for (3). |
| dependency | [C1740](Yin_C_A1740_v1.md#decision-reviewed-sharp-exponents) | Positive determinant for a full polynomial matrix. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Free division closure, ranks and the construction of polynomial borders. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity for its matrices. |
| dependency | [Cos00](../audits/literature/Cos00/readme.md#elimination-with-rational-coefficients) | Theorem 1.9, rational coefficient remark and Theorem 2.6. |
| review | [R1704](../audits/reviews/Yin_R_A1704_v1.md#finding) | Independent inspection of both conclusions, including singular matrices, unbounded inversions and the scope of effectivity. |
