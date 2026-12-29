---
author: Yin
---

# Overlap and degree restrictions on matching two products

I obtained these tests for Yin on 29 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
In a matching construction, a single outer product of coefficients is excluded by the [rank bound of Mghirbi and Douglas](../audits/literature/MD26/Yin_U001.md#proof-check) under two strict spectral radius inequalities.
For a [scalar multiplier between two ordinary products](Yin_C_A2222_v1.md#ordinary-products) one gets **rank two**, precisely the first rank allowed by that argument.
Equality limits the total overlap with the coefficient vectors.
For constant weights on the matching classes it also limits the mean number of active letters to less than \(2+\sqrt 2\) on each side.

## Statement

### Two products and their common translations

Take two layers \(i=0,1\), with nonempty finite row and column sets \(X_i,Y_i\) and vectors \(a_i,b_i\) on them of Euclidean norm one, all entries nonzero.
Regard the layers as disjoint.
For \(r\ge1\) and \(|\lambda|=r\), partition
\[
           \Omega=(X_0\times Y_0)\sqcup(X_1\times Y_1)
\]
so that on every part \(D\)
\[
     z_0(D)=\lambda z_1(D),\qquad
     z_i(D)=\sum_{(x,y)\in D\cap(X_i\times Y_i)}
                                    a_i(x)\overline{b_i(y)} .          \tag{1}
\]
Put \(m_i=\sum_D |z_i(D)|^2\).

Take a finite alphabet of letters distinct from the layer indices, with fixed-point-free reversal \(t\leftrightarrow\bar t\).
Each letter goes from one layer \(i\) to one layer \(j\) by bijections
\[
      X_t\longrightarrow X_{\bar t},\qquad
      Y_t\longrightarrow Y_{\bar t},\qquad x\mapsto x\cdot t,\quad
      y\mapsto y\cdot t .
\]
Here the domains are nonempty subsets in layer \(i\), the images lie in layer \(j\), and reversal gives the inverse maps.
From each \((x,y)\) the letters defined on both coordinates must reach **each other member of its part exactly once** and no further pairs.

For the actual scalar equality
\[
 \left(\sum_{x\in X_0}a_0(x)x\right)
 \left(\sum_{y\in Y_0}b_0(y)y\right)^*
   =\lambda
 \left(\sum_{x\in X_1}a_1(x)x\right)
 \left(\sum_{y\in Y_1}b_1(y)y\right)^*                              \tag{2}
\]
in a complex group algebra of a torsion-free group, tag the actual supports by their layers.
Use parts of constant \(xy^{-1}\).
Use all letters \(t=(i,j,g)\) simultaneously translating the two coordinates on the right by \(g\) from layer \(i\) into layer \(j\), taking the full nonempty domains on each side.
Omit \((i,i,1)\).
Reversal is \((j,i,g^{-1})\) and has no fixed points by torsion-freeness.
The required letter for two distinct members exists and is unique by \(x^{-1}x'=y^{-1}y'\).
The norms in (1) can be arranged without changing the multiplier when the two factors on the right of (2) are automorphic copies of the respective factors on the left.
Exchange layers if necessary.

For a letter from \(i\) to \(j\), set
\[
   p_t=\sum_{x\in X_t}|a_i(x)|^2,\qquad
   q_t=\sum_{y\in Y_t}|b_i(y)|^2.
\]
Use the unit columns \(u_t(x)=a_j(x\cdot t)/\sqrt{p_{\bar t}}\) on \(X_t\) and
\(v_t(y)=b_j(y\cdot t)/\sqrt{q_{\bar t}}\) on \(Y_t\), extended by zero to the entire row and column lists, respectively.
The strict test for \(u\) is
\[
     M_{\bar t,s}=\mathbf1_{s\ne t}|\langle u_t,u_s\rangle|^2,
                     \qquad \rho(M)<1,                              \tag{3}
\]
and likewise for \(v\).
If all coefficients have constant modulus on each list, the tests with normalized indicator columns imply (3) and its companion by entrywise domination.

If both tests are strict, then
\[
\begin{split}
 \Delta&=\max_t\sqrt{\max(p_t,p_{\bar t})\max(q_t,q_{\bar t})},\\
 2(2+\sqrt2)\Delta
     &> |m_0-1|+|m_1-1|+2\sqrt{m_0m_1}
       \ \ge\ 1+\frac2r-\frac1{r^2}.                                  \tag{4}
\end{split}
\]
In particular at \(r=2\), for coefficients of constant modulus and equal list sizes across the layers on each side, some common translation has geometric mean of the two covered proportions greater than \(7/(8(2+\sqrt2))>0.256\).
This is a test of the actual supports even when no grouping by signs or matching weights is known.

### Matching weights and average degrees

Retain the two layers and letter bijections with \(|X_0|=|X_1|=N_X\) and \(|Y_0|=|Y_1|=N_Y\).
Here no partition or completeness of the simultaneous moves is needed.
Use a partition of each domain \(X_t,Y_t\) into nonempty classes carried onto the corresponding classes by the bijections.
On each side let \(U_t\), respectively \(V_t\), have as columns the normalized indicators of its classes.
In (3) for several columns use the following [test of C396](Yin_C_A0396_v1.md#matrix-spaces-and-classes).
Let \(E_t=E_{\bar t}\) be the column coordinate space on the side under consideration.
For the \(U\) side require spectral radius less than one for
\[
  (\mathscr P Z)_{\bar t}
        =\sum_{s\ne t} U_t^*U_s Z_s U_s^*U_t,\qquad
                  Z_s\in\operatorname{End}(E_s).                     \tag{5}
\]
Use the analogous test on the other side.

Suppose both tests are strict, the class counts on the two sides agree for each letter and there are invertible complex matrices \(K_t\) between the two class spaces such that
\[
                       \operatorname{rank}\sum_t U_t K_t V_t^*=2.    \tag{6}
\]
Then with \(\pi_t=|X_t|/N_X\) and \(D_X=\sum_t |X_t|/(2N_X)\),
\[
      (D_X-2)_+^2+\tfrac12\sum_t\pi_t^2\le2,\qquad
                        D_X<2+\sqrt 2 .                             \tag{7}
\]
The same holds for \(Y\).
In particular both conclusions apply to a rank-one block on each layer and zero cross blocks, as in a sum of matched contributions giving (1) with opposite signs on the two layers.
For a single weight per letter one uses one class and discards inactive inverse pairs when both weights vanish.
The degree counts the remaining letters only.
The test assumes invertibility of the active blocks and does not address arbitrary singular weights.
A graph test on a generating set of moves alone does not give (4) unless its moves cover the prescribed parts exactly as specified.

### A compression inequality for the strict test

For arbitrary isometries \(U_t:E_t\to H\) with \(H\) the finite-dimensional span of their ranges, put
\[
                  d=\tfrac12\sum_t\dim E_t,\qquad h=\dim H .
\]
Under (5), for every nonzero operator \(Q\) on \(H\) with
\(U_t^*Q U_t=U_{\bar t}^*Q U_{\bar t}\) for all \(t\), one has
\[
 \mathfrak b(Q,Q)>0,\qquad
 \mathfrak b(P,Q)=\operatorname{Tr}(P^*Q)
   -\tfrac12\sum_t\operatorname{Tr}\big((U_t^*P U_t)^*(U_t^*Q U_t)\big). \tag{8}
\]
In particular \(h>d\) for a nonempty system.
In (6) the two dimensions \(h\) must both equal \(d+1\).

## Argument

### Reversal on the space of matrices

Use Hilbert–Schmidt inner products on the matrix spaces, and let \(R\) reverse the indices on their direct sum.
Write
\[
          LZ=\sum_t U_t Z_t U_t^*,\qquad \mathscr P=R(L^*L-I).
\]
The adjoint of \(L\) is the tuple of compressions.
Since \(\rho(\mathscr P)<1\), the Hermitian matrices
\[
                     R-s(L^*L-I)=R(I-s\mathscr P)
\]
are nonsingular for \(0\le s\le1\).
Their numbers of positive and negative eigenvalues are constant by continuity.
At \(s=0\) the two numbers are the dimensions of the symmetric and antisymmetric spaces of \(R\), denoted by \(H_+\) and \(H_-\).

At \(s=1\) the form on \(z_++z_-\) is
\[
                      2\|z_+\|^2-\|Lz_++Lz_-\|^2 .
\]
The restriction of \(L\) to \(H_-\) is injective since an element of its kernel there would lie in the kernel of the full form.
Let \(\Pi\) project orthogonally onto the complement of \(L H_-\).
After shifting \(z_-\) linearly to absorb \((I-\Pi)Lz_+\), the form splits into
\(2\|z_+\|^2-\|\Pi Lz_+\|^2\) and a negative definite form on \(H_-\).
Hence the first part is positive definite by the eigenvalue count.
In finite dimension \(\|\Pi L|_{H_+}\|<\sqrt 2\).
A \(Q\) as in (8) satisfies \(L^* Q\in H_+\) and \(\Pi Q=Q\).
Applying the adjoint estimate proves (8).

Taking \(Q=I_H\) gives \(h>d\) since \(\mathfrak b(I_H,I_H)=h-d\).
In (6) the two concatenations of columns have ranks \(h_X,h_Y\), and their intervening block diagonal map is invertible on dimension \(2d\).
Thus \(2\ge h_X+h_Y-2d\), forcing \(h_X=h_Y=d+1\).
This also applies to unit columns when the intervening diagonal entries are arbitrary nonzero scalars.

### Class indicators

Compress to \(H\) the orthogonal projection onto the two normalized constant vectors of the row layers and call the result \(Q\).
It is a positive contraction of trace \(s\le2\).
The block \(U_t^* Q U_t\) is the outer square of the column whose entries are square roots of class sizes divided by \(\sqrt{N_X}\).
This block is unchanged by reversal, has trace \(\pi_t\) and has Hilbert–Schmidt norm \(\pi_t\).
Cauchy–Schwarz for (8) on its compatible space, using \(\mathfrak b(I_H,I_H)=1\), gives
\[
             (s-D_X)^2\le\operatorname{Tr}Q^2-\tfrac12\sum_t\pi_t^2
                         \le s-\tfrac12\sum_t\pi_t^2 .
\]
This proves (7), including strictness of the degree bound since some \(\pi_t>0\).
The column argument is identical.

### Scalar columns without a symmetry assumption on their masses

For unit columns satisfying (3) and spanning dimension \(d+1\), there are weights
\(0<w_t<1,\ w_t+w_{\bar t}=1\) such that, for every orthogonal projection \(P\) of rank two in the ambient space,
\[
                        \sum_t w_t\|P u_t\|^2<2+\sqrt 2 .             \tag{9}
\]
To see this use the scalar comparison from [C605 (9)](Yin_C_A0605_v1.md#proof-of-the-frequency-bound).
Put \(F_{ts}=\mathbf1_{s\ne t}|\langle u_t,u_s\rangle|^2\).
Then \(F\) is symmetric, \(M=RF\) and \(f=\sum_{j\ge0}M^j\mathbf1\) satisfies \(Ff=Rf-\mathbf1\).
Set \(w_t=f_t/(f_t+f_{\bar t})\).
For \(Z=\sum_t w_t u_tu_t^*\), the inequality
\(2w_t w_s\le w_t^2 f_s/f_t+w_s^2 f_t/f_s\) gives
\[
   \operatorname{Tr}Z^2\le\sum_t w_t^2(1+(Ff)_t/f_t)
                  <\sum_t w_t=d=\operatorname{Tr}Z.
\]
If \(P_H\) is the projection onto the span, then \(\|Z-P_H\|_{\rm HS}^2<1\).
Pair with \(P\) and use \(\|P\|_{\rm HS}=\sqrt2\) to obtain (9).

### All product coincidences

Set \(c_0=1,c_1=-\lambda\).
Equation (1) means that the array with diagonal blocks \(c_i a_i b_i^*\) and zero off-diagonal blocks equals
\[
                -\sum_{t:\,i\to j} c_j\sqrt{p_{\bar t}q_{\bar t}}\,
                                             u_t v_t^*,             \tag{10}
\]
where the sum runs over all letters with their own source and target layers.
Indeed all terms of the same part other than the term being tested appear once.
The array has rank two, giving both span dimensions \(d+1\).
Write
\[
 A_t=\sum_{x\in X_t}\overline{a_i(x)}a_j(x\cdot t),
 \qquad B_t=\sum_{y\in Y_t}\overline{b_i(y)}b_j(y\cdot t).
\]
Reversal conjugates both numbers.
For the projection onto the two layer vectors \(a_i\), the quantity \(\|P u_t\|^2\) in (9) is \(|A_t|^2/p_{\bar t}\).
Thus, summing over **unordered inverse pairs**,
\[
              \sum_{\{t,\bar t\}}\frac{|A_t|^2}{\max(p_t,p_{\bar t})}
                             <2+\sqrt2 ,
\]
and similarly for \(B_t\).
Cauchy–Schwarz gives \(\sum_t |A_t B_t|<2(2+\sqrt2)\Delta\) with both orientations counted.

For fixed source \(i\) and target \(j\), expand
\(\sum_D\overline{z_i(D)}z_j(D)\).
Distinct pairs contribute exactly \(\sum_{t:\,i\to j} A_t\overline{B_t}\).
Coincident pairs contribute one for \(i=j\) and zero otherwise by normalization.
The diagonal differences and the two off-diagonal entries therefore give the middle expression of (4) as a lower bound on \(\sum_t|A_t B_t|\), using proportionality in (1).
Finally set \(m_0=r^2 m_1\).
The expression is piecewise linear in \(m_1\ge0\), nonincreasing up to \(r^{-2}\) and increasing thereafter for \(r\ge1\).
Its minimum is \(1+2/r-1/r^2\).
This proves (4).

## Current assessment

[Selected decision](#decision-reviewed-overlap-degrees)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T02:15 |
| status | open |
| reason | The argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common translations of scalar products, the degree bound for invertible class weights and a strict compression inequality. |
| argument | [Argument](#argument) | Inertia under reversal, compatible compressions, scalar weights and expansion over the parts. |
| support | [MD26](../audits/literature/MD26/Yin_U001.md#proof-check) | Earlier incidence rank bound from the squared turns. |
| support | [C396](Yin_C_A0396_v1.md#decision-reviewed-column-ranks) | Matrix turn test, matched classes and the single-product argument. |
| support | [C605](Yin_C_A0605_v1.md#decision-reviewed-common-row) | The scalar positive vector estimate, derived here for the complex columns. |
| support | [C2222](Yin_C_A2222_v1.md#decision-reviewed-balanced-products) | The relevance of unequal scalar multiples for the determinant problem. |

### Decision reviewed-overlap-degrees

| Field | Value |
| --- | --- |
| date | 2026-12-29T02:18 |
| status | proved |
| reason | R2188 verifies that the strict test gives a positive form on compatible compressions. With at least one column, rank two fixes both span dimensions. The two layer projections and the sums over all coincidences then give the respective degree and overlap bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common translations of scalar products, the degree bound for invertible class weights and a strict compression inequality. |
| argument | [Argument](#argument) | Inertia under reversal, compatible compressions, scalar weights and expansion over the parts. |
| support | [MD26](../audits/literature/MD26/Yin_U001.md#proof-check) | Earlier incidence rank bound from the squared turns. |
| support | [C396](Yin_C_A0396_v1.md#decision-reviewed-column-ranks) | Matrix turn test, matched classes and the single-product argument. |
| support | [C605](Yin_C_A0605_v1.md#decision-reviewed-common-row) | The scalar positive vector estimate, derived here for the complex columns. |
| support | [C2222](Yin_C_A2222_v1.md#decision-reviewed-balanced-products) | The relevance of unequal scalar multiples for the determinant problem. |
| review | [R2188](../audits/reviews/Yin_R_A2188_v1.md#finding) | Independent verification of the full statement and argument with the cited comparisons. |
