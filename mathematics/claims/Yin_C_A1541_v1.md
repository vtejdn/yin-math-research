---
author: Yin
---
# Diagonal changes of basis at a commuting substitution

A diagonal change of basis can lower the logarithm on the nonzero singular spectrum of a matrix with a kernel.
For a polynomial evaluated at commuting operators, one can bound the result by selecting ordered row and column blocks at the normal diagonal coordinates.
The remaining correction uses only the rank increments of those blocks and the mean logarithms of the changes of basis over the coefficients.
The changes need not commute with the substituted variables.

I obtained the comparison on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1508](Yin_C_A1508_v1.md#statement) for triangular compressions and [C1539](Yin_C_A1539_v1.md#statement) for the choice of subspaces.

## Statement

Let \((A,\tau)\) be a von Neumann algebra with a faithful normal tracial state, \(M\subseteq A\) a unital von Neumann subalgebra and \(L=M'\cap A\).
Use \(\mathrm t\) for the trace summed on matrix diagonals, \(\ell\) for the full logarithm of the absolute value and \(\mathcal P\) for the logarithm omitting zero singular values.
Take a finite commuting tuple \(S\) of bounded elements of \(L\) with joint triangular form \(S_i=N_i+Q_i\) from [C1510](Yin_C_A1510_v1.md#statement).
In particular the normal coordinates \(N_i\) generate the abelian flag algebra in \(L\).
Put \(B=M\vee W^*(N)\).

Let \(C\) be a rectangular polynomial matrix over \(M\) in the central variables of the tuple.
Order its row and column coordinate blocks separately, and for \(C(N)\) take the selected projections \(E_i,F_j,E,F\) of C1539.
Suppose
\[
           \operatorname{rk}C(N)=r:=\max_z\operatorname{rk}C(z)
\]
and suppose the same maximum rank condition holds for every row prefix and every column prefix in these orders, using the corresponding maximum for that prefix.
For every block let
\[
      \rho_i=E_{Z(M)}(\operatorname{Tr} E_i),\qquad
      \kappa_j=E_{Z(M)}(\operatorname{Tr} F_j),
\]
where \(\operatorname{Tr}\) is the sum of the diagonal entries and expectations in \(A\) preserve \(\tau\).
By (1) of C1539 the traces against central projections of \(M\) give the successive increments of prefix ranks on those projections.

Let \(D,G\) be block diagonal with entries \(D_i I,G_j I\) in the indicated row and column blocks.
Suppose \(D_i,G_j\in A\) have finite full logarithms and \(|D_i|,|G_j|\in L\).
Use affiliated inverses.
Then \(\operatorname{rk}C(S)=r\) and
\[
 \mathcal P(D C(S)G^{-1})\ \ge\
        \mathcal P(E C(N) F)
               +\sum_i\tau(\rho_i\log|D_i|)
               -\sum_j\tau(\kappa_j\log|G_j|).                        \tag{1}
\]
In particular, when the mean of each logarithm over \(M\) is scalar, its contribution is that scalar times the corresponding ordinary rank increment with the indicated sign.

## Argument

### Conditional ranks

In fact
\[
       E_L(\operatorname{Tr} E_i)=\rho_i,\qquad
       E_L(\operatorname{Tr} F_j)=\kappa_j .                            \tag{2}
\]
For \(b\in B\) the expectation \(E_L(b)\) lies in the abelian algebra \(Z_0=Z(M)\vee W^*(N)\).
Indeed \(E_L(m)\in Z(M)\) for \(m\in M\), since for \(y\in L\) the expectation \(E_M(y)\) is central in \(M\), so
\(\tau(ym)=\tau(y E_{Z(M)}(m))\).
Use the bimodule property on products \(m h(N)\), and trace square norm density.
The algebra \(Z_0\) is central in \(B\).

For any prefix matrix \(J\), including the whole matrix, take its support trace on a projection \(p\in Z_0\).
This rank at \(N\) is bounded above by the rank on the same projection at an independent central Haar tuple \(u\).
Indeed apply [C1512](Yin_C_A1512_v1.md#statement) on the nonzero corner with coefficient algebra \(pM\), its normalized restricted trace and the commuting substitution \(pN\).
The same argument on \(1-p\) and equality on the whole trace give equality on both parts by addition.
For the Haar tuple the support projection belongs to the matrix algebra over \(M\bar\otimes W^*(u)\), so its summed trace paired with \(p\) depends on \(p\) only through \(E_M(p)\in Z(M)\).
Taking successive differences and using C1539 on each central part of \(B\) proves (2).
More explicitly, after integrating the Haar support diagonals and taking their differences, their expectations onto \(Z(M)\) pair with every such \(p\) as \(\operatorname{Tr} E_i,\operatorname{Tr} F_j\) do.
Testing first on \(Z(M)\) identifies these expectations with \(\rho_i,\kappa_j\), and testing on all of \(Z_0\) proves (2).

### A square compression on every finite flag

Use the successive finite flags of C1510, writing \(d_m\) for the diagonal block compression of [C1508](Yin_C_A1508_v1.md#statement), also on matrices.
The flags lie in \(L\) and commute with \(B\).
Let \(V\) over \(B\) be the polar part of \(E C(N) F\), with initial and final supports \(F,E\) by C1539.
We claim that
\[
  \ell\big(V^*E C(S) F+I-F\big)
    =\ell\big(V^*E d_m(C(S)) F+I-F\big)
    =\mathcal P(E C(N) F)                                             \tag{3}
\]
and the operators inside the full logarithms have full rank.

The first equality is triangular compression from C1508.
For the second, compare the uncompressed expression to the expression at \(N\).
In the triangular ring modulo the ideal of errors with diagonal blocks tending to zero in measure, each \(Q_i\) commutes with the \(Q_j\), the \(N_j\) and \(M\), by commutation of the tuple \(S\) and centrality of the flag algebra modulo the ideal.
The same commutation holds with all of \(B\).
Indeed approximate entries by finite sums of products from \(M\) and the flag algebra in trace square norm.
The \(Q_i\) are bounded since \(S_i\) are bounded and their Brown laws are supported in the corresponding norm disks, by [C1505](Yin_C_A1505_v1.md#a-decreasing-determinant-increment).
The diagonal compressions contract the trace square norm.
Thus the commutators with the approximation errors remain uniformly small after compression.
This gives the asserted convergence in measure for the commutators with \(B\).

Expand the difference into terms containing a \(Q_i\).
Move that factor to the front modulo the ideal.
By C1508 (2) and (3), each such term can be removed in turn without changing the Brown measure, since \(Q_i\) has Brown law \(\delta_0\) and commutes modulo the ideal with the remaining factors and summands.
This applies to the square matrix with each \(Q_i\) repeated on its diagonal when used as a common left factor.
At \(N\) the matrix is \(|E C(N) F|+I-F\), which is positive and injective.
This proves the logarithm equalities.

The finite diagonal compression also preserves the Brown measure by applying C1508 (1) at every scalar shift.
The positive injective comparison matrix has no spectral atom at zero.
A nonzero kernel of either triangular matrix would give a positive Brown atom there by the invariant kernel corner and triangular logarithms, using [HS07](../audits/literature/HS07/Yin_U002.md#hs07-u002).
Consequently both compressed maps from \(F\) to \(E\) have rank \(r\).
The full matrices \(C(S)\) and \(d_m(C(S))\) have rank at most \(r\) by C1512, since \(d_m\) is multiplicative on the triangular algebra and fixes \(M\).
This gives rank equality throughout.

### Triangular factors of the changes of basis

For \(X=|D_i|\) or \(|G_j|\) and each finite flag, write \(X=U_m B_m\) with \(U_m\) unitary in \(L\) and \(B_m\in L\) upper triangular for that finite flag.
To construct it, let \(a_l\) be the successive flag projections and \(b_l\) the range supports of \(X a_l\).
They form a flag with the same traces since \(X\) is injective.
From \(a_l-a_{l-1}\) to \(b_l-b_{l-1}\) the map
\((b_l-b_{l-1})X(a_l-a_{l-1})\) has dense range, by projecting the range of \(X a_l\) off \(b_{l-1}\).
The matching traces make its polar part a full identification of the two projections.
The sum of these polar parts is \(U_m\), so \(B_m=U_m^*X\) is triangular as required.
Its inverse belongs to the ring of operators with integrable positive logarithm and is triangular for this flag by [C1508](Yin_C_A1508_v1.md#finite-flags), using the constant sequence of that flag.

Write \(H_m=d_m(B_m)\), so \(\|H_m\|\le\|X\|\), \(H_m\in L\), and \(|B_m|=X\).
The full logarithm of \(H_m\) equals that of \(X\), also on every projection in \(M\), by restricting the triangular identity to that projection.
Thus for all \(w\in M\)
\[
                     \tau(w\log|H_m|)=\tau(w\log X).                  \tag{4}
\]
Linearity and bounded approximation by sums of projections justify the extension to \(w\).
The negative tails are uniformly integrable.
Indeed with \(J_t(Y)=\tfrac12\tau\log(1+t^{-2}|Y|^2)\), C1508 (1) gives
\[
  \tau\log^+(t|H_m|^{-1})
       \le J_t(H_m)-\ell(H_m)+\log t
       \le J_t(X)-\ell(X)+\log t\ \longrightarrow\ 0
                                     \qquad(t\downarrow0).           \tag{5}
\]
The right side equals \(\frac12\tau\log(X^2+t^2)-\ell(X)\), which decreases to zero.

### Volumes on the selected subspaces

For a fixed matrix projection \(p\) over \(B\), with \(H_m,X\) repeated on that matrix diagonal, we have
\[
  \begin{split}
   \limsup_m\big(\mathcal P(H_m p)-\mathrm t(p\log|H_m|)\big)&\le0,\\
   \limsup_m\big(\mathcal P((H_m^*)^{-1} p)+\mathrm t(p\log|H_m|)\big)&\le0 .
                                                                       \tag{6}
  \end{split}
\]
Indeed \(H_m\) commutes with \(M\) and with the \(m\)-th flag.
The flags refine and generate \(W^*(N)\), so approximation in trace square norm by matrices from \(M\) and earlier finite flags gives \([H_m,p]\to0\) in that norm.
Here the uniform norm bound is essential.
The same is true of \(H_m^*H_m\).
For a polynomial \(f\), moving the projections through each factor shows
\[
  \mathrm t_p f(p H_m^*H_m p)-\mathrm t(p f(H_m^*H_m))\longrightarrow0
\]
where the first calculus and trace are on \(p\).
Uniform polynomial approximation on a common compact spectral interval gives this for \(f(v)=\frac12\log\max(v,t^2)\) with any fixed \(t>0\).
The first trace then dominates \(\mathcal P(H_m p)\).
The error on replacing the second trace by \(\mathrm t(p\log|H_m|)\) is bounded by the matrix size times (5).
This gives the first inequality of (6).
The second follows by applying it to \(1-p\) and using
\[
       \mathcal P((H_m^*)^{-1}p)=\mathcal P(H_m(1-p))-\ell(H_m)
\]
with the repeated diagonal in the full logarithm, as in [C1532 (3)](Yin_C_A1532_v1.md#logarithms-on-moving-subspaces).

For each output block apply the second bound of (6) to \(p=E_i\), and for each input block apply the first bound to \(p=F_j\).
By (2) and (4), for the output example one has
\[
       \mathrm t(E_i\log|H_m|)=\tau(\rho_i\log|H_m|)
                                      =\tau(\rho_i\log|D_i|).
\]
Here (2) applies by truncating the logarithm in \(L^1\), since \(H_m\in L\).
The same reasoning gives \(\tau(\kappa_j\log|G_j|)\) on the input.

### Comparison with the original matrix

Assemble the triangular matrices \(B_m\) for the output and input into block diagonals \(D_m,G_m\), respectively.
Put \(R_m=d_m(D_m)\), \(K_m=d_m(G_m)\).
By polar decomposition and the unitary factors above, \(Y_m=D_m C(S)G_m^{-1}\) has the same singular law as \(D C(S)G^{-1}\).
Also
\[
                    d_m(Y_m)=R_m d_m(C(S))K_m^{-1}.
\]
Both sides of the comparison between \(Y_m\) and its diagonal compression have rank \(r\), as proved using (3).
Therefore
\[
          \mathcal P(D C(S)G^{-1})\ge\mathcal P(d_m(Y_m)).
\]
Indeed the \(J_t\) inequality of C1508 applies to a rectangular matrix by adjoining zero rows or columns to make it square.
Add \(r\log t\) on both sides and let \(t\downarrow0\).
On the positive singular spectrum the resulting functions decrease to the logarithm, with integrable upper bound for \(t\le1\) by the logarithmic ring property.

The product
\[
                    (E R_m^{-1})\,d_m(Y_m)\,(K_m F)
                        =E d_m(C(S)) F
\]
and its three factors have rank \(r\).
The right side has omitted logarithm \(\mathcal P(E C(N) F)\) by (3).
The [product inequality of C1523](Yin_C_A1523_v1.md#products-of-equal-rank) thus gives
\[
     \mathcal P(E C(N) F)
        \le \mathcal P((R_m^*)^{-1} E)
                +\mathcal P(D C(S)G^{-1})+\mathcal P(K_m F).
\]
The product argument there applies also in the logarithmic ring.
Polar identification on the supports leaves a middle contraction with nonpositive logarithm and full rank between the two supports, and multiplicativity holds with any divergent negative part by [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms).
All positive logarithmic parts are finite.
Taking the upper limit on the right and using the block estimates (6) proves (1).

## Current assessment

[Selected decision](#decision-reviewed-diagonal-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:58 |
| status | open |
| reason | The conditional expectations, finite flag construction and volume limits for unbounded inverses await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Lower bound after two diagonal changes of basis by selected normal coordinates and mean logarithms paired with the central prefix rank increments. |
| argument | [Argument](#argument) | Compute conditional ranks, compare a square compression on all flags, put both diagonal changes in triangular form and control their volumes using uniform logarithmic tails. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown support bound for bounded variables. |
| dependency | [C1508](Yin_C_A1508_v1.md#decision-reviewed-triangular-ideal) | Finite diagonal compression, triangular inverses, the error ideal and removal of commuting Brown remainders. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Joint flags and normal coordinates of a commuting tuple. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Ranks at independent Haar evaluations and the universal upper bound, including on coefficient corners. |
| dependency | [C1523](Yin_C_A1523_v1.md#decision-reviewed-alternating-products) | Equal-rank product bound, with the logarithmic ring extension justified here. |
| dependency | [C1532](Yin_C_A1532_v1.md#decision-reviewed-boundary-logarithm) | Inverse adjoint volume on a projection. |
| dependency | [C1539](Yin_C_A1539_v1.md#decision-reviewed-ordered-selection) | Block selection and central rank increments. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring operations and multiplicativity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Triangular Brown measures and kernel atoms. |

### Decision reviewed-diagonal-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-24T02:02 |
| status | proved |
| reason | I accept the rank and volume comparison after checking the support traces over the commutant, removal of Brown remainders with coefficient projections, the triangular factorizations and uniform clipping for the inverse adjoint volumes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Lower bound after two diagonal changes of basis by selected normal coordinates and mean logarithms paired with the central prefix rank increments. |
| argument | [Argument](#argument) | Compute conditional ranks, compare a square compression on all flags, put both diagonal changes in triangular form and control their volumes using uniform logarithmic tails. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Brown support bound for bounded variables. |
| dependency | [C1508](Yin_C_A1508_v1.md#decision-reviewed-triangular-ideal) | Finite diagonal compression, triangular inverses, the error ideal and removal of commuting Brown remainders. |
| dependency | [C1510](Yin_C_A1510_v1.md#decision-reviewed-joint-flags) | Joint flags and normal coordinates of a commuting tuple. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Ranks at independent Haar evaluations and the universal upper bound, including on coefficient corners. |
| dependency | [C1523](Yin_C_A1523_v1.md#decision-reviewed-alternating-products) | Equal-rank product bound, with the logarithmic ring extension justified here. |
| dependency | [C1532](Yin_C_A1532_v1.md#decision-reviewed-boundary-logarithm) | Inverse adjoint volume on a projection. |
| dependency | [C1539](Yin_C_A1539_v1.md#decision-reviewed-ordered-selection) | Block selection and central rank increments. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring operations and multiplicativity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Triangular Brown measures and kernel atoms. |
| review | [R1500](../audits/reviews/Yin_R_A1500_v1.md#finding) | Independent inspection of the full diagonal comparison, including the conditional expectations and all unbounded inverse steps. |
