---
author: Yin
---

# Products of Bernoulli actions with additional labels on group sets

For A0006 v2 on S42, [C2536](Yin_C_A2536_v1.md#statement) treats a single action of a graph of groups, and [C2695](Yin_C_A2695_v1.md#statement) retains products of ordinary Bernoulli actions.
For amalgamation over a subgroup \(H\) one would like a label invariant under \(H\) that distinguishes different cosets.
We keep these labels by matching the observables on each part of an edge orbit.

## Statement

Use countable groups and countable sets.
Write \(B_E=[0,1]^E\) with independent uniform labels, with a left action on \(E\) acting by \((g x)_s=x_{g^{-1}s}\).
In \(B_V\) for a group \(V\) use the regular left action.
Let \(\mathcal C\) be a class of groups satisfying [C2586 (1)](Yin_C_A2586_v1.md#statement) on all finite nonempty lists with repetitions.
Thus the product of the separate Bernoulli orbit relations on the \(B_V\) has MDC.
Use [C2535](Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) for MDC, with integral kernels acting on columns, their diagonal trace summed on matrix diagonals and zero omitted in the singular logarithmic integral.

Take a countable connected graph of groups with injective edge maps, amenable edge groups, vertex groups \(V\) in \(\mathcal C\) and fundamental group \(\Lambda\).
Regard the vertex groups as subgroups by a fixed maximal tree presentation.
Let \(E\) be any countable \(\Lambda\)-set with the following property.
For each vertex \(V\) and each \(V\)-orbit in \(E\), the stabilizer \(S\) of a representative admits
\[
           N\unlhd V,\qquad N\le S,\qquad
           V/N\in\mathcal C,\qquad S/N\text{ amenable}.                \tag{1}
\]
One may first enlarge \(\mathcal C\) by [C2694](Yin_C_A2694_v1.md#closure-under-graph-actions), in particular by adding sofic groups.
Then amenable stabilizers and fixed points both qualify.

For any finite nonempty list of such constructions, with repetitions and arbitrary choices of \(E\), the product of the separate orbit relations of
\[
                    \Lambda\ \curvearrowright\ X=B_\Lambda\times B_E  \tag{2}
\]
has MDC.
One may keep any finite list of ordinary Bernoulli actions of members of \(\mathcal C\) as other factors.
In particular for \(E=\Lambda/H\) it suffices that \(V\cap g H g^{-1}\) be amenable for every vertex and every \(g\in\Lambda\).
This includes a subgroup \(H\) acting freely on the associated tree even when \(H\) itself is nonamenable.

The first factor in (2) ensures essential freeness.
Constant coefficients again give \(\mathcal P_\Lambda(T)\ge0\) for all finite integral group-ring matrices, with the regular trace summed on matrix diagonals.
The additional conclusion for A0006 concerns the measurable coefficients in products of the actions (2).

## Argument

### What must be preserved in a word test

First work with one entry (2).
Given finitely many based loop words and finitely many finite-valued observables on \(X\) depending on finitely many coordinates, we construct the following data with errors as small as desired.

* There is a model probability space \(Y\) with a probability preserving orbit relation and a measure preserving map \(\pi:Y\to X\).
  Each path step acts in the full group of the model relation, with actual inverses for reverse steps.
  Write \(T_w\) for the composition along a loop word \(w\) and \([w]\in\Lambda\) for its value.
* For every tested observable \(f\) and word \(w\), outside a set of arbitrarily small measure,
  \[
                   f(\pi(T_w y))=f([w]\pi(y)).                         \tag{3}
  \]
  The fixed point probability of each \(T_w\) differs from its group identity indicator by an arbitrarily small amount.
* The model relation is a finite product of ordinary Bernoulli orbit relations of groups in the indicated enlargement of \(\mathcal C\).

Use the path conventions of [C377 v4](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop) and [C695](Yin_C_A0695_v1.md#argument).
Products act from the rightmost term first.
For an oriented edge \(e:v\to w\), let \(i_e,j_e\) denote the initial and final incidence maps.
The actual transformation \(t_e\) on \(X\) uses the stable symbol with
\[
                           t_e i_e(a)=j_e(a)t_e ,
\]
using the identity for tree edges.
Fix finite reductions of all tested identity loops to trivial paths.
Include their steps and all required incidence elements in a finite test.
We need only the finitely many vertices and edges occurring there and on the given paths, including the base vertex.

### The model at a vertex

For each needed vertex \(v\) with group \(V\), we construct a space \(Y_v\) with a \(V\)-action in the full group of an ergodic relation, and a measure preserving map \(\pi_v:Y_v\to X\).
Its \(B_\Lambda\) projection is exactly \(V\)-equivariant.
For any prescribed finite sets of elements \(a\in V\) and coordinates \(s\in E\) it has, with arbitrarily high probability,
\[
                 \pi_v(a y)_s=(a\pi_v(y))_s                             \tag{4}
\]
simultaneously for these choices.
The finite choices will be made below before fixing this model.

Take \(B_{V*\mathbb Z}\) with \(V\) acting by inclusion.
The labels on the subgroup \(V\) give its regular Bernoulli field.
Split each uniform label into countably many independent uniforms as in C2535.
Since the \(V\)-action on \(\Lambda\) is a disjoint union of regular orbits, this gives the required equivariant \(B_\Lambda\) projection.
Reserve independent fields for unused orbits of \(E\) on which no move is tested, for instance by assigning independent uniforms from unused digits at the identity.

For each of the finitely many used \(V\)-orbits choose (1) and use another independent factor \(B_{(V/N)*\mathbb Z}\), with \(V\) acting by projection and inclusion.
Identify the orbit with \(Q/D\) for \(Q=V/N,\ D=S/N\).
Use the labels on \(Q\), split into independent selector and value fields.
For a site \(s\) with fixed representative \(c_s\in Q\), select the lift \(l_y(s)\) with least selector on \(c_s U\), where \(U\) is a finite nonempty left Følner set of \(D\).
Use one selector field for the entire orbit.
Read the value field at that lift.
Ties have probability zero and can be resolved measurably.
Given the selectors, distinct sites of the orbit use distinct positions because their cosets are disjoint.
Thus these are independent uniform values on all the sites and independent of the other fields.
This proves the exact distribution assertion.

For a prescribed \(a\) let \(\bar a\) be its image in \(Q\).
In the selector field at \(a y\), the sets for the two choices at \(s\) and at the translated lift of \(a^{-1}s\) are
\[
                         c_s U,\qquad \bar a c_{a^{-1}s} U .
\]
They differ by a fixed left translate of \(U\) in \(D\) after removing \(c_s\).
The probability of different minima equals the size of the symmetric difference divided by the size of the union.
This proves (4) by the left Følner property and the shift convention on the value field, as in [C2696](Yin_C_A2696_v1.md#choosing-the-group-element-at-a-color).

All groups defining these Bernoulli factors are in the enlargement by free products with \(\mathbb Z\).
Take the separate orbit relations of the full groups \(V*\mathbb Z\) and \((V/N)*\mathbb Z\) on their respective factors.
These actions are ergodic, since their groups are infinite and a translate can separate any two finite sets of coordinates, as in C2695.
Their product relation is ergodic, and the diagonal \(V\)-moves lie in its full group.
Take \(Y\) to be the independent product of the spaces \(Y_v\), with the product of all these relations.
Use the vertex moves on their own factors, taking their actual inverses for inverse letters.
View each \(\pi_v\) as a map on \(Y\), using \(\pi\) at the base vertex.

### Matching a finite family of names across edges

Include among the observables a quantization of the identity label of \(B_\Lambda\) into \(m\) equal intervals.
For a path and an observable to be read at its end, pull the observable back along the actual remaining steps at every intermediate vertex.
There are finitely many such functions, and the translates still depend on finitely many coordinates.
For each step from \(v\) to \(w\) with true map \(T\) and model map \(T'\) we require
\[
                        f(\pi_w(T' y))=f(T\pi_v(y))                    \tag{5}
\]
with small error for the needed finite list at its final vertex.
For a vertex move this is exactly the finite requirement (4) and the true regular field.
For edge steps treat both directions, including at a loop.

Fix a direction of each needed edge.
Work first on the actual space \(X\).
Partition the initial incidence orbits into bounded finite parts using only the \(B_\Lambda\) field.
Use [C2695](Yin_C_A2695_v1.md#matching-both-ends-of-each-edge) with a finite left Følner set \(F\) of the edge group.
At a point choose the center of minimum identity label among \(i_e(f)^{-1}x\), \(f\in F\), using the entire edge group as \(F\) when finite.
Distinct positions along the subgroup have independent continuous labels.
The probability that \(x,i_e(a)x\) choose different centers is bounded by
\[
                            |F\triangle a F|/|F|.
\]
Make these errors small for the finitely many required \(a\).
For a nonempty \(I\subset F\) let \(C_I\) consist of the centers \(z\) for which exactly \(i_e(f)z,\ f\in I\), choose \(z\).
The translated sets \(i_e(f)C_I,\ f\in I\), partition \(X\) modulo null sets, by freeness and uniqueness of the chosen center.
The center need not choose itself.
Use the transported center set \(t_e C_I\) at the other end, with translates \(j_e(f)t_e C_I\).
These sets also form a partition after translating, and the corresponding errors for the reverse direction are the same.
The unrefined center sets and their translates depend only on the regular field.

Refine each \(C_I\) by the finite pattern at \(z\) of the required observable values at both
\[
                         i_e(f)z,\qquad t_e i_e(f)z
                                      \quad(f\in I).
\]
Here include the observables at the respective endpoints for (5) in both directions.
For each refined cell \(C\) pair \(\pi_v^{-1}(C)\) with \(\pi_w^{-1}(t_e C)\) inside the product relation on \(Y\).
Their measures are exactly equal.
Such a partial measure preserving bijection exists by ergodicity as in [C2695](Yin_C_A2695_v1.md#finite-reductions-and-one-common-relation).
Indeed greedily matching unused portions by enumerating the countable acting product group leaves equal remainders with no translates meeting in positive measure, so they are null.

For paired centers \(y_0,y_1\) use the edge map
\[
                         i_e(f)y_0\ \longmapsto\ j_e(f)y_1
                                               \qquad(f\in I),          \tag{6}
\]
now using the vertex model moves.
The translations of all the refined cells still partition on each side.
For a fixed \(I,f\) their union is the translate of the pullback of the **unrefined** center set, which by exact regular equivariance is the pullback of its translate.
Thus (6) defines an invertible probability preserving transformation in the full group, with the reverse edge using the inverse.
This argument uses no independence between the two ends of an edge.

The model edge relation succeeds whenever the two points in the source incidence orbit belong to the same part.
Indeed if the original index is \(f\), the index after \(i_e(a)\) is \(a f\) there, and both are sent to the same paired part at these very indices.
This statement concerns the unrefined partition defined by centers, whose boundary error is unchanged by pullback.
No error from (4) enters the edge relation.

For (5), values of the endpoint observables computed at the true translated centers agree across each matched pattern by construction.
More explicitly, when \(\pi_v(y_0)=z\in C\) and \(\pi_w(y_1)=t_e z'\in t_e C\), the required values at \(t_e i_e(f)z\) and \(t_e i_e(f)z'\) agree.
The corresponding values at \(i_e(f)z\) and \(i_e(f)z'\) also agree for reverse tests.
To read them on actual model members, require (4) for \(i_e(f)\) and \(j_e(f)\) at the respective centers, including the coordinates of the observable pulled back by the true step when it is on the other side.
These are finite requirements after the sets \(F\) and the lists of observables have been chosen.
For each index \(f\), translating the exceptional sets preserves measure, and pairing the centers also preserves measure.
Thus the total error is bounded by summing the errors for the two ends over the finitely many indices and tests.
It can be made arbitrarily small by the choice in (4).
This proves (5) and avoids any assertion of independence conditioned on being a center.

### Fixed points and integral matrices

Since all steps preserve probability, applying (5) successively to the translated observable lists gives (3) by a finite union bound.
For an identity loop, each chosen reduction has arbitrarily small error by (6), the incidence boundary estimates, exact vertex multiplication and exact reversal.
Disagreement probability is unchanged by composing on either side with a common probability preserving bijection.
Consequently such a loop fixes almost every point up to arbitrarily small error.
For a nonidentity loop the true identity labels at the start and end are independent uniforms.
On a model fixed point the quantized labels must agree if (3) holds.
The probability is thus bounded by \(1/m\) plus the error.
Choose \(m\) first, then the edge partitions, and finally the vertex accuracies.
This proves all the desired word and observable tests.

For the product of actions, all model relations together have MDC by the initial product assumption and C2694, including any unchanged blocks.
We justify the transfer for the specified observables since a fixed point test alone would only provide the ordinary Bernoulli conclusion.
Use finite sums of translations with bounded integer coefficients depending on finite partitions in finitely many label coordinates, as in [C2535](Yin_C_A2535_v1.md#action-rings-and-moments) and [C2694](Yin_C_A2694_v1.md#testing-the-product-of-actions).
These suffice.
Indeed first truncate the group translations of each integral kernel using essential freeness, retaining the row and column bounds and converging in trace square norm.
For fixed truncations approximate the finitely many coefficient level sets by disjointified finite unions of cylinder rectangles.
This gives trace square convergence again with a common norm bound at this stage.
With a common norm bound all Gram moments pass by telescoping and trace Cauchy–Schwarz.

For a fixed matrix of such finite sums, take a fixed loop word for each used group element in each block.
On its model use the corresponding composition, with adjoints using the inverse composition.
Use the coefficient functions pulled back by the product of the base vertex maps \(\pi\).
The model matrix is an integral kernel matrix on the product relation.
Indeed the transformations have graphs there and the sums are finite with bounded integral coefficients.
Its norm bound depends only on the finite expression and the coefficient bounds.

Test a fixed finite set of Gram moments.
For each term of their expansion the trace is the integral of a product of the coefficient values at the successive points multiplied by the indicator of return in all blocks.
Use the word tests for the full paths and (3) at all intermediate reads, including the appropriate endpoints for adjoints.
The finite partitions for the coefficients give finite observable lists per block.
Off sets of arbitrarily small measure the returns agree with the group identity indicators and all reads agree with the true reads from the initial projected points.
These points have the exact target joint distribution by independence between blocks.
The actual actions are essentially free, so this gives the target traces up to errors tending to zero.

Taking successively larger finite tests gives weak convergence of the Gram measures with their original summed traces by the uniform bound.
On the bounded interval the logarithm assigned zero at zero is upper semicontinuous and bounded above.
Thus nonnegativity of its integrals passes from the model measures to the target, and then through the two preliminary approximations in reverse order.
For singular values the integral is half the Gram integral.
This proves MDC of the product.
The coset assertion uses the stabilizer formula in the statement, and the constant coefficient assertion follows from the regular trace on an essentially free action.

## Current assessment

[Selected decision](#decision-reviewed-extra-labels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T08:02 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | MDC on products of separate actions with extra group sets, normal subgroup tests and the coset case. |
| argument | [Argument](#argument) | Observable models at vertices, relative coordinates, pairing centers with specified names, endpoint tests and the trace limit. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Path and maximal tree presentations and the normal form for based loops. |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Directed edge convention in the path groupoid. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured kernels, translation truncations, independent uniform fields and Gram tests. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Definition of the product condition. |
| dependency | [C2694](Yin_C_A2694_v1.md#decision-reviewed-graph-wreath) | Enlargement of the initial class and passage to measured integral kernels by bounded Gram approximations. |
| dependency | [C2695](Yin_C_A2695_v1.md#decision-reviewed-amalgam-actions) | Minimum partitions, boundary estimates, ergodicity and matching within a product relation. |
| dependency | [C2696](Yin_C_A2696_v1.md#decision-reviewed-orbit-transports) | Quotient lifts with small translation error. |
| support | [C2536](Yin_C_A2536_v1.md#decision-reviewed-measured-graphs) | Single-action result on graphs of groups with amenable edges. |

### Decision reviewed-extra-labels

| Field | Value |
| --- | --- |
| date | 2026-12-31T08:07 |
| status | proved |
| reason | The regular fields give exact partitions, and refining at the centers preserves the prescribed true reads. The two vertex errors are controlled after fixing the finite shapes. The resulting models retain both the fixed points and the coefficient reads needed for the joint trace. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | MDC on products of separate actions with extra group sets, normal subgroup tests and the coset case. |
| argument | [Argument](#argument) | Observable models at vertices, relative coordinates, pairing centers with specified names, endpoint tests and the trace limit. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Path and maximal tree presentations and the normal form for based loops. |
| dependency | [C695](Yin_C_A0695_v1.md#decision-reviewed-amenable-edges) | Directed edge convention in the path groupoid. |
| dependency | [C2535](Yin_C_A2535_v1.md#decision-reviewed-bernoulli-tests) | Measured kernels, translation truncations, independent uniform fields and Gram tests. |
| dependency | [C2586](Yin_C_A2586_v1.md#decision-reviewed-product-actions) | Definition of the product condition. |
| dependency | [C2694](Yin_C_A2694_v1.md#decision-reviewed-graph-wreath) | Enlargement of the initial class and passage to measured integral kernels by bounded Gram approximations. |
| dependency | [C2695](Yin_C_A2695_v1.md#decision-reviewed-amalgam-actions) | Minimum partitions, boundary estimates, ergodicity and matching within a product relation. |
| dependency | [C2696](Yin_C_A2696_v1.md#decision-reviewed-orbit-transports) | Quotient lifts with small translation error. |
| support | [C2536](Yin_C_A2536_v1.md#decision-reviewed-measured-graphs) | Single-action result on graphs of groups with amenable edges. |
| review | [R2686](../audits/reviews/Yin_R_A2686_v1.md#finding) | Independent review of the entire statement and argument, including group sets, translated center patterns, exceptional probabilities and measured determinant transfer. |
