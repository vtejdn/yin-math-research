---
author: Yin
---
# A height bound for singular group-ring matrices without adjoining conjugate coefficients

The main agent developed this estimate for Yin on 13 December 2026 UTC for the [coefficient question](../strategies/Yin_S_A0020.md#route) in [A0007](../tasks/Yin_T_A0007_v1.md#contract).
The rank of a power is protected by specializing a polynomial matrix to an adjoint separately at each embedding.
The coefficients of that adjoint do not enter the number field used for restriction of scalars.

## Statement

Let \(G\) be a discrete group satisfying \(D(G)\), the integral determinant bound with the zero singular values omitted.
Use left convolution, the canonical group trace summed on the diagonal, the logarithm \(\mathcal P\) of this determinant, and the rank given by the trace of the projection onto the closure of the range.
Allow rectangular matrices by padding with zeros to a square of size \(k\).
Let \(K\) be any number field of degree \(d\) with ring of integers \(O\), and \(B\) a group-ring matrix over \(K\) with at most \(s\) nonzero scalar coefficients, counted separately for each entry and group label.
Take \(s\ge1\).
Let \(I\) be a nonzero integral ideal such that \(I b\subset O\) for each of the scalar coefficients \(b\).
Then
\[
             \sum_{\sigma:K\hookrightarrow\mathbb C}
                   \mathcal P_G(\sigma B)
            \ \ge\ -k\log[O:I]-kd\log s .                           \tag{1}
\]
In particular each logarithm is finite.
The estimate is uniform in the degree and discriminant apart from the displayed terms.
If \(B\) is square and has full rank at every embedding, the last term can be omitted.

Consequently, for a fixed integral group-ring matrix polynomial \(A(x_1,\dots,x_n)\) of total degree at most \(a\), padded to size \(k\), and \(\beta\in K^n\), put \(J=\{u\in O:u\beta_i\in O\text{ for all }i\}\).
Taking \(s\ge1\) at least the number of entry and group label pairs in \(A\), we have
\[
             \sum_\sigma \mathcal P_G(A(\sigma\beta))
               \ \ge\ -ka\log[O:J]-kd\log s .                       \tag{2}
\]
There is no rank hypothesis in (2).

## Argument

### Interpolation for regular ranks

First let \(W(z)\) be a polynomial matrix in \(m\ge1\) commuting complex variables with coefficients in \(\mathbb CG\).
Write \(r=\sup_z\operatorname{rk}_G W(z)\).
For every \(\eta>0\), the points where the rank is at most \(r-\eta\) are contained in the zero set of a nonzero complex polynomial.
Indeed rank is lower semicontinuous in operator norm.
For example it is the supremum of the traces of \(W^*W(W^*W+\epsilon I)^{-1}\) over \(\epsilon>0\).
The points of rank greater than \(r-\eta/2\) therefore contain a nonempty Euclidean open set.

Let \(E_l\) be the space of polynomials of total degree at most \(l\), of dimension \(h_l=\binom{m+l}{m}\).
If the low-rank set is Zariski dense, one can select \(h_{l+c}\) points in it whose evaluations form a basis of \(E_{l+c}^*\), where \(c\) bounds the degree of \(W\).
Otherwise a nonzero polynomial would vanish on the set.
Likewise choose \(h_l\) points of the open high-rank set giving a basis of \(E_l^*\).
Consider the bounded matrix for multiplication by \(W\) from \(E_l\) with its input coordinates to \(E_{l+c}\) with its output coordinates, tensoring both with \(\ell^2(G)\).
Evaluation at the high-rank points on the output gives a block diagonal matrix of those evaluations of \(W\) after an invertible change on the input.
Evaluation at the low-rank points is invertible on the output and factors the map through the corresponding block diagonal matrix.
Rank cannot increase under composition by the support projection comparison, so
\[
             h_l(r-\eta/2)
             \ \le\ \operatorname{rk}_G(\text{multiplication by }W)
             \ \le\ h_{l+c}(r-\eta).
\]
The ratio \(h_{l+c}/h_l\) tends to one, giving a contradiction.
On the \(m\)-torus the zero set of a nonzero polynomial has Haar measure zero by induction on the variables and the finite root bound in one variable.
Thus almost every torus value has rank \(r\), using a sequence \(\eta\downarrow0\).

### Powers retaining their full initial rank

For \(B=0\) the assertion is immediate.
Pad otherwise and enumerate the nonzero terms as \(b_i g_i E_{u_i v_i}\), \(1\le i\le m\le s\), where \(E_{uv}\) is a matrix unit.
Set
\[
       D(z)=\sum_{i=1}^m z_i g_i^{-1}E_{v_i u_i},\qquad
       T(z)=D(z)B.
\]
At each embedding \(\sigma\), specializing \(z_i=\overline{\sigma b_i}\) gives \(\sigma T(z)=(\sigma B)^*(\sigma B)\), where the embedding in \(\sigma T\) acts only on the coefficients.
Every positive power at that specialization has rank \(r_\sigma=\operatorname{rk}_G(\sigma B)\).
This is an upper bound at every point by the product factorization.
By interpolation and countable intersection, for almost every torus point all powers have this rank at every embedding.

For two bounded square matrices \(U,V\) with \(\operatorname{rk}_G(UV)=\operatorname{rk}_G(V)=r'\) and \(\|U\|\le M\), \(M\ge1\), one has
\[
                \mathcal P(UV)\le\mathcal P(V)+r'\log M .           \tag{3}
\]
Their kernels agree by inclusion and faithfulness of the trace.
On the complement, take the trace of the logarithm in \(V^*U^*UV+\epsilon I\le M^2 V^*V+\epsilon I\) and pass to the decreasing limit, then divide by two.
The trace inequality follows for example from the integral of the resolvent difference and inversion reversing positive order.
Also, if \(U,V,UV\) all have rank \(r'\), then
\[
                     \mathcal P(UV)\le\mathcal P(U)+\mathcal P(V).
                                                                    \tag{4}
\]
Indeed let \(q\) be the range projection of \(V\).
Restrict \(V\) to its initial support and restrict \(U\) to \(q\).
Both maps are injective with dense range on the resulting supports, since the rank of \(Uq\) is squeezed between \(r'\) and \(\operatorname{tr}(q)=r'\).
Identify these supports by polar partial isometries, which preserve the inherited trace.
Bounded determinant multiplicativity gives \(\mathcal P(UV)=\mathcal P(Uq)+\mathcal P(V)\), allowing \(-\infty\).
Apply (3) to \(qU^*\) with \(M=1\) to prove (4).

On the torus \(\|D(z)\|\le s\).
It follows from (3) and (4) that for every \(l\ge1\), almost everywhere,
\[
                 \mathcal P_G((\sigma T(z))^l)
                 \ \le\ l\bigl(\mathcal P_G(\sigma B)+k\log s\bigr).
                                                                    \tag{5}
\]
When the square matrix has full rank everywhere in the list of embeddings, take \(D=I_k\) instead.
All powers retain full rank by injectivity and the cost in (5) is zero.

### Paying only for the denominator ideal

We use \(D(G\times\mathbb Z^m)\).
For \(G\) times a finite group, represent the finite factor by its regular permutation matrices and divide the matrix trace by the order of the finite factor.
This proves the bound there.
For the infinite abelian factor quotient each coordinate modulo \(q\).
For a fixed matrix and a fixed polynomial in its Gram matrix the trace is eventually unchanged as \(q\to\infty\).
Apply the [decreasing polynomial tests of C466](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) with a common upper bound for the squared norm to get the required determinant bound.
The proof involves only finitely many group labels per test and applies to groups of any cardinality.
In the full-rank case one may use \(G\) alone.

The ring \(O\) is free over \(\mathbb Z\) of rank \(d\), by finiteness of the integral closure for a finite separable extension and clearing scalar denominators in a rational basis.
It is a Noetherian normal domain of dimension one, since each nonzero prime lies over a nonzero rational prime and the fibers are finite.
Thus \(O\) is Dedekind by [The26b, Tags 032L](https://stacks.math.columbia.edu/tag/032L) and [034X](https://stacks.math.columbia.edu/tag/034X).
We will use
\[
                        [O:I^l]=[O:I]^l .                           \tag{6}
\]
Each successive quotient \(I^j/I^{j+1}\) is a free module of rank one locally over the finite ring \(O/I\), by local principality at its maximal ideals.
The decomposition of this finite ring as the product of its localizations therefore gives cardinality \([O:I]\) for each quotient.
This includes the identity (6) for the unit ideal directly.

Fix an integral basis of \(O\).
Represent multiplication by coefficients of \(T(z)^l\) in this basis, treating the \(z_i\) as group generators of the extra abelian factor.
Write \(W_l\) for the resulting size \(kd\) rational matrix over \(G\times\mathbb Z^m\).
All scalar coefficients of \(T(z)^l\) carry \(I^l\) into \(O\).
Choose a basis matrix \(H_l\) of \(I^l\) in the fixed basis of \(O\), with columns upper triangular, positive diagonal \(h_1,\ldots,h_d\), and entries in row \(i\) above the diagonal between \(0\) and \(h_i-1\).
Such columns are obtained successively from the intersections with the first \(i\) coordinate spaces by choosing the positive generator in coordinate \(i\), then reducing the earlier coordinates in descending order.
Consequently \(W_l(I_k\otimes H_l)\) is integral and
\[
           H_l=\operatorname{diag}(h_i) R_l,\qquad
           \|R_l\|\le d,\qquad \prod_i h_i=[O:I]^l .
\]
The last factor \(R_l\) is invertible.
By (3) on adjoints it costs at most \(kd\log d\) in an upper bound for the logarithm.
Each positive diagonal factor \(h_i\) costs at most \(k\log h_i\), by the [projection scaling estimate](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) on the adjoint, since it scales \(k\) coordinates.
We conclude
\[
      0\le \mathcal P(W_l(I_k\otimes H_l))
          \le \mathcal P(W_l)+kl\log[O:I]+kd\log d .                 \tag{7}
\]

The matrix evaluating the fixed basis at all \(d\) complex embeddings is invertible by separability, equivalently by the Vandermonde matrix in a primitive element basis.
It conjugates each multiplication matrix to its diagonal list of embeddings.
This change of basis and the permutation grouping the blocks are independent of \(l\).
By (3) on both sides, the cost of this similarity in either direction is bounded by a constant \(C_{K,k}\) for the chosen basis, irrespective of kernels.
Fourier transform on the abelian factor now gives
\[
       \mathcal P(W_l)
          \le C_{K,k}
              +\sum_\sigma\int_{\mathbb T^m}
                        \mathcal P_G((\sigma T(z))^l)\,dz .          \tag{8}
\]
The integration is valid for the omitted-zero convention by bounded Borel functional calculus and then monotone convergence of the negative part, keeping the value at zero fixed.
The positive part is bounded for each fixed \(l\).
In particular (7) excludes a value of \(-\infty\) in (8).

Combine (5), (7) and (8) and divide by \(l\).
With the field, matrix and basis fixed, let \(l\to\infty\) to get (1).
Every coefficient of \(A(\beta)\) carries \(J^a\) to \(O\), since a monomial of degree at most \(a\) has at most \(a\) denominator factors.
Equation (6) now gives (2).

## Current assessment

[Selected decision](#decision-reviewed-height-bound)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T17:52 |
| status | open |
| reason | The uniform bound using powers, variable adjoints and one denominator ideal awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1) and (2) for singular matrices and the improvement at full rank. |
| argument | [Argument](#argument) | Interpolation, the full-rank products on the supports, the finite abelian reductions, denominator lattices and the limit in the power. |
| dependency | [Metric formula](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Scaling chosen columns in the presence of a kernel. |
| dependency | [Polynomial tests](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | The logarithm approximation used for a direct product with a free abelian group. |
| dependency | [Multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded maps on their supports, including dense range without a bounded inverse. |
| dependency | [Ring of integers](#paying-only-for-the-denominator-ideal) | The26b, Tags 032L and 034X, for the number field and local principality. |

### Decision reviewed-height-bound

| Field | Value |
| --- | --- |
| date | 2026-12-13T18:08 |
| status | proved |
| reason | The polynomial specialization keeps the ranks of the products, so growth of the powers removes the basis cost. The interpolation step is also the affine case of [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1) and (2) for singular matrices and the improvement at full rank. |
| argument | [Argument](#argument) | Interpolation, the full-rank products on the supports, the finite abelian reductions, denominator lattices and the limit in the power. |
| dependency | [Metric formula](Yin_C_A0347_v7.md#pseudodeterminants-under-a-change-of-metric) | Scaling chosen columns in the presence of a kernel. |
| dependency | [Polynomial tests](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | The logarithm approximation used for a direct product with a free abelian group. |
| dependency | [Multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded maps on their supports, including dense range without a bounded inverse. |
| dependency | [Ring of integers](#paying-only-for-the-denominator-ideal) | The26b, Tags 032L and 034X, for the number field and local principality. |
| support | [C128](Yin_C_A0128_v1.md#interpolation-on-the-coordinate-ring) | Earlier version of rank interpolation over a general affine variety. |
| support | [Sch01](../literature/pdf/Sch01--arxiv-v2.pdf#page=6) | Theorem 1.21 and the [erratum](../literature/pdf/Sch01--arxiv-v2.pdf#page=27) for comparison with the direct abelian product argument. |
| review | [Independent finding R416](../audits/reviews/Yin_R_A0416_v1.md#finding) | Full argument, denominator scaling, bounds on support corners, full-rank improvement and comparisons with C128 and Sch01. |
