---
author: Yin
---

# Three constant matrix identities for a complete traceless system

## Statement

Fix a finite generating list \(S\) of a discrete group \(G\).
Use one formal noncommuting variable \(X_g\) per position of the list and affine matrix pencils \(A=A_0+\sum_{g}A_gX_g\) of size \(m\times a\) and \(B=B_0+\sum_g B_gX_g\) of size \(b\times n\), with complex coefficients.
For two constant columns \(\alpha_i\in\mathbb C^m\) and two constant rows \(\beta_i\in M_{1,n}(\mathbb C)\) put
\[
 C_{12}=\alpha_1\beta_2,\quad C_{21}=\alpha_2\beta_1,\quad
 C_0=\alpha_1\beta_1-\alpha_2\beta_2 .
\]
Define the complex subspace
\[
 \mathcal L=\{A_0U+VB_0:\ U\in M_{a,n}(\mathbb C),\
      V\in M_{m,b}(\mathbb C),\ A_gU+VB_g=0\ \text{for all }g\}.
\]
A [complete traceless system of size two](Yin_C_A0243_v2.md#statement) exists on this list if and only if some such finite data have both following properties.

* \(C_{12},C_{21},C_0\in\mathcal L\).
* Evaluating the pencils at the original group elements gives both regular rank increments
\[
 \operatorname{rk}_G\begin{pmatrix}A&0&\alpha_1\\0&A&\alpha_2\end{pmatrix}
       -2\operatorname{rk}_G A=1,\qquad
 \operatorname{rk}_G\begin{pmatrix}B&0\\0&B\\\beta_1&\beta_2\end{pmatrix}
       -2\operatorname{rk}_G B=1 .                                      \tag{1}
\]

The first test uses finite complex linear algebra on the coefficients.
The second uses finite matrices over the original group ring and their regular ranks with unnormalized coordinate trace.
For any data passing both tests the inverse image of \(\mathcal L\) under \(\Lambda\mapsto\sum_{ij}\Lambda_{ij}\alpha_i\beta_j\) is exactly the traceless subspace of \(M_2(\mathbb C)\).
A parity estimate below bounds the conditioning of approximate numerical solutions at every odd intermediate dimension.

## Lifting the three witnessed tensors

Start from the three finite sums of generator balances for \(x_1\otimes z_2,x_2\otimes z_1,x_1\otimes z_1-x_2\otimes z_2\), where \(z_j=y_j^*\).
Use the two finite endpoint spaces and the [affine matrices of their first-translate relations](Yin_C_A0254_v1.md#the-original-group-ring-matrices).
Write \(\mathbf v=(v_1,\ldots,v_m)\), \(\mathbf w=(w_1,\ldots,w_n)^{\mathsf T}\) for the bases, with \(x_i=\mathbf v\alpha_i\), \(z_i=\beta_i\mathbf w\).
Columns of \(A\) give a complex basis of coefficient relations on the first list \(v_j,v_jg\), and rows of \(B\) give the analogous relations on \(w_j,gw_j\).
These choices have the two full increments in (1) by the [paired output-rank calculation](Yin_C_A0254_v1.md#numerical-labels-and-the-free-inner-rank-loss).

Choose a linear section of the first-list evaluation onto its complex span, assigning each \(v_j\) its constant coordinate column.
This gives a lift \(\lambda\) taking values in formal affine columns.
For \(v\) in the span of the \(v_j\), the list relation for \(vg\) gives
\[
       \lambda(vg)-\lambda(v)X_g=A(X)c(v,g)
\]
for a constant coefficient column \(c(v,g)\).
Indeed the two representations have equal evaluation in the vector space spanned by the list, and the entire complex kernel is used in forming \(A\).
Similarly a section \(\mu\) with constant values on the span of \(\mathbf w\) satisfies
\[
       \mu(gw)-X_g\mu(w)=d(g,w)B(X)
\]
for a constant row \(d(g,w)\).
Apply the bilinear map \((v',w')\mapsto\lambda(v')\mu(w')\) to each tensor identity.
Each balance \(vg\otimes w-v\otimes gw\) maps to
\[
             A(X)c(v,g)\mu(w)-\lambda(v)d(g,w)B(X).
\]
Here \(\lambda(v)\) and \(\mu(w)\) are both constant.
Summing gives \(C_\ell=A(X)U_\ell+V_\ell B(X)\) with constant matrices \(U_\ell,V_\ell\), for each \(\ell=12,21,0\).
Comparison of formal coefficients gives precisely the first test.

## Reconstructing scalar matrix units on the same group

Suppose the two tests hold, and evaluate on \(G\).
In the affiliated algebra let \(P=I-AA^\dagger\), \(Q=I-B^\dagger B\), where the dagger denotes Moore--Penrose inversion.
The projections and the matrix inverses used below have entries in the actual star-regular closure of \(\mathbb CG\), by [matrix regularity](Yin_C_A0250_v1.md#orthogonal-copies-up-to-a-prescribed-total-trace).
Write \(X_i'=P\alpha_i,\ Y_i'=\beta_i Q\), stack \(X_1',X_2'\) vertically into \(X\) and concatenate \(Y_1',Y_2'\) horizontally into \(Y\).
Orthogonal projection on the complement of the old image for the first enlarged matrix, and restriction to the old kernel for the second, give \(\operatorname{rk}_G X=\operatorname{rk}_G Y=1\) by (1).
Thus \(X^\dagger X=1,\ YY^\dagger=1\) in the affiliated module calculus.

Multiplication of the three constant identities by \(P,Q\) gives zero off-diagonal blocks and identical diagonal blocks in \(XY=\operatorname{diag}(D,D)\), where \(D=X_1'Y_1'\).
The affiliated image of \(XY\) is the image of \(X\), so \(XX^\dagger=\operatorname{diag}(H,H)\) with \(H=DD^\dagger\).
Its regular dimension is one, hence the regular rank of \(D\) is \(1/2\).
For the ordinary two-square units \(e_{ij}\), the affiliated scalars
\[
                 X^\dagger(e_{ij}\otimes H)X
\]
form a system of unital algebraic matrix units: in a product, \(XX^\dagger=I_2\otimes H\) acts as identity on both adjacent factors, and the sum on the diagonal is \(X^\dagger X=1\).
They lie in the scalar star-regular closure.
The [matrix-unit characterization](Yin_C_A0243_v2.md#statement) produces the simultaneous system on the given marking.

More generally, for \(C_\Lambda=\sum_{ij}\Lambda_{ij}\alpha_i\beta_j\) one has \(P C_\Lambda Q=(\Lambda_{11}+\Lambda_{22})D\).
If \(C_\Lambda\in\mathcal L\), this compression vanishes, giving \(\operatorname{tr}\Lambda=0\) since \(D\ne0\).
The reverse inclusion follows from the three coefficient identities by linearity.
In particular a single complex linear functional vanishing on \(\mathcal L\) and distinguishing the two diagonal anchor products excludes the proposed coefficient data regardless of their evaluated ranks.

## Odd-dimensional approximate evaluations

At arbitrary numerical labels of odd size \(d\), amplify constant matrices by \(I_d\).
Take contractions \(L,R\) of compatible rectangular sizes, set \(X_i'=L\alpha_i,\ Y_i'=\beta_i R\), and stack and concatenate to obtain \(X,Y\) as before.
Write \(\sigma_d\) for the \(d\)-th singular value with zeros appended.
The following Hilbert--Schmidt inequality holds even without prescribed pencils:
\[
 \|X_1'Y_2'\|_{\rm HS}^2+\|X_2'Y_1'\|_{\rm HS}^2
 +\tfrac12\|X_1'Y_1'-X_2'Y_2'\|_{\rm HS}^2
 \ \ge\ \tfrac12\sigma_d(X)^2\sigma_d(Y)^2 .
\]
Indeed the left side equals \(\|XY-\operatorname{diag}(D_0,D_0)\|_{\rm HS}^2\) for \(D_0=(X_1'Y_1'+X_2'Y_2')/2\).
The right side is zero unless \(X,Y\) have full intermediate rank, in which case \(XY\) has rank \(d\) and \(\sigma_d(XY)\ge\sigma_d(X)\sigma_d(Y)\) by restriction to \((\ker Y)^\perp\).
The two outer sizes of \(XY\) are even, so they are then at least \(d+1\).
The singular values in positions \(d,d+1\) of the repeated diagonal matrix coincide, say at \(t\).
The [rectangular singular-value perturbation inequality, Corollary 4.39, p. 47](../audits/literature/Mec19/readme.md) for the Euclidean gauge bounds the left side below by \((\sigma_d(XY)-t)^2+t^2\).
Minimizing in \(t\) proves the formula.

The maximum gauge in the same inequality bounds each singular-value change by the operator norm, so comparison at the same two positions gives \(\sigma_d(X)\sigma_d(Y)/2\le \|XY-\operatorname{diag}(D_0,D_0)\|_{\rm op}\).
For the actual constant solutions of the first test set \(c_\ell=\|U_\ell\|_{\rm op}+\|V_\ell\|_{\rm op}\).
If \(\|LA(T)\|,\|B(T)R\|\le\epsilon\), then \(\|L C_\ell R\|\le\epsilon c_\ell\) for each label \(\ell\) of the three equations.
Separating the two off-diagonal blocks from the two opposite diagonal errors gives the finite bound
\[
 \sigma_d(X)\sigma_d(Y)
 \le 2\epsilon\bigl(\max(c_{12},c_{21})+c_0/2\bigr).
\]
For example \(L\) and \(R\) can be the numerical projections onto the left and right singular subspaces of \(A(T),B(T)\) with singular values at most \(\epsilon\), respectively, including zero.
The numerical estimate alone supplies no transfer of a uniform positive lower singular bound from the regular group operators to an odd-dimensional evaluation.

## A first-translate obstruction to the diagonal difference

For the order-two cyclic marking take \(A(X)=B(X)=XI_2-H\) with \(H=\operatorname{diag}(1,-1)\), and use the standard coordinate columns and rows for \(\alpha_i,\beta_i\).
Then \(V=-U\) in the definition of \(\mathcal L\), so \(\mathcal L=\{UH-HU:U\in M_2(\mathbb C)\}\), the two-dimensional space of off-diagonal matrices.
At the actual order-two shift the two one-dimensional spectral projections are complementary.
Thus the two stacked regular rank increments in (1) both equal one, computed by \(X^\dagger X=YY^\dagger=1\) for the projected anchor stacks in the reconstruction above.
Both off-diagonal anchor tests pass, whereas \(\alpha_1\beta_1-\alpha_2\beta_2\) is independent of \(\mathcal L\).
The extra complex rank at this first translate is one.
This expresses the [cyclic commutator example](Yin_C_A0243_v1.md#off-diagonal-rank-one-boundaries-alone) in terms of the finite coefficient test.
For torsion-free groups, the two actual rank increments in (1) remain substantive conditions on the candidate pencils.

## Assessment history

### Decision affine-identities-on-the-four-anchor-products

| Field | Value |
| --- | --- |
| date | 2026-11-28T13:56 |
| status | proved |
| reason | The three tensor balances lift to constant coefficient identities. With the two regular rank increments they reconstruct the whole matrix system. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact finite data and both regular ranks in the original group. |
| argument | [Lifting the three witnessed tensors](#lifting-the-three-witnessed-tensors) | Constant lifts of the first translates and the three formal identities. |
| argument | [Reconstructing scalar matrix units on the same group](#reconstructing-scalar-matrix-units-on-the-same-group) | Recovery of unital scalar matrix units and the exact traceless subspace. |
| argument | [Odd-dimensional approximate evaluations](#odd-dimensional-approximate-evaluations) | Rectangular singular-value bounds at odd dimension. |
| argument | [A first-translate obstruction to the diagonal difference](#a-first-translate-obstruction-to-the-diagonal-difference) | First-order rank obstruction in the cyclic example. |
| dependency | [Statement](Yin_C_A0243_v2.md#statement) | The equivalence with unital matrix units on the same marking. |
| dependency | [Orthogonal copies up to a prescribed total trace](Yin_C_A0250_v1.md#orthogonal-copies-up-to-a-prescribed-total-trace) | Matrix regularity of the scalar star-regular closure. |
| dependency | [The original group-ring matrices](Yin_C_A0254_v1.md#the-original-group-ring-matrices) | The two finite local pencils and their coordinates. |
| dependency | [Numerical labels and the free inner rank loss](Yin_C_A0254_v1.md#numerical-labels-and-the-free-inner-rank-loss) | The two stacked regular rank increments. |
| review | [Affine identities on the four anchor products](../audits/reviews/Yin_R_A0246_v1.md#affine-identities-on-the-four-anchor-products) | Independent review of the fixed argument and its used interfaces. |

## Current assessment

[Selected decision](#decision-affine-identities-on-the-four-anchor-products)
