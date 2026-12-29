---
author: Yin
---

# Independent review of the iterated determinant bound for graph circuits

## Finding

At 2026-12-29T15:14 UTC I found the full statement of [C2356 v1](../../claims/Yin_C_A2356_v1.md#statement) proved by the submitted argument through its [initial decision](../../claims/Yin_C_A2356_v1.md#decision-initial), Git blob `4259c55999fcd4f17542e7c06a2edd713d0bd664`.
I reviewed it as a separate agent with no role in its development.
I read the proposal, checked its fixed mathematical inputs at the uses below and compared its scope with the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
I received no development discussion, defense or earlier review of this argument.

### Prices and restrictions

Free integer coordinate matrices permit duplication, addition, selection and permutation, so a sum costs at most the sum of its prices by factoring through a direct sum.
For the padded common space, \(L\) uses the \(T_i\) once each, and \(N\) copies the kernel coordinates isometrically on the kernel of \(L\) there.
The image of that kernel under \(N\) is the orthogonal complement of the image of the restriction of \(L\) in the common space.
Thus C675 applies at the step separating degrees, including when either summand is zero.
Its Laurent inverse and finite section identities up to the sign test need only the two logarithmic tails on the regular closure, supplied by C516 from the finiteness in (1).

For fixed \(s\) the section of each factor costs at most \(m\sum_i p(T_i)\), since the truncated shift of \(N\) is scalar.
The two off-diagonal blocks of the compression cost at most \(2mp(D)\) together before any deletion of zero summands.
Writing \(C_0\) for the selector on its initial support in \(\ker D\), I obtain after division by \(m\) and passage to the limit
\[
  s\sum_i\big(\mathcal P(T_iP_{W_i})+p(T_i)\big)
  \ge -2\mathcal P(D)-2\mathcal P(C_0)-2p(D).
\]
The right side is independent of \(s\), so no uniform bound on the inverse delays as \(s\) grows is needed.
This excludes every negative cancellation from finite elimination, since clearing denominators concerns the integer coefficients of the height variables alone.
Normalization by dimension preserves the inequalities.
The map \([I,T^*]\) and the projection from its kernel cost at most \(p(T)\) together, and the graph logarithms cancel as in C676.
The scalar submodularity argument therefore gives nonnegativity after symmetrization.
The two tests on \(D\) and the selector give finite bounds separately for each height coordinate, sufficient for product compactness.
These checks use neither a finite generating set nor a circuit representation of the given price.

### Invariance and integration

Each finite subgroup fixes an averaged height, and compactness and local finiteness give a common fixed height.
Applying (4) to a zero-price diagonal translation and its inverse gives equality of heights under translation, which conjugates the projection by that diagonal.
Thus the height is invariant under all of \(\Lambda\).
Uniqueness at differentiability parameters then forces constant Fourier coefficients on the stabilizer orbits, hence zero off \(A_e\) by square summability.

In C2352 the metric submodularity and the block comparison use only free scalar maps.
The dimension formula and submodularity still force the same rank limit for all minimizing sequences at each differentiability point.
In passing (4) to the rank closure, the kernels and images vary continuously in rank, and the omitted-zero logarithm is upper semicontinuous for the uniformly bounded \(TP_W\).
Indeed truncating the logarithm from below gives continuous integrals after correcting for the mass at zero, which converges by rank convergence.
Taking the infimum over these truncations gives the required direction.
The constant \(p(T)\) is unchanged.

The estimate for a trial \(W\) by integration of its restricted infimum uses only submodularity and nesting.
For a differentiability parameter \(u<0\) take \(W=S_u\cap\ker T\).
The Schur complement bound for the logarithmic gain uses (4) once on \(S_u\), so the loss is \(2p(T)\).
Since \(W\cap S_t=S_t\cap\ker T\) for \(t>0\), letting \(u\) tend to zero leaves the integral of the ranks with that single loss.
There is no need for a minimizing projection at zero or for invariance under finite twists.

### Graph and circuit

The incidence equalities preserve the edge relations, and the two inverse images in (2) prevent every new reduction at an immediate return, including the two incidences of a loop.
The reduced path rule and vertex injectivity give the embedding, which preserves the trace moments and hence the singular measures.
Only finitely many paths enter any word test, even for an infinite graph.
In the larger graph the two endpoint metrics on a shared block agree under transport, and the Fourier support just checked makes their limiting projections common.
The alternating centered products and the tangent inequality in C2354 v2 precede all uses of a vertex determinant estimate.
Each local block now loses \(2p(T_j)\) once in that estimate.
The private metrics still give full projections below \(-\log s\), so the stacked rank bound cancels the private logarithms unchanged.
The shared correction uses \(0\le s c^{-1}\le I\) in the notation of C2354 and the bounded limit \(s(Z^*Z+sI)^{-1}\to P\), giving (6).
With no shared inputs the blocks separate directly.

An identity contribution in a closed Gram moment loses crossings in pairs under reduction, so the two lifts give twice the singular measure, including the kernel mass.
In the reverse computation all uses of an output contribute by local addition before its adjoint operation.
At each shift level the two forward computations and the two adjoints use each original operation four times in total.
Assigning a separate variable to every operation output makes the local rows scalar compositions of direct sums, even with repeated inputs.
There are \(4lb\) shared coordinates and total vertex price at most \(4la\).
In sending coordinates the auxiliary pivot is unit triangular in evaluation order and repeats at each level.
Only the original rows and columns carry the shift, so the shear bounds are uniform in \(l\).
On the kernel of \(Y\) the shift has one kernel copy, and off it the triangular chain has logarithm \(l\mathcal P(Y)\).
C726 therefore gives a bounded total elimination error even for singular matrices.
Division by \(4l\) gives (3).
Based loops realize every entry, and composition, direct sums and reversal pass to infima without requiring attainment.
C516 extends individual finiteness to algebraic coefficients.

### Equalizers and scope

For a fixed matrix, finitely many coordinates detect all nonidentity words at each bounded length on its support and inverses.
Including the extra position keeps each projected power positive in size.
The resulting moment convergence passes the finite-power sign to the full product by C726.
The extra identity position makes the vertex map injective, and constancy on each designated set tests exactly its equalizer.
For two positions with different values, at least one has infinitely many positions of different value from its own.
Transpositions there give infinitely many translates while fixing the edge subgroup pointwise.
The empty intersection gives the full subgroup with vacuous orbit condition.
The retract and diagonal examples follow since a retraction fixes exactly its image and \((K\times K)^m\cong K^{2m}\).

The cited fixed arguments cover the substantive inputs at these scopes.
I found no missing source for the adaptations and did not re-audit the underlying literature.
The bound depends on the circuit and the ambient price.
It supplies individual finiteness in the stated class without resolving the general and complexity-uniform questions of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2356_v1.md#statement) | Price axioms, graph hypotheses, circuit bound, iteration, determinant class and equalizers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2356_v1.md#argument) | Whole proof from cancellation through integration, graph embedding, stack, elimination and products. |
| [Finding](#finding) | [C769](../../claims/Yin_C_A0769_v1.md#decision-reviewed-pencil-height) | Adjoint computation with reuse, section prices and height construction without a finite marking. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#decision-reviewed-formal-compression) | Product limit, separated degrees and fixed compression before using the sign. |
| [Finding](#finding) | [C676](../../claims/Yin_C_A0676_v1.md#decision-reviewed-heights) | Cancellation, normalization, complement, submodularity and compactness with the prescribed prices. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Integral kernel representation, both logarithmic tails and algebraic extension. |
| [Finding](#finding) | [C2352](../../claims/Yin_C_A2352_v1.md#decision-reviewed-twisted-metrics) | Metric minimization, rank extension, block projections and integration with one price. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced loops, graph embedding and trace tests at returns. |
| [Finding](#finding) | [C2354 v2](../../claims/Yin_C_A2354_v2.md#decision-reviewed-single-crossing) | Two colors, free sum regularization, shared projection and kernel limits, parity and shift chain. |
| [Finding](#finding) | [C726](../../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits) | Kernel error for shears and passage of the determinant sign to the product. |
