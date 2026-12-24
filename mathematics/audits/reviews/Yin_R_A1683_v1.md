---
author: Yin
---

# Independent review of the injectivity-preserving partial permutation construction

## Finding

At 2026-12-24T17:17 UTC I independently checked the full statement and argument of [C1723 v1 through its initial decision](../../claims/Yin_C_A1723_v1.md#decision-initial) dated 2026-12-24T17:15 UTC.
I was a separate reviewing agent for Yin with no role in developing the proof.
I read the fixed submission and then its cited mathematical inputs at the scopes below, without proposer discussion, defenses or prior findings on the submission.
The argument establishes the stated conclusions, including (1)–(4).
I found no mathematical gap or necessary source correction.

### Signs, connectivity and labels

With targets in rows, the off-diagonal entries for a negative edge at its new vertex are \(-1\) on exit and \(-w\) on entry.
The Schur correction subtracted from the old block is \((-1)(-1)^{-1}(-w)=-w\), as required for \(I\) minus signed adjacency.
The directed tour connects every ordered pair of old vertices and supplies a negative edge even for \(s=1,\ B=I\).
For \(s=1,\ B=0\) the extra identity loop in \(I-B\) survives that cancellation.
The two loops at each sign vertex count separately, forcing a binary split.
Separate incoming and outgoing trees leave exactly one path per old edge between successive old vertices, even for loops and parallel edges.
Every new vertex lies on such a path and deleting the old vertices leaves no cycle.

C1719 gives the marked embedding and \(g^3=h^{-3}\), so the inverse substitutions in C1720 and both orders of the padding block are valid.
An empty marking can use the identity as in C1720.
In action order \(ba,bba\) act by \(ab=g,ab^2=h\).
Each padding block contributes fifteen steps, so after removing the shared ends even an identity label leaves at least \(15(R+2)-3\) steps.
The residual path starts with \(a,b\) for initial \(g,h\) respectively and ends with \(a,b\) for final \(g,h\) respectively.
These are the only splits and merges.
The shared ends preserve one route per edge, strong connectivity and acyclicity off the retained vertices.
Concatenations of \(ba,bba\) exclude \(aa,bbb\) across every join, giving both nilpotence assertions.

### Growth

From each start at most \(1+l/R\) binary choices occur along any path of length \(l\).
Conversely two distinct first labels at a split give closed walks that remain distinguishable after repetition to equal length, so their concatenations give the strict lower bound.
Reversal bijects the words read along paths with the words indexing nonzero products in multiplication order.
Each surviving product has between one and \(N\) unit entries, one per admissible start.
Thus \(b_l\le {\rm Tr}\,\Phi^l(I)\le N b_l\).
For the positive matrix \(\Phi^l(I)\) its trace and norm differ by at most a factor \(N\).
The selfadjoint contraction estimate in the proof compares that norm with \(\|\Phi^l\|\) within a factor two.
Taking roots gives (1) by the finite-dimensional spectral radius formula.

### Transfer and uniform estimates

Both acyclic auxiliary inverses are finite sums of integral path matrices and the sign inverse is \(-I\).
Block elimination therefore gives the stated stable equivalence, preserving nullity and bounded invertibility.
Restriction to right cosets gives copies of the input action, with the original trace read at the identity coset.
At each step the graph over the spectral subspace of \(|S|\) for \([0,x]\) has the same dimension as that subspace.
Projection of this graph onto the full low spectral space is injective since every nonzero vector in the complementary space has output norm strictly above \(x\) times its norm.
Polar decomposition gives the trace inequality including the endpoint, and equal nullities permit subtraction.

The changes have finite logarithms and determinant one by unitarity for signs and permutations and inverse conjugacy for elementary shears.
HS07 applies to bounded matrices with the trace normalized by size.
Restoring that factor and discarding identity summands gives (2) at injectivity, even for determinant zero.
With kernels, C1192 (3) places the kernel at logarithmic value zero and bounds the integral distance by the absolute logarithmic costs of the changes.
These costs are finite uniformly for the template and \(R\) by the bounds on both directions of each change.
This gives simultaneous negative divergence or the asserted finite error.

For fixed marking and \(D\), the tour and bounded trees give at least \(s\) and at most \(O(s)\) edges before padding.
The private interiors give (3), also at \(R=1\).
In the long auxiliary graph each starting vertex has at most two continuations of any given length and no walk exceeds \(O(R)\) steps.
Thus all powers together contribute \(O(sR^2)\) terms of length \(O(R)\).
The tree walks have bounded length and branching, and the sign inverse contributes only diagonal terms.
A fixed number of block products preserves a polynomial term bound and linear length bound.
The output length of each embedded generator is bounded by a fixed \(A\), so for every \(\lambda\ge0\) the embedded inverse has weighted norm at most \(\|B^{-1}\|_{A\lambda}\) whenever the latter is finite.
Submultiplicativity and absorption of the extra identity terms give (4).

### Sources and limits

I checked the cited embedding, finite presentation conclusion, positive substitutions and coordinate estimate at their invoked interfaces.
I used [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) for Propositions 2.5–2.6 in the author edition, p. 7.
These inputs suffice without a new audit of the original external proofs.
This finding covers C1723 alone and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1723_v1.md#statement) | All hypotheses and conclusions, including arbitrary kernels and the separate degree and length assumptions for (3)–(4). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1723_v1.md#argument) | All three eliminations, graph and growth assertions, singular comparison, logarithmic transfer and weighted costs. |
| [Finding](#finding) | [C1719](../../claims/Yin_C_A1719_v1.md#decision-reviewed-inverse-cubes) | Fixed marked words, inverse cubes, torsion-freeness and finite presentation. |
| [Finding](#finding) | [C1720](../../claims/Yin_C_A1720_v1.md#decision-reviewed-two-orbits) | Positive inverse words and the empty marking convention only. |
| [Finding](#finding) | [C1192](../../claims/Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Estimate (3) for bounded invertible changes with the omitted-zero convention. |
| [Finding](#finding) | [HS07 U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Multiplicativity for bounded square matrices, including vanishing determinant and the trace scaling. |
