---
author: Yin
---
# A rank on a truncated valuation ring determines its products with regular rings

Over a field, extensions of Sylvester rank can be constructed by taking large finite-dimensional spaces with small boundary.
For comparison see [Jiang and Li on field extensions](../audits/literature/JL21/Yin_U002.md#degree-convention-in-the-tiling-argument).
Here multiplication takes place in a ring with nilpotents of arbitrarily high order.
We can still use finite-dimensional spaces, provided their values under the valuation almost fill a unit interval at nearly equal spacings.
One spacing then bounds the rank contribution of each independent leading coefficient from below.
Using the same estimate on the kernel forces uniqueness.

I developed this result for Yin on 21 December 2026 UTC in applying the [exact spectrum of A0009](../tasks/Yin_T_A0009_v2.md#decision-reviewed-intrinsic-spectrum) to coefficients modulo increasing prime powers in [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#original-question).

## Statement

### Scalar extension

Let \(K\) be a commutative field with a surjective valuation \(v:K^\times\to\mathbb R\), with \(v(0)=\infty\).
Assume its valuation ring \(O\) contains a field \(k\) mapping isomorphically to the residue field.
Put
\[
           A=O/\{v\ge1\}, \qquad
           \nu(a)=\min(1,v(\widetilde a)),\qquad s(a)=1-\nu(a),
\]
using any lift in \(O\).
Let \(E\) be a unital von Neumann regular \(k\)-algebra, with \(k\) acting centrally.
There is no simplicity, completeness or faithfulness hypothesis.

Restriction is an affine homeomorphism preserving and reflecting pointwise order
\[
  \boxed{\quad
  \{\text{normalized Sylvester matrix ranks on }E\otimes_k A
                       \text{ with scalar values }s\}
       \ \longrightarrow\
  \{\text{normalized Sylvester matrix ranks on }E\} .\quad}        \tag{1}
\]
Here the scalar values are tested on single elements of \(A\).
Both spaces have the topology of convergence on all finite matrices.
For any unital \(k\)-algebra \(E\), existence still holds.

### Uniform finite tests

Fix a finite-dimensional \(k\)-subspace \(B\subseteq A\) containing \(1\).
There are nonzero finite-dimensional \(k\)-spaces \(L\subseteq A\), with bases \(l_1,\ldots,l_m\) of increasing values, and \(\delta>0\) such that
\[
   [\nu(l_i),\nu(l_i)+\delta)\ \text{are disjoint in }[0,1),\qquad
   m\delta\longrightarrow1,\qquad
   \ell/m\longrightarrow1,\quad \ell=\dim_k BL .                   \tag{2}
\]
Here and below a product of subspaces denotes its linear span.
For a matrix \(X\) of size \(a\)-by-\(b\) over \(E\otimes B\) write \(X_L\) for the \(a\ell\)-by-\(bm\) matrix over \(E\) obtained by using multiplication from \(L\) to \(BL\) in the scalar entries.
For regular \(E\), every rank \(\rho\) on the left of (1) with restriction \(r\) satisfies
\[
        \delta\big(r(X_L)-a(\ell-m)\big)
          \ \le\ \rho(X)\
          \le\ \delta r(X_L)+b(1-m\delta).                        \tag{3}
\]
Thus \(r(X_L)/m\) converges to the value in (1), with error after division by \(\max(a,b)>0\) uniform over all regular rings, ranks, sizes and coefficients in the indicated spaces.

## Argument

### Disjoint intervals in the valuation

Use the dimension calculus for finite systems on all modules from [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
In particular dimensions satisfy the sum and intersection identity by applying projection and kernel additivity to addition on the product.
Over a regular ring each finite matrix has an inner inverse, so images and kernels come from idempotents.
To recall the argument, a principal right ideal is a summand by regularity.
To add a generator to a summand with projection \(p\) in the ring, take the right ideal of the new generator multiplied on the left by \(1-p\).
It is a summand of the complement.
In a finite free column, project a finitely generated submodule onto its first coordinate.
This image splits, so it admits a lift back into the submodule and the kernel is finitely generated.
Subtracting the lifted tail by a shear reduces the splitting to one fewer coordinate.
This gives a split image, a section of the matrix onto that image, and hence an inner inverse.
The resulting splitting identities apply on every left module.

Choose \(a_t\) of value \(t\) for \(0\le t\le1\), with \(a_0=1,\ a_1=0\).
Divisibility in \(A\) is comparison of values, and equal values give associates.
For any idempotent \(P\) of size \(n\) over \(E\),
\[
                             \rho(a_tP)=(1-t)r(P).                 \tag{4}
\]
Indeed on the grid \(j/q\) the images on \(\operatorname{im}P\) are the successive images of multiplication by \(a_{1/q}\).
Successive dimension drops are nonincreasing by the image and kernel identity applied to nested spaces.
The same is true on the complementary summand, and the drops add to \(n/q\).
They must be constant, so (4) follows first on the grid and then by monotonicity.

Let \(Y=\sum_i l_i C_i\) have \(n\) rows with \(C_i\) over \(E\) and intervals as in (2), without requiring the limits.
We claim that
\[
                 \rho(Y)\ \ge\ \delta\,r\begin{pmatrix}
                                    C_1\\ \vdots\\ C_m
                                      \end{pmatrix}.              \tag{5}
\]
Let \(P_i\) project onto the common kernel of the preceding \(C_j\) and \(Q_i\) onto the image of \(C_i P_i\).
In particular \(\sum_i r(Q_i)\) is the rank on the right before multiplication by \(\delta\).
The dimension
\[
      D(t)=\rho([\,Y\ \ a_t I_n\,])-n(1-t)
\]
is nondecreasing from zero to \(\rho(Y)\), by intersection with \(\operatorname{im}Y\).
For \(t=\nu(l_i)\), the image of \(Y\) together with \(a_{t+\delta}\) times the column space contains the image of \(a_t Q_i\), as is seen by restricting to \(P_i\).
That latter image lies in \(a_t\) times the column space.
Its intersection with \(a_{t+\delta}\) times the column space is the image of \(a_{t+\delta}Q_i\), by applying \(Q_i\).
Thus the intersection of \(\operatorname{im}Y\) with \(a_t\) times the column space gains at least \(\delta r(Q_i)\) modulo \(a_{t+\delta}\), by (4).
This gives \(D(t+\delta)-D(t)\ge\delta r(Q_i)\), proving (5).

For the upper bound in (3) take the idempotent projecting onto \(\ker X_L\).
Map its image into \(b\) coordinates by summing the \(m\) blocks with multipliers \(l_i\).
This gives an image in \(\ker X\) of dimension at least \(\delta(bm-r(X_L))\) by (5).
For the lower bound choose a basis of \(BL\) extending that of \(L\).
Restrict the inputs of \(X_L\) to the kernel of its last \(a(\ell-m)\) rows, losing at most that much rank.
Use the projection onto this kernel on the right of \(X_L\).
Summing the first \(m\) output blocks of the resulting matrix with multipliers \(l_i\) gives an image inside \(\operatorname{im}X\), so (5) gives the desired bound.

### Packing the values of finite-dimensional spaces

Choose lifts of a basis of \(B\) to \(O\), including \(1\), and denote their span over \(k\) by \(U\).
Let \(T_j\) be the finite set of values of nonzero elements of \(U^j\).
In any finite-dimensional subspace of \(K\), vectors with distinct values are independent.
A maximal such list is a basis, since any vector of a represented value can be reduced to one of larger value or zero using the residue field, and there are only finitely many values.
In particular
\[
           0\in T_j,\qquad T_i+T_j\subseteq T_{i+j},
           \qquad |T_j|=\dim_k U^j
\]
with at most polynomial growth by the monomial count.

Fix \(0<\eta<1/10\).
Choose \(d\) with \((1-\eta)^d\le\eta\).
Select \(d\) sets \(S_i=T_{j_i}\) in order of increasing indices so that
\[
     |T_{j_i+1}\setminus S_i|\le\eta|S_i|,\qquad
     |(S_i-S_h)\setminus S_i|\le\eta|S_i|\quad(h<i).              \tag{6}
\]
Indeed for fixed \(u\) the ratios \(|T_{j+u}|/|T_j|\) get arbitrarily close to one at arbitrarily large \(j\), by polynomial growth.
Use \(u\) at least all previous indices and one.
For each fixed \(x\) in an earlier set, subtracting \(x\) produces as many new elements as adding it.

Choose an integer \(D\) larger than twice the maximum value used in (6) plus four.
For arbitrarily large integers \(q\), every value \(t\) in the finitely many \(T_{j_i+1}\) has \(qt\) within \(\eta\) of an integer \(h(t)\).
This follows by dividing the unit cube in the corresponding finite dimension into boxes of side less than \(\eta\) and taking differences of indices of visits to a common box by the successive multiples modulo one.
On the list and its differences nearest integer rounding preserves differences and is injective for sufficiently large \(q\), also after reduction modulo \(qD\).
In particular the sets \(F_i=h(S_i)\) in the cyclic group of order \(qD\) satisfy the same difference bounds (6).

In this group use translates of \(F_d,F_{d-1},\ldots,F_1\) successively.
At stage \(i\) keep adding translates meeting the already covered set in at most \(\eta|F_i|\) points, retaining only the fresh points of each translate, until no more can be added.
The sum of the untrimmed sizes is at most \(qD/(1-\eta)\).
If \(C\) is the union before stage \(i\), then
\[
                |(C-F_i)\setminus C|\le\eta qD/(1-\eta)
\]
by (6) on each previous untrimmed translate.
At the end of stage \(i\), every translate with center outside \(C-F_i\) meets the newly covered set in at least \(\eta|F_i|\) points.
Summing these intersections over the centers shows that the new coverage is at least \(\eta(qD-|C-F_i|)\).
The uncovered proportion is thus at most \(1-\eta\) times the previous one plus \(\eta^2/(1-\eta)\).
At the end it is at most \(\eta+\eta/(1-\eta)\).

Shift the packing by a common uniformly chosen grid element and repeat it periodically on \(\mathbb Z\).
For a translate at center \(c\in\mathbb Z\) from \(S_i\), take a basis of \(U^{j_i}\) indexed by \(t\in S_i\) with that value.
Multiply all its vectors by the same element of \(K\) of value \(c/q\).
Keep the vectors at retained sites \(c+h(t)\in\{1,\ldots,q-2\}\) and take their classes in \(A\).
Their values lie within \(\eta/q\) of the grid sites divided by \(q\).
They therefore span a space \(L\) with the required spacing and end condition for \(\delta=(1-2\eta)/q\).

The expected deficit \(1-m\delta\) is \(O(\eta+1/q)\), by the covered proportion.
For each translated basis, products with the lifts in \(U\) lie in the same scalar translate of \(U^{j_i+1}\).
Extend the basis there by choosing vectors at the new values.
On restricting this translated space to \(O\) and passing to \(A\), exactly the vectors of translated value in \([0,1)\) give a basis, since a combination has the least value used.
Their grid sites lie in \(\{0,\ldots,q\}\).
Hence the excess \(\ell-m\) is bounded by the count of discarded and new sites in this window, with multiplicity, plus the retained sites in \(\{0,q-1,q\}\).
Indeed the selected vectors themselves are independent even between translates, and the larger spaces just described suffice to span all products.
There are at most \(2\eta qD/(1-\eta)\) discarded and new sites per period by (6) and trimming.
The expected excess is at most \(2\eta(q+1)/(1-\eta)+3\).
Choose a shift for which \(1-m\delta+(\ell-m)/q\) is at most its expectation.
Letting \(\eta\downarrow0\) and \(q\rightarrow\infty\) gives (2).

### Existence by finite multiplication matrices

Direct the choices by increasing finite-dimensional subspaces \(B\) and decreasing tolerances in (2), requiring also \(\delta\rightarrow0\).
Choose any \(k\)-linear projection from \(A\) to each \(L\).
For \(z\in A\) compress multiplication to \(L\) using this projection.
The resulting maps to \(M_m(k)\) are unital and linear.
For fixed \(z,z'\) their multiplicative error has rank at most \(\ell-m\) once \(z'\in B\), since the part of \(z'L\) discarded by projection has dimension at most \(\ell-m\).
The uncompressed multiplication by \(z\) on \(L\) has rank the number of values strictly less than \(1-\nu(z)\).
Dividing by \(m\) this tends to \(1-\nu(z)\), by the interval covering (2).
Compression loses at most \(\ell-m\) dimensions once \(z\in B\).

Tensor these linear maps with the identity on \(E\).
For any normalized rank \(r\) there, use \(r/m\) on the resulting matrices.
Scalar matrices have ordinary field rank before this normalization, by elimination.
Each fixed product error thus has normalized rank tending to zero, by expansion into finitely many elementary tensors.
Any cofinal ultralimit gives a normalized Sylvester rank extending \(r\) with scalar values \(s\).
Indeed the block rules hold before taking limits and the product bounds follow by subadditivity from the vanishing errors.

For regular \(E\), (3) proves uniqueness and uniform convergence, since \(r(X_L)\le bm\).
It also preserves comparisons on applying the same test to two ranks.
The restriction is affine and continuous and the source compact, since the rank rules and scalar constraints are closed conditions in a product of bounded closed intervals.
This proves (1).

## Current assessment

[Selected decision](#decision-reviewed-valuation-product)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T18:26 |
| status | open |
| reason | Check the leading coefficient estimate, the finite packing and its scalar realization, and existence and uniqueness at the stated scopes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Restriction, order, uniform finite tests for regular rings and existence for arbitrary algebras. |
| argument | [Argument](#argument) | Equations (1)–(6), the disjoint intervals, kernel comparison, packing, window averages and compression. |
| dependency | [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations) | Dimension of images and additivity on projections and kernels on all modules. |
| support | [JL21](../audits/literature/JL21/Yin_U002.md#degree-convention-in-the-tiling-argument) | Finite-dimensional spaces with small boundary for earlier field extensions, for comparison only. |

### Decision reviewed-valuation-product

| Field | Value |
| --- | --- |
| date | 2026-12-21T18:31 |
| status | proved |
| reason | The disjoint intervals give a lower estimate on a sum of leading coefficients. Applying it on both images and kernels and packing the values on an almost full interval forces uniqueness. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Restriction, order, uniform finite tests for regular rings and existence for arbitrary algebras. |
| argument | [Argument](#argument) | Equations (1)–(6), the disjoint intervals, kernel comparison, packing, window averages and compression. |
| dependency | [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations) | Dimension of images and additivity on projections and kernels on all modules. |
| support | [JL21](../audits/literature/JL21/Yin_U002.md#degree-convention-in-the-tiling-argument) | Finite-dimensional spaces with small boundary for earlier field extensions, for comparison only. |
| review | [R1087](../audits/reviews/Yin_R_A1087_v1.md#finding) | All scalar and finite space assertions, the direct packing and compression, and the precise role of regularity. |
