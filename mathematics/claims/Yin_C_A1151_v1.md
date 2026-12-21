---
author: Yin
---
# Measuring orders with an arbitrary Sylvester rank

A scalar of order half the available precision can retain at most half the rank of any constant matrix.
Requiring equality for each of those matrices selects a unique extension to the truncated valuation ring.
This works for all Sylvester ranks.
It gives a distribution of orders whose distribution function can be computed without a valued field, using only the ranks of successively longer stacks of rows.

I developed this algebraic continuation of the [two types of observation in C1078](Yin_C_A1078_v1.md#definition) for Yin on 21 December 2026 UTC, in the scalar comparison of [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
In [C1136](Yin_C_A1136_v1.md#scalar-extension) the uniqueness proof used inner inverses.
Here dimension on systems of equations replaces those inverses.
We also give an algebraic proof of the row estimates of [C1150](Yin_C_A1150_v1.md#two-bounds-from-one-matrix).
No involution, measure topology on operators, characteristic zero or rank discreteness is assumed.

## Statement

### A single multiplier

Let \(K\) be a field with additive valuation \(v\) onto \(\mathbb R\) on nonzero elements, with \(v(0)=\infty\).
Let \(O\) be its valuation ring and suppose \(O\) contains a field \(l\) mapping isomorphically to its residue field.
For \(t>0\) put \(A_t=O/\{v\ge t\}\) and write \(u_s\) for any scalar of value \(s\ge0\), taking \(u_0=1\).
In a truncated ring use the images of these scalars.

Given any unital \(l\)-algebra \(B\) and normalized Sylvester matrix rank \(r\) on \(B\), there is exactly one normalized Sylvester rank \(\rho_t\) on \(B\otimes_l A_t\) extending \(r\) and satisfying
\[
             \boxed{\quad \rho_t(u_{t/2}Y)=\tfrac12 r(Y)
                     \qquad(Y\text{ any matrix over }B).\quad}     \tag{1}
\]
It satisfies \(\rho_t(u_s Y)=(1-s/t)_+r(Y)\) for every \(s\ge0\).
Every extension has values at most these on the same tests.
Restriction from the ranks satisfying (1) is an affine homeomorphism preserving and reflecting order onto all ranks on \(B\).
Use the topology and order of pointwise convergence and comparison on all matrices.
The domain of the homeomorphism is a closed face.

More generally if \(A_t\) is replaced by \(l[T]/T^N\), \(N\ge2\), the analogous conclusion holds using the test at \(T\) with factor \(1-1/N\).
The selected rank is given by multiplication on the \(N\) powers of \(T\), normalized by \(N\).

The scalar restriction alone, even together with \(r\), need not single out this extension.
For example map \(B=l[y]/y^2\) into \(A_t\) by \(y\mapsto u_{t/2}\).
Use on \(A_t\) the rank obtained by taking \(B=l\) in (1), and on the dual numbers its pullback by this map.
Multiplication gives a rank on \(B\otimes_l A_t\) with both prescribed restrictions, yet \(u_{t/2}y\) has rank zero in place of \(1/4\).

### The distribution for any exact point

Now let \(k\) be algebraically closed, \(R\) a unital \(k\)-algebra and \(r\) any normalized Sylvester matrix rank on \(R\).
Write \(r_L\) for its greatest extension to \(R\otimes_k L\) for a field \(L/k\), as in [C1028](Yin_C_A1028_v1.md#maximal-extensions).
Suppose \(K\) as above contains \(k\) with trivial valuation and use a coefficient field \(l\) over \(k\).
Apply (1) to
\[
                      B=R\otimes_k l,\qquad r_l.
\]
For \(X\) with \(n\) columns over \(R\otimes_k O\), use reduction at height \(t\) in \(\rho_t(X)\).
There is a unique positive Borel measure \(\mu_X\) of mass \(n\) on \([0,\infty]\) with
\[
 \boxed{
 \begin{split}
       F_X(t)&=t\rho_t(X)=\int(t-s)_+\,d\mu_X(s),\\
       \mu_X(\{0\})&=r_l(\bar X),\qquad
                   \mu_X([0,\infty))=r_K(X),
 \end{split}}                                                       \tag{2}
\]
where \(\bar X\) uses the residue field and the integrand vanishes at infinity.
The product bounds
\[
   F_X(t)+F_Y(t)-nt\le F_{XY}(t),\qquad
           F_{XY}(s+t)\le F_X(s)+F_Y(t)\qquad(s,t\ge0)               \tag{3}
\]
use inner size \(n\) and \(F(0)=0\).
The first moment is additive on square products of the same size, with infinity allowed.

For \(X=Z(z)\) polynomial over \(R\) in a finite tuple \(z\) in \(O\), the measure depends only on \(r\), the formal polynomial matrix \(Z\) and the function
\[
                         \alpha(f)=v(f(z))\qquad(f\in k[z]).
\]
In particular there is no dependence on the section of the residue field.
For the spaces \(P_j\) of scalar polynomials through degree \(j\) modulo those of infinite order, \(H_j=\dim_k P_j\) and the ordered row sum \(D_\ell(t)\) of [C1150](Yin_C_A1150_v1.md#two-bounds-from-one-matrix), using \(k\) in place of \(\mathbb C\), one has
\[
             \frac{D_\ell(t)}{H_{\ell+d}}
                 \le\mu_X([0,t])\le\frac{D_\ell(t)}{H_\ell}
                       \qquad(\ell\ge0,\ t\ge0),                   \tag{4}
\]
where \(d\) bounds the total degree of \(Z\).
Thus the finite matrix bounds tend uniformly to the distribution function.
These assertions also apply to any nonnegative semivaluation on \(k[z]\) trivial on \(k^\times\).
Over the complex numbers and at a tracial rank this is the measure in [C1145](Yin_C_A1145_v1.md#a-measure-from-the-ranks).

At one variable of value \(0<a<\infty\), for \(X=\sum X_j z^j\) polynomial, the finite orders are multiples of \(a\).
For \(m\ge1\),
\[
 \mu_X([0,ma))=r(T_m)-r(T_{m-1}),\qquad
                      T_m=(X_{i-j})_{0\le i,j<m},                 \tag{5}
\]
with missing coefficients zero and \(r(T_0)=0\).
No bound on nilpotence indices is needed.

## Argument

### Dimension after multiplication by a scalar

Use the [dimension of projected equations from C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations) on all left modules.
Write \(d_\sigma(V)\) for the dimension at a rank \(\sigma\) of a system
\[
                    V=\{x:\exists y,\ Hx+Jy=0\}.
\]
It adds along projection and kernel and satisfies the sum and intersection identity.
Inclusions between such systems hold on all modules.
Saying that a subsystem agrees in dimension with a containing system allows replacement under intersection with another system or under a matrix image.
Indeed the dimension loss can only decrease, by the sum and intersection identity or by subtracting kernel dimensions.

Fix \(t\) and any extension \(\sigma\) of \(r\) from \(B\).
For \(0\le s\le t\), \(g(s)=\sigma(u_sY)\) is nonincreasing and convex.
For midpoint convexity apply the triangular lower bound to the matrix with both diagonal blocks \(u_c W\), upper right block \(W\) and lower left block zero, with \(W=u_sY\).
It reduces by invertible operations to \(\operatorname{diag}(W,-u_c^2W)\).
Here \(s+2c\le t\) and equal orders correspond to associates.
Midpoint inequalities at dyadic fractions and monotonicity give convexity, including the endpoints.
Since \(g(0)=r(Y)\) and \(g(t)=0\), equality with the chord at the midpoint forces equality throughout.
This proves the upper test and the equivalence with all scalar products.
It also proves the closed face assertion.
For the finite ring use the same midpoint calculation at consecutive integer positions, with endpoints zero and \(N\) for the exponent.
Equality at exponent one suffices.

Suppose (1) holds.
For every system \(V\) over \(B\) and \(0\le s\le t\), in the extended ring we claim
\[
       d_{\rho_t}(u_s V)= (1-s/t)d_r(V)
               =d_{\rho_t}(V\cap u_s L^n),                         \tag{6}
\]
where \(L\) denotes the variable left module and \(n\) is the retained width.
For \(V=\ker H\), its intersection with \(u_s L^n\) has the displayed dimension by subtracting \(\rho_t(u_s H)\) from \(n(1-s/t)\).
Also \(\ker u_s\) agrees in dimension with its subsystem \(u_{t-s}L\), since both have dimension \(s/t\).
Taking the image of \(\ker H\) under \(u_s\) therefore gives the same answer by subtraction at \(t-s\).
For a projected system take the projection of \(u_s\ker[H\ J]\).
Its kernel dimension equals the dimension of \(\ker J\) intersected with the scalar image in the auxiliary coordinates, by the replacement just proved.
This yields the first equality of (6).
Now subtract the dimension of \(u_{t-s}V\) from that of \(V\) and use \(\ker u_{t-s}\) in place of \(u_s L\) to get the second equality.
All calculations work on the finite grid also.

### Finite multiplication on the coefficient algebra

Write \(l_i\in A_t\) for scalar elements of successive values \(s_i\) with the intervals \([s_i,s_i+\delta)\) disjoint and contained in \([0,t)\).
For blocks \(C_i\) over \(B\) of the same size, with \(a\) rows, and \(V\) over \(B\) in the input coordinates, (6) gives
\[
        d_{\rho_t}\left(\left(\sum_i l_iC_i\right)V\right)
                    \ \ge\ \frac{\delta}{t}\,
                         d_r\left(\begin{bmatrix}C_1\\ \vdots\\ C_m\end{bmatrix}V\right).
                                                                    \tag{7}
\]
Indeed restrict to \(V_i\), the common kernel in \(V\) of the earlier blocks, and set \(W_i=C_i V_i\).
The left image intersects \(u_{s_i}L^a\) in a system which modulo \(u_{s_i+\delta}L^a\) contains the image of \(l_i W_i\).
In that quotient the latter contributes \(\delta d_r(W_i)/t\), by (6) and
\[
      d_{\rho_t}(l_i W_i\cap u_{s_i+\delta}L^a)
                          =(1-(s_i+\delta)/t)d_r(W_i).
\]
For this equality, \(l_i W_i=u_{s_i}W_i\) since the multiplier relating them is a central unit, and replace this system by \(W_i\cap u_{s_i}L^a\) using (6).
Thus the successive drops of the dimensions of intersections with scalar images give (7), since \(\sum_i d_r(W_i)\) is the dimension on the right before scaling.

Take any finite-dimensional \(l\)-space \(U\subset A_t\) containing \(1\).
Use [the packing of C1136](Yin_C_A1136_v1.md#packing-the-values-of-finite-dimensional-spaces) with valuation divided by \(t\), restoring the original scale for \(\delta\).
It gives \(l\)-spaces \(W\) with the indicated bases \(l_i\), \(m=\dim W\), \(q=\dim UW\), \(m\delta/t\rightarrow1\), \(q/m\rightarrow1\).
For \(X\) of size \(a\)-by-\(b\) over \(B\otimes_l U\), let \(X_W\) be scalar multiplication on \(W\) with outputs in \(UW\), retaining the \(B\)-coefficients.
Extend the given basis of \(W\) to \(UW\).
Then
\[
  \frac{\delta}{t}\big(r(X_W)-a(q-m)\big)
      \le \rho_t(X)
         \le \frac{\delta}{t}r(X_W)+b(1-m\delta/t).                \tag{8}
\]
For the upper bound sum the input blocks of \(\ker X_W\) with multipliers \(l_i\).
They then lie in \(\ker X\), and (7) bounds their image dimension below by \(\delta(bm-r(X_W))/t\).
For the lower bound restrict to the common kernel of the output blocks corresponding to the added basis vectors.
The remaining output blocks there have stacked image dimension at least \(r(X_W)-a(q-m)\).
Summing these with \(l_i\) gives a subsystem of the image of \(X\), so use (7) again.
This proves uniqueness, order preservation and the uniform approximation by \(r(X_W)/m\).
The compression construction of [C1136](Yin_C_A1136_v1.md#existence-by-finite-multiplication-matrices) gives existence for every \(B\).
It satisfies (1) because each scalar multiplication matrix of ordinary rank \(h\) tensored with \(Y\) has rank \(h r(Y)\) before normalization, by scalar elimination.
The compactness of the rank spaces and closedness of the identities give the affine homeomorphism.
In the finite case take \(W=l[T]/T^N\), \(\delta=1\), \(t=N\), and basis \(1,T,\ldots,T^{N-1}\).
Now \(m=q=N\), and ordinary multiplication gives the rank and the scalar products exactly.

### Comparing the heights

Use the coefficient section over \(k\) in the statement.
For \(s\le t\), \(s>0\), the rank \((t/s)\rho_t(u_{t-s}X)\) passes to height \(s\), since a change of lifts is killed by that multiplier.
It satisfies the rank axioms by moving the multiplier onto either factor and using the block rules.
By the scalar formula on matrices over \(B\) it satisfies (1) there.
Consequently
\[
                     F_X(s)=t\rho_t(u_{t-s}X).
\]
The convexity, Lipschitz bound, right derivative formula, products and first moment argument of [C1144](Yin_C_A1144_v1.md#comparing-the-heights) now apply verbatim at the level of matrix ranks.
They use only this height identity, the scalar ranks and the Sylvester rules.
In particular \(F'_X(s+)=\mu_X([0,s])\).
For all sufficiently small heights \(X\) agrees with its residue lift, giving the first endpoint in (2).
Also \(\lim_{t\rightarrow\infty}F_X(t)/t\) defines a rank over \(R\otimes_k O\) and extends to \(R\otimes_k K\) by clearing scalar denominators, since each nonzero scalar has limiting rank one.
It is at most \(r_K\) by greatestness.
We prove the reverse inequality below.

### Specialization on the residue field

On the subfield generated by the tuple over \(k\) refine the valuation to have final residue field \(k\).
This is the argument of [C1148](Yin_C_A1148_v1.md#separating-every-polynomial-in-a-fixed-degree).
For clarity, the residue field \(l_0\subseteq l\) of this subfield has finite transcendence degree by lifting independent residues.
If it is larger than \(k\), take a transcendental element and dominate the localization of its polynomial algebra at zero by a valuation ring of \(l_0\), using [Tag 00IA](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation).
Its residue transcendence degree drops since the chosen element has positive order and is algebraically independent over lifts of an independent residue family.
For a putative relation, divide by the least power in it and take residues.
Repeat, composing by taking inverse images of valuation rings under the successive residue maps.
This uses algebraic closedness of \(k\), with no characteristic restriction.
Write \(w\) for the resulting valuation on \(l_0\) with residue field \(k\), possibly trivial.
The further composition with the original valuation on the generated field is the desired refinement.
Every finite-dimensional space there has a basis of distinct refined orders by the finite flag argument and cancellation of equal leading residues.

For matrices \(Y_0,Y_1,\ldots,Y_h\) over \(R\), if \(c_j\in l_0\) have strictly positive \(w\)-order for \(j>0\), then
\[
                    r_l\Big(Y_0+\sum_{j>0} c_jY_j\Big)
                                      \ \ge\ r(Y_0).              \tag{9}
\]
Indeed \(r_l\) restricts to the natural extension \(r_{l_0}\) by [C1028](Yin_C_A1028_v1.md#maximal-extensions) and composition of natural extensions.
For any nonzero finite-dimensional \(k\)-space \(W\subset l_0\) compute multiplication on it with target containing \(W\) and all \(c_jW\).
Use distinct-order bases extending one another.
Keeping just the \(W\) coordinates on the target gives a triangular matrix with copies of \(Y_0\) on the diagonal, since all other terms strictly increase order.
Divide by \(\dim_k W\) and take the infimum by the [Jiang–Li formula](../audits/literature/JL21/Yin_U002.md#jl21-u002).
We can use left multiplication on columns by applying the row formula to the transpose over the opposite ring.
Transposition exchanges ranks on the two rings, hence also the greatest extensions.
The same lower bound holds for the dimension of the image of a fixed system over \(R\) under this matrix, using [C982 (2)](Yin_C_A0982_v1.md#dimensions-of-projected-equations) and (9) on the enlarged stack with the fixed equations first.

### Reading the two sides of a threshold

In the calculation of [C1150](Yin_C_A1150_v1.md#two-bounds-from-one-matrix) choose bases of \(P_\ell\subset P_{\ell+d}\) of distinct refined orders.
This gives adapted bases for the original orders \(\gamma_i\) on inputs and \(\beta_j\) on outputs.
Use the stack of identity input blocks and output blocks of the multiplication matrix \(Z_\ell\).
Order the blocks by weights \(\gamma_i,\beta_j-t\) respectively, and within ties in either kind of block use increasing refined order of the basis elements.
As in C1150 the sum \(D_\ell(t)\) of the output increments does not depend on basis choices because the row spaces through groups of equal order are fixed.
The input increments sum to \(nH_\ell-D_\ell(t)\).
Take \(t>0\) different from all \(\beta_j-\gamma_i\).
For a block \(C\) write \(V\) for the kernel over \(R\) of the preceding stack.
The block increment equals \(d_r(CV)\) by kernel subtraction.

For input coefficient columns in \(V\), multiply each input block by its scalar basis vector and sum.
The result is a column \(x\) over the extended scalars, and \(Xx\) is the corresponding sum on the output side.
These are identities of matrices on a system, so we can divide the scalar coefficients of all surviving terms by a common scalar before evaluating in a truncated ring, provided they are integral after division.
More explicitly, after the division the identity \(Xx=y\) holds modulo the earlier block equations over \(K\).
In the coefficient expansion each earlier block can be replaced by zero.
If a relation among the new integral matrices follows from the earlier equations with scalar denominators, expand the scalar coefficients of the relation on a \(k\)-basis of \(K\) extending a basis of \(O\).
Projecting onto \(O\) gives the same relation with integral multipliers, since the earlier equations are over \(R\).
Thus the identity holds on all modules of the truncated ring.

For an output block \(j\), multiply the two sums by \(u_t/e_j\) where \(e_j\) is the scalar basis element of order \(\beta_j\).
All surviving input coefficients have positive order after this operation, since their weights are greater than \(\beta_j-t\).
The output coefficients have order at least \(t\), and at this order the output is \(u_t\) times a matrix
\[
                            C'=C+\sum_{a} c_a C_a
\]
over \(B\), where \(C_a\) come from later tied output blocks.
Each \(c_a\) is the residue of the corresponding ratio of basis elements and has strictly positive \(w\)-order.
By (9) the dimension of \(C'V\) at \(r_l\) is at least \(d_r(CV)\).
Work at height \(T=t+\delta\) for all sufficiently small \(\delta>0\).
The output on this system is exactly \(u_t C'V\), since all terms of order strictly above \(t\), including the residue lifting errors, are killed.
This system lies in \(\operatorname{im}X\cap u_t L^m\) for the output size \(m\).
Its dimension at \(\rho_T\) is at least \((\delta/T)d_r(CV)\) by (6).
As \(\ker u_\delta\) agrees in dimension with \(u_t L\), we have
\[
   F_X(T)-F_X(t)=T d_{\rho_T}(\operatorname{im}X\cap u_t L^m)
                                             \ge \delta d_r(CV).  \tag{10}
\]

For an input block \(i\), divide by its input basis element of order \(\gamma_i\).
The surviving outputs have orders strictly greater than \(t\), so again for all sufficiently small \(\delta\) they vanish at height \(T\).
The input, modulo \(u_\delta L^n\), now has the form \(C'V\) with the same positive \(w\)-order property for the coefficients besides the chosen block.
The image of \(\ker X\) modulo \(u_\delta L^n\) thus has dimension at least \((\delta/T)d_r(CV)\) by (6) and (9).
Here and in (10), dimensions modulo a subsystem are calculated by subtracting the dimension of the intersection.
The dimension of the full input modulo \(u_\delta L^n\) is \(n\delta/T\).
Subtracting the image of the kernel gives
\[
   F_X(T)-F_X(t)=T\big(\rho_T(X)-\rho_T(u_\delta X)\big)
                                      \le \delta(n-d_r(CV)).       \tag{11}
\]
Use the right derivative in (10)–(11) and average the output and input inequalities separately.
They give (4), first away from the listed differences, then everywhere by right continuity with the output first at a tie.
The dimension bound of [C1150 (1)](Yin_C_A1150_v1.md#counting-polynomial-dimensions) is a monomial count valid over any field.
It gives uniform convergence for fixed degree, number of variables and width, proving independence of all choices.

For large \(t\) at fixed \(\ell\), the numerator \(D_\ell(t)\) is \(r(Z_\ell)\).
By [the finite restriction bound of C1028](Yin_C_A1028_v1.md#every-finite-restriction-bounds-the-competitor), again on columns by transposition, this is at least \(H_\ell r_K(X)\).
Now (4) and \(H_\ell/H_{\ell+d}\rightarrow1\) prove the missing lower bound in (2).
Every matrix has a polynomial presentation in its finitely many scalar coefficients.
In particular section independence for the measures gives section independence of the selected ranks.

### Realizing the parameters and a single variable

To realize \(\alpha\), pass to the fraction field modulo its prime ideal of infinite order.
As in [C1144](Yin_C_A1144_v1.md#realizing-and-comparing-scalar-parameters), adjoin independent values to obtain the real value group and take an algebraic closure with an extended valuation.
The valuation of an algebraic element is in the divisible hull of the preceding value group, by comparing two terms of minimum order in an equation.
An extension to an algebraic closure exists by [valuation domination](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation), since the dominating ring contracts to the original valuation ring.
Indeed the inverse of each excluded scalar is in its maximal ideal.
The extension has residue field algebraically closed by lifting monic polynomials and factoring them into integral roots.
Lift a transcendence basis of this residue field over \(k\) and take the relative algebraic closure of the resulting rational function field in the valued field.
All nonzero elements there have value zero, by independence and algebraicity.
The residue map identifies that algebraically closed field with the residue field, giving a coefficient section also in positive characteristic.
For a tracial complex rank the coincidence follows from (4) and C1150.

At one variable of value \(a\), the possible nonnegative differences in (4) are integral multiples of \(a\), by the order of the first nonzero scalar term.
At height \(ma\) the rank on \(R[z]/z^m\) induced by \(\rho_{ma}\) is the normalized multiplication rank by (1) and the finite version, since \(z\) is associated to \(u_a\).
The case \(m=1\) is restriction to \(R\).
Hence \(F_X(ma)=a r(T_m)\).
Subtract consecutive values and use the support just proved to obtain (5).

## Current assessment

[Selected decision](#decision-reviewed-abstract-orders)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T20:13 |
| status | open |
| reason | Check the multiplier test on projected systems, both finite estimates, the two endpoints and the coefficient field arguments. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All claims including the finite grid, uniqueness on the face, the contrasting example, (2)–(5) and section independence. |
| argument | [Argument](#argument) | Whole argument including (6)–(11), lifting the rows before truncation and the opposite ring comparison. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimension calculus on all modules, intersections, projections and (2) there. |
| dependency | [C1136](Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Packing and existence by multiplication matrices without regularity. |
| dependency | [C1028](Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) | Greatest natural scalar rank and lower bound for each finite restriction. |
| dependency | [JL21](../audits/literature/JL21/Yin_U002.md#jl21-u002) | Formula by finite restriction and composition for field extensions. |
| dependency | [C1144](Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Height arguments for convexity, products, clearing denominators and adjoining independent values. |
| dependency | [C1148](Yin_C_A1148_v1.md#decision-reviewed-scalar-realization) | Refinement of a valuation and bases in finite degree. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation) | Domination in Tag 00IA for extending and refining valuations. |
| dependency | [C1150](Yin_C_A1150_v1.md#decision-reviewed-finite-orders) | Ordered coefficient rows, polynomial dimension estimate valid over any field and coincidence for tracial ranks. |
| support | [C1145](Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Tracial definition being extended. |

### Decision reviewed-abstract-orders

| Field | Value |
| --- | --- |
| date | 2026-12-21T20:19 |
| status | proved |
| reason | The independent inspection confirms the multiplier test, the bounds and the distribution for arbitrary ranks. In (5) the value \(a>0\) used as a height is finite, now written explicitly as \(0<a<\infty\) in the statement. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All claims including the finite grid, uniqueness on the face, the contrasting example, (2)–(5) and section independence. |
| argument | [Argument](#argument) | Whole argument including (6)–(11), lifting the rows before truncation and the opposite ring comparison. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Dimension calculus on all modules, intersections, projections and (2) there. |
| dependency | [C1136](Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Packing and existence by multiplication matrices without regularity. |
| dependency | [C1028](Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) | Greatest natural scalar rank and lower bound for each finite restriction. |
| dependency | [JL21](../audits/literature/JL21/Yin_U002.md#jl21-u002) | Formula by finite restriction and composition for field extensions. |
| dependency | [C1144](Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Height arguments for convexity, products, clearing denominators and adjoining independent values. |
| dependency | [C1148](Yin_C_A1148_v1.md#decision-reviewed-scalar-realization) | Refinement of a valuation and bases in finite degree. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation) | Domination in Tag 00IA for extending and refining valuations. |
| dependency | [C1150](Yin_C_A1150_v1.md#decision-reviewed-finite-orders) | Ordered coefficient rows, polynomial dimension estimate valid over any field and coincidence for tracial ranks. |
| support | [C1145](Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Tracial definition being extended. |
| review | [R1103](../audits/reviews/Yin_R_A1103_v1.md#finding) | All assertions within the finite height convention for (5), the entire proof and all inputs. |
