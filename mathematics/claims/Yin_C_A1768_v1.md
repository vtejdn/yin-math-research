---
author: Yin
---

# Two branch vertices determine the scale of the norm excess for positive labels

When the scalar coefficients are positive, paths from a branching vertex can be followed without cancellations, even if they return many times to the same point.
At two branch vertices separated by \(\ell\) edges this gives a lower bound of order \(2^{-\ell/2}\) for the excess above \(3/\sqrt2\).
A matching upper estimate uses only the shortest such length.
For the full norm an average length also gives a sharp lower estimate.

I obtained the estimates on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
For the limiting number at uniform subdivision see [Kumar, Mohar, Pragada and Zhan, Theorem 3](../literature/pdf/KMPZ25--arxiv-v1.pdf#page=2).
I use the [path weights of C1763](Yin_C_A1763_v1.md#norm) with variable length.

## Statement

Let \(B\) be a finite rectangular matrix over \(\mathbb ZG\) for any discrete group \(G\), with nonnegative scalar coefficients.
Use the finite bipartite graph of row and column types with one edge for each occurrence of a group element, repeating by its coefficient.
Use the regular norm and the full group \(C^*\)-norm.
Write
\[
                          s=1/\sqrt2,\qquad \lambda=3s.
\]
Let \(F\) be any nonempty subgraph of minimum degree at least two.

* A vertex of degree at least four in \(F\) implies \(\|B\|\ge4/\sqrt3\).
* Suppose \(F\) has degrees two and three with \(b>0\) vertices of degree three.
  Discard any cycle components of \(F\) when counting the chains.
  A chain joins degree-three vertices, possibly the same one, through degree-two vertices and has length its number of edges.
  Write \(l\) for the shortest chain length and \(L\) for the arithmetic mean.
  Then
  \[
                   \|B\|\ge\lambda+\tfrac1{20}s^l.                 \tag{1}
  \]
  When \(F\) is the entire graph, even with separate cycle components,
  \[
                 \|B\|\le\|B\|_{\rm full}
                          \le\lambda+3s^{l+1}.                     \tag{2}
  \]
  The upper bound applies also with arbitrary signs on the occurrences.
* For \(0<u<1\), put
  \[
            f_x(u)=\frac{u+u^{x-1}}{1+u^x}
                  =u+(u^{-1}-u)\frac{u^x}{1+u^x}.
  \]
  Choose \(0<u<s\) satisfying \(u+u^{-1}=3 f_L(u)\).
  Then
  \[
                          \|B\|_{\rm full}\ge u+u^{-1}.             \tag{3}
  \]
  Equality is attained when \(F\) is the whole graph and all chains have the same length.
  Unequal chain lengths give strict inequality.

There are exactly \(3b/2\) chains.
If \(d\) is the total number of row and column types of \(B\), then
\[
                 l\le L\le 2d/(3b)+1/3,\qquad
                 \|B\|-\lambda\ge 2^{-d/(3b)}/24.                   \tag{4}
\]

## Argument

### Passing a tree test to the regular representation

Use the Hermitian dilation with off-diagonal blocks \(B,B^*\).
It acts by the ordinary adjacency operator on types times \(G\), with an edge labeled \(g\) joining the column coordinate \(h\) to the row coordinate \(gh\).
Parallel edges contribute separately.
Deleting types or occurrences decreases the quadratic form on nonnegative vectors.

A tree mapped into \(F\) by sending vertices to vertices and edges to edges, injectively on incident edges at each vertex, lifts to this graph by choosing the group coordinate at a single root and following the labels.
For a nonnegative vector \(v\) on the tree with finite support assign to each image vertex the square root of the sum of \(v^2\) over its preimages.
The norm is unchanged.
Over each image edge the pairs of preimages linked by tree edges form a matching by local injectivity.
Cauchy–Schwarz bounds the sum of corresponding products by the product of the two assigned values.
Summing gives at least the tree quadratic form on the image.
The same comparison holds by truncation for square summable tests on the bounded-degree trees used here.

At a vertex of degree at least four one can follow four incident edges by infinite walks without immediate reversal, since every degree is at least two.
They give such a map from four infinite rays joined at their origin.
The central value one and values \(3^{-i/2}\) at positive depth \(i\) give a square summable eigenvector with eigenvalue \(4/\sqrt3\).

### Two interacting branches

Use a shortest chain of length \(l\) with two extra infinite rays at each end.
Map the connecting segment along the chain and the rays along the other two incidences and then without immediate reversal.
This is locally injective even when the chain begins and ends at the same vertex, since the two ends of the segment in the test tree are distinct.

Put value \(s^j\) at depth \(j\ge1\) on each ray, and on the connecting segment put
\[
             v_i=\frac{s^i+s^{l-i}}{1+s^l}\qquad(0\le i\le l).
\]
These values are one at the ends.
The adjacency image equals \(\lambda\) times the vector except at the ends, where the additional value is
\[
                   2s+f_l(s)-3s=\frac{s^{l+1}}{1+s^l}.
\]
The four rays outside the segment contribute four to the squared norm.
The segment contributes at most \(4\sum_{i\ge0}s^{2i}=8\) by squaring the sum.
The excess in the Rayleigh quotient is at least \(s^{l+1}/12>s^l/20\).
This proves (1).

Every branch supplies three incidences and every chain uses two.
If \(d_0\) counts vertices outside the cycle components in \(F\), the total chain length is \(d_0+b/2\) by counting edges.
This gives (4) using \(2^{-1/6}/20>1/24\).

### The full norm and the average length

The full norm for nonnegative labels equals the norm of the graph on the types.
Indeed the trivial representation attains this value, and in any unitary representation the quadratic form on the Hermitian dilation is bounded in modulus by the scalar form on the vector of component norms.
This upper comparison also permits signs.

Use the same segment formula with \(s\) on each chain of its own length and put weight one on cycle components.
At a branch each incident weight is at most \(f_l(s)\) since \(f_x(s)\) decreases with \(x\).
The internal recurrence gives \(\lambda\), while cycle weights have ratio two.
Since \(3 f_l(s)\le\lambda+3s^{l+1}\), this proves (2) by the weighted quadratic form inequality of [C1763](Yin_C_A1763_v1.md#norm).

For (3) a root exists by continuity since \(u+u^{-1}\) tends to infinity at zero, \(f_L(u)\) is bounded there for \(L\ge1\), and \(3 f_L(s)>\lambda\).
Work only on the components of \(F\) with branching.
Use the segment formula now with \(u\) instead of \(s\).
The internal ratio is \(u+u^{-1}\), so subtracting that number times the squared norm from the quadratic form leaves exactly
\[
           2\sum_{\text{chains }e} f_{l_e}(u)-b(u+u^{-1})
\]
with \(l_e\) the individual lengths.
For \(x>0\) the function \(f_x(u)\) is strictly convex in \(x\), since the second derivative of \(u^x/(1+u^x)\) is
\((\log u)^2u^x(1-u^x)/(1+u^x)^3>0\).
The displayed difference is therefore nonnegative and strictly positive for unequal lengths.
The comparison on nonnegative vectors gives (3).
At equal lengths the vertex ratios on every branching component coincide with \(u+u^{-1}\), so the weighted upper estimate agrees if there are no other edges except cycle components.

## Current assessment

[Selected decision](#decision-reviewed-two-branches)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:33 |
| status | open |
| reason | The tree comparison, constants and full norm extremum await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Degree bound, shortest chain estimates in regular and full norms, and sharp full norm lower bound at fixed mean length. |
| argument | [Argument](#argument) | Locally injective tree tests with squared mass on the fibers, the two branch vector, and convexity on chain lengths. |
| dependency | [C1763](Yin_C_A1763_v1.md#decision-reviewed-odd-subdivision) | Path weights and weighted upper estimate, applied to all lengths. |
| support | [KMPZ25](../literature/pdf/KMPZ25--arxiv-v1.pdf#page=2) | Theorem 3 for the finite uniform subdivision limit. |

### Decision reviewed-two-branches

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:35 |
| status | proved |
| reason | I accept the proof. R1728 verifies the lift of the locally injective tree, both constants in the regular bound and strict convexity in the full norm estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Degree bound, shortest chain estimates in regular and full norms, and sharp full norm lower bound at fixed mean length. |
| argument | [Argument](#argument) | Locally injective tree tests with squared mass on the fibers, the two branch vector, and convexity on chain lengths. |
| dependency | [C1763](Yin_C_A1763_v1.md#decision-reviewed-odd-subdivision) | Path weights and weighted upper estimate, applied to all lengths. |
| support | [KMPZ25](../literature/pdf/KMPZ25--arxiv-v1.pdf#page=2) | Theorem 3 for the finite uniform subdivision limit. |
| review | [R1728](../audits/reviews/Yin_R_A1728_v1.md#finding) | Independent inspection of the degree bound, (1)–(4) and the finite subdivision comparison. |
