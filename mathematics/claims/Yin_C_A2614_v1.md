---
author: Yin
---

# Integral matrix polynomials on finite generalized eigenspaces in an independent group

On 30 December 2026 UTC I continued [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) at the extra rank in [C2612 v2](Yin_C_A2612_v2.md#statement).
Here an invariant subspace of a matrix in one group carries arbitrary finite chains.
The coefficients of the polynomial lie in another group.
The estimate uses the actual powers on the first group and the cost of projecting kernel layers on the second.
Its lower bound does not depend on the chain cutoff, the number of chosen atoms or the size of the coefficients in the second group.

## Statement

Let \(G,H\) be discrete groups, each satisfying \(D\), nonnegativity of the omitted-zero logarithmic Fuglede–Kadison determinant \(\mathcal P\) for every integral square group matrix.
Use left convolution, the group traces summed on matrix diagonals, product traces and their restrictions to corners, with no division by a matrix size or a corner dimension.
Use the ranks given by the trace dimensions of the closed images.

Take \(X\in M_k(\mathbb ZG)\) and an \(m\)-by-\(n\) polynomial matrix \(P(t)\) over \(\mathbb ZH\) of degree at most \(d\), where \(k,m,n\ge1,\ d\ge0\).
Use \(t\) as a central variable and put
\[
                        r=\max_{z\in\mathbb C}\operatorname{rk}P(z).
\]
Let \(F\) be monic in \(\mathbb Z[t]\) with simple roots, all eigenvalues of \(X\) in the sense of positive kernel dimension.
For \(N\ge1\) set
\[
             \Omega=Z(F),\qquad E=\ker F(X)^N,\qquad X_E=X|_E .
\]
Then with the coefficients and \(X_E\) in separate tensor factors,
\[
              \boxed{\quad\mathcal P(P(X_E))\ge
                          -kdr\log(1+2\|X\|).\quad}                    \tag{1}
\]
Use value zero on the zero space.
If \(X\) is nilpotent, the full substitution satisfies \(\mathcal P(P(X))\ge0\).

Here are the sharper comparisons.
Write \(J_l(\lambda)=\lambda I_l+J_l\), where \(J_l\) has ones just above the diagonal and zeros elsewhere.
For \(\lambda\in\Omega\) put
\[
  \begin{split}
   a_{\lambda,j}&=\dim_G\ker (X-\lambda I)^j-
                         \dim_G\ker (X-\lambda I)^{j-1}\quad(1\le j\le N),\\
   a_{\lambda,N+1}&=0,\qquad p_{\lambda,j}=a_{\lambda,j}-a_{\lambda,j+1}.
  \end{split}
\]
The convention at \(N+1\) applies just to this truncation.
Let \(J\) be the direct sum of \(J_l(\lambda)\) acting on \(l\) copies of the corresponding multiplicity space of dimension \(p_{\lambda,l}\) constructed below.
Write
\[
    K_{\lambda,j}=\ker P(J_j(\lambda)),\qquad
    \delta_{\lambda,j}=\dim_H K_{\lambda,j}-\dim_H K_{\lambda,j-1},
                          \qquad K_{\lambda,0}=0 ,
\]
using all \(j\ge1\).
Then
\[
 \operatorname{rk}P(X_E)=
              \sum_{\lambda\in\Omega}\sum_{l=1}^N
                    p_{\lambda,l}\operatorname{rk}P(J_l(\lambda)).
                                                                         \tag{2}
\]
The numbers \(u_{\lambda,j}=\delta_{\lambda,j}-(n-r)\) are nonnegative, nonincreasing in \(j\), with total sum over \(\lambda\in\Omega,\ j\ge1\) at most \(dr\).
For \(s>0\) put
\[
           f_s(t)=\prod_{\substack{\lambda\in\Omega,\ 1\le j\le N\\
                                     u_{\lambda,j}\ge s}}(t-\lambda).
\]
These are monic integral polynomials, with empty product one.
One has
\[
         \mathcal P(P(X_E))\ge
               \int_0^\infty\!
               \big(\mathcal P(f_s(X_E))-\mathcal P(f_s(J))\big)\,ds.   \tag{3}
\]
The integral uses finitely many constant pieces and is zero beyond all the \(u_{\lambda,j}\).
In particular no estimate on a norm of a Jordan basis occurs in (1).

## Argument

### Counting the degrees

We first check the rank statements for \(P\) over \(H\), independently of \(X\).
The shift on \(j\) components maps \(K_{\lambda,j}\) into its copy of \(K_{\lambda,j-1}\) on the first \(j-1\) components, since polynomial evaluation intertwines the input and output shifts.
The preceding kernel is exactly the part with last component zero.
On successive quotients the induced map
\[
       K_{\lambda,j+1}/K_{\lambda,j}
                          \longrightarrow K_{\lambda,j}/K_{\lambda,j-1}
\]
is injective since shifting retains the last component.
Here and below we use affiliated columns and the orthogonal representatives of the quotients, as in [C837](Yin_C_A0837_v1.md#the-algebraic-operations).
It follows that \(\delta_{\lambda,j}\) decreases.
Also \(\operatorname{rk}P(J_j(\lambda))\le jr\), either by the upper rank assertion of [C1512](Yin_C_A1512_v1.md#statement) or by approximating the block by upper triangular scalar matrices with distinct diagonal entries and using lower semicontinuity of rank.
Thus the averages of the first \(j\) increments are at least \(n-r\) for every \(j\), forcing each increment to be at least \(n-r\).

To bound the sum, choose \(z_0\) attaining \(r\) and compress \(P\) on its two sides to the final and initial supports of \(P(z_0)\), both of trace \(r\).
The compressed polynomial \(Q(t)\) takes an isomorphism value on affiliated columns at \(z_0\).
For any finite list of distinct complex numbers \(\lambda\) with positive integers \(l_\lambda\), put \(L=\sum l_\lambda\).
Multiplication by \(Q\) on columns of degree less than \(L\) is injective into columns of degree less than \(L+d\), by examining the first nonzero coefficient at \(z_0\).
Reducing outputs modulo \(\prod_\lambda(t-\lambda)^{l_\lambda}\) loses at most \(dr\) dimensions.
Indeed the kernel of reduction consists of this monic polynomial times columns of degree less than \(d\) on the target support.
The resulting multiplication on the quotient splits by the scalar Bézout identities into the maps \(Q(J_{l_\lambda}(\lambda))\), using descending powers of \(t-\lambda\) as basis on each summand.
Their ranks are bounded above by those of the corresponding \(P\) evaluations.
Consequently
\[
          Lr-dr\le \sum_\lambda\operatorname{rk}P(J_{l_\lambda}(\lambda)),
         \qquad
          \sum_\lambda\sum_{j=1}^{l_\lambda}u_{\lambda,j}\le dr.       \tag{4}
\]
This is the coefficient multiplication argument of C1512 on the maximizing two supports.
It also covers \(r=0\) by using zero supports.
By [C469, part 1](Yin_C_A0469_v1.md#statement), the ranks on every algebraic orbit are constant for each fixed \(j\), since the group matrices evaluated at the different blocks are coefficient embeddings of one another.
Each threshold in \(f_s\) therefore selects complete orbits with the same multiplicities.
Since the roots are algebraic integers this gives monic integer polynomials, with \(f_s\) dividing \(F^N\).
Integrating the degrees gives the sum of the \(u_{\lambda,j}\) through \(N\), at most \(dr\).

### Finite chains and change of metric

By Bézout, \(E\) on affiliated columns splits as the algebraic direct sum of the spaces \(\ker(X-\lambda I)^N\).
On each such space use [the finite chain calculation of C992](Yin_C_A0992_v1.md#a-finite-nilpotent-calculation).
Explicitly set \(D_j=\ker(X-\lambda I)^j\) for \(0\le j\le N\) and \(D_{N+1}=D_N\).
The multiplicity space at \((\lambda,l)\) is
\[
             M_{\lambda,l}=D_l\ominus
                          \big(D_{l-1}+(X-\lambda I)D_{l+1}\big),
\]
taking closed sums and images on Hilbert space.
The induced injections of the successive quotients show that its dimension is \(p_{\lambda,l}\).
The isomorphism \(S\) from the sum of the standard chains onto \(E\) sends position \(j\) of each length \(l\) to \((X-\lambda I)^{l-j}\) on \(M_{\lambda,l}\).
It intertwines \(J\) and \(X_E\).
Indeed the images of the columns for \(l\ge j\) are independent and span \(D_j/D_{j-1}\) by descending induction, since the images from the next quotient are complemented there by \(M_{\lambda,j}\).
The trace dimensions \(p_{\lambda,l}\) are constant on each orbit by C469 on the powers.
In particular \(S\) need not be unitary or have bounded inverse.

Work over the actual regular closures with algebraic coefficients in each factor separately.
By [C837](Yin_C_A0837_v1.md#the-algebraic-operations) all multiplicity projections, maps and their inverses between supports just constructed are over the closure in the \(G\) factor.
They have finite logarithms on supports by [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), first extending determinant class from the rationals to algebraic coefficients and then to their regular closure.
The same applies to the \(H\)-side kernel projections and coordinate restrictions below.
These separate assertions need no assumption on \(G\times H\).

Write \(Z=P(J)\) using tensoring with the identity on the coefficient side as necessary.
Its action is the direct sum of \(P(J_l(\lambda))\) tensored with identity on \(M_{\lambda,l}\).
The identity
\[
                P(X_E)=S^{\oplus m}Z(S^{-1})^{\oplus n}
\]
on affiliated columns proves (2).
It also gives, writing \(h_U(L)\) for the logarithmic volume of \(L\) on \(U\), \(K=\ker Z,\ K'=\ker Z^*\),
\[
 \begin{split}
 \mathcal P(P(X_E))={}&\mathcal P(Z)+(m-n)\mathcal P(S)\\
       &+h_K(S^{\oplus n})+h_{K'}((S^{-*})^{\oplus m}),\qquad
                   S^{-*}=(S^{-1})^*.                                \tag{5}
 \end{split}
\]
Here and below the kernel is taken in the indicated chain domain, without an ambient zero summand.

For clarity this change of metric also holds for any isomorphism \(L\) between projection modules with both \(L,L^{-1}\) in the logarithmic ring.
For a subspace \(U\), its restriction onto \(LU\) has inverse given by restricting \(L^{-1}\), and the induced map from the orthogonal difference to the corresponding difference at \(LU\) has inverse induced by \(L^{-1}\).
They are logarithmic maps in both directions.
By block triangular additivity the logarithm of \(L\) is the sum of their logarithms.
The adjoint inverse of the induced map is \(L^{-*}\) restricted to \(U^\perp\), since it takes this complement onto \((LU)^\perp\) by the adjoint equations.
Thus \(h_U(L)=\mathcal P(L)+h_{U^\perp}(L^{-*})\).
Use the volume change on the image for left multiplication and on the image of the adjoint for right multiplication, as in [C1566](Yin_C_A1566_v1.md#two-volume-terms).
This proves (5) by the [logarithmic ring product rule](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) and [triangular determinant formula](../audits/literature/HS07/Yin_U002.md#invariant-corners) after identifying corresponding supports by polar isometries.
All factors \(S,S^{-1}\) and \(Z\) and the inverse of \(Z\) on its supports are logarithmic on tensoring, by the separate calculations and the finite direct sums.

### Projecting two kernel flags

Order the finitely many pairs \(\xi=(\lambda,j)\), \(1\le j\le N\), by nonincreasing \(u_{\lambda,j}\), breaking ties so each \(\lambda\) uses increasing \(j\).
In the standard chain space take a flag in this order.
The new coordinate summand \(U_\xi\) consists of position \(j\) in all \(\lambda\)-chains of length \(l\ge j\).
On the adjoint side use the same order of pairs but count the positions from the last end of each chain, obtaining \(U'_\xi\).
Let \(b_\xi\) be the logarithm of the map induced by \(S\) from \(U_\xi\) to the corresponding layer of the image flag.
This means applying \(S\) and projecting orthogonally off the previous image.
It is an isomorphism on affiliated columns, since it is the quotient of the isomorphism of the two flags.
Write \(b'_\xi\) for the corresponding logarithm with the reversed positions and \(S^{-*}\).
By triangular additivity,
\[
                 \sum_\xi b_\xi=\mathcal P(S),\qquad
                 \sum_\xi b'_\xi=-\mathcal P(S).                      \tag{6}
\]

On the \(H\) side define
\[
  W_{\lambda,j}=\operatorname{im}\!
       \left(\pi_j:K_{\lambda,j}\longrightarrow\ell^2(H)^n\right),
 \qquad
  v_{\lambda,j}=\mathcal P\big(\pi_j|_{K_{\lambda,j}\ominus K_{\lambda,j-1}}\big)
\]
where \(\pi_j\) selects the last level and image means closed image.
The map on the difference is injective with image \(W_{\lambda,j}\), of dimension \(\delta_{\lambda,j}\).
Then
\[
    h_K(S^{\oplus n})
          \ge\sum_\xi\left(\delta_{\lambda,j} b_\xi+
                                          \dim_G U_\xi\,v_{\lambda,j}\right).
                                                                         \tag{7}
\]
To see this intersect \(K\) with the successive input coordinate spaces of the flag, using all \(n\) inputs.
For each \(\xi\), in every contributing chain of length \(l\ge j\) the part of its kernel through position \(j\) is \(K_{\lambda,j}\), since the first \(j\) positions are invariant under \(J_l(\lambda)\).
Thus the new domain difference is \(U_\xi\otimes(K_{\lambda,j}\ominus K_{\lambda,j-1})\), identifying the first \(j\) positions in each contributing copy.
The projected output we choose for this layer is the corresponding layer of the \(S\)-image flag tensored with \(W_{\lambda,j}\).
These chosen output spaces are orthogonal for distinct pairs.
After projection onto their sum the map is block upper triangular, since an initial segment maps into the image of that segment.
In the diagonal block, all earlier positions are killed by projection away from the previous image.
The resulting map is exactly the quotient map of \(S\) on \(U_\xi\) tensored with the indicated last-coordinate projection on the kernel difference.
It has an affiliated inverse between the specified supports, using the tensor of the two separate inverses.
The logarithm of this block is
\(\delta_{\lambda,j} b_\xi+\dim_G U_\xi\,v_{\lambda,j}\) by product trace, since the absolute value of a tensor product is the tensor product of the absolute values.
All logarithms are finite by the separate estimates, and zero summands contribute zero.
Triangular additivity gives the sum for the projected map.
Projection decreases the Gram matrix and the projected map is injective on the same domain.
This proves (7).

For \(K'\) the calculation uses \(P(J_l(\lambda))^*\) with the levels reversed.
Its first \(j\) levels in that order carry the adjoint of the length \(j\) matrix with the same reversal.
Write \(v'_{\lambda,j}\) for the corresponding coordinate projection logarithm.
The increments are \(\delta'_{\lambda,j}=\delta_{\lambda,j}+m-n\) by equality of the two ranks at lengths \(j\) and \(j-1\).
Thus the other volume term in (5) has the bound in (7) with primes throughout and \(\dim_G U'_\xi=\dim_G U_\xi\).

### Summing the corrections

Using \(\dim_G U_{\lambda,j}=\sum_{l\ge j}p_{\lambda,l}\) up to \(N\), the total of the coordinate projection terms together with \(\mathcal P(Z)\) is
\[
       \sum_{\lambda,l}p_{\lambda,l}
         \left(\mathcal P(P(J_l(\lambda)))+
                   \sum_{j\le l}(v_{\lambda,j}+v'_{\lambda,j})\right)
                                \ \ge0.                               \tag{8}
\]
Indeed group the sum at each \(l\) by conjugate orbit.
The multiplicity is constant on it.
The evaluation \(P(J_l(\lambda))\) has algebraic integer coefficients over \(\mathbb Q(\lambda)\).
Use [C2613 (1)](Yin_C_A2613_v1.md#statement) for the input levels and reversed output levels.
The two inner sums are exactly its kernel corrections.
The adjoint there is taken after evaluating at each conjugate, as required.

In (5) the extra \(m-n\) in the adjoint increments cancels the rectangular term by (6).
The constant \(n-r\) in \(\delta_{\lambda,j}\) contributes zero by (6).
Hence
\[
          \mathcal P(P(X_E))\ge
                          \sum_\xi u_{\lambda,j}(b_\xi+b'_\xi).
\]
At threshold \(s>0\) the input flag through all pairs with \(u_{\lambda,j}\ge s\) is precisely \(\ker f_s(J)\).
On a chain at \(\lambda\) the factors from other roots act invertibly and each factor at \(\lambda\) supplies one shift.
The reversed flag gives \(\ker(f_s(J)^*)\).
The two sums of the corresponding \(b_\xi,b'_\xi\) are the logarithmic volumes of \(S,S^{-*}\) on these two kernels by triangular additivity.
Their sum is \(\mathcal P(f_s(X_E))-\mathcal P(f_s(J))\) by the square case of (5).
Integration in \(s\) proves (3).

### Uniformity through every truncation

For \(f=f_s\) one has \(\ker f(X)\subset E\) since \(f\mid F^N\).
Consequently on \(E\ominus\ker f(X)\) the restriction has lost at most \(k-\dim_G E\) units of positive singular mass by compression of the Gram matrix to that subspace.
More precisely each decreasing singular value at position \(y\) on this difference is at least the original one at \(y+k-\dim_G E\), almost everywhere.
Intersect an upper spectral subspace on the full kernel complement with \(E\) to see this, losing dimension at most \(k-\dim_G E\).
The original omitted logarithm is nonnegative by \(D(G)\), and \(|\lambda|\le\|X\|\) at every selected eigenvalue.
Thus
\[
   \mathcal P(f(X_E))\ge
             -(k-\dim_G E)\deg f\log(1+2\|X\|).
\]
Here the lost upper part costs at most its mass times \(\log^+\|f(X)\|\), using \(\log^+0=0\).
On the reference chain space \(\|J\|\le\|X\|+1\), hence
\[
                \mathcal P(f(J))\le\dim_G E\deg f\log(1+2\|X\|).
\]
Combining (3) and (4) proves (1).
If \(X\) is nilpotent take \(F=t\) and \(N\) large enough for \(E\) to be the full space.
Every \(f_s\) is a power of \(t\), and every power of the standard shift has all its positive singular values one.
The first term in (3) is nonnegative throughout, proving the last sign assertion.

## Current assessment

[Selected decision](#decision-reviewed-finite-chains)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:31 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The cutoff-independent estimate (1), the nilpotent sign, the ranks and nested polynomial inequality (2)–(3) with the degree sum bound. |
| argument | [Argument](#argument) | Coefficient multiplication on rank supports, generalized kernel splitting, change of metric and projection of the two flags, orbit signs, threshold integration and removal of the dimension losses. |
| support | [C2612 v2](Yin_C_A2612_v2.md#decision-reviewed-rank-and-costs) | Comparison with the scalar rank threshold motivating the question only. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Calculus of the separate regular subspaces. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Maximum rank bound for central matrix substitutions. |
| dependency | [C469](Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Regular ranks under embeddings for the two multiplicity calculations. |
| dependency | [C992](Yin_C_A0992_v1.md#decision-reviewed-tensor-eigenmodules) | Finite nilpotent chain decomposition on affiliated columns, separately at each root. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Determinant class over the regular closures of the algebraic group algebras separately. |
| dependency | [C1566](Yin_C_A1566_v1.md#decision-reviewed-smith-inequality) | Logarithmic volume change on supports for products with invertible maps. |
| dependency | [C2613](Yin_C_A2613_v1.md#decision-reviewed-projected-layers) | Nonnegativity after paying for both kernel flags across each orbit. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#invariant-corners) | Triangular additivity in inherited traces. |

### Decision reviewed-finite-chains

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:35 |
| status | proved |
| reason | I accept the proof after checking R2595. The reversed adjoint flag supplies precisely the dimension correction for a rectangular matrix. C2613 pays for the two projection losses before the threshold sum, whose total degree is bounded independently of the cutoff. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The cutoff-independent estimate (1), the nilpotent sign, the ranks and nested polynomial inequality (2)–(3) with the degree sum bound. |
| argument | [Argument](#argument) | Coefficient multiplication on rank supports, generalized kernel splitting, change of metric and projection of the two flags, orbit signs, threshold integration and removal of the dimension losses. |
| support | [C2612 v2](Yin_C_A2612_v2.md#decision-reviewed-rank-and-costs) | Comparison with the scalar rank threshold motivating the question only. |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Calculus of the separate regular subspaces. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Maximum rank bound for central matrix substitutions. |
| dependency | [C469](Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Regular ranks under embeddings for the two multiplicity calculations. |
| dependency | [C992](Yin_C_A0992_v1.md#decision-reviewed-tensor-eigenmodules) | Finite nilpotent chain decomposition on affiliated columns, separately at each root. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Determinant class over the regular closures of the algebraic group algebras separately. |
| dependency | [C1566](Yin_C_A1566_v1.md#decision-reviewed-smith-inequality) | Logarithmic volume change on supports for products with invertible maps. |
| dependency | [C2613](Yin_C_A2613_v1.md#decision-reviewed-projected-layers) | Nonnegativity after paying for both kernel flags across each orbit. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#invariant-corners) | Triangular additivity in inherited traces. |
| review | [R2595](../audits/reviews/Yin_R_A2595_v1.md#finding) | Independent full review of (1)–(8), chain change of basis, rank and volume comparisons, cutoff-independent estimates and the nilpotent application. |
