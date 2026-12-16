---
author: Yin
---

# Boundedly invertible pencils with a prescribed limiting logarithmic determinant per coordinate

On 16 December 2026 UTC I considered the [linear estimate of S49](../strategies/Yin_S_A0049.md#current-question-and-mechanism) for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
In [C461](Yin_C_A0461_v1.md#any-jump-and-an-injective-matrix-of-determinant-zero), adding free rows makes a matrix injective.
Here we impose a positive lower bound on a small spectral subspace by using distinct free letters in the individual entries.
Applying the rows only at one end of the [chain in C736](Yin_C_A0736_v1.md#eliminating-the-word-variables) lets us keep the determinant per coordinate.
The number of free rows can exceed the exact real nullity by a bounded amount.

## Statement

Use left convolution and the group trace summed on matrix diagonals, denoted by \(\operatorname{tr}\).
For a bounded matrix \(T\) put
\[
        \mathcal P_G(T)
        =\int_{(0,\infty)}\log t\,d\mu_{|T|}(t),
        \qquad \mu_{|T|}(E)=\operatorname{tr}\mathbf1_E(|T|).
\]
We omit zero throughout, including for the zero operator.
By a pencil on a finite symmetric set \(S\subset G\) we mean a matrix \(T=T_0+\sum_{s\in S} T_s s\) with integer scalar coefficient matrices.
The set need not generate \(G\).

For any square pencil \(T\) of size \(k\ge1\) there are square integral pencils \(Z_j\) of sizes \(k_j\to\infty\) on
\[
         S\cup\{u,u^{-1},v,v^{-1}\}
              \quad\text{in}\quad \widehat G=G*F(u,v)
\]
such that each \(Z_j\) has a bounded inverse in the regular representation and
\[
                 \lim_{j\to\infty}
                 \frac{\mathcal P_{\widehat G}(Z_j)}{k_j}
                    =\frac{\mathcal P_G(T)}{k}.                      \tag{1}
\]
This includes a limit of negative infinity.
The pencils can be taken with
\[
        \limsup_{j\to\infty}\frac{\|Z_j\|_{\ell^1}}{k_j}
                      \le\frac{\|T\|_{\ell^1}}{k}+2,               \tag{2}
\]
where the norm sums absolute coefficients over all entries.
No common inverse bound or inverse in the integral group ring is asserted.

Thus a lower bound \(-C k_j\) on just the boundedly invertible pencils on the enlarged set gives \(-Ck\) on all the original pencils with the same constant.
There is also the following reduction, separately for the class of all groups and that of torsion-free groups.

* A uniform bound \(\mathcal P_G(T)\ge-C\|T\|_{\ell^1}\) on all integral square matrices in the class is equivalent, allowing the constant to change, to a bound \(-C'k\) just on boundedly invertible integral matrices of size \(k\) in the class with sum of absolute coefficients at most three in every row and every column.

## A lower norm estimate using free letters

Let \(P\in M_b(\mathcal N(G))\) be an orthogonal projection of trace \(d\).
Adjoin \(rb\) free generators \(w_{ij}\) in a free product with \(G\), put \(V=(w_{ij})_{1\le i\le r,1\le j\le b}\) and use the regular Hilbert space of this product.
For every \(\xi\) in the range of \(P\),
\[
                       \|V\xi\|\ge
                       (\sqrt{r-1}-\sqrt d)\,\|\xi\|.               \tag{3}
\]

Indeed, for a free letter or its inverse \(w\) let \(E_w\) be the projection onto words beginning with \(w\) in reduced form, writing free syllables letter by letter.
Put \(L_w=\lambda(w)(1-E_{w^{-1}})\).
This is a partial isometry onto \(E_w\), and \(\lambda(w)=L_w+L_{w^{-1}}^*\) by separating the words on which left multiplication cancels the initial letter.
Write \(V=C+D^*\) with \(C_{ij}=L_{w_{ij}}\), \(D_{ji}=L_{w_{ij}^{-1}}\).
Orthogonality of the ranges gives
\[
          C^*C=\operatorname{diag}_j
                \left(rI-\sum_i E_{w_{ij}^{-1}}\right)\ge (r-1)I.
\]
For \(a\in\mathcal N(G)\) and any two of these inverse letters \(\alpha,\beta\),
\[
           L_\alpha^* a L_\beta
                       =\delta_{\alpha\beta}\tau_G(a)L_\alpha^*L_\alpha .
\]
In fact each nonidentity element of \(G\) puts a \(G\)-syllable in front of the initial free letter.
The identity follows for the von Neumann algebra by weak operator continuity.
Consequently \(D^* P D\) is diagonal with each block at most
\(\sum_j\tau_G(P_{jj})I=dI\).
Thus \(\|D^*P\|\le\sqrt d\), proving (3).

One may realize all these letters in \(F(u,v)\) as distinct conjugates \(u^i v u^{-i}\) with \(1\le i\le rb\).
They are free since a product of nonzero powers with adjacent indices distinct leaves a nonzero power of \(u\) between successive powers of \(v\).
Together with \(G\) they generate the indicated free product by reduced words.
Decomposition into right cosets preserves the trace, spectral calculus and the bound on the range of \(P\).

## Closing one end of a chain

First take a self-adjoint integral pencil \(Y\) of size \(a\) and nullity \(\nu\).
For \(N\ge1\) write \(Y_N=I_N\otimes Y\) and set
\[
       b=Na,\quad d=N\nu,\quad r=\lfloor d\rfloor+3,\quad
       F=I_h\otimes Y_N-J_h\otimes I_b,\quad
       W=(V,0,\ldots,0),\qquad B=F^*F+W^*W ,
                                                                    \tag{4}
\]
where \(J_h\) has ones on the first superdiagonal and zero elsewhere.
Here \(V\) is as in (3) with \(r\) rows and \(b\) columns.
We first hold \(N\) fixed.
The kernel of \(F\) consists exactly of vectors supported at the first position with value in \(\ker Y_N\), since the equations give \(x_j=Y_N^{j-1}x_1\) and \(Y_N^h x_1=0\).
Also
\[
                       \mathcal P(F)=hN\mathcal P_G(Y).             \tag{5}
\]
This is [C736 (6)](Yin_C_A0736_v1.md#eliminating-the-word-variables), using the shift on the kernel and the triangular logarithm on its orthogonal complement.
All subsequent traces use the inherited mass on corners, and we omit the subscript on the enlarged group.

For some \(\epsilon>0\) the projection \(P=\mathbf1_{[0,\epsilon]}(|Y_N|)\) has trace less than \(r-1\), by continuity from above.
Thus \(V\) is bounded below on its range by (3).
We claim \(B\) is boundedly invertible for every \(h\).
Otherwise there are unit vectors \(x\) with \(Fx\to0\) and \(Vx_1\to0\).
For this fixed \(h\) the equations give \(x_j-Y_N^{j-1}x_1\to0\) and \(Y_N^h x_1\to0\).
Since \(Y_N\) is self-adjoint, \(\|(1-P)x_1\|\le \epsilon^{-h}\|Y_N^h x_1\|\to0\).
It follows that \(VPx_1\to0\), hence \(Px_1\to0\), which contradicts the unit norm.

## The lower and upper logarithms

On \(K=\ker F\), \(W\) is bounded below by \(c=\sqrt{r-1}-\sqrt d>0\).
Split the domain as \(K\oplus K^\perp\).
The first diagonal block of \(B\) is \(W_K^*W_K\), where \(W_K=W|_K\).
Its Schur complement equals the restriction of \(F^*F\) to \(K^\perp\) plus
\[
       (W|_{K^\perp})^*
       \big(1-W_K(W_K^*W_K)^{-1}W_K^*\big)(W|_{K^\perp}).
\]
The middle factor is an orthogonal projection.
For \(K=0\) just omit the first block.
Using the [traced logarithm and multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and (5) gives
\[
                   \mathcal P(B)\ge 2d\log c +2hN\mathcal P_G(Y).   \tag{6}
\]
Indeed the shears in elimination have determinant one by [triangularity](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization).
The traced logarithm increases under positive order on a fixed support by the traced derivative along a line segment after adding \(\delta I\), followed by monotone convergence as \(\delta\downarrow0\).
This allows negative infinity on the right.

For the upper bound put \(\delta=\exp(-hR)\), \(R>0\), and \(D=F^*F+\delta I\).
Then
\[
 \begin{split}
  \mathcal P(B)
   &\le\operatorname{tr}\log(D+W^*W)\\
   &=\operatorname{tr}\log D+
                        \operatorname{tr}\log(I_r+WD^{-1}W^*)\\
   &\le\operatorname{tr}\log D+r\big(hR+\log(1+\|V\|^2)\big).       \tag{7}
 \end{split}
\]
The equality follows by factoring out \(D^{1/2}\) on both sides and using equality of the positive singular distributions of \(WD^{-1/2}\) and its adjoint.
The term on the \(r\) rows will cancel the kernel contribution up to the excess \(r-d\).

To evaluate \(D\) use spectral calculus for \(Y\), integrating the scalar function
\[
   f_{h,R}(y)=\frac1h\log\det
            \big((yI_h-J_h)^*(yI_h-J_h)+e^{-hR}I_h\big)
\]
against its trace spectral measure \(\mu_Y\) on the real line.
In particular \(\operatorname{tr}\log D=hN\int f_{h,R}\,d\mu_Y\).
At zero we have \(f_{h,R}(0)=-R+(1-1/h)\log(1+e^{-hR})\).
For \(|y|\ge e^{-R/4}\), the inverse of \(yI_h-J_h\) has norm at most \(h e^{hR/4}\) by its finite geometric series.
Hence
\[
         0\le f_{h,R}(y)-2\log|y|
                    \le \log(1+h^2 e^{-hR/2}).
\]
Everywhere on the spectrum \(f_{h,R}\le C_Y=\log((1+\|Y\|)^2+1)\).

Now set \(h=N^6\) and increase \(N\).
We have \(\|V\|\le\sqrt{rb}\), \(2\le r-d\le3\), and \(c\ge1/(\sqrt{r-1}+\sqrt d)\).
Thus the first term in (6) divided by \(2hN\) tends to zero.
For each fixed \(R\), (7) gives
\[
 \limsup_{N\to\infty}\frac{\mathcal P(B)}{hN}
  \le
 2\int_{|y|\ge e^{-R/4}}\log|y|\,d\mu_Y(y)
            +C_Y\,\mu_Y(0<|y|<e^{-R/4}).
\]
Here \(-R\nu\) and \(rR/N\) cancel in the limit.
Taking \(R\to\infty\) and using (6) proves
\[
                 \lim_{N\to\infty}\frac{\mathcal P(B)}{2hN}
                                     =\mathcal P_G(Y).             \tag{8}
\]
If the right side is negative infinity, the upper estimate alone suffices.

## Linearization and the coefficient count

Form the square matrix
\[
             Z=\begin{pmatrix}
                       0&F^*& W^*\\
                       F&-I_{hb}&0\\
                       W&0&-I_r
                \end{pmatrix}.
\]
The Schur complement at the negative identity is \(B\).
Thus \(Z\) has a bounded inverse and logarithm \(\mathcal P(B)\).
Only \(V,V^*\) still involve words in the two new generators.
Their total word length is \(O((rb)^2)=O_a(N^4)\) by the conjugates used in (3).
For each word introduce variables for its letters in order of application, each new equation declaring a variable equal to one letter times its input.
Replace the word in the original row by the last variable.
The auxiliary block is unit lower triangular, so the enlarged pencil has a bounded inverse and exactly the same logarithm by the two elimination shears.
There is no omitted-kernel correction since the matrices here are invertible.

The size is \(2hNa+r+O_a(N^4)\).
The coefficient count is at most
\[
           2hN\|Y\|_{\ell^1}+2(h-1)Na+hNa+r+O_a(N^4),
\]
including both off-diagonal word blocks and their new equations in the error.
After division by the size the upper limit is at most \(\|Y\|_{\ell^1}/a+3/2\).
The logarithm divided by the size tends to \(\mathcal P_G(Y)/a\) by (8).
Finally take \(Y=\left(\begin{smallmatrix}0&T\\T^*&0\end{smallmatrix}\right)\), \(a=2k\).
By polar decomposition its logarithm and coefficient count are twice those of \(T\).
Symmetry of \(S\) keeps every letter in the stated set.
This proves (1) and (2).

## Three terms per row and column

Both classes in the statement allow the free product used above.
For torsion-free inputs one can see this by cyclic reduction of a word in a free product.
The necessity of the restricted bound follows from \(\|T\|_{\ell^1}\le3k\) on the restricted matrices.

Conversely suppose the restricted bound holds with \(C'\ge0\).
For any boundedly invertible integral \(k\)-square matrix \(Z\) of coefficient count \(m\), one has \(m\ge k\).
Each row can be computed by successively adding signed translates, using at most one gate per term counted with multiplicity and allowing a zero second input.
The [copy equations of C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) give a square matrix of size at most \(2k+3m\le5m\) with the required row and column bounds.
Every use has a separate copy, and consecutive copies are equated, giving at most one defining term, one use and one further copy per variable.
The auxiliary equations again have a unit triangular pivot with Schur complement \(Z\).
Thus bounded invertibility and the logarithm are preserved.
It follows that \(\mathcal P(Z)\ge-5C'm\).

For any nonzero integral square \(T\), permute the nonzero rows and columns first and remove zero rows and columns, padding back to a square only of size \(k'\) equal to the larger of the two remaining counts.
This does not change the positive singular distribution, and \(k'\le\|T\|_{\ell^1}\).
Apply (1) and (2) to this smaller square matrix with \(S\) containing its letters and their inverses.
The bound on its approximants gives
\[
                  \mathcal P(T)\ge
                 -5C'(\|T\|_{\ell^1}+2k')\ge-15C'\|T\|_{\ell^1}.
\]
The zero case is immediate.
This reduction does not establish the restricted bound or a common spectral gap on its test matrices.

## Current assessment

[Selected decision](#decision-reviewed-invertible-limit)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-16T11:49 |
| status | open |
| reason | Check the free letter estimate for arbitrary projections, control of small spectrum at the first position, both logarithmic limits and bounded invertibility through linearization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximation (1)–(2) including infinite loss, transfer at the same rate and the equivalence for both classes. |
| argument | [Free letters](#a-lower-norm-estimate-using-free-letters) | Decomposition by initial cancellation, trace compression, (3) and the two-generator coding. |
| argument | [Chain](#closing-one-end-of-a-chain) | Nullity, (5) and the spectral cut proving a bounded inverse. |
| argument | [Logarithms](#the-lower-and-upper-logarithms) | Schur complement, regularization, the trace of the zero atom, and (6)–(8). |
| argument | [Linearization](#linearization-and-the-coefficient-count) | Preserving logarithms on invertible matrices, the size and coefficient estimates and the self-adjoint dilation. |
| argument | [Sparse test](#three-terms-per-row-and-column) | Equivalence of the bounds and the reduction of the ambient size. |
| dependency | [C736](Yin_C_A0736_v1.md#eliminating-the-word-variables) | Shift formula (6) on a self-adjoint operator including negative infinity. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant products and the traced derivative with the inherited trace. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Unit triangular factors and elimination. |
| dependency | [C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) | Copy and gate equations of size at most twice the input size plus three times the gate count. |

### Decision reviewed-invertible-limit

| Field | Value |
| --- | --- |
| date | 2026-12-16T11:58 |
| status | proved |
| reason | The added rows control a spectral cut at the first position. Their excess width above the trace of the kernel is bounded, so the atom correction vanishes after amplification at fixed truncation depth. This gives the exact rate even at infinite loss. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Approximation (1)–(2) including infinite loss, transfer at the same rate and the equivalence for both classes. |
| argument | [Free letters](#a-lower-norm-estimate-using-free-letters) | Decomposition by initial cancellation, trace compression, (3) and the two-generator coding. |
| argument | [Chain](#closing-one-end-of-a-chain) | Nullity, (5) and the spectral cut proving a bounded inverse. |
| argument | [Logarithms](#the-lower-and-upper-logarithms) | Schur complement, regularization, the trace of the zero atom, and (6)–(8). |
| argument | [Linearization](#linearization-and-the-coefficient-count) | Preserving logarithms on invertible matrices, the size and coefficient estimates and the self-adjoint dilation. |
| argument | [Sparse test](#three-terms-per-row-and-column) | Equivalence of the bounds and the reduction of the ambient size. |
| dependency | [C736](Yin_C_A0736_v1.md#eliminating-the-word-variables) | Shift formula (6) on a self-adjoint operator including negative infinity. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded determinant products and the traced derivative with the inherited trace. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Unit triangular factors and elimination. |
| dependency | [C482](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) | Copy and gate equations of size at most twice the input size plus three times the gate count. |
| review | [R725](../audits/reviews/Yin_R_A0725_v1.md#finding) | Independent review of (1)–(8), the bounded inverses, both limits and the sparse test in each class. |
