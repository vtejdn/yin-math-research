---
author: Yin
---

# Independent review of relative maximality and filtrations for tracial crossed products

## Finding

At 2026-12-30T17:17 UTC I independently reviewed the entire [statement](../../claims/Yin_C_A2578_v1.md#statement) and [argument](../../claims/Yin_C_A2578_v1.md#argument) of C2578 v1 for Yin.
I was a separate agent outside proof development, with the fixed mathematics, specified inputs and comparisons, original Task contract and applicable rules.
I received no prior review conclusions, development discussion or author defense.
I find the proof valid for the stated class, including the tree assertion without a comparison hypothesis, every subgroup in (3), every level \(0<t<1\) and the affiliated intersection in (4).
One sentence about paths has an implicit restriction to closed paths, detailed below.

### Cosets and arbitrary ranks

The twist and normalization make products homogeneous, and the trace rule makes distinct degrees orthogonal even after taking the trace Hilbert space closure of each coefficient space.
Thus \(u_{g_{sc}}^*a u_su_{g_c}\) has degree \(g_{sc}^{-1}sg_c\in H\), with the coefficient in \(A\).
In the block triangular comparison the first diagonal block is the entire stack of \(C,J\).
The two bottom row operations cancel both blocks by \(XJ=KC\), and the middle identity clears \(J\).
The lower comparison on the stack gives
\[
 n-\rho(X)\ \ge\ r(JP_C)-(\rho(C)-r(C))
 \ \ge\ n-r(C)/|F|-(\rho(C)-r(C)).
\]
Indeed the kernel of the stack is the kernel of \(J\) within \(\ker C\), and \(JP_CJ^*\) has norm at most \(|F|\) and trace \(n|F|-r(C)\) by orthogonality of the cosets and traciality on each diagonal.
No projection outside the algebraic rank domain is evaluated by \(\rho\).
In the separate Hilbert space restriction, the output range of \(C\) lies in both the global range closure and the indicated output sites.
Its projection is therefore below the compression of the global range projection, whose summed trace is \(|SF|r(X)\) by the unitary trace vectors.
This proves (5) with the unscaled error \(\rho(C)-r(C)\), also for a singleton window or zero matrix.

### Graphs and the double

The unitaries of a normalized section of the quotient normalize \(A_N\), with all product corrections in \(A_N\) and zero trace on every nonidentity quotient degree.
Conjugation at an incidence carries the base along with the group degrees, so the two edge maps preserve trace and carry the respective regular and rank closures to the required copies.
The reduced path test of C839 concerns **closed** paths.
At each reversal the centered letter omits all degrees that could cause backtracking.
A positive length reduced closed path lifts to a path without backtracking on the tree, hence ends away from its starting lift and has degree outside the initial stabilizer.
The unqualified phrase “each reduced path” in C2578 must be read in this context.
For an open path a single tree edge with identity coefficients already gives degree \(e\).
No open path assertion enters the proof.
The reduced trace rule extends to the von Neumann vertices since centering preserves bounded approximation in trace square norm and a telescoping product difference tends to zero in that norm.

Consequently C987 (3) has identical level projections at both conditionings of each incidence, including the two ends of a loop, and gives equality after the common linearization shift.
Surjectivity of the graph presentation suffices to bound every competing rank by pullback.
Finite connected subgraphs containing the intervening tree paths cover each matrix as required by C983.
For the double, injectivity is needed as well.
The edge coefficients pass to the right using the coset bases, and the left cosets \(wH\) of distinct reduced alternating transversal words \(w\) are disjoint by amalgam normal form.
The corresponding summands are independent, since the products are units and the twist never changes a degree.

The fold pullback has the required trace by the regular tensor factor.
On an injectively mapped subgroup it preserves the trace of every word, hence the normal inclusions and affiliated operations used in C837.
For the paired equations, projection to \(y\) has image \(X_1\wedge X_2\) and kernel two independent copies of \(\ker C\) on affiliated columns.
For a common trial \(W\) in C987 (2), enlarging a private trial to the full space costs at most its added dimension in the lone nonzero vertex image.
The quotient of \(BW+\operatorname{im} C\) by \(\operatorname{im} C\) has dimension \(\dim W-\dim(X\wedge W)\) by the defining projected equations.
The objective is therefore
\[
  \dim W+2b-2\big(r(C)+\dim W-\dim(X\wedge W)\big).
\]
The two identity leaves preserve the ring and ranks, and the formula includes width zero.
Cancelling \(2(b-r(C))\) against the analytic nullity proves (6) with attainment over \(E_H\).
For \(r(X-P)\le\varepsilon\) the common image of \(P\) gives \(r(X_1-X_2)\le2\varepsilon\).
The kernel of a projection difference splits into the common range and the common orthogonal complement.
Thus an attaining \(W\) satisfies \(r(P-W)\le\varepsilon+r(X_1-X_2)/2\le2\varepsilon\).
Projection approximation and rank closedness in C987 give the desired descent without an attainment assumption in the original regular closure.

### Induction and all levels of the filtrations

In the tree for the countable amalgam the kernel \(V\) intersects each lifted incidence in a simultaneous conjugate of \(H\cap N\le N_i\).
The comparison rank agrees on each copy \(A_{G_i}\) and is unchanged by conjugating a matrix by units, so its vertex restrictions are analytic.
The graph result bounds it above on \(A_V\), while the assumed lower bound persists there.
The fixed quotient hypothesis now applies to \(\Omega/V\).
Doubling \(\Omega\) over \(H\) merely reindexes countably many copies with the same fold data.
The greatest double rank of C983 dominates the analytic competitor and restricts correctly to each small copy, so the preceding equality applies to that greatest rank.
This supplies the premise of (6) before the use of permutation invariance.

C984 gives a largest optimizer even at a jump by taking \(Y=P\) and the inclusion of the rank-closed algebra.
Each finite permutation preserves the order and objective and fixes \(M_H\), so it fixes this optimizer.
Every degree outside \(H\) has infinitely many translates of equal coefficient norm, forcing all those coefficients to vanish in the trace Hilbert space.
The optimizer is therefore over \(M_H\), and the double argument places it over \(E_H\).
In nested trial sets a largest optimizer in the smallest set that is largest on the full domain is also largest on each intermediate domain.
This proves the forward passage for every input size and level.

The ordinal construction is increasing by the one-point action and each operation has a set of input stages with a common upper bound.
Restriction of an action preserves its finite-set condition, and intersections or quotient images give the other subgroup assertions stage by stage.
For the set action an orbit with expansion at most the weighted mean suffices because the stabilizer comparison is exact on its whole coefficient algebra.
Then (5) gives an error at most \(\varepsilon r(X)\) for fixed \(X\).
Finite support gives the union step, and changing the base to the kernel crossed product gives the second application in an extension.
In the tree step the forward passage needs only the already established quotient property for each vertex group with trivial kernel.
There is no appeal to the desired property of the whole graph group.
Using \(A_N\) as base identifies every quotient stabilizer algebra with that of its preimage, retaining the stronger greatest rank conclusion.

For \(K=H\cap N\), the subgroup \(H/K\le G/N\) gives agreement for \(K\le H\) from \(K\le K\).
The same input and level then pass through \(H\le G\) and back to the intermediate \(E_N\), proving the converse.
Taking \(N\le H\) or taking \(N\) trivial gives the stated special cases.
Both coefficients in the loss formula are positive, so vanishing forces \(W=P\) by faithfulness.
The graph projection of an affiliated \(x\) in the intersection lies over \(E_G\) by regularity and over \(M_H\) by affiliation.
Its upper left entry has full support, so its relative inverse in \(E_H\) recovers \(x\) by right multiplication of the lower left entry.
The opposite inclusion follows by functoriality and rank continuity.

### Sources and limits

I checked the six direct project inputs at the uses below, including the tree presentation and its source locator in C399 v3.
I found no missing substantive theorem input at these interfaces.
I did not re-audit their upstream proofs or primary sources.
The [rank conventions](../../claims/Yin_C_A0679_v1.md#statement), [coset comparison](../../claims/Yin_C_A0134_v1.md#finite-coset-matrices), [state calculation](../../claims/Yin_C_A1384_v1.md#recovering-the-trace-of-the-kernel-on-cosets) and [permutation argument](../../claims/Yin_C_A1443_v1.md#passing-to-the-copies-at-a-fixed-quotient) match the comparisons made here.
The denominator comparison with [C2497](../../claims/Yin_C_A2497_v1.md#statement) and [C1443](../../claims/Yin_C_A1443_v1.md#statement) is confined to the indicated quotient class.
JL21 is background only and its attribution was outside this inspection.
The [mixed rank test](../../claims/Yin_C_A2502_v1.md#subalgebras-in-the-scalar-limit) motivates the result.
Neither finiteness of logarithmic integrals nor the uniform bounds of the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) follow from this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2578_v1.md#statement) | All hypotheses, (1)–(4), tree assertion, special cases and scope limits. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2578_v1.md#argument) | Whole proof including (5), (6), graph presentations, induction, both directions and affiliated recovery. |
| [Finding](#finding) | [C399 v3](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) | Tree presentations and subgroup stabilizers at lifted incidences. |
| [Finding](#finding) | [C839 v1](../../claims/Yin_C_A0839_v1.md#a-loop-and-a-graph) | Trace characterization by reduced closed paths and incidence orientation. |
| [Finding](#finding) | [C983 v1](../../claims/Yin_C_A0983_v1.md#compatible-ranks-and-the-graph-ring) | Greatest rank on the graph ring, identity leaves and finite subgraph reduction. |
| [Finding](#finding) | [C984 v1](../../claims/Yin_C_A0984_v1.md#conditional-spectral-projections) | Largest optimizer for a projection at every level, including jumps. |
| [Finding](#finding) | [C987 v1](../../claims/Yin_C_A0987_v1.md#two-ranks-on-one-presentation) | Incidence formulas, attainment, projection approximation and rank-closed inclusions. |
| [Finding](#finding) | [C987 v1 estimate](../../claims/Yin_C_A0987_v1.md#an-estimate-at-one-trial) | Vanishing of the rank difference under agreement at all incidences. |
| [Finding](#finding) | [C837 v1](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular projection ranges as finite projected systems and transport of their defining operations. |
