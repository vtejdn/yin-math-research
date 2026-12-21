---
author: Yin
---
# Computing a distribution of orders from finitely many coefficient rows

The dimension of a polynomial space gives a relative error bound for the whole distribution function, including jumps.
The matrices in the calculation are over the original algebra.
With a bound on nilpotence indices the calculation becomes exact, even if the group of tracial ranks is dense.
Conversely the finiteness of the set of orders of every linear pencil characterizes such a bound in the rank closure.

I developed this use of [C1145](Yin_C_A1145_v1.md#statement) for Yin on 21 December 2026 UTC, for the nilpotence hypothesis of [C420](Yin_C_A0420_v1.md#central-ranks-and-points) in [A0003](../tasks/Yin_T_A0003_v3.md#contract) and the finiteness issue in [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C972](Yin_C_A0972_v1.md#subspaces-approximating-an-arbitrary-sequence-of-graphs) uses an ordered basis to approximate a graph by a single fixed system.
Here we use the increments from **all** the coefficient rows in order to measure the mass on either side of a moving threshold.

## Statement

### Two bounds from one matrix

Let \(R\) be a unital complex star algebra represented by affiliated operators in a finite von Neumann algebra with a faithful normal tracial state.
Use summed traces on matrices.
Write \(r\) for the resulting rank, \(R_0\) for the star-regular closure of the image and \(E\) for its rank closure.
Consider an \(m\)-by-\(n\) polynomial matrix \(Z(z)\) of total degree at most \(d\) over \(R\), where \(m,n\ge1\) and \(z\) consists of \(k\ge1\) commuting scalar variables.
Let \(\alpha\) be a nonnegative semivaluation on \(\mathbb C[z]\) trivial on nonzero constants.
Use the [measure of orders](Yin_C_A1145_v1.md#a-measure-from-the-ranks) \(\mu=\mu_{Z,\alpha}\) of mass \(n\), including any mass at infinity.

Let \(P_j\) be the image of the polynomials of degree at most \(j\) in the quotient by the ideal of infinite order.
Set \(H_j=\dim_{\mathbb C}P_j\).
Choose a basis of \(P_\ell\) and one of \(P_{\ell+d}\) adapted to order, so each nonzero linear combination has the least order used.
Write their orders as \(\gamma_i\) and \(\beta_j\), respectively.
In these bases form the matrix \(Z_\ell\) of multiplication from \(n\) copies of \(P_\ell\) to \(m\) copies of \(P_{\ell+d}\) with coefficients in \(R\).
Thus the scalar matrices of multiplication by the monomials of \(Z\) are combined with their respective matrix coefficients.

For real \(t\ge0\), use the block rows
\[
  \begin{array}{c|c|c}
   \text{source of rows}&\text{block size}&\text{weight}\\ \hline
   I_{nH_\ell}\text{ at }i& n &\gamma_i\\
   Z_\ell\text{ at }j& m &\beta_j-t
  \end{array}
\]
in order of increasing weight, with output rows of \(Z_\ell\) first at a tie.
At each block take the increase of \(r\) of the stack up to there, starting at rank zero.
Let \(D_\ell(t)\) be the **sum of the increases at the output blocks**.
Then
\[
 \boxed{\quad \frac{D_\ell(t)}{H_{\ell+d}}
      \le \mu([0,t])\le \frac{D_\ell(t)}{H_\ell},\qquad
       \frac{H_{\ell+d}}{H_\ell}
        \le \prod_{i=1}^{k}\frac{\ell+d+i}{\ell+i} .\quad}        \tag{1}
\]
The bounds hold also for \(\mu([0,\infty))\) by passage to the limit.
The two bounds on the mass differ by at most
\[
            n\left(1-\frac{H_\ell}{H_{\ell+d}}\right)
                  \le \frac{nkd}{\ell+d+1}.                      \tag{2}
\]
They integrate to bounds with the same relative factor on \(\int(t-s)_+\,d\mu(s)\).
The number \(D_\ell(t)\) does not depend on basis choices.
It uses only \(\alpha\) in degrees through \(\ell+d\) and ranks on \(R\).

### When a degree bound suffices

Suppose \(b\ge1\) is an integer bounding the nilpotence indices in \(R_0\), equivalently in \(E\).
If \(nb(1-H_\ell/H_{\ell+d})<1\), the mass in (1) can be calculated exactly.
Here is the calculation away from the finite set of differences \(\beta_j-\gamma_i\).
Within each kind of block, refine the order by a valuation with final residue field \(\mathbb C\), using the construction below.
Use bases of distinct refined orders.
For each output block take the space of its values on the kernel of all preceding blocks, on right columns over \(E\).
Then
\[
               \mu([0,t])= r\left(\bigvee_j Q_j\right),             \tag{3}
\]
where \(Q_j\in M_m(E)\) is the projection onto that space.
At a difference or at zero use the answer immediately to the right.
If all matrix ranks on \(R\) lie in \(h^{-1}\mathbb Z\), a simpler formula under \(nh(1-H_\ell/H_{\ell+d})<1\) is
\[
             \mu([0,t])=\frac1h
                         \left\lfloor\frac{hD_\ell(t)}{H_\ell}\right\rfloor
                                    \quad(t\ge0).                  \tag{4}
\]

In particular for the nilpotence bound \(b\), the values of \(\alpha\) in degrees through
\[
                               N=knbd                             \tag{5}
\]
determine the **entire** measure.
Every finite point in its support is a difference of two finite values on polynomials of degree at most \(N\).
There are at most \(\binom{k+N}{k}\) such values before taking differences.
This is a bound on degree, with all complex coefficients allowed.
For one variable of order one, the upper bound \(nbd\) for the largest finite order is attained for square matrices over \(M_b(\mathbb C)\) by a single nilpotent Jordan block of size \(nb\) minus \(z^d I_{nb}\), for \(d>0\).

### A converse on the rank closure

For a unital rank-closed star-regular complex subalgebra \(E\) of an affiliated algebra as above, the following are equivalent.

1. Nilpotence indices of scalar elements of \(E\) are bounded.
2. Every matrix polynomial over \(E\) has finitely supported order measure at every scalar parameter \(\alpha\).
3. For each \(a\in E\) the measure of \(a-z\) at order one has finite support.
4. For every scalar affine pencil \(a+zc+we\) over \(E\) of full rank over the valued scalar field in [C1145 (4)](Yin_C_A1145_v1.md#a-measure-from-the-ranks), the first moment of its order measure is finite.
5. For each two-parameter scalar affine expression over \(E\), some finite degree of the scalar tests determines whether it has full rank at every given \(\alpha\), allowing the degree to depend on the expression.

In 4 and 5, use every nonnegative semivaluation as above.
The full rank condition means zero mass at infinity.
In 5 the two parameters being compared need only agree on tests through the specified degree.
The reverse implications use the ability to sum countably many elements in disjoint corners of \(E\) in the rank metric.
In particular the witnesses need not belong to the starting group ring or even to its regular closure before taking rank limits.

## Argument

### Counting polynomial dimensions

A basis adapted to the order exists since elements of distinct orders are linearly independent and the successive subspaces of order at least a given value form a finite flag in each \(P_j\).
An adapted change of basis preserves the span of the coordinate rows through each group of equal orders, since this span annihilates precisely the subspace of strictly larger order.
This applies on the input side as well as on the output side, where we also precompose the coordinate rows with multiplication.
Changing input coordinates makes a common invertible change on the right of the stack.
Thus the total increase at each group of a given kind of rows of equal weight is unchanged.

As \(t\) increases, an output block passing an input block can only increase its contribution.
Indeed the increase at any row block equals the rank of the block on the common kernel of the earlier ones.
For this equality, take the dimension of each kernel as the number of columns minus the rank, then subtract.
The tie convention therefore makes \(D_\ell\) nondecreasing and right continuous, with possible changes only at the listed differences.
All contributions add to \(nH_\ell\) because the identity rows are present.

For the growth bound, keep the monomials independent of their predecessors in a degree first monomial order, modulo the ideal of infinite order.
The retained exponent vectors form a lower set under coordinatewise comparison, since a dependence on earlier monomials persists under multiplication by a monomial.
The number of retained vectors of degree at most \(j\) is \(H_j\).
Append one slack coordinate to make the total degree \(j\).
Among all such \((k+1)\)-tuples of sum \(j\), the retained fraction is \(H_j/\binom{j+k}{k}\).
This fraction is nonincreasing.
Indeed from a uniform tuple of sum \(j+1\), subtract one in a coordinate chosen proportionally to its value.
The result is uniform at sum \(j\), since for each tuple there the possible parent weights sum to \((j+k+1)/(j+1)\).
A retained tuple stays retained.
This proves the product bound of (1).
The product of the reciprocal factors is at least \(1-\sum_{i=1}^k d/(\ell+d+i)\), giving (2) since \(D_\ell\le nH_\ell\).

### Residual vectors for the two kinds of row

Use the [refinement and diagonal sequence in C1148](Yin_C_A1148_v1.md#separating-every-polynomial-in-a-fixed-degree).
In the fraction field of the polynomial image one can refine the valuation so the final residue field is \(\mathbb C\).
One can then use nested bases of distinct refined orders, with polynomial representatives \(e\).
These are adapted to the original orders, and there are complex tuples \(z_s\) and \(L_s\rightarrow\infty\) such that
\[
  -\log|f(z_s)|/L_s\longrightarrow\alpha(f)\quad(f\in\mathbb C[z]),
  \qquad e'(z_s)/e(z_s)\longrightarrow0
               \quad\text{if }e'\text{ has higher refined order than }e.
                                                                    \tag{6}
\]
Indeed the construction in [C1148 before (2)](Yin_C_A1148_v1.md#from-discrete-orders-to-polynomials) separates the chosen representatives even at tied original values.
Use \(\log(1+\|z_s\|)=o(L_s)\).
Only the two finite bases need the separation.

First take \(t>0\) outside the differences and with \(\mu(\{t\})=0\).
Let \(\Pi_s\) be the graph projection of \(e^{tL_s}Z(z_s)\) in the given representation.
By [C1146 (6)](Yin_C_A1146_v1.md#the-whole-distribution-and-a-pencil) its output compression has trace tending to
\[
                              M(t)=\mu([0,t]).
\]
In fact the integrand for this trace is \(y^2/(1+y^2)\) at rescaled singular value \(y\).
It tends uniformly to one below \(t-\epsilon\) in logarithmic order and to zero above \(t+\epsilon\).
Use weak convergence, then shrink the interval about \(t\).
The input compression therefore has trace tending to \(n-M(t)\).

For an input block let \(P_i\) be the projection defined as in (3) using that block.
Write \(P=\bigvee_i P_i\) and \(Q=\bigvee_j Q_j\).
The ranks of \(P_i,Q_j\) are the respective increments.
All projections and lifts used here exist over \(E\) by [regularity and splitting](Yin_C_A1139_v1.md#subspaces-and-comparison).
Specifically, for a block with projection \(J\), take a matrix of coefficients in the kernel of the preceding stack that maps under this block to \(J\).
Take the corresponding polynomial input with these coefficients and its product by \(Z\), and evaluate at \(z_s\).
In the pair consisting of the input and the rescaled output divide by the scalar of the block in question.
The scalar is \(e(z_s)\) for an input block and \(e^{tL_s}e(z_s)\) for an output block.
Earlier coefficients vanish.
All later terms tend to zero in measure after this division, by (6) within each kind and by strict separation of weights between kinds.
The error from writing the product in the chosen representatives has scalar coefficients of infinite order and tends to zero after the same division.
This uses only fixed affiliated matrix coefficients, including the lifts.

Thus the resulting graph columns converge in measure to the columns of \(J\) in their own coordinates with zeros in the other coordinates.
Writing \(I_{\rm in},I_{\rm out}\) for the coordinate inclusions, it follows that
\[
         (1-\Pi_s)I_{\rm in}P\longrightarrow0,\qquad
         (1-\Pi_s)I_{\rm out}Q\longrightarrow0
                         \quad\text{in measure}.                 \tag{7}
\]
For the individual blocks multiply the column errors by the contractions \(1-\Pi_s\).
For a join use a fixed right factor expressing the join through the horizontal concatenation of the individual projections.
Here we use [continuity of affiliated operations](../audits/literature/FK86/Yin_U001.md#measure-topology-interface).
The two errors in (7) are contractions, so their trace Hilbert norms tend to zero by cutting at any positive singular value and then sending the cut to zero.
Compressing \(\Pi_s\) to these projections gives
\[
 \begin{split}
 \frac{D_\ell(t)}{H_{\ell+d}}&\le r(Q)\le M(t),\\
 n-\frac{D_\ell(t)}{H_\ell}&\le r(P)\le n-M(t).                   \tag{8}
 \end{split}
\]
On each line the first bound uses the mean of the individual projection ranks.
This proves the mass bounds at the indicated \(t\).
Approach every \(t\ge0\) from above through those points to obtain (1).
Integrating the distribution functions gives the assertion on \(\int(t-s)_+\,d\mu(s)\).
The lattice assertion in C1145 puts \(M(t)\) on that same lattice when the input ranks are in \(h^{-1}\mathbb Z\).
The strict error bound in (2), using its first expression, then gives (4).

### A gap on central projections

We give the comparison argument because a discrete **scalar trace** is unnecessary.
In either \(R_0\) or \(E\), the bound \(b\) on nilpotence is equivalent to
\[
                        r(a^b)=r(a^{b+1})\quad\text{for all }a.     \tag{9}
\]
If (9) holds, equality of the nested kernels at this step persists at every later step.
For the other direction, a strict drop gives a nonzero summand \(V\) of \(\ker a^{b+1}\) disjoint from \(\ker a^b\).
The \(b+1\) copies \(V,aV,\ldots,a^b V\) have direct sum, by applying successively \(a^b,a^{b-1},\ldots\) to a relation.
On their sum take the shift to the next copy, zero on the last copy, and extend by zero on a complement.
This is a scalar element of the regular ring, nilpotent of index \(b+1\).
Here finitely generated subspaces of finite free modules split by regularity, as in [C1020](Yin_C_A1020_v1.md#subspaces-over-the-coefficient-ring).
Identity (9) passes to rank limits by [C417](Yin_C_A0417_v1.md#operations-and-limits).
This proves the equivalence of the two bounds in the statement.

For a nonzero central projection \(c\) of \(E\), set \(r_c(A)=r(cA)/r(c)\).
If \(r_c(J)\le r_c(J')\) for two matrix projections on every such cut, the first is equivalent to a summand of the second.
Indeed [central comparison in C1139](Yin_C_A1139_v1.md#subspaces-and-comparison) gives comparability in the two possible directions on complementary central cuts, and the reverse direction can have no nonzero excess by trace faithfulness.
Consequently
\[
   \left.
   \begin{array}{c}
      J\text{ a matrix projection over }E,\\
      r_c(J)\le\delta<1/b\text{ on all nonzero central cuts}
   \end{array}\right\}
                         \quad\Longrightarrow\quad J=0.            \tag{10}
\]
Otherwise work on the central support of \(J\).
There, \(b\) copies fit inside a single scalar coordinate with a nonzero complement.
That complement has a nonzero subprojection equivalent to a summand of \(J\), by their overlapping central supports and comparison.
This puts \(b+1\) equivalent nonzero summands in a single coordinate, contradicting (9) by the shift.
It follows also that two projections whose ranks differ in absolute value by at most \(\delta<1/b\) on every central cut are equivalent.
Apply (10) to the excess on each of the two comparison cuts.

Repeat (8) on each central cut with its normalized trace.
The original representation can be compressed since the projection commutes with the image and its adjoints.
The projections of the coefficient calculations compress to the same cuts by splitting.
The rescaled singular value measures decompose as the corresponding weighted sums on a cut and its complement.
By C1146 their limiting measures have the same decomposition, so no additional atom at \(t\) arises on a positive cut.
In particular \(P\oplus Q\) fits inside \(n\) coordinates.
On every cut the rank of the complement is at most \(n(1-H_\ell/H_{\ell+d})\) by (8).
Under the strict bound in (3) the complement vanishes by (10).
Both upper estimates of (8) are therefore equalities on every central cut.
The equality for \(Q\) continues to hold at every positive \(t\) outside the differences by approaching from the right, since the finite row ordering is locally constant there.

Two parameters agreeing through degree \(\ell+d\) give the same coefficient spaces, filtrations, multiplication matrix in common bases and numbers \(D_\ell(t)\) on every cut.
They might use different refinements for (3).
At any positive \(t\) outside the differences and atoms, their two projections \(Q\) have ranks on every cut differing by at most \(n(1-H_\ell/H_{\ell+d})<1/b\).
They have equal ranks by (10).
This proves equality of the measures.
Take \(\ell=(knb-1)d\) in (2) to get (5).
For a single parameter the ordering is constant between the differences, so (3) gives the support assertion.
The dimension bound follows by independence of polynomials of distinct finite values.
For the sharp example the scalar matrix modulo positive order has rank \(nb-1\) and its determinant has order \(nbd\).
Ordinary elimination over the valuation ring leaves just this last positive order with mass \(1/b\) in the normalized trace.

### Unbounded matrix sizes

Conditions 2, 4 and 5 follow from 1 by the bounds just proved, and 2 implies 3.
We give witnesses against 3, 4 and 5 when 1 fails.

For any prescribed positive integers \(h_j\), \(E\) then has pairwise orthogonal corners containing systems of matrix units of the respective sizes \(h_j\), with nonzero diagonal projections.
To see this, in the current unbounded corner take \(2h_j\) independent equivalent summands by the construction for (9).
They may be made orthogonal, replacing each successive summand by its projection off the sum of its predecessors.
This operation preserves its isomorphism class by independence.
The first \(h_j\) summands admit matrix units by choosing isomorphisms from one of them to the others and their inverses.
No adjoint relation for the off-diagonal units is needed.
The remaining corner is still unbounded.
Indeed its double contains a copy of the original corner as a corner, since the discarded summands embed in the retained ones.
If the retained corner had bound \(b'\), its double would have bound \(2b'\).
Otherwise there would be \(2b'+1\) equivalent nonzero pieces inside two coordinates.
One piece would have rank at most \(2/(2b'+1)\) on every central cut of the retained corner, contradicting (10) there.
The argument applies to that corner since it is again rank closed and star-regular.
This proves the assertion by iteration.

First take \(h_j\rightarrow\infty\).
Let \(a\) be the sum of the forward shifts \(S_j\) on the matrix units, zero off these corners.
All sums of this kind converge in rank because tails are supported on projections with summable traces.
Write \(\epsilon_j>0\) for the trace of one diagonal unit in corner \(j\).
There is mass \(\epsilon_j\) from this corner at \(h_j\) for \(a-z\) by [C1145 (6)](Yin_C_A1145_v1.md#one-parameter), as seen by subtracting successive tails.
This disproves 3.

For the other two witnesses choose an increasing sequence \(s_j\) of positive integers, starting with \(s_1=1\).
Choose corner \(j\) of size \(h_j=s_j+1\) and only then choose \(s_{j+1}\), large enough that
\[
                     \epsilon_j s_{j+1}\ge1,\qquad
                       s_{j+1}>(j+1)s_j .
\]
Use diagonal positions \(0,\ldots,s_j\), with matrix units \(e^{(j)}_{uv}\) and forward shift \(S_j=\sum_{v<s_j} e^{(j)}_{v+1,v}\).
Define
\[
 \begin{split}
   P&=\sum_j e^{(j)}_{00},\qquad S=\sum_j S_j,\qquad
   B=\sum_j\sum_{i=1}^j e^{(j)}_{0,s_i},\\
   X(z,w)&=1-P-B-zS+wP .
 \end{split}
\]
Use the order at \(z=T,\ w=\sum_{i\ge1}T^{s_i}\) in formal power series.
Within corner \(j\), the rows after the first have equations \(u_v-zu_{v-1}\).
Clearing these unit pivots leaves
\[
                           w-\sum_{i=1}^j z^{s_i}
\]
as the first coefficient, of order \(s_{j+1}\).
The mass from that unit is \(\epsilon_j\) and all the other units in the corner give order zero.
Indeed the row and column changes are invertible over \(E\) with the integral scalars adjoined on this finite part, and the scalar formula for a projection follows from [C1145](Yin_C_A1145_v1.md#the-extension-at-one-height) or [C1136](Yin_C_A1136_v1.md#scalar-extension).
The calculation on finitely many corners determines the whole measure in the limit.
Replacing the unused tail by identity changes each height rank by at most the ordinary trace of its supporting projection, tending to zero.
Thus the measure has no mass at infinity but has infinite first moment, disproving 4.

Finally the displayed formal tuple has no nonzero polynomial relation.
For a polynomial \(f\) of total degree \(l\), a zero would imply that \(f(T,\sum_{i\le j}T^{s_i})\) has order at least \(s_{j+1}\), exceeding its degree bound \(l s_j\) for large \(j\).
This gives infinitely many distinct roots in \(\mathbb C(T)\) for a nonzero polynomial in its second variable, an impossibility.
In each fixed degree there are only finitely many finite orders.
Truncating \(w\) beyond their maximum therefore preserves all tests in that degree, yet makes the remaining pivot zero for the corner corresponding to the last retained exponent.
This gives positive mass at infinity, disproving 5.

## Current assessment

[Selected decision](#decision-reviewed-finite-orders)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T20:01 |
| status | open |
| reason | Inspect both row estimates, the exact calculation using central cuts and the three tests of failure for unbounded indices. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounds (1)–(2), finite calculations (3)–(5), sharp example and equivalence of the five conditions. |
| argument | [Argument](#argument) | Whole argument including the refined orders, convergence of graph columns, the gap and both examples in disjoint corners. |
| dependency | [C1145](Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Measures, lattice, elementary changes, endpoints and the tails at powers. |
| dependency | [C1148](Yin_C_A1148_v1.md#decision-reviewed-scalar-realization) | Refinement, bases and choice of complex sequence in (6). |
| dependency | [C1146](Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Logarithmic weak convergence for fixed coefficients, also on central cuts. |
| dependency | [C1139](Yin_C_A1139_v1.md#decision-reviewed-central-rows) | Projection calculus and central comparison, including the case of projections of different sizes. |
| dependency | [C1020](Yin_C_A1020_v1.md#subspaces-over-the-coefficient-ring) | Splitting over regular rings. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank limits, operations, closure and relative inverses. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Continuity of the affiliated operations in measure. |
| dependency | [C1136](Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Product of a scalar with an idempotent in the calculation on each corner. |
| support | [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Comparison with the use of one fixed system to approximate a graph. |
| support | [C420](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | The nilpotence hypothesis in the group problem. |

### Decision reviewed-finite-orders

| Field | Value |
| --- | --- |
| date | 2026-12-21T20:10 |
| status | proved |
| reason | The independent reading confirms the two bounds, finite degree and exact calculation, and the rank closure converse. The polynomial growth factor also follows by iterating [Boij and Smith, Theorem 2.1](../audits/literature/BS15b/readme.md#yin). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Bounds (1)–(2), finite calculations (3)–(5), sharp example and equivalence of the five conditions. |
| argument | [Argument](#argument) | Whole argument including the refined orders, convergence of graph columns, the gap and both examples in disjoint corners. |
| dependency | [C1145](Yin_C_A1145_v1.md#decision-reviewed-tracial-orders) | Measures, lattice, elementary changes, endpoints and the tails at powers. |
| dependency | [C1148](Yin_C_A1148_v1.md#decision-reviewed-scalar-realization) | Refinement, bases and choice of complex sequence in (6). |
| dependency | [C1146](Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Logarithmic weak convergence for fixed coefficients, also on central cuts. |
| dependency | [C1139](Yin_C_A1139_v1.md#decision-reviewed-central-rows) | Projection calculus and central comparison, including the case of projections of different sizes. |
| dependency | [C1020](Yin_C_A1020_v1.md#subspaces-over-the-coefficient-ring) | Splitting over regular rings. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank limits, operations, closure and relative inverses. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Continuity of the affiliated operations in measure. |
| dependency | [C1136](Yin_C_A1136_v1.md#decision-reviewed-valuation-product) | Product of a scalar with an idempotent in the calculation on each corner. |
| support | [C972](Yin_C_A0972_v1.md#decision-reviewed-pointwise-uniformity) | Comparison with the use of one fixed system to approximate a graph. |
| support | [C420](Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) | The nilpotence hypothesis in the group problem. |
| review | [R1101](../audits/reviews/Yin_R_A1101_v1.md#finding) | All statements, the proof, both constructions and the stated inputs, including the graph formula used in (7). |
