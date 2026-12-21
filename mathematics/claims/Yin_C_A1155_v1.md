---
author: Yin
---
# Computing distributions of orders by finitely many comparisons over any algebraically closed field

Orders of several variables can have different scales, with one exceeding every multiple of another.
A matrix still has a distribution of orders.
At any desired accuracy one finite table describes that distribution at all cuts, even for an arbitrary Sylvester rank.
If the rank takes values on a lattice, one table gives the exact answer.
There is no divisibility requirement on the value group.

I developed this result for Yin on 21 December 2026 UTC to compare the scalar tests of [C1153](Yin_C_A1153_v1.md#statement) at successive scales in [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract).
The argument uses the order distribution for an exact point in [C1151](Yin_C_A1151_v1.md#the-distribution-for-any-exact-point).

## Statement

### A distribution on cuts

Let \(k\) be algebraically closed of any characteristic, \(R\) a unital \(k\)-algebra and \(r\) a normalized Sylvester matrix rank on \(R\).
Write \(r_L\) for its [greatest extension](Yin_C_A1028_v1.md#maximal-extensions) to \(R\otimes_k L\) for a field extension \(L/k\).
Let \(Z(z)\) be an \(m\)-by-\(n\) polynomial matrix over \(R\) in \(p\) commuting scalar variables of total degree at most \(d\), where \(m,n,p\ge1\) and \(d\ge0\).
Let
\[
           \alpha:k[z]\longrightarrow \Gamma_{\ge0}\cup\{\infty\}
\]
be a semivaluation trivial on nonzero constants, for any totally ordered abelian group \(\Gamma\).
It takes zero to infinity, sums to at least the minimum and products to sums.
A cut \(I\) here means any initial segment of \(\Gamma_{\ge0}\), including the empty and full segments.
It excludes \(\infty\).

Use \(P_j,H_j,Z_\ell\) and the input and output blocks of [C1150](Yin_C_A1150_v1.md#two-bounds-from-one-matrix) over \(k\).
Thus \(P_j\) is the space of polynomials through degree \(j\) modulo those of infinite order and \(H_j=\dim_k P_j\).
Choose bases adapted to order, so a nonzero combination has the least order used.
Such bases exist by taking successive complements in a finite flag.
Use multiplication by \(Z\) from \(P_\ell\) to \(P_{\ell+d}\) to form \(Z_\ell\) with entries in \(R\), keeping the \(n\) inputs and \(m\) outputs.
Stack the blocks of \(I_{nH_\ell}\) and \(Z_\ell\), each kind sorted by increasing order of the corresponding basis elements.
Place an output of order \(\beta\) before an input of order \(\gamma\) precisely if
\[
                          \beta-\gamma<0
               \quad\text{or}\quad \beta-\gamma\in I.
\]
Let \(D_\ell(I)\) be the sum of rank increments at the output blocks.

There is a unique distribution of total mass \(n\), specified by the masses \(M(I)\) on these cuts with the remaining mass at infinity, such that
\[
       \boxed{\quad \frac{D_\ell(I)}{H_{\ell+d}}
                      \le M(I)\le\frac{D_\ell(I)}{H_\ell}
                       \quad(\ell\ge0).\quad}                       \tag{1}
\]
The width of this interval is at most \(npd/(\ell+d+1)\).
For real orders these are precisely the masses of C1151.
For general orders the distribution is a uniform limit on all cuts of finite atomic measures on \(\Gamma_{\ge0}\cup\{\infty\}\).
It also defines a regular Borel measure on the compactification specified below.
The mass at finite orders is \(r_K(Z(z))\) for \(K\) the fraction field modulo the ideal of infinite order.
The mass at zero is given by the corresponding rank on the residue field applied to the reduction.

The construction commutes with order preserving group homomorphisms, allowing collapse of positive orders to zero, by taking inverse images of cuts.
It is also unchanged on extending the algebraically closed constant field to any algebraically closed \(L\) with \(r_L\), provided the new semivaluation restricts to the old one.
When comparing different ordered groups we use the induced cuts on the original group of values.

### Finite tables

Fix \(\epsilon>0\).
There is a finite list in \(k[z]\) such that testing infinite values and comparisons \(\alpha(f)\le\alpha(g)\) within the list gives the following rule.
Each outcome specifies a fixed finite list of nonnegative weights of sum \(n\), at infinity or at positions
\[
                   \alpha(f)-\alpha(g)\ge0
                     \qquad(\alpha(f),\alpha(g)<\infty).           \tag{2}
\]
Here \(f,g\) are members of the list.
The masses of the resulting atomic measure differ from \(M(I)\) by less than \(\epsilon\) simultaneously on all cuts, for all \(\Gamma,\alpha\).
The polynomials for the **positions** can have degree at most \(\ell+d\) for any \(\ell\ge0\) with \(npd/(\ell+d+1)<\epsilon\).

If \(r\) takes values in \(h^{-1}\mathbb Z\) with \(h\) a positive integer, one may take an **exact** table with \(nh\) weights of \(1/h\), using degree at most \(pnhd\) for the positions.
Indeed at \(\ell=(pnh-1)d\) one has
\[
              M(I)=\frac{1}{h}
                     \left\lfloor hD_\ell(I)/H_\ell\right\rfloor .   \tag{3}
\]
We give no degree bound for all the comparisons selecting a rule.

More generally the tables work uniformly on any compact family of ranks for the topology of uniform convergence on matrices of each fixed size in each finite-dimensional coefficient space, as in [C1152](Yin_C_A1152_v1.md#statement).
Here the rule may first select among finitely many open sets of ranks covering the family, with any choice on overlaps.
For an exact table assume a common \(h\).

## Argument

### Transferring finitely many filtered spaces to one curve

Realize the semivaluation by a tuple \(x\) in a valuation ring, taking the fraction field above and extending the valuation to an algebraic closure by [valuation domination](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation).
We can work inside any algebraically closed valued extension.
The residue field \(l\) is algebraically closed and has a section containing \(k\).
Indeed lift a transcendence basis over \(k\) and take the relative algebraic closure of the resulting rational function field.
The valuation is trivial there, and reduction identifies this field with \(l\), as in [C1151](Yin_C_A1151_v1.md#realizing-the-parameters-and-a-single-variable).
If there is already a larger algebraically closed field of constants of value zero, start with it.

Take finitely many finite-dimensional spaces of polynomials at \(x\), each over any one of these constant fields.
We can realize all their order flags by a single tuple \(x(T)\in l[[T]]^p\), with the ordinary order in \(T\).
The same construction preserves any prescribed finite list of signs of integer linear combinations of the finite orders, keeping zeros zero.
Here the finite orders to be compared may include those of additional nonzero polynomials at \(x\).

To prove this choose an adapted basis of each space of values, using polynomial representatives.
For each tie in a basis divide its members by one of them.
Their residues are linearly independent over the corresponding constants by adaptation.
Besides the nonzero basis elements and additional tests, mark each nonzero difference between a tied ratio and the lift of its residue.
Adjoin all tied ratios to the algebra generated over \(l\) by the coordinates of \(x\).
All generators are integral for the valuation.

Apply [the regular local ring construction of C1154](Yin_C_A1154_v1.md#a-finite-list-in-a-regular-local-ring) to this finitely generated integral \(l\)-algebra and the marked list.
That construction works for the present ordered group.
Indeed [de Jong's Theorem 4.1](../audits/literature/dJ96/readme.md#yin) applies to the zero set of the product on the integral affine variety.
The finite extension of function fields embeds in our algebraically closed field.
Scaling a finite list of projective coordinates by one of least value locates the center as in C1154, without a real value group hypothesis.
The resulting regular local ring is dominated by our valuation ring, has residue field \(l\) and makes every marked element a monomial in parameters \(y_1,\ldots,y_b\) times a unit.
We use the same [regular local ring facts](../audits/literature/The26b/readme.md#yin-on-regular-parameters).
The completion is \(l[[y_1,\ldots,y_b]]\), since the degree pieces have the corresponding monomial bases and the coefficient field maps onto the residue field.

Prescribe comparisons between all basis orders, the indicated extra signs and positivity of all positive marked orders.
These are finitely many homogeneous linear equalities and strict inequalities with integer coefficients on the positive values of \(y_j\).
They have a solution by positive integers.
Indeed first work in the divisible hull of the ordered group.
Eliminate equalities by rational substitution and eliminate a remaining variable by requiring each strict lower bound to be less than each strict upper bound.
The projected system is still feasible, so in the end there is no contradictory constant condition.
In reverse order choose rational values between the bounds and clear denominators.
For \(b=0\) there is no choice to make.

Substitute the corresponding positive powers of \(T\) for the parameters.
Units retain nonzero constant term.
The marked differences of positive order still have positive order and all zero identities persist.
The tied ratios therefore retain their residues, so the bases stay adapted, with exactly the same flags and linear identities.
This proves the assertion, including simultaneous use of different constant fields.

### Bounds, endpoints and functoriality

At fixed \(\ell\), a change of adapted bases preserves the flags of row spaces through whole tied blocks of each kind.
Indeed the new coordinates of order at most a given value use only old coordinates up to that value, and conversely.
An input change also acts by a common invertible change on the columns.
Thus \(D_\ell(I)\) is well defined.
It can change only at the nonnegative differences \(\beta-\gamma\).
At the empty cut the sum is zero, since an output of order \(\beta\) uses only inputs of order at most \(\beta\).

For any finitely many indices \(\ell\) and cuts, transfer the polynomial spaces through the required degrees, also preserving all comparisons between the differences and zero and between every pair of differences.
One can replace each nonempty cut by a nonnegative real threshold for the new orders that includes exactly the same nonnegative differences.
Indeed zero is included, and the finitely many selected differences precede every excluded one.
The empty cut always gives zero.
Thus [C1151 (4)](Yin_C_A1151_v1.md#the-distribution-for-any-exact-point) supplies a common value in the intervals of (1) at the respective indices for each cut.
By [the dimension estimate of C1150](Yin_C_A1150_v1.md#counting-polynomial-dimensions),
\[
 n(1-H_\ell/H_{\ell+d})\le npd/(\ell+d+1).
\]
Since \(D_\ell(I)\le nH_\ell\), this proves the width assertion.
Compactness of closed intervals gives existence in (1), and the width gives uniqueness.
For a real group of values the real measure satisfies these bounds also at open ends by limits from below.

The functions \(D_\ell(I)/H_\ell\) are nondecreasing in \(I\).
For this assertion alone, move outputs past inputs one pair at a time toward the front of the stack.
The increment at the output can only increase.
Indeed the sum of ranks after adjoining either block separately to a common prefix is at least the rank of the prefix plus that of the joint stack, by the rank inequality for block triangular matrices after subtracting the common prefix in the second column of a block diagonal sum.
On inputs \((x,x+y)\) the two prefix equations can be written as \(Ax,Ay\).
Ordering \(Ax,Bx,Cx+Cy\) first and \(Ay\) last gives diagonal blocks \([A;B;C]\) and \(A\).
This gives the required inequality.
With the remaining mass at infinity these functions therefore give finite atomic measures, converging uniformly on cuts by (1).

For a compact model, map \(a\in\Gamma_{\ge0}\cup\{\infty\}\) to the bits \((1_{a\in I})_I\) and take the closure of the image in the product of two-point spaces.
The coordinate sets are nested and clopen.
The atomic measures converge on their finite Boolean combinations and hence on all continuous functions by uniform approximation with finite-coordinate functions.
[Riesz representation](../audits/literature/BHV08/readme.md#regular-probability-measures) gives the asserted regular Borel measure with these cut masses.
The complement of the full finite cut consists of just the point for infinity.

For the total finite cut one has \(D_\ell=r(Z_\ell)\).
By [the finite restriction bounds of C1028](Yin_C_A1028_v1.md#every-finite-restriction-bounds-the-competitor), applied on columns by transposition as in C1151, these ranks divided by \(H_\ell\) tend to the greatest extension rank over the fraction field.
For clarity, multiplication by \(Z\) into the span through degree \(\ell+d\) gives the lower bound \(H_\ell r_K(Z)\).
For the upper bound one can also take an ultralimit of the normalized restrictions on all matrices with polynomial coefficients, adding a fixed finite degree to the target space as needed.
This defines a rank because enlarged target spaces preserve rank, the excess dimensions divided by \(H_\ell\) tend to zero and the rank axioms apply to the restrictions.
For a product use the middle space enlarged by the degree of the first map applied, whose excess changes the normalized rank of the other map by \(o(1)\).
A nonzero scalar polynomial has full rank by injectivity.
One can thus evaluate a field matrix by the rank of a polynomial numerator after clearing denominators.
The rank inequality for products with a full scalar matrix gives independence of denominator, and clearing common denominators gives the rank axioms on the field.
Greatestness gives the upper bound.

For an order preserving group homomorphism, the same adapted bases work for the coarser orders.
The order between the two kinds of blocks for a nonempty cut is unchanged when pulling the cut back.
For an empty cut both sums are zero.
This proves functoriality.
To identify the mass at zero, work over a valued field containing the tuple and extend the constants to an algebraically closed section of its residue field, as justified next.

For the change of constants, realize the larger parameter in an algebraically closed valued field and transfer the spaces for **both** constant fields at the same time.
At any fixed index and cut we have the two intervals in (1) and a single real threshold after transfer.
The two real order measures for the curve agree.
In fact the greatest extensions compose by [C1028](Yin_C_A1028_v1.md#decision-reviewed-maximal-extension), so the constant rank on the common residue field is the same starting from either field.
Use [C1151 (1)–(2)](Yin_C_A1151_v1.md#statement) in a common valued extension with real value group and a section containing the larger constants.
Consequently the two intervals intersect.
Their widths tend to zero, proving the assertion.

On extending to the full residue field with its section, choose adapted bases of distinct orders in the spaces of values.
Indeed each nonzero graded piece has dimension one by division and reduction.
At the zero cut, the output at order \(\beta\) uses only inputs of smaller order, which precede it, and possibly an input of that same order.
Choose nested bases.
On the input of matching order the coefficient is exactly the reduction of \(Z\) by division by the common basis element.
All earlier outputs use only earlier inputs.
Thus \(D_\ell(\{0\})\) is \(H_\ell\) times the reduction rank.
This proves the assertion at zero, also over the original residue field by restriction of greatest extensions.

### Lattice values

Suppose \(r\) takes values in \(h^{-1}\mathbb Z\).
Every greatest field extension has that property by [C1152 (2)](Yin_C_A1152_v1.md#passing-to-an-ultraproduct-of-residue-fields), since a bounded supremum of lattice values is on the lattice.
Along the curve constructed above, \(Z(x(T))\) has power series coefficients over \(R\otimes_k l\).
At any bounded range of heights truncate at an integer strictly above the range.
By the rank formula at each height in C1151 this leaves the integrated distribution unchanged throughout the range.
Take the right derivative in its interior.
The [one-variable formula of C1151](Yin_C_A1151_v1.md#realizing-the-parameters-and-a-single-variable) now puts the mass through every finite real threshold on the lattice.
Applying the curve argument to one cut and an increasing finite list of indices shows that \(M(I)\) lies on the same closed lattice.
The width of (1) at \(\ell=(pnh-1)d\) is strictly below \(1/h\), which gives (3).
In particular all changes occur at differences in (2) within the stated degree.

### Continuity of the masses at a specified position

Record a parameter by all bits \(\alpha(f)\le\alpha(g)\), including comparisons with \(\alpha(0)\).
This is a compact space.
Indeed any ultralimit of bit patterns is realized by the tuple in an ultraproduct of valued fields with orders in the ordered group ultraproduct.
The bits determine the ordered group generated by the finite values up to the canonical isomorphism, since all comparisons of sums are comparisons on products.

Consider the full finite cut, or either of the cuts
\[
          [0,\alpha(f)-\alpha(g)],\qquad
          [0,\alpha(f)-\alpha(g))
                                                                    \tag{4}
\]
on the clopen domain where the position is finite and nonnegative.
We prove that \(M\) at each such cut is continuous in the bits and the given topology of ranks.
By [C1152 (1)](Yin_C_A1152_v1.md#statement) it suffices to hold \(r\) fixed.
Indeed its estimate works for our cuts by transferring the polynomial spaces to a curve simultaneously for the two ranks at any finite list of indices.
Use the same threshold for the two ranks and let the number of indices tend to infinity.

Realize each parameter at index \(i\) in an algebraically closed valued field with a section of its residue field \(l_i\) over \(k\).
In the field ultraproduct the residue field and the section are the ultraproducts of these, with \(L=\prod_{\mathcal U}l_i\) algebraically closed.
This follows directly by choosing representatives, and by taking roots at the indices.
Use the change of constants to \(L\) at the limit and to \(l_i\) at the indices.
At any fixed \(\ell\) choose bases of distinct orders over \(L\) in the two scalar spaces.
Take polynomial representatives with coefficients in this section and represent every coefficient at the indices.
On a set in the ultrafilter all the finitely many orders remain distinct within each basis, all comparisons for the chosen cut agree and the linear expressions for the finitely many spanning monomials remain identities.
Thus the specialized bases are adapted and the multiplication matrices specialize exactly.
By [C1152 (3)](Yin_C_A1152_v1.md#passing-to-an-ultraproduct-of-residue-fields) all ranks of the finite stacks with moving coefficients tend along the ultrafilter to their \(r_L\)-ranks.
It follows from (1), on letting \(\ell\) tend to infinity, that the masses converge.
In particular the application to a specified position is valid even when it carries positive mass.

### Choosing the tables

At one rank and parameter use the step distribution \(D_\ell/H_\ell\) with the remaining mass at infinity, or use (3) in the lattice case.
Record the finitely many positions in (2) with the indicated polynomial representatives and require their comparison pattern, including ties, to persist.
Comparison of two differences is a comparison on products.
Prescribe a neighborhood on which the full finite mass and the masses at both cuts in (4) for all listed positions change by less than the slack between the error bound and \(\epsilon\).
Use equality of these masses in the lattice case, by continuity and discreteness.
At the new parameter put the same weights at the newly evaluated positions.
Both ends of every interval between positions now satisfy the required approximation, using the strict cut at its upper end.
Every intermediate cut follows by monotonicity.
The same reasoning uses zero at the beginning and the full finite mass at the end.
This proves the local rule.

Take a finite subcover by products of open rank sets and cylinders in the bits.
Use the union of their polynomial lists, including the products used in comparisons.
For each rank, finitely many of the cylinders whose rank sets contain it cover the parameter space.
Intersect the corresponding rank sets to get a neighborhood with the same available rules.
There are only finitely many such intersections to consider.
This gives the asserted finite tables.

## Current assessment

[Selected decision](#decision-reviewed-ordered-groups)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T20:46 |
| status | open |
| reason | The use of simultaneous order flags, finite tables and arbitrary ordered groups requires independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All cuts, endpoints, maps on orders, extension of constants, exact and approximate tables and the degree bounds for positions. |
| argument | [Argument](#argument) | Whole argument including simultaneous passage to a power series curve and the topology of comparison bits. |
| dependency | [C1151](Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) | Rank and distribution, coefficient sections, ordered rows at real thresholds and the one-variable formula. |
| dependency | [C1150](Yin_C_A1150_v1.md#decision-reviewed-finite-orders) | Row construction and polynomial dimension estimate. |
| dependency | [C1154](Yin_C_A1154_v1.md#decision-reviewed-greatest-valued-extensions) | Construction at a center on a regular alteration, extended here to arbitrary ordered groups. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation) | Domination to extend the valuation. |
| dependency | [dJ96](../audits/literature/dJ96/readme.md#yin) | Theorem 4.1 with the definitions of alteration and strict normal crossings, accepted at the statement level. |
| dependency | [The26b on regular rings](../audits/literature/The26b/readme.md#yin-on-regular-parameters) | Graded monomials, regular intersections and prime parameters. |
| dependency | [BHV08](../audits/literature/BHV08/readme.md#regular-probability-measures) | Riesz representation of a positive functional on the compact space of bits. |
| dependency | [C1028](Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) | Greatest scalar extensions, finite restriction on columns and composition. |
| dependency | [C1152](Yin_C_A1152_v1.md#decision-reviewed-moving-exact-points) | Estimates (1)–(3) for ranks at moving parameters, specialization and ultraproducts of fields. |
| support | [C1153](Yin_C_A1153_v1.md#decision-reviewed-finite-parameters) | Previous exact finite rule for semisimple tracial completions. |

### Decision reviewed-ordered-groups

| Field | Value |
| --- | --- |
| date | 2026-12-21T20:51 |
| status | proved |
| reason | Independent inspection confirms simultaneous transfer to a single curve, the bounds on every cut and the finite tables. The geometric input uses the stated regular alteration theorem. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All cuts, endpoints, maps on orders, extension of constants, exact and approximate tables and the degree bounds for positions. |
| argument | [Argument](#argument) | Whole argument including simultaneous passage to a power series curve and the topology of comparison bits. |
| dependency | [C1151](Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) | Rank and distribution, coefficient sections, ordered rows at real thresholds and the one-variable formula. |
| dependency | [C1150](Yin_C_A1150_v1.md#decision-reviewed-finite-orders) | Row construction and polynomial dimension estimate. |
| dependency | [C1154](Yin_C_A1154_v1.md#decision-reviewed-greatest-valued-extensions) | Construction at a center on a regular alteration, extended here to arbitrary ordered groups. |
| dependency | [The26b](../audits/literature/The26b/Yin_U001.md#finite-extension-valuation) | Domination to extend the valuation. |
| dependency | [dJ96](../audits/literature/dJ96/readme.md#yin) | Theorem 4.1 with the definitions of alteration and strict normal crossings, accepted at the statement level. |
| dependency | [The26b on regular rings](../audits/literature/The26b/readme.md#yin-on-regular-parameters) | Graded monomials, regular intersections and prime parameters. |
| dependency | [BHV08](../audits/literature/BHV08/readme.md#regular-probability-measures) | Riesz representation of a positive functional on the compact space of bits. |
| dependency | [C1028](Yin_C_A1028_v1.md#decision-reviewed-maximal-extension) | Greatest scalar extensions, finite restriction on columns and composition. |
| dependency | [C1152](Yin_C_A1152_v1.md#decision-reviewed-moving-exact-points) | Estimates (1)–(3) for ranks at moving parameters, specialization and ultraproducts of fields. |
| support | [C1153](Yin_C_A1153_v1.md#decision-reviewed-finite-parameters) | Previous exact finite rule for semisimple tracial completions. |
| review | [R1107](../audits/reviews/Yin_R_A1107_v1.md#finding) | All statements and arguments, nine dependencies and the comparison with C1153. |
