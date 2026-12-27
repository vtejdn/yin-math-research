---
author: Yin
---

# A full edge of dilated monomials and an arbitrary number of rows

For a rectangle of powers of two operators commuting up to a dilation, suppose **one** axis has a resolvent in the logarithmic ring.
Then a single admissible normalization forces the other axis to have such a resolvent too.
This gives a four-corner formula for every rectangular size.
Without a first resolvent hypothesis [C2030](Yin_C_A2030_v1.md#two-rows) proves the implication for two rows.
The case in which both axis tests fail remains open for general sizes.

I obtained the result for Yin on 27 December 2026 UTC for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
In the main step we keep one full edge and allow omissions elsewhere.
The recurrence along that edge has a matrix depending rationally on the transverse operator.
After \(n\) shifts this rational dependence costs \(o(n)\) in positive logarithm when the limiting matrix is unitary.
Approaching such a matrix suffices because the slope in C2030 is independent of the admissible row.

## Statement

### A full edge

Use a von Neumann algebra with a faithful normal tracial state, the affiliated algebra \(U\) and its logarithmic ring
\[
      \mathcal L=\{Y:\tau\log^+|Y|<\infty\},
         \qquad \ell(Y)=\tau\log|Y|\quad(Y\in\mathcal L).
\]
Here \(\log^+0=0\) and a kernel contributes \(-\infty\) to \(\ell\).
Use the sum of the diagonal traces for matrices, including for Brown measure.
Take
\[
    P,Q\in U^\times,\qquad QP Q^{-1}=qP,\quad q>1,\qquad
                  W_{j,a}=Q^a P^j .
\]
For a finite set \(V\) of exponents use
\[
       F_b=\sum_{v\in V} b_v W_v,\qquad
       T_v=F_b^{-1}W_v .
\]
A nonzero scalar row \(b\) is admissible if all \(T_v\) belong to \(\mathcal L\).
As in [C2030 (1)–(2)](Yin_C_A2030_v1.md#a-point-common-to-the-convex-hulls), the definition is unchanged using \(W_v F_b^{-1}\) and every nonzero scalar row gives an affiliated unit.

Suppose \(d\ge1\) and
\[
           \{0\}\times\{0,\ldots,d\}
                   \ \subseteq\ V\
                   \subseteq\mathbb Z_{\ge0}\times\{0,\ldots,d\}.
\]
If \(P\in\mathcal L\), the following are equivalent.

1. Some row on \(V\) is admissible.
2. \((1+Q)^{-1}\in\mathcal L\).

In this case deleting every term off the displayed edge from **any** admissible row leaves it admissible, with
\[
      \ell\left(F_b^{-1}\sum_{a=0}^d b_{0,a}Q^a\right)=0.            \tag{1}
\]
The statement also holds for \(0<q<1\).

### Rectangles

Take \(V=\{0,\ldots,h\}\times\{0,\ldots,d\}\), \(h,d\ge1\).
Assume at least one of
\[
                 (1+P)^{-1},\qquad (1+Q)^{-1}                        \tag{2}
\]
is in \(\mathcal L\).
There is an admissible row if and only if both are in \(\mathcal L\).

When both tests hold use the simultaneous ranges in [C1988](Yin_C_A1988_v1.md#simultaneous-directions).
Assign the choice of \(P\) to \(j=0\) and \(P^{-1}\) to \(j=h\), and likewise \(Q,Q^{-1}\) to \(a=0,d\).
Let \(p_v\) be the dimension at each of the four corners, allowing zeros.
They sum to one.
The admissible rows are exactly those with \(b_v\ne0\) at each corner of positive weight.
For every square matrix of noncommutative polynomials without adjoints,
\[
           \ell(D(T))=
                 \sum_{v:\ p_v>0}p_v\log|\det D(e_v/b_v)| ,         \tag{3}
\]
where \(e_v\) is the corresponding coordinate vector.
The Brown measure is the corresponding weighted sum of eigenvalue counting measures, including multiplicities.
These conclusions hold for right normalization as well.

For the projection \(E\) onto the image of the column \((W_v)_{v\in V}\) on affiliated columns, every nonzero scalar row \(t\) has \(tEt^*\) injective.
Under both tests,
\[
       \ell(tEt^*)=\ell(\mathbf1 E\mathbf1^*)
                        +2\sum_{v:\ p_v>0}p_v\log|t_v|,             \tag{4}
\]
with a finite first term for the all-ones row \(\mathbf1\).
If exactly one test holds the logarithm is \(-\infty\) for every nonzero \(t\).

## Argument

### Positive logarithms of products

Use [HS07 on logarithms](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), [Brown potentials](../audits/literature/HS07/Yin_U002.md#hs07-u002) and [C1504](Yin_C_A1504_v1.md#statement) for similarity by an affiliated unit when both endpoints are in the logarithmic ring.
Write \(l_+(D)\) for the summed trace of \(\log^+|D|\).
A unit of the logarithmic ring is an affiliated unit there with \(l_+(D^{-1})<\infty\), equivalently with \(\ell(D)>-\infty\).

For square logarithmic-ring units,
\[
                   l_+(AB)\le l_+(A)+l_+(B).
\]
Indeed multiplication by a contraction on either side cannot increase \(l_+\), by comparing the positive forms or their adjoint versions.
For the comparison one can intersect low and strictly higher singular spaces and count dimensions at each threshold.
Use the polar decomposition of \(B\) and factor \(|B|=\max(I,|B|)\min(I,|B|)\).
It suffices to handle a second factor \(C\ge I\), absorbing the unitary into \(A\).
Then
\[
     l_+(AC)=\ell(A)+\ell(C)+l_+(C^{-1}A^{-1})
                    \le l_+(A)+l_+(C).
\]
For arbitrary matrices of fixed sizes over \(\mathcal L\) a product of a fixed number of factors with \(l_+=o(n)\) has \(l_+=o(n)\).
Indeed the dimension above \(t^2\) for \(AB\) is at most the sum of those above \(t\) for the two factors, by restricting to the lower space of \(B\) and requiring its output to lie in the lower space of \(A\).
Integration gives \(l_+(AB)\le 2l_+(A)+2l_+(B)\).
A sum of a fixed number of matrices of fixed sizes with \(l_+=o(n)\) still has \(l_+=o(n)\).
Indeed the dimension above \(2t\) for a sum of two matrices is at most the sum of the dimensions above \(t\), by intersection of the lower spaces.
Integrate with \(dt/t\) for \(t\ge1\) and bound the omitted interval by a constant.

Assume for now \(q>1\) and \(P\in\mathcal L\).
Its Brown probability is \(\delta_0\) since conjugation by \(Q\) gives a nontrivial dilation and disjoint dilations of an annulus exclude mass off zero.
Thus any polynomial \(f(P)\) with \(f(0)\ne0\) is a logarithmic-ring unit by factoring and taking Brown potentials.
For any rational matrix function \(D(t)\) regular at zero,
\[
            \limsup_{j\to\infty}l_+(D(q^{-j}P))
                             \le l_+(D(0)) .                         \tag{5}
\]
To see this first consider polynomials with zero constant.
Each nonconstant monomial has \(l_+\) tending to zero by dominated convergence and tends to zero in measure.
The same is true of the sum.
Indeed apply the singular-space estimate for sums above and note that the trace on the interval \(1\) to \(2\) now tends to zero by convergence in measure.
A common scalar denominator can have constant one.
Its value tends to the identity in measure and has \(l_+\) tending to zero by the same upper-tail bound, first at thresholds \(t>1+\epsilon\) using the numerator difference from the identity, then letting \(\epsilon\downarrow0\).
Explicitly the mass above \(t\) for \(I+Z\) is at most that above \(t-1\) for \(Z\), and \(\int_\epsilon^\infty \tau\mathbf1_{(s,\infty)}(|Z|)\,ds/(s+1)\) tends to zero when \(Z\to0\) in measure with \(l_+(Z)\to0\).
The inverse denominator has the same \(l_+\) because the logarithm is zero, and it tends to the identity in measure by continuity of inversion on affiliated units.
Alternatively the singular values of the denominator are between \(1-\epsilon\) and \(1+\epsilon\) except on a set of trace tending to zero by the preceding estimates for the difference and the triangle inequality.
This bounds the inverse in measure, and multiplying it by the difference gives the asserted convergence.
Subtract \(D(0)\) before applying the product estimate.
The resulting difference \(Z_j\) has \(l_+(Z_j)\to0\) and tends to zero in measure.
For \(t>1+\epsilon\) compare the singular tail for \(D(0)+Z_j\) at \(t\) with the sum of the tails at \(t/(1+\epsilon)\) and \(t\epsilon/(1+\epsilon)\), respectively.
Integrating and letting \(\epsilon\) decrease to zero proves (5).

### Putting one copy of the moving letter on every step

Assume some row is admissible and first take \(q>1\).
By [C2030 (2)](Yin_C_A2030_v1.md#a-point-common-to-the-convex-hulls) there is a number \(\xi\ge0\), independent of the admissible row, such that with
\[
           F(t)=\sum_{a=0}^d Q^a f_a(tP),\qquad
           f_a(w)=\sum_{j:(j,a)\in V} b_{j,a} w^j,
\]
we have for any admissible \(b\)
\[
 \ell(F(1)^{-1}F(t))=\xi\log |t|\quad(t\ne0),\qquad
 F(t)^{-1}W_v,\ W_v F(t)^{-1}\in\mathcal L .                        \tag{6}
\]
The ratio is a logarithmic-ring unit since it is in the ring and has finite logarithm.
This gives the first list, and the other follows by the right normalization in C2030.

For now choose an admissible row with \(f_0(0) f_d(0)\ne0\).
Such rows can be taken arbitrarily close to the row for \(1+Q^d\), by moving on a complex line from an admissible row toward that row.
In fact the ratio of the moving polynomial to the initial one on the left has form \(I+t Z\) with \(Z\in\mathcal L\).
Its logarithm is finite for almost every complex \(t\) by the Brown formula, integrating the logarithmic singularity on compact parameter disks.
For the negative part, small spectral parameters of \(Z\) give a bounded integrand on the disk, and for parameters bounded away from zero use the area integral of \(\log^-|t-w|\) and a bounded additive term.
The positive part uses the finite positive logarithmic moment.
Thus the new ratio has inverse in \(\mathcal L\) for these choices and the row is admissible.

Use a \(d\)-square matrix \(Y\) with coordinates \(0,\ldots,d-1\).
Its zeroth output is
\[
    f_0(P)x_0+\sum_{a=1}^d Q f_a(q^{a-1}P)x_{a-1}
\]
and its other outputs are \(x_i-Q x_{i-1}\).
On \(x_i=Q^i x_0\) the zeroth output is \(F(1)x_0\), by \(P Q=q^{-1}QP\).
Thus \(Y\) is an affiliated unit.
It has the form
\[
      Y=D(P)(I-X),\qquad D(P)=\operatorname{diag}(f_0(P),1,\ldots,1),
            \qquad X=Q H(P),                                        \tag{7}
\]
where \(Q\) acts diagonally.
The first row of \(H(w)\), in positions \(a-1\), is
\[
                  -f_0(q^{-1}w)^{-1}f_a(q^{a-1}w).
\]
Below it \(H\) has ones just below the diagonal and zeros elsewhere.
Both \(H(w)\) and \(H(w)^{-1}\) are rational matrices regular at zero, using the last entry of the first row for the inverse.
In particular \(H(P)\) and its inverse are logarithmically controlled.
The same holds for \(D(P)\) and the analogous matrices with \(P\) rescaled.

We need
\[
                            R=(I-X)^{-1}\in M_d(\mathcal L).           \tag{8}
\]
Although \(Q\) need not be logarithmically controlled, \(Y^{-1}\) is.
Its first column has entries \(Q^i F(1)^{-1}\) by the lower equations, so these belong to the ring by (6).
In column \(j\ge1\) solving the lower equations and substituting in the first gives entry
\[
    \mathbf1_{i\ge j}Q^{i-j}-
       Q^i F(1)^{-1}\left(\sum_{a=j+1}^d Q^a f_a(P)\right)Q^{-j}.
\]
If \(i\ge j\), use \(F(1)\) to replace this expression by
\[
         Q^i F(1)^{-1}\left(\sum_{a=0}^j Q^a f_a(P)\right)Q^{-j}.
\]
In each chosen sum the power \(i+a-j\) lies between zero and \(d\).
Indeed for \(i<j\) use the first sum and for \(i\ge j\) use the second.
Moving the powers gives terms up to sign
\[
                  F(q^i)^{-1} Q^{i+a-j} f_a(q^j P).
\]
These belong to the ring by the full edge in (6) and \(P\in\mathcal L\).
This also proves (8) since \(R=Y^{-1}D(P)\).

### Cost along the recurrence

Replace \(P\) by \(q^{-n}P\) in (7) and (8), using subscripts \(n\).
The matrix
\[
             B_n=Q^{-n}X^n
                 =H(q^{-(n-1)}P)\cdots H(q^{-1}P)H(P)
\]
is a logarithmic-ring unit.
The cost of its conjugation satisfies
\[
   \limsup_{n\to\infty}
       \frac{l_+(B_n)+l_+(B_n^{-1})}{n}
           \le L_0:=l_+(H(0))+l_+(H(0)^{-1}) .                      \tag{9}
\]
Here (5) and the product bound with coefficient one for units apply before taking the average.
Conjugation by \(B_n\) takes \(X\) to \(Q^{-n}X Q^n=X_n\), since \(X^n\) commutes with \(X\).
Thus \(R_n=B_n R B_n^{-1}\).
It follows from (8)–(9) and the fixed-length product bound that
\[
                   \limsup_n n^{-1} l_+(R_n)\le 4 L_0 .
\]

Put \(J_n(P)=D(q^{-n}P)^{-1}D(P)\).
Moving the single \(Q\) to the left gives
\[
 \begin{split}
      Y_n^{-1}Y
        &= R_n J_n(P)(I-X)\\
        &= R_n J_n(P)-(R_n-I)
                   H(q^{-n}P)^{-1} J_n(q^{-1}P) H(P).               \tag{10}
 \end{split}
\]
Indeed \(R_n Q H(q^{-n}P)=R_n-I\).
The factors other than \(R_n,R_n-I\) on the last line have bounded \(l_+\) as \(n\) varies, by (5) and the fixed-length estimate.
Consequently
\[
                \limsup_n n^{-1}l_+(Y_n^{-1}Y)\le C L_0              \tag{11}
\]
for a constant independent of the chosen row.
Only a fixed number of additions and products enter (10).
Bounds on individual fixed factors may depend on the row, but they disappear after division by \(n\).

To compute the logarithm put \(J=(I,Q,\ldots,Q^{d-1})^{\mathsf T}\), a column of affiliated operators.
The image of \(Y_n^{-1}Y-I\) lies in the module of \(J\), since the lower rows of \(Y_n\) and \(Y\) agree.
Also
\[
               Y_n^{-1}Y J=J F(q^{-n})^{-1}F(1).
\]
The change of basis using \(J\) and the last \(d-1\) ordinary basis columns is an affiliated unit.
In that basis the matrix is upper triangular in two blocks, with the displayed scalar ratio and \(I_{d-1}\) on the diagonal.
The upper right row consists of the corresponding entries of the original zeroth row, since the inverse change of basis keeps that row.
Thus both matrices are over the logarithmic ring by (6) and (10).
By C1504, triangular elimination and (6),
\[
          \ell(Y_n^{-1}Y)=\ell(F(q^{-n})^{-1}F(1))
                                 =n\xi\log q .                       \tag{12}
\]
For \(d=1\) the second block is empty.
We obtain \(0\le \xi\log q\le C L_0\).
At the row for \(1+Q^d\), \(H(0)\) is a signed cyclic permutation.
Approaching this row by the admissible choices above makes \(L_0\) tend to zero by ordinary matrix continuity.
This proves \(\xi=0\).

By the face assertion in C2030 we get (1) for the original admissible row, now with no condition on its endpoint coefficients.
Write \(g(Q)\) for its retained polynomial.
It is nonzero and \(g(Q)^{-1}Q^a\in\mathcal L\) for \(0\le a\le d\).
If \(g\) has a nonzero root \(\lambda\), divide by \(1-w/\lambda\).
The resulting polynomial of degree at most \(d-1\) gives \((1-Q/\lambda)^{-1}\) as a linear combination of these entries.
If \(g\) is a monomial the list contains \(Q\) or \(Q^{-1}\) up to a nonzero scalar.
That operator has Brown probability \(\delta_0\) by dilation, so its resolvents at nonzero parameters are in the logarithmic ring.
For the inverse direction use \((1+Q)^{-1}=I-(1+Q^{-1})^{-1}\).
By [C1988 (1)](Yin_C_A1988_v1.md#the-dichotomy) one nonzero parameter suffices.
Conversely if \((1+Q)^{-1}\in\mathcal L\), take \(F=(1+Q)^d\).
Then \(F^{-1}Q^aP^j\) is in the ring by writing the first two factors as products of \((1+Q)^{-1}\) and \(I-(1+Q)^{-1}\).
For \(q<1\) multiply the entire list on the left by \(Q^{-d}\) and replace \(Q\) by its inverse.
This keeps the normalizations and the retained face, and inverts the scale.

### From a single resolvent to the four corners

Suppose \(b\) is admissible on the rectangle and the first test of (2) holds.
The other starting case follows by interchanging \(P,Q\), reordering the monomials by nonzero scalar multiples, and using the reciprocal scale.
By C1988 there are two complementary affiliated idempotents commuting with both letters and selecting \(P\) and \(P^{-1}\), respectively, with the selected letter in the corner logarithmic ring.
For a nonzero range use the orthogonal projection onto that range for compression and the normalized corner trace before restoring its weight.
Commuting units and their inverses preserve the range, so restriction respects products, inverses and the given commutation.
The restricted \(T_v\) still belong to the logarithmic ring.
On the inverse range multiply all monomials on the left by \(P^{-h}\) and use \(P^{-1}\) as letter.
They form the same rectangle with the order of its columns reversed, up to nonzero scalars, and the normalization is preserved with the correspondingly adjusted coefficients.

The full edge result gives the test for \(Q\) **in each corner**.
Split again within each range, now for \(Q,Q^{-1}\).
The second splitting commutes with the restrictions of both original letters.
Extend these idempotents by zero on the algebraic complementary first range, by composing restriction with the first idempotent.
This gives four algebraically complementary ranges invariant under the original pair and their inverses.
The selected first letter remains logarithmically controlled by restriction.

On each of these ranges take the indicated corner exponent \(v_*\).
Then \(W_{v_*}^{-1}W_v\) is, up to scalar, a product of the selected \(P\)-direction and \(Q\)-direction to nonnegative powers.
For \(v\ne v_*\) its total degree in those two letters is positive.
A single monomial conjugates the two selected letters by the same contraction, since their exponent vectors are signed coordinate vectors.
Indeed conjugation by \(Q^aP^b\) multiplies \(P,Q\) by \(q^a,q^{-b}\) respectively.
Thus [C2026 (5)](Yin_C_A2026_v1.md#several-directions-decreasing-under-one-conjugation) evaluates logarithms of polynomial matrices at zero in these two letters.
The same is true of rational formulas with all inversions valid there.
The polynomial \(W_{v_*}^{-1} F_b\) has inverse \(T_{v_*}\) in the corner logarithmic ring, so its logarithm is finite.
Its constant value \(b_{v_*}\) must therefore be nonzero.
Consequently \(T_v\) evaluates to \(1/b_{v_*}\) at \(v_*\) and zero at the other positions, meaning the tuple evaluates to \(e_{v_*}/b_{v_*}\).

These evaluations combine by the rectangular similarity result of C1504.
The addition of vectors from the four ranges is an affiliated isomorphism onto the original module, with inverse given by the four idempotents.
It intertwines the direct sum of the restrictions with each polynomial matrix on the original module.
Both endpoints are in the logarithmic rings, so their logarithms agree and the Brown measures agree as well, by applying the same calculation at scalar shifts.
Thus (3) already holds with the dimensions of these ranges.

It remains to recover the other resolvent in the **whole** algebra.
Put \(Z=\sum_{j=0}^h\sum_{a=0}^{d-1}T_{j,a}\).
Then
\[
             Z(1+Q)=\sum_{j=0}^h\sum_{a=0}^{d-1}
                           (T_{j,a}+q^{-j}T_{j,a+1}) .              \tag{13}
\]
Every corner occurs with a nonzero coefficient, so (3) gives a logarithmic-ring inverse for the right side.
Multiplying this inverse by \(Z\) gives \((1+Q)^{-1}\) globally.
The ranges used in the corner calculation agree with the simultaneous choices in C1988 by its limit formula for the idempotents.
Indeed the global resolvents of powers commute with the first idempotents and restrict to the corresponding resolvents.
The limits in measure restrict as well by continuity of multiplication by a fixed projection.

Conversely under both tests take \(F=(1+Q)^d(1+P)^h\).
For \(0\le j\le h,\ 0\le a\le d\),
\[
 F^{-1}Q^a P^j=(1+P)^{-h}P^j(1+q^jQ)^{-d}q^{ja}Q^a .
\]
This is logarithmically controlled by the two resolvents and their rescalings, proving existence.
Using (3) for this row, any other numerator gives a normalized unit exactly when it is nonzero at every corner with positive weight.
This is equivalent to admissibility of its own normalization by the change of denominator, as in (6).
The evaluation for each such normalization follows by the same corner argument.
The right tuple is simultaneously similar by \(F_b\) to the left one and belongs to the ring by C2030, so C1504 gives the right-hand assertions too.

Finally, with \(W\) now denoting the column of monomials, put \(C_0=(W^*W)^{-1/2}\).
Then \(V_0=W C_0\) is an isometry onto the graph.
As in [C2030](Yin_C_A2030_v1.md#the-graph-and-the-completion), \(tV_0=F_t C_0\) is an affiliated unit for \(t\ne0\).
Its inverse belongs to the logarithmic ring exactly when \(V_0(tV_0)^{-1}=W F_t^{-1}\) does, since multiplication back by \(V_0^*\) recovers the inverse.
This is precisely admissibility.
Thus \(\ell(tEt^*)=2\ell(tV_0)\) is finite exactly for the admissible rows.
Under both tests use (3) for the right tuple at the all-ones row and \(tV_0(\mathbf1 V_0)^{-1}=F_t F_{\mathbf1}^{-1}\).
This gives (4), finishing the proof.

## Current assessment

[Selected decision](#decision-reviewed-full-edge)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:56 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Admissibility and the exact edge identity (1), equivalence on rectangles with a first resolvent, corner evaluations (3), Brown measures and scalar graph tests (4). |
| argument | [Argument](#argument) | Control in (5), recurrence with one moving letter, the bounded exponents in (8), the cost and slope in (9)–(12), coordinate changes, recombination and global recovery (13). |
| dependency | [C1972](Yin_C_A1972_v1.md#decision-reviewed-free-group-fractions) | Every nonzero Laurent sum for a pair commuting up to nontrivial positive dilation is an affiliated unit. |
| dependency | [C1988](Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Logarithmic resolvents, scaling formula with invariant idempotents, dependence on signs and compatibility with other dilations. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Brown invariance under affiliated conjugation and recombination of the ranges with their trace weights. |
| dependency | [C2026](Yin_C_A2026_v1.md#decision-reviewed-pairs-and-graphs) | Positive grading for rational matrix formulas, right normalization by conjugation and the graph projection test. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic rings, unit criterion and multiplicativity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potentials and invariant corner decompositions. |
| dependency | [C2030](Yin_C_A2030_v1.md#decision-reviewed-two-rows) | The torus shifts, independence of slopes, agreement of normalizations and the face assertion in (2), and the graph calculation. |

### Decision reviewed-full-edge

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:08 |
| status | proved |
| reason | I accept the edge reduction, the rectangle test assuming one resolvent, the matrix evaluations and the graph calculation. The conclusion does not apply when neither axis test is available, except as covered separately in C2030. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Admissibility and the exact edge identity (1), equivalence on rectangles with a first resolvent, corner evaluations (3), Brown measures and scalar graph tests (4). |
| argument | [Argument](#argument) | Control in (5), recurrence with one moving letter, the bounded exponents in (8), the cost and slope in (9)–(12), coordinate changes, recombination and global recovery (13). |
| dependency | [C1972](Yin_C_A1972_v1.md#decision-reviewed-free-group-fractions) | Every nonzero Laurent sum for a pair commuting up to nontrivial positive dilation is an affiliated unit. |
| dependency | [C1988](Yin_C_A1988_v1.md#decision-reviewed-dilation-resolvents) | Logarithmic resolvents, scaling formula with invariant idempotents, dependence on signs and compatibility with other dilations. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Brown invariance under affiliated conjugation and recombination of the ranges with their trace weights. |
| dependency | [C2026](Yin_C_A2026_v1.md#decision-reviewed-pairs-and-graphs) | Positive grading for rational matrix formulas, right normalization by conjugation and the graph projection test. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic rings, unit criterion and multiplicativity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potentials and invariant corner decompositions. |
| dependency | [C2030](Yin_C_A2030_v1.md#decision-reviewed-two-rows) | The torus shifts, independence of slopes, agreement of normalizations and the face assertion in (2), and the graph calculation. |
| review | [R2055](../audits/reviews/Yin_R_A2055_v1.md#finding) | Independent review of the entire argument, both orders of the scale, the two limits and the seven stated dependencies. |
