---
author: Yin
---

# Independent review of determinant prices for a free quotient

## Finding

At 2026-12-29T15:50 UTC I found the full equivalence in [C2369](../../claims/Yin_C_A2369_v1.md#statement), its optimal common price and (5) proved at the stated scope.
I reviewed the proposal through its initial decision, Git blob `8463c87d571562874b95f5d64f4d8ac64b708769`, as an isolated agent outside proof development.
I read the statement and argument with their fixed inputs and the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract), without development dialogue, author defenses or prior findings on the proposal.

**Necessity.**
The circuit infimum is finite by generation, respects adjoints by accumulating all contributions before each reversed gate and bounds the loss by (3), even if no circuit attains it.
Thus C2356 applies on the whole group, and restriction along the trace-preserving subgroup inclusion costs at most \(p\).
In (6) vanishing of the pairs above \(i\) forces their \(x_j=0\) and their \(y_j=-U\sum_{k\le i}x_k\), admissible by nesting.
This gives successive images \(UV_i,L_i\), with the latter obtained after setting \(z_i=0\).
On each orthogonal difference, if the first active \(x\) has index \(r\), either \(y_r\) is active and all active \(x\)'s are retained, or \(y_r=0\) and only \(x_r\) is dropped.
In the second case the differences starting at \(r\) recover the \(y\)'s before the last sum recovers \(x_r\).
In the first case that sum recovers \(y_l\) first.
These integer inverses give logarithm zero, including the last interval alone.
By triangularity along the successive kernels the coordinate projection logarithms sum to \(\mathcal P(P_ZP_Y)\).
Composing with (6) therefore cancels all logarithms and charges the single \(n\)-coordinate transport once.
The selected increments give (4), and the vanishing endpoint difference equates positive and negative variation.
Transporting the flag by \(\alpha_s\) reverses the signs for the inverse test.

**Comparison in rank.**
For \(h\circ\alpha_s\) the price is \(p(\alpha_s T)\), so scalar maps still cost zero.
This suffices for the submodularity, unique rank limits and block splitting used from C2356 and C2352.
For a fixed \(T\), rank convergence preserves the limiting kernel trace and the bounded moments of the restricted Gram matrices.
Truncating the logarithm below and correcting for the kernel gives upper semicontinuity of the omitted-zero logarithm, so (2) passes to trials realizing the lower semicontinuous height in rank.
Coordinate projections give the reverse of the direct-sum inequality obtained by approximating the summands separately.
The functions \(a,b\) need only be defined on the original trials.
Joining a trial for \(q\) to each near minimizer in turn costs at most its error by submodularity and monotonicity of the corresponding correction.
At a common differentiability point the resulting dimensions tend to \(q'\) by the two difference quotients.
Rank continuity of joins gives \(q'(t)\ge d(S_h(t)+S_{h'}(t))\) in the limit.
Integration gives (7) with a single \(2nc_s\) loss since \(q(0)\ge j_h(0)-2nc_s\) and \(q(L)\le0\).

**Metric and angles.**
The metric changes in C692 act by bounded isomorphisms on the kernel and quotient, so the transformed ranges need only be in the ambient von Neumann algebra.
For addition the signed diagonal kernel contributes at least \(J_h(U\cap V)+d(U\cap V)\log 2\) by projection to its first coordinate.
The same dimension term occurs in twice the logarithm of addition.
Eliminating the identity on the remaining second summand leaves precisely the angular projection in (9), of finite logarithm by (2) and the bounded metric changes.
This gives the sign and factor two in (9).

Each \(B_i\) lies in one full matrix block, and the diagonal projections from the successive differences of \(W_i[C]\) are injective with dense range because \(W_i\cap V_{i-1}=W_{i-1}\).
Their finite logarithms add on supports.
In (10) the unchanged blocks cancel, so the old minimizing block bounds the increment below by \(-t_i d(W_i\ominus W_{i-1})\).
Summation by parts leaves the lower endpoint \(u d(W)\) and the integral of the decreasing intersection dimensions.
For \(Q=P_{S_*[C]}-P_B\) the two complementary projections in the argument have target Grams \(I-D^*D\) and \(I-DD^*\).
The equal nonzero spectral laws of \(D^*D,DD^*\) transfer absence of a kernel on the targets and equality of logarithms, and equality of domain and target traces gives injectivity on \(Q\).
Thus restriction adds exactly the angular term already controlled by (10).
Since \(\mathbb E_{\mathcal B}(Y^{-1})=I\), the complementary compression of \(Y^{-1}\) has nonpositive trace logarithm, justifying the Schur lower bound.
After (2) the endpoint error is \(u\,r(TP_{S_*})\), bounded in absolute value by \(|u|n\), giving (8) without a further constant.

**Stack and elimination.**
Centered block paths change labels at each step.
Deleting identity labels in the quotient leaves equal signs across each deletion, so every path using the second algebra has nontrivial grade.
This verifies the freeness needed in C1287 (3).
Conjugating back from \(T_1\) transports both metric and trials and keeps the charge \(p(T_1)\).
The rank sum dominates the intersection dimension minus the full nullity \(\nu\).
Hence (7) cancels \(\ell(C)\), and adding \(L\nu\) cancels just the regularized kernel term.
The remaining limit is \(2\mathcal P_G(Z)\), giving exactly (11).
Each forward or inverse wire uses one paid column with an invertible auxiliary pivot of logarithm zero.
The two circuits per copy cost at most \(2a\) by scalar wiring and (1).
The shift on the original coordinates leaves the eliminating shear bounds independent of \(l\).
C769 gives fixed nullity even for singular \(B\), so C726 costs only \(O(1)\) against \(2l\mathcal P_G(B)\), proving (3).

At \(p=0\) pointwise compactness and the supremum of continuous flag tests give the stated extended minimum, including the empty basis convention.
Zero variation gives invariance by the flag through any one subspace, agreeing with C677.
Invariance also permits all free words at zero cost for general \(p\), leaving only the concatenated row charge in (5).
I found no missing source input at these interfaces.
I used the recorded HS07 evidence and the fixed results below without re-auditing their full proofs or original publications.
This review covers the criterion for free quotients and does not establish completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2369_v1.md#statement) | Both directions for all indicated prices and bases, inverse test, extended minimum and row bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2369_v1.md#argument) | Whole proof from the one-transport test through (7)–(11) and elimination, including singular matrices. |
| [Finding](#finding) | [C2356](../../claims/Yin_C_A2356_v1.md#decision-reviewed-iterated-cost) | Circuit cost, height existence and metric arguments with scalar maps free. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Compactness at zero cost, scalar inequalities and restriction to the subgroup. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Polar identifications, composition on supports and triangular additivity. |
| [Finding](#finding) | [C2352](../../claims/Yin_C_A2352_v1.md#decision-reviewed-twisted-metrics) | Rank minimizers, lower semicontinuous height, nesting and block decomposition at the scope used in C2356. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity of supports, joins and intersections. |
| [Finding](#finding) | [C692](../../claims/Yin_C_A0692_v1.md#decision-reviewed-entropy-bound) | Kernel and quotient metric calculation in (7) for bounded invertible metric changes. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring, finite inverse tails and multiplicativity on identified supports. |
| [Finding](#finding) | [HS07 triangular formula](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular pivots and inherited corner traces. |
| [Finding](#finding) | [C1287](../../claims/Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Regularized sum identity (3) over a general von Neumann base. |
| [Finding](#finding) | [C769](../../claims/Yin_C_A0769_v1.md#decision-reviewed-pencil-height) | Adjoint computation, chain logarithm and nullity independent of length. |
| [Finding](#finding) | [C726](../../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Two bounded shear errors controlled by nullity in (4). |
| [Finding](#finding) | [C677](../../claims/Yin_C_A0677_v1.md#decision-reviewed-free-quotient) | Agreement of the zero-price specialization with the invariant height criterion. |
