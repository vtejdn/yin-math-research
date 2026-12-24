---
author: Yin
---

# The leading correction to the critical norm from the operators between branches

A Hermitian operator on the branch vertices determines the regular norm after subdivision.
Its leading edge weights are \(2^{-l/2}\) for a chain of length \(l\), and the correction to the norm uses the top of its spectrum.
This also gives sharp lower bounds from the average length in the regular and full norms.
The leading constants differ by the ratio of the spectral radii of the trivalent tree and the finite trivalent graph.

I obtained the estimates on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They refine [C1768](Yin_C_A1768_v1.md#statement).
For the nonbacktracking test without vertex potentials on a simple graph compare [Wang and Zhang, Theorem 1.5](../literature/pdf/WZ22--arxiv-v1.pdf#page=3) and its [proof](../literature/pdf/WZ22--arxiv-v1.pdf#page=5).
We give the required tree calculation directly.

## Statement

Take a finite bipartite graph of degrees two and three with at least one branch of degree three in every component and at least one component.
Parallel edges are allowed.
On each edge put a unitary from the column end to the row end and its adjoint in reverse, acting on a common nonzero Hilbert space.
Write \(B\) for the matrix from columns to rows, adding all occurrences in an entry.
Its Hermitian dilation acts by the given edge operators.

Collapse every chain between branch vertices to one edge \(e\) of a trivalent multigraph, allowing loops.
Let \(l_e\) be its length in the original graph and \(U_e\) the unitary product along an arbitrarily chosen orientation, multiplying successive factors on the left.
Write \(l=\min_e l_e\), \(L\) for the arithmetic mean, \(s=2^{-1/2}\), \(\lambda=3s\), and \(\Lambda(X)=\sup\sigma(X)\) for Hermitian \(X\).

For real weights \(w_e\), let \(A(w)\) be the Hermitian operator on the branch vertices adding \(w_e U_e\) in the forward direction and \(w_e U_e^*\) in reverse.
A loop contributes both terms at the same vertex.
Let \(D(w)\) have diagonal entries the sums of incident weights times identity, counting loops twice.

### Exact criterion and uniform expansion

For \(x>2\) take \(u\in(0,1)\) with \(x=u+u^{-1}\), and put \(z_e=u^{l_e}\).
Then
\[
   \|B\|\le x
   \quad\Longleftrightarrow\quad
      x-3u\ge(u^{-1}-u)\,
       \Lambda\left(A\left(\frac{z}{1-z^2}\right)
                 -D\left(\frac{z^2}{1-z^2}\right)\right),            \tag{1}
\]
using coordinatewise fractions.
Uniformly in all graphs and labels, as the minimum length \(l\) tends to infinity,
\[
           \|B\|=\lambda+\frac{s}{4}\Lambda(A((s^{l_e})_e))
                                  + O(l\,2^{-l}).                   \tag{2}
\]

### Sharp estimates at given average length

Now take positive group labels, that is, each occurrence is a group element with scalar coefficient one.
For the regular norm set \(a=2\sqrt2/3\), and for the full group \(C^*\)-norm set \(a=1\).
Assume \(l\ge3\).
Put
\[
            g_y(u)=\frac{a u^y-u^{2y}}{1-u^{2y}} .
\]
There exists \(0<u<s\) with
\[
           u^{-1}-2u=3(u^{-1}-u)g_L(u).                             \tag{3}
\]
For either corresponding norm, denoted here by \(\|B\|_a\), any such root gives
\[
 \begin{split}
         \|B\|_a&\ge u+u^{-1},\\
         u+u^{-1}&=\lambda+\frac{3as}{4}\,2^{-L/2}
                                      +O(L\,2^{-L})\qquad(L\to\infty). \tag{4}
 \end{split}
\]
Inequality is strict at unequal lengths.
At equal lengths equality holds for the full norm and can be attained for the regular norm over a free group.
Thus the leading constants are \(1/2\) for the regular norm and \(3/(4\sqrt2)\) for the full norm.

## Argument

### Eliminating the chain interiors

The norm condition is positivity of \(xI\) minus the Hermitian dilation, by symmetry of its spectrum.
Each internal path has norm at most two by the degree bound and unitarity, so the interior block is strictly positive.
Change coordinates successively on the interior vertices to make all transports identity except at the last edge of each chain.
This keeps the two endpoint coordinates fixed even when they coincide.

For length \(m\) the endpoint diagonal correction through the path is
\[
          \frac{u-u^{2m-1}}{1-u^{2m}}
              =u-(u^{-1}-u)\frac{u^{2m}}{1-u^{2m}}.
\]
The cross term in the effective adjacency has multiplier
\[
                        (u^{-1}-u)\frac{u^m}{1-u^{2m}} .
\]
Indeed the determinant of \(xI\) minus adjacency on \(j\) interior vertices of an ordinary path is
\((u^{-j-1}-u^{j+1})/(u^{-1}-u)\) by the recurrence from expanding at an end.
For \(m>1\) divide the determinant at \(m-2\) and the opposite cofactor one, respectively, by the determinant at \(m-1\).
For \(m=1\) the formulas give zero and one as required.
At a loop both endpoint and both cross contributions are added at the same vertex by the Schur formula.
Subtracting the effective adjacency from \(xI\) now gives (1), since every vertex has three incidences.

### The spectral edge

Put \(h=s^l\) and consider \(x=\lambda+\eta\) with \(|\eta|\le10h\).
For large \(l\) we have
\[
        u=s-\eta+O(\eta^2),\quad x-3u=4\eta+O(\eta^2),
        \quad u^{-1}-u=s+O(h).
\]
Here \(1-u^{-2}=-1\) at \(u=s\).
Uniformly in \(m\ge l\), one has \(u^m=O(h)\) and
\[
                       |u^m-s^m|=O(lh^2).
\]
In fact \((s+O(h))^l=O(h)\) since \(lh\to0\), and \(m(s+10^2h)^{m-1}\) decreases for \(m\ge l\) eventually.
Use the mean value theorem.
Each of \(A,D\) has norm at most three times the supremum of the absolute weights, and \(\Lambda\) changes by at most the norm of the perturbation.
The difference of the two sides of the comparison in (1), left minus right, is therefore
\[
                    4\eta-s\Lambda(A((s^{l_e})_e))+O(lh^2).
\]
It has opposite signs at \(\eta=\pm10h\) since \(\|A((s^{l_e})_e)\|\le3h\).
At \(x=\|B\|\) in that interval the difference must vanish by continuity and (1).
This proves (2) without any assumption of an eigenvector at the spectral edge.

### Averaging the trivalent tree test

For positive group labels and \(w_e\ge0\), let \(w_0,v_0\) be the arithmetic means of the edge lists \(w,v\), with \(v\) real.
In the regular representation,
\[
                     \Lambda(A(w)-D(v))\ge 2\sqrt2\,w_0-3v_0.       \tag{5}
\]
To prove this choose the root uniformly among branch vertices and take the tree of all walks from it without immediate edge reversal.
At the first step use the three oriented incidences, and at subsequent steps the two choices other than reversal, including the two orientations in the convention for loops.
Map this tree to the regular graph by following the group labels from the identity coordinate.
The squared mass pushforward of [C1768](Yin_C_A1768_v1.md#passing-a-tree-test-to-the-regular-representation) preserves the diagonal form and only increases the edge form on nonnegative test vectors.
For loops this follows by counting oriented steps with the corresponding orientation in the target.
Over each oriented edge local injectivity at both ends still gives a matching of source and target copies in the two fibers.

Place value \(2^{-j/2}\) on levels \(0\le j\le R\) and zero beyond.
Each positive level has \(3\cdot 2^{j-1}\) vertices and mass \(3/2\), beside the unit mass at the root.
A random outward step from one level to the next has uniform oriented edge type after averaging over roots.
Indeed the initial type is uniform, and every type has two predecessors, each sending probability \(1/2\).
Consequently the expected diagonal contribution per unit of mass is \(3v_0\), and the expected edge contribution between each pair of successive levels is \(3\sqrt2\,w_0\) including both directions.
At least one root gives at least the mean Rayleigh quotient, which tends to the right side of (5).
This is the weighted walk test in the spirit of [WZ22 (7)](../literature/pdf/WZ22--arxiv-v1.pdf#page=3), here with the diagonal included.

For the full norm of \(B\) take the trivial representation as in C1768.
There the constant vector on branch vertices gives instead the lower bound \(3w_0-3v_0\).
Thus the right side of (1) is bounded below for the relevant representation by \(3(u^{-1}-u)\) times the mean of \(g_{l_e}(u)\).

### Convexity and equality

At \(u=s\) the left side in (3) vanishes and the right side is positive.
Near zero the left side dominates since \(L\ge3\).
For \(0<u\le s\) the function of \(y\) given by \(g_y(u)\) is strictly convex for \(y\ge3\).
Indeed with \(z=u^y\), its second derivative is
\[
  \frac{(\log u)^2 z}{(1-z^2)^3}
     \left(a(1+6z^2+z^4)-4z(1+z^2)\right)>0 .
\]
The ratio \(4z(1+z^2)/(1+6z^2+z^4)\) increases on \([0,1)\), with derivative \(4(1-z^2)^3/(1+6z^2+z^4)^2\).
At \(z=s^3\) it is strictly less than \(2\sqrt2/3\).
Thus the mean above is at least \(g_L(u)\), strictly larger for unequal lengths.
At a root of (3) this means the Schur complement cannot be strictly positive with a positive lower bound.
This proves the inequality in (4), with strict inequality for unequal lengths by (1).

At a root, dividing (3) by \(u^{-1}-u\) gives \((1-2u^2)/(1-u^2)=3g_L(u)=O(s^L)\).
Consequently \(u=s+O(s^L)\), and \(u^L=s^L+O(Ls^{2L})\) by the mean value theorem.
The same expansion of \(x-3u\) as in the spectral edge calculation now gives (4).

For equal lengths the weights and diagonal in (5) are constant.
In the trivial representation the constant vector attains the top by the row sum bound.
For the regular equality take a different free generator for each collapsed edge and place it, or its inverse according to orientation, at one step of that chain.
All remaining labels are identities.
Every walk without immediate reversal in the collapsed graph spells a reduced word, so the regular graph on branches is a disjoint union of trivalent trees.
Their ordinary adjacency has top \(2\sqrt2\).
The lower bound follows from the same level test, and the upper bound follows by estimating twice the absolute product along each parent-child edge by \(1/\sqrt2\) times the squared parent value plus \(\sqrt2\) times the squared child value.
Every nonroot coefficient is \(2\sqrt2\) and the root coefficient is smaller.
This makes (5) exact and gives equality in (4) by (1).

## Current assessment

[Selected decision](#decision-reviewed-spectral-edge)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:45 |
| status | open |
| reason | The leading constants, arbitrary labels and sharp regular lower estimate await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact spectral criterion on branch vertices, uniform leading term for unitary transports, and sharp lower bounds from mean length for positive group labels. |
| argument | [Argument](#argument) | Path Schur complements, a uniform expansion in the shortest length, a weighted tree test with diagonal term and convexity. |
| dependency | [C1768](Yin_C_A1768_v1.md#decision-reviewed-two-branches) | Squared mass on the fibers and the trivial representation for positive coefficients. |
| support | [WZ22](../literature/pdf/WZ22--arxiv-v1.pdf#page=3) | Theorem 1.5 and the stationary nonbacktracking test for positive edge weights on simple graphs. |

### Decision reviewed-spectral-edge

| Field | Value |
| --- | --- |
| date | 2026-12-24T20:47 |
| status | proved |
| reason | I accept the proof. R1732 verifies the Schur test including loops, the uniform remainder with arbitrary transports, the tree average with a diagonal term and both sharp constants. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact spectral criterion on branch vertices, uniform leading term for unitary transports, and sharp lower bounds from mean length for positive group labels. |
| argument | [Argument](#argument) | Path Schur complements, a uniform expansion in the shortest length, a weighted tree test with diagonal term and convexity. |
| dependency | [C1768](Yin_C_A1768_v1.md#decision-reviewed-two-branches) | Squared mass on the fibers and the trivial representation for positive coefficients. |
| support | [WZ22](../literature/pdf/WZ22--arxiv-v1.pdf#page=3) | Theorem 1.5 and the stationary nonbacktracking test for positive edge weights on simple graphs. |
| review | [R1732](../audits/reviews/Yin_R_A1732_v1.md#finding) | Independent inspection of (1)–(5) and the scope of the comparison with WZ22. |
