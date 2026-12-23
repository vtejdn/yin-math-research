---
author: Yin
---

# A quantitative logarithmic obstruction for the Heisenberg relation

The identity commutator \(AB-BA=I\) forces at least one divergent positive logarithm in a type \(\mathrm{II}_1\) factor by [Nayak, Corollary 5.3](../audits/literature/Nay20/readme.md#unaudited-discovery-overview).
[Thom and Wang](../audits/literature/TW26/readme.md#unaudited-discovery-overview) construct such commutators.
We give a lower bound at **every sufficiently large cutoff** and an algebraic version in division rings.
The key is a single determinant for many integer shifts of \(AB\).
The two product orders give disjoint lists of shifts, and only one row of the whole determinant has to be regularized.

I developed these estimates on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They give another sufficient condition for failure of the torsion-free bounds via [C1325](Yin_C_A1325_v1.md#a-product-identity).
Existence in the rational regular closure of a group is not assumed to follow from existence in the whole affiliated algebra.

## Statement

### Ordered determinant classes

Use a division ring \(D\) with involution satisfying
\[
                        1+\sum_j u_j^*u_j\ne0
\]
for every finite list.
Use the rationalized multiplicative classes, cone order, Dieudonné determinant classes and \(e_2=[2]\) of [C1324](Yin_C_A1324_v1.md#scalar-classes).
Let \(A,B\) be square matrices of the same size \(l\ge1\) over \(D\) with
\[
                              AB-BA=I.                              \tag{1}
\]
Then for every positive integer \(m\),
\[
         [I+A^*A]+[I+B^*B]\ \ge\ (m/2-5)l e_2 .                    \tag{2}
\]
Thus for any scalar representative \(a\in D^\times\) of the product of those two determinants, \(\lambda_D(a)=+\infty\) in [C1325 (1)](Yin_C_A1325_v1.md#a-product-identity).
This uses no real-valued functional or operator representation.

### Tracial algebras

In a finite von Neumann algebra with a faithful normal tracial state, suppose (1) holds in the affiliated algebra, with no moment assumptions.
Use normalized traces on matrix amplifications.
Put
\[
        J_R(X)=\tau\min(R,\log^+|X|),\qquad \log^+0=0.
\]
With an absolute constant \(C\), for \(R\ge3\),
\[
                  J_R(A)+J_R(B)
                       \ \ge\ \tfrac14\log(R/\log R)-C.             \tag{3}
\]
This holds as well after replacing \(A,B\) by \(sA,s^{-1}B\) for any nonzero scalar \(s\), even one depending on \(R\).

Consequently, if (1) holds for a pair of finite square matrices over the actual rational regular closure of a group \(G\), there is an integral square matrix \(W\) over \(G\) with
\[
    \int_{(0,1)}\min(R,-\log t)\,d\operatorname{Tr}_G
              \mathbf1_{[0,t]}(|W|)
                     \ \ge\ \tfrac14\log(R/\log R)-C                \tag{4}
\]
for the summed trace.
This omits zero and implies \(\mathcal P_G(W)=-\infty\).
Neither rank integrality nor torsion-freeness is required for this implication.

## Argument

### Two logarithmic costs

We use the same matrix calculations in two settings.

* Over \(D\) use the classes above.
  Compare hermitian matrices by \(U\preceq V\) when \(V-U\) is a sum of hermitian squares, allowing rectangular factors.
  For invertible Gram matrices this implies \([U]\le[V]\) by [C1324 (7)](Yin_C_A1324_v1.md#positive-matrices-and-bounded-matrices).
  Inverses of such matrices are Gram matrices by congruence.
* In the tracial calculation start with bounded matrices.
  On bounded invertibles write \([U]=\tau\log|U|\), using summed trace on new blocks over the original tracial state.
  Use ordinary positive order, [bounded logarithmic multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and trace monotonicity as in [C1332](Yin_C_A1332_v1.md#subadditivity-and-rectangles).
  In this setting count a matrix amplification on which (1) is imposed as the original algebra with its state.

In both settings the brackets add under products and direct sums.
A block shear has zero class, also for the logarithmic trace because it is conjugate to its inverse.
Thus elimination gives \([I+UV]=[I+VU]\) whenever one, hence both, of these block pivots is invertible.
Write \(e=[2I]\) for the size of \(A\), so \(e=l e_2\) in the first case and \(e=\log 2\) in the second.

For a positive rational \(\epsilon<1\) set
\[
 h(X)=[I+X^*X],\qquad
 c(X)=h(X)-h(\epsilon X),\qquad
 b(X)=h(X)-[X^*X+\epsilon^2 I].
\]
Both \(c,b\) are nonnegative, and \(b(X)=c(X^{-1})\) for invertible \(X\) by congruence.
We have
\[
              h(XY)\le h(X)+h(Y),\qquad
              c(XY)\le c(X)+c(Y).                                  \tag{5}
\]

Here are details valid also over the division ring.
Put \(t=\epsilon^2\).
The function on Gram matrices
\[
                    F(M)=[I+M]-[I+tM]
\]
is increasing.
Indeed take the class of
\[
       (I+M)(I+tM)^{-1}
           =I+(1-t)M(I+tM)^{-1}
           =t^{-1}I-(t^{-1}-1)(I+tM)^{-1}.
\]
The middle expression is an invertible Gram matrix since \(M(I+tM)^{-1}\) is the congruence of \(M+tM^2\) by \((I+tM)^{-1}\).
Inversion reverses the order on invertible Gram matrices.
For example \(P^{-1}-(P+H)^{-1}\) is the congruence of \(H+HP^{-1}H\) by \((P+H)^{-1}\) when \(H\) is a Gram matrix.

Let \(M=Y^*Y\) and set \(D_s=Y(I+sM)^{-1}Y^*\) for \(s=1,t\).
Then \(D_1\preceq D_t\), and \(D_1=I-(I+YY^*)^{-1}\preceq I\).
By monotonicity,
\[
 \begin{split}
       c(XY)-c(Y)
          &\le F(M+Y^*X^*XY)-F(M)\\
          &=[I+X D_1 X^*]-[I+tX D_t X^*]\\
          &\le F(X D_1 X^*)\le F(XX^*)=c(X).
 \end{split}
\]
The equality on the second line uses the two orders of the block pivots after removing \(I+sM\).
Keeping the first bracket alone in the corresponding calculation for \(h\) gives
\(h(XY)-h(Y)\le[I+X D_1 X^*]\le h(X)\).
This proves (5).

### One row for all the shifts

Take an integer \(n\ge2\), \(N=2n\), and the \(N\) numbers \(u_j=j/n\), \(1-n\le j\le n\).
For a matrix \(Z\) of the original size put \(D_j=Z/n-u_j I\).
We claim
\[
          \sum_j [D_j^*D_j+\epsilon^2 I]
                     \ \ge\ [\epsilon^2 I]-7N e.                    \tag{6}
\]
There is no bound required on the size of \(Z\) in operator norm in the bounded tracial case.

For the counting measure on the nodes choose the monic orthogonal polynomials \(p_k\) of degrees \(0\le k<N\) by rational elimination, and let \(d_k=\sum_j p_k(u_j)^2\).
They have rational coefficients and \(d_k>0\) since the nodes are distinct.
Write \(V_k=(p_k(u_j))_j\) for the corresponding block row with scalar identity blocks, and \(V\) for the square stack of these rows.
Thus \(VV^*=\operatorname{diag}(d_k I)\).
Write \(D_0'\) for the block diagonal with entries \(D_j\).
Use the square matrix \(W_0\) of rows
\[
                       \epsilon V_0,\quad
                       V_0 D_0',\ \ldots,\ V_{N-2}D_0'.
\]
Weight their squared lengths respectively by \(1/d_0,1/d_0,\ldots,1/d_{N-2}\), writing \(L\) for this block diagonal weight.
Then
\[
               W_0^* L W_0\preceq (D_0')^*D_0'+\epsilon^2 I .
\]
Indeed \(\sum_k V_k^* V_k/d_k=I\) and only the indicated rows from the two sums have been kept.
The positive rational weights are sums of rational squares.

Since \(u p_k(u)\) is \(p_{k+1}(u)\) plus a combination of the earlier polynomials, \(V_k D_0'\) is \(-V_{k+1}\) plus left multiples of \(V_0,\ldots,V_k\).
Hence \(W_0\) is the product of a lower triangular matrix of diagonal \(\epsilon I,-I,\ldots,-I\) and \(V\).
It is invertible, and elimination and \(VV^*\) give
\[
                       [W_0^*L W_0]
                           =[\epsilon^2 I]+[(d_{N-1}/d_0) I].
\]
The lower bound on this last ratio loses only an exponential in \(N\).
Indeed the leading coefficient formula by interpolation at the \(N\) nodes gives
\[
       1\le \max_j |p_{N-1}(u_j)|
                \frac{(2n)^{N-1}}{(N-1)!}
           \le 6^{N-1}\max_j |p_{N-1}(u_j)|.
\]
The sum of the reciprocal absolute products of the differences at each node gives the factorial expression by the binomial theorem.
For the last inequality use \(k!\ge(k/\exp(1))^k\), by integration of \(\log x\), and \(2n/(N-1)\le2\).
Since \(d_0=N\), we have \(d_{N-1}/d_0\ge 2^{-7N}\).
This proves (6).
As \(I+D_j^*D_j\preceq4(I+Z^*Z)\) by the square of a sum and \(|u_j|\le1\), we obtain
\[
                \sum_j b(D_j)\le N h(Z)+9N e-[\epsilon^2 I].       \tag{7}
\]

### Affiliated inputs

For arbitrary affiliated \(X\) the tracial \(c,b\) are the integrals of the bounded scalar functions
\[
           \log\frac{1+s^2}{1+\epsilon^2s^2},\qquad
           \log\frac{1+s^2}{s^2+\epsilon^2}
\]
of its singular values.
Thus they are defined without subtracting two infinite integrals.
Set \(R=-\log\epsilon\).
The functions are monotone in opposite directions and take values in \([0,2R]\).
Each integral changes by at most \(2R\) times the rank of the change in \(X\), by [the tail comparison of C1192 (5)](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) and integration of level sets.
Replacing the inputs by bounded spectral truncations changes the product by rank at most the sum of the two discarded masses.
This extends the second inequality of (5) to all affiliated inputs.
Also \(b(X)=c(X^{-1})\) for an affiliated unit by reflection of the logarithmic singular law.

For (7) replace \(Z\) by \(Z'=Z\mathbf1_{[0,\exp(R)]}(|Z|)\).
If the discarded mass is \(p\), restoring the original shifts increases the left side by at most \(2NRp\).
In the other direction
\[
                           h(Z')\le c(Z)+e-2Rp.
\]
Below the cutoff the cost removed from \(h\) in defining \(c\) is at most \(\log 2\).
Above the cutoff \(c\) has integrand at least \(2R-\log2\), while \(h(Z')\) has integrand zero there.
Substitution in (7) gives for all affiliated inputs
\[
                    \sum_j b(D_j)\le N c(Z)+10N e+2R .             \tag{8}
\]

### The two orders

Both \(A\) and \(B\) in (1) are units, in either setting.
For instance if the kernel of \(A\) has dimension \(\delta>0\), its images under \(I,B,\ldots,B^j\) are in direct sum and each has dimension \(\delta\).
Indeed \(A B^k v=k B^{k-1}v\) on this kernel, so applying \(A^k\) extracts \(k!v\) from a relation of highest degree \(k\).
This contradicts finite dimension for large \(j\).
Use right vector spaces over the division ring or [right modules on affiliated columns](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut).
In the latter case the block map from the separate kernel projections is injective there, so its initial and final support traces agree, giving the same dimension bound.
Zero kernel implies invertibility by finiteness.
Interchanging \(B,-A\) gives the other assertion.

Put \(Z=AB\), so \(BA=Z-I\), \(AZ=(Z+I)A\), \(BZ=(Z-I)B\).
Then
\[
     A^nB^n=\prod_{j=1-n}^{0}(Z-jI),\qquad
     B^nA^n=\prod_{j=1}^{n}(Z-jI).                                  \tag{9}
\]
The formulas follow by moving \(A\) or \(B\) through the previous polynomial.
All these shifts are units since they are conjugate to \(Z\).
Thus \(n^n I\) is the product of \(A^nB^n\) and the inverses of the first list of \(D_j\), and also the product of \(B^nA^n\) and the inverses of the second list.
Applying (5) and adding gives
\[
          2c(n^n I)\le N(c(A)+c(B))+\sum_j b(D_j).                 \tag{10}
\]

Set \(\epsilon=n^{-n}\), giving \(c(n^n I)\ge2n[nI]-e\).
Over \(D\) put \(H=h(A)+h(B)\).
By (5), \(h(Z)\le H\), and \(c(A)+c(B)\le H\) by positivity.
By (7) and (10),
\[
                 4n[nI]-2e\le 2N H+9N e+2n[nI].
\]
This gives \(H\ge \tfrac12[nI]-5e\).
Take \(n=2^m\) to obtain (2).
For the representative \(a\), \([a^*a]=2H\) since \(H\) is symmetric under involution.
The [product identity interpretation in C1325 (6)](Yin_C_A1325_v1.md#extracting-a-positive-functional-at-one-element) gives the asserted infinite supremum.

In the tracial setting \(R=n\log n\).
Now use \(c(Z)\le c(A)+c(B)\), (8) and (10) to obtain
\[
                     4R-2e\le 2N(c(A)+c(B))+10N e+2R.
\]
The scalar function defining \(c\) differs from \(2\min(R,\log^+s)\) by at most \(\log 2\).
Thus \(J_R(A)+J_R(B)\ge \tfrac14\log n-O(1)\).
For arbitrary large \(R\) use \(n=\lfloor R/\log R\rfloor\) and monotonicity of \(J_R\), proving (3).
The rescaled pair still satisfies (1).

Finally for each of the two matrices over the rational regular closure take the [integral test for its upper singular tail in C516 (1)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails).
At threshold \(\exp(t)\) the positive cutoff in this test is \((1+\exp(2t))^{-1/2}\le \exp(-t)\).
Sum the tests directly and pad by zeros to a square.
Integration for \(0<t<R\) gives (4), since the summed tails dominate the normalized tails.
This proves all assertions.

## Current assessment

[Selected decision](#decision-reviewed-heisenberg-cost)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T00:25 |
| status | open |
| reason | The ordered obstruction and the tracial growth estimate await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4), matrices over division rings and arbitrary affiliated inputs, including rescaling. |
| argument | [Argument](#argument) | Equations (5)–(10), positive order and two determinants, orthogonal polynomial calculation, truncation and the integral test. |
| dependency | [C1324](Yin_C_A1324_v1.md#positive-matrices-and-bounded-matrices) | Gram order and monotonicity on invertible matrices in the rationalized multiplicative classes. |
| dependency | [C1325](Yin_C_A1325_v1.md#extracting-a-positive-functional-at-one-element) | Product supremum as a lower comparison for a scalar class. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Logarithmic multiplicativity for bounded invertibles. |
| dependency | [C1332](Yin_C_A1332_v1.md#subadditivity-and-rectangles) | Monotonicity of the trace logarithm. |
| dependency | [C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Comparing tails by the rank of the difference. |
| dependency | [C398](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) | Kernels on affiliated columns, rank and support conventions. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | One integral matrix per upper singular tail. |
| support | [Nay20](../audits/literature/Nay20/readme.md#unaudited-discovery-overview) | Prior qualitative obstruction in a type II factor, arXiv v3 p. 21. |
| support | [TW26](../audits/literature/TW26/readme.md#unaudited-discovery-overview) | Existence in the affiliated algebra, arXiv v3, Theorem 3.2 and Corollary C. |

### Decision reviewed-heisenberg-cost

| Field | Value |
| --- | --- |
| date | 2026-12-23T00:31 |
| status | proved |
| reason | I accept both determinant arguments, including the comparison by one regularizing row across the full list and the exact cancellation of the rank error at the upper cutoff. The existence results concern the ambient affiliated algebra only. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(4), matrices over division rings and arbitrary affiliated inputs, including rescaling. |
| argument | [Argument](#argument) | Equations (5)–(10), positive order and two determinants, orthogonal polynomial calculation, truncation and the integral test. |
| dependency | [C1324](Yin_C_A1324_v1.md#positive-matrices-and-bounded-matrices) | Gram order and monotonicity on invertible matrices in the rationalized multiplicative classes. |
| dependency | [C1325](Yin_C_A1325_v1.md#extracting-a-positive-functional-at-one-element) | Product supremum as a lower comparison for a scalar class. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Logarithmic multiplicativity for bounded invertibles. |
| dependency | [C1332](Yin_C_A1332_v1.md#subadditivity-and-rectangles) | Monotonicity of the trace logarithm. |
| dependency | [C1192](Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Comparing tails by the rank of the difference. |
| dependency | [C398](Yin_C_A0398_v1.md#factoring-a-matrix-across-a-cut) | Kernels on affiliated columns, rank and support conventions. |
| dependency | [C516](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | One integral matrix per upper singular tail. |
| support | [Nay20](../audits/literature/Nay20/readme.md#unaudited-discovery-overview) | Prior qualitative obstruction in a type II factor, arXiv v3 p. 21. |
| support | [TW26](../audits/literature/TW26/readme.md#unaudited-discovery-overview) | Existence in the affiliated algebra, arXiv v3, Theorem 3.2 and Corollary C. |
| review | [R1288](../audits/reviews/Yin_R_A1288_v1.md#finding) | Independent check of all statements and proof steps, including the clarified notation, arithmetic class comparison and the uniform constants. |
