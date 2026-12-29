---
author: Yin
---

# Review of the single shared input bound for path matrices

## Finding

At 2026-12-29T14:59 UTC I independently reviewed the full [proposal through its initial decision](../../claims/Yin_C_A2354_v1.md#decision-initial), Git blob `7a326fb91bf10e05d41eddb903c47dbcdac4f2cc`, for Yin.
I worked in an isolated agent context, took no part in developing the proof and received the proposal and its specified inputs without development discussion or prior findings on the proposal.
I found a gap in the private-block argument for freeness.
The reduced path calculation extends to the missing case, and the remaining steps give the stated constant subject to this correction.
I do not approve the argument as written.

### Private and shared compressions

The assertion that inactivity forces a private compression to vanish for length at least two fails for odd lengths.
Take a tree edge with trivial edge group, vertex groups \(1\) and \(C_2=\{1,g\}\), one private coordinate \(p\) at the first vertex of color zero and one shared coordinate \(q\) on the lift to color one.
These vertex groups satisfy the determinant hypothesis by their finite regular representations and the sum of squares of maximal nonzero minors.
The centered alternating product
\[
                e_{pq}\,(g e_{qq})\,e_{qp}=g e_{pp}
\]
has nonzero private compression.
Its scalar expectation vanishes, but inactivity alone does not establish this.
The distinction matters because freeness is needed for the regularization formula.

For private endpoints inactivity excludes all products except those with both outer factors of the active color.
For these products of length \(m>1\), the same vertex anchors both ends, and the \(m-1\) shared transitions form a positive-length closed path.
At each reversal the uniqueness of the lift at the current incidence forces the intervening entry into a single diagonal shared block, hence its edge expectation is zero.
The reduced path rule of C839 thus gives zero vertex expectation and consequently zero scalar expectation in this private case.

For a shared compression, equal endpoint colors likewise give a closed path when \(m>1\).
For opposite colors the final change of coordinates supplies one more crossing, and the coefficient testing the edge expectation preserves centering by bimodularity.
These checks use incidence and orientation, so distinct edges with coincident subgroup images or crossing labels cause no identification, and the two incidences of a loop remain distinct.
The finite graph rule suffices even for an infinite graph by adjoining the finite tree paths connecting the vertices in use.
Any proposed group relation uses only finitely many defining relations and can be tested in such an enlarged finite graph.

### Metrics and the kernel term

The twist condition on each chosen height allows C731 for real scalar metrics.
The optional averaging in C2352 preserves that condition since the automorphisms permute the finite actions.
Reality follows from the real group matrices, subgroup Fourier selection and inversion.
Under C1286 (2) at both ends, (3) there gives a common minimizer whose constant sequence has the unique limiting projection at differentiability points.
In the other case C2352 (3) excludes each label outside the edge image by one of the two tests at the specified end.
The height-preserving isomorphism carries both metric and limiting projection to the other end.
On the edge algebra it agrees with the coordinate change, which suffices without descent of the height.
Block additivity and the removal of finitely many countable exceptional sets give simultaneous comparisons.

Conditional on freeness, C1287 (3) applies to the bounded positive Gram operators over this base for \(0<s<1\).
The inactive Gram vanishes on \(E_i\), forcing \(H_i=sI\) there and canceling precisely the inactive logarithm.
The derivatives in shared directions agree at the respective \(k_i\), so concavity gives the lower bound at their midpoint.
On a private block the nonnegative height and the term \((t+\log s)d(W)\) select the full block for \(t<a=-\log s\) and zero for \(t>a\).
On \((0,a)\) the kernel within the common trial has dimension at most \(\nu\), so the integrated stack rank is at least
\[
                 a(n_0+n_1-\nu)-\ell_E(g).
\]
This cancels both private contributions and leaves the kernel term \(\nu\log s\) and a single \(\ell_E(g)\) before subtracting \(\ell_E(c)\).
The scalar chord bound applies since \(0\le s c^{-1}\le E\), and \(\mathrm t(s c^{-1})=\mathrm t(E sR_s)\) tends to \(\mathrm t(EP)\).
Subtracting the full kernel logarithm before monotone convergence off zero gives (2) with the summed trace.
With no shared inputs, square padding of the separate vertex rows suffices.

### Width and consequences

Identity words in each closed Gram moment reduce by pairs of crossings, so they lift twice even when the path expansion contains repeated labels.
The zeroth moment doubles as well, preserving the zero atom with its multiplicity doubled.
The selfadjoint dilation doubles the positive singular measure again.
On its kernel the length-\(l\) shift has one kernel copy and all positive singular values equal to one.
On the complement triangularity multiplies the logarithm by \(l\), allowing \(-\infty\) before elimination.
Each crossing uses its width once in each of two lifts in each of the two off-diagonal blocks of the dilation, giving \(4lb\) shared coordinates in the chain.
The pivot is unit triangular in evaluation order and the only inter-copy shift is on the original variables.
Both shears therefore have bounded norms and inverse norms independently of \(l\), and C726 (4) charges only a constant times \(\nu(Y)\).
Thus (2) forces finiteness and division by \(4l\) gives the loss \(b\log(2)/2\).

An integral basis of the column subgroup realizes the rational rank cost.
Based loop representatives and C516 give individual determinant class also for algebraic coefficients.
I read the tuple assertion as in C1287, with the crossings counted in representatives at a common base vertex.
Then a size-\(k\) pencil and its adjoint letters cost at most \(2k\sum_j s_j\) in width, as required by C726.
Lengths measured at unrelated vertices alone would leave the connecting tree paths uncontrolled when the graphs vary.

I checked the declared dependencies at the uses below, including the accepted source interfaces for [interior subordination](../literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis), [bounded triangular determinants](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) and [multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).
I found no missing source input at these interfaces.
This review uses the fixed dependency results without re-auditing their full proofs or the original literature and covers no completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2354_v1.md#statement) | Both edge alternatives, rectangular path matrices, width, determinant class and the common-base tuple conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2354_v1.md#argument) | Whole argument including the private-compression gap, both lifts, (2), chain and elimination. |
| [Finding](#finding) | [C2352](../../claims/Yin_C_A2352_v1.md#decision-reviewed-twisted-metrics) | Height choice, uniqueness, support at one end, transport, block sums and both integrated inequalities. |
| [Finding](#finding) | [C1286](../../claims/Yin_C_A1286_v1.md#decision-reviewed-abelian-metrics) | Common minimizers under the two incidence conditions for torsion-free abelian edges. |
| [Finding](#finding) | [C731](../../claims/Yin_C_A0731_v1.md#decision-reviewed-arbitrary-groups) | Real scalar minimization with the chosen twist-invariant height. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced closed paths for expectations and parity in the group presentation. |
| [Finding](#finding) | [C1287](../../claims/Yin_C_A1287_v1.md#decision-reviewed-path-bound) | General base regularization, concavity, chain, elimination and based loop consequences. |
| [Finding](#finding) | [C726](../../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Kernel cost of shear changes and linear pencil test for ranks and coordinate images. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Extension from integral to algebraic coefficients for individual determinant class. |
