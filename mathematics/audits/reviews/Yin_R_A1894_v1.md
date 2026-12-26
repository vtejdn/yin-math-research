---
author: Yin
---

# Independent review of simultaneous approximation on finite unions of cosets

## Finding

At 2026-12-26T09:04 UTC I independently reviewed for Yin the entire [C1928 v1 candidate](../../claims/Yin_C_A1928_v1.md#decision-initial) dated 2026-12-26T09:00 UTC.
I was a separate agent with no role in developing the argument.
I formed my mathematical judgment from the fixed statement and argument, the relevant Task contracts and the necessary mathematical inputs before consulting the selected decisions and review findings for the dependencies.
I received no development discussion, proposed defense or prior verdict on C1928.

The proof establishes (1) with a single correction for every positive scale, (2) and the stated rank, power, logarithmic and rectangular estimates.
The uniform logarithmic estimate for a family controls the corrected moments by the corresponding right sides, so a uniform bound requires uniform control of those right sides.
I found no unresolved mathematical or source dependency at this scope.
This is an intermediate result for [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract), [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract).
It decides none of their full contracts.

### Scale comparisons and the commuting involutions

The right cosets carry copies of the subgroup's left regular representation, with the identity vector in the original copy.
This gives the same spectral laws for affiliated operators, including those embedded into the auxiliary group, by the inclusion checked in [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring).
No division-ring assumption enters this step.
I accept the recorded [FK86, §§1.2, 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) interface for closed affiliated operations and convergence in measure under a finite trace.
Intersecting low right cuts costs at most the sum of their complementary traces, by equality of the support traces of \((1-e)f\) and its adjoint for projections \(e,f\).
The resulting cut meets the strict high space of the sum trivially.
Integrating the tail comparison at \(t\sqrt v\) and using \(D_{t/m}\le m^2D_t\) gives the first bound of (3).
Intersecting instead with a perturbation's kernel gives the second.
Left contractions preserve the low cut bound, and adjoints give the right contraction bound by polar decomposition.
The inequalities
\[
  \min(1,s^2) F_X(s)\le D_1(X)\le s^2\tau(1)+F_X(s)
\]
identify convergence at zero with the prescribed measure topology.

Conjugation by \(g\in G\) moves the base lamp to \(gH_{a i_a}\), so (4) follows from equality of the two lamp labels.
All left multipliers commute among themselves, as do the right multipliers.
A subgroup affiliate commutes with the lamp fixed by that subgroup, by spectral truncation.
Thus \(R_a\) annihilates each summand of its list.
Each monomial of \(\prod_a(1-R_a)\) contains a choice of one \(\Pi_{a i_a}\) from every list.
The corresponding \(T_I\) fixes its range, proving (5) even with repeated slots.
Expanding the complement gives a finite sum of translates of \(R_a X\) with counts and coefficients controlled by the length vector.
Applying (3) after substituting \(R_a(X-V_a)\) allows an independent infimum per list at the current scale.

### Empty tuples

Every term remaining after omission of \(1-T_I\) uses only \(G\) and other tuple coordinates.
For \(x\in A\) projecting to \(g\), the tuple-\(I\) coordinates of \(u x v^{-1}\) cancel exactly when \(g\) belongs to all the selected cosets.
For an empty intersection, \(A\) and \(uAv^{-1}\) are therefore disjoint, as are their inverses.
The two matrix expectations act as entrywise Fourier restrictions to sets of labels, by the [tracial projection theorem](../literature/AP18/readme.md#expectation-as-orthogonal-projection) and conjugation by the diagonal unitary.
Their products in either order coincide and send bounded matrices into the intersection while fixing it.
By density this is the orthogonal projection onto the intersection's trace square space.
For vectors in the respective ranges of the two projections, inserting their product in the inner product gives exactly the orthogonality identity of C1310 v2.
The coordinate projections are central in the block diagonal intersection, so affiliated corrections there also have zero off-diagonal entries.

I checked the single-scale part of [C1310 v2 (2)](../../claims/Yin_C_A1310_v2.md#statement) through its multiplier removal and truncation, covered by [R1263](Yin_R_A1263_v1.md#finding).
Its near-minimum estimate bounds the overlaps by \(4\epsilon D+O(\sqrt\delta)\).
The zero-sum mean shifts and the trace logarithm tangent give absorption for fixed small \(\epsilon\).
Testing the quadratic functional at \(H=b(1+A)^{-1}\) bounds its minimum at \((1+T)^{-1}\) from above and removes the multiplier.
Right truncation changes each cost by at most the discarded trace uniformly in those shifts.
Even the resulting infimum estimate suffices here, including when the sum vanishes, since compressing the first shifted term always recovers \(Y\).
Normalizing the matrix trace and multiplying back by two preserves the inequality.
The clipped square is between the cost of C1310 and twice that cost, giving (7).
Removing empty tuples one at a time is valid in any order, including when (8) leaves the identity and \(B=0\).

### The finite Fourier space

On \(g\notin F\), every remaining tuple contributes a nonzero change in its own coordinates.
All \(n\) subsets thus give different elements above \(g\), while one factor kills each \(g\in F\).
This proves (9) by orthogonality and continuity in \(L^2\).
For \(S\ne S'\), the projection to \(G\) maps \(G_S\cap G_{S'}\) injectively into the stabilizer of \(v_S^{-1}v_{S'}\).
A tuple in their symmetric difference forces membership in every selected subgroup, whose intersection is a translate of the corresponding nonempty \(F_I\).
Consequently at most \(l\) Fourier labels contribute to each projection inner product, each by at most \(p^2\).

I rechecked the join calculation of [C581 (9)](../../claims/Yin_C_A0581_v1.md#traces-of-intersections-of-large-spectral-subspaces), covered by [R526](Yin_R_A0526_v1.md#finding).
The trace of \((A-J)^2\) is at most the sum of the ordered cross terms of \(A^2\), and \(2A+(A-J)^2-J=A^2\).
Compression by \(P\) and the cost \(y\) of the additional join yield the last bound of (10).
On \(1-Q\), subtracting the other \(n-1\) terms from the sum costs at most \(nt\).
For the polar decomposition \(W=V|W|\), the left multiplier \(R|W|^\dagger V^*\) has norm at most \(1/(2nt)\) and gives \(R(1-Q)R\le R/4\).
This proves the first inequality of (10) without commuting the projections.

For \(W=X-B\) the discarded trace \(h\) is therefore bounded by \(C(D_t(W)^2+b_t)\).
The discarded translates cost at most \(nh\) in rank.
The norm bound \(2n^2t\) for the remaining sum converts its clipped square to the full square with factor \(4n^4\), divided by \(n\) in (9).
Using \(B+P_FW_0\) and paying \(h\) for the original discard proves (11) upon taking the infimum.
The two-sided scale comparison survives this infimum and gives continuity.
At a crossing \(d_s=1/(2C_0)\), (11) requires \(b_s\ge1/(4C_0^2)\).
Decay at infinity and monotonicity of \(b_s\) therefore select the small branch whenever \(b_t\) is below that threshold.

### Simultaneous choice and consequences

A nonzero \(A\in\mathbb C[F]\) has tail mass at least \(3/(4l)\) above \(\|A\|_2/2\), since the lower part contributes at most a quarter of its squared norm and \(\|A\|^2\le l\|A\|_2^2\).
Two sufficiently good candidates at scale \(t\) consequently differ by at most \(4t\) in trace square norm.
A minimizing sequence with small infimum has a bounded tail in finite dimension.
Norm perturbations squeeze singular tails at every continuity point, giving continuity of \(D_t\) by bounded convergence and hence attainment.
This covers \(b_t=0\) by faithfulness.

For positive small \(b_t\), the cutoff \(K t\sqrt{b_t}\le t\) gives tail mass at most \(C_1/K^2\) for the minimizing residual.
The sum of two such bounds is strictly below \(3/(4l)\).
Applying the difference test and monotonicity of \(t^2 b_t\) gives (12).
The small-\(b_t\) range is a closed ray relative to \((0,\infty)\).
Its least point supplies the correction if present, and otherwise (12) is Cauchy at zero since \(b_t\le1\).
In both cases the squared error of the correction divided by \(t^2\) is at most \(16K^2 b_t\) on the ray.
Outside it \(D_t\le1\) suffices.
Combining with (6) and (8) proves (1), and faithfulness at one scale and membership of every label of \(F\) in every list give (2).

Fixing the approximants before taking limits avoids interchanging a limit with an infimum.
Monotone convergence gives rank at zero and the second moment after multiplication by \(t^2\) at infinity.
For \(0<p<2\) the scalar integral is \(x^p(1/p+1/(2-p))\).
The logarithmic integral in the argument is comparable on both sides of \(x=t\) to \(\log(1+x^2/t^2)\).
Nonnegative integration followed by separate infima proves the bounds also for infinite moments.
At scale one adding an individual bounded correction preserves finiteness by (3).
For bounded length vectors and bounded \(l\), the comparison constant is uniform.
Individual finiteness alone cannot bound the family, as \(X_N=N e\) on a two-element group with two disjoint singleton lists has finite moments at each \(N\) but no nonzero allowed correction.
Conversely \(X_N=N g\) for \(g\in F\) has zero list errors and unbounded uncorrected logarithmic moments.
For rectangles, adjoining zeros preserves positive singular tails under summed traces.
Each entry is a compression, and reassembling the corrected entries by (3) uses only a size factor with the same matrix approximants throughout.

I used the recorded source inspections for FK86 and for the tracial spectral calculus and expectation in [AP18](../literature/AP18/readme.md#central-spectral-variables), without re-auditing the original foundations.
The numerator identity in C1926 supplies motivation only.
Expanding \(uPu^*\) gives terms \(g h^{-1}(h P h^{-1})\) up to scalar coefficients for \(g,h\) in the support of \(u\), with the other list obtained from \(\alpha(u)\) and \(\beta(P)\).
No finiteness of the common part follows from this expansion alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1928_v1.md#decision-initial) | Fixed selection of 2026-12-26T09:00 UTC and its input roles. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1928_v1.md#statement) | All finite lists, finite or empty common part, one correction, measure closure, rank, powers, logarithms, family bounds and fixed rectangles. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1928_v1.md#argument) | Whole proof through (3)–(12), including empty tuples, minimizer selection, limits, independent infima and matrix assembly. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Right-coset inclusion, affiliated operations and preservation of spectral laws. |
| [Finding](#finding) | [C1310 v2](../../claims/Yin_C_A1310_v2.md#decision-reviewed-conditional-tails) | The single-scale two-term estimate under tracial orthogonality, applied to two upper right entries over a block diagonal common algebra. |
| [Finding](#finding) | [C581 v1](../../claims/Yin_C_A0581_v1.md#decision-reviewed-coset-sums) | Pairwise projection overlaps and join inequality, recalculated for the remaining translates. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite-trace affiliated operations and projection neighborhoods for convergence in measure. |
| [Finding](#finding) | [C1926 v1](../../claims/Yin_C_A1926_v1.md#the-group-ring-numerator) | Motivating pair of coset lists in (6) only. |
