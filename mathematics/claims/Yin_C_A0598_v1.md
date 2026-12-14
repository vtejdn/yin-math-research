---
author: Yin
---

# Simultaneous rank losses and the logarithmic determinant of a singular matrix

A delegated researcher for Yin developed this project deduction on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#comparing-the-two-evaluations).
The [single-group estimate of C591 v2](Yin_C_A0591_v2.md#a-bound-for-one-group) uses an injective square lift at one prime.
Here the lift can be singular and rectangular, and the losses at different primes add.
We use [truncated polynomial multiplication as in C530](Yin_C_A0530_v1.md#multiple-orders-at-distinct-points) to retain multiplicities.
Taking a high power between two copies of the lift makes the entire polynomial act on a fixed support, with a negligible extra cost in the logarithm.

## Statement

Let \(G\) be a discrete group.
Use left convolution, the regular trace summed on matrix diagonals, and \(\operatorname{rk} X\) for the trace of the projection onto the closure of the range of \(X\).
Write \(\mathcal P(X)\) for the [logarithmic determinant omitting zero](../tasks/Yin_T_A0006_v2.md#contract), also for rectangles by using \(|X|\) on the input space.
Assume \(D(G)\), meaning that \(\mathcal P\) is nonnegative on every square integral group-ring matrix over \(G\).

For a rectangular matrix \(H\) over \(\mathbb ZG\), take any finite family of pairwise coprime integers \(q_i\ge2\) and matrices \(T_i\) of the same shape over \(\mathbb ZG\).
Then
\[
  T_i\equiv H\pmod{q_i}\quad\text{for all }i
  \quad\Longrightarrow\quad
  \sum_i(\operatorname{rk}H-\operatorname{rk}T_i)_+\log q_i
                    \le \mathcal P(H).                                    \tag{1}
\]
Here \(a_+=\max(a,0)\).
This family of inequalities is equivalent to \(D(G)\), by taking \(T_1=H\) for the converse.
For \(H=\operatorname{diag}(q_1,\ldots,q_s,0)\), replacing only the \(i\)-th diagonal entry by zero in \(T_i\) gives equality.

For a polynomial matrix \(F(z)\) over \(\mathbb ZG\) in a central indeterminate, write \(T_d(F,q)\) for multiplication by \(F(q+w)\) modulo \(w^d\), in order of increasing powers starting at zero.
For any finite family of **distinct** integers \(q_i\) with \(|q_i|\ge2\) and arbitrary integers \(d_i\ge1\),
\[
 \sum_i\big(d_i\operatorname{rk}F(0)-\operatorname{rk}T_{d_i}(F,q_i)\big)_+
                                \log |q_i|
                 \le \mathcal P(F(0)).                                   \tag{2}
\]
No coprimality is needed in (2), where a single polynomial supplies all the data.

### Analytic evaluations

For a prime \(p\), use the [ring and evaluation of C587](Yin_C_A0587_v1.md#two-evaluations-of-an-inverse).
Here \(R_p(G)\) consists of the values \(BA^{-1}C\) in the completion at \(p\), for integral matrices over \(G\) with \(A\) square invertible modulo \(p\), \(B\) a row and \(C\) a column.
Write \(\theta_p\) for evaluation of the same expressions in the affiliated algebra and \(I_p(G)\) for the ideal of reductions of elements of \(\ker\theta_p\) in \(\mathbb F_pG\).

For a finite family of distinct primes \(p_i\), suppose \(X_i\) over \(R_{p_i}(G)\) has the shape of the same integral matrix \(H\) for every \(i\).
If every entry of \(X_i-H\) reduces into \(I_{p_i}(G)\) at its respective prime, then
\[
       \sum_i(\operatorname{rk}H-\operatorname{rk}\theta_{p_i}(X_i))_+
                              \log p_i
                    \le \mathcal P(H).                                   \tag{3}
\]
In particular a two-term element of \(I_p(G)\) requires \(p=2\) and relative order two between its support elements.
Thus \(\{g\in G:1-g\in I_p(G)\}\) is trivial for odd \(p\) and is a normal elementary abelian \(2\)-subgroup for \(p=2\), possibly trivial.

These are implications of the original determinant bound on a single group.
A violation forces a negative logarithm and does not by itself give divergence to \(-\infty\).

## Argument

### Acting on the support of the constant coefficient

We prove (2).
Replace \(F\) by the selfadjoint dilation with off-diagonal entries \(F(z)\) and \(F^*(z)\), taking the adjoint coefficientwise.
At zero this doubles both the rank and the logarithm, since the nonzero singular distributions of \(F(0)\) and \(F(0)^*\) agree by polar decomposition.
At each real \(q_i\), the map \(T_{d_i}(F^*,q_i)\) is the adjoint of \(T_{d_i}(F,q_i)\) with coefficient order reversed on both sides.
Thus the rank of the truncated multiplication also doubles.
It suffices to prove (2) for square \(F\) with \(H=F(0)\) selfadjoint.
Delete terms with nonpositive rank difference inside the positive part.
The empty case follows from \(D(G)\).

Fix an even \(m\ge2\) and form
\[
       P(z)=H F(z)^m H=\sum_{a=0}^b P_a z^a,\qquad P_0=H^{m+2},
       \qquad P_a=H D_a H ,
\]
where \(D_a\) is the coefficient of \(z^a\) in \(F(z)^m\).
Use \(b\ge2\), padding by zeros as needed.
Write \(U=(\ker H)^\perp\), with \(\dim_G U=r=\operatorname{rk}H\).
Each coefficient kills \(U^\perp\) and has image in \(U\).

For any compatible polynomial matrix \(V\) and \(h\ge d\), we have
\[
 \operatorname{rk}T_h(FV,q)
       \le \operatorname{rk}T_{h-d}(V,q)+\operatorname{rk}T_d(F,q),       \tag{4}
\]
where length zero has rank zero.
Indeed the output through degree \(h-1\) is determined linearly by the first \(h-d\) coefficients after multiplication by \(V(q+w)\), and by applying \(T_d(F,q)\) to the remaining \(d\) coefficients.
This follows by splitting the intermediate polynomial at degree \(h-d\).
The rank of this pair is bounded by the sum on the right, since the first block uses only the first \(h-d\) input coefficients.
Iterating (4) through the \(m\) factors and dropping the outer left factor for the upper bound gives
\[
 \operatorname{rk} T_{m d_i}(P,q_i)
                 \le m\operatorname{rk} T_{d_i}(F,q_i).                 \tag{5}
\]

### An integral pencil and its kernels

Define a pencil \(A-zB\) on \(b\) copies of the input space \(\mathcal H\) of \(H\).
Use \(A=\operatorname{diag}(H^{m+2},I,\ldots,I)\) and take all entries of \(B\) zero except
\[
 B_{11}=-P_1,\qquad B_{1a}=-H D_a\ (2\le a\le b),\qquad
 B_{21}=H,\qquad B_{a,a-1}=I\ (3\le a\le b).
\]
Both integral matrices kill the orthogonal complement of \(M=U\oplus\mathcal H^{b-1}\) and have range in \(M\).
On \(M\), \(A\) is positive and injective with logarithm \((m+2)\mathcal P(H)\), by spectral calculus.
All logarithms on subspaces use the inherited trace.

Put \(h_i=m d_i\) and on \(M^{h_i}\) set
\[
           J_i=T_{h_i}(A-zB,q_i),\qquad E_i=\ker J_i .
\]
The lower equations for a polynomial column \(v\) modulo \(w^{h_i}\), with \(z=q_i+w\), give \(v_a=z^{a-1}H v_1\) for \(2\le a\le b\).
The first equation then reads \(P(z)v_1=0\) modulo \(w^{h_i}\).
The correspondence with the kernel on \(U^{h_i}\) is bounded with bounded inverse by these formulas and the first coordinate, so it preserves dimension by polar decomposition.
Using (5) gives
\[
       \dim_G E_i=h_i r-\operatorname{rk}T_{h_i}(P,q_i)
                \ge m\big(d_i r-\operatorname{rk}T_{d_i}(F,q_i)\big).   \tag{6}
\]

On \(\mathcal V=\bigoplus_i M^{h_i}\) write \(J=\bigoplus_i J_i\), \(Y=J^*J\), \(E=\bigoplus_i E_i=\ker Y\), and \(Z=\bigoplus_i(q_i I+N_i)\), with \(N_i\) multiplication by \(w\) on the \(i\)-th summand.
Each \(E_i\) is invariant under \(N_i\), since truncated multiplication commutes with the shift.
Thus \(Z\) and its inverse preserve \(E\).
Write \(Z_E=Z|_E\).
Let \(L:\mathcal V\to M\) sum the last coefficients from all the summands, and put \(L_E=L|_E\).
Taking the last coefficient of each equation \(J_i v=0\) and summing gives
\[
                A L_E=B L_E Z_E,\qquad B L_E=A L_E Z_E^{-1}.            \tag{7}
\]

The map \(L_E\) is injective.
Indeed (7) and injectivity of \(A\) on \(M\) make its kernel invariant under \(Z_E^{-1}\), hence under \(Z_E\) since \(Z_E\) is a polynomial in its inverse.
For the latter fact multiply the annihilating polynomial \(\prod_i(Z_E-q_i I)^{h_i}=0\) by \(Z_E^{1-\sum_i h_i}\) and solve for \(Z_E\).
For \(x\) in the kernel of \(L_E\), apply \(\prod_{l\ne i}(Z_E-q_l I)^{h_l}\) to isolate the \(i\)-th component.
This product is invertible there, since each factor before taking powers is a nonzero scalar plus a nilpotent.
The resulting vector still lies in the kernel of \(L_E\), as do all its shifts by \(N_i=Z_E-q_i I\) on that component.
Reading the last coefficient of these shifts reads every coefficient.
Hence this component vanishes, and the same holds for every \(i\).
In particular \(C=L_E^* A L_E\) is positive and injective on \(E\).

### An integral test for all the kernels at once

We adapt the [triangular test of C591 v2](Yin_C_A0591_v2.md#an-integral-matrix-for-powers-of-a-fraction).
All eliminations here are bounded.
For \(j\ge1\) let \(A_j\) be lower bidiagonal with diagonal \(A\) and subdiagonal \(-B\), with \(j\) block rows.
Use
\[
 R=(B L,0,\ldots,0)^{\mathsf t},\qquad D=(0,\ldots,0,L^* A),\qquad
 W_j=\begin{pmatrix}
       Y&D&0\\
       0&A_j&R\\
       0&0&Y
     \end{pmatrix}.
\]
These formulas first define integral matrices on the full spaces before restricting to \(M\).
Indeed the shifts, coefficient maps, integer nodes and matrices \(A,B\) all use integral entries.
The matrices \(J_i,Y,A_j\) kill the omitted copies of \(M^\perp\) and map into their respective retained spaces.
The same holds for \(B L,L^* A\), since \(L\) just sums coordinates and \(A,B\) vanish on \(M^\perp\) with image in \(M\).
Consequently restricting \(W_j\) to \(\mathcal V\oplus M^j\oplus\mathcal V\) only removes zero summands.

Put \(V=\mathcal V\ominus E\).
The first input copy of \(E\) is killed and the last output copy of \(E\) is missed.
Remove these two copies and identify the remaining input and output copies of \(E\) by the identity.
Use the common order \(V,E,M^j,V\), with the other summands identified in place.
These identifications preserve the traces and the nonzero singular distribution.
For the remaining input copy of \(E\) set
\[
       S:E\to M^j,\qquad
       Sx=(L_E Z_E^{-a}x)_{a=1}^j .
\]
Then \(A_j S=R|_E\) by (7).
Subtract \(S\) times the \(E\) input from the middle input by an invertible column shear.
The resulting map is upper triangular in the indicated order, with diagonal
\[
           Y|_V,\qquad -C Z_E^{-j},\qquad A_j|_{M^j},\qquad Y|_V .
\]
Indeed the new column into the middle output is zero, and its component in the first output projected to \(E\) is \(-L_E^* A L_E Z_E^{-j}\).
Every diagonal block is injective, including \(A_j|_{M^j}\) by successive solution of the homogeneous equations.
This proves injectivity on the retained domain before the shear as well.
Hence the ordinary logarithmic determinant there equals the omitted-zero logarithm of the full integral matrix.

Use [HS07, Proposition 2.24](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) on the bounded triangular matrices and [bounded multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) on this retained space and its diagonal corners.
Normalize each nonzero corner trace and then multiply the logarithm by the corner trace of the identity, so the diagonal contributions add.
Omit zero corners.
In particular the shear has logarithm zero, and \(A_j|_{M^j}\) contributes \(j(m+2)\mathcal P(H)\).
On each \(E_i\) the increasing kernels of the powers of \(N_i|_{E_i}\) give an orthogonal decomposition by successive differences.
The shift maps each kernel into its predecessor.
The corresponding triangular matrix of \(Z_E\) has scalar diagonal \(q_i\) on these differences.
Its logarithm is therefore \(\sum_i\dim_G E_i\log|q_i|\).

We obtain
\[
 \begin{aligned}
  0\le \mathcal P(W_j)
     &=2\mathcal P(Y)+\operatorname{Tr}_E\log C\\
     &\quad +j\left((m+2)\mathcal P(H)
                       -\sum_i\dim_G E_i\log |q_i|\right).             \tag{8}
 \end{aligned}
\]
The lower bound uses \(D(G)\) on the full matrix.
All fixed logarithms are bounded above, and \(D(G)\) gives finiteness for \(H,Y\) using their integral versions.
The bounded determinant formulas allow a zero determinant for \(C\), which (8) then excludes.
Divide by \(j\) and let \(j\) tend to infinity for this fixed \(m\).
Apply (6), divide by \(m\) and let \(m\) tend to infinity through even integers.
This proves (2).

### Interpolation at relatively prime moduli

For (1) choose \(u_i\in\mathbb Z\) with
\[
           u_i\prod_{l\ne i}(q_i-q_l)\equiv1\pmod{q_i}.
\]
Such integers exist by coprimality.
Consider
\[
    F(z)=H\prod_i(1-z/q_i)
          +\sum_i \frac{z}{q_i} u_i T_i\prod_{l\ne i}(z-q_l).
\]
Its coefficients are integral.
Indeed multiply by \(Q=\prod_i q_i\) and reduce modulo \(q_i\).
Only the first term and the \(i\)-th summand can survive, and their sum there is
\[
           z\prod_{l\ne i}(z-q_l)
             \left((-1)^s H+(Q/q_i)u_i T_i\right)
\]
for a family of size \(s\).
The parenthesis is zero since \((Q/q_i)u_i\equiv(-1)^{s-1}\pmod{q_i}\) and \(T_i\equiv H\pmod{q_i}\).
Divisibility by every \(q_i\) gives divisibility by \(Q\).
Now \(F(0)=H\), and \(F(q_i)\) is a nonzero scalar multiple of \(T_i\).
Equation (2) with every \(d_i=1\) proves (1).

### Bordered matrices and two-term residues

For (3) work first at one prime \(p_i\).
Subtract from \(X_i\) a matrix over \(\ker\theta_{p_i}\) lifting the residue of \(X_i-H\).
As in the [bordered calculation of C591 v2](Yin_C_A0591_v2.md#residues-of-analytic-zeroes), write the resulting matrix as \(B_i A_i^{-1} C_i\) with \(A_i\equiv I\pmod{p_i}\).
This uses the [normalization of C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime) on each entry and a block diagonal pivot, padding each row and column by zeros to place that entry.
Thus \(B_i C_i\equiv H\pmod{p_i}\).
Pad all the pivots to one common size \(a\) with identity blocks and the other factors with zeros.
By elimination over the affiliated algebra the rank of
\[
             \begin{pmatrix}A_i&C_i\\-B_i&0\end{pmatrix}
\]
is \(a+\operatorname{rk}\theta_{p_i}(X_i)\), since \(A_i\) is invertible there.
The integral lower row shear with entry \(B_i\) followed by the upper column shear with entry \(-C_i\) preserves the rank and gives reduction \(\operatorname{diag}(I_a,H)\) at \(p_i\).
Apply (1) to these matrices with common lift \(\operatorname{diag}(I_a,H)\).
The extra identity adds \(a\) to its rank and zero to its logarithm, proving (3).

In particular, at one prime and with \(X=0\), any integral lift \(H\) of an element of \(I_p(G)\) satisfies
\[
        \operatorname{rk}H\log p\le\mathcal P(H)
                 \le\operatorname{rk}H\log\|H\| \qquad (H\ne0).
\]
For a two-term element, translate and rescale in the ideal to obtain a lift \(H=1-cg\) with \(g\ne1\).
For odd \(p\) take \(1\le |c|\le(p-1)/2\).
Then \(\|H\|\le1+|c|<p\), impossible since this lift has positive rank.
At \(p=2\) take \(c=1\).
The upper bound \(\|H\|\le2\) forces \(|H|\) to have spectral measure concentrated on \(\{0,2\}\) by equality in the logarithmic integral on the positive support.
By faithfulness and spectral calculus the spectrum of the unitary \(g\) lies in \(\{1,-1\}\).
Hence \(g^2=1\).
Finally \(\{g:1-g\in I_p(G)\}\) is normal as the kernel of the homomorphism to the units of \(\mathbb F_pG/I_p(G)\), and a group of exponent dividing two is abelian.
This argument leaves open whether the indicated involutions can occur.

## Current assessment

[Selected decision](#decision-reviewed-singular-lifts)

## Assessment history

### Decision simultaneous-rank-losses

| Field | Value |
| --- | --- |
| date | 2026-12-14T11:13 |
| status | open |
| reason | The proof for singular lifts, the simultaneous polynomial inequality and the applications to analytic evaluation await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inequalities (1)–(3), the converse, sharp examples and two-term residues. |
| argument | [Argument](#argument) | Power and pencil construction, bounded determinant calculation, interpolation, common bordered lift and two-term restriction. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular logarithms on the retained spaces and their corners with inherited traces in (8). |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant multiplicativity for the shear, the Gram matrix and the inverse shift powers in (8). |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Evaluation homomorphism, analytic pivot invertibility and normalization for (3). |
| support | [C591 v2](Yin_C_A0591_v2.md#an-integral-matrix-for-powers-of-a-fraction) | Single-prime test with an injective lift motivating the use of (7) on the truncated kernels. |
| support | [C591 v2](Yin_C_A0591_v2.md#residues-of-analytic-zeroes) | Bordered reduction adapted to several primes and rectangular matrices. |
| support | [C530](Yin_C_A0530_v1.md#multiple-orders-at-distinct-points) | Truncated polynomial multiplication at several points and the convention for multiplicity in (2). |

### Decision reviewed-singular-lifts

| Field | Value |
| --- | --- |
| date | 2026-12-14T11:38 |
| status | proved |
| reason | Truncated multiplication retains the required rank loss after taking powers on the constant support. The last coefficient map gives a bounded shear and a common Gram term. Its fixed logarithm disappears in the first limit, and interpolation then gives the simultaneous estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inequalities (1)–(3), the converse, sharp examples and two-term residues. |
| argument | [Argument](#argument) | Power and pencil construction, bounded determinant calculation, interpolation, common bordered lift and two-term restriction. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular logarithms on the retained spaces and their corners with inherited traces in (8). |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant multiplicativity for the shear, the Gram matrix and the inverse shift powers in (8). |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Evaluation homomorphism, analytic pivot invertibility and normalization for (3). |
| support | [C591 v2](Yin_C_A0591_v2.md#an-integral-matrix-for-powers-of-a-fraction) | Single-prime test with an injective lift motivating the use of (7) on the truncated kernels. |
| support | [C591 v2](Yin_C_A0591_v2.md#residues-of-analytic-zeroes) | Bordered reduction adapted to several primes and rectangular matrices. |
| support | [C530](Yin_C_A0530_v1.md#multiple-orders-at-distinct-points) | Truncated polynomial multiplication at several points and the convention for multiplicity in (2). |
| review | [Independent finding R546](../audits/reviews/Yin_R_A0546_v1.md#finding) | Whole proof of (1)–(3), both limits, interpolation, common borders and the two-term restriction. |
