---
author: Yin
---

# Two fixed tensor positions and a single change of basis at every logarithmic order

For Yin on A0006 v2 along S49, I returned on 2 January 2027 UTC to the application of OpenAI's arithmetic tensor comparison in C3014.
Here the tests are ordinary integer matrices, placed at two fixed points.
The number of columns grows.
All finite local values equal the geometric value, regardless of the input.
After a prescribed scalar normalization the exponential of the archimedean value recovers a limit measuring the small singular values.
The integral changes of basis work for all the logarithmic moments together.

## Statement

### Preparing the coefficients

Use \(B\in M_k(\mathbb ZG)\) for any discrete group \(G\), with total absolute coefficient sum at most \(b\), \(k,b\ge1\).
Use \(h=k+1\), the auxiliary group \(V\) with generator \(v\), and the column construction of C3013.
Specifically let \(J=G\times V\times\langle z\rangle\) with \(z\) infinite cyclic and take positive integers \(d_1<\cdots<d_h=L\) as in C3013.
Write
\[
  u_i=z^{-d_i}-1-z^{d_i},\quad
  X=X_B=\begin{pmatrix} B(1-v)&(u_i)_{i\le k}\\0&u_h\end{pmatrix},
  \qquad D=XX^* .
\]
Use regular left convolution, regular trace summed on matrix diagonals as \(\mathrm t\) and its Hilbert norm \(\|\cdot\|_2\), the Euclidean norm of all group coefficients.
Take a perfect square integer \(m\ge4\) with \(2\sqrt m\ge2b+3h\).
For \(n=1,2,4,\ldots\) form
\[
   P_1(t)=1,\qquad P_{2n}(t)=(4m^n-tP_n(t))P_n(t),\qquad
                   C_n=2n m^{n-1/2}.
\]
For \(j\ge0\), \(n=2^j\), put
\[
                Z_j=P_n(D)X,\qquad W_j=Z_j/C_n .
\]
Identify \(Z_j\) with its integer column in the basis of matrix positions and group elements of \(J\).
Take any real \(q>0\) and choose integers \(a_j\) satisfying
\[
                  (1+j)^{q/2}\le a_j\le 2(1+j)^{q/2}.
\]

### The two positions

For \(r\ge0\) put \(N=2^{r+1}\).
Use as columns of the integer matrix \(T_r\) the following \(r+2\) vectors.
\[
        Z_0,\ldots,Z_r,\qquad
              Z_{r+1}+\sum_{j=0}^r a_j\,\frac{C_N}{C_{2^j}} Z_j .        \tag{1}
\]
Restrict the row set to any finite coordinate space containing the supports, with arbitrary zero padding.
Use the field \(\mathbb Q(\mathrm i)\), two positions at any fixed distance \(d\ge0\) and any scale \(\lambda>0\).
Use the geometric functional \(\mathscr H\) and **any** local functionals in the supports of the distributions in [OpenAI, Theorem A.1](../literature/pdf/Ope26k.pdf#page=6), at the scope of C3014.

1. The matrix has full column rank and all Smith factors one.
   At every finite place \(w\),
   \[
                  P_w(T_r)=\mathscr H(T_r)=d\log(r+2).                \tag{2}
   \]
   For fixed \(B\) and marker exponents, a single integral additive automorphism of the row module sends the zero-input columns to the indicated columns for all \(r,m,q,a_j\).
   It induces the identity on killing \(V\), and on finite lists can be realized by a common unimodular matrix after padding.
   All finite-dimensional linear representations of \(J\) over fields give the same evaluations of the matrix group-ring entries in (1) at \(B\) and at zero.

2. At the unique infinite place,
   \[
         \lim_{r\to\infty}
               \frac{\exp(2P_\infty(T_r)/\lambda)}{C_N^2}
            =\lim_{r\to\infty}\left\|\sum_{j=0}^r a_j W_j\right\|_2^2
            \asymp 1+J_q(B),                                         \tag{3}
   \]
   with both limits allowed to be infinite.
   Here
   \[
        J_q(B)=\int_{(0,1]}|\log s|^q\,d\mu_{|B|}(s)
   \]
   uses summed trace and omits the kernel.
   The comparison depends only on \(k,b,m,q\).
   The supremum over \(r\) on the left has the same comparison allowing dependence also on \(d,\lambda\).
   The constants are effective at \(q=1\) for supplied positive rational \(\lambda\) and rational \(d\ge0\).

Thus at \(q=1\), boundedness in \(r\) at each input is equivalent to individual finiteness of the omitted logarithm.
A common bound on the same expressions at bounded \(k,b\), using one admissible \(m\) per budget and fixed \(d,\lambda\), is equivalent to the uniform lower bound, including the effective transfer for the parameters above.
These are tests over the original inputs, including on a single group or template.
The auxiliary groups are torsion-free for torsion-free inputs.
No rate of convergence to the limit is required.

Even at fixed positive \(d,\lambda\), one can have finite and infinite limits for two inputs on one group with the same data in (2), the same sizes and the simultaneous changes above.
The divergent input comes from the unrestricted class.
This does not decide the torsion-free problem.

## Argument

### Reading the two local functionals

The scale numbers satisfy \(C_{2n}/C_n=2m^n\), so the last column change is integral unimodular.
First consider any real integer matrix \(T\) with \(l\) independent columns and all Smith factors one.
Two integral unimodular changes and removal of zero coordinates give the \(l\)-square identity.
The geometric functional is unchanged by restrictions in both directions.
At finite places both changes and their inverses are contractions in the maximum norm, as are padding and deletion.
The rules of Theorem A.1 (1)–(2) at the two points therefore give \(d\log l\) for both functionals, since the width of the pair is \(d\).

At infinity the Euclidean isometries of a singular value decomposition and their inverse changes on the supported spaces are contractions.
The direct sum rule (2) of the theorem applied to the diagonal gives, writing \(\sigma_j(T)\) for its positive singular values,
\[
       \exp(2P_\infty(T)/\lambda)
          =\left(\sum_{j=1}^l \sigma_j(T)^p\right)^{2/p},
                     \qquad p=\frac{\lambda}{d+\lambda/2}.             \tag{4}
\]
Indeed each scalar contributes \(\lambda\log\sigma_j(T)\), combined at scale \(d+\lambda/2\).
This also gives the squared Euclidean coefficient norm when \(d=0\).
These facts use only the local and geometric rules verified as statements in C3014, with no inference about the existence proof or an extension to infinite coefficient spaces.
In particular the value in (4) is independent of the chosen local functional.

### Integral columns and simultaneous comparison

Use the height of the \(z\) exponent.
Write \(D=D_0+u u^*\) with \(D_0\) of height zero and \(u\) the last column of \(X\).
For each \(l\ge0\) the matrix \(D^l X\) has largest height \((2l+1)L\).
At that height it has a single coordinate, the scalar unit times \((-1)^{l+1}\) in position \((h,h)\).
Indeed the term of largest height can use only the part \(u u^*\) in every factor and the last column \(u\) at the right.
That column of the product is \(u(\sum_i u_i^* u_i)^l\), with unique top terms from \(u_h\) and \(3-z^{2L}-z^{-2L}\).
All terms using a height zero factor or an earlier column of \(X\) are strictly lower.
This is the column version of the height calculation in C3013.

On the free right \(\mathbb Z[G\times V]\)-module of matrices with finite group support, replace the basis vectors \(z^{(2l+1)L}E_{hh}\) by \((-1)^{l+1}D^l X\), leaving all others fixed.
Call the map \(\Psi_B\).
Its difference from the identity lowers height strictly on each changed vector and changes only positive heights, so the difference is locally nilpotent.
The finite geometric inverse on each vector gives an integral automorphism.
Then \(\Psi_B\Psi_0^{-1}\) takes all \(D^l X\) at zero input to the corresponding matrices at \(B\).
It works also for every displayed polynomial and column combination.
The two maps \(\Psi_B,\Psi_0\) coincide on the quotient killing \(V\), including their induced inverses.
The assertion on representations now follows from C3013 since \(v\) maps to the identity.
On any finite list close the coordinate supports under both substitutions on single coordinates.
Strict descent until nonpositive height and finite branching give a finite set on which both maps are unit triangular, with their inverses.

By the recursion, \(P_n\) has degree \(n-1\) and leading coefficient of absolute value one.
Thus the highest coordinates of \(Z_j\) are distinct, with coefficients of absolute value one.
Taking just these rows before the last column change gives a triangular minor of determinant \(\pm1\), proving the rank and Smith assertions on every allowed row set.
This proves (2).

### A sum with nonnegative scalar responses

Use \(t=x^2/(4m)\), with \(x\) a singular value of \(X\).
The input norm gives \(0\le t\le1\).
Let \(D_n(t)\) be the polynomial of C3079 with angle \(\theta=\arcsin\sqrt t\).
By \(D_{2n}=D_n(1-n^2 t D_n)\) and the displayed recursion,
\[
      P_n(4mt)=n^2m^{n-1}D_n(t),\qquad
          \frac{xP_n(x^2)}{C_n}=n\sqrt t D_n(t)=:w_j(t) .
\]
Thus \(w_j\) is nonnegative, vanishes at zero and satisfies
\[
  w_j(t)\le\min(2^j\sqrt t,1/(2^j\sqrt t))\quad(t>0),\qquad
            w_j(t)^2=D_n(t)-D_{2n}(t).
\]
The difference is the one in C2689.
For \(l=\lfloor\log_2(1/\sqrt t)\rfloor\) we have
\(2^l\sqrt t\in(1/2,1]\) and \(1/2\le2^l\theta\le\pi/2\).
Consequently \(w_l(t)\ge\sin^2(1/2)\).
Since \(w_j(t)\le 2\cdot 2^{-|j-l|}\), summing gives
\[
    \left(\sum_{j\ge0}a_j w_j(t)\right)^2
                  \asymp_q (1+l)^q\asymp_q (1+\log(1/\sqrt t))^q .
                                                                         \tag{5}
\]
For the upper bound use \(1+j\le(1+l)(1+|j-l|)\) in the geometric series.
At \(q=1\) even replacing \((1+|j-l|)^{1/2}\) by \(1+|j-l|\) gives an explicit upper constant.

All the matrices \(P_n(D)X\) have a common polar representation through \(X\), so the squared norm of the partial sum in (3) is the integral of the square of the corresponding scalar sum against \(\mu_{|X|}\).
Indeed move the factor \(X\) to the left by \(D X=X(X^*X)\).
Thus these integrals increase, and (5) with monotone convergence compares their limit with \(1+J_q(X)\).
Here \(\log(1/\sqrt t)=\log(2\sqrt m/x)\), the total spectral mass is \(h\) and the positive mass is at least one by the invertible last entry \(u_h\).
Use \(1+\log^+(1/x)\le 1+\log(2\sqrt m/x)\le 1+\log(2\sqrt m)+\log^+(1/x)\) on the positive spectrum.

We have \(1+J_q(X)\asymp 1+J_q(B)\).
In detail, C3013 writes \(X\) as the product of a matrix bounded together with its inverse by \(1+3\sqrt h\) and \(\operatorname{diag}(B(1-v),1)\).
The low counts compare in both directions after scaling the singular threshold by this bound, with equal nullities by the invertible change.
This follows by the quadratic form comparison of C2206, taking complements of the upper spectral counts inside the common rank.
Adding the resulting bounded shift on the logarithm scale changes the \(q\)-moment with one added by at most fixed factors, using \((a+b)^q\le 2^{\max(q-1,0)}(a^q+b^q)\) for \(a,b\ge0\).
The singular law of \(B(1-v)\) is that of the product with the independent \(|1-v|\) of C3012.
It is at most twice the original singular value.
In the reverse estimate the negative logarithm costs at most the sum of the two negative logarithms on positive inputs.
The extra variable has all finite negative logarithmic moments since its law is that of chordal distance from one on the circle, and at order one the moment is bounded by \(\log2\) by the vanishing logarithmic mean.
This proves the comparison including at infinity.

### Passing to the archimedean value

Divide (1) by \(C_N\).
The last column is \(Y_r=W_{r+1}+\sum_{j=0}^r a_j W_j\).
Its norm has the same limit as the norm of the partial sums.
Indeed \(\|W_{r+1}\|_2\to0\) by bounded convergence of \(w_{r+1}\) to zero against a finite measure.
Moreover the nonnegative responses give
\[
          \|Y_r\|_2\ge a_0\|W_0\|_2\ge \sqrt{3h}/(2\sqrt m)
\]
by the last column of \(X\).
They also bound its norm above by the limiting norm of the sums since \(a_{r+1}\ge1\).

The first \(r+1\) columns together have Euclidean coefficient norm at most
\[
                e_r=\sqrt{h(r+1)}\,\frac{C_{N/2}}{C_N}
                    =\frac{\sqrt{h(r+1)}}{2m^{N/2}} ,
\]
using \(\|W_j\|_2\le\sqrt h\).
The largest singular value of \(T_r/C_N\) lies between \(\|Y_r\|_2\) and \(\|Y_r\|_2+e_r\), by restriction to the last coordinate and the triangle inequality.
All the others are at most \(e_r\) by restriction to the first \(r+1\) input coordinates.
Therefore by (4)
\[
 \|Y_r\|_2^p\le \frac{\exp(pP_\infty(T_r)/\lambda)}{C_N^p}
       \le(\|Y_r\|_2+e_r)^p+(r+1)e_r^p .
\]
At every fixed \(p>0\) the last error tends to zero and is bounded effectively for positive rational \(p\).
For instance its successive ratios are
\(((r+2)/(r+1))^{1+p/2}m^{-p 2^r}\), bounded by \(1/2\) beyond a computable threshold.
The lower bound on \(\|Y_r\|_2\) absorbs all bounded errors in the supremum comparison.
This proves (3) and its uniform form.
At \(q=1\) the positive part of the original logarithm is bounded by \(k\log b\), so the determinant assertions follow.

For the last example compare zero and the divergent integral scalar Gram element of C1114 on its group, with common parameters and padded row supports.
Equation (3) at \(q=1\) gives different finiteness outcomes, while (2) and the integral changes hold unchanged.
The product inequality of Theorem A.1 only requires the archimedean value to be at least the geometric one here, since (2) leaves no finite-place deficit and (4) fixes the infinite value.
It supplies no upper bound for the normalized limit.

## Current assessment

[Selected decision](#decision-reviewed-two-points)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T11:28 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An integer matrix test at two fixed positions, simultaneous changes of basis, saturation at every finite place and the limit and supremum at infinity for every positive logarithmic order. |
| argument | [Argument](#argument) | Singular values in the local direct sum rule, leading height coordinates, polynomial recurrence and a positive sum of localized functions with one large column. |
| dependency | [C3014](Yin_C_A3014_v1.md#decision-reviewed-adelic-coefficients) | Scope of the accepted tensor comparison, prior application to coefficient tensors and direction of the product inequality. |
| dependency | [Ope26k](../literature/pdf/Ope26k.pdf#page=6) | Theorem A.1 (1)–(3) and the two-point width in the retained December edition. |
| dependency | [C3013](Yin_C_A3013_v1.md#decision-reviewed-compatible-integral-bases) | Input, inverse bounds, representation property and the triangular height method. |
| dependency | [C3012](Yin_C_A3012_v1.md#decision-reviewed-coefficient-series) | Product with the independent chordal variable and its logarithmic mean. |
| dependency | [C3079](Yin_C_A3079_v1.md#decision-reviewed-profile) | Dyadic polynomial identity and bounds used in (5). |
| dependency | [C2689](Yin_C_A2689_v1.md#decision-reviewed-delay) | Identity for the consecutive dyadic drops. |
| dependency | [C2206](Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Positive singular comparison at an invertible multiplier. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Divergent integral input in the unrestricted class. |

### Decision reviewed-two-points

| Field | Value |
| --- | --- |
| date | 2027-01-02T11:33 |
| status | proved |
| reason | The simultaneous integral change yields exact saturation at every finite place. At infinity the largest column gives the limit through the singular value rule at two positions. The separating example uses order one. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | An integer matrix test at two fixed positions, simultaneous changes of basis, saturation at every finite place and the limit and supremum at infinity for every positive logarithmic order. |
| argument | [Argument](#argument) | Singular values in the local direct sum rule, leading height coordinates, polynomial recurrence and a positive sum of localized functions with one large column. |
| dependency | [C3014](Yin_C_A3014_v1.md#decision-reviewed-adelic-coefficients) | Scope of the accepted tensor comparison, prior application to coefficient tensors and direction of the product inequality. |
| dependency | [Ope26k](../literature/pdf/Ope26k.pdf#page=6) | Theorem A.1 (1)–(3) and the two-point width in the retained December edition. |
| dependency | [C3013](Yin_C_A3013_v1.md#decision-reviewed-compatible-integral-bases) | Input, inverse bounds, representation property and the triangular height method. |
| dependency | [C3012](Yin_C_A3012_v1.md#decision-reviewed-coefficient-series) | Product with the independent chordal variable and its logarithmic mean. |
| dependency | [C3079](Yin_C_A3079_v1.md#decision-reviewed-profile) | Dyadic polynomial identity and bounds used in (5). |
| dependency | [C2689](Yin_C_A2689_v1.md#decision-reviewed-delay) | Identity for the consecutive dyadic drops. |
| dependency | [C2206](Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Positive singular comparison at an invertible multiplier. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Divergent integral input in the unrestricted class. |
| review | [R3075](../audits/reviews/Yin_R_A3075_v1.md#finding) | Independent review including the scope of Theorem A.1, the common integral basis, scalar responses and all limit and comparison estimates. |
