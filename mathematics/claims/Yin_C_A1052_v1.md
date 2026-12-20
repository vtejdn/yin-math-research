---
author: Yin
---

# A divisor and a product formula for full matrices over a rational function field

Over a field, orders of a determinant add under multiplication and sum to zero after weighting all places of the projective line.
The local multiplicities of [C1050](Yin_C_A1050_v1.md#the-rank-formula) suggest defining orders without a determinant.
For an arbitrary Sylvester rank these orders add on full matrices, give a nonpositive degree and have degree zero on invertible matrices.
No regularity or separability hypothesis on the coefficients is needed.

## Statement

### Local orders

Let \(R\) be a unital algebra over any field \(k\) with normalized Sylvester rank \(r\).
On \(R\otimes_k k(t)\) use the natural extension \(r_g\) of [C1028](Yin_C_A1028_v1.md#maximal-extensions).
Call a square matrix of size \(m\) full here if its \(r_g\)-value is \(m\).
Use the finite places \(p\) of \(k(t)\), indexed by monic irreducible polynomials in \(k[t]\), and the place \(\infty\).
Put \(b_p=\deg p\), \(b_\infty=1\).

For full \(X\) over \(R[t]\) let \(X_{p,n}\) act by multiplication modulo \(p^n\), expanded over \(R\) in the scalar power basis of \(k[t]/p^n\).
In the convention of left multiplication on columns use
\[
             \ell_{p,n}(X)= n b_p m-r(X_{p,n}),\qquad
             v_p(X)=b_p^{-1}\lim_n\ell_{p,n}(X).
\]
For \(d\) at least the degree of \(X\), use \(X^\vee(u)=u^d X(1/u)\) and put
\[
                            v_\infty(X)=v_{u}(X^\vee)-dm
\]
where \(v_u\) uses the finite place \(u=0\) in the new variable.
For full \(X\) over \(R\otimes_k k(t)\), choose a nonzero common denominator \(f\in k[t]\) and define, at every place \(p\),
\[
                       v_p(X)=v_p(f X)-m\operatorname{ord}_p(f),
                                                                    \tag{1}
\]
using \(\operatorname{ord}_\infty(f)=-\deg f\).

All limits are finite, and the definitions are independent of choices.
For full \(X,Y\) of the same size, \(XY\) is full and
\[
        v_p(XY)=v_p(X)+v_p(Y),\qquad
                          \sum_p b_p v_p(X)\le0 .                  \tag{2}
\]
The sum including infinity is absolutely convergent with at most countable support.
Orders also add under block diagonal sum.
On invertible matrices the degree sum is **zero** and the support finite.
Thus invertible matrices of all sizes give compatible group homomorphisms to the group of real divisors of degree zero on the projective line, meaning finitely supported real coefficients on its closed points with weighted sum zero.
For matrices over \(k(t)\) itself the orders are those of the ordinary determinant.

### Spectral example

For \(a\in M_m(R)\), \(X=tI-a\) is full, and at each \(\lambda\in k\)
\[
                     v_{t-\lambda}(X)
                       =\lim_n\big(m-r((a-\lambda I)^n)\big).
                                                                    \tag{3}
\]
When \(k\) is algebraically closed, the negative of the degree in (2) is therefore \(m\) minus the sum of these generalized kernel dimensions.
It can be positive.
In particular, full matrices need not be units in the scalar tensor product.

## Argument

### Additivity at finite places

Use any \(p\), of degree \(b=b_p\).
For a polynomial square matrix \(X\) put \(a_n(X)=r(X_{p,n})\).
Use image and kernel dimensions of finite formulas on all left \(R\)-modules as in [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules).
All maps of scalar coordinates below are over \(k\), and the dimensions of full coordinate blocks equal their widths.
The multiplication maps commute with the reductions.
The injection of the level \(j\) columns into level \(i+j\) by multiplication by \(p^i\) identifies them with the kernel of reduction modulo \(p^i\).
This follows from division by monic polynomials on scalar coordinates, and holds on arbitrary module columns by the same scalar changes of basis.
It carries the kernel of \(X_{p,j}\) into that of \(X_{p,i+j}\).
Consequently \(\ell_{p,n}(X)\) increases weakly.

The image of \(Y_{p,i+j}\) maps onto the image of \(Y_{p,i}\) under that reduction, by lifting an input.
Its intersection with the last block of dimension \(jbm\) just described has dimension \(a_{i+j}(Y)-a_i(Y)\), hence codimension
\[
                       \ell_{p,i+j}(Y)-\ell_{p,i}(Y)
\]
in that block.
Intersecting with the embedded kernel of \(X_{p,j}\) can therefore lose at most this codimension from the latter kernel.
The kernel of the product has dimension equal to the kernel dimension of \(Y_{p,i+j}\) plus that of the kernel of \(X_{p,i+j}\) on its image.
Combining the two observations gives
\[
   \ell_{p,i}(Y)+\ell_{p,j}(X)
            \le\ell_{p,i+j}(XY)
            \le\ell_{p,i+j}(Y)+\ell_{p,i+j}(X).                    \tag{4}
\]
The upper bound is the Sylvester product inequality.
Taking limits gives additivity, so far allowing infinity.
This calculation needs no realization of the rank by operators.

### Simultaneous bound with the point at infinity

Take \(X\) full over \(R[t]\) and \(d\) a degree bound.
Its reversal is also full since the natural rank is invariant under the variable change \(t\mapsto1/t\).
Indeed the natural extension is greatest by C1028, since \(k\) is relatively algebraically closed in \(k(t)\) by [C1046](Yin_C_A1046_v1.md#arbitrary-ground-field).
The automorphism permutes the competing extensions.
In particular the product of two full matrices of equal size is full by the product inequality.

Choose finitely many distinct finite places with positive orders of truncation \(n_p\), and put \(f=\prod p^{n_p}\), \(a=\deg f\).
The empty list gives \(f=1\).
Take \(l\ge1\) with \(N=a+l>d\).
By the Chinese remainder theorem the finite multiplication blocks together represent multiplication modulo \(f\).
This is a scalar basis change since the powers are pairwise coprime.
To use the row estimate of [C1028, (3)](Yin_C_A1028_v1.md#every-finite-restriction-bounds-the-competitor), the column and row multiplication matrices for any scalar quotient \(k[t]/g\) with \(g\) monic of positive degree are conjugate by a fixed scalar basis change.
Indeed the bilinear pairing taking a product to the coefficient of degree \(\deg g-1\) in its reduced representative is nondegenerate.
Pair a nonzero polynomial of degree \(j<\deg g\) with \(t^{\deg g-1-j}\).
All multiplication operators are symmetric for this pairing, so its Gram matrix intertwines their column matrices and transposes.
The change is simultaneous on the scalar blocks and leaves the order of every noncommutative entry unchanged.
This applies also at infinity with \(g=u^l\).

Use [the interpolation in C1051](Yin_C_A1051_v1.md#adding-infinity-to-the-interpolation) with the following scalar maps.
An output polynomial \(h\) of degree below \(N\) is identified with
\[
                     (h\bmod f,\ u^{N-1}h(1/u)\bmod u^l).
\]
This is an isomorphism by the degree bound on the kernel and equality of dimensions, also for the empty finite list.
Feed in polynomials of degree below \(N-d\) by the same rule with exponent \(N-d-1\).
The sum of the finite multiplication blocks and the block for \(X^\vee\) at \(u^l\) now acts on these inputs by ordinary polynomial row multiplication by \(X\) of output degree below \(N\).
C1028 bounds its rank from below by \((N-d)m\).
The direct sum has at least that rank.
Only the field calculation is used from C1051, so this also works without a separability hypothesis, and for arbitrary \(R,r\).
Equivalently,
\[
                 \sum_{p\mid f}\ell_{p,n_p}(X)+
                              \ell_{u,l}(X^\vee)\le dm.             \tag{5}
\]
All terms are nonnegative.
Increasing the orders and then taking the supremum over finite lists proves finiteness of every individual limit and summability with countable support.
It gives (2) for polynomial matrices.

### Rational denominators and invertibility

At a finite place multiplication by a scalar polynomial \(f\ne0\) has kernel of dimension \(b_p\min(n,\operatorname{ord}_p(f))\) on \(k[t]/p^n\), by cancelling the factor coprime to \(p\).
Thus \(v_p(f I_m)=m\operatorname{ord}_p(f)\).
In particular raising the reversal degree by one multiplies \(X^\vee\) by \(u\) and adds \(m\) to its local order.
The subtraction in \(v_\infty\) makes that definition independent of \(d\).
It gives \(v_\infty(f I_m)=-m\deg f\) since the reversal at its degree has nonzero constant term.
Using the sum of the degree bounds for a product proves additivity at infinity by (4).
Block diagonal sums use a common degree bound and add as well.

Comparing two clearings by their product proves independence in (1), and multiplying clearings proves both additivity statements on rational matrices.
The scalar correction has degree zero by factorization in \(k[t]\), so (2) and absolute convergence persist.
A matrix invertible over \(R\otimes_k k(t)\) is full, as is its inverse.
Their orders sum to zero at each place, giving equality of degrees since both degrees are nonpositive.
Each has only finitely many negative orders by denominator clearing, so each also has only finitely many positive orders.
Adding identity blocks does not change any order.
On scalar polynomial matrices the local diagonal reduction over \(k[t]_{(p)}\) gives the sum of the valuations of the diagonal pivots, by reduction modulo \(p^n\) and the scalar calculation above.
The determinant has that order since the row and column changes have determinants that are local units.
Reversal and clearing give the same conclusion for all scalar rational matrices.

### A linear pencil

For \(X=tI-a\), multiplication on polynomials of degree below \(n\), truncated at degree \(n\), has a submatrix of rank \((n-1)m\) by the first \(n-1\) coefficient inputs and the last \(n-1\) outputs.
The submatrix is triangular with identity diagonal.
[C1046](Yin_C_A1046_v1.md#statement) and composition in field towers therefore give \(r_g(X)=m\).
Modulo \((t-\lambda)^n\), write \(v=t-\lambda\).
The homogeneous equations on inputs \(x_0,\ldots,x_{n-1}\) say
\[
  (a-\lambda I)x_0=0,\qquad
            x_{i-1}=(a-\lambda I)x_i\quad(1\le i<n).
\]
Projection to \(x_{n-1}\) has zero kernel and image the kernel of \((a-\lambda I)^n\).
Dimension of projected equations gives (3).
The reversal \(I-u a\) has unit constant term and is invertible at every truncation, so \(v_\infty(X)=-m\).
Over an algebraically closed field the finite places are exactly the linear ones.
For example take \(m=1\), \(R=k(z)\) with field rank, \(z\) transcendental and \(a=z\).
Then (3) is zero at every \(\lambda\in k\), so over algebraically closed \(k\) the degree is \(-1\).
In particular \(t-z\) has no inverse in \(k(z)\otimes_k k(t)\).

## Current assessment

[Selected decision](#decision-reviewed-divisor)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:40 |
| status | open |
| reason | Check the local kernel inequalities, scalar bases and product formula without regularity of the ring or restrictions on the field. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full matrices in the indicated generic rank, all local orders, additivity, the degree inequality, the finite divisor on units and the linear pencil example. |
| argument | [Argument](#argument) | Local kernel comparison on finite modules, simultaneous interpolation on the projective line, denominator clearing and elementary reduction. |
| dependency | [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Kernel and image dimensions, intersections and projections. |
| dependency | [C1028](Yin_C_A1028_v1.md#every-finite-restriction-bounds-the-competitor) | The normalized lower estimate on polynomial inputs and greatestness over a relatively algebraically closed subfield. |
| dependency | [C1046](Yin_C_A1046_v1.md#statement) | Laurent rank of the linear pencil and the constant field in a rational function field. |
| dependency | [JL21](../audits/literature/JL21/Yin_U002.md#jl21-u002) | Composition for the natural ranks of the rational and Laurent scalar fields. |
| support | [C1051](Yin_C_A1051_v1.md#adding-infinity-to-the-interpolation) | Interpolation at finite places and infinity, with the scalar maps verified here for arbitrary coefficients. |
| support | [C1050](Yin_C_A1050_v1.md#the-rank-formula) | The earlier multiplicities over a regular curve motivating the local orders. |

### Decision reviewed-divisor

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:44 |
| status | proved |
| reason | The terminal block in one kernel loses at most the codimension accounted for at the preceding order in the other image. Joint interpolation bounds the sum at all places. The inverse gives the reverse degree inequality on units. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Full matrices in the indicated generic rank, all local orders, additivity, the degree inequality, the finite divisor on units and the linear pencil example. |
| argument | [Argument](#argument) | Local kernel comparison on finite modules, simultaneous interpolation on the projective line, denominator clearing and elementary reduction. |
| dependency | [C982](Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Kernel and image dimensions, intersections and projections. |
| dependency | [C1028](Yin_C_A1028_v1.md#every-finite-restriction-bounds-the-competitor) | The normalized lower estimate on polynomial inputs and greatestness over a relatively algebraically closed subfield. |
| dependency | [C1046](Yin_C_A1046_v1.md#statement) | Laurent rank of the linear pencil and the constant field in a rational function field. |
| dependency | [JL21](../audits/literature/JL21/Yin_U002.md#jl21-u002) | Composition for the natural ranks of the rational and Laurent scalar fields. |
| support | [C1051](Yin_C_A1051_v1.md#adding-infinity-to-the-interpolation) | Interpolation at finite places and infinity, with the scalar maps verified here for arbitrary coefficients. |
| support | [C1050](Yin_C_A1050_v1.md#the-rank-formula) | The earlier multiplicities over a regular curve motivating the local orders. |
| review | [R1011](../audits/reviews/Yin_R_A1011_v1.md#finding) | All field and rank hypotheses, product bounds, finite and infinite places, clearing, stability and the example of a full nonunit. |
