---
author: Yin
---

# Independent review of the single shared input bound for graph paths

## Finding

At 2026-12-29T15:04 UTC I found the full argument of [C2354 v2](../../claims/Yin_C_A2354_v2.md#decision-initial) valid through the initial decision, Git blob `a1b223930716bab37b9dd7d054c986e1fd0bc9c5`.
I was an isolated agent outside development of the proof and its revision.
I read the fixed proposal, including its note on the origin of the repair, then checked the seven accepted inputs below at their points of use.
I did not consult the earlier version, a prior review of this claim or proposer discussions.
The finding covers (1), (2) and the stated consequences, with no new audit of the proofs underlying the accepted inputs or of Task completion.

### Matching the projections

The heights of C2352 satisfy the simultaneous twist requirement of C731.
For a real scalar metric the primitive lattice trials attain the ambient infimum.
For a nontrivial torsion-free abelian edge, C1286 (3) gives common minimizing trials under its hypothesis (2) at both ends.
Constant minimizing sequences thus give the unique rank limits wherever the infima are differentiable.
Under the other hypothesis each label outside the edge fails at least one of the two support tests in C2352 (3).
The height-preserving isomorphism transports the limit at that end to the other, and on this support it acts exactly as the crossing identification.
The isomorphisms may vary by edge because the height at each vertex is fixed and the metric splits by blocks.
The union of exceptional parameter sets is countable for the finite matrix under consideration.

### Alternating products

Compress a product of \(m\ge2\) alternating centered factors to a base block \(b\).
For a nonzero summand all \(m-1\) internal indices lie on shared blocks, since a centered inactive private block is zero.
In endpoint coordinates each transition between factors contributes the crossing from the vertex of the left factor to that of the right.
An immediate reversal in the original graph uses the very same lifted block on both sides of the intervening factor.
Indeed the vertex color and the oriented incidence determine its lift uniquely, including for a loop.
Centering thus applies entrywise even to two distinct coordinates of that block.
Coinciding group labels or edge images do not change this incidence test.

For equal endpoint colors the first and last factors use the same lifted vertex incident to \(b\).
The \(m-1\) crossings form a reduced closed path of positive length there, so its vertex expectation vanishes by C839.
This suffices for the scalar expectation on a private block even when the compression itself is nonzero.
The expectation onto a shared edge also vanishes after undoing the endpoint coordinates.
Different colors require a shared \(b\).
In the trace pairing with an arbitrary edge entry, cycling the endpoint changes of coordinates contributes the crossing back along \(b\) and an edge coefficient.
A reversal there again uses the same block, and multiplication by that coefficient preserves centering by bimodularity.
C839 therefore makes every such pairing zero.
If a reduced closed path of positive length represented the identity in an infinite graph of groups, the equality would use only finitely many relations.
Adjoining finitely many connecting tree paths would then contradict C839 on a finite subgraph.
The centered group polynomial calculation extends to vertex von Neumann coefficients by separate normality, using Fourier expectation to center the approximants.

### Logarithms and kernels

The two positive Gram matrices now meet the freeness hypothesis of C1287 (3) over the full base.
On \(E_i\) the opposite Gram matrix has zero rows and columns, giving \(H_i=sI\) there and canceling the inactive logarithm.
The two derivatives on shared directions coincide, so the sum of the tangent upper bounds at \(k_i\) for the values at \(g\) has zero linear correction.
The real structure survives the resolvent, subgroup expectations and inverses.
Conjugation by each crossing transports both the metric and its projection, allowing C2352 (4) in local integral coordinates.
On a private block the objective is \(2h(W)+(t+\log s)d(W)\), minimized by the full block for \(t<a=-\log s\) and by zero for \(t>a\).
Since restricting \(Z\) to \(U_t\) leaves nullity at most \(\nu\) within that subspace, the integrated sum of ranks is at least
\[
 a(n_0+n_1-\nu)+\int_0^a\mathrm t S_t\,dt
 \ \ge\ a(n_0+n_1-\nu)-\ell_E(g).
\]
Thus only \(\nu\log s+\ell_E(g)-\ell_E(c)\) remains as a lower bound for \(\ell(T+sI)\).
The chord estimate on \(s c^{-1}\) and \(\mathrm t(s c^{-1})=\mathrm t(E sR_s)\) give (2) by bounded convergence on the right and monotone convergence off the kernel on the left.
With no shared inputs, rectangular zero padding gives the vertex bound directly.

In the trace expansion, reduction of a closed identity word removes crossings in pairs, so precisely two lifts contribute for each identity term.
This counts multiplicities before collecting equal labels and doubles the whole spectral measure, including its zero atom.
The selfadjoint dilation doubles the logarithm again.
On \(\ker Y\) the shift has only unit positive singular values and one copy of the kernel survives.
Triangularity on its complement gives \(\mathcal P(F_l)=4l\mathcal P(B)\), initially allowing \(-\infty\).
The two lifts and the adjoints use \(4lb\) shared inputs, one subblock of the prescribed width per passage.
In terminal coordinates the auxiliary pivot has unit diagonal, and its inverse and both coupling blocks repeat without the shift.
The elimination shears therefore cost only \(O_B(\nu(Y))\) by C726 (4).
The lower bound \(-2lb\log 2\) for the stack forces finiteness and yields (1) on division by \(4l\) and passage to the limit.

A basis of the integral column subgroup gives the asserted rational rank cost.
For a pencil of size \(k\) in based loops and their adjoints with crossing bounds \(s_j\) on the loops, the loss is at most \(k(\log 2)\sum_j s_j\), as required by C726.
Every element admits a based expression using tree paths.
Clearing denominators and applying C516 gives individual determinant class for algebraic coefficients.
The uniform coefficient bound in (1) concerns integral matrices only.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2354_v2.md#statement) | Both edge alternatives, arbitrary finite integral path blocks, the constant in (1), determinant class and based tuple consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2354_v2.md#argument) | Full proof including common projections, private and shared compressions, (2), parity, the singular chain and elimination. |
| [Finding](#finding) | [C2352](../../claims/Yin_C_A2352_v1.md#decision-reviewed-twisted-metrics) | Simultaneous heights, uniqueness, support and transport of rank limits, block sums and both integrated inequalities. |
| [Finding](#finding) | [C1286](../../claims/Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | Common minimizers under the two incidence tests (2) for torsion-free abelian edges. |
| [Finding](#finding) | [C731](../../claims/Yin_C_A0731_v1.md#decision-reviewed-arbitrary-groups) | Real scalar metrics and rational minimizers for the chosen heights. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced closed path expectation, group normal form and tree paths. |
| [Finding](#finding) | [C1287](../../claims/Yin_C_A1287_v1.md#decision-reviewed-path-bound) | General base regularization, concavity, selfadjoint chain and elimination with fixed nullity. |
| [Finding](#finding) | [C726](../../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Kernel cost of shears and the uniform integral pencil hypothesis for ranks and coordinate images. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Extension of individual determinant class from rational to algebraic coefficients. |
