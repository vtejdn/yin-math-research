---
author: Yin
---

# The logarithmic cost of projecting kernel layers over a number field

I obtained this result on 30 December 2026 UTC for Yin on the extra positive singular mass in tensor substitutions for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
In a polynomial matrix evaluated on a Jordan block, the two kernels have natural filtrations by levels.
Projecting their successive layers onto the corresponding coordinates can lose logarithmic volume.
Here the omitted logarithm of the matrix pays for both losses, summed over embeddings, for any two prescribed ordered coordinate partitions.
The proof uses the section intercept in [C1514](Yin_C_A1514_v1.md#statement) after forming a polynomial with the adjoint taken before applying any embedding as in [C2611](Yin_C_A2611_v1.md#statement).

## Statement

Let \(H\) be a discrete group satisfying \(D(H)\), meaning nonnegativity of the omitted-zero logarithmic Fuglede–Kadison determinant \(\mathcal P\) on every square integral group matrix.
Use left convolution and the trace summed on matrix diagonals, with its restrictions to subspaces.
Use \(\ell\) for the full logarithm, including any kernel.

Fix an ordered partition of the coordinates of a finite power of \(\ell^2(H)\) into blocks \(1,\ldots,l\).
Denote the corresponding projections by \(\pi_j\).
For a subspace \(K\) whose projection belongs to the actual star-regular closure of \(\overline{\mathbb Q}H\) in the affiliated algebra put
\[
      K_j=K\cap\bigoplus_{i\le j}\operatorname{im}\pi_i,\qquad
      K_0=0,\qquad E_j=K_j\ominus K_{j-1},\qquad
      v(K)=\sum_{j=1}^l\mathcal P(\pi_j P_{E_j}) .
\]
This volume correction is nonpositive.
Each projection \(\pi_j\) is injective on its indicated layer, and the logarithms are finite.

Take a number field \(F\subset\mathbb C\) and an \(m\)-by-\(n\) group matrix \(A\), \(m,n\ge1\), with coefficients in its ring of integers.
Fix arbitrary ordered coordinate partitions on the \(n\) input and \(m\) output coordinates, with the corresponding functions \(v_{\rm in},v_{\rm out}\).
Then
\[
 \boxed{\quad\sum_{\sigma:F\hookrightarrow\mathbb C}
       \left(\mathcal P(\sigma A)
         +v_{\rm in}(\ker \sigma A)
         +v_{\rm out}(\ker((\sigma A)^*))\right)\ge0 .\quad}          \tag{1}
\]
The two partitions need not match in size or order.
In the last kernel the adjoint is taken **after** applying the embedding.
The result includes singular rectangular matrices without rank discreteness.

More precisely, use diagonal row weights \(R\) and column weights \(S\) that are nonnegative integers, constant within each respective block and strictly increasing from block to block in the indicated orders.
For \(s>0\) put \(A_\sigma(s)=s^R(\sigma A)s^S\).
There is a common real \(a\) such that
\[
 \mathcal P(A_\sigma(s))
      =a\log s+\mathcal P(\sigma A)
         +v_{\rm in}(\ker \sigma A)
         +v_{\rm out}(\ker((\sigma A)^*))+o(1)
                                \qquad(s\downarrow0).                 \tag{2}
\]
In particular the sum of the constant terms in (2) is nonnegative.

## Argument

### Metric of an ordered kernel

Range projections, intersections and orthogonal differences of the specified subspaces stay in the regular closure by [C837](Yin_C_A0837_v1.md#the-algebraic-operations).
A vector in \(E_j\) killed by \(\pi_j\) belongs to \(K_{j-1}\), proving the injectivity.
By [C516](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension), \(D(H)\) first gives determinant class over \(\mathbb QH\), then over the algebraic closure of the scalar field specified there, hence over \(\overline{\mathbb Q}H\).
That result gives finiteness of both logarithmic parts off zero throughout the regular closure used here.

For \(K\) as in the statement, let \(D\) be diagonal with real weights \(b_j\) strictly increasing along its blocks.
Then
\[
      \mathcal P(s^{-D}P_K)
             =-\left(\sum_j b_j\dim_H E_j\right)\log s+v(K)+o(1).
                                                                         \tag{3}
\]
Indeed, on each input layer \(E_j\) precompose by multiplication by \(s^{b_j}\).
By logarithmic multiplicativity between supports, as in [C1566](Yin_C_A1566_v1.md#two-volume-terms), this adds \(\sum_j b_j\dim_HE_j\log s\).
The resulting column converges in norm to the block diagonal of the layer projections, since the components of \(E_j\) above it have factors \(s^{b_j-b_i}\) for \(i<j\).
The limit is injective on \(K\).
Hence truncating the logarithm from below on that domain and then removing the truncation gives the upper limit \(v(K)\) as an upper bound.
For the opposite bound project the outputs onto the sum of the closed layer images in their respective blocks.
The result is block upper triangular with exactly the indicated diagonal maps.
Their polar isometries identify corresponding blocks, and the [triangular determinant formula](../audits/literature/HS07/Yin_U002.md#invariant-corners) gives the full logarithm \(v(K)\) on these supports.
This projection cannot increase the Gram matrix and leaves the column injective, so \(v(K)\) is a lower bound before projection as well.
This proves (3).

For a bounded invertible map \(D_0\) on the ambient space put \(h_K(D_0)=\mathcal P(D_0 P_K)\).
The complementary metric identity of [C347 v7](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) is
\[
           h_W(D_0)=\ell(D_0)+h_{W^\perp}(D_0^{-*}).
\]
Here \(D_0^{-*}=(D_0^{-1})^*\).
For the left multiplication of a rectangular matrix the change in \(\mathcal P\) is \(h_W(D_0)\) on its image \(W\) by C1566.
For a right multiplication use the adjoint, and note that an invertible right multiplication preserves the image.
Consequently
\[
 \begin{split}
 \mathcal P(A_\sigma(s))={}&\mathcal P(\sigma A)
                +(\operatorname{Tr} R+\operatorname{Tr} S)\log s\\
       &+ h_{\ker \sigma A}(s^{-S})
                         + h_{\ker((\sigma A)^*)}(s^{-R}),            \tag{4}
 \end{split}
\]
with ordinary matrix traces on the two weights.
By (3) this gives (2).
The slope is independent of the embedding, since the dimensions through each input prefix are its size less the rank of the corresponding column restriction.
For the output use the size less the rank of the row restriction of \(\sigma A\).
All these ranks are constant by [C469, part 1](Yin_C_A0469_v1.md#statement).
Write \(r=\operatorname{rk}(\sigma A)\) and \(c_\sigma\) for the constant in (2), meaning its entire constant term.

### A square polynomial for all embeddings

Pass to a finite Galois field \(L\) containing the coefficient field, with group \(\Gamma\), complex conjugation \(c\), and equal repetitions of each original embedding as in [C2611](Yin_C_A2611_v1.md#clearing-the-powers).
Index the matrices and constants also by \(\gamma\in\Gamma\).
Write \(A(t)=t^R A t^S\) as a polynomial, \(A^\sharp(t)\) for its formal polynomial with adjointed coefficients.
For an even integer \(N>2(\max R+\max S)\), where maxima refer to diagonal weights, use
\[
                      B(t)=A^\sharp(t)A(t)+t^N I_n.
\]
At \(t=1\) this is boundedly invertible.
Every \(\gamma B(1)\) has rank \(n\) by C469.
Let \(W_{\gamma,l}\) be the length \(l\) lower triangular section of \(\gamma B\), with block \((i,j)\) equal to the coefficient of degree \(i-j\), zero for missing degrees.
Its kernel dimension at each \(l\) is likewise independent of \(\gamma\).
By [C2611 (1)](Yin_C_A2611_v1.md#statement), applied without continuous coordinates and with the unit ideal,
\[
                     \sum_{\gamma\in\Gamma}\mathcal P(W_{\gamma,l})
                                     \ge0 .
\]
Each summand is bounded above by a constant times \(l\), since the coefficient norm sum gives a common operator norm bound on all sections.
Thus each is bounded below by minus a constant times \(l\).

Apply [C1514 (1)](Yin_C_A1514_v1.md#statement) separately at each embedding.
For Haar probability \(du\) on the circle, the means
\[
          f_\gamma(s)=\int_{\mathbb T}\ell((\gamma B)(su))\,du
                 =\alpha\log s+b_\gamma+o(1)\quad(s\downarrow0)
\]
have common slope \(\alpha\), the limit of the section nullities, and finite constants satisfying
\[
                b_\gamma\ge\limsup_l \mathcal P(W_{\gamma,l})/l ,
                  \qquad \sum_\gamma b_\gamma\ge0.                   \tag{5}
\]
The sum of the upper limits dominates the upper limit of the sum.

### Identifying the slope

For \(0<s\le1\) put
\[
               g_\gamma(s)=\mathrm t\log
                  (A_\gamma(s)^*A_\gamma(s)+s^N I_n).
\]
Then
\[
   g_\gamma(s)=\big(2a+N(n-r)\big)\log s+2c_\gamma+o(1).             \tag{6}
\]
Indeed the zero mass contributes exactly \(N(n-r)\log s\).
Each positive singular quantile of \(A_\gamma(s)\) is at least \(s^{\max R+\max S}\) times the corresponding quantile of \(\gamma A\).
This follows by undoing both weights and bounding multiplication on either side by the operator norm, using the adjoint for right multiplication.
On the positive singular values the difference from \(2\mathcal P(A_\gamma(s))\) is therefore bounded above by the integral of
\(\log(1+s^{N-2(\max R+\max S)}/x^2)\) over the positive singular distribution of \(\gamma A\).
This tends to zero by the finite negative logarithm and dominated convergence.
Equation (2) now gives (6).

At \(|t|=s\), use the two tall columns with respective upper blocks \(A_\gamma(t), A_{c\gamma c}(\bar t)\) and respective lower blocks \(t^{N/2}I,\bar t^{N/2}I\).
The adjoint of the second times the first is \((\gamma B)(t)\), by the conjugation identity in C2611 (3).
Their two positive Gram logarithms are \(g_\gamma(s),g_{c\gamma c}(s)\), since the diagonal phase factors act by unitaries.
The columns have boundedly invertible absolute values.
Their polar isometries give a contraction between these absolute values in the product, with nonpositive full logarithm.
By [multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), including a possible zero determinant, and averaging,
\[
             f_\gamma(s)\le\tfrac12
                        (g_\gamma(s)+g_{c\gamma c}(s)).               \tag{7}
\]

At the identity embedding the value on the positive ray is exactly \(g_{\rm id}(s)\).
It is at most \(f_{\rm id}(s)+Nn\log2\).
In fact [C1513 (3)](Yin_C_A1513_v1.md#companion-formula) with \(w=1\) applies to \(B\), since \(\ell(B(1))\) is finite and \(N\) bounds the degree.
The logarithmic kernel at \(s\) is \(\log|1+\lambda-s\lambda|\).
It is at most \(\log2+\log\max(|1+\lambda|,s|\lambda|)\).
The latter logarithm without the added constant is its circle mean as in [C1514 (7)](Yin_C_A1514_v1.md#the-mass-and-the-reduced-logarithm), and the representing measure has mass \(Nn\).
Thus the slopes in (5) and (6) agree at the identity by (7) and this reverse bound up to a constant.
They already agree across embeddings in each formula separately.

Subtract the common logarithmic term from (7) and take the limit.
We obtain \(b_\gamma\le c_\gamma+c_{c\gamma c}\).
Summing and using (5) gives \(0\le 2\sum_\gamma c_\gamma\).
Removing the equal repetitions proves (1).

## Current assessment

[Selected decision](#decision-reviewed-projected-layers)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:26 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two kernel projection costs, the sign of their sum with the omitted logarithms over embeddings and the common slope in (1)–(2). |
| argument | [Argument](#argument) | Layer volumes and complementary metrics, arithmetic triangular sections, regularization of the positive singular values and matching the slopes by (3)–(7). |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Calculus of the regular subspaces. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Determinant class for algebraic coefficients and all their regular subspace operations. |
| dependency | [C1566](Yin_C_A1566_v1.md#decision-reviewed-smith-inequality) | Rectangular volume-change formula between supports. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Complementary metric identity in the change of metric argument. |
| dependency | [C469](Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Equality of the ranks of coordinate restrictions, polynomials at one and finite sections. |
| dependency | [C2611](Yin_C_A2611_v1.md#decision-reviewed-orbit-transfer) | Sum bound for algebraic integer sections, embedding count and the conjugation identity. |
| dependency | [C1514](Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Slope and lower bound for each circular intercept from the sections, and the companion circle formula. |
| dependency | [C1513](Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | Companion representation with base point one and the stated total mass. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Product rule for full logarithms. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#invariant-corners) | Block triangular logarithm with inherited traces. |

### Decision reviewed-projected-layers

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:30 |
| status | proved |
| reason | I accept the proof after checking R2594. The volume losses enter with their actual signs on the two flags. All embeddings give the same section slope and the same scaling slope, and the distinguished positive ray identifies the two. The result concerns the sum over embeddings. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two kernel projection costs, the sign of their sum with the omitted logarithms over embeddings and the common slope in (1)–(2). |
| argument | [Argument](#argument) | Layer volumes and complementary metrics, arithmetic triangular sections, regularization of the positive singular values and matching the slopes by (3)–(7). |
| dependency | [C837](Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Calculus of the regular subspaces. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Determinant class for algebraic coefficients and all their regular subspace operations. |
| dependency | [C1566](Yin_C_A1566_v1.md#decision-reviewed-smith-inequality) | Rectangular volume-change formula between supports. |
| dependency | [C347 v7](Yin_C_A0347_v7.md#decision-intrinsic-complementary-determinants-on-the-time-chains) | Complementary metric identity in the change of metric argument. |
| dependency | [C469](Yin_C_A0469_v1.md#decision-reviewed-kernel-arithmetic) | Equality of the ranks of coordinate restrictions, polynomials at one and finite sections. |
| dependency | [C2611](Yin_C_A2611_v1.md#decision-reviewed-orbit-transfer) | Sum bound for algebraic integer sections, embedding count and the conjugation identity. |
| dependency | [C1514](Yin_C_A1514_v1.md#decision-reviewed-substitution-sections) | Slope and lower bound for each circular intercept from the sections, and the companion circle formula. |
| dependency | [C1513](Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | Companion representation with base point one and the stated total mass. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Product rule for full logarithms. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#invariant-corners) | Block triangular logarithm with inherited traces. |
| review | [R2594](../audits/reviews/Yin_R_A2594_v1.md#finding) | Independent full review of the ordered kernel projections, diagonal scaling, regularization, section intercepts and the collective sign. |
