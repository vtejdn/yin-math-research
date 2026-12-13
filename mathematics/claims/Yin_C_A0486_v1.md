---
author: Yin
---
# A positive density of large intersections in any expanding model of the Nielsen quotient

The main agent derived this estimate for Yin on 13 December 2026 UTC for [A0007](../tasks/Yin_T_A0007_v1.md#contract).
The [diagonal obstruction in C484](Yin_C_A0484_v1.md#consequences-for-two-commuting-actions) allows large diagonal components.
Here a smoothed size threshold tests that alternative using the average over the coordinates of [C483](Yin_C_A0483_v1.md#conclusions).

## Statement

Take \(H_m\), the coordinate groups isomorphic to \(K\), and \(\lambda_m=0.278(m-2)/3\) from [C483](Yin_C_A0483_v1.md#decision-reviewed-nielsen-quotient), with \(m\ge46\).
Suppose \(H_m\) is sofic and use any connected expanding sofic approximation on \(V_n\) as in part 4 there.
For each of the \(2m\) coordinate labels \(c\in\{L_i,R_i:1\le i\le m\}\), let \(C_c(v)\) be the component at a uniform vertex \(v\) of an edited expander decomposition for that coordinate, with the conventions of C483.
We suppress \(n\) on the component labels.
Use the same finite symmetric generating set of \(K\) on every copy.

Let \(\mathcal E_m\) be the \(4m(m-1)\) ordered pairs \((a,b)\) of labels at distinct indices.
For every fixed integer \(J\ge1\) set
\[
  Z_n(v)=\frac{1}{|\mathcal E_m|}\sum_{(a,b)\in\mathcal E_m}
               \mathbf1_{\{|C_a(v)\cap C_b(v)|>J\}},
  \qquad
  v_m=\frac{9(m-1)}{2m(\lambda_m-4)} .
\]
Then
\[
 \begin{split}
 \liminf_n\mathbb E Z_n &\ \ge\
                 \frac14-\frac1{4(m-1)}-\frac m{m-1}v_m,\\
 \limsup_n\operatorname{Var} Z_n &\ \le\
                 \frac{32(m-1)}{m(\lambda_m-4)} .                  \tag{1}
 \end{split}
\]
In particular, if the full quotient \(H\) of C483 is sofic, then for every fixed \(J\) and \(\delta>0\), for each \(m\) using an arbitrary such sequence,
\[
              \lim_{m\to\infty}\liminf_{n\to\infty}
                   \Pr\{Z_n\ge1/4-\delta\}=1 .                    \tag{2}
\]
The lower bound concerns intersection cardinalities.
It asserts neither positive relative size inside the coordinate components nor that the sizes diverge for almost every pair.

## Argument

### Comparing three components

Fix an ordered pair and write \(A=C_a(v), B=C_b(v)\).
Use the coordinate diagonal \(g\mapsto a(g)b(g)\), conjugate to a coordinate by [C483, (4)](Yin_C_A0483_v1.md#conjugation-and-finite-actions).
It has a sofic approximation on the same vertices, with generator permutations given by the products, and an expander decomposition by [AT26, Theorem 2.5](../literature/pdf/AT26.pdf#page=4).
Let \(D\) denote its component at \(v\).
Set \(a_0=|A|, b_0=|B|, d_0=|D|, k_0=|A\cap B|\).
By [C484, (1)](Yin_C_A0484_v1.md#consequences-for-two-commuting-actions), for every fixed \(L\ge1\),
\[
             \Pr\{k_0\le J,\ d_0\le L\min(a_0,b_0)\}\to0 .          \tag{3}
\]
The hypothesis of C484 holds by its [finite-kernel argument](Yin_C_A0484_v1.md#scope-for-the-determinant-question).
The combined group is a quotient of \(K\times K\) and is Kazhdan, so it admits the required expander decomposition.

We also have
\[
             \Pr\{k_0\le J,\ d_0<\max(a_0,b_0)/(16J)\}\to0 .        \tag{4}
\]
First suppose the combined graph is expanding.
The [product estimates (8) in C484](Yin_C_A0484_v1.md#intersections-in-a-common-expanding-model) hold outside a set of probability tending to zero.
Their proof uses the pairwise laws of the component labels and is independent of the additional event tested in (3).
At a point where they hold, with \(v_0\) the size of the combined graph,
\[
       a_0 b_0/v_0\le 2k_0,\qquad
       1\le |A\cap D|\le 2a_0 d_0/v_0,\qquad
       1\le |B\cap D|\le 2b_0 d_0/v_0.
\]
Thus \(d_0\ge\max(a_0,b_0)/(4k_0)\).

In general suppose the bad event in (4) has probability bounded below on a subsequence.
Use the [selection of a combined component in C484](Yin_C_A0484_v1.md#passing-to-an-expanding-combined-component), retaining a positive fraction of that event.
We recall the needed details.
The edits on the combined graph and on the three systems have vanishing total fraction.
Each original edited component has a largest part in a single combined component, and the sum of the sizes of all discarded parts is \(o(|V_n|)\), by expansion and the bound on crossing edges.
On the selected combined components apply the three expander decompositions again.
Both old and new partitions match up to a total of \(o(1)\) of the points there, by coloring each expanding cell by the other partition and using the largest-color estimate in both directions.
Selection is with the size weights, so the discarded proportions, the errors on increasing lists of words and the generator edits within the selected components tend to zero.
For an old intersection of size at most \(J\), a new point in its matching intersection is an exception to at least one of the matched partitions.
There are at most \(J\) old points per affected pair of labels.
Discarding these and the unmatched points costs \(o(1)\).
The new intersection therefore still has size at most \(J\), and each of the three new sizes is within a factor two of the old one on all but a vanishing fraction.
The strict inequality in (4) now gives a strict violation of the bound with \(4J\) on the selected expanding graphs, a contradiction.

### A threshold without a bound on the range of sizes

For a fixed \(T>0\) let \(f_n:\mathbb R\to[0,1]\) equal one up to \(u_n\), decrease linearly to zero at \(u_n+T\), and be zero afterwards.
Choose \(u_n\) so that
\[
       X_c=f_n(\log |C_c(v)|),\qquad
       F_n=\frac1{2m}\sum_c X_c,\qquad \mathbb E F_n=1/2 .
\]
The choice exists by continuity in the threshold.
At fixed \(T\) the Lipschitz bound is independent of \(n\).
For \(X_D=f_n(\log d_0)\) we have
\[
                          \mathbb E X_D=\mathbb E X_a+o(1).          \tag{5}
\]
Indeed the conjugating word carries the generator edges of the \(a\)-system to the diagonal generator edges up to a vanishing fraction, including the edits.
The two expander decompositions match after this permutation, by the two-way largest-color argument of [C483, (6)](Yin_C_A0483_v1.md#component-estimates-under-soficity).
The logarithms of component sizes then differ by \(o(1)\) in probability.
This proves (5) for the bounded functions even though their thresholds may drift.

On \(k_0\le J\), outside events of vanishing probability, we claim
\[
                  X_D\le X_a X_b+\frac{\log(16J)}{T}.              \tag{6}
\]
If one of \(X_a,X_b\) equals one, (4) and the Lipschitz bound give \(X_D\le\min(X_a,X_b)+\log(16J)/T\), which suffices.
If both are strictly less than one, both log sizes exceed \(u_n\).
By (3) with \(L=e^T\), the log diagonal size then exceeds \(u_n+T\) except on a negligible set, so that \(X_D=0\).
The order of choices matters, since the argument fixes \(T\) before \(n\to\infty\).

Take expectations in (6), charging one for \(k_0>J\), and average over \(\mathcal E_m\).
The mean of the left sides is \(1/2+o(1)\) by (5).
Pointwise,
\[
            \frac{1}{4m(m-1)}
              \sum_{(a,b)\in\mathcal E_m} X_a X_b
                  \le\frac{m}{m-1} F_n^2
\]
by adding the missing nonnegative products.
By [C483, (3)](Yin_C_A0483_v1.md#conclusions), \(\limsup\mathbb E F_n^2\le 1/4+v_m\).
It follows that \(\liminf\mathbb E Z_n\ge1/2-\frac{m}{m-1}(1/4+v_m)-\log(16J)/T\).
Now let \(T\to\infty\), proving the first assertion in (1).

### Concentration of the fraction of pairs

If a fixed element of the ambient group commutes with both coordinate groups of a pair, its representing permutation preserves the event \(k_0>J\) up to a vanishing proportion.
In fact the permutation matches their two partitions separately up to \(o(|V_n|)\) exceptions, by the same expansion argument as in (5).
The same is true for a generator within one coordinate group that commutes with the other, since it preserves its own cell up to the edits.
For the matched pairs of labels inspect the original and transported intersections.
Membership in the size test can change only if one of two matched counts is at most \(J\) and the other is larger.
The smaller side contributes at most \(J\) points per such pair, and every changed count consumes at least one unmatched point on one side of the permutation.
Equivalently the sum of absolute differences of paired counts is at most twice the total exceptions, treating unmatched cells as empty on the opposite side.
This gives a vanishing fraction for the test with \(J\) fixed.

In particular \(Z_n\) is asymptotically invariant in normalized \(L^2\) under \(B\) of C483.
A Nielsen move with source \(i\) and target \(j\) commutes with every label outside those two indices.
The fraction of ordered pairs touching \(i\) or \(j\) is \(1-(m-2)(m-3)/(m(m-1))\le4/m\).
Thus the \(L^2\) displacement of \(Z_n\) under any one move is at most \(4/m+o(1)\).

As in the [variance argument of C483](Yin_C_A0483_v1.md#component-estimates-under-soficity), take a subsequence realizing the upper limit of the variances.
The centered bounded functions and their word translates give by limiting Gram matrices a unitary representation with a \(B\)-fixed vector of squared norm \(\limsup\operatorname{Var} Z_n\).
Expansion of the ambient graphs excludes invariant vectors on this cyclic space by the Poincaré inequality there.
The compressed gap \(\lambda_m-4\) and the energy formula for the symmetric Nielsen family give
\[
           (\lambda_m-4)\limsup_n\operatorname{Var} Z_n
             \le\tfrac12\,4m(m-1)(4/m)^2 .
\]
This proves the second bound of (1).
The error terms in the first bound of (1) tend to zero with \(m\), as does the variance bound.
Chebyshev's inequality gives (2).

## Current assessment

[Selected decision](#decision-reviewed-intersection-density)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T19:55 |
| status | open |
| reason | The use of the intersection estimate with moving thresholds and the two successive limits awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Lower density of large intersections and concentration with the two specified orders of limits. |
| argument | [Argument](#argument) | Three size estimates, moving Lipschitz cutoffs and the displacement of the proportion of pairs. |
| dependency | [C483](Yin_C_A0483_v1.md#decision-reviewed-nielsen-quotient) | Nielsen conjugations, normalized Laplacian, variance argument and the fixed coordinate group. |
| dependency | [C484](Yin_C_A0484_v1.md#statement) | Conditional bound (1), the three inequalities in (8) and the passage to a combined expander. |
| dependency | [AT26](../literature/pdf/AT26.pdf#page=4) | Theorem 2.5 on the labeled expander decompositions. |

### Decision reviewed-intersection-density

| Field | Value |
| --- | --- |
| date | 2026-12-13T20:20 |
| status | proved |
| reason | The moving threshold and the two variance bounds give the stated density in the successive limits. The conclusion concerns cardinality alone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Lower density of large intersections and concentration with the two specified orders of limits. |
| argument | [Argument](#argument) | Three size estimates, moving Lipschitz cutoffs and the displacement of the proportion of pairs. |
| dependency | [C483](Yin_C_A0483_v1.md#decision-reviewed-nielsen-quotient) | Nielsen conjugations, normalized Laplacian, variance argument and the fixed coordinate group. |
| dependency | [C484](Yin_C_A0484_v1.md#statement) | Conditional bound (1), the three inequalities in (8) and the passage to a combined expander. |
| dependency | [AT26](../literature/pdf/AT26.pdf#page=4) | Theorem 2.5 on the labeled expander decompositions. |
| review | [Independent finding R428](../audits/reviews/Yin_R_A0428_v1.md#finding) | Both inequalities, the Chebyshev consequence and the transfer of the three product estimates from C484. |
