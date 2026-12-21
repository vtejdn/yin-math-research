---
author: Yin
---
# Uniform comparison of singular value distributions at all scales

Two tracial realizations that give the same matrix ranks may have different laws.
For each polynomial matrix and each allowed loss of mass, however, their singular values at the same scalar parameters agree up to a bounded factor in the sense of the two tail inequalities below.
The factor works at **every** threshold and is uniform in the parameters on a polydisc.
Even the parameters may change if a finite list of polynomial magnitudes agrees to within a prescribed factor.

I developed this comparison for Yin on 21 December 2026 UTC, applying the two kinds of observations of [C1078](Yin_C_A1078_v1.md#definition) to [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0005](../tasks/Yin_T_A0005_v1.md#contract), [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract).
[C1146](Yin_C_A1146_v1.md#the-whole-distribution-and-a-pencil) gives weak limits after dividing logarithms by a scale tending to infinity.
Here the error in a logarithm can be bounded independently of that scale.

## Statement

### Two kinds of data

Fix a unital algebra \(R\) over an algebraically closed field \(k\), a normalized Sylvester matrix rank \(r\) on it and a polynomial matrix \(Z(z)\) over \(R\) in a finite tuple of commuting scalar variables.
Use \(n\ge1\) columns.
We compare measures \(\nu\) of mass \(n\) on \(\mathbb R\cup\{\infty\}\) with distribution functions \(N(t)=\nu((-\infty,t])\).

* For a nonnegative real semivaluation \(\alpha\) on \(k[z]\) trivial on nonzero constants, use the [distribution of orders](Yin_C_A1151_v1.md#the-distribution-for-any-exact-point) \(\nu=\mu_{r,Z,\alpha}\).
  The scalar data are \(a(P)=\alpha(P)\) for \(P\in k[z]\).
  Put \(b_0=0\).
* Over \(k=\mathbb C\), suppose \(R\) is a star algebra and fix one or two unital star representations by affiliated operators in finite von Neumann algebras with faithful normal tracial states, inducing \(r\).
  Use summed traces on matrices.
  One may take either representation, any complex tuple \(z\) and any \(L>0\).
  With \(\sigma\) the spectral measure of the absolute value of the represented \(Z(z)\), put
  \[
       \nu=(-\log(s)/L)_*\sigma,\qquad
       a(P)=-\log|P(z)|/L,\qquad
       b_0=(1+\log^+\|z\|_\infty)/L,
  \]
  with \(-\log0=\infty\) and \(\log^+0=0\).
  We keep negative logarithmic orders.

For each \(\epsilon>0\) there are a finite list \(\mathcal P\subset k[z]\) and a real \(C\ge1\) as follows.
Take any two data sets, of either kind, and any \(b>0\) at least as large as their two \(b_0\)'s.
At each \(t\in\mathbb R\) set \(A=C(\max(t,0)+b)\).
Then
\[
 \boxed{
 \begin{split}
   &|\min(a_1(P),A)-\min(a_2(P),A)|\le b\quad(P\in\mathcal P)\\
   &\hspace{35mm}\Longrightarrow\quad
                      N_1(t)\le N_2(t+Cb)+\epsilon .
 \end{split}}                                                       \tag{1}
\]
The same conclusion holds with the indices exchanged.
The constant may depend on the chosen representations.
If \(r\) takes values on a fixed lattice \(h^{-1}\mathbb Z\), \(h\) a positive integer, the list may be fixed independently of \(\epsilon\).
This also holds for a tracial rank when the rank closure of its star-regular closure is semisimple Artinian.

### Uniformity over groups

Fix a number of marked generators and let \(Z\) be an **integer** word matrix polynomial, allowing inverse letters.
Use the regular representations of any two marked groups satisfying \(D(G)\), the nonnegative omitted-zero logarithmic determinant bound for square integral group matrices.
Use complex parameters, or [the real semivaluations on integer polynomials of C1144](Yin_C_A1144_v1.md#varying-the-group-and-the-valued-parameters).
Then (1) holds with one finite list in \(\mathbb Z[z]\) and one constant for the entire class, subject only to agreement of the two groups on a fixed finite set \(\mathcal W\) of word relations.
Both lists may depend on \(\epsilon\).
On the subclass with all complex ranks in \(h^{-1}\mathbb Z\) for one fixed \(h\), the two lists of [C1153](Yin_C_A1153_v1.md#integer-coefficients-and-finitely-many-word-relations) work for every \(\epsilon\).

In fact at every \(\epsilon>0\) the groups satisfying \(D(G)\) admit [finite tables as in C1155](Yin_C_A1155_v1.md#finite-tables) to within \(\epsilon\) on every cut, with integer polynomial tests and finitely many word relations.
Here one can start with semivaluations on complex polynomials in any ordered abelian group and use their restrictions.
There is no lattice hypothesis for this assertion.
We give no degree bound after descent to the integers.

### Consequences at ordinary thresholds

For two represented matrices at the same \(z\) in the unit polydisc take \(L=1,\ b=1\).
Writing \(\sigma_j\) for their singular value measures, (1) gives
\[
             \sigma_1([e^C s,\infty))\le
                        \sigma_2([s,\infty))+\epsilon
                               \qquad(s>0).                       \tag{2}
\]
This holds in both directions.
For two representations on the same algebra, having (2) in both directions for every matrix and every \(\epsilon>0\), even just for constant matrices, is equivalent to equality of their matrix ranks.
Indeed take \(s\downarrow0\) and then \(\epsilon\downarrow0\).

For just one representation there is also a lower bound away from zero outside a set of small mass.
In the unit polydisc set
\[
           q(z)=\min\big(\{1\}\cup
              \{|P(z)|: P\in\mathcal P,\ P(z)\ne0\}\big).
\]
There are \(c,D>0\), uniform also in the group version, such that
\[
                  \sigma_{Z(z)}((0,c\, q(z)^D))\le\epsilon .        \tag{3}
\]
Indeed use the valuation with value zero on nonvanishing evaluations and infinity on the others.
Its mass at zero is the represented rank by C1151.
At \(t=0\) compare it to the represented data at \(L=1\), taking \(b\) equal to \(1-\log q(z)\) plus a common upper bound for the positive log magnitudes on the list.
The infinite values agree.
Subtracting the mass at singular values at least \(e^{-Cb}\) from the rank gives (3).
None of these bounds controls an unbounded logarithmic moment on the exceptional mass.

## Argument

### Choosing finite tests of orders

Take the table of C1155 with error less than \(\epsilon/4\).
In the lattice case take its exact table.
For a tracial rank with semisimple Artinian closure, the finite table of [C1153](Yin_C_A1153_v1.md#complex-coefficients) also works on arbitrary ordered groups.
Indeed transfer the table comparisons, the differences giving its positions and all order flags through any fixed degree to a single power series curve as in [C1155](Yin_C_A1155_v1.md#transferring-finitely-many-filtered-spaces-to-one-curve).
Preserve the relative order of all positions and all nonnegative differences from the chosen bases.
Each nonempty cut selects the same initial part of these finitely many differences as some nonnegative real threshold after transfer.
The table answer must then lie in the interval of C1155 (1) for the corresponding row calculation.
That width tends to zero.
This reasoning applies also to the integer and word tables of C1153 in the group case.

We explain the group version without a lattice.
Regard the regular ranks as ranks on the algebra of the marked free group, using coefficients first in \(\mathbb C\), then in \(F=\overline{\mathbb Q}\).
The marked groups with \(D(G)\) form a compact space by [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) and the closed conditions on normal subgroups.
Their ranks vary continuously even for the topology of C1155.
In fact [C1144 (4)](Yin_C_A1144_v1.md#varying-the-group-and-the-valued-parameters) on parameters with orders zero and infinity gives joint continuity of the rank as a function of the group and the polynomial vanishing pattern in all entries of a fixed word template.
Integrate \((1-s)_+\) against the order measure.
The vanishing patterns form a compact space and include those of all complex tuples.
This proves uniform convergence in the coefficients, which suffices since a finite-dimensional coefficient space has bounded word support.

Apply C1155 over \(F\).
The change of constants there recovers the answer over \(\mathbb C\), since the regular rank over \(\mathbb C\) is the greatest extension of the rank over \(F\).
Indeed use [C1140](Yin_C_A1140_v1.md#decision-reviewed-subgroup-tests) directly on the group algebra.
The greatest extension from \(FG\) gives the regular ranks on integral matrices.
On each torsion-free abelian subgroup of the finite conjugacy subgroup it dominates the regular rank, hence gives rank one to nonzero single elements there.
The finite cyclic idempotents already belong to \(FG\).
Thus the greatest rank equals the regular rank.
This equality also holds on pulling back to the marked free group algebra, since ranks extending the rank of the quotient vanish on the extended kernel by the sum and product inequalities.
The finitely many open rank sets of C1155 pull back to an open cover of marked groups.
Refine by finitely many cylinders of word relations.

To descend the finite list from \(F\) to \(\mathbb Z\), use [C1153 (5) and the simultaneous recovery argument](Yin_C_A1153_v1.md#recovering-simultaneous-values-from-integer-orders).
For clarity, work in a finite Galois number field containing the listed coefficients.
For any polynomial in this field the least order of a product of \(j\) distinct conjugate labels equals the minimum order of their products' rational coordinate polynomials, by the invertible embedding matrix.
These minima give the sorted finite orders with multiplicities, followed by any infinities.
Choose a maximal sublist simultaneously finite under some conjugation, using this test on products.
The other entries are then infinite for any conjugation making this sublist finite.
On its finite Cartesian product of possible values, sums with coefficients \(1,q,\ldots,q^{a-1}\), for sublist length \(a\), separate the vectors for some positive integer \(q\) bounded in terms of the list and the field degree.
Indeed each pair excludes at most \(a-1\) choices, by applying a rational linear functional detecting one nonzero coefficient in the divisible hull of the ordered group.
Include the constant \(1\) to ensure a nonempty sublist.
The least sum from the conjugates of the corresponding product with powers identifies one actual simultaneous vector.
Clear denominators and use products for comparisons of sums and for differences of sums giving output positions.
This uses only finitely many integer tests.
A simultaneous conjugation preserves the answer since the regular rank over \(F\) is invariant by C476, so the coefficient row calculations have the same ranks.
This proves the assertion about tables.

Consequently, in a common ordered group, equal listed values and agreement of the required words give cut masses differing by at most \(\epsilon/2\).
We use precisely these lists in (1).

### Keeping the relevant scales

If the conclusion fails for the chosen lists, take failures for \(C=i^2\), \(i\rightarrow\infty\), and a nonprincipal ultrafilter on these indices.
Write \(t_i,b_i\) for the thresholds and errors, and use the failing direction with data sets 1 and 2.
In each place keep one kind of data and, for the fixed algebra, one representation along the ultrafilter.
In the group case take the two marked limits.
They satisfy \(D\) and agree on \(\mathcal W\).
The ordinary matrices with fixed coefficients have their ranks converging to the limiting ranks by C476 and their singular value laws converging weakly by moments and the common norm bounds.
For valued group data take complex lifts as in [C1148](Yin_C_A1148_v1.md#the-complex-observation-sets), which do not change the measures.

We have \(t_i\ge-O(b_i)\) along the ultrafilter.
For valued data in the first position this follows from \(N_1(t_i)>\epsilon\).
For represented data divide the matrix by \(\max(1,\|z_i\|_\infty)^d\), where \(d\) bounds the degree.
The singular value laws after division are uniformly tight by the sum estimates of [C1146](Yin_C_A1146_v1.md#tail-comparisons-and-quadratic-observation) on finitely many fixed coefficients.
Thus \(e^{-L_i t_i}\) is bounded by a fixed constant times the divisor, as \(N_1(t_i)>\epsilon\).
Use \(b_iL_i\ge1+\log^+\|z_i\|_\infty\).

In the ordered ultrapower of the real numbers use
\[
  T_i=\max(t_i,0)+i b_i,\qquad
  \Lambda=\{[s_i]: |s_i|=O(T_i)\},\qquad
  J=\{[s_i]: |s_i|=O(b_i)\},\qquad
  \Gamma=\Lambda/J .
\]
These two subgroups are convex.
On both sides define orders on fixed scalar polynomials by sending \([a_i(P)]\) to its class in \(\Gamma\), using infinity at zero evaluations and for orders greater than all of \(\Lambda\).
Throughout, assertions about sequences hold along the ultrafilter.
There are no orders below \(\Lambda\), since each fixed polynomial has data bounded below by \(-O(b_i)\).
These are nonnegative semivaluations, denoted \(\alpha_1,\alpha_2\).
In the represented case the triangle inequality loses at most \((\log 2)/L_i\), which vanishes in this quotient.
On every listed polynomial the two orders agree.
Indeed the clipping levels \(i^2(\max(t_i,0)+b_i)\) exceed each fixed multiple of \(T_i\).

For \(1/3<u<2/3\), put
\[
                    \tau_i=t_i+u i b_i,\qquad
                    \theta=[\tau_i]\bmod J .
\]
These \(\theta\)'s are distinct positive elements of \(\Gamma\).
Choose \(u\) so \(\theta\) avoids every difference of basis orders in the row calculations of C1155 for both resulting parameters and every degree.
This excludes only countably many choices since the values in any one finite-dimensional space form a finite list.
By uniform approximation in C1155 the cuts through and strictly below \(\theta\) then have equal mass on each side.
Call the two masses \(M_1,M_2\), using the limiting ranks.
The tables give
\[
                            |M_1-M_2|\le\epsilon/2.                 \tag{4}
\]

### The intermediate threshold for valued data

Consider one side with valued data.
We show that its \(N_i(\tau_i)\) tend along the ultrafilter to the corresponding \(M\).
First keep the entire ordered ultrapower of real values.
For the ultraproduct tuple in valued fields, the mass through \([\tau_i]\) is the ultralimit of the masses through \(\tau_i\).
This is [the continuity argument of C1155](Yin_C_A1155_v1.md#continuity-of-the-masses-at-a-specified-position).
It works with an additional specified threshold since the comparisons of finitely many basis differences with it still hold at the indices.
The ranks of the limits can be used in the group case by the uniform rank convergence on coefficient spaces proved above.

Here is why discarding the values above \(\Lambda\) does not affect the answer.
Take the fields at the indices algebraically closed with full real value groups as in C1151.
The ultraproduct is algebraically closed, by taking roots, with full ordered ultrapower as its value group.
Coarsen its valuation by \(\Lambda\) and lift the resulting residue field by a section over \(k\) as in C1155.
Replace the tuple by the lifts of its residues.
For the original valuation each coordinate change is zero or has order greater than \(\Lambda\).
The new tuple is integral for the original valuation, and the orders of its fixed polynomials agree with the old ones in \(\Lambda\) and are infinite for those above \(\Lambda\).
Indeed the section has value zero on nonzero elements for the coarsened valuation.

The two tuples have the same mass through \([\tau_i]\) in the original valuation.
Transfer both tuples together through each finite degree to a curve by C1155, also marking a scalar of order \([\tau_i]\), preserving all comparisons for this threshold and the strict inequalities for the nonzero coordinate changes.
The two matrices on the curve agree modulo every height in a right neighborhood of the transferred threshold.
Their integrated distributions there agree by C1151 (2), and so do their right derivatives at the threshold.
The width estimate in C1155 gives the desired equality on letting the degree tend to infinity.

Finally coarsen the remaining orders in \(\Lambda\) by \(J\).
The cut through \([\tau_i]\) lies between the inverse images of the strict and weak cuts at \(\theta\).
Their masses coincide by the choice of \(u\), proving the claim by functoriality.

### The intermediate threshold for represented data

Here put \(Y_i=Z(z_i)\) in the chosen representation, \(B_i=e^{L_i\tau_i}Y_i\) and take the graph projection \(\Pi_i\) of \(B_i\).
Its output compression has trace
\[
                   V_i=\int\frac{e^{2L_i\tau_i}s^2}
                                   {1+e^{2L_i\tau_i}s^2}
                                               \,d\sigma_{Y_i}(s).
\]
We show \(\lim_{\mathcal U}V_i=M\).

For the coefficient spaces of C1155 the ideal of infinite order consists of polynomials with zero evaluations or with negative log magnitude greater than every fixed multiple of \(L_iT_i\).
On the quotient refine the orders of nonzero evaluations by using \([-\log|P(z_i)|]\) modulo **bounded** real sequences.
This is well defined since adding any of the discarded evaluations to a surviving one changes it by a relative error tending to zero.
It is a valuation on the fraction field, by the logarithmic triangle inequality, refining the chosen orders since \(L_i b_i\ge1\).
Its residue field is \(\mathbb C\).
Indeed a ratio of order zero is bounded above and bounded away from zero in modulus and has a nonzero complex ultralimit.
Subtracting the limit gives a ratio of strictly positive refined order, or zero.
Thus in every finite degree there are bases of distinct refined orders by cancellation at a tie.

At fixed \(\ell\) take such bases, with fixed polynomial representatives.
Use the stack of input and output rows at \(\theta\), refining ties within each kind by increasing refined order.
For every block \(D\) with preceding stack \(A\), let \(Q_i\) project onto the values of \(D\) on the kernel of \(A\) in the representation at index \(i\), using affiliated columns.
The trace is the rank increment.
Take as lift the matrix
\[
                       [A;D]^\dagger [0;Q_i],
\]
where the dagger denotes the affiliated Moore–Penrose inverse and entries on the right are evaluated at the index.
The lifting identity follows by [regular splitting](Yin_C_A1139_v1.md#subspaces-and-comparison).
All these lifts have uniformly tight singular value laws along the ultrafilter.
For the varying groups the laws and ranks of the fixed stacks converge as observed above.
This bounds the nonzero mass close to zero uniformly in the limit, giving tightness for their relative inverses.
The other factor is a contraction.
For a fixed representation the same assertion is immediate.

Use this lift as the column of input coefficients, evaluate on the input basis polynomials at \(z_i\), and pair the result with its image by \(B_i\).
Divide this graph column by the scalar of the chosen block, namely its evaluated basis member on the input side or \(e^{L_i\tau_i}\) times its evaluated basis member on the output side.
The divisors do not vanish along the ultrafilter.
Earlier coefficients vanish exactly.
Later coefficients are multiplied by scalars tending to zero.
Within a kind this follows from the strict refined order and between kinds it follows from the avoidance of the cross differences by \(\theta\).
Errors in the multiplication identities are evaluations of fixed polynomials of infinite order.
Even with the exponential factor and division these tend to zero since the logarithms of the surviving divisors are \(O(L_iT_i)\).
The affiliated matrix factors of the errors are uniformly tight.
For sums use C1146, and for products use
\[
  \sigma_{AB}((ac,\infty))\le
            \sigma_A((a,\infty))+\sigma_B((c,\infty))\qquad(a,c>0).
\]
Indeed on the spectral input space where \(B\) has norm at most \(c\), impose that its output belongs to the spectral input space where \(A\) has norm at most \(a\).
The additional loss of dimension is at most the trace of the excluded projection for \(A\).

The graph column therefore differs in measure from \(Q_i\) placed in its own coordinates by a quantity tending to zero.
As in [C1150 (7)–(8)](Yin_C_A1150_v1.md#residual-vectors-for-the-two-kinds-of-row), multiply by \(1-\Pi_i\).
The resulting error on the placed projection is a contraction and its trace Hilbert norm tends to zero by cutting at a fixed small singular value.
Hence the trace of the graph compression to that kind of coordinates bounds the limiting increment from above in the limit.
The two compression traces are \(V_i\) and \(n-V_i\).
Average separately over all output and all input blocks.
Convergence of the ranks of the fixed stacks gives
\[
        D_\ell([0,\theta])/H_{\ell+d}
                 \le \lim_{\mathcal U}V_i
                 \le D_\ell([0,\theta])/H_\ell .
\]
By C1155 this proves the claim.

### Finishing the comparison

For valued data, monotonicity bounds the mass at \(t_i\) from above and that at \(t_i+i^2 b_i\) from below by the intermediate value.
For represented data the same bounds hold with \(V_i\) and an error tending to zero.
Indeed \(L_i(\tau_i-t_i)\) and \(L_i(t_i+i^2 b_i-\tau_i)\) tend to infinity.
The integrand is uniformly close to one at orders through the first threshold and uniformly close to zero beyond the last.
The failing inequalities in (1) would now give \(M_1-M_2\ge\epsilon\), contradicting (4).
This completes the proof.

## Current assessment

[Selected decision](#decision-reviewed-all-scales)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T20:51 |
| status | open |
| reason | The uniform comparison with clipped scalar tests, the passage through the two convex subgroups and the descent to integer tests require independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both kinds of data, (1)–(3), marked groups, integer tables, lattice and semisimple cases. |
| argument | [Argument](#argument) | Whole argument including the two threshold calculations, bounds at all scales and no moment claim. |
| dependency | [C1155](Yin_C_A1155_v1.md#decision-reviewed-ordered-groups) | Transfer to curves, all cut masses, coarsening, extension of constants, continuity with moving ranks and finite tables. |
| dependency | [C1151](Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) | Distributions through real truncations, coefficient sections and change of scalar fields. |
| dependency | [C1153](Yin_C_A1153_v1.md#decision-reviewed-finite-parameters) | Semisimple and lattice tables and simultaneous conjugate recovery using integer tests. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Fixed word matrix convergence and conjugation invariance for the determinant bound. |
| dependency | [C1144](Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Marked continuity, integral polynomial orders and constant evaluations. |
| dependency | [C1140](Yin_C_A1140_v1.md#decision-reviewed-subgroup-tests) | Checking the greatest field extension by the subgroup tests. |
| dependency | [C1148](Yin_C_A1148_v1.md#decision-reviewed-scalar-realization) | Complex lifts of rational parameters in the group case. |
| dependency | [C1146](Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Tail comparison and weak limit as antecedent. |
| dependency | [C1139](Yin_C_A1139_v1.md#subspaces-and-comparison) | Regular splitting on affiliated columns. |
| dependency | [C1150](Yin_C_A1150_v1.md#decision-reviewed-finite-orders) | Ordered row argument and compression to the two coordinate spaces. |
| support | [C1078](Yin_C_A1078_v1.md#definition) | Exact and quadratic observations. |

### Decision reviewed-all-scales

| Field | Value |
| --- | --- |
| date | 2026-12-21T20:58 |
| status | proved |
| reason | Independent inspection confirms (1)–(3) and both uniform lists under the stated assumptions. The pointer for the complex lift in C1148 was corrected to the argument noted in R1108. The proof of the product estimate is included here, with earlier attribution to Fack and Kosaki recorded in R1108. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both kinds of data, (1)–(3), marked groups, integer tables, lattice and semisimple cases. |
| argument | [Argument](#argument) | Whole argument including the two threshold calculations, bounds at all scales and no moment claim. |
| dependency | [C1155](Yin_C_A1155_v1.md#decision-reviewed-ordered-groups) | Transfer to curves, all cut masses, coarsening, extension of constants, continuity with moving ranks and finite tables. |
| dependency | [C1151](Yin_C_A1151_v1.md#decision-reviewed-abstract-orders) | Distributions through real truncations, coefficient sections and change of scalar fields. |
| dependency | [C1153](Yin_C_A1153_v1.md#decision-reviewed-finite-parameters) | Semisimple and lattice tables and simultaneous conjugate recovery using integer tests. |
| dependency | [C476](Yin_C_A0476_v1.md#decision-reviewed-complex-ranks) | Fixed word matrix convergence and conjugation invariance for the determinant bound. |
| dependency | [C1144](Yin_C_A1144_v1.md#decision-reviewed-valued-orders) | Marked continuity, integral polynomial orders and constant evaluations. |
| dependency | [C1140](Yin_C_A1140_v1.md#decision-reviewed-subgroup-tests) | Checking the greatest field extension by the subgroup tests. |
| dependency | [C1148](Yin_C_A1148_v1.md#decision-reviewed-scalar-realization) | Complex lifts of rational parameters in the group case. |
| dependency | [C1146](Yin_C_A1146_v1.md#decision-reviewed-logarithmic-orders) | Tail comparison and weak limit as antecedent. |
| dependency | [C1139](Yin_C_A1139_v1.md#subspaces-and-comparison) | Regular splitting on affiliated columns. |
| dependency | [C1150](Yin_C_A1150_v1.md#decision-reviewed-finite-orders) | Ordered row argument and compression to the two coordinate spaces. |
| support | [C1078](Yin_C_A1078_v1.md#definition) | Exact and quadratic observations. |
| review | [R1108](../audits/reviews/Yin_R_A1108_v1.md#finding) | Full argument and all inputs including the choice of lifted parameters, the two types of intermediate threshold and integer tests. |
