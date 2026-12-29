---
author: Yin
---

# Twisting a metric by a finite action and locating its minimizing projections

For a metric over a subgroup, the relevant projection can lie in the rank closure of a larger group ring.
We give two ways to restrict its Fourier support, using both the subgroup's images in finite quotients and symmetries fixing the subgroup pointwise.
The finite quotient test separates a label from the whole image of the subgroup.
It does not require the image of the subgroup to be trivial.

I developed this result on 29 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It supplies common projections for the two ends of an edge when no rational description over the edge is available.
The finite twist in [C730 (6)](Yin_C_A0730_v1.md#the-center-and-finite-twists) acts on trials.
Here we compare **all** trials for the twisted metric with trials for the original metric.

## Statement

Let \(J\) be a discrete group with \(D(J)\), nonnegative omitted-zero logarithm \(\mathcal P\) for integral square matrices in left convolution.
Write \(M=\mathcal N(J)\) with group trace summed on matrix diagonals, denoted by \(\mathrm t\).
Use the actual star-regular closure \(R\) of \(\mathbb QJ\) in the affiliated algebra and its rank closure \(E\).
Use subspaces with projection \(P_W\) over the specified ring, closed sums and images, dimension \(d(W)=\mathrm t P_W\) and range dimension \(r(T)\).

Fix a [height of C676, condition 2](Yin_C_A0676_v1.md#statement) on the subspaces over \(R\) that satisfies
\[
           h(\Delta_\pi W)=m h(W),\qquad \Delta_\pi(g)=g\otimes\pi(g)
                                                                    \tag{1}
\]
for every action \(\pi\) of \(J\) on a finite set of size \(m\ge1\), using permutation matrices.
The projection of \(\Delta_\pi W\) is \(\Delta_\pi(P_W)\).
These heights exist by C730.
In addition to inner invariance, one can require invariance under any given group of automorphisms admitting a left invariant mean.

For a positive boundedly invertible \(C\in M_n(M)\), write \(\ell=\mathrm t\log\), with \(\ell_W(C)\) the trace logarithm of its compression to \(W\) in the inherited trace.
Use the function
\[
   j_C(t)=\inf_{W\ {\rm over}\ R}\big(2h(W)+\ell_W(C)+t d(W)\big),
                     \qquad t\in\mathbb R .
\]
Then
\[
                  \boxed{\quad j_{\Delta_\pi C}(t)=m j_C(t).\quad}    \tag{2}
\]
At every differentiability point of \(j_C\) the rank limit \(P_t(C)\) of the projections of minimizing sequences is unique, and
\[
                   P_t(\Delta_\pi C)=\Delta_\pi P_t(C).
\]

Suppose \(C\) has entries in \(\mathcal N(A)\) for any subgroup \(A\le J\).
Let \(\Gamma\) be any group of automorphisms preserving \(h\) and fixing \(A\) pointwise.
Then the Fourier support of \(P_t(C)\) lies in
\[
         \{x\in J:\#(\Gamma x)<\infty\}
           \ \cap\
         \bigcap_{q:J\to Q,\ Q\ {\rm finite}}q^{-1}(q(A)).           \tag{3}
\]
In particular, if this set equals \(A\), the projection is over \(\mathcal N(A)\).
There is no rank denominator assumption or descent assertion to the regular closure on \(A\).

The projections are decreasing in \(t\), and zero for \(t>\max(0,\log\|C^{-1}\|)\).
Statements about the family use the differentiability points, omitting a countable set.
For every rectangular integral \(T\) over \(J\) on the \(n\) inputs one has
\[
 \begin{split}
      \int_0^\infty \mathrm t P_t(C)\,dt
                  &=-j_C(0)\ \ge\ -\ell(C),\\
      \ell(T^*T+C)-\ell(C)
                  &\ge\int_0^\infty r(TP_t(C))\,dt .                \tag{4}
 \end{split}
\]
For a block diagonal metric the projections are direct sums of those for the blocks, even when \(T\) couples the blocks.
The construction is equivariant under group isomorphisms transporting the height.

## Argument

### The height and the infimum

The heights satisfying (1) form a nonempty compact convex set by [C676](Yin_C_A0676_v1.md#statement) and the [simultaneous choice of C730](Yin_C_A0730_v1.md#a-common-choice-for-twists-by-finite-representations).
Here \(\Delta_\pi\) is a normal unital embedding implemented from the regular amplification by the fiberwise permutation \(\pi(x)\) at \(x\in J\).
It multiplies traces by \(m\), preserves relative inverses and carries integral matrices to integral matrices.
Automorphisms preserve the set of these heights since they permute the actions in (1).
For a group of automorphisms with a left invariant mean, average the functions \(\gamma\mapsto h(\gamma^{-1}W)\) in each coordinate.
They are bounded there by compactness.
All the defining equalities and inequalities, including those in C676 and (1), pass to the average by linearity and positivity.
This gives the extra invariance claimed.

Use \(F_C(W)=2h(W)+\ell_W(C)+t d(W)\) for the current parameter.
By [C1286, locating a minimizing projection](Yin_C_A1286_v1.md#locating-a-minimizing-projection), the first two paragraphs there apply to these general metrics before any subgroup hypothesis.
In particular \(F_C\) is submodular and the infima add on diagonal blocks.
For a trial on a direct sum, the sum of the objectives on its projection to the first block and its kernel in the remaining blocks is at most the original objective.
This follows from [C730 (4)](Yin_C_A0730_v1.md#changing-the-inner-product) because the coordinate projection between the indicated metrics is contractive.
The dimension terms add exactly.

The function \(j_C\) is concave, finite and \(n\)-Lipschitz.
At each differentiability point any minimizing sequence has a unique common limit projection in rank over \(E\), by [C730, almost minimizing projections](Yin_C_A0730_v1.md#almost-minimizing-projections).
Its dimension is \(j_C'(t)\).
The proof uses the dimension formula and submodularity.
Additivity of the infima gives the block assertion by taking direct sums of minimizing sequences at common differentiability points.
A sum of finitely many concave functions is differentiable only where each is differentiable, by their one-sided slopes.

### All trials for a regular action

First take the left translation action of a finite quotient \(q:J\twoheadrightarrow Q\) of order \(b\).
Denote its twist by \(\Delta\), and write \(D=\Delta C\).
Using twisted trials gives \(j_D(t)\le b j_C(t)\) by (1).

Fix \(\epsilon>0\) and take a trial \(W\) for \(D\) with error below \(\epsilon\).
Apply \(\Delta\) again.
The two copy indices \((x,y)\in Q^2\) now move by simultaneous left translation.
The metric \(\Delta D\) is a direct sum of \(b\) copies of \(D\) on the sets \(x^{-1}y=z\) for \(z\in Q\), using \(x\) as coordinate within each copy.
The trial \(\Delta W\) has error below \(b\epsilon\) by (1) and block additivity.
Project this trial to the block \(z=1\), with closed image \(V\).
The block inequality above gives
\[
                         F_D(V)< j_D(t)+b\epsilon .
\]

Call a matrix on the \(Q\) copies compatible if its block from \(y\) to \(x\) has Fourier support in \(\{g:q(g)y=x\}\).
The projection \(P_V\) is compatible.
Indeed it is the support of the diagonal compression of \(\Delta(P_W)\) to the indicated block.
An entry from \((y,y)\) to \((x,x)\) can only use such labels.
Compatible bounded matrices form a von Neumann algebra, since conjugating by a diagonal of group elements lifting the indices, with the adjoint on the left, gives the full matrix algebra over \(\mathcal N(\ker q)\).
Thus taking support preserves compatibility.
The projection is over \(R\) by the regular operations giving the range.

Right translations of the indices preserve compatibility, commute with \(D\) and preserve the height.
Take \(U\) to be the sum of all \(b\) right translates of \(V\).
By submodularity, the error of a sum is at most the sum of the errors, since the intersection has nonnegative error.
Hence
\[
                        F_D(U)<j_D(t)+b^2\epsilon .
\]
The projection \(P_U\) is compatible and invariant under all right translations, since the join stays in the compatible algebra.
It follows that \(P_U=\Delta P\) for a projection \(P\) over \(R\).
In fact take \(P=\sum_{x\in Q}(P_U)_{x,1}\).
The summands have disjoint quotient supports and right invariance gives \((P_U)_{x,y}=(P_U)_{xy^{-1},1}\).
These equalities give \(\Delta P=P_U\), and faithfulness gives the projection identities for \(P\).
Now (1) gives \(F_D(U)\ge b j_C(t)\).
Letting \(\epsilon\) decrease to zero proves (2) for this action.

### Arbitrary finite actions and Fourier support

Let \(\pi\) act on \(m\) points and take \(Q\) to be its finite image.
Tensoring the \(Q\)-set with the regular \(Q\)-set, with the diagonal action on the Cartesian product, gives \(m\) free orbits.
Thus \(\Delta(\Delta_\pi C)\) is a coordinate permutation of \(m\) copies of \(\Delta C\).
The regular case applied to both metrics gives
\[
               b j_{\Delta_\pi C}(t)=m j_{\Delta C}(t)=m b j_C(t).
\]
At differentiability points the twisted trials from a minimizing sequence now minimize in the limit.
Since their projection distances in rank are multiplied by \(m\), this proves the formula for \(P_t(\Delta_\pi C)\).

For a metric over \(A\), the regular twist \(\Delta C\) respects the partition of \(Q\) into the orbits of left multiplication by \(q(A)\).
Its limiting projection is block diagonal for this partition.
In the column with index \(1\), this excludes all Fourier labels of \(P_t(C)\) with \(q(g)\notin q(A)\).
This works for each quotient.
Every member of \(\Gamma\) fixes \(P_t(C)\) by uniqueness, so the Fourier coefficients are constant on the indicated orbits.
They vanish on infinite orbits by square summability.
This proves (3), using the trace preserving expectation onto a subgroup algebra to recognize support there.

### Integration without discrete ranks

Use the lower semicontinuous extension \(\bar h\) by infima over rank balls from [C731 (4)](Yin_C_A0731_v1.md#heights-in-the-rank-closure).
On subspaces over \(E\) of finite extended height use \(\bar F_C\) for the corresponding objective.
The infimum is still \(j_C(t)\), since each such value is approached by trials over \(R\).
Indeed the compressed metric term is continuous for rank convergence of projections.
One can compute it using \(P_W C P_W+I-P_W\), with spectrum in a common compact subinterval of \((0,\infty)\), and use polynomial approximation and rank convergence of bounded moments.
The objective remains submodular by taking approximating sequences, using [rank continuity of sums and intersections](Yin_C_A0417_v1.md#operations-and-limits) and lower semicontinuity.
Their heights are finite by nonnegativity and the submodular bound for the heights.
At the differentiability points the range \(S_t\) of \(P_t(C)\) therefore attains the infimum with \(\bar h\).
Isomorphisms carrying the height preserve all these constructions.

For \(t<u\), testing \(S_t+S_u\) at \(t\) and \(S_t\cap S_u\) at \(u\) saves at least \((u-t)(d(S_u)-d(S_t\cap S_u))\) by submodularity.
Thus \(S_u\subseteq S_t\).
The claimed vanishing follows from nonnegativity of the height and the lower metric bound.
The first line of (4) follows by integrating \(j_C'\) to the region where \(j_C=0\) and testing the full subspace at zero.

For every finite-height \(W\) over \(E\) put \(j^W(t)=\inf_{Y\subseteq W}\bar F_C(Y)\) over finite-height subspaces.
At a differentiability point of \(j_C\), intersecting \(Y\) with \(S_t\) cannot increase its objective, by submodularity and optimality on the full lattice.
Consequently \(j^W(t+a)-j^W(t)\le a d(W\cap S_t)\) for \(a>0\).
The function \(j^W\) is Lipschitz and eventually zero, and the dimensions on the right are monotone on the common domain.
Integration gives
\[
                   2\bar h(W)+\ell_W(C)
                           \ge -\int_0^\infty d(W\cap S_t)\,dt .
\]
Take any differentiability parameter \(u<0\), set \(S=S_u\) and \(W=S\cap\ker T\).
Both have finite height by C731 (4).
The compression and Schur complement calculation of [C1286](Yin_C_A1286_v1.md#common-minimizers-and-integration) gives
\[
 \begin{split}
 \ell(T^*T+C)-\ell(C)
    &\ge\ell_W(C)+2\mathcal P(TP_S)-\ell_S(C)\\
    &\ge 2\bar h(W)+\ell_W(C)-2\bar h(S)-\ell_S(C)\\
    &\ge -\int_0^\infty d(W\cap S_t)\,dt-j_C(u)+u d(S).
 \end{split}
\]
For the first inequality the inverse of the compressed metric on \(S\), extended by zero, is at most \(C^{-1}\).
This permits the restriction in the logarithmic gain by moving \(T\) to the outside of that inverse.
The Schur complement off \(W\) then dominates the restricted Gram on \(S\ominus W\).
The second line uses C731 (4) and nonnegativity of the image height.
For \(t\ge0\), \(W\cap S_t=S_t\cap\ker T\), independent of \(u\).
Let \(u\) increase to zero and use the first line of (4) and rank-nullity on \(S_t\).
This gives the second line without requiring attainment at the parameter zero.

## Current assessment

[Selected decision](#decision-reviewed-twisted-metrics)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:53 |
| status | open |
| reason | The comparison with arbitrary trials for the twisted metric and the integrated restriction to the rank closure await independent verification. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Choice of height, (2)–(4), limiting projections, blocks and transport. |
| argument | [Argument](#argument) | Regular and general actions, support, minimization in the rank closure and both integral estimates. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Compact family of heights and their inequalities and invariances. |
| dependency | [C730](Yin_C_A0730_v1.md#decision-reviewed-scalar-minimum) | Choice fixed by twists, change of metric and common rank limit. |
| dependency | [C1286](Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | General metric submodularity, block infimum and operator compression inequality. |
| dependency | [C731](Yin_C_A0731_v1.md#heights-in-the-rank-closure) | Lower semicontinuous height and integral maps on the rank closure. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity of lattice operations. |

### Decision reviewed-twisted-metrics

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:56 |
| status | proved |
| reason | I accept the identity for all trials after the second twist and the join of right translates. The rank limits suffice for integration, including when dimensions accumulate at the parameter zero. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Choice of height, (2)–(4), limiting projections, blocks and transport. |
| argument | [Argument](#argument) | Regular and general actions, support, minimization in the rank closure and both integral estimates. |
| dependency | [C676](Yin_C_A0676_v1.md#decision-reviewed-heights) | Compact family of heights and their inequalities and invariances. |
| dependency | [C730](Yin_C_A0730_v1.md#decision-reviewed-scalar-minimum) | Choice fixed by twists, change of metric and common rank limit. |
| dependency | [C1286](Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | General metric submodularity, block infimum and operator compression inequality. |
| dependency | [C731](Yin_C_A0731_v1.md#heights-in-the-rank-closure) | Lower semicontinuous height and integral maps on the rank closure. |
| dependency | [C417](Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity of lattice operations. |
| review | [R2320](../audits/reviews/Yin_R_A2320_v1.md#finding) | Independent verification of the full statement and argument, including the five cited inputs at their stated scopes. |
