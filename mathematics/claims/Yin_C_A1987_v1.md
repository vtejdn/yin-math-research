---
author: Yin
---

# Square root lower bounds for the logarithms of two adjacent coefficients

The order-six test of [C1962](Yin_C_A1962_v1.md#the-numerator-and-its-third-translate) gives a square root lower bound for a single coefficient of the periodic equation.
One can keep this order of growth even after adjoining its next translate as a second row.
The same is true for the largest coefficient ideal of [C1959](Yin_C_A1959_v1.md#all-coefficient-ideals).
On a general scalar commutation pair, at least two of the six pairs of coefficient roles in [C1983](Yin_C_A1983_v1.md#conclusions) must have divergent joint logarithms under every choice of representatives.

I obtained the estimates for Yin on 26 December 2026 UTC for torsion-free [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
For each of six directions, compare a monomial on two coordinates with the same monomial on the original space.
A triangular product allows us to charge each neighboring coefficient only once.

## Statement

### Six pairs of directions

Use a finite von Neumann algebra with faithful normal tracial state \(\tau\), affiliated ring \(U\) and logarithmic ring \(\mathcal L=\{x\in U:\tau\log^+|x|<\infty\}\).
Here \(\log^+0=0\).
For \(T>0\) put
\[
   J_T(X)=\tau\min(T,\log^-|X|),\qquad H_T(X)=\tau\min(T,\log^+|X|)
\]
with \(\log^-0=\infty\).
For a column use its modulus on the input side.
For other matrices too use the trace summed on the diagonal, including for the truncated positive logarithm of a rectangular matrix.
The symbol \(H_T\) here denotes a single positive cost, distinct from the overlap integral of C1983.

Let \(P,Q\in U^\times\) satisfy \(PQ=e^{-d}QP,\ d>0\), and set
\[
 W_{(a,b)}=e^{d a b/2}P^a Q^b,\qquad
 (v_0,\ldots,v_5)=((0,1),(1,1),(1,0),(0,-1),(-1,-1),(-1,0)),
 \qquad Y_i=W_{v_i}.
\]
Use indices modulo six.
For each \(i\), choose any affiliated unit
\[
             M_i\in\mathcal L\cap
                    (\mathcal L Y_i+\mathcal L Y_{i+1}),\qquad
                         h_i(T)=J_T(M_i).                            \tag{1}
\]
Write \(h_{(1)}\ge h_{(2)}\) for the largest and second largest of the six costs, counting ties.
Then
\[
 \boxed{\quad
   \liminf_{T\to\infty}\frac{h_{(1)}(T)}{\sqrt T}\ge\sqrt{d/48},
   \qquad
   \liminf_{T\to\infty}\frac{h_{(1)}(T)\,h_{(2)}(T)}{T}\ge d/64 .
           \quad}                                                   \tag{2}
\]
The product bound holds without a square root upper estimate on the largest cost.

For each of the six choices one may instead use a finite nonempty stack of coefficients from its space in (1), provided the column is injective.
In particular if \(Y_i=a^{-1}b\) for \(a,b\in\mathcal L\cap U^\times\), one may stack any such numerators for \(Y_i\) and \(Y_{i+1}\) together, allowing different representations.
At least two fixed indices have infinite negative logarithmic integral for **every** such injective column of their respective spaces.
For at least one fixed index, every such column satisfies the first lower bound of (2) with its own \(\limsup\) in place of the displayed \(\liminf\) for the maximum.

For \(X_1=P,\ X_2=Q,\ X_3=(P Q)^{-1}\), these six choices comprise precisely the six pairings of a numerator of \(X_i\) with a denominator of \(X_j\), \(i\ne j\), up to scalar multiples.
Thus the two fixed indices apply to [ordinary left fractions in C1960](Yin_C_A1960_v1.md#statement) and to the choices of representations in C1983.

### Consecutive translates in the periodic equation

Use left convolution and group trace on a torsion-free discrete group \(\Gamma\), with automorphisms \(\alpha^2=\beta^3=\mathrm{id}\), \(R=\alpha\beta\), \(R^6=\mathrm{id}\).
Let \(X\) be an affiliated unit satisfying
\[
             \alpha(X)=X^{-1},\qquad
             \beta^2(X)\beta(X)X=\lambda^3,\qquad \lambda>1 .
\]
For **every** affiliated unit \(M\) on this group with
\[
                   M\in\mathcal L\cap
                         (\mathcal L X+\mathcal L R^{-1}(X))
\]
one has
\[
                 \liminf_{T\to\infty}\frac{J_T(M)}{\sqrt T}
                                  \ge\frac{\sqrt{2\log\lambda}}4 .   \tag{3}
\]
Again one may use any finite injective column of such entries, requiring injectivity only for the whole column.
For \(\lambda=2\) this applies to the generator \(M_*\) of the largest coefficient ideal in [C1959 (B)](Yin_C_A1959_v1.md#all-coefficient-ideals) and to every injective stack of the rotated coefficients there.
In particular, for \(X=\alpha(u)^{-1}u\) with \(u\in\mathcal L\cap U^\times\),
\[
            \boxed{\quad
            \liminf_{T\to\infty}
               \frac{J_T\left(\binom u{R(u)}\right)}{\sqrt T}
                         \ge\frac{\sqrt{2\log\lambda}}4 .\quad}     \tag{4}
\]
One can stack several such choices of \(u\) for the same \(X\) in (4).
For bounded coefficients no scaling to contractions is needed.

## Argument

### Truncated positive logarithms

We use [C1962 (7)](Yin_C_A1962_v1.md#oriented-products) for invertible affiliated matrices.
More explicitly, on two square affiliated units of equal size,
\[
                 H_T(A B)\le H_T(A)+H_T(B).
\]
This follows there by applying the negative cost to the inverse product, since \(J_T(A^{-1})=H_T(A)\) by polar decomposition.
The normalized matrix inequality may be multiplied by the size.
For rectangular factors whose entries are in \(\mathcal L\), the positive costs are bounded uniformly in \(T\).
Indeed each entry contributes its own positive tail shifted by at most the logarithm of the number of entries, using the rank of the sum of the discarded parts after cutting each entry at the same norm.
This is the [entry comparison of C1191 (8)](Yin_C_A1191_v1.md#taking-limits).
The same observation works for a row or column containing zero entries.

In the proof below we use a bounded row on the left and a column over \(\mathcal L\) on the right of a square unit of size two.
A bounded multiplier of norm at most one cannot increase the high tails, by taking a spectral cut on the middle factor, since the rank of the discarded part does not increase.
For the right column \(z\) first write
\[
       z=(I+zz^*)^{1/2}\big((I+zz^*)^{-1/2}z\big).
\]
The second factor is contractive, the first is a square unit of finite positive logarithm by polar decomposition and the entry comparison.
Thus the positive cost after these multiplications is bounded above by that of the square unit plus a fixed constant.

### Two adjacent expressions for a single monomial

Fix \(i\) and abbreviate
\[
           A=Y_i^{-1},\qquad B=Y_{i-1}^{-1},\qquad
           C=Y_{i+1}^{-1},\qquad D=(1+C^* C)^{1/2}.
\]
We have \(v_i=v_{i-1}+v_{i+1}\).
By the monomial multiplication rule of C1962, \(A\) is a nonzero scalar multiple of \(BC\).
All three commute with one another up to nonzero scalars.
Since \(M_{i-1}\in\mathcal L B^{-1}+\mathcal L A^{-1}\), multiplying by \(A\) on the right gives
\[
                 M_{i-1} A = a C+b,\qquad a,b\in\mathcal L .
\]
Likewise \(M_i A\in\mathcal L B+\mathcal L\).
Multiplying on the right by \(C\), and commuting \(A\) with \(C\) at the cost of a scalar, gives
\[
                      M_i C A = f A+g C,\qquad f,g\in\mathcal L .
\]
Use the column \(Z=(1,C)^{\mathsf T}D^{-1}\), an isometry.
Writing \(z_1=(a C+b)D^{-1}\), \(z_2=g C D^{-1}\), both in \(\mathcal L\) by boundedness of \(Z\), we have
\[
 \begin{split}
      D A D^{-1}
      &= Z^*\binom A{CA}D^{-1}\\
      &=Z^*
       \begin{pmatrix}1&0\\0&M_i^{-1}\end{pmatrix}
       \begin{pmatrix}1&0\\ f&1\end{pmatrix}
       \begin{pmatrix}M_{i-1}^{-1}&0\\0&1\end{pmatrix}
                     \binom {z_1}{z_2}.
 \end{split}                                                         \tag{5}
\]
Indeed \(Z^*(1,C)^{\mathsf T}=D\), and after the shear the lower coordinate is \(f A D^{-1}+g C D^{-1}\).
This use of the shear counts the first inverse only once.

Denote \(D\) for this choice of index by \(D_i\).
The shear is a square unit of finite positive logarithm.
The preceding cost comparisons and (5) give
\[
       J_T(D_i Y_i D_i^{-1})=H_T(D_i A D_i^{-1})
                         \le h_{i-1}(T)+h_i(T)+c                   \tag{6}
\]
for a fixed \(c\ge0\), enlarged to work for all six indices.
An isometric column as in [C1959](Yin_C_A1959_v1.md#a-necessary-condition-on-finite-rows) allows replacing each finite injective stack by its modulus throughout.
Indeed the column times the inverse modulus is bounded and its adjoint times the column recovers that modulus.
Thus membership in the left module in (1) passes to the modulus, which is an affiliated unit by injectivity.

### Two geometric bounds

Use [C1962 (1)](Yin_C_A1962_v1.md#a-polygon-for-any-finite-list) with the six \(v_i\) and the separate \(D_i\) in (6).
The polygon
\[
      K_T=\{x\in\mathbb R^2:
               \det(x,v_i)\le h_{i-1}(T)+h_i(T)+c\quad(0\le i<6)\}
\]
contains the polygon in that result.
Its area divided by \(T\) therefore has lower limit at least \(d/4\).
The six functionals take the values \(\pm x_1,\pm x_2,\pm(x_1-x_2)\).
They are bounded above by \(2h_{(1)}+c\) on \(K_T\).
The set where all six values are at most one has area three, by cutting two triangles of area one half off a square of side two.
This proves the first inequality of (2).

Choose an index \(j\) realizing the largest value.
Only the bounds in directions \(j,j+1\) use that occurrence of the largest cost.
Thus in direction \(j+2\) and its opposite the width in the determinant coordinate is at most \(4h_{(2)}+2c\).
In direction \(j\) and its opposite it is at most \(4h_{(1)}+2c\).
The determinant of \(v_j,v_{j+2}\) has absolute value one, so the product of those two widths is an upper bound on the area.
Each \(h_i(T)=o(T)\) by bounded convergence since \(M_i\) is injective.
On division by \(T\) the terms containing \(c\) vanish, proving the product inequality.

Every space in (1) has an affiliated unit in it, for instance \((1+Y_i Y_i^*)^{-1}Y_i\).
If five indices each allowed a column with finite negative logarithmic integral, making those choices would give bounded \(h_{(2)}\) while \(h_{(1)}=o(T)\).
Thus two fixed indices have the stated property.
If each index allowed a column with upper limit below the constant in the first test, all six choices together would contradict it.
For the three fractions, the even indices give \(Q,P,(P Q)^{-1}\) up to scalars, and the opposite indices give the respective inverses.
Each even index has as neighbors the inverses of the two other letters up to scalars.
Taking an inverse exchanges numerator and denominator, proving the identification of all six pairs.

### Applying the six tests to the periods

Use [C1960 (8)](Yin_C_A1960_v1.md#two-commuting-actions-and-the-scalar-left-by-their-lifts) on the semidirect product \(\Gamma\rtimes\mathbb Z^2\) there.
For the commuting group letters \(p,q\) write \(g_i=p^a q^b\) when \(v_i=(a,b)\).
With \(d=6\log\lambda\) take
\[
             P=R^2(X^{-1})p,\qquad Q=X^{-1}q .
\]
Then
\[
                 Y_i=R^i(X^{-1})g_i,\qquad
                  R^i(X)=g_i Y_{i+3}.                               \tag{7}
\]
For \(i=0,2\) the first assertion is the definition.
For \(i=1\) use \(Y_1=\lambda^3 P Q\) and the displayed equation for \(P Q\) in C1960.
The other three assertions follow from \(Y_{i+3}=Y_i^{-1}\) and the action of \(g_i\), which is \(R^i\alpha R^{-3-i}\).
Indeed \(g_i^{-1} R^i(X)g_i=R^{i+3}(\alpha X)=R^{i+3}(X^{-1})\).
The second formula follows by inversion.

Thus \(M\in\mathcal L X+\mathcal L R^{-1}(X)\) as in (3) lies in \(\mathcal L Y_3+\mathcal L Y_2\) over the larger group.
More generally, set \(M_i=R^{i-2}(M)\) on the base.
Then (7) gives (1) for every \(i\), with all six costs identical by the group trace and the right coset decomposition of a subgroup representation.
The first inequality of (2) gives \(\sqrt{d/48}=\sqrt{2\log\lambda}/4\), proving (3).
The application to \(M_*\) and the rotated coefficients follows from [C1959 (B)](Yin_C_A1959_v1.md#all-coefficient-ideals), including the characterization of the largest ideal.

Finally \(u=\alpha(u)X\) and \(R^{-1}(u)=R^{-1}(\alpha(u))R^{-1}(X)\).
Thus the two entries of this column lie in the space of (3).
Apply that bound and then \(R\) to the entire column, obtaining (4) after reversing its order.
These bounds do not assert existence of a periodic numerator.

## Current assessment

[Selected decision](#decision-reviewed-adjacent-columns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:18 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two lower bounds for the six adjacent modules, universal coefficient roles, and the periodic application to the largest ideal, rotated coefficients and stacked translates. |
| argument | [Argument](#argument) | The two-coordinate change, clipped costs with summed matrix trace, area and width estimates and the application on the semidirect product. |
| dependency | [C1962](Yin_C_A1962_v1.md#decision-reviewed-log-area) | Monomial law, high logarithm product inequality and polygon inequality with different similarities. |
| dependency | [C1191](Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss) | High tails for finite sums of entries in the logarithmic ring. |
| dependency | [C1959](Yin_C_A1959_v1.md#decision-reviewed-rotated-coefficients) | Logarithmic ring operations, column argument and largest ideal containing all the rotated coefficients for the three-period equation. |
| dependency | [C1960](Yin_C_A1960_v1.md#decision-reviewed-sixth-power) | The pair in the semidirect product with exponent six times the logarithm of the scale, the group action and identification of the three letters. |
| support | [C1983](Yin_C_A1983_v1.md#conclusions) | Earlier coefficient tests and identification of the roles being strengthened. |

### Decision reviewed-adjacent-columns

| Field | Value |
| --- | --- |
| date | 2026-12-26T18:24 |
| status | proved |
| reason | I accept the proof of both lower bounds with summed trace on the two-coordinate calculation.
The fixed indices concern all permitted choices separately and the periodic estimate applies to a whole injective column of rotated coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two lower bounds for the six adjacent modules, universal coefficient roles, and the periodic application to the largest ideal, rotated coefficients and stacked translates. |
| argument | [Argument](#argument) | The two-coordinate change, clipped costs with summed matrix trace, area and width estimates and the application on the semidirect product. |
| dependency | [C1962](Yin_C_A1962_v1.md#decision-reviewed-log-area) | Monomial law, high logarithm product inequality and polygon inequality with different similarities. |
| dependency | [C1191](Yin_C_A1191_v1.md#decision-reviewed-valuation-at-rank-loss) | High tails for finite sums of entries in the logarithmic ring. |
| dependency | [C1959](Yin_C_A1959_v1.md#decision-reviewed-rotated-coefficients) | Logarithmic ring operations, column argument and largest ideal containing all the rotated coefficients for the three-period equation. |
| dependency | [C1960](Yin_C_A1960_v1.md#decision-reviewed-sixth-power) | The pair in the semidirect product with exponent six times the logarithm of the scale, the group action and identification of the three letters. |
| support | [C1983](Yin_C_A1983_v1.md#conclusions) | Earlier coefficient tests and identification of the roles being strengthened. |
| review | [R1954](../audits/reviews/Yin_R_A1954_v1.md#finding) | Independent verification of the full statement and argument including the two area constants, quantification over columns and lifted action on all six letters. |
