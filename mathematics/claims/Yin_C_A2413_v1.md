---
author: Yin
---

# Uniform approximation by equations and reconstruction without a detecting point

In [C2409](Yin_C_A2409_v1.md#statement) one point may suffice to reconstruct all the rational stalk data.
On 29 December 2026 UTC I tested the case without such a point for [A0009 v6](../tasks/Yin_T_A0009_v6.md#flexible-working-milestones) on [S116](../strategies/Yin_S_A0116.md#route).
A median formed with sums and intersections turns an average approximation into a single approximation simultaneously at every rank.

## Statement

### Equations over a compact convex set of ranks

Use any unital ring \(R\), an integer \(n\ge1\) and a nonempty compact convex subset \(K\subseteq P(R)\) of the normalized Sylvester matrix ranks with their pointwise topology.
Use the lattice \(\Lambda_n\) of positive primitive formulas in \(n\) variables, that is, projected homogeneous systems of equations as in [C982](Yin_C_A0982_v1.md#dimensions-of-projected-equations).
The order uses inclusion on every left module.
For \(x\in K\) write
\[
             \Delta_x(E,F)=d_x(E+F)-d_x(E\cap F)
\]
for the distance from the formula dimension \(d_x\).
Take the metric quotient and completion at \(x\), denoted by \(\Lambda_n(x)\), and let \(E_x\) denote the image of \(E\).
We use the same letter \(\Delta_x\) for the resulting metric.

For any family \(T_x\in\Lambda_n(x)\), the following are equivalent.

1. For each \(E\in\Lambda_n\), \(x\mapsto\Delta_x(E_x,T_x)\) is continuous affine.
2. There are formulas \(E_j\in\Lambda_n\) with
   \[
                         \sup_{x\in K}\Delta_x((E_j)_x,T_x)\longrightarrow0.
    \tag{1}
   \]

Thus the completion at the supremum distance is exactly the space of these families.
For any list of \(2m+1\) formulas with \(m\ge0\) there is one formula \(E\) made from them using only sums and intersections with
\[
       \Delta_x(E_x,T)\le
              \frac{1}{m+1}\sum_{i=1}^{2m+1}\Delta_x((E_i)_x,T)
 \tag{2}
\]
simultaneously for all normalized ranks \(x\) and all targets \(T\) in the respective completions.

### Compatible matrices

Use the ranked rings \(U_x(R)\) with maps \(p_{xy}\) as in C2409.
In this part take \(K=P(R)\ne\varnothing\).
A family of matrices \(A_x\) of one finite size \(h\times l\) in these rings is compatible when \(p_{xy}(A_x)=A_y\) for all \(x\succeq y\), where \(x\succeq y\) is the implication of vanishing for all nonnegative continuous affine functions.
Use \(x\) also for the extended rank of the stalk.
Every graph \(\{(z,A_x z)\}\) defines a point of \(\Lambda_{l+h}(x)\) when \(l+h>0\).

* If \(K\) has countable tightness, the graphs of any compatible matrix family satisfy (1).
  Countable tightness means that a point in the closure of a set belongs to the closure of some countable subset of it.
* Suppose \(R\) is von Neumann regular, meaning that for each \(a\in R\) some \(b\in R\) satisfies \(aba=a\).
  The stalk at \(x\) is then the quotient of \(R\) by the ideal of elements of rank zero there.
  For an arbitrary family of matrices, even without countable tightness, its graph satisfies (1) exactly when there are matrices \(B_j\) over \(R\) with
  \[
                          \sup_x x(B_j-A_x)\longrightarrow0 ,
   \tag{3}
  \]
  using their images in each stalk.
  In this regular case the test in part 1 above for a family of graphs may be reduced to the continuity and affinity of \(x\mapsto x(B-A_x)\) for every fixed \(B\) of the same size over \(R\).

### Recovery of regular rings and maps

Suppose \(R\) is regular, its normalized ranks jointly detect every nonzero element and it is complete in the uniform rank metric
\[
                        d_*(a,b)=\sup_{x\in P(R)}x(a-b).
\]
If \(P(R)\ne\varnothing\) has countable tightness, the canonical map
\[
             R\longrightarrow\varprojlim_{x\succeq y} U_x(R)
 \tag{4}
\]
is an isomorphism.
The right side is simply the ring of all compatible families with pointwise operations.
Without the tightness hypothesis one gets exactly those compatible families \(a_x\) for which \(x\mapsto x(b-a_x)\) is continuous for every \(b\in R\).

With tightness as in (4), for **any** unital ring \(B\), the maps of ranked stalk data from the space of \(R\) to the space of \(B\) in [C2409](Yin_C_A2409_v1.md#arrows) correspond naturally and bijectively to the ring maps \(B\to R\).
The countable tightness case can hold even in the absence of a detecting point.
The continuity qualification in the general case cannot be deleted.

## Argument

### Sorting in the formula lattice

Write \(d=d_x\).
It is a monotone modular dimension.
Indeed for two formulas, map their direct product onto their sum by addition.
The kernel identifies with the intersection by \(v\mapsto(v,-v)\), giving
\[
                           d(E+F)+d(E\cap F)=d(E)+d(F)
\]
by the image and kernel identities in C982.
Thus \(\Delta_x\) is a pseudometric.
For the triangle inequality use
\[
       d(E\cap F)+d(F\cap G)\le d(F)+d(E\cap G)
\]
and the expression \(d(E)+d(F)-2d(E\cap F)\) for the distance.
Both lattice operations with one variable fixed are nonexpansive.
For example
\[
     d(E+H)-d((E\cap F)+H)\le d(E)-d(E\cap F)
\]
by modularity and monotonicity of intersection with \(H\).
Use the analogous bound for \(F\) and inclusion of the common term in the intersection of the sums.
The intersection operation follows dually, reversing order and using \(n-d\).
Dimension is also nonexpansive and all these identities extend by completion.

For fixed target \(T\), the function \(\Delta_x(E,T)\) is submodular in \(E\).
Indeed \(d(E\cap T)\) is supermodular, since the sum of the two intersections lies in the intersection with the sum.
Use the distance expression above.
Consequently replacing a pair of formulas by their intersection and sum cannot increase the total of their distances to any target, separately at each rank.

Apply this comparator to the first two positions, then the second and third, and so on through the list.
The last position now contains the sum of the entire list.
Repeat on the remaining prefix, continuing until the list is ordered.
The earlier positions stay below each final position already fixed, so the resulting list is a chain even in a nondistributive lattice.
Take its middle member \(E\).
In a chain, \(d(T)-d(E\cap T)\) decreases and \(d(E+T)-d(T)\) increases as \(E\) increases.
The first \(m+1\) members bound the first loss at the median, and the last \(m+1\) bound the second.
The two losses add to the distance.
This proves (2).

### From pointwise choices to one formula

Suppose first the distance functions to all global formulas are continuous affine.
For each \(\epsilon>0\), at each rank there is some formula with distance less than \(\epsilon\) by density in that fiber.
By continuity and compactness finitely many formulas suffice for this cover.
The tuple of their distance functions has compact convex image in a finite real coordinate space.
This image misses the closed orthant in which every coordinate is at least \(\epsilon\).
Strict separation gives a nonnegative vector of weights summing to one with the weighted average distance uniformly less than \(\epsilon\).
Indeed the separating functional with lower bound on that orthant must have nonnegative coefficients and can be normalized by their sum.
Since the distances are bounded by \(n\), approximate the weights by frequencies in one odd uniform list, with repetitions, keeping the strict uniform bound.
By (2) its median has distance at most \(2\epsilon\) everywhere.
This proves (1).

Conversely a distance to a fixed formula is then a uniform limit of continuous affine functions, by the triangle inequality and the rank formulas in C982 for dimensions.
This proves the equivalence.
The family space on the right is closed for the supremum distance, by this same uniform limit argument.
It is complete as a closed subset of a product of complete metric spaces in the bounded supremum metric.

### Rational graphs

A matrix over \(U_x(R)\) has a presentation \(A+B L^{-1}C\) with \(L\) full at \(x\) by [C844](Yin_C_A0844_v1.md#ranks-and-rational-charts).
Represent its graph in \(\Lambda_{l+h}\) by
\[
             \{(z,w):\exists q,\ Lq=Cz,\ w=Az+Bq\}.
\]
It becomes the actual graph on every left \(U_x(R)\)-module.
Dimensions, including of sums and intersections with any other formulas, are preserved by passage to the ranked stalk by C982.
Thus different presentations give the same metric point.
For two matrices \(A_x,B_x\) of this size the distance of their graphs is
\[
                2x(A_x-B_x),
 \tag{5}
\]
by projecting the intersection onto the input kernel of the difference.

Let \(A_x\) form a compatible family.
The distance from its graph to each fixed formula is affine.
Indeed a proper convex combination \(w\) of two ranks satisfies \(w\succeq x\) for each constituent, so the graph presentation at \(w\) is simultaneously valid at both.
This proves affinity by computing the distances with one formula.
Likewise on the closure of any nonempty countable subset the same single presentation suffices.
Use for \(w\) the barycenter of a probability giving every member positive mass.
Every nonnegative continuous affine function vanishing at \(w\) vanishes on the whole closure.
Consequently the distance is continuous there.
Under countable tightness this proves continuity on the entire base.
Otherwise a point of discontinuity would lie in the closure of points with a fixed positive gap from its value, hence in the closure of a countable subset of those points.
This proves (1) for the asserted graphs.

### Replacing a formula by a matrix on a regular ring

For clarity, over a regular ring every finitely generated submodule of a finite free right module is a summand.
For a principal right ideal use the idempotent \(ab\) when \(aba=a\).
If an ideal \(eR\) given by an idempotent has one generator \(c\) added, the new part is \((1-e)cR\), a summand inside \((1-e)R\) by restricting a projection onto that principal right ideal.
This proves the assertion in one coordinate.
For more coordinates project onto the first coordinate.
The image ideal is projective, so the sequence splits, leaving a finitely generated kernel in the remaining coordinates.
Use induction there and extend the chosen lift of the first image as zero on its complement.
Subtracting the tail of that lift by a triangular automorphism of the ambient free module gives the desired splitting.

Thus every rectangular matrix \(M\) has an inner inverse \(L\) with \(MLM=M\).
One can split the surjection onto the image and extend back by zero.
If \(M\) is square and full at \(x\), then both \(ML\) and \(LM\) have full rank.
Their complementary idempotents have rank zero by the direct decomposition into the two images, equivalently by the dimension rule of C982.
Hence \(M\) is already invertible modulo the scalar rank-zero ideal.
In this assertion a matrix of rank zero has every entry of rank zero by the product bound.
The rank descends to that quotient and is faithful there.
It follows directly from (4) of C2409 or the border rule of C844 that the quotient equals \(U_x(R)\).

For a formula \(E\) in \(l+h\) variables, realize it on the left module \(R\).
The resulting right submodule \(E(R)\) of the column module \(R^{l+h}\) is the image under coordinate projection of a matrix kernel, hence a finitely generated summand by the splittings just proved.
The split description works also on every left \(R\)-module by tensoring.
In detail the kernel of a matrix is the image of \(I-LM\) for an inner inverse, and for the projection of that image the new matrix image again splits.
So the formula is the image of an idempotent on all modules.
Sums, intersections and the projection onto the first \(l\) coordinates are computed by these same split systems.

Let \(D\subset R^l\) be that input projection of \(E(R)\) and let \(W\) be its vertical kernel in the last \(h\) coordinates.
Split \(E(R)\to D\), and extend the last coordinates of a chosen splitting to a matrix \(B:R^l\to R^h\) by zero on a complement of \(D\).
Then \(E\) meets the graph of \(B\) exactly on the graph over \(D\), including after passage to any stalk.
Writing \(d_x(D),d_x(W)\) for their formula dimensions gives
\[
        \Delta_x(E_x,\operatorname{gr}B)=l-d_x(D)+d_x(W).
\]
The right side is at most \(\Delta_x(E_x,\operatorname{gr}A_x)\) for any target graph, because its intersection with \(E_x\) projects injectively into \(D\) and \(d_x(E)=d_x(D)+d_x(W)\).
Consequently (5) and the triangle inequality give
\[
                         x(B-A_x)\le \Delta_x(E_x,\operatorname{gr} A_x).
 \tag{6}
\]
This choice of \(B\) is independent of the target and the rank.

Now (1) implies (3) by (6) and the converse follows from (5).
For the reduced continuity and affinity test, if all distances to global graphs have these properties, each target can be matched at its point by a global graph since the stalk is a quotient.
Use only these graphs for the finite cover and separation.
The median need only be a formula, which (6) turns back into a matrix.
Conversely (3) gives the stated continuity and affinity by uniform approximation.
The empty sizes have only the zero matrix and require no tests.

### Global sections and arrows

For compatible scalar families the affinity of \(x\mapsto x(b-a_x)\) follows from the same common presentation argument as for graphs.
Whenever the continuity test holds, (3) gives a Cauchy sequence in \(d_*\), since the individual ranks are unchanged on passing to stalks.
Under completeness its limit has the desired image in every stalk by faithfulness there.
Conversely a global element gives continuous affine functions.
Joint detection makes the global element unique, proving (4) and the general continuity version.
The same reasoning works on finite matrices, since the rank of each entry is bounded by the matrix rank and matrix rank is at most the sum of the entry ranks.

A map of stalk data gives for each element of \(B\) an element in each rational stalk of \(R\) by using the indicated base map and fiber maps.
These form a compatible family, so (4) lifts them uniquely to a unital ring map \(B\to R\).
Its restriction of ranks is the prescribed map by rank preservation of the fiber embeddings.
Its induced stalk maps agree on \(B\) with the prescribed ones and hence on all stalks by the border description.
This also proves uniqueness and naturality, as the construction in the other direction is restriction with the induced maps of C2409.

### Two Stone spaces

For any Stone space \(Z\) take the ring of continuous functions to the discrete field \(\mathbb F_2\).
It is regular and its uniform rank metric is discrete, since point evaluations distinguish sections.
Its ranks are the regular probabilities on \(Z\), and the property of having no detecting point follows whenever every measure misses some nonempty clopen.
These facts follow from [C2406](Yin_C_A2406_v1.md#all-ranks-on-sections) and the definition of \(\succeq\).

First take the one-point compactification of an uncountable discrete set \(I\).
A probability is specified by nonnegative masses on \(I\) with finite subsums at most one, the remainder going to the last point.
This follows by regularity since compact subsets of \(I\) are finite.
The topology is the pointwise topology on these masses by uniform approximation of continuous functions by constants plus finite support.
Each measure is nonzero on only countably many of these coordinates, so there is no detecting point.
Nevertheless this compact set has countable tightness.
For a point in the closure of a set of measures, enumerate its nonzero coordinates.
Choose measures in the set successively.
At step \(m\) approximate the desired point within \(1/m\) on the first \(m\) coordinates of that enumeration and the first \(m\) of each of the enumerations of nonzero coordinates of the previously chosen measures, taking shorter lists in full.
These are finitely many requirements.
The resulting sequence converges coordinatewise, including at the unused coordinates where all masses are zero.

For contrast take \(Z=[0,\omega_1]\).
The [last example in C2409](Yin_C_A2409_v1.md#why-continuity-has-to-be-tested) provides a compatible family continuous on each support and discontinuous in rank along the point masses.
It cannot come from a global element, although this ring is again complete in its discrete uniform rank metric.

## Current assessment

[Selected decision](#decision-reviewed-uniform-equations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:41 |
| status | open |
| reason | The uniform approximation, the matrix replacement and the countable tightness criterion await independent verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform completion of the formula lattice, median inequality, rational graphs, recovery of regular rings and maps and the two boundary examples. |
| argument | [Argument](#argument) | Modular distances, sorting, separation, closure of countable sets, split column modules, extension of partial graphs and Stone examples. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Rational stalks with full matrices inverted and the border formula. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Projected equations, images, dimension identities and preservation under ring maps with rank restriction. |
| dependency | [C2406](Yin_C_A2406_v1.md#decision-reviewed-division-stalks) | Regular section rings over Stone spaces, their ranks and restriction to the support. |
| dependency | [C2409](Yin_C_A2409_v1.md#decision-reviewed-stalk-criterion) | Maps on ranked stalks, testing order, arrow construction and ordinal counterexample. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Strict separation of a compact convex set from a disjoint closed orthant in finite dimensions. |

### Decision reviewed-uniform-equations

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:47 |
| status | proved |
| reason | I accept the proof of uniform approximation by equations, the median estimate and the conclusions for regular rings and maps with the two Stone space examples. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform completion of the formula lattice, median inequality, rational graphs, recovery of regular rings and maps and the two boundary examples. |
| argument | [Argument](#argument) | Modular distances, sorting, separation, closure of countable sets, split column modules, extension of partial graphs and Stone examples. |
| dependency | [C844](Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Rational stalks with full matrices inverted and the border formula. |
| dependency | [C982](Yin_C_A0982_v1.md#decision-reviewed-arbitrary-base) | Projected equations, images, dimension identities and preservation under ring maps with rank restriction. |
| dependency | [C2406](Yin_C_A2406_v1.md#decision-reviewed-division-stalks) | Regular section rings over Stone spaces, their ranks and restriction to the support. |
| dependency | [C2409](Yin_C_A2409_v1.md#decision-reviewed-stalk-criterion) | Maps on ranked stalks, testing order, arrow construction and ordinal counterexample. |
| support | [Con90](../audits/literature/Con90/readme.md#yin) | Strict separation of a compact convex set from a disjoint closed orthant in finite dimensions. |
| review | [R2383](../audits/reviews/Yin_R_A2383_v1.md#finding) | Independent verification of the full statement and argument, including all topology, passage to completions, matrix replacement and arrows. |
