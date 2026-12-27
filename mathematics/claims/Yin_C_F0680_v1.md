---
author: Yin
---

# Recovery on all ordinary sites with one space for all spectral levels

<a id="statement"></a>
## Cost of additional subspaces

Consider the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off), (D-trunc) and arbitrary coupling across sizes.
This is a scalar observation estimate for [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
We use two preparations, one of the sites and one of the finite equations.

Use the [enlarged exterior tests (7)](Yin_C_F0419_v1.md#exterior) with the [summable choice of ordinary sets](Yin_C_F0545_v1.md#sites).
Specifically, write \(X_j=W_j^\circ\) for the zero-diagonal matrices.
Allow auxiliary information jointly independent of these matrices, including the diagonals, a fixed finite list of diagonal unitary multipliers \(D_h\) containing identity, and a space \(\mathcal L\subset\mathbb C^n\).
Use the [omitted columns in both orientations](Yin_C_F0419_v1.md#statement), on \(O=T^c\), with
\[
  \mathcal E=
     \pi_O\left(\mathcal L+\mathbb C^{P_*}
         +\sum_{j,h}D_h(X_j\mathbb C^T+\bar X_j\mathbb C^T)\right).
                                                                    \tag{1}
\]
Here \(\mathbb C^S\) in a larger site space denotes a coordinate subspace, and \(\pi_O\) denotes restriction.
Take \(P_*\) with the endpoint exposure condition there.
Use deterministic \(o(n)\) bounds on \(\dim\mathcal L,|P_*|\) and on the initial omission count outside summable failures.
One may include an earlier ordinary omission determined by edges on an earlier initial interval and the auxiliary data as in [the second preparation](Yin_C_F0586_v1.md#sites), making the new reserved interval \(A\) contain the earlier one.
Include in \(T\) every site with a diagonal modulus above one.
Write \(m_n=o(n)\), \(m_n\to\infty\), for the switching index of the two exterior ranges, with reserved output on \(A\) through \(m_n\).
All dimensions, omissions and rates here are for a fixed choice of the constructions.
In particular \(|T|=o(n)\) almost surely.

Take \(0<\eta<1\) and \(0<\rho<\min(\eta/3,1/4)\).
Use the first system \(B_j(z),\ell(z)\) and the second system with its maps (4) in [the finite equations with variable couplings](Yin_C_F0679_v1.md#statement), for this \(\rho\).
The varying lower tuples are fixed given the auxiliary information, independent of \(z\), with the indicated compact bounds.
Use regular compact sets as in that result.
Write \(d\) for the order of the first system, and use sitewise channel maps throughout.
Denote by \(\mathcal E^d\) the sum of \(d\) copies of \(\mathcal E\) in the \(d\) channels and put
\[
               B(z,W)=I_O\otimes B_0(z)+
                       \sum_{j>0}W_{j,O,O}\otimes B_j(z).
\]

Almost surely eventually, for every \(I\subset O,\ |I|\ge\eta n\), every \(S\subset O\setminus A,\ |S|\le m_n\), and subspaces \(U\subset(\mathbb C^d)^O,\ Z'\subset\mathbb C^I\), there is a space \(V'\subset(\mathbb C^d)^O\) satisfying
\[
 \begin{split}
 \dim V'&\le C(1+\log n)(\dim U+\dim Z'),\\
 \operatorname{dist}(y,V')&\le e^{C(\log n)^2}\Big(
     \operatorname{dist}(B(z,W)y,\mathcal E^d+(\mathbb C^d)^S+U)
                +\operatorname{dist}((\ell(z)y)|_I,Z')\Big) .          \tag{2}
 \end{split}
\]
Here \(V'\) works simultaneously for every \(z\) and \(y\).
The choice may use the sample, \(I,S,U,Z'\).
There is no bound required on the size of the translations in (1), the sparse forces or the extra terms.
In particular if both extra spaces are zero then \(V'=0\), including at the sparse sites.
In (2) one can use \(y=Fx\) from (3) of the finite equations, with \(\ell y=a x\), estimating the equation error there by the bounded channel map \(E\) on the original equation.
If an original extra space is carried through a varying channel map, take the sum of its images under the fixed channel matrix units, paying a fixed dimension factor.

The same assertions hold with \(\sigma_j\bar W_j\) in place of \(W_j\), \(\sigma_j=\pm1\), if the lists and subspace in (1) are closed under conjugation.
They also hold with the original \(W_j\) and a single preparation serving finitely many such tests.
All tests and preparations can be used along a deterministic subsequence.
One may keep the same \(T\) on additionally enlarging \(\mathcal L\) by independent auxiliary columns zero on \(A\), still subject to the same dimension bounds.
For instance these can be independent Gaussian probes masked to vanish on the deterministic interval \(A\), used in one application of (2) and absent in another.

<a id="criteria"></a>
## The finite maps actually needed

More generally, (2) only needs the following properties.
We change the notation for the second coefficients to \(D'_j\) to distinguish them from the site multipliers.
All channel sizes here are fixed.

* The \(B_j,\ell\) are bounded on the charts in question and the stacked \(B_j,\ j>0\), have a uniformly bounded left inverse.
  The \(B_j\) are of bounded rational degree in \(z\), or have bounded rational coordinate degrees in a fixed basis over \(\mathbb C(z)\) of a fixed finite extension, with multiplication table regular on the charts.
  Use [regular sheets](Yin_C_F0423_v1.md#curve) in this case.
* The maps \(D'_j:V\to H,T':V\to L\) belong to a compact family, determined by the auxiliary information with no level dependence.
  For \(K=\bigcap_{j>0}\ker D'_j\), require \(D'_0\) injective on \(K,\ K\cap\ker T'=0\), the weighted inequality (2) of the finite equations with this \(\rho\), and constant dimensions of \(K,\ker T'\) on the family.
  Write \(P_0\) for projection off \(D'_0 K\) and \(P_1=I_H\).
* There are bounded maps \(Y,Z,u\), allowed to vary with the point, such that
  \[
               D'_jY=Z B_j,\qquad T'Y=u\ell .
  \]
  The map \(\pi_{K^\perp}Y\) has a uniformly bounded left inverse.

In the stated application \(K,D'_0K\) and \(T'\) are fixed in the second system, since its added observation columns are fixed.
The same hypotheses hold for a fixed [minimal observation system with zero joint noise kernel](Yin_C_F0622_v1.md#reconstruct) on regular compact sets.
Indeed use its finite duals, evaluation maps and recovery from the noise row space, with no quotient needed.
Take any further finite exclusions needed for field coordinates in these applications.

<a id="argument"></a>
<a id="first"></a>
## Linear recovery outside a small set

Fix a sufficiently small positive \(\xi\), below the fixed upper endpoint of the second exterior range.
We will use the [two types of sites and the inverse (3)](Yin_C_F0494_v1.md#statement) for the second finite system.
Here we detail the extension of [the omitted-site argument](Yin_C_F0495_v1.md#omissions) to (1).

At this step omit \(T_1=T\cup P_*\cup S\).
We may assume \(|T_1|=o(n)\) with deterministic bounds.
Use \(J\subset I\setminus T_1\) of size \(\lceil\rho n\rceil\).
On \(T_1^c\) assign type one on \(J\) and type zero elsewhere.
Test unknowns \(v_i\) in \(V\) on type one and \(K^\perp\) on type zero.
Let \(\mathcal A\) give the first outputs
\[
           P_{s(i)}\left(D'_0 v_i+\sum_{j>0}\sum_{l\notin T_1}
                                     W_{j,il}D'_j v_l+f_i\right)
                              \quad(i\notin T_1)
\]
and the second outputs \(T'v_i\) on \(J\).
Take free variables \(f\) in the copies in \(H\) of (1) restricted to \(T_1^c\), enlarging the column supports \(T\) to \(T_1\).
We can use orthonormal coordinates on this extra space.
For every such choice of sets there are \(R_0\subset T_1^c,\ |R_0|\le \xi n/2\), and a linear map of norm at most \(n^2\) giving \(v\) off \(T_1\cup R_0\) from \(\mathcal A(v,f)\), almost surely eventually.

Here are the changes in the proof.
Condition on the independent auxiliary specifications and use the simultaneous high singular and diagonal count events of that proof.
One can impose the diagonal counts separately, since they are known from these specifications and their failure probabilities at fixed cutoffs are summable.
Uniformity of all finite constants used in the test follows from compactness.
In particular the noise bound on \(K^\perp\), the lower bound for noise and observation together, and the bound for \(T'\) off its kernel are uniform by the constant dimensions.
For the thresholded ranks in [the projection argument (5)](Yin_C_F0494_v1.md#ranks) one may take limits of the maps as well as of the planes.
The projections used there are continuous on the compact family.
A violating sequence at thresholds tending to zero would fail the weighted rank inequality for a limit pair, with the input dimensions fixed.
Only one choice of the finite maps given the auxiliary data is tested.

In [the cap reduction](Yin_C_F0494_v1.md#cap), take the largest input sites \(F_0\) in \(T_1^c\) at the small fixed fraction used there.
For a fixed set of test rows disjoint from \(F_0\cup T_1\), freeze the rectangle from those rows to \(T_1\).
The extra \(f\) on these rows is in a known space of dimension \(o(n)\), even with both conjugations and all the fixed multipliers.
The rectangle to \(F_0\) still has independent entries with their original laws.
Use the [copied-row count](Yin_C_F0428_v1.md#rows) for this rectangle allowing the known extra space as translations.
Indeed the individual concentration estimate there is uniform in the center.
Use the same translation at all copies of each row for each choice of the parameters.
The coordinate forms remain homogeneous in the joint parameters, with affine hyperplanes at the positive thresholds.
This uses only \(o(n)\) additional real parameters and leaves the count required on \(F_0\) unchanged.
The list fits by taking the small fixed fraction strictly below the dimension limit.
The leakage from outside \(F_0\cup T_1\) and the residual give the same cap.
This argument is for fixed sets before union, with no conditioning on how omissions were chosen.

In the projection argument set \(F=F_0\cup T_1\) and give the omitted sites fictitious type zero for the rank count.
Use the same old projection with all outputs on \(F\) removed, additionally killing the old projected images of \(f\).
Off the omitted sites these are known from the old matrix and the auxiliary information, since the new column group is disjoint from \(F\).
This costs only \(o(n)\) dimensions in the positive margin before (7) of the projection argument.
The original annihilations remain, giving the same drift identity and projected noise lower bound.
Thus [the comparison on the remaining rectangle](Yin_C_F0494_v1.md#cross) still applies.
Throughout, the extra choices of \(T_1\) cost \(\exp(o(n))\), absorbed by the fixed exponential room.
This proves the same vector test for the \(v\) sites with summable failure.
Use [the Gaussian inverse argument](Yin_C_F0494_v1.md#inverse) on \(\mathcal A\), counting only the \(v\) blocks and taking the desired exception fraction \(\xi/2\).
The rank bound \(O(n)\) there still holds.
This proves the asserted linear recovery.

<a id="initial"></a>
## Applying the finite maps

Write \(\epsilon\) for the sum of distances in (2), and choose terms \(u_0\in U,\ z_0\in Z'\) from nearest representatives in the two sums on its right.
Use \(v_i=Y y_i\) on \(J\) and \(v_i=\pi_{K^\perp}Y y_i\) on the other retained sites.
Projection preserves all noise images and changes the drift only in a space removed by \(P_0\).
With the free columns we can restore the deleted inputs from \(T_1\cap O\) and subtract the image of the term in \(\mathcal E^d\), by (1) and the presence of the identity multiplier.
All sparse outputs are omitted here.
Thus \(\mathcal A(v,f)\) is within \(C\epsilon\) of
\[
                 \left((P_{s(i)} Z u_0(i))_{i\notin T_1},
                                         (u z_0(i))_{i\in J}\right).
\]
These vectors belong to one space of dimension at most \(C(\dim U+\dim Z')\), taking the span over the channel matrix units in place of \(Z,u\).

Apply the inverse just obtained, project off \(K\), and use a bounded left inverse of \(\pi_{K^\perp}Y\) as in [the finite evaluation calculation](Yin_C_F0495_v1.md#lift).
For the additional space take all constant channel matrix units also at this last step.
We obtain \(R=(T_1\cap O)\cup R_0\) of size at most \(\xi n\) and a space \(V_0'\) on \(O\setminus R\), independent of the spectral point, with
\[
            \dim V_0'\le C(\dim U+\dim Z'),\qquad
            \|y|_{O\setminus R}-v_0\|\le C n^2\epsilon
                          \quad\text{for some }v_0\in V_0'.            \tag{3}
\]
The space \(V_0'\) need not encode any relation between \(v_0\) and \(u_0\).

<a id="exterior"></a>
## Recovering the remaining coordinates

Use the enlarged exterior tests with (1).
The fixed-fraction proof cited above works with the fixed list of multipliers, by the two-orientation test (7) with that list.
For clarity, conditional on the independent specifications with the stated dimension bounds, it pays a fixed number of variables per omitted site and \(o(n)\) variables for \(\mathcal L\).
The copied-row estimate has exponential room for all supports.
The initial omitted sites enter only through these supports and their size, and the coordinate translations only through their size and their restriction to \(A\) in choosing \(T\).
Thus the same summable schedule works, taking the first interval to contain the earlier one when needed and enlarging the stage starts.
If extra auxiliary columns vanish on \(A\), the first test is unchanged, and the second is valid for every small \(T\) with the enlarged independent space.
The vector and inverse arguments can use this enlarged independent specification from the outset.
Take the constants \(c_l\) of the tests with \(1+c_l^{-1}\le C\log n\).
The same construction works for the opposite orientation by conjugation and absorption of signs.
On \(O\) all \(\|W_{j,O,O}\|\le n^3\) almost surely eventually, by the diagonal cutoff and summing the squared Hilbert–Schmidt tail of the zero-diagonal matrices at \(n^2\).

Let \(R\) now be the current set of unrecovered coordinates, initially as in (3).
For nonempty \(R\) set \(l=\lceil |R|/2\rceil\).
When \(l\le m_n\), use the first exterior test on \(R\) with output rows \(I_R=A\cap(O\setminus R)\).
When \(l>m_n\), use the second test on \(R\cup S\) with output rows \(I_R=O\setminus(R\cup S)\).
In the latter case \(l\le |R\cup S|\le3l\).
In both tests the rows miss \(S\).
Define
\[
  H_R(t_1,\ldots,t_g)
     =\pi_{(\mathcal E|_{I_R})^\perp}
                       \sum_{j>0} W_{j,I_R,R}t_j ,
\]
where the inputs are scalar columns on \(R\).
For any matrix \(N\) of such stacked columns,
\[
                 \|H_R N\|_{\rm HS}^2\ge c_l l\, r_l(N;R)^2           \tag{4}
\]
where \(r_l\) is the \(l\)-th largest site block Hilbert–Schmidt norm on \(R\).
Indeed extend by zero so the exterior input term vanishes.
Choose the translation separately in each column to realize the projection.
The selected sites and tested rows are disjoint, so the diagonals do not enter.
Extra zero inputs on \(S\setminus R\) in the second test preserve the order statistic.

Apply (4) to \([H_R^\dagger,t\pi_{\ker H_R}]\), as in [the exterior inverse argument](Yin_C_F0495_v1.md#iteration).
The squared left side is at most \(n\).
For \(t\) large enough, outside some \(R'\subset R\) of size less than \(l\) the site blocks of the kernel projection vanish and those of the inverse have Hilbert–Schmidt norm at most \(\sqrt{n/(c_l l)}\).
Indeed all nonzero kernel blocks exceed this threshold after scaling by sufficiently large \(t\).
Consequently there is a linear map \(P_R\) of norm at most \(C n\sqrt{\log n}\) from the tested outputs to the stacked inputs on \(R\setminus R'\) with \(P_R H_R\) exactly restriction to those sites.
All these choices are independent of the level.
For several channels tensor both maps with their identity.

Let \(v\) approximate \(y\) on \(O\setminus R\) within \(\delta\), starting with (3).
Let \(D(z)\) be a bounded left inverse of the stacked noise maps \(B_j(z),\ j>0\).
To produce the new \(v\), retain the old values and on \(R\setminus R'\) insert
\[
          D(z) P_R\,\pi_{(\mathcal E|_{I_R})^\perp}
            \left(u_0|_{I_R}-B(z,W)_{I_R,O\setminus R}v\right).        \tag{5}
\]
Channel maps and site maps here act on their respective factors.
By the original equation the argument after projection differs from \(H_R\) applied to the stacked \(B_j(z)y|_R\) by at most
\(\epsilon+C(1+n^3)\delta\).
The sparse terms miss the rows and all the translations in (1) disappear.
Thus the new error is at most \(C n^6(\epsilon+\delta)\).
Repeating until \(R\) is empty takes at most \(1+\log_2 n\) steps, giving the precision in (2).

<a id="dimension"></a>
## Counting functions of the level after the last step

Keep \(v_0,u_0\) as formal input vectors in \(V_0'\oplus U\) throughout (5).
For a fixed level the entire procedure is linear in them.
The sets, projections and exterior inverses are fixed across levels.
At each step its matrix uses scalar functions only from a fixed finite list, consisting of constants, entries of \(D(z)\), and products of such entries with entries of \(B_j(z)\), including the drift.

One can choose \(D(z)\) from a fixed bounded number of formulas by inverting a largest absolute square minor of full column size of the stack and restricting to those rows.
At least one such minor is uniformly bounded away from zero by the lower stretch.
Fix the same choice at all steps for a given level.
Each formula in use has bounded rational degree in the rational case.
For a finite extension, inversion of a nonzero minor as a field element uses the inverse of its multiplication matrix over the base field.
Thus all coordinate degrees are bounded in terms of the fixed data.
A formula with identically zero minor is discarded.
All bounds here concern degrees and number of formulas, without lower bounds on the coefficients of their denominators.

For each choice take a common polynomial denominator \(p(z)\) for these scalar functions in the field basis and for its multiplication table.
Degrees of that denominator and the corresponding numerators are bounded.
Starting with degree zero for the identity operator in a basis containing \(1\), after \(s\) steps every coordinate of every matrix entry has the same available denominator \(p(z)^{2s}\) and numerator degree at most \(C s\).
Indeed a product with one listed function introduces at most one copy of the denominator in its coordinates and one by the multiplication table.
Addition and keeping previous values do not increase that bound after clearing to the same denominator.
A basis containing \(1\) may be fixed initially by a fixed change of basis and the usual finite exclusions.

Thus the images of these maps all lie in the sum of the images of \(O(1+\log n)\) constant linear maps on \(V_0'\oplus U\), taking the coefficient matrices of the numerators in all basis coordinates and all formulas.
At isolated zeros of a common denominator where a chosen minor is nonzero the same inclusion follows by continuity of that formula on the given sheet, since the finite-dimensional sum of images is closed.
Use this sum for \(V'\).
Its dimension satisfies (2) by (3), and (5) with the actual \(u_0,v_0\) gives the claimed error.
No estimate on an individual coefficient matrix was used.
This completes the proof.

## Current assessment

[Selected decision](#decision-logarithmic-reviewed)

## Assessment history

### Decision logarithmic-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:02 |
| status | open |
| reason | The proposed exterior iteration uses a single spectral parameter at all steps and includes sparse sources in the erased rows of the second range. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All coordinates](#statement) | Estimate (2) with the two exterior ranges, sparse forces and both extra spaces, including the general finite map hypotheses. |
| support | [Sufficient hypotheses](#criteria) | Compactness, finite maps and degree conditions. |
| argument | [Simultaneous recovery](#argument) | Linear inverse outside a small set, recovery by the prepared exterior estimates and counting functions of one level. |
| support | [Iteration](#exterior) | Exact inverse on recovered coordinates and propagation of error. |
| support | [Dimension](#dimension) | One common space formed after the final iteration. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, moments and input normalization. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role of observations for singular samples. |
| dependency | [enlarged exterior tests (7)](Yin_C_F0419_v1.md#exterior) | Two ranges with extra translations and multipliers. |
| dependency | [summable choice of ordinary sets](Yin_C_F0545_v1.md#sites) | Summable schedule and exposure. |
| dependency | [omitted columns in both orientations](Yin_C_F0419_v1.md#statement) | Specification of extra columns, subspaces and endpoints. |
| dependency | [the second preparation](Yin_C_F0586_v1.md#sites) | Enlargement after an initial omission and sparse sources. |
| dependency | [the finite equations with variable couplings](Yin_C_F0679_v1.md#statement) | Systems, uniform bounds, equations (3) and (4), and weighted dimension inequality. |
| dependency | [regular sheets](Yin_C_F0423_v1.md#curve) | Finite extension and chart convention. |
| dependency | [minimal observation system with zero joint noise kernel](Yin_C_F0622_v1.md#reconstruct) | Finite evaluation of a fixed minimal tuple when its joint noise kernel vanishes. |
| dependency | [two types of sites and the inverse (3)](Yin_C_F0494_v1.md#statement) | Two-type test with the two projections. |
| dependency | [the omitted-site argument](Yin_C_F0495_v1.md#omissions) | Initial erasure and free columns. |
| dependency | [the projection argument (5)](Yin_C_F0494_v1.md#ranks) | Uniform positive rank margin and projection of old images. |
| dependency | [the cap reduction](Yin_C_F0494_v1.md#cap) | Reduction to a bounded maximum. |
| dependency | [copied-row count](Yin_C_F0428_v1.md#rows) | Uniformity in the center and hyperplane count for the rectangle. |
| dependency | [the comparison on the remaining rectangle](Yin_C_F0494_v1.md#cross) | Gaussian comparison, net size and exponential margin. |
| dependency | [the Gaussian inverse argument](Yin_C_F0494_v1.md#inverse) | Exact recovery off a small set. |
| dependency | [the finite evaluation calculation](Yin_C_F0495_v1.md#lift) | Projection, drift, noise and the fixed matrix unit span. |
| dependency | [the exterior inverse argument](Yin_C_F0495_v1.md#iteration) | Kernel and inverse rows tested together. |

### Decision logarithmic-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T04:07 |
| status | proved |
| reason | The independent review verifies conditional independence in both rectangle tests, removal of every exceptional coordinate with the two exterior ranges, and the degree count for the final simultaneous space. The description of the coordinate tests specifies the homogeneous forms and their affine threshold boundaries as checked in the review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All coordinates](#statement) | Estimate (2) with the two exterior ranges, sparse forces and both extra spaces, including the general finite map hypotheses. |
| support | [Sufficient hypotheses](#criteria) | Compactness, finite maps and degree conditions. |
| argument | [Simultaneous recovery](#argument) | Linear inverse outside a small set, recovery by the prepared exterior estimates and counting functions of one level. |
| support | [Iteration](#exterior) | Exact inverse on recovered coordinates and propagation of error. |
| support | [Dimension](#dimension) | One common space formed after the final iteration. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, moments and input normalization. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role of observations for singular samples. |
| dependency | [enlarged exterior tests (7)](Yin_C_F0419_v1.md#exterior) | Two ranges with extra translations and multipliers. |
| dependency | [summable choice of ordinary sets](Yin_C_F0545_v1.md#sites) | Summable schedule and exposure. |
| dependency | [omitted columns in both orientations](Yin_C_F0419_v1.md#statement) | Specification of extra columns, subspaces and endpoints. |
| dependency | [the second preparation](Yin_C_F0586_v1.md#sites) | Enlargement after an initial omission and sparse sources. |
| dependency | [the finite equations with variable couplings](Yin_C_F0679_v1.md#statement) | Systems, uniform bounds, equations (3) and (4), and weighted dimension inequality. |
| dependency | [regular sheets](Yin_C_F0423_v1.md#curve) | Finite extension and chart convention. |
| dependency | [minimal observation system with zero joint noise kernel](Yin_C_F0622_v1.md#reconstruct) | Finite evaluation of a fixed minimal tuple when its joint noise kernel vanishes. |
| dependency | [two types of sites and the inverse (3)](Yin_C_F0494_v1.md#statement) | Two-type test with the two projections. |
| dependency | [the omitted-site argument](Yin_C_F0495_v1.md#omissions) | Initial erasure and free columns. |
| dependency | [the projection argument (5)](Yin_C_F0494_v1.md#ranks) | Uniform positive rank margin and projection of old images. |
| dependency | [the cap reduction](Yin_C_F0494_v1.md#cap) | Reduction to a bounded maximum. |
| dependency | [copied-row count](Yin_C_F0428_v1.md#rows) | Uniformity in the center and hyperplane count for the rectangle. |
| dependency | [the comparison on the remaining rectangle](Yin_C_F0494_v1.md#cross) | Gaussian comparison, net size and exponential margin. |
| dependency | [the Gaussian inverse argument](Yin_C_F0494_v1.md#inverse) | Exact recovery off a small set. |
| dependency | [the finite evaluation calculation](Yin_C_F0495_v1.md#lift) | Projection, drift, noise and the fixed matrix unit span. |
| dependency | [the exterior inverse argument](Yin_C_F0495_v1.md#iteration) | Kernel and inverse rows tested together. |
| review | [Independent review](../audits/reviews/Yin_R_F0684_v1.md#finding) | Independent review of recovery on all ordinary sites with logarithmic dimension cost on a finite extension. |
