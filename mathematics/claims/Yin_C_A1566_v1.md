---
author: Yin
---
# A lower bound by the Smith factors for polynomial matrices in one operator

Changing the bases in a Smith form can change the logarithmic integral of a singular matrix.
For one operator satisfying the scalar and arithmetic tests below, the two changes together can only increase the integral compared with primitive integral diagonal factors.
Divisibility orders the image spaces into a flag.
At each layer a product of two minors, one from each change of basis, is the value of an integral polynomial.
This gives a comparison even when the dimensions of generalized kernels never stabilize.

I obtained the result on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1565](Yin_C_A1565_v1.md#statement) for the residual part of the flag.

## Statement

Let \((M,\tau)\) be a von Neumann algebra with a faithful normal finite trace.
Use the logarithmic ring \(L\) of [C1565](Yin_C_A1565_v1.md#statement).
For matrices use the trace summed on diagonals, without renormalizing in corners.
Write \(\mathcal P\) for the logarithmic integral omitting the kernel, \(\ell\) for the full logarithm, \(\nu\) for kernel dimension and \(\rho\) for the trace of the range projection.
Take \(X\in L\), \(A=\mathbb Z[i]\) and \(K=\mathbb Q(i)\).

Let \(H\) be a rectangular matrix over \(A[z]\) of rank \(q\) over \(K(z)\).
Take the nonzero Smith factors \(d_1,\ldots,d_q\) over \(K[z]\), represented by primitive polynomials in \(A[z]\), in order of divisibility.
Primitive means that their coefficients have no common nonunit factor in \(A\).
Then
\[
        \rho(H(X))=\sum_{i=1}^q\rho(d_i(X)),\qquad
        \mathcal P(H(X))>-\infty
                     \ \Longleftrightarrow\
               \mathcal P(d_i(X))>-\infty\quad(1\le i\le q).          \tag{1}
\]
Suppose in addition that

* for every nonzero \(p\in A[z]\), one has \(\limsup_{k\to\infty}k^{-1}\mathcal P(p(X)^k)\ge0\), and
* for every algebraic eigenvalue \(\lambda\) of \(X\), meaning \(\nu(X-\lambda I)>0\), the number \(\lambda\) is integral over \(A\) and for each \(j\ge1\) the value \(\nu((X-\lambda I)^j)\) is the same at all conjugates of \(\lambda\) over \(K\).

Then
\[
                   \mathcal P(H(X))\ \ge\
                              \sum_{i=1}^q\mathcal P(d_i(X)).         \tag{2}
\]
Equality holds on the rectangular diagonal form itself.
The zero matrix has zero integral.
Thus a common lower bound \(-C\) for scalar integral polynomials, with \(C\ge0\), gives the sharp bound \(-qC\) under the second condition if the scalar infimum is \(-C\).
Indeed if \(C>0\) one can approach it from nonzero polynomials and repeat a scalar example \(q\) times, and identities attain zero when \(C=0\).

## Argument

### Two volume terms

Use
\[
             H=U D V,\qquad
             D=\operatorname{diag}(d_1,\ldots,d_q,0,\ldots)
\]
with rectangular \(D\) and square polynomial matrices \(U,V\) invertible over \(K[z]\).
This is the Smith reduction of [Hungerford, Proposition VII.2.11, pp. 339–342](../literature/pdf/Hun74.pdf#page=365), given here by elementary operations for the Euclidean ring \(K[z]\).
For existence take a nonzero pivot in the first position and divide the rest of its column and row by it, subtracting multiples.
A nonzero remainder gives a pivot of smaller degree by swapping.
If the pivot row and column have been cleared but another entry is not divisible by the pivot, add its row to the first and divide again to decrease the degree.
Thus we reach a pivot dividing the whole array and can split it off, repeating on the rest.
Rescale by nonzero field constants to get the specified primitive factors.
By [Gauss's lemma as in C1550](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two), the divisibilities then hold in \(A[z]\) as well.

Regard the image of each affiliated matrix as the corresponding projection module, or as the projection, by polar decomposition.
For an invertible matrix \(S\) over \(L\) and projection \(P\) in its size write
\[
                     h_P(S)=\mathcal P(SP)
                          =\tfrac12\ell_P(PS^*SP).
\]
It is finite.
Indeed between \(P\) and the image \(Q\) of \(SP\) the inverse is \(P S^{-1}Q\), with integrable positive logarithm.
For a rectangular \(B\) over \(L\) with image \(P\),
\[
                         \mathcal P(SB)=h_P(S)+\mathcal P(B).
\]
Identify the initial and final projections of \(B\) by its polar partial isometry and do likewise for \(SP\).
These give trace preserving identifications, and the formula follows by [multiplicativity in the logarithmic ring](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms), including a possible value \(-\infty\).

Put \(W_i=\operatorname{im}d_i(X)\) and \(W'_i=\operatorname{im}d_i(X)^*\).
Let \(P\) be the diagonal sum of the \(W_i\) padded by zeros in the row size and \(P'\) the analogous sum of the \(W'_i\) in the column size.
Both \(U(X)\) and \(V(X)\) are invertible over \(L\).
The image of \(D(X)V(X)\) is that of \(D(X)\).
Using the formula on the left and on the adjoint gives
\[
        \mathcal P(H(X))
           =\sum_{i=1}^q \mathcal P(d_i(X))
                      +h_P(U(X))+h_{P'}(V(X)^*).                    \tag{3}
\]
This proves (1), since the invertible changes also preserve ranks.
For (2) assume the two additional conditions and \(q>0\).

### The minors at each step of the flag

Put \(\Delta_i=d_1\cdots d_i\) for \(1\le i\le q\), and \([i]=\{1,\ldots,i\}\).
Every \(i\)-minor of \(H\) divided by \(\Delta_i\) lies in \(A[z]\).
Indeed expanding the minor of \(UDV\) by multilinearity uses the products \(\prod_{j\in S}d_j\) over sets \(S\) of size \(i\), all divisible by \(\Delta_i\).
This gives divisibility in \(K[z]\) and the divisor is primitive, so use Gauss's lemma.
For \(i<q\), at any root \(\lambda\) of \(d_{i+1}/d_i\), the evaluation of this quotient for row and column sets \(I,J\) of size \(i\) is
\[
        \left(\frac{\det H_{I,J}}{\Delta_i}\right)(\lambda)
             =\det U_{I,[i]}(\lambda)\,\det V_{[i],J}(\lambda).       \tag{4}
\]
Each term other than \(S=[i]\) includes a ratio \(d_j/d_i\) with \(j>i\) after matching the increasing indices, so vanishes there.
For \(i=q\) this identity holds as a polynomial.
For any of these evaluations one can choose \(I,J\) with nonzero product, since \(U,V\) have nonzero constant determinants.

### Successive quotients and their dimensions

For nonzero \(g\in A[z]\) write \(W(g)=\operatorname{im}g(X)\) and on the adjoint side \(W'(g)=\operatorname{im}g(X)^*\).
The first is \(X\)-invariant and the second \(X^*\)-invariant.
They have the same dimension.
All invariance statements here mean that the corresponding off-diagonal block vanishes in the affiliated algebra.
An inclusion \(W(gh)\subseteq W(g)\) gives a quotient represented by the orthogonal difference, with induced operator the diagonal compression, annihilated by \(h\).
For a root \(\lambda\) of \(h\) its primary dimension in this quotient is
\[
           \nu((X-\lambda I)^{a+b})-\nu((X-\lambda I)^a),
                 \quad a=\operatorname{ord}_\lambda g,\quad
                       b=\operatorname{ord}_\lambda h.              \tag{5}
\]
Indeed the map \(g(X)\) identifies \(W(g)/W(gh)\) with the full module modulo
\(\ker g(X)+\operatorname{im} h(X)\).
Alternatively factor \(h\) into linear factors one at a time, refining the inclusion by the images of the successive products.
Each quotient is acted on by its corresponding scalar, so the trace for \(\lambda\) is the sum of those dimension drops.
Kernel dimensions of polynomial products add over distinct roots by the Bézout splitting of [C1565](Yin_C_A1565_v1.md#atoms-and-primary-spaces), giving (5).
These scalar layers account for the primary dimensions since the polynomial projections onto the primary spaces preserve the flag and act on each layer by zero or one.
On the adjoint side factor the coefficient conjugates in \(X^*\).
At \(\overline\lambda\) the trace is identical term by term by equality of ranks under adjoints.

Choose one nonzero polynomial product at \(i=q\) in (4), writing
\[
               u=\det U_{I,[q]},\qquad v=\det V_{[q],J},\qquad
                        p=uv\in A[z],\qquad f=p d_q .
\]
Use the nested spaces \(W_1\supseteq\cdots\supseteq W_q\).
For \(i<q\), refine the step from \(W_i\) to \(W_{i+1}\) into the scalar layers just described with \(h=d_{i+1}/d_i\).
Continue from \(W_q\) down through \(W(d_q f^j)\) for \(j=1,\ldots,m\), refining each step with \(h=f\).
Their intersection as \(m\to\infty\) is \(J_0=\bigcap_j W(f^j)\), by interlacing the powers since \(d_q\) divides \(f\).
Include \(J_0\) at the bottom of every finite flag.
Use the paired flag on the adjoint side with bottom \(J'_0\).

### Compressing the two changes

In each copy of the range space, take the orthogonal layers of this finite flag.
On a layer between \(W_i\) and \(W_{i+1}\), the domain of \(U(X)P\) on its initial projection uses precisely the first \(i\) copies.
Below \(W_q\) it uses the first \(q\) copies.
The same is true of \(V(X)^*P'\) on the paired flag.
Omit the intervening layer \(W(d_q f^m)\ominus J_0\) and its paired layer for now.
On every remaining scalar layer choose target copies \(I,J\) as in (4) with nonzero product at that root, using \(i=q\) below \(W_q\).
Use the same choices throughout an orbit of conjugates, which is possible because the polynomials are over \(K\).
On \(J_0,J'_0\) use the fixed sets for \(u,v\).

The two maps with these input and output compressions are square after identifying the chosen output copies with the input copies on each layer.
Both are block triangular, since all the flags are invariant and the diagonal blocks are the corresponding polynomials of the induced operators.
Removing the intervening layer from both sides leaves triangularity and the remaining diagonal blocks unchanged.
On a scalar layer the determinants of these blocks as scalar matrices are the two minors on the right of (4), the second conjugated.

By (5) any nonzero layer trace requires an eigenvalue, so \(\lambda\) is integral over \(A\), and the total trace for the given step is the same at each conjugate.
The product of the values on the left of (4) over the conjugates is a nonzero Gaussian integer.
Indeed the minimal polynomial over \(K\) of an integral element is monic over \(A\) by Gauss's lemma.
Multiplication by the polynomial on the left of (4) in the power basis modulo this minimal polynomial has entries in \(A\) and determinant that product, by evaluation at the distinct roots.
Thus the summed logarithms of both diagonal blocks, weighted by the layer traces, contribute at least zero over the orbit.

On \(J_0\) the first square has full logarithm \(\ell_{J_0}(u(X)|_{J_0})\).
This follows from polynomial diagonalization as above, since elementary shears have logarithm zero by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero), and constant changes cost the trace of the corner times the log modulus of their determinant.
The second square on \(J'_0\) gives the same formula with the polynomial having coefficients conjugate to those of \(v\), applied to \(X^*\).
The Brown measure of \(X^*\) is the conjugate of that of \(X\) by the full logarithms of the shifts and [uniqueness in Haagerup and Schultz, Theorem 2.7](../audits/literature/HS07/Yin_U002.md#hs07-u002).
The scalar hypothesis is preserved by adjoints.
Thus [C1565 (4)](Yin_C_A1565_v1.md#statement) for \(p,d_q\) and the coefficient conjugates identifies the sum as
\[
                        \int_{f\ne0}\log|uv|\,d\mu_X\ge0 .
\]
Indeed both individual integrals have finite positive part, so both negative parts are finite there as well.
All chosen diagonal blocks therefore have inverses in their logarithmic rings.
Clearing the triangular entries by shears shows that the two compressed maps have full logarithms summing to at least zero.

### Restoring the omitted layer

Let \(P_m\le P\) and \(P'_m\le P'\) be the actual input projections used in these compressions.
Deleting only output coordinates from \(U(X)P_m\) and \(V(X)^*P'_m\) did not change rank because the compressed maps have full rank on these inputs.
Positive singular values can only decrease by the [contraction comparison of C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
Consequently
\[
                      h_{P_m}(U(X))+h_{P'_m}(V(X)^*)\ge0 .
\]
The two omitted projections have trace tending to zero.
For either map \(S\) and its input projections \(E_m\to E\) the matrices
\[
                         E_m S^*S E_m+I-E_m
\]
converge in measure to the corresponding matrix for \(E\).
Above one their singular tails are bounded by those of \(S^*S\) by the same contraction comparison, so the positive logarithms are uniformly integrable.
By [C1504 (2)](Yin_C_A1504_v1.md#truncating-the-positive-logarithm), the limsup of \(h_{E_m}(S)\) is at most \(h_E(S)\).
This proves nonnegativity of the sum of the two terms in (3) and hence (2).

## Current assessment

[Selected decision](#decision-reviewed-smith-inequality)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:35 |
| status | open |
| reason | The two flags, choice of minors, compression and removal of the final small layer await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank and finiteness via Smith factors, and a lower bound by their sum of logarithms under scalar and algebraic kernel tests for a single operator. |
| argument | [Argument](#argument) | Pair the two basis changes on nested polynomial images, use an integral minor quotient on each scalar layer and apply the residual Brown estimate at the intersection. |
| dependency | [C1565](Yin_C_A1565_v1.md#decision-initial) | Primary dimensions and Brown measure on decreasing polynomial images with the nonnegative integral on the complement of the roots. |
| dependency | [C1550](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Gaussian arithmetic and Gauss's lemma. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity between supports. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Shears and finite full logarithm as the criterion for inversion in the logarithmic ring. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Positive singular values under compression. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Upper semicontinuity in measure with uniformly integrable positive logarithms. |

### Decision reviewed-smith-inequality

| Field | Value |
| --- | --- |
| date | 2026-12-24T03:41 |
| status | proved |
| reason | I accept the proof after checking the paired minors, trace weights, two residual corners and semicontinuity against R1526. C1565 has been proved as submitted. I added the two source identifications requested there after inspecting the stated passages. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rank and finiteness via Smith factors, and a lower bound by their sum of logarithms under scalar and algebraic kernel tests for a single operator. |
| argument | [Argument](#argument) | Pair the two basis changes on nested polynomial images, use an integral minor quotient on each scalar layer and apply the residual Brown estimate at the intersection. |
| dependency | [C1565](Yin_C_A1565_v1.md#decision-reviewed-power-masses) | Primary dimensions and Brown measure on decreasing polynomial images with the nonnegative integral on the complement of the roots. |
| dependency | [C1550](Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Gaussian arithmetic and Gauss's lemma. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity between supports. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Shears and finite full logarithm as the criterion for inversion in the logarithmic ring. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Positive singular values under compression. |
| dependency | [C1504](Yin_C_A1504_v1.md#decision-reviewed-affiliated-similarity) | Upper semicontinuity in measure with uniformly integrable positive logarithms. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Uniqueness by the logarithmic potential in Theorem 2.7 for the adjoint identification. |
| support | [Hun74](../literature/pdf/Hun74.pdf#page=365) | Smith reduction, Proposition VII.2.11 on pp. 339–342 of the retained printing, checked for the local elementary argument. |
| review | [R1526](../audits/reviews/Yin_R_A1526_v1.md#finding) | Independent inspection of both assertions and sharpness, assuming C1565 as stated and checking the invoked sources at the recorded depth. |
