---
author: Yin
---

# Independent review of spread with both orientations of eliminated columns

## Finding

At 2026-12-15T17:21 UTC I checked the [statement](../../claims/Yin_C_F0419_v1.md#statement) and the entire argument through [compatibility](../../claims/Yin_C_F0419_v1.md#compatibility) in the 2026-12-15T17:17 candidate as an isolated Codex reviewer for Yin.
I took no part in development and used the candidate, the Task scope, the necessary mathematical inputs below and the applicable rules, without earlier review conclusions, development discussion or proposer defenses.
I find the implication and the asserted compatibility proved at their stated scopes.
This is an intermediate result for [F0012](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
It gives high-probability spread at each fixed choice of the width, source and deletion bounds, diagonal bounds and exponents.
It does not settle convergence of the Brown measures or complete the Task.

### Direction law and uniformity

I checked the source and its applicability directly in Bai, Cui and Hu, *A revisit of the circular law*, arXiv:2408.13490v2, [p. 9, (4.8)](../../literature/pdf/BCH24--arxiv-v2.pdf#page=9).
I accept the stated inequality for independent complex variables, with the supremum over translations and positive disk radius.
I checked the reduction to a real component on that page without reauditing the underlying real concentration theorem.
The citations suffice for the new argument.
The earlier project estimates were checked at their uses below, without a new review of all their antecedents.

After conditioning on the independent specifications, each fixed row off \(F\) uses one variable \(aX+b\bar X\) per edge and color.
Its copy difference is \(r(a\theta+b\bar\theta)\) with \(r=|\Delta|\).
At good positions the difference has second moment \(2/n\), the upper cutoff costs \(o(1/n)\) uniformly by independence and the entry tail bound, and the lower cutoff costs at most \(n^{-2}\).
For \(r\le2\eta_n\) and \(s=|a\theta+b\bar\theta|^2\),
\[
     \min(1,r^2s/u^2)\ \ge\ r^2\min(1,s)/(u^2+4\eta_n^2).
\]
This gives (5), with a vacuous bound at zero energy, even for a direction law supported on one line.

For a fixed choice of high-energy rows \(B\subset A\setminus F\), distinct rows use disjoint unordered edges.
The relaxed tests admit a countable witness by continuity.
Conditional on its original data, the witness has at most \(|B|/4\) expected copied successes at the enlarged square threshold, using disk radius \(2\sqrt2 c_\alpha\sqrt{h/n}\).
After symmetrization a pattern with at most \(2|B|\) successes covers every original slot with probability at most \((2/(L+1))^{|B|}\).
Counting only the output patterns is valid since energy was needed solely for the conditional expectation.
The positive thresholds permit contraction of all coordinates together, including the translation.
The cost \(2^{\eta n}\) is absorbed by choosing \(L\) in terms of \(\alpha\) alone.
At fixed \(p,\eta\) the remaining logarithmic cost divided by \(n\) can be made arbitrarily small with \(\theta\).
For the whole complement the corresponding bound is \(O_{g,L}(\theta_0\log(1/\theta_0))+o(1)\), including the choices of \(F,T,h\), since only \(T\) needs the additional coefficients and \(p\theta\le\theta_0\).

### Combining tests and choosing the sets

Normalize each violation by its positive order statistic.
Every selected site is new to its own witness, so for some color its own Gaussian contribution to the directional coefficient has variance at least \(1/g\) for every unit direction.
The other witnesses contribute independent centered Gaussians, even when later eliminated sets contain that site.
The expected truncated square is therefore at least \(e^{-g}\) by testing modulus at least one.
Of the \(m/4\) or more distinct selected sites only \(o(n)\) can fail the cutoff in each good row at fixed \(\theta\).
The expectation and upper bound \(6gm\) give the required positive probability of many high-energy rows without independence between these rows in the Gaussian experiment.

On the final exterior the sum of the two expected squared norms is at most \(5c_\eta m\) by nesting and independence between witnesses.
Take \(c'_\eta\) small enough for clipped leakage and the lower bound on the surviving squared output, then \(c_\eta\) small enough for Markov's inequality.
Deleting the \(o(n)\) coordinate exceptions still leaves a fixed multiple of \(\eta n\) detections of order \(\sqrt{m/n}\).
This contradicts the exterior bound.
The single-witness argument at \(h=l\ge m\) uses the full complement and allows constants independent of the reserved fraction and \(p\).

Testing (7) on the reserved rows needs only \(P_p\cap A\) and the indicated restricted columns.
The quantifier over all finite widths reduces to countably many dense tests, so the first admissible set is measurable in the specified data.
The tuple is unnecessary as a separate input, although the permitted specifications need not be independent of the tuple.
The successive ranges can impose all the stated rates at fixed \(p,\eta,\theta\) before advancing, including any prescribed divergent upper bound on \(p_n\).
The dimension bound follows from \(\dim\mathcal L_p+|P_p|+2gp|T|\) and \(p\theta\to0\).

### Projection, normalization and conditioning

For fixed erasures \(F\), \(T\subset F\) and cross group disjoint from \(F\), both orientations of each added column on old rows are known from the old principal arrays.
Removing these ranges costs at most \(2qdgp_n|T|=o(n)\) ranks on the size event.
The projection still annihilates the old plane image and high left singular spaces, so the drift bound and linear covariance rank margin survive.
The additional choices of \(T\) cost \(\exp(o(n))\) against a fixed exponential margin.
The comparison never conditions on the event selecting \(F,T\) or on the unrevealed part of \(P\).
Thus the erasure tolerance remains independent of the eventual fixed cap.

The compact joint kernel bound applies to the tuple and its adjoint.
The tested rows in \(A\setminus F\) avoid the missing sites and the sources.
For the larger tests one adds \(O\setminus I\) and the sources to \(J\) at bounded cost.
The logarithm of the iteration loss is \(O((1+c_\eta^{-1})\log n)=o(n)\) for each unit column combination.
The residual square is exponentially smaller than the resulting tail bound, so every allowed retained Gram matrix has minimum eigenvalue at least \(e^{-o(n)}\).
For the minimizing erasure, the full test at \(h_0\) bounds the smallest squared block norm in \(H\) by \(O(d/h_0)\).
Each determinant swap transfers that bound to the retained site, giving a fixed cap and squared diagonal error \(O(\epsilon_n)\).
Since \(Z_i=Y_i R^{1/2}\), the functional on \(Y_i\) is represented by \(C_0 R^{1/2}\), whose Hilbert--Schmidt norm is at least \(e^{-o(n)}\).
This leaves the claimed threshold for every fixed \(b>0\), even after discarding \(A\).
Adjunction preserves the arrays and the allowed outputs.
For a common physical conjugation \(X_j\mapsto QX_jQ^*\), pulling back by \(Q^*\) adds the factors \(D_h\bar Q^2\) on conjugate columns and the spaces \(Q^*\mathcal L_p\).
Finite unions of the specifications and finite sums of the spaces preserve the fixed-stage bounds.

Finally the prefix hypothesis fixes \(T\) before exposing any edge internal to \(A^c\).
Revealing the additional edges meeting \(T\) therefore leaves the internal edges of \(O\setminus A\) independent with their original laws.
Both exterior estimates apply with the extra terms zero, and the slow choices also give \((1+c_\eta^{-1})m/n=o(1)\) for summation.
This preserves the original restoration counts, including the bounded enlarged matrix and the tests made on the full old equations before conditioning on the chosen sites.
The bordered minors use the same level-independent exceptional set of size \(o_{\mathbb P}(n)\) at both levels.
These applications retain the original correction ranges, revelation rules, coefficient independence and level independence where required.
The unrestricted choice of \(U\) belongs only to the spread implication.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Allowed outputs](../../claims/Yin_C_F0419_v1.md#statement) | All stated quantifiers, common sets, matrix and adjoint, and compatibility limits. |
| [Finding](#finding) | [Directional comparison](../../claims/Yin_C_F0419_v1.md#direction) | Complete argument beginning with (4)–(6), including both uniform estimates and the following steps. |
| [Finding](#finding) | [Exterior tests](../../claims/Yin_C_F0419_v1.md#exterior) | Gaussian combination, clipping, selection and full complement. |
| [Finding](#finding) | [Frames](../../claims/Yin_C_F0419_v1.md#frames) | Slow choices, projection, recursion, swaps, cap and return. |
| [Finding](#finding) | [Compatibility](../../claims/Yin_C_F0419_v1.md#compatibility) | Earlier tests under their original additional assumptions. |
| [Finding](#finding) | [Input model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, Hermitian reflection, second moments and (L-off). |
| [Finding](#finding) | [BCH24 v2](../../literature/pdf/BCH24--arxiv-v2.pdf#page=9) | Equation (4.8), translation, complex variables and difference truncation. |
| [Finding](#finding) | [Good rows](../../claims/Yin_C_F0398_v1.md#proof) | Tail and row cutoffs at a common deterministic rate. |
| [Finding](#finding) | [Weighted law](../../claims/Yin_C_F0405_v1.md#signs) | Difference measure and its normalizing mass. |
| [Finding](#finding) | [Copied tests](../../claims/Yin_C_F0401_v1.md#linear) | Independent row permutations and linear pattern count. |
| [Finding](#finding) | [Clipping](../../claims/Yin_C_F0399_v1.md#proof) | Uniform leakage for all ordinary exterior inputs. |
| [Finding](#finding) | [Ordinary elimination](../../claims/Yin_C_F0416_v1.md#statement) | Range, diagonal, revelation and deletion conditions. |
| [Finding](#finding) | [Exterior scales](../../claims/Yin_C_F0416_v1.md#choice) | Disjoint sets, size bounds and full complement. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_F0416_v1.md#visibility) | Exponents, joint kernel and summable loss. |
| [Finding](#finding) | [Whitening](../../claims/Yin_C_F0416_v1.md#joint) | Gram determinant minimum and cap. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_F0416_v1.md#deletion) | Conditional law and original reverse lists. |
| [Finding](#finding) | [Rectangular estimate](../../claims/Yin_C_F0411_v1.md#flat) | Uniform cap-independent tolerances and old projection. |
| [Finding](#finding) | [Amplification](../../claims/Yin_C_F0404_v1.md#flat) | Rank margin at fixed width. |
| [Finding](#finding) | [Old image](../../claims/Yin_C_F0399_v1.md#flat) | Drift and high singular directions after projection. |
| [Finding](#finding) | [Cross rows](../../claims/Yin_C_F0399_v1.md#cross) | Covariance, independence and exponential margin. |
| [Finding](#finding) | [Enlargement](../../claims/Yin_C_F0417_v1.md#statement) | Original restrictions for the second and first indices. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0417_v1.md#restore) | Frozen data, deterministic lists and available positions. |
| [Finding](#finding) | [Signed test](../../claims/Yin_C_F0417_v1.md#signed) | Old equations, coefficient independence and timing of tests. |
| [Finding](#finding) | [Two levels](../../claims/Yin_C_F0418_v1.md#statement) | Common construction independent of the levels. |
| [Finding](#finding) | [Block comparison](../../claims/Yin_C_F0418_v1.md#singular) | Ordinary diagonal bounds, correction and size. |
| [Finding](#finding) | [Bordered minors](../../claims/Yin_C_F0418_v1.md#coefficient) | Dependence on exceptional size and choice before the levels. |
| [Finding](#finding) | [First-index uses](../../claims/Yin_C_F0418_v1.md#last) | Original signed and scalar tests with the same sites. |
