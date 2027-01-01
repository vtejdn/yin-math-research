---
author: Yin
---

# Exact Brown radius thresholds for an integral matrix with a prescribed diagonal change

On 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), I sought a test on integral matrices for the collapse of the Brown law of an injective scalar in the regular closure.
A nested list of positive matrices realizes the entire omitted logarithm with no kernel dimension supplied.
The determinant ratios telescope before passage to any unbounded inverse.
One construction reads the threshold at the outer Brown radius.
Another uses just one moving coefficient and a fixed open disk.
Both work for each input and with the original uniformity in size and coefficient sum.

## Statement

### Original input and threshold

Take any discrete group \(G\), integers \(k,b\ge1\) and a nonzero \(B\in M_k(\mathbb ZG)\) with total absolute coefficient sum at most \(b\).
Use left convolution, regular probability trace summed on matrix diagonals \(\mathrm t\), full logarithm \(\ell\) including any kernel at \(-\infty\), and \(\mathcal P_G\) omitting zero singular values.
For a bounded matrix \(T\) write \(\mu_T\) for the Brown measure of mass its size and \(\rho(T)=\max\{|z|:z\in\operatorname{supp}\mu_T\}\).
Write
\[
  H=B^*B,\qquad K=b^4+b^2,\qquad
  E(B)=\exp\left(\mathrm t\log(I+H)-2\mathcal P_G(B)\right)
                                                        \in[1,\infty]. \tag{1}
\]
The case \(B=0\) has zero omitted logarithm and can be omitted from all the tests.
Use the restricted wreath product
\[
                J=G\wr\mathbb Z=\left(\bigoplus_{\mathbb Z}G\right)
                                      \rtimes\langle u\rangle
\]
where \(u\) shifts the sites by one.
Use the original group at site zero.
In particular \(J\) is torsion-free if \(G\) is, by projection of any torsion element to the infinite cyclic quotient and then to the sites.

For the coordinate columns \(e_i\) set
\[
    b_i=B^*e_i,\qquad C_0=H^2,\qquad
    C_i=C_{i-1}+b_i b_i^*\quad(1\le i\le k).
\]
Thus \(C_k=H^2+H\), and \(0\le C_i\le K I\).
For \(w\) outside the segment \([-K,0]\) put
\[
       \Phi(w)=\int\log\left|\frac{w+x^2+x}{w+x^2}\right|\,d\mu_H(x).
                                                                         \tag{2}
\]
The measure here is the ordinary spectral measure.
The integrand is zero for \(x=0\), and \(\Phi(0+)=\log E(B)\).

### A matrix of size \(k^2+1\)

For each integer \(m\ge K\) use the following integral matrix \(T_m\) over \(J\).
For input blocks \(x_i\) of width \(k\), \(1\le i\le k\), and a last scalar \(t\), put \(y_0=t,\ y_i=t+\sum_{j=1}^i b_j^* x_j\).
The outputs are
\[
        (mI-C_{i-1})x_i+b_i y_{i-1}\quad(1\le i\le k),
                             \qquad u y_k .                            \tag{3}
\]
Only the addition of \(m\) times a fixed diagonal projection varies.
All positive power traces agree with those of the positive matrix \(\operatorname{diag}(mI-C_0,\ldots,mI-C_{k-1},0)\).
Then
\[
                \boxed{\quad \rho(T_m)\le m
                         \quad\Longleftrightarrow\quad m\ge E(B).\quad} \tag{4}
\]
If \(m<E(B)\), the radius is the unique \(r>m\) solving \(\log r=\Phi(r-m)\), and the positive real point \(r\) belongs to the Brown support.
At every \(|z|>m\) the matrix \(zI-T_m\) is injective with finite full logarithm, even on this part of the Brown support.

### A single moving integer coefficient

Set
\[
      M=4(2+K)^2,\qquad S_0=2(M+1)(1+K)^k .
\]
There are integral square matrices \(X_s=X_0-s u E_{11}\) over \(J\) of size \(1+\sum_{i=1}^k(k+i)\), where \(E_{11}\) selects one diagonal entry.
Here \(X_0\) is over the base copy of \(G\), and all positive power traces of \(X_s\) agree with those of \(X_0\).
For every integer \(s\ge S_0\), \(I+X_s\) has a bounded inverse with norm bounded computably in \(k,b\) alone.
The following are equivalent.
\[
 \begin{split}
      &s<M E(B),\\
      &\operatorname{supp}\mu_{X_s}\cap(-1,0)\ne\varnothing,\\
      &\operatorname{supp}\mu_{X_s}\cap\{z:|1+z|<1\}\ne\varnothing,\\
      &\rho((I+X_s)^{-1})>1 .                                          \tag{5}
 \end{split}
\]
In this case there is exactly one point on that open real segment, namely \(-w\) where \(0<w<1\) solves \(\log s=\log(M+w)+\Phi(w)\).
All \(X_s+wI\) with \(\operatorname{Re}w>0\) are injective with finite full logarithm.

### The two original quantifiers

In both constructions the sizes and all coefficients before the displayed parameter terms admit computable bounds in \(k,b\), and the templates use bounded length words in the original labels and the new shift.
For one given \(B\), finiteness of the omitted logarithm is equivalent to containment in (4) for some allowed \(m\), equivalently all sufficiently large \(m\).
It is also equivalent to absence of the intersection in (5) for some \(s\ge S_0\), equivalently all sufficiently large \(s\).
The same equivalences hold with a common threshold for all inputs of the given complexity, over all groups, over torsion-free groups or over one fixed group of original inputs.
Explicit bounds transfer in both directions.
For a fixed original group the tests take place on its one fixed wreath product.
A fixed template among the original inputs produces a fixed template with the indicated integer parameter in each test.

### A scalar on the same wreath product

Let \(D_i=[H,-B^*U_i]\) where \(U_i\) is the inclusion of the first \(i\) coordinates into \(k\), with \(D_0=H\).
For \(1\le i\le k\), write \(v_i\) for the last coordinate column of the block of length \(k+i\).
Set
\[
            p_i=v_i^*\pi_{\ker D_i}v_i,\qquad
            Y=u p_k\cdots p_1 .
\]
Each \(p_i\) is an injective positive contraction.
The scalar \(Y\) is an injective contraction in the actual star-regular closure of \(\mathbb QJ\) in the affiliated algebra, with Brown probability uniform on the circle of radius \(E(B)^{-1}\), using the point mass at zero for infinite \(E(B)\).
In particular its Brown mass at zero is either zero or one and detects individual divergence exactly.
The tests (4) and (5) use integral matrices and do not require representing these projections by integral coefficients.

## Argument

### A weight at one site

We record the scalar calculation needed for both constructions.
Compare the independent sites of [C1220](Yin_C_A1220_v1.md#a-single-lamp) and the stationary weights in [C1789](Yin_C_A1789_v1.md#statement).
For any bounded scalar \(a\in\mathcal N(G)\) at site zero, the Brown probability of \(u a\) in \(\mathcal N(J)\) is uniform on the circle of radius \(\exp\ell_G(a)\).
The value zero is allowed for the radius.
Indeed twisting by a unitary character of the shift quotient preserves the trace and rotates \(u a\) by an arbitrary phase.
Hence the Brown measure is rotation invariant by its logarithmic potential.
Up to a unitary factor \((ua)^n\) is the product of \(n\) copies of \(a\) at distinct sites.
The factors and their adjoints commute across sites, so the modulus of this product is the product of the moduli.
The laws of the latter factors are independent in their joint spectral measure by the direct sum of the groups and the regular trace.

Thus the logarithm of \(|(ua)^n|^{1/n}\) has the distribution of the mean of \(n\) independent copies of \(\log|a|\).
If the mean is finite these averages converge to it in probability by truncating below, using the variance bound for bounded variables and the first moment bound on the truncation error.
For mean \(-\infty\), use the same upper truncations of the negative part to bound the averages from above by quantities converging to arbitrarily negative numbers.
The case \(a=0\) is immediate.
The [singular root limit of C1505](Yin_C_A1505_v1.md#statement) now gives the claimed radius.
In particular, for \(z\ne0\),
\[
                \ell_J(z-u a)=\max\{\log|z|,\ell_G(a)\}.              \tag{6}
\]
This follows by the [circle formula in C2426](Yin_C_A2426_v1.md#logarithms-on-the-translates), also at equality of the radii.

Throughout we use the [logarithmic ring and determinant multiplication](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) and the [Brown potential formula of Haagerup and Schultz](../audits/literature/HS07/Yin_U002.md#hs07-u002), rescaling by matrix size.
Block shears have logarithm zero by conjugation to their inverses, and triangular block determinants use the summed logarithms of the diagonal blocks.
The block eliminations below have bounded pivots with bounded inverses at each evaluation where they are used.
For a bounded matrix the full logarithm of its translate is a logarithmic potential with distributional Laplacian \(2\pi\) times the Brown measure.
In particular harmonicity on an open set excludes Brown support there.
Conversely a corner along a line in a continuous potential forces the point into the support.
Indeed off the support the integral against the compactly supported measure is smooth and harmonic, by the local positive distance from its support.

### Telescoping the positive increments

In any formula below we suppress identity factors in scalar shifts of operators.
For \(w\notin[-K,0]\) set
\[
             g_i(w)=1+b_i^*(w+C_{i-1})^{-1}b_i .
\]
Use either diagonal pivot in
\[
                \begin{pmatrix}
                    w+C_{i-1} & b_i\\
                    -b_i^* & 1
                \end{pmatrix}.
\]
The two Schur complements are \(g_i(w)\) and \(w+C_i\), respectively.
Since both \(w+C_i\) and \(w+C_{i-1}\) are invertible, so is \(g_i(w)\).
Consequently
\[
             \ell_G(g_k(w)\cdots g_1(w))
                =\ell_G(w+C_k)-\ell_G(w+C_0)=\Phi(w).                \tag{7}
\]
All these functions of \(w\) on the right are harmonic off the segment by spectral integration.
At positive real \(w\) the integrand in (2) is \(\log(1+x/(w+x^2))\).
It increases as \(w\downarrow0\) to \(\log(1+1/x)\) for positive \(x\), and stays zero for \(x=0\).
Monotone convergence and the singular square \(H=B^*B\) give
\[
           \Phi(0+)=\int_{x>0}\log(1+1/x)\,d\mu_H(x)
                =\mathrm t\log(I+H)-2\mathcal P_G(B).
\]
Thus (7) charges precisely the desired loss at the endpoint without subtracting two infinite logarithms.

### The outer radius

For \(|z|>m\) put \(w=z-m\), outside \([-K,0]\).
In \(zI-T_m\) the first \(k\) rows of blocks have a lower triangular pivot with diagonal \(w+C_{i-1}\).
Solving these rows at zero output gives
\[
               x_i=(w+C_{i-1})^{-1}b_i y_{i-1},
                    \qquad y_i=g_i(w)y_{i-1}.
\]
Hence the last Schur complement is \(z-u g_k(w)\cdots g_1(w)\).
By (6) and (7),
\[
         \ell_J(zI-T_m)=
           \sum_{i=1}^k\ell_G(w+C_{i-1})+\max\{\log|z|,\Phi(w)\}.       \tag{8}
\]
In particular the full logarithm is finite even on the locus of equality, hence the matrix is injective there as elsewhere in the exterior.

For \(r=|z|>m\) and \(0\le x\le b^2\), use \(x^2\le m\) to get
\[
    |z-m+x^2|\ge r-m+x^2,\qquad
    \left|1+\frac{x}{z-m+x^2}\right|\le1+\frac{x}{r-m+x^2}.
\]
Thus \(\Phi(z-m)\le\Phi(r-m)\), with equality at the positive real point.
If \(m\ge E(B)\), then \(\log r>\Phi(r-m)\) in the exterior, and (8) is harmonic throughout it.
If \(m<E(B)\), the function \(\log r-\Phi(r-m)\) is strictly increasing with positive derivative from a negative limit to \(+\infty\).
At its unique zero the maximum in (8) has a corner on the real axis, while outside the circle through that zero (8) is harmonic.
This proves the exact radius assertion and (4).

Every term in a power trace using the last row in (3) has strictly positive shift degree and contributes zero.
The remaining diagonal trace uses the powers of the lower triangular part, which gives the claim about all positive power traces.
In particular these traces alone, even at all orders, read only positive matrices of norm at most \(m\).

### The reciprocal product and the scalar at the limit

Set \(A_i=D_i^*D_i\), of order \(k+i\).
Then \(D_iD_i^*=C_i\), and deleting the last row and column of \(A_i\) gives \(A_{i-1}\).
Write
\[
           \chi_i(w)=v_i^*(w+A_i)^{-1}v_i .
\]
This is a scalar operator over \(G\).
It is invertible off the segment by taking \(w+A_{i-1}\) as a pivot, since the inverse of the resulting Schur complement is precisely \(\chi_i(w)\).
Thus
\[
 \begin{split}
     \ell_G(\chi_i(w))&=\ell_G(w+A_{i-1})-\ell_G(w+A_i),\\
     \ell_G(w+A_i)&=i\log|w|+\ell_G(w+C_i),\\
     \ell_G(w^k\chi_k(w)\cdots\chi_1(w))&=-\Phi(w).                   \tag{9}
 \end{split}
\]
The middle equality uses equality of the positive spectral laws under the two Gram products and the dimension difference \(i\) at zero.

For real \(w\downarrow0\), \(w\chi_i(w)\) decreases strongly to \(p_i\) by spectral calculus.
The projection in its definition is \(I-D_i^\dagger D_i\), so its entries lie in the regular closure by the [matrix regularity in JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) as in [C516](Yin_C_A0516_v1.md#scalar-and-matrix-logarithms).
Each \(p_i\) is injective.
Indeed, in the affiliated algebra the column consisting of \(B^\dagger e_i\) and the last coordinate vector of length \(i\) solves \(D_i x=0\), since \(H B^\dagger=B^*\).
It has last coordinate one.
Hence \(v_i^*\pi_{\ker D_i}\) has a right inverse and its product with its adjoint has full support.

For clarity the logarithms also decrease to \(\ell_G(p_i)\).
For a decreasing sequence of positive contractions the integrals of the continuous functions \(\log\max(\epsilon,t)\) decrease by the spectral dimension comparison.
Indeed order gives stochastic order on spectral laws, by intersecting the upper spectral space of the smaller operator with the lower spectral space of the larger one if the upper trace were greater.
Strong convergence on bounded sets gives convergence of these continuous trace integrals, by polynomial approximation and the regular trace formula.
Taking the infimum also over \(\epsilon>0\) gives the assertion.
Thus (9) yields \(\ell_G(p_k\cdots p_1)=-\Phi(0+)\) by multiplicativity, including infinite loss.
Products of these injective operators stay injective.
Applying the one-site calculation gives the assertion about \(Y\).

### Producing one moving entry

Use the blocks of \(A_i\) for \(1\le i\le k\), preceded by one auxiliary scalar block.
Let \(v_0\) be its basis vector, and view each \(v_i\) as a column in the whole space with zeros outside its own block.
Set
\[
   L=I-\sum_{i=1}^k v_i v_{i-1}^*,\qquad
   J_s=\operatorname{diag}(M,A_1,\ldots,A_k)-s v_0 u v_k^* .
\]
Then \(L^{-1}\) is integral triangular, given by a finite geometric sum.
Let \(R\) have first column \(L^{-1}v_0=\sum_{i=0}^k v_i\), followed by every standard column other than \(v_k\) in a fixed order.
It is an integral unimodular matrix, since the first column has coefficient one on the missing vector.
Thus
\[
                    X_s=R^{-1}L^{-1}J_sR=X_0-s u E_{11}.
\]
The shift degree again gives equality of the positive power traces.

For \(\operatorname{Re}w>0\), \(\ell_J(w+X_s)=\ell_J(J_s+wL)\).
Eliminate the last \(k\) blocks using their lower triangular pivot with diagonal \(w+A_i\).
Starting from value \(t\) at \(v_0\), each last coordinate becomes \(w\chi_i(w)\) times the previous last coordinate.
Thus the remaining scalar is
\[
                  M+w-s u w^k\chi_k(w)\cdots\chi_1(w).
\]
Using (6) and (9) gives
\[
 \ell_J(w+X_s)=\sum_{i=1}^k\ell_G(w+A_i)
                      +\max\{\log|M+w|,\log s-\Phi(w)\}               \tag{10}
\]
for \(s>0\).
Both branches are finite and harmonic in the right half-plane.
In particular \(w+X_s\) is injective there.

At \(w=1\), the \(\chi_i(1)\) are positive contractions bounded below by \(1/(1+K)\), since \(\|A_i\|=\|C_i\|\le K\).
The inverse of \(u\chi_k(1)\cdots\chi_1(1)\) has norm at most \((1+K)^k\).
For \(s\ge S_0\) the inverse of the last scalar Schur complement therefore has norm at most \(2(1+K)^k/s\) by a geometric series.
The pivot inverse has norm at most \(k\), by its subdiagonal expansion with norm at most one per power.
In a block matrix \(\left(\begin{smallmatrix}a&b'\\c'&D'\end{smallmatrix}\right)\) with inverse pivot \(D'^{-1}\) of norm at most \(k\) and scalar Schur inverse of norm \(l\), solving the two equations bounds the inverse norm by
\[
                     k+(1+k\|c'\|)l(1+k\|b'\|).
\]
Here \(\|c'\|=1,\ \|b'\|=s\).
Multiplying the inverse by \(R^{-1}\) on the left and \(LR\) on the right gives the required computable bound independent of \(s\).

### A fixed disk

For \(0<x\le2\) differentiation under the integral gives
\[
       -\Phi'(x)=\int\frac{t}{(x+t^2)(x+t^2+t)}\,d\mu_H(t)
              \ge \frac1{(2+K)^2}.
\]
In fact \(\mathrm t H\ge1\) is the sum of squares of the nonzero integral coefficients.
Thus \(x\mapsto \log(M+x)+\Phi(x)\) is strictly decreasing with strictly negative derivative.
Its value at one is less than \(\log S_0\) since \(1+t/(1+t^2)\le1+K\) on the spectral interval.
Its limit at zero is \(\log M+\log E(B)\).
Therefore for \(S_0\le s<M E(B)\) exactly one point of \((0,1)\) gives a corner in (10).
All other points of that interval have one strictly larger branch in a neighborhood, with harmonic potential there.
The argument using the support of the Laplacian proves the real intersection assertion for \(\mu_{X_s}\), with the sign reversed at the indicated point.

If \(s\ge M E(B)\) then \(E(B)\) is finite.
For \(|1-w|<1\) set \(x=\operatorname{Re}w\), so \(0<x<2\) and \(|w|^2<2x\).
Use \(|w+t^2|\ge x+t^2\) in (2) to see \(\Phi(w)\le\Phi(x)\).
Also
\[
         \log|M+w|\le\log M+\left(M^{-1}+M^{-2}\right)x .
\]
Since \(M^{-1}+M^{-2}<(2+K)^{-2}\), integration of the derivative bound implies
\[
                     \log|M+w|+\Phi(w)<\log M+\Phi(0+)\le\log s .
\]
Thus (10) is harmonic throughout this disk, excluding the corresponding disk for \(X_s\) even at the threshold.
In the other case the real intersection already lies in the disk.
The [translation and reciprocal laws of HS07](../audits/literature/HS07/Yin_U002.md#powers-and-reciprocals) apply since \(I+X_s\) has bounded inverse.
The reciprocal image gives exactly the last test in (5).

### Quantifiers and limits

Both constructions use finitely many additions and products with integer coordinate matrices, adjoints, and a single shift.
For given \(k,b\), all sizes, word lengths and coefficient sum bounds before adding the varying term can be computed by expanding these formulas, using submultiplicativity of the coefficient sum.
Unimodular \(R,R^{-1}\) above depend only on \(k\).
The parameters for uniformity are the original matrix size and coefficient sum.
Specifically
\[
          -2\mathcal P_G(B)\le\log E(B)\le
                      k\log(1+b^2)-2\mathcal P_G(B).
\]
Thus a lower bound \(-C\) gives containment in (4) for all integers \(m\ge\max(K,(1+b^2)^k e^{2C})\).
A single such containment gives the lower bound \(-\tfrac12\log m\).
For (5) use \(s\ge\max(S_0,M(1+b^2)^k e^{2C})\), with reverse bound \(-\tfrac12\log(s/M)\) upon exclusion.
All implications hold with infinite loss tested by the absence of a finite threshold.
This proves the assertions about both levels of the problem.
It remains to prove eventual containment or exhibit persistent failure on torsion-free inputs.

## Current assessment

[Selected decision](#decision-reviewed-radius-thresholds)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T14:37 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral matrix radius criterion, a single moving coefficient, a scalar in the regular closure, and quantitative equivalence to both levels of the omitted logarithm question. |
| argument | [Argument](#argument) | Independent sites, telescoping determinant ratios, block eliminations, potential comparisons and support, scalar limit, inverse norm estimate and uniform constants. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Singular roots of powers and the radial Brown distribution. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Circle integral including the case of equality of radii. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Determinant multiplication, matrix normalization and triangular factorizations. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | The Brown potential, its Laplacian, translations and reciprocal images. |
| dependency | [JZ19 U001](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Affiliated ring operations, support projections and matrix relative inverses in the regular closure. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Use of the actual regular closure with matrix relative inverses. |
| support | [C1220](Yin_C_A1220_v1.md#decision-reviewed-wreath-tails) | Comparison with the independent site calculation. |
| support | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Comparison with stationary weights. |

### Decision reviewed-radius-thresholds

| Field | Value |
| --- | --- |
| date | 2027-01-01T14:42 |
| status | proved |
| reason | I accept both reductions after R2912. The two telescoping products give opposite signs of the same regularized logarithm, the kernel cancels before taking the limit, and the supports detect the exact threshold including equality. Eventual containment remains open on torsion-free inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Integral matrix radius criterion, a single moving coefficient, a scalar in the regular closure, and quantitative equivalence to both levels of the omitted logarithm question. |
| argument | [Argument](#argument) | Independent sites, telescoping determinant ratios, block eliminations, potential comparisons and support, scalar limit, inverse norm estimate and uniform constants. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Singular roots of powers and the radial Brown distribution. |
| dependency | [C2426](Yin_C_A2426_v1.md#decision-reviewed-torus-laws) | Circle integral including the case of equality of radii. |
| dependency | [HS07 U001](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Determinant multiplication, matrix normalization and triangular factorizations. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | The Brown potential, its Laplacian, translations and reciprocal images. |
| dependency | [JZ19 U001](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | Affiliated ring operations, support projections and matrix relative inverses in the regular closure. |
| dependency | [C516](Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Use of the actual regular closure with matrix relative inverses. |
| support | [C1220](Yin_C_A1220_v1.md#decision-reviewed-wreath-tails) | Comparison with the independent site calculation. |
| support | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Comparison with stationary weights. |
| review | [R2912](../audits/reviews/Yin_R_A2912_v1.md#finding) | Independent review of the entire statement and argument, threshold endpoints, inverse norm, ordered products, scalar limit, quantifiers and source applicability. |
