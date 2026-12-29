---
author: Yin
---

# Independent review of the graph comparison with geometric kernels

## Finding

At 2026-12-29T10:51 UTC a separate agent who took no part in developing the proof reviewed the complete statement and argument of `Yin_C_E0001_v1.md` at Git blob `4232fc34df7c531fc29d354b4e407ea9327c00d4`.
This initial review used only those mathematical inputs, the applicable rules and the assignment, without proposer discussion, defenses or prior findings.

The proof establishes both scalar comparisons, their increasing limits and the finite vector estimate.
The stated summability condition for the infinite vector assertion does not guarantee that the sum exists in the given normed space.

### Failure of existence for an infinite vector sum

Take a single vertex with no edges, \(S=\{1,2,\ldots\}\) and \(f(j)=2^{-j}\), approached by truncation to the first \(N\) labels.
Both scalar sums equal one in the limit.
Let the common space be \(c_{00}\), the finitely supported sequences with the \(\ell^1\) norm.
Replace \(f(j)\) by \(2^{-j}e_j\), where \(e_j\) is the \(j\)-th unit vector, and use the identity as the one-factor contraction.
The norms sum to one, yet convergence in this space would force the limit to have coordinate \(2^{-j}\) at every \(j\), since each coordinate functional has norm one.
No element of \(c_{00}\) has those coordinates.
The triangle inequality gives the stated bound for every finite sum and hence for any sum already known to converge in the given space.
Under the stated summability hypothesis it gives Cauchy partial sums, which is insufficient for existence here.

### Scalar comparisons

The geometric series has mass \(m(1+r_m)/(1-r_m)=1\), including the point mass at \(m=1\).
Single-edge indicator tests give necessity of (2), and nested level sets give sufficiency on one edge.
Independent endpoint permutations on the left preserve (2) by transporting sets and (3) by permuting rows and columns.
For reflections about a nonzero midpoint, the preferred half contains the point of smaller absolute value in every two-point orbit.
For reflection about zero the positive point is preferred.
The kernel difference between equal and opposite sides is nonnegative, including for the point mass.
In the expanded product the equality component of the fixed vertex is either free or forced to the preferred side.
Singleton orbits impose no side constraint, and loops have constant integer weight.
This proves the required ordering.
After restriction to the finite support of the shared weight, the tests on finite sets give every ordered partial-sum bound, including zero padding.
Intersecting three level sets gives the first gluing inequality, and testing the two partial-sum bounds successively against decreasing products gives the second.
The bridge decomposition therefore allows any number of attachments.
Disjoint unions multiply, edgeless graphs give equality and empty windows give zero.

For \(1/2<m<1\), the case \(d\ge a\) gives \((d-a)/(1-a)\le(m-a)/(1-a)=1/2\).
The entry bound on \(K\) controls overlaps on the distinguished permutation, and off it the normalized remainder is at most \(\epsilon_Q(1-d)/(1-a)\le\epsilon_Q\).
For \(d<a\), the coefficients of the first part sum to at most \(a\), and \(H/(1-d)\) has entry bound \(\epsilon_Q\) and row and column sums at most one.
At \(m=1\) the whole kernel is a mixture of permutations and zero.
All countable expansions have nonnegative terms.
Forest identifications transport the windows by bijections, and discarding extra permutation constraints only enlarges the left sum.
The new window sizes are bounded by the corresponding minima, attained on the integer side.
Every surviving non-loop edge retains an alternate walk after contraction, so no bridge appears.

After division by the \(b_e\), the left entries are at most one and the remainder bounds are \(2\epsilon_Q\) per entry and \(1/b_e\) per row or column.
On the right the neighbor ratios are \(r_b\ge1/3\) or \(m/(1+m)\ge1/3\).
The derivative \(2/(1-b^2)\le4\) on \([0,1/2]\) verifies the logarithmic estimate for unchanged edges.
For residual edges the short interval contains only zero.
One vertex with any loops, or windows all of size one, requires only the normalized entry bound.

In the remaining connected case the all-permutation term has at most \(n_*\) assignments.
In each other term the contracted remainder graph contains a cycle, possibly a loop or a pair of parallel edges.
Even a tree using window edges must omit a remainder.
The image of a minimizing tree contains a spanning tree of product at most \(W\) because all lengths are at least one.
Leaf summation uses either the selected window or the appropriate row or column sum, giving at most \(2\epsilon_Q W\) per such term and hence (4).

The tree has \(h\) edges and \(h\le Q+1\).
The increment count uses \(2\lfloor t\rfloor+1\ge t\) for \(t\ge0\).
Each edge outside the tree is at least as long as every tree edge on the path joining its endpoints.
Replacing a longer edge on that path with the outside edge would decrease the product.
Thus differences stay within a quarter of the respective lengths, including the window constraints since \(I_n\) contains every integer of absolute value at most \(n/4\).
The rooted increments determine distinct assignments, giving at least \(e^{-Q}W/(4h)^h\ge\gamma W\).
Subtracting the \(n_*\) constant assignments suffices when \(\gamma W\ge2n_*\).
Otherwise the one-vertex shifts give \(n_*-1\ge n_*/2\) distinct nonconstant assignments for \(n_*\ge2\), or one for \(n_*=1\) since some window has size at least two.
Their weights are at least \(3^{-Q}\).
The resulting lower bound \(3^{-Q}\gamma W/4\) covers the error in (4) exactly with the stated \(\epsilon_Q\).

Each ordered value increases along increasing finite approximations, so monotone convergence applies to both nonnegative sums, allowing infinite values.
The proof uses elementary estimates and nonnegative summation throughout.
I found no unverified substantive source input or missing attribution in this argument.
This review covers only the specified Claim and gives no Task verdict.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_E0001_v1.md#statement) | All graph and kernel hypotheses, both comparisons, increasing limits and the vector assertion, including the failure of existence above. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_E0001_v1.md#argument) | Complete proof through the constants and limit steps, including the precise reach of the final triangle inequality. |
