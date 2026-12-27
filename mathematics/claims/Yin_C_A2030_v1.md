---
author: Yin
---

# Which scalar rows have finite logarithm on a graph of dilated monomials?

For two rows of consecutive powers a single finite test forces a logarithmic resolvent along the rows.
On a rectangle of height one, two axis tests suffice and give the full answer.
This leaves the diagonal directions entirely untested.
In particular two ordinary fractions commuting up to a dilation would give a single rectangular integral matrix in every width at least four whose completion by **any** nonzero scalar row has infinite negative logarithm.

I obtained the result for Yin on 27 December 2026 UTC along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
The existence of the initial fractions is still open.
The argument also gives a necessary condition on the support of a finite test for an arbitrary finite set of exponents.

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal tracial state, \(U=L^0(M)\) and
\[
  \mathcal L=\{x\in U:\tau\log^+|x|<\infty\},\qquad \ell(x)=\tau\log|x|.
\]
Use the full logarithm on \(\mathcal L\), including any kernel with infinite negative cost.
For matrices use the summed trace for logarithms and Brown measures.
Take
\[
        P,Q\in U^\times,\qquad P Q=q^{-1} QP,\qquad q>1 .
\]
For \(v=(j,a)\) in a nonempty finite set \(V\subset\mathbb Z^2\), write \(W_v=Q^aP^j\).
Call \(b\in\mathbb C^V\setminus\{0\}\) admissible if
\[
    F_b=\sum_{v\in V} b_v W_v,\qquad
                   T_v=F_b^{-1}W_v\in\mathcal L\quad(v\in V).        \tag{1}
\]
The condition includes the unoccupied positions of \(b\).
All nonzero scalar rows give \(F_b\in U^\times\) by [C1972](Yin_C_A1972_v1.md#the-common-division-ring).
For the opposite order \(W_v F_b^{-1}\) we speak of right normalization.

### A point common to the convex hulls

If an admissible \(b\) exists, there is a fixed \(\xi\in\mathbb R^2\) such that, for all \(n\ge1\), \(D_v\in M_n(\mathbb C)\), \(z=(z_1,z_2)\in(\mathbb C^\times)^2\),
\[
 \boxed{\quad
   \ell\left(\sum_v z^v D_v\otimes T_v\right)
     =\ell\left(\sum_v D_v\otimes T_v\right)
                  + n\sum_{i=1}^2\xi_i\log|z_i| .
 \quad}                                                               \tag{2}
\]
Here \(z^v=z_1^j z_2^a\) and a value \(-\infty\) persists.
The same rows are admissible on either side, with the same \(\xi\) in (2).
It belongs to the convex hull of the occupied exponents of every pencil of finite logarithm in (2).
For an integral linear functional \(h\) minimized at \(\xi\) on this hull, retaining just the terms with \(h(v)=h(\xi)\) preserves the finite logarithm at \(z=(1,1)\).
In particular if \(\xi\) is a vertex of the whole hull then the monomial there alone is admissible.

### Two rows

Now take
\[
     V=\{(j,a): a=0,1,\quad 0\le j\le m_a\},\qquad m_0,m_1\ge1 ,
\]
using integer coordinates.
Write \(C\) for the four endpoints \((0,a),(m_a,a)\).
If an admissible \(b\) exists, then
\[
                        (1+P)^{-1}\in\mathcal L.                     \tag{3}
\]
There are weights \(p_v\ge0\), \(v\in C\), summing to one, with \(b_v\ne0\) whenever \(p_v>0\).
For every square matrix of noncommutative polynomials without adjoints,
\[
       \boxed{\quad
         \ell(D(T))=\sum_{v\in C,\ p_v>0}
                       p_v\log|\det D(e_v/b_v)| .
       \quad}                                                          \tag{4}
\]
Here \(e_v\) is the corresponding coordinate vector.
The Brown measure is the weighted sum of the eigenvalue counting measures in (4), with multiplicities.
Both formulas hold also for right normalization.
A nonzero \(t\) is admissible precisely when \(t_v\ne0\) at each positive weight.
The weights do not depend on the choice of admissible row and \(\xi=\sum p_v v\).

For \(m_0=m_1=m\), existence of an admissible row is equivalent to
\[
                 (1+P)^{-1},\ (1+Q)^{-1}\in\mathcal L.                \tag{5}
\]
The weights are the dimensions of the four simultaneous ranges in [C1988](Yin_C_A1988_v1.md#simultaneous-directions) for \(P,Q\).
Use \(j=0\) for the sign selecting \(P\), \(j=m\) for \(P^{-1}\), \(a=0\) for \(Q\), and \(a=1\) for \(Q^{-1}\).

### The graph and ordinary fractions

For these two rows write \(W\) for the column of the \(W_v\), let \(E\) be the orthogonal projection onto its image on affiliated columns, and write \(B_t=tEt^*\) for a nonzero constant row.
Every \(B_t\) is injective.
If there is no admissible row then \(\ell(B_t)=-\infty\) for all these \(t\).
Otherwise
\[
      \ell(B_t)=\ell(B_{\mathbf1})
             +2\sum_{v\in C,\ p_v>0}p_v\log|t_v|,\qquad
                         \ell(B_{\mathbf1})>-\infty .                \tag{6}
\]
Here \(\mathbf1\) is the row with every coefficient one.
For the [six-step lift](Yin_C_A1990_v1.md#the-six-summands), \(P=Y_2,\ Q=Y_0\), in the equal-length case it suffices to test (3).
Under (3) the weights at \((0,0),(m,1)\) are \(1/6\) each and those at \((m,0),(0,1)\) are \(1/3\) each.

Suppose \(P_0,Q_0\) satisfying the displayed commutation relation exist as ordinary left fractions of injective integral elements over a torsion-free group \(G\).
For every \(k\ge4\) there is an integral \((k-1)\)-by-\(k\) matrix \(L\) over \(G\times G\) of full row rank, with just two nonzero entries per row from a fixed finite set independent of \(k\), for which
\[
  K_t=\begin{pmatrix}L\\t\end{pmatrix}
  \quad\text{is injective and}\quad
          \mathcal P_{G\times G}(K_t)=-\infty
                    \qquad(0\ne t\in\mathbb C^{1\times k}).         \tag{7}
\]
The last row may in particular be integral.
There is no assumption on a fraction for \(P_0 Q_0\).

## Argument

### One variable at a time

We use [the logarithmic ring and its units](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), [Brown potentials and invariant corners](../audits/literature/HS07/Yin_U002.md#hs07-u002), and [C1504](Yin_C_A1504_v1.md#statement) for similarity by an affiliated unit when both endpoints already belong to the logarithmic ring.
For a nonzero corner use normalized trace before restoring its weight.
All scalar dilations below can be inverted when their factor is less than one.

Fix an integral functional \(h(j,a)=u j+v' a\).
Conjugation by \(S=Q^uP^{-v'}\) multiplies \(W_v\) by \(q^{h(v)}\).
Let \(F(z)=\sum z^{h(v)} b_v W_v\) for a single complex variable \(z\ne0\).
Let \(r,r+d\) be the extreme occupied heights of \(b\) and set
\[
           F(z)=z^r\sum_{i=0}^d z^i A_i,\qquad
           U_i=F_b^{-1} A_i\in\mathcal L,\qquad \sum_i U_i=1 .
\]
Both \(A_0,A_d\) are affiliated units by C1972.
We claim that \(F_b^{-1}F(z)\) is a unit of \(\mathcal L\) with
\[
                 \ell(F_b^{-1}F(z))=\alpha_h\log|z|,\qquad
                              r\le\alpha_h\le r+d.                  \tag{8}
\]
For \(d=0\) this is immediate.
Otherwise let \(X\) be the \(d\)-square matrix with first row
\((-A_0^{-1}A_1,\ldots,-A_0^{-1}A_d)\), identities just below the diagonal and zeros elsewhere.
The last coefficient in that row is an affiliated unit, so \(X\) is invertible by solving from the lower rows up.
Conjugation by the diagonal matrix with entries \(q^l S\), \(0\le l<d\), sends \(X\) to \(q X\).
Indeed the \(i\)-th first-row term gains \(q^i/q^{i-1}\), and every subdiagonal identity gains \(q\).

The matrix
\[
      L(z)=\operatorname{diag}(U_0,1,\ldots,1)(I-zX)
\]
belongs to the matrix logarithmic ring.
Its first row is \((U_0+zU_1,z U_2,\ldots,z U_d)\).
Its lower rows identify successive coordinates with \(z\) times their predecessors when their outputs are zero.
The Schur complement of the lower triangular identity-diagonal block is \(\sum z^i U_i\).
The triangular eliminations are over \(\mathcal L\) with logarithm zero, including the empty elimination for \(d=1\).
Thus \(L(1)\) is a logarithmic-ring unit of logarithm zero and
\[
              (I-X)^{-1}=L(1)^{-1}\operatorname{diag}(U_0,1,\ldots,1)
\]
belongs to that ring.
Apply [C1988 (1)](Yin_C_A1988_v1.md#the-dichotomy) to \(L(1)^{-1}L(z)=(I-X)^{-1}(I-zX)\).
Its logarithm is \(d(1-p)\log|z|\) for the corresponding \(p\in[0,1]\), restoring the summed trace.
This proves (8) with \(\alpha_h=r+d(1-p)\).

For \(Y(z)=\sum_v z^{h(v)}D_v\otimes T_v\), conjugating by \(I_n\otimes S\) gives
\[
             (I_n\otimes F(q)^{-1}F_b)\,Y(qz).
\]
Both endpoints belong to the logarithmic ring by (8).
Similarity and multiplicativity give
\[
                     \ell(Y(qz))=\ell(Y(z))+n\alpha_h\log q .        \tag{9}
\]
If all values are \(-\infty\), no further argument is needed.
Otherwise the potential \(z\mapsto\ell(Y(z))\) is subharmonic on the punctured plane.
Here are details that also cover singular extreme coefficients.

Multiply by a scalar monomial to make \(Y\) polynomial and center it at a point \(z_0\ne0\) of finite logarithm.
After multiplication on the left by the inverse of its value there, the polynomial in \(t=z-z_0\) has constant term \(I\) and coefficients over \(\mathcal L\).
For positive degree the same block companion elimination as above, now with constant block \(I\), gives its logarithm as \(\ell(I-tD)\) for a fixed matrix \(D\) over \(\mathcal L\).
Invertibility of the leading coefficient is unnecessary here.
This is \(\int\log|1-t\lambda|\,d\mu_D(\lambda)\), also at \(t=0\).
It is subharmonic, since on compact disks the integrands have an integrable common upper bound by the finite positive logarithmic moment, giving upper semicontinuity by reverse Fatou and the submean inequality by integration.
The constant case is immediate.
Removing the scalar monomial changes this conclusion only at zero, where in the polynomial case the same proof already gives subharmonicity without a monomial.

By (9) the function \(\ell(Y(z))-n\alpha_h\log|z|\) is invariant under \(z\mapsto qz\).
It attains its global maximum on the compact annulus \(1\le |z|\le q\), so is constant by the subharmonic maximum principle.
Applying this fact successively to the two coordinate directions gives (2) with the two coordinate slopes as \(\xi\).
Evaluating the row \(b\) along \(z\mapsto(z^u,z^{v'})\) then gives \(\alpha_h=h(\xi)\).
If \(b'\) also satisfies (1), \(F_b^{-1}F_{b'}\) and its inverse are logarithmically controlled by the two lists.
Applying (2) to \(b'\) and subtracting the finite logarithm of this change shows independence of the slopes.

For the other normalization,
\[
                     W_v F_b^{-1}=(W_v F_b W_v^{-1})^{-1}W_v .
\]
The changed denominator is a torus translate, so (8) and (1) give membership in \(\mathcal L\).
Conversely one may take adjoints, interchanging the sides and reversing the scalar commutation, with monomials changed only by nonzero scalar factors after choosing the adjoint letters.
The same proof works with \(q^{-1}\) in place of \(q\), using the inverse dilation and the same compact annulus in (9).
The two tuples are simultaneously similar by \(F_b\), so all polynomial matrices in them have the same Brown measures and logarithms by C1504.

Suppose \(\ell(Y(1))\) is finite and \(r'\) is the smallest height used by the nonzero \(D_v\).
The polynomial \(z^{-r'}Y(z)\) has subharmonic logarithm on the plane by the argument above.
Off zero it is
\[
                  \ell(Y(1))+n(h(\xi)-r')\log|z|.
\]
Local upper boundedness implies \(h(\xi)\ge r'\).
Applying this to all integral functionals puts \(\xi\) in the required convex hull, since strict separation would persist under rational approximation and clearing denominators.
At equality upper semicontinuity and the submean inequality give the same finite value at zero.
This is exactly retention of the minimizing terms.
A vertex can be exposed by an integral functional, so applying this to \(b\) proves the last assertion on vertices.

### Reduction to one end of one row

Suppose now that (1) holds for the two rows in the statement.
Write
\[
           A_a=Q^a f_a(P),\qquad f_a(x)=\sum_{j=0}^{m_a} b_{(j,a)}x^j,
                   \qquad F_b=A_0+A_1 .
\]
When both rows are occupied, \(X=A_0^{-1}A_1\) is scaled by \(q^{-1}\) under conjugation by \(P\).
The inverse \((1+X)^{-1}=F_b^{-1}A_0\) belongs to \(\mathcal L\).
Use the idempotent and its complement in C1988 for \(X\).
Both commute with \(P\) and \(X\), hence with \(Q=f_0(P)X f_1(P)^{-1}\).
On the first image \(X\) is logarithmically controlled and on the second \(X^{-1}\) is.
Label these images by \(a=0,1\) respectively.
With just one occupied row use the whole module for that \(a\).
Omit zero images here and below.

On the image for \(a\), \(A_a^{-1}F_b\) belongs to the corner logarithmic ring, being the identity or the identity plus the controlled ratio.
Restrictions mean compression to the orthogonal range projection of an idempotent.
They preserve sums and products for operators preserving its range and take commuting units to units because the inverses preserve that range too.
Multiplying the restricted \(T_v\) by this change gives
\[
          A_a^{-1}W_v\ \text{in the corner logarithmic ring for all }v,
          \qquad f_a(P)^{-1}P^j\quad(0\le j\le m_a)
                     \ \text{among them}.                            \tag{10}
\]
If \(f_a\) has a nonzero root \(\lambda\), divide it by \(1-x/\lambda\).
The polynomial quotient has degree at most \(m_a-1\).
Thus the linear span of the last list in (10) contains \((1-P/\lambda)^{-1}\).
If \(f_a\) is a monomial, \(m_a\ge1\) gives \(P\) or \(P^{-1}\) in that list up to a scalar.
The controlled letter then has Brown probability \(\delta_0\) since conjugation by \(Q\) scales it and both endpoints are logarithmically controlled.
Indeed a finite measure invariant under a nontrivial positive dilation has zero mass off zero by disjoint dilations of an annulus.
The Brown formula and the unit criterion give the resolvent of that letter at every nonzero parameter, hence also the resolvent of its inverse by subtraction from the identity and a scalar change of parameter.

Consequently C1988 in this corner gives two further images selecting respectively \(R=P\) or \(R=P^{-1}\) with \(R\) logarithmically controlled and having Brown probability \(\delta_0\).
The two idempotents in this corner commute with the restrictions of both letters.
To view them on the original module extend by zero on the algebraic complementary row image.
This is composition with the row idempotent followed by the corner map, so both extended idempotents commute with the original letters too.
They sum to the row idempotent and have zero product in both orders.

Let \(j_*=0\) for \(R=P\), \(j_*=m_a\) for \(R=P^{-1}\), and \(v_*=(j_*,a)\).
In this smaller corner,
\[
           W_{v_*}^{-1}A_a=P^{-j_*} f_a(P)
\]
is a polynomial in \(R\) with constant \(b_{v_*}\).
Its inverse belongs to the corner logarithmic ring by (10).
Its logarithm must therefore be finite, whereas a zero constant would give logarithm \(-\infty\) by the Brown formula for \(R\), factoring the polynomial into linear factors.
This proves \(b_{v_*}\ne0\).
The same identity and (10) give \(W_{v_*}^{-1}W_v\) in the corner logarithmic ring for every \(v\).

Let \(v'\) denote the endpoint on the other row at the same end, left or right, and put \(H=W_{v_*}^{-1}W_{v'}\).
Every ratio just found is \(R^j\) or \(H R^j\) for a nonnegative distance \(j\) from its own selected end.
The two letters \(R,H\) are units of the affiliated corner, with independent exponent vectors of determinant \(1\) or \(-1\).
An integral linear functional taking value one on both vectors gives a monomial conjugating both by \(q\), as in (8).
Use its inverse for a contraction and apply [C2026 (5)](Yin_C_A2026_v1.md#several-directions-decreasing-under-one-conjugation).
All rational expressions in these two letters for which each matrix to be inverted is invertible at zero have their logarithms given by evaluation at zero.
Here the denominator \(W_{v_*}^{-1} F_b\) has constant term \(b_{v_*}\ne0\).
Thus \(T_v\) on this range evaluates to \(1/b_{v_*}\) for \(v=v_*\) and zero otherwise.

The dimensions \(p_{v_*}\) of the four images, allowing zero, sum to one by the direct decomposition.
The direct sum of the restrictions and the original polynomial matrix both belong to the respective logarithmic rings.
The addition of columns intertwines them by an affiliated isomorphism, with inverse from the idempotents.
The rectangular comparison in C1504 as in [C2026](Yin_C_A2026_v1.md#the-simultaneous-ranges-and-the-sum) therefore gives (4).
Applying it to scalar shifts gives the Brown assertion.
Right normalization already follows by the simultaneous similarity proved after (9).
Applying (4) to \(\sum t_v T_v\) gives admissibility exactly at the stated positions since its inverse, when logarithmically controlled, changes the denominator.
Conversely when \(t\) is admissible that inverse is \(F_t^{-1}F_b\in\mathcal L\).
Comparing finite logarithms after varying any one coefficient on a full row of coefficients gives uniqueness of the weights across admissible choices.
Comparing with (2) gives their claimed mean.

### Global resolvents and the rectangle

The range argument alone would not ensure global membership of the resolvent in \(\mathcal L\).
Use on the whole module
\[
    Z=\sum_{a=0}^1\sum_{j=0}^{m_a-1}T_{(j,a)},\qquad
    Z(1+P)=\sum_{a=0}^1\sum_{j=0}^{m_a-1}
                           (T_{(j,a)}+T_{(j+1,a)}).
\]
The right side is logarithmically controlled and evaluates to \(1/b_{v_*}\) at every occupied range in (4), since each end occurs once.
It therefore has a logarithmically controlled inverse.
Multiplying that inverse by \(Z\) gives (3).
In the rectangle put \(Z'=\sum_{j=0}^m T_{(j,0)}\).
Then \(Z'(1+Q)=\sum_{j=0}^m(T_{(j,0)}+q^{-j}T_{(j,1)})\), since \(P^j Q=q^{-j}QP^j\).
Again all four evaluations are nonzero where required.
This gives the other resolvent in (5).

For sufficiency in (5) take the particular sum
\[
                         F=(1+Q)(1+P)^m .
\]
For \(a=0,1\),
\[
 F^{-1}Q^a P^j=(1+P)^{-m}P^j\, (1+q^jQ)^{-1} q^{aj}Q^a .
\]
The first factor \((1+P)^{-m}P^j\) is a product of \(m-j\) resolvents and \(j\) copies of the identity minus the resolvent.
The rest belongs to \(\mathcal L\) by C1988.
This proves admissibility.
On the four simultaneous ranges selected by (5), use the corresponding signs of \(P,Q\).
After taking out the selected corner monomial, every other ratio uses the two selected letters to nonnegative powers up to a nonzero scalar.
The same grading and recombination as in (4) give exactly the claimed assignment of weights.

### The graph and the completion

Put \(C_0=(W^*W)^{-1/2}\).
Since the column begins with the identity this is bounded, and \(V_0=W C_0\) is a bounded isometry onto the graph.
Write \(H_t=tV_0=F_t C_0\).
It is a bounded affiliated unit for every nonzero \(t\), and \(B_t=H_t H_t^*\).
The column with entries \(W_v F_t^{-1}\) equals \(V_0 H_t^{-1}\).
Multiplying by \(V_0^*\) gives the converse recovery of \(H_t^{-1}\).
Thus \(\ell(B_t)=2\ell(H_t)\) is finite exactly for right admissibility, as in [C2026](Yin_C_A2026_v1.md#the-projection-calculation).
In that case \(\mathbf1\) is admissible by (4).
Apply (4) with base \(\mathbf1\) to \(H_t H_{\mathbf1}^{-1}=F_t F_{\mathbf1}^{-1}\), which gives (6) even at the rows with infinite negative logarithm.

In the six-step lift rotation relates the two tests in (5).
With both tests, [C1990 (2)](Yin_C_A1990_v1.md#the-six-summands) gives six ranges indexed by the consecutive triples of signs modulo six.
An index \(i\) selects \(Y_i,Y_{i+1},Y_{i+2}\), with \(Y_2=P,\ Y_0=Q,\ Y_5=P^{-1},\ Y_3=Q^{-1}\).
Only \(i=0\) selects both \(P,Q\) and only \(i=3\) selects both inverses.
Each other combination has two indices.
The common dimension \(1/6\) gives the stated weights.

Finally let \(P_0=A^{-1}B,\ Q_0=C_1^{-1}D_1\) as in (7).
On the product group take
\[
  P=P_0\otimes P_0^{-1}=a^{-1}b,\qquad
       a=A\otimes B,\quad b=B\otimes A,\qquad
  Q=Q_0\otimes1=c^{-1}d,\qquad c=C_1\otimes1,\quad d=D_1\otimes1 .
\]
They retain the same commutation relation.
Since \(Q_0\) dilates \(P_0\) by \(q\), [C2003 (2)](Yin_C_A2003_v1.md#statement) rules out (3).
Choose \(m_0\ge m_1\ge1\) with \(m_0+m_1=k-2\).
Use the \(k-1\) rows
\[
        b x_{j-1,0}-a x_{j,0}\quad(1\le j\le m_0),\qquad
        d x_{j,0}-c x_{j,1}\quad(0\le j\le m_1).
\]
Their simultaneous kernel on affiliated columns is exactly the image of \(W\), by solving first along the bottom row and then vertically with the indicated inverses.
Thus their matrix \(L\) has nullity one and full row rank, and \(K_t\) is injective by injectivity of \(H_t\).
For \(s>0\), \(V_0\) carries the spectral space of \(|H_t|\) up to \(s\) isometrically into a space disjoint from the spectral space of \(|K_t|\) strictly above \(s\), since \(K_t V_0\) is \(H_t\) in the last position and zero elsewhere.
Projection onto the complementary low space is injective there, giving
\[
              \mathrm t\,\mathbf1_{[0,s]}(|K_t|)
                      \ge \tau\,\mathbf1_{[0,s]}(|H_t|)
\]
by polar decomposition with the summed matrix trace \(\mathrm t\).
Now integrate against \(ds/s\) from zero to one, as in the final comparison in C2026.
The right side has infinite integral and all these matrices are bounded and injective.
This proves (7) for the omitted-zero convention as well.

## Current assessment

[Selected decision](#decision-reviewed-two-rows)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:40 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Torus scaling for every normalized matrix pencil, the geometric restriction, exact formulas on two rows, the two axis tests, and the graph application. |
| argument | [Argument](#argument) | Companion and Brown potentials, extraction on a row, global resolvents, reconstruction and recombination, and the period-six weights. |
| dependency | [C1972](Yin_C_A1972_v1.md#decision-reviewed-free-group-fractions) | Every nonzero Laurent sum for a pair commuting up to nontrivial positive dilation is an affiliated unit. |
| dependency | [C1988](Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Logarithmic resolvents, scaling formula with invariant idempotents, dependence on signs and compatibility with other dilations. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Brown measure under affiliated similarities and the comparison of restrictions with the original operator for summed traces. |
| dependency | [C2026](Yin_C_A2026_v1.md#decision-reviewed-pairs-and-graphs) | Positive grading for rational matrix formulas, right normalization by conjugation and the graph projection test. |
| dependency | [C1990](Yin_C_A1990_v1.md#decision-reviewed-six-summands) | The six directions in the lift and the six ranges of dimension one sixth. |
| dependency | [C2003](Yin_C_A2003_v1.md#decision-reviewed-independent-resolvents) | Failure of the resolvent alternative in the independent construction. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic rings, unit criterion and multiplicativity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potentials and invariant corner decompositions. |

### Decision reviewed-two-rows

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:46 |
| status | proved |
| reason | I accept (1)–(10) and the graph and matrix applications after independent review. The torsion-free construction (7) remains conditional on two integral fractions and does not establish their existence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Torus scaling for every normalized matrix pencil, the geometric restriction, exact formulas on two rows, the two axis tests, and the graph application. |
| argument | [Argument](#argument) | Companion and Brown potentials, extraction on a row, global resolvents, reconstruction and recombination, and the period-six weights. |
| dependency | [C1972](Yin_C_A1972_v1.md#decision-reviewed-free-group-fractions) | Every nonzero Laurent sum for a pair commuting up to nontrivial positive dilation is an affiliated unit. |
| dependency | [C1988](Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Logarithmic resolvents, scaling formula with invariant idempotents, dependence on signs and compatibility with other dilations. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Brown measure under affiliated similarities and the comparison of restrictions with the original operator for summed traces. |
| dependency | [C2026](Yin_C_A2026_v1.md#decision-reviewed-pairs-and-graphs) | Positive grading for rational matrix formulas, right normalization by conjugation and the graph projection test. |
| dependency | [C1990](Yin_C_A1990_v1.md#decision-reviewed-six-summands) | The six directions in the lift and the six ranges of dimension one sixth. |
| dependency | [C2003](Yin_C_A2003_v1.md#decision-reviewed-independent-resolvents) | Failure of the resolvent alternative in the independent construction. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic rings, unit criterion and multiplicativity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potentials and invariant corner decompositions. |
| review | [R1997](../audits/reviews/Yin_R_A1997_v1.md#finding) | Independent check of the torus identity, face restriction, range decomposition, two global tests, graph and integral construction. |
