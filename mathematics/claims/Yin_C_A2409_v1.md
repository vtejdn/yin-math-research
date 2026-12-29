---
author: Yin
---

# Which convex spaces with ranked rational stalks come from rings?

In [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) the scalar rank space loses some of the data of the ring.
On 29 December 2026 UTC I asked along [S116](../strategies/Yin_S_A0116.md#route) how to recognize the space when it comes with the rational stalk at **every** point, including mixtures.
There is an exact test by finite linear systems.
When a point detects all nonnegative continuous affine functions one can use its stalk alone to select the testing ring.
This includes all nonempty separable compact convex spaces.
The arrows in this case recover exactly the maps after a canonical localization and quotient.

## Statement

### Stalks and maps between them

Use unital associative rings and unital maps, including the zero ring.
Write \(P(R)\) for normalized Sylvester matrix ranks with pointwise convergence, and \(U_x(R)\) for the ranked rational stalk of [C844](Yin_C_A0844_v1.md#ranks-and-rational-charts).
Thus it inverts all full square matrices at \(x\) and factors out extended rank zero.
Use the following data.

* \(K\) is a nonempty compact convex subset of a real locally convex Hausdorff space.
  For \(x,y\in K\) put \(x\succeq y\) when every nonnegative continuous affine function on \(K\) vanishing at \(x\) vanishes at \(y\).
* At \(x\) give a ring \(D_x\) with a faithful normalized Sylvester rank \(\delta_x\) in which every square matrix of full rank is invertible.
  A faithful rank is positive on every nonzero scalar.
* Give unital homomorphisms \(p_{xy}:D_x\to D_y\) for \(x\succeq y\), with the identity and composition rules.
  These need not preserve rank.

These data for a ring with \(K=P(R)\) use \(D_x=U_x(R)\), with \(p_{xy}\) forced by the maps from \(R\).
An isomorphism of data uses an affine homeomorphism of bases and rank-preserving isomorphisms of all stalks commuting with these maps.
If only the ranked rings over \(K\) are specified, one may ask for existence of the maps as part of the test.

### A criterion with finite linear tests

A compatible family \(a\) is a choice \(a(x)\in D_x\) at every point with \(p_{xy}a(x)=a(y)\) whenever \(x\succeq y\).
Use any set \(E\) of compatible families.
Form finite matrices \(M\) of noncommutative integer polynomials in finitely many of the families, with unit, and put
\[
                        f_M(x)=\delta_x(M(x)).
\]
Consider formal real variables \(z_M\), with the following allowed linear constraints.

1. For size \(h\times l\) impose \(0\le z_M\le\min(h,l)\).
   Matrices of the same size agreeing at every point have equal variables.
2. Impose normalization at \(1\), zero on zero matrices, additivity on block diagonals, both upper bounds on a product by its factors and the lower bound on a block triangular matrix by the sum of its diagonal ranks.
   These constraints are imposed on the polynomial matrices and include empty sizes.

The data arise from a ring if and only if there is a set \(E\) with these three properties.

* The \(f_M\) are continuous affine and separate the points of \(K\).
* Every element of \(D_x\) is a polynomial evaluation or a value
  \[
               a(x)+b(x)L(x)^{-1}c(x)
    \tag{1}
  \]
  with polynomial matrices in the families and \(L(x)\) square of full rank.
  Use an output of scalar size here.
* Whenever rational numbers \(c,c_i\) give
  \[
                 c+\sum_{i=1}^m c_i f_{M_i}>0
                              \quad\text{everywhere on }K,
    \tag{2}
  \]
  some **finite** list of the allowed constraints implies
  \[
                          c+\sum_{i=1}^m c_i z_{M_i}\ge0 .
  \]

This test allows auxiliary matrices in the finite list.
It does not require the prior choice of a realizing ring or an enumeration of all of its ranks.
It is an existence criterion, without a claim of decidability for the simultaneous identities, the choice of families or the totality of tests.
The empty data are separately realized by the zero ring.

### A point that sees the entire space

Call \(t\in K\) a detecting point if \(t\succeq y\) for every \(y\in K\).
Every nonempty separable \(K\) has such a point.
When one exists, the criterion holds with **no search for families**.
Use all the families \(y\mapsto p_{ty}a\) for \(a\in D_t\), or equivalently use matrices over \(D_t\) and their given images.
In this case \(D_t\) itself realizes the data if any ring does.

More generally, for any ring \(R\) let \(V(R)\) be the ring obtained by universally inverting the square matrices full for **every** normalized rank and removing the ideal of elements of rank zero under every extended rank.
This construction preserves all the ranked stalk data by restriction of ranks and the natural maps on stalks.
It is a reflection into rings \(S\) satisfying both of the following conditions.

* The normalized ranks jointly detect every nonzero scalar of \(S\).
* Every square matrix full at every normalized rank of \(S\) is invertible there.

If \(t\) detects \(P(R)\), then \(V(R)=U_t(R)\) canonically.
If \(P(R)\) is empty, the reflection is the zero ring.

### Arrows

A map from the data over \(K_B\) to those over \(K_A\) means a continuous affine map \(f:K_B\to K_A\) and unital **rank-preserving** homomorphisms
\[
                        h_y:D^A_{f(y)}\longrightarrow D^B_y
\]
that commute with the \(p\)'s.
Composition is pointwise over composition on the base.
Rank preservation is on all matrices with the stated ranks at those points.
For actual rings \(A,B\), if \(P(B)\) has a detecting point, these arrows correspond bijectively and naturally to
\[
                         V(A)\longrightarrow V(B)
 \tag{3}
\]
by unital ring maps.
No detecting point on the source ring \(A\) is necessary.
In particular the data with a detecting point passing the test are contravariantly equivalent to the reflected rings with such a point.
For arbitrary realized data, a compatible family by itself need not have even a continuous scalar rank.

## Argument

### Passing to all ranks at once

Use the localization and border rules in [C814](Yin_C_A0814_v1.md#realizing-full-matrices-by-units) and C844.
In a localization inverting any specified set of square matrices full at \(x\), every matrix has a presentation \(A+B L^{-1}C\) with \(L\) block triangular with inverted matrices or identities on its diagonal.
Sums and products are covered by block diagonal and triangular denominators, respectively.
The matrix rank is forced to be
\[
                x\begin{pmatrix}L&C\\-B&A\end{pmatrix}
                         -\operatorname{size}(L).
 \tag{4}
\]
Existence follows by evaluating in \(U_x(R)\), and elimination proves (4).
The zero elements for any one extended rank form an ideal by the product bounds and subadditivity.
Matrices over this ideal have rank zero by coordinate insertion.
Adding a matrix over this ideal to any matrix of the same size does not change its rank, again by subadditivity.
Thus factoring out any common such ideal preserves all indicated ranks.

For \(x\succeq y\) on \(P(R)\), a full matrix at \(x\) is full at \(y\) by applying the definition to its size minus its rank.
An element zero in \(U_x(R)\) after localization maps to zero at \(y\) as well.
Indeed (4) expresses its rank as the border rank minus pivot size wherever the pivot is full.
Even away from this locus the difference may be negative.
To obtain an everywhere nonnegative affine function use instead
\[
               z\longmapsto
                 z\begin{pmatrix}L&C\\-B&A\end{pmatrix}-z(L)
\]
for a variable rank \(z\).
The submatrix bound gives nonnegativity and the value agrees with (4) at \(x,y\).
This gives \(p_{xy}\), with uniqueness, identity and composition forced by the original coefficients and their matrix inverses.

Now apply (4) with matrices inverted everywhere.
Every normalized rank on \(R\) extends uniquely to \(V(R)\), continuously and affinely in the rank, and every normalized rank on \(V(R)\) arises this way by restriction.
The common quotient ensures joint detection.
A full square matrix at every point of \(V(R)\) has a border over \(R\) full everywhere by (4).
The border is therefore inverted, so its Schur complement is invertible in \(V(R)\).
This verifies both conditions even with no ranks, when the quotient is zero.

If \(R\to S\) has target satisfying the two conditions, all these pivots have invertible images by restriction of ranks, and the localized map kills the common zero ideal by the same restriction and joint detection.
Its factorization through \(V(R)\) is unique.
This proves the reflection statement.

For each \(x\), the map \(R\to V(R)\) induces mutually inverse identifications of the rational stalk at \(x\) and that at its extension.
In one direction first map \(V(R)\) into \(U_x(R)\), since the inversions and identifications defining the former hold there.
The extended rank of \(x\) is given by this evaluation.
Consequently all further full matrices at that point become invertible and the further zero ideal goes to zero.
In the reverse direction simply map \(R\) to the stalk of \(V(R)\) and use (4) again.
Uniqueness on the generating coefficients and inverse entries proves the mutual inverse and compatibility with \(p_{xy}\).

### Why the finite systems recognize the base

If \(K=P(R)\) with its stated data, use the families of images of the individual elements of \(R\).
The matrix functions are the coordinate evaluations, and the generation property follows from C844.
The solutions of the full system correspond to the normalized ranks on the subring of the product generated by those families.
Indeed the simultaneous identities give well-defined values there and the other conditions are exactly the rank axioms.
That subring is \(R\) modulo the common rank-zero ideal and hence has precisely the given ranks by the quotient argument.
For (2), add the opposing constraint \(c+\sum_i c_i z_{M_i}\le0\).
The resulting system has no point in the compact product of the rank intervals.
The closed constraints already give a finite contradiction, so the required finite implication holds, including the finitely many used box bounds.

Conversely, take witnessing families and let \(R\) be their generated unital subring of the product.
Evaluation gives a continuous affine injection \(K\to P(R)\).
The compact image is convex.
If another rank lies outside it, some finite coordinate projection already separates the rank from the image, by a basic open neighborhood disjoint from the image.
By strict finite-dimensional separation, and then rational approximation on the bounded coordinate box, obtain (2) with the opposite strict inequality at that rank.
This contradicts the finite implication since every rank solves all the allowed constraints.
Thus the injection is onto and is an affine homeomorphism.

At each \(x\) the evaluation in \(D_x\) inverts every full pivot there and represents the required rank.
By (4) and faithfulness its kernel on the localization is precisely rank zero.
Condition (1) on generation makes the resulting map \(U_x(R)\to D_x\) onto.
It preserves ranks on all matrices, and the maps to \(D_y\) agree on the generating families by compatibility, hence on the entire localized quotients.
This proves sufficiency.

### A detecting point and the arrow correspondence

For a dense sequence \(x_n\), \(n\ge1\), take the barycenter of the point masses with weights \(2^{-n}\).
It exists by compactness, taking partial convex combinations with the remainder at the first point and testing by continuous affine functions.
A nonnegative such function vanishing there vanishes on the dense sequence and hence everywhere.
For any detecting \(t\) of an actual rank space the matrices full there are exactly the universally full matrices.
The extended rank zero at \(t\) also coincides with common extended rank zero by the nonnegative border difference above.
Thus \(V(R)=U_t(R)\) canonically.
In a realization of the data, the elements of this ring give precisely the indicated families from the detecting point under the identification of stalks.
Since \(V(R)\) realizes the data, necessity applies with all these families.
Conversely when they pass the test their generated ring is \(D_t\), by the identity at \(t\).
This proves the assertion without a choice of generators.

A unital map \(A\to B\) induces restriction \(f\) and maps of stalks by the full-matrix property and (4).
These preserve the stated ranks and commute with the \(p\)'s by uniqueness on the original ring.
In fact continuous affine maps preserve \(\succeq\) by pulling back the testing functions.
Replacing the rings by their reflections gives the forward construction from (3).

Conversely suppose given an arrow of data and a detecting point \(t\) for \(P(B)\).
Form
\[
                        A\longrightarrow U_{f(t)}(A)
                          \xrightarrow{h_t} U_t(B)=V(B)
\]
and extend uniquely over \(V(A)\).
For every \(y\in P(B)\), following this map to \(U_y(B)\) gives on \(A\) exactly the map via \(U_{f(y)}(A)\) and \(h_y\), by commutation with \(p_{ty}\) on the target side and \(p_{f(t)f(y)}\) on the source side.
Hence its rank restriction is \(f(y)\), and its induced stalk homomorphism is \(h_y\) by uniqueness.
Conversely this construction necessarily returns the original map on reflected rings, by checking at the detecting point and using the uniqueness of extension.
The constructions respect compositions whenever defined by the stated correspondences.
If \(P(A)\) is empty and \(P(B)\) has a detecting point there is no such arrow on either side.

### Why continuity has to be tested

Let \(Z=[0,\omega_1]\) with its order topology, where \(\omega_1\) is the first uncountable ordinal.
This is a Stone space.
The intervals \((a,b]\) and the initial segments \([0,b]\) are clopen and give a basis.
For compactness, if a cover by open sets has an initial segment without a finite subcover, its least such endpoint contradicts coverage of a final neighborhood of that endpoint and finite coverage of the earlier segment.

Take \(R=C(Z,\mathbb F_2)\) with discrete field.
By [C2406](Yin_C_A2406_v1.md#all-ranks-on-sections) its rank space is all regular probabilities on \(Z\), and the stalk at a measure is the ring of continuous field-valued functions on its support.
For \(\mu\succeq\nu\) the support of \(\nu\) is contained in the support of \(\mu\), by testing clopen probabilities.
The canonical map is restriction since it agrees with evaluation of all global sections, which surject onto the stalks.

For each measure, its support outside the last point is bounded below \(\omega_1\).
Indeed approximate the mass of the open initial segment \([0,\omega_1)\) from below by a sequence of compact subsets.
Each is bounded there by compactness, and a countable supremum of countable ordinals is countable.
The remaining open tail below the last point is null.
Thus the indicator of the last point is continuous on each support and gives a compatible family.
Its rank at the point masses is discontinuous at the last point, since the point masses depend continuously on the base points.
There is no detecting point here, as every measure misses some nonempty clopen.
This proves the limitation on using all compatible families without further tests.

## Current assessment

[Selected decision](#decision-reviewed-stalk-criterion)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:29 |
| status | open |
| reason | The test on proposed stalks, localization and map correspondence await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recognition by finite systems, the common localization, a single testing stalk at a detecting point and the exact arrow rule. |
| argument | [Argument](#argument) | Border differences and quotients, compactness and separation, generating sections, natural identification and an ordinal example. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Realizing a rank by a full-matrix inversion and removing rank zero. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Rational stalks, inversion of full matrices, the compact rank space and border identities. |
| dependency | [C2406](Yin_C_A2406_v1.md#decision-reviewed-division-stalks) | Section rings, their ranks and mixed stalks on closed supports for the ordinal example. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compactness of products and the compact to Hausdorff criterion. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Strict separation of a point and a compact convex set in finite dimensions. |

### Decision reviewed-stalk-criterion

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:34 |
| status | proved |
| reason | I accept the proof of the criterion, the reflection and the detecting point and arrow statements. The finite implications do not assert decidability, and the ordinal example limits the use of untested compatible families. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recognition by finite systems, the common localization, a single testing stalk at a detecting point and the exact arrow rule. |
| argument | [Argument](#argument) | Border differences and quotients, compactness and separation, generating sections, natural identification and an ordinal example. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Realizing a rank by a full-matrix inversion and removing rank zero. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Rational stalks, inversion of full matrices, the compact rank space and border identities. |
| dependency | [C2406](Yin_C_A2406_v1.md#decision-reviewed-division-stalks) | Section rings, their ranks and mixed stalks on closed supports for the ordinal example. |
| support | [Mun00](../audits/literature/Mun00/readme.md#yin) | Compactness of products and the compact to Hausdorff criterion. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Strict separation of a point and a compact convex set in finite dimensions. |
| support | [BHV08](../audits/literature/BHV08/readme.md#regular-probability-measures) | Regular probabilities on compact Hausdorff spaces, without countability. |
| review | [R2379](../audits/reviews/Yin_R_A2379_v1.md#finding) | Independent verification of all assertions, including the ideal argument, nonnegative border difference and example. |
