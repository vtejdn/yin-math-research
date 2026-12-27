---
author: Yin
---

# Exact ranks on growing balls, arbitrary additional elements and their powers

In the original matching model every sampled rank in the bounded comparisons can be taken **equal** to its free comparison.
We can use a whole ball of radius proportional to the girth parameter and allow arbitrary additional elements and unbounded exponents.
All complex coefficients can vary.
In particular the test includes the ranks of expressions involving relative inverses and the existence of solutions to bounded systems of matrix equations with group and scalar variables.

I obtained the proof for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract), [A0003](../tasks/Yin_T_A0003_v3.md#contract) and [A0006](../tasks/Yin_T_A0006_v2.md#contract), along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions), [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) and [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
There is an important correction to the scope of the earlier discussion.
The sampled groups themselves are torsion-free hyperbolic on the relevant events.
The previously proved [C1165 (1)](Yin_C_A1165_v1.md#statement) therefore already gives integrality without any complexity restriction there.
It is the comparison with the **specified free evaluations** that uses the lifting and convergence arguments.

## Statement

Take the events of [C2128](Yin_C_A2128_v1.md#statement) of probability tending to one for the original matching law, retaining torsion-freeness and ordinary hyperbolicity as in [C2114](Yin_C_A2114_v1.md#inputs-and-scale).
Use the quotient \(\pi:F\to G\), signed letters from the original basis and \(L=\lfloor c_0\log n\rfloor\).
Use the regular trace summed on matrix diagonals.
Let \(D_H\) be the actual division closure of \(\mathbb CH\) in the affiliated algebra for \(H=G,F\).

### No bound on size for integrality

Throughout these events the rank of **every** finite complex group-ring matrix on \(G\) is an integer.
The ring \(D_G\) is a division ring, every finite matrix over it has its relative inverse there, and complete deletion in A0003 holds on the whole group.
This part requires no lift of individual inputs and no bound on matrix sizes, words or coefficient counts.

### Exact equality to a fixed free test

Fix \(d,k\ge0\), and a finite list of expression forms on group elements, with complex scalar slots, using fixed matrix shapes, arithmetic, blocks, adjoints and relative inverses in the affiliated algebra.
One may also include ordinary inverses requiring two-sided invertibility.
Each form has a fixed number of input slots.
The following holds for some \(\theta>0\) throughout these events for all sufficiently large \(n\).

Given **any** \(g\in G^d\), consider choosing a single lift \(u\in F^d\).
In each input slot use any result of at most \(k\) operations from \(g\) and all words of length at most \(\theta L\) in the original basis projected to \(G\).
Allow multiplication, inversion and arbitrary integer powers as in [C2133](Yin_C_A2133_v1.md#simultaneous-products).
In \(F\) perform the same calculations on \(u\) and the original words themselves.
The lift can be chosen so that for all such choices and all complex coefficient slots simultaneously,
\[
   \begin{split}
      &\text{each form is defined in one evaluation exactly when it is
           defined in the other},\\
      &\operatorname{rk}_G A=\operatorname{rk}_F\widetilde A
                    \qquad\text{whenever defined}.                 \tag{1}
   \end{split}
\]
Here \(\widetilde A\) denotes the evaluation on the indicated free inputs.
The statement allows the entries of \(g\) to generate \(G\).
The positive constant \(\theta\) can depend on the bounds and forms.
If no extra elements are used the comparison uses **only** the given free words.

One can also take any fixed systems of ordinary equations with the prescribed data of [C2129](Yin_C_A2129_v1.md#statement) and impose (1) on the same lifts as the systems, with inputs as in [C2130](Yin_C_A2130_v1.md#a-simultaneous-lift-for-every-exponent).
In this assertion the additional prescribed short inputs have length \(o(L)\).
All assertions on ranks also apply to equality, inequality and boolean combinations of rank comparisons on the fixed forms.
Thus for each fixed existential sentence in group and scalar variables, testing definedness and ranks of these forms with fixed original words and scalar constants, its truth is eventually the same on the two groups.
Inverses of singular matrices can always be treated as relative inverses if that is the specified operation.
No variables range freely over the full affiliated algebra or the entire division closure here.

### What remains for the logarithm

The uniform slope comparison of [C2126](Yin_C_A2126_v1.md#statement) on the prescribed lifts in C2130 retains its stated scope.
When its absolute slope error is \(\epsilon_n\), the difference of the derivatives of the corrected logarithms in C2126 (4) is at most \(\epsilon_n\) at every scale for the word matrices there.
There is no rank correction error.
This still does not control the integral of the difference over an infinite range of log scales.
We make no general assertion of equality of singular laws or determinant class on the whole sampled group.

## Argument

### Integrality on each sample

A finite symmetric generating set gives a connected Cayley graph of bounded valence.
Use edges of left multiplication, on whose vertices right translation acts freely.
For each sampled group in the statement this graph is hyperbolic, by inversion from the other Cayley convention if needed.
Use [C1165, part 1](Yin_C_A1165_v1.md#statement) with the ordinary multiplier, finite support and rank bound the number of columns.
The least common multiple of the orders of finite subgroups is one by torsion-freeness.
The hyperbolicity constant can grow with the sample size, since integrality in that result is applied at **one sample at a time**.
Thus every rank is integral.

The [division-ring criterion](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) gives the assertion on \(D_G\).
It is closed under adjoints by construction.
Ordinary elimination over this division ring expresses the rank of any rectangular matrix as a sum of unit ranks.
The operations used are invertible on affiliated columns, so this is also the regular rank.
To see the relative inverse assertion, take a basis matrix \(V\) of the kernel columns by elimination.
The same elimination after extending to the affiliated algebra identifies the kernel with the image of \(V\).
For a nonempty basis its orthogonal projection is \(V(V^*V)^{-1}V^*\), with invertible Gram matrix by full column rank.
Use the zero projection for an empty basis.
The relative inverse of the original matrix \(A\) is
\((A^*A+\pi_{\ker A})^{-1}A^*\), where the inverted matrix is injective on affiliated columns and hence invertible by elimination.
Finally [C131 v1](Yin_C_A0131_v1.md#which-rationality-is-detected) gives complete deletion since the division closure is regular.
The same matrix conclusions hold upstairs by [C833](Yin_C_A0833_v1.md#free-ranks-and-substitutions).

### Uniform rank equality

Include in the finite list the arguments at every ordinary inverse node, evaluating the whole list first with ordinary inverses replaced by relative inverses.
Take a tuple of inputs of the appropriate length for any one form.
By [C2126 (1)](Yin_C_A2126_v1.md#a-common-lift-and-a-finite-test) there is a lift giving rank differences strictly below one on all these forms and all scalar coefficients for all sufficiently late sizes, uniformly over the input tuple.
Both sides are integers by the preceding argument.
Thus there is equality.
By the fixed radius assertion there, there is a fixed \(R\) such that **any** free tuple with the same group word identities and nonidentities through length \(R\) gives exactly those free ranks.
Take the maximum of these radii for the finite list and all the needed tuple lengths.

Now use [C2133](Yin_C_A2133_v1.md#simultaneous-products) with a product bound at least \(\max(3,R)\).
It gives one \(\theta>0\) and for each \(g\) one \(u\) simultaneously respecting all these identity tests, even with separate choices of short input words and arbitrary powers at every slot.
It follows that the evaluation on the resulting free inputs gives the integer ranks just proved.
An ordinary square inverse is defined in either group exactly at full rank.
By induction from the innermost nodes, definedness therefore agrees and the values at defined inverse nodes are the relative inverses already used.
This proves (1).

For the version with a fixed system in C2129 use [the simultaneous lift of C2130](Yin_C_A2130_v1.md#a-simultaneous-lift-for-every-exponent).
Its matrix estimates themselves give rank differences strictly below one, hence zero.
Here the prescribed system can be retained since that construction provides the needed lifts of its solutions.

A matrix equality can be tested by zero rank of the difference by faithfulness.
All fixed boolean tests of ranks and definedness therefore transfer on the given data.
For an existential sentence a witnessing tuple downstairs lifts as above with its scalar entries unchanged.
In the other direction any fixed witnessing group entries in \(F\) have fixed lengths and therefore lie in the short ball eventually.
The comparison with no extra elements preserves that witness after projection.
This proves the assertion on sentences.
For the logarithmic assertion use the [derivative formula after (9) in C2126](Yin_C_A2126_v1.md#consequences-at-individual-sites), where the difference of the two rank terms now vanishes.

### Scope correction for the matching groups

The [statements on pairs](Yin_C_A2114_v1.md#statement) and the [short section argument](Yin_C_A2118_v1.md#short-generators-and-quasiconvexity) described general integrality in the same samples as open.
I had overlooked C1165 in making that assessment.
The statements on freeness, sections, and the operators supported on those subgroups are unaffected.
The earlier discussion of possible positive losses in [C2126](Yin_C_A2126_v1.md#consequences-at-individual-sites) describes what its numerical inequalities alone permit.
The integer input now rules out those losses at the specified bounds.
In particular the conditional observations there about growing complexity of an opposite do not provide a possible noninteger example in this model.

The comparison here still has content beyond integer ranks.
For example, whichever tuple is chosen after sampling, every fixed finite list of tests in (1) on its calculated entries agrees with one free evaluation, including all complex coefficients.
The separate regularity of two division closures would give no such simultaneous comparison by itself.
The signed arithmetic in positive characteristic and the unrestricted torsion-free questions are outside this correction.

## Current assessment

[Selected decision](#decision-reviewed-exact-marked-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:57 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Whole-group integrality and deletion, (1) at positive radius ratio, the fixed-system alternative, the logical comparison, and the remaining slope bound. |
| argument | [Argument](#argument) | Application to the ordinary Cayley graphs, division-ring calculations, the fixed-radius and simultaneous lift arguments, truth transfer and the correction of scope. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Part 1 for the ordinary multiplier on each individual torsion-free hyperbolic Cayley graph. |
| dependency | [C2114](Yin_C_A2114_v1.md#decision-reviewed-free-pairs) | Ordinary word hyperbolicity and torsion-freeness on the common events. |
| dependency | [C2128](Yin_C_A2128_v1.md#decision-reviewed-centralizer-extensions) | Choice of simultaneous events for the prescribed coefficients. |
| dependency | [L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Division-ring criterion for complex ranks on torsion-free groups. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Complete deletion from regularity of the actual division closure on finitely generated groups. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Integer ranks and the free division closure upstairs. |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | Uniform rank approximation for relative inverse templates, the finite radius for free comparison and the log derivative. |
| dependency | [C2133](Yin_C_A2133_v1.md#decision-reviewed-calculated-supports) | Simultaneous product preservation on the full specified ball and arbitrary additional elements. |
| dependency | [C2129](Yin_C_A2129_v1.md#decision-reviewed-prescribed-coefficients) | Scope of liftable systems with prescribed coefficients. |
| dependency | [C2130](Yin_C_A2130_v1.md#decision-reviewed-uniform-subsystems) | The same lifts for every choice of exponents together with one fixed system, and the slope comparison. |
| support | [C2118](Yin_C_A2118_v1.md#short-generators-and-quasiconvexity) | Place where integrality for all supports was described as open. Its subgroup proof is unchanged. |

### Decision reviewed-exact-marked-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:03 |
| status | proved |
| reason | I accept the exact rank and definedness comparisons, group-wide integrality and deletion, and the correction of scope for the earlier matching results. The historical link to C2118 now points to the closing remark identified in R2106. The logarithmic tail remains open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Whole-group integrality and deletion, (1) at positive radius ratio, the fixed-system alternative, the logical comparison, and the remaining slope bound. |
| argument | [Argument](#argument) | Application to the ordinary Cayley graphs, division-ring calculations, the fixed-radius and simultaneous lift arguments, truth transfer and the correction of scope. |
| dependency | [C1165](Yin_C_A1165_v1.md#decision-reviewed-graph-ranks) | Part 1 for the ordinary multiplier on each individual torsion-free hyperbolic Cayley graph. |
| dependency | [C2114](Yin_C_A2114_v1.md#decision-reviewed-free-pairs) | Ordinary word hyperbolicity and torsion-freeness on the common events. |
| dependency | [C2128](Yin_C_A2128_v1.md#decision-reviewed-centralizer-extensions) | Choice of simultaneous events for the prescribed coefficients. |
| dependency | [L1](../ledger/Yin_L_A0001_v1.md#formulation-and-algebraic-interface) | Division-ring criterion for complex ranks on torsion-free groups. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Complete deletion from regularity of the actual division closure on finitely generated groups. |
| dependency | [C833](Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Integer ranks and the free division closure upstairs. |
| dependency | [C2126](Yin_C_A2126_v1.md#decision-reviewed-uniform-markings) | Uniform rank approximation for relative inverse templates, the finite radius for free comparison and the log derivative. |
| dependency | [C2133](Yin_C_A2133_v1.md#decision-reviewed-calculated-supports) | Simultaneous product preservation on the full specified ball and arbitrary additional elements. |
| dependency | [C2129](Yin_C_A2129_v1.md#decision-reviewed-prescribed-coefficients) | Scope of liftable systems with prescribed coefficients. |
| dependency | [C2130](Yin_C_A2130_v1.md#decision-reviewed-uniform-subsystems) | The same lifts for every choice of exponents together with one fixed system, and the slope comparison. |
| support | [C2118](Yin_C_A2118_v1.md#short-generators-and-quasiconvexity) | Place where integrality for all supports was described as open. Its subgroup proof is unchanged. |
| review | [R2106](../audits/reviews/Yin_R_A2106_v1.md#finding) | Independent review at the original mathematical scope, including the sampled group hypotheses of C1165, the two lift constructions, logical comparisons and one historical locator correction. |
