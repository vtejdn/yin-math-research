---
author: Yin
---

# The first growth interval and scalar trinomials

For connected two-letter graphs the first interval above the growth of a directed cycle contains the determinant tests for \(1-u-v\) over torsion-free groups, up to a known kernel correction.
The first part of that interval has a nonnegative logarithmic determinant by the heights of the two generators.
At a distance of order the reciprocal of the size from the endpoint two, the full trinomial question is already present.

I derived the interval description for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
It combines the [branch estimate of C1725](Yin_C_A1725_v1.md#statement) with the [ordered scalar estimate of C1425](Yin_C_A1425_v1.md#keeping-terms-over-a-subgroup).

## Statement

Let \(\Gamma=\langle a,b\rangle\) be torsion-free with a homomorphism to \(\mathbb Z\) taking \(a,b\) to \(-3,2\).
Use \(T=I_N-Pa-Qb\) for zero-one partial permutation matrices with strongly connected directed graph of \(P+Q\) and at least one edge.
Write \(\beta\) for the upper exponential rate of the counts of nonzero products as words on \(P,Q\), \(\nu\) for kernel dimension and \(\mathcal P\) for the omitted-zero logarithmic determinant, with summed trace.

If \(\beta^N<3\) the graph is a cycle or has one vertex with two outgoing edges.
In the latter case for the two first-return products \(u,v\) from this vertex,
\[
           \nu(T)=\nu(1-u-v),\quad
           \mathcal P(T)=\mathcal P(1-u-v)+\nu(T)\log N.             \tag{1}
\]
If also \(\beta^{N-1}<2\), then \(\mathcal P(T)\ge0\), with injectivity in the one-branch case.
This includes all \(\beta^N\le2\).

Conversely, for all \(u,v\) in any torsion-free group the scalar test \(1-u-v\) can be realized by (1), with the two elements embedded in the testing group from their generated subgroup.
One may impose \(P^2=Q^3=0\) and \((ab)^3(ab^2)^3=e\).
The graphs can be fixed independently of \(u,v\) along an unbounded arithmetic progression of sizes with
\[
                        2<\beta^N\le 2+C/N                         \tag{2}
\]
for a fixed finite \(C\).
Consequently for any fixed \(2<H<3\), individual finiteness of \(\mathcal P\) for the scalar trinomials is equivalent to individual finiteness on the indicated tests with \(\beta^N\le H\).
The same equivalence holds for one uniform finite lower bound and also for injectivity of the trinomials versus injectivity of the one-branch tests.
The optional restrictions in the converse may be retained in these comparisons.

## Argument

### Return lengths

The graph alternatives, (1) and the nonnegative cycle case follow from [C1725](Yin_C_A1725_v1.md#statement).
Suppose there is one branch.
Follow the two labeled departures until their first common vertex, counting the return to the branch as a possible meeting.
There are two arms of positive lengths \(d_1,d_2\) followed by a common part of length \(c\ge0\).
Indeed the paths have no repeated interior vertex before the return by determinism and strong connectivity.
Once they meet they follow the same route.
Their union covers every vertex, so \(N=d_1+d_2+c-1\).
The first-return lengths are \(l_i=d_i+c\).
For the positive eigenvector used in [C1725](Yin_C_A1725_v1.md#bounding-the-number-of-branches), every deterministic step multiplies the weight by \(\beta\).
The sum of the two successor weights is \(\beta\) times the branch weight.
Consequently
\[
         1=\beta^{-l_1}+\beta^{-l_2},\qquad
             \beta^N=\beta^{d_1-1}+\beta^{d_2-1}.                   \tag{3}
\]
Since \(\beta>1\), if \(\beta^{N-1}<2\) then \(d_1+d_2<4\) by the arithmetic-geometric mean inequality.
If both arms have length one, the parallel departures use different letters and give distinct heights to the two products.
Otherwise the lengths differ by one and the heights are again distinct since both letters have height \(2\) modulo five.

Thus among \(1,u,v\) at least one height extreme is attained by a single term.
Using the height kernel and the appropriate orientation of its ordered cyclic quotient, [C1425](Yin_C_A1425_v1.md#keeping-terms-over-a-subgroup) gives injectivity and full logarithm at least zero, since the single coefficient is a signed unitary after translation.
Equation (1) proves the asserted bound.

### A long common return

Use [C1719](Yin_C_A1719_v1.md#statement) for the group marked by \(u,v\), with generators \(g,h\) of inverse cubes and heights \(-1,1\).
Set \(a=gh^{-1}g,\ b=g^{-1}h\) as in C1723.
Take a graph on two vertices with two edges labeled \(u,v\) from the first to the second, and one identity edge from the second to the first.
Apply just the [path substitution in C1723](Yin_C_A1723_v1.md#long-paths-and-the-two-partial-permutations).
Use distinct prescribed initial and final symbols on the two forward edges, fixed positive representatives and a fixed padding length there, with at least one padding block.
Increase the number of padding blocks only on the common return.
The original words for \(u,v\) in \(g,h\) are independent of their marked group.
The graph has one fork at the new departure from the first vertex and one merge at arrival to the second.
The return products from the fork are the original embedded \(u,v\) conjugated by the common first letter \(b\), since that step is moved from the start to the end of each closed walk.
Conjugating the embedding accordingly gives the claimed realization.
The substitution proves the separate row and column restrictions and the two nilpotence assertions.

Adding one padding block on the common path adds fifteen vertices.
The arm lengths \(d_1,d_2>1\) are fixed.
Writing \(D=\max(d_1,d_2)\), (3) gives \(2<\beta^N\le 2\beta^{D-1}\), hence
\[
                        \log\beta\le\frac{\log 2}{N-D+1}.
\]
This gives (2) along the progression, discarding finitely many initial sizes if needed.

For a prescribed \(H>2\) take just one sufficiently large size on this progression for all ordered pairs \(u,v\).
Right cosets preserve the regular spectral measure under restriction and embedding.
The correction in (1) is between zero and \(\log N\), a common finite constant at this chosen size.
This proves the reverse implications, and the forward ones follow from (1) and the nonnegative cycle case.

## Current assessment

[Selected decision](#decision-reviewed-trinomial-interval)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:24 |
| status | open |
| reason | The interval, uniform realization and reverse implications await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive initial interval and equivalence to the trinomial determinant and injectivity tests just above two. |
| argument | [Argument](#argument) | First returns, height extremes and uniform padding of the common return. |
| dependency | [C1725](Yin_C_A1725_v1.md#decision-reviewed-branch-cost) | Branch bound and exact one-branch correction. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Scalar logarithmic bound for a single extreme in an ordered quotient. |
| dependency | [C1719](Yin_C_A1719_v1.md#decision-reviewed-inverse-cubes) | Uniform embedding of both marked elements. |
| dependency | [C1723](Yin_C_A1723_v1.md#decision-reviewed-sparse-rate) | Long path substitution for two partial permutations of square and cube zero. |

### Decision reviewed-trinomial-interval

| Field | Value |
| --- | --- |
| date | 2026-12-24T17:27 |
| status | proved |
| reason | The short arms force different heights in the positive interval. A uniformly chosen pair of long arms and a varying common return realize the general scalar test just above two. R1687 verifies the bound, the construction and both directions of the equivalences. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive initial interval and equivalence to the trinomial determinant and injectivity tests just above two. |
| argument | [Argument](#argument) | First returns, height extremes and uniform padding of the common return. |
| dependency | [C1725](Yin_C_A1725_v1.md#decision-reviewed-branch-cost) | Branch bound and exact one-branch correction. |
| dependency | [C1425](Yin_C_A1425_v1.md#decision-reviewed-ordered-cosets) | Scalar logarithmic bound for a single extreme in an ordered quotient. |
| dependency | [C1719](Yin_C_A1719_v1.md#decision-reviewed-inverse-cubes) | Uniform embedding of both marked elements. |
| dependency | [C1723](Yin_C_A1723_v1.md#decision-reviewed-sparse-rate) | Long path substitution for two partial permutations of square and cube zero. |
| review | [R1687](../audits/reviews/Yin_R_A1687_v1.md#finding) | Independent inspection of the full interval description, realization and prerequisite interfaces. |
