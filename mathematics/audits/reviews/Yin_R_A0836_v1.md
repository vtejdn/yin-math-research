---
author: Yin
---

# A common invariant density for mixtures of free sums

## Finding

At 2026-12-20T06:24 UTC I completed an initial independent review for Yin as a separate Codex agent with no role in proof development.
I received [C879 v1 as registered at 2026-12-20T06:20 UTC](../../claims/Yin_C_A0879_v1.md#decision-initial), its named inputs, the applicable rules and the human scope.
I read the statement and argument, checked the necessary dependency passages and then compared the corresponding checks of [C874 v2](Yin_R_A0831_v1.md#finding), [C875](Yin_R_A0832_v1.md#finding), [C876](Yin_R_A0833_v1.md#finding) and [C877](Yin_R_A0834_v1.md#finding).
I received no proposer discussion, defense or earlier review of C879.

The argument proves the three-way comparison, the simultaneous construction and uniqueness for a fixed faithful density, and both directions of the one-list formula for every \(0<p<2\).
The product state in the statement uses the same normalized tracial state on the second algebra for orthonormality and for the sum, as in [C876](../../claims/Yin_C_A0876_v1.md#a-test-on-an-arbitrary-family).
This matters because \(\|f^\alpha\otimes I\|_{1/\alpha}=1\) uses the mass of that trace.
The result is a free-probability benchmark within [A0009](../../tasks/Yin_T_A0009_v1.md#contract).
I make no finding on completion of the Task.

### The simplex and the two projection costs

For bounded coefficients, give occurrence \(hi\) the variance \(\mu_{hi}=\lambda_h\).
Its sum over all occurrences is \(m=\sum_h\lambda_h |a^h|\), where \(|a^h|\) here denotes list length.
This is positive even on the boundary.
In [C874 v2](../../claims/Yin_C_A0874_v2.md#the-unique-minimum), replacing the weights and scale by \(\mu/m,mt_j\) leaves the operator under the logarithm and the objective \(h(U,V)+t_j\sum_{h,i}\mu_{hi} b_{hi}(U,V)\) unchanged.
The equal-index circular pairings give the two conditional resolvents in the stated order.
The [traced derivative](../../claims/Yin_C_A0832_v1.md#relative-logarithms) applies on bounded positive invertible paths and the stationary minimum has radial derivative \(\delta_j\).
Testing the two minimizing pairs bounds the slope from both sides, with the same limit by norm continuity even at zero weights.
Thus the [variance derivatives](../../claims/Yin_C_A0876_v1.md#variance-derivatives) give slope
\[
  t_j\sum_i \tau(X_j a_i^h Y_j(a_i^h)^*)-\delta_j
\]
toward vertex \(h\) at scale \(j\).
One maximizer for the entire finite weighted sum therefore gives (6) for every list, with no division by length.

For \(x>0\) the two geometric sums in the scalar defect bound cost at most
\[
   \left((1-2^{-p})^{-1}+(1-2^{p-2})^{-1}\right)x^p.
\]
At zero the summands vanish.
The spectral integral at the chosen mixture is bounded accordingly when \(K\le1\).
Each low spectral projection costs at most \(2\delta_j\) in trace since both defects equal \(\delta_j\).
For their complementary high cuts the meet \(q_j\) satisfies \(X_j,Y_j\ge q_j/2\).
Separate positivity in the two factors gives the Hilbert bound with factor four even when the cuts do not commute.

For the finite set of affiliated entries a common right cutoff makes all the compressions bounded.
Compression cannot increase any singular tail by the norm and rank split in [C875](../../claims/Yin_C_A0875_v1.md#truncation-and-weights).
Intersecting with the original cutoff recovers the estimates for the unbounded entries, adding at most one to the first cost.
Taking tail meets decreases each squared Hilbert norm and multiplies the trace bound by at most \((1-2^{-p})^{-1}\) by subadditivity on joins.

### The extension and the invariant projections

In the [bounded product construction](../../claims/Yin_C_A0875_v1.md#finite-tests) the commuting right action is cyclic, so the trace vector is separating after passage to the von Neumann algebra.
The diagonal inclusion is normal by trace comparison on suprema of projections.
Its extension to affiliated elements preserves singular tails.
Extending the finite chains by zero and identity preserves nesting.
Only a fixed finite set of scales and a fixed list are needed on each ultrafilter tail.
A change of rank at most \(\rho\) changes each singular tail by at most \(\rho\) in either direction and hence the trace of the squared modulus capped at \(R\) by at most \(R\rho\).
Truncating \(a_i\) at \(L\) before forming the product and undoing that truncation after bounded continuous calculus therefore costs at most \(2R N_{a_i}(L)\) per summand, with \(N\) as in C875.
The finite weighted error vanishes for fixed \(R\) before \(R\) increases.
All finite partial sums inherit their bounds, with no uniform truncation assumption over the family.

For the [smoothing in C877](../../claims/Yin_C_A0877_v1.md#restoring-nested-projections) the trace cost forces \(e_j\uparrow I\), so \(v_j\) is injective and equals \(I\) on \(e_j\).
Both projections of a mixed compression are below \(e_{j+\max(l,m)}\).
Convexity of the squared Hilbert norm, followed by lower semicontinuity under convergence in measure, permits summation over the entries of each list.
Reindexing the scale sum costs at most
\[
  \sum_{l,m\ge0} c_l c_m 2^{(2-p)\max(l,m)}
  \le 2\sum_{l\ge0} c_l 2^{(2-p)l}
  =\frac{3}{2(1-2^{-p})},
  \qquad c_l=(3/4)4^{-l}.
\]
Write \(B\) for the resulting uniform bound on the weighted sum of squared norms for a whole list.

The [conditional equation](../../claims/Yin_C_A0875_v1.md#a-conditional-resolvent) with \(\mathcal M^G\subseteq\mathcal B\) and \(q=2\) chooses all \(w_j\) before any list is selected.
The decreasing iterates stay invertible at each finite step.
Raising \(v_j^2\) to a floor \(s^2\) costs at most \(\tau(1_{[0,s)}(v_j))\) in trace norm of the relative resolvent by the inverse identity.
The resulting resolvent is at most \(H_n/s^2\).
Testing against the kernel of the limit and then sending \(s\) to zero proves injectivity.
The resolvents are contractions, so the limit in measure passes through expectation in \(L^2\).
This gives \(E(I-T_j)=\gamma I\) with \(\gamma=1/128\).
The same floor estimate at the limit gives the trace bound of C877 at \(s=1\).

In [C877, (3) and (4)](../../claims/Yin_C_A0877_v1.md#conditional-resolvents-and-moving-tests), the two supports of the high part move by the same \(g\) because \(w_j\) is fixed.
For each support \(d\), cutting \(d T_j d\) at \(1/2\) costs at most \(2\tau(d(I-T_j))\) in rank.
The two retained inverse square roots have product of norms at most two, and the discarded bounded part costs at most \(s\) at threshold \(2s\).
The contraction \(T_j^{1/2} w_j v_j^{-1}\) follows from \(w_j T_j w_j\le v_j^2\).
These estimates justify (4) before averaging, with no expectation identity assumed for the moving supports individually.

Fix the list, a finite scale set and a truncation level \(R\).
For \(z_{ji}=w_j a_i w_j\) let \(S\) be the sum of \(2^{(p-2)j}J_R(z_{ji})\) over these pairs.
For each single \(g\), the sum of the first terms on the right of (4) with those weights is at most \(B\) by invariance of the whole list.
The convex hull argument applies to the finite tuple \(b_R(z_{ji})+b_R(z_{ji}^*)\).
Its least norm vector is fixed, has bounded components by weak-star compactness, and agrees with the expectations by pairing against the fixed algebra.
The same convex combinations thus work for all pairs, and the trace pairings with \(I-T_j\) are continuous on \(L^2(\mathcal B)\).
Polar decomposition gives \(J_R(z_{ji}^*)=J_R(z_{ji})\).
The summed inequality becomes
\[
             S/16\le B+4\gamma S=B+S/32 .
\]
Absorption for finite \(S\) gives \(S\le32 B\) before either limit.
The combinations may depend on the list, but the weights do not.
No extension of the action or invariant mean is needed.
The cut at \(1/16\) costs \(256\) on the trace bound and \(256^2\) on squared Hilbert norms.
Taking the tail meets again costs at most \((1-2^{-p})^{-1}\) on traces alone.

### Inversion and the reverse estimates

The differences of the increasing projections and their bottom intersection partition \(I\).
The inequality \(d_j\le I-p_{j-1}\) gives \(\tau(f_0)\le1+2^p C_p\), hence \(f\ge(1+2^p C_p)^{-1}I\).
The bottom compression vanishes because its squared norm is bounded by \(C_p 2^{(2-p)j}\) for every \(j\).
For each finite maximum index \(j\), the spaces \(d_k L^2(\mathcal M)d_l\) with \(\max(k,l)=j\) are mutually orthogonal subspaces of \(p_j L^2(\mathcal M)p_j\).
This follows from orthogonality on the left and cyclicity on the right.
The squared inverse multiplier is at most \(4\tau(f_0)^{2\alpha}2^{(p-2)j}\) since \(2p\alpha=2-p\).
Summing (4) controls the full Hilbert cost of the list.
Finite block compressions tend to the original affiliated elements in measure, proving (2).
For an arbitrary faithful density the cut of \(f^\alpha\) to \([1/n,n]\) commutes with it, and the compressed Jordan operator has quadratic form at least \(1/n\) times the squared Hilbert norm.
The cuts increase to \(I\), proving uniqueness.
Scaling handles \(0<K<\infty\), and zero free sums force each entry to vanish by common bounded compressions and circular orthogonality.

For \(r=1/\alpha\), the identity \(p/r+p/2=1\) gives the product threshold \(s\).
Integrating the two discarded tails at \(s^{p/r}\) and \(s^{p/2}\) gives one each after normalization, hence the factor \(2^{1/p}\) also when \(r<1\).
Zero factors are immediate.
The sum split at \(s/2\) costs \(2^p\) on moments.
Tensor orthogonality gives exactly the weighted Hilbert cost squared, also for unbounded second factors by truncation.
Applying the product and sum bounds to the two terms in \(J\) bounds quantity 2 by a constant depending only on \(p\) times quantity 3.
Circular systems are included, so the comparisons also hold for infinite values.

For repeated lists the disjoint circular combinations retain precisely the unit pair covariances and vanishing higher cumulants because \(\sum_h\lambda_h=1\).
Equality of singular laws passes through truncation of affiliated entries, hence to the full positive moments.
The row from \(f^\alpha y_i/2\) has squared row operator \(f^\alpha(\sum_i y_i y_i^*)f^\alpha/4\), giving the asserted singular law by polar decomposition.
Taking adjoints gives the column estimate.
Conversely the affiliated row polar decomposition has bounded partial isometry with \(\sum_i v_i v_i^*=s(b)\), the support of \(b\).
Thus the second factor has squared Hilbert norm \(\tau(b^{p/2}s(b)b^{p/2})=\tau(b^p)\).
The first has the same \(r\)-th moment since \(r(1-p/2)=p\).
The product bound therefore gives \(2^{1/p}\|b\|_p\), including the zero row.
Traciality preserves orthonormality under adjoints for the column, and the two-term sum bound introduces only a \(p\)-dependent constant.
This covers every decomposition of finite cost and hence the infimum.

### Source coverage

The indicated sources suffice at their actual uses.
I accept the [NS06 circular normalization](../literature/NS06/Yin_U003.md#inspected-passages), the [FK86 finite-trace measure topology](../literature/FK86/Yin_U001.md#measure-topology-interface) and [BHL21 with its sequential scope](../literature/BHL21/Yin_U001.md#separability-in-the-applications) at their recorded scope.
The relevant truncations, iterates and limits lie in countably generated subalgebras, independently of the size of the original family.
I checked the [tracial GNS construction](../../claims/Yin_C_A0844_v1.md#which-germs-occur), the [inversion estimate](../../claims/Yin_C_A0869_v1.md#error-of-the-disk-cut) and [AP18, Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=146).
The theorem applies to both inclusions of the fixed von Neumann algebra with the restricted tracial state, and uniqueness identifies the two expectations on \(\mathcal M\).

In [PR17 v5, (0.1) and (0.2)](../../literature/pdf/PR17--arxiv-v5.pdf#page=2) the row and column split agrees with (3) after exchanging the two summand names.
[Theorem 3.3, (3.2) and Remark 3.4](../../literature/pdf/PR17--arxiv-v5.pdf#page=15) concern an averaged Hilbert cost and the limitation of one operator convexity argument below one.
They serve as context only.
The single invariant density here follows from the mixture hypothesis.
I did not re-audit the original source proofs or assess priority.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C879 statement](../../claims/Yin_C_A0879_v1.md#statement) | All three quantities for arbitrary invariant families and all stated exponents, uniform constants, the lower bound, uniqueness and the one-list formula. |
| [Finding](#finding) | [C879 argument](../../claims/Yin_C_A0879_v1.md#argument) | Whole proof including (4) through (6), the tracial extension, simultaneous list estimates, invariant descent, block inversion, product and sum estimates and both one-list directions. |
| [Finding](#finding) | [C876](../../claims/Yin_C_A0876_v1.md#decision-reviewed-random-tests) | Free derivatives up to the boundary, orthonormal tensor products and repetition of circular sums. |
| [Finding](#finding) | [C874 v2](../../claims/Yin_C_A0874_v2.md#decision-reviewed-free-mixtures) | Conditional resolvents, the positive-scale minimum and its slopes under the occurrence weights. |
| [Finding](#finding) | [C875](../../claims/Yin_C_A0875_v1.md#decision-reviewed-weight-descent) | Rank and norm truncations, simultaneous finite tests, conditional equation and the two support cuts. |
| [Finding](#finding) | [C877](../../claims/Yin_C_A0877_v1.md#decision-reviewed-equivariant-cuts) | Smoothing, moving tests, common convex combinations, absorption and nested cuts at moment exponent two. |
| [Finding](#finding) | [PR17](../literature/PR17/readme.md#yin) | Context of the row and column comparison and the averaged density question. |
