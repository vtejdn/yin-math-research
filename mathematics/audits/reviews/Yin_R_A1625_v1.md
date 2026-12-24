---
author: Yin
---
# Bernoulli sampling of scalar projections on the integers

## Finding

At 2026-12-24T13:13 UTC I independently checked the full [C1665 proposal](../../claims/Yin_C_A1665_v1.md#decision-initial) dated 2026-12-24T13:11 UTC for Yin.
I had no role in developing the proof.
I received the fixed proposal and inspected its mathematical inputs at the uses below, without proposer discussions, defenses or earlier findings on this proposal.
The argument establishes the stated rank formula, both almost sure comparisons and the common event for compact sets.

### Pointwise rank and finite changes

On the circle the bilateral shift is multiplication by \(e_1\).
A commuting orthogonal projection acts on trigonometric polynomials by multiplication by its value on the constant function \(1\), since it also commutes with the inverse shift.
Boundedness and density extend this multiplier to \(L^2\), and idempotence makes its symbol an indicator.

For a union of \(k\) cells, evaluation of each centered integral at a fixed \(z\) is continuous on \(L^2\), with exponential factor at most \(\exp(\pi|\operatorname{Im}z|/N)\).
The projected Fourier basis therefore spans the evaluation image in finite dimension, and continuity in \(z\) allows countably many tests of minors.
The shift by \(l\) sends \(V_w(z)\) to \(\operatorname{diag}(e_l(c_j))V_w(z-l)\).
Thus the maximum rank is measurable and shift invariant, and it is positive exactly when some integer Fourier coefficient of some solution is nonzero.
The cylinder approximation argument gives ergodicity for this rank and for the nonvanishing event.
The empty union has only the zero solution.

Under the assumption of nonvanishing, stationarity and the countable union over coordinates give positive probability of a nonzero coefficient at each specified \(n\).
Allowing finite changes gives a measurable countable union invariant under all finite changes, hence an event of probability one by independence from finite cylinders.
Separately, every finite pattern has positive conditional probability given the remaining bits for \(0<x<1\).
Consequently almost every sample retains its maximal rank \(r\) under every finite change.
Both properties hold simultaneously for all \(n\).

For \(n\notin D\), take the union of \(D\) with a modified sample activating \(n\).
This enlargement may depend on \(n\), but its solution space contains both original and modified solutions.
Its evaluation image therefore contains the original image and a value outside the hyperplane defined by the vanishing Fourier coefficient.
The enlarged image at \(n\) has dimension at most \(r\), so the original image there has dimension at most \(r-1\).
This forces the same nonzero entire minor chosen on the original sample to vanish at every missing integer.

### Zero count

The variance at radius \(j^2\) is \(O(j^2)\), giving summable error probabilities for relative deviations.
Interpolation between consecutive squares gives the asserted count, and shifting the center by a fixed real \(z_0\) on each sample changes it by \(O(1+|z_0|)\).
The integrated zero count is therefore at least \(2(1-x)L+o(L)\), since the integral of an \(o(t)\) error against \(dt/t\) from \(1\) to \(L\) is \(o(L)\).
The minor has growth factor \(\exp(\pi r|\operatorname{Im}z|/N)\).
The identity theorem gives a real \(z_0\) with \(F(z_0)\ne0\), and one can avoid the countable set of radii through zeros.
The circle mean of the logarithmic bound gives \(2rL/N+O(1)\), contradicting \(r/N\le k/N<1-x\).

### Trace and quantifiers

For \(E=S^c\) the grid solution space is precisely the kernel on the selected domain.
The stationary trace equals the expected diagonal at the origin.
Polar decomposition of \(PD_x\) identifies the kernel and cokernel traces as \(x-r_P(x)\) and \(p-r_P(x)\).
The cokernel is the intersection of \(P\) with the omitted coordinates, giving exactly the complement identity used in C1659.
Coupling nested masks bounds the rank increment by the trace of the added coordinates, which gives the continuity in C1657 needed at \(x=p\).
Above \(p\) the complementary kernel vanishes by the strict grid result.
At \(x=0,1\) the ranks are \(0,p\), and for \(p=0,1\) they are \(0,x\), respectively.

For two sets the range of the difference of the sampled operators lies in the spectral subspace of their symmetric difference.
Taking closed sums of ranges in each direction bounds the absolute rank difference by its measure.
Grid approximation thus passes the formula to each measurable set.
Norm convergence of the restricted Fourier series follows from the bounded projection on the full Fourier space.
Faithfulness and shift ergodicity turn the two defect traces into the stated almost sure alternatives, including vanishing of both defects at equality.
Full support on finite patterns transfers these events to all finite changes for each fixed \(S\) and \(0<x<1\).
For compact sets of measure strictly below \(x\), the cells meeting the set lie in shrinking neighborhoods, so a countable family of grid unions suffices by extension by zero.
This argument gives no simultaneous assertion for arbitrary measurable sets.

### Source check and limits

I checked the [recorded Jensen reference](../literature/DodND/readme.md#unaudited-discovery-overview) against [Dodson, Section 17, p. 66, (17.11)–(17.14)](https://math.jhu.edu/~dodson/Math407_HonorsComplexAnalysis-LectureNotes.pdf#page=66).
The displayed identity applies to \(F(z_0+z)\) with nonvanishing center and boundary.
The local factorization and harmonic mean argument also proves it directly, with multiplicities.
I found no missing substantive source input.
The review covers the invoked trace and continuity arguments and the full scalar result, without assessing other conclusions of the prerequisites or either broader Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1665_v1.md#statement) | All scalar projections, the full parameter interval, completeness and square summable relations, finite changes and simultaneous compact sets. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1665_v1.md#argument) | Entire columns, invariant rank, activation, common minor, zero count, trace comparisons, endpoints, measurable approximation and almost sure consequences. |
| [Finding](#finding) | [C1657](../../claims/Yin_C_A1657_v1.md#decision-reviewed-sampled-rank) | Selected domain, range trace, nullity and continuity under nested Bernoulli masks. |
| [Finding](#finding) | [C1659](../../claims/Yin_C_A1659_v1.md#decision-reviewed-free-sum-nullity) | Kernel and cokernel identity in the argument on both derivatives. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) | Faithful expected trace and dimension comparisons for covariant subspaces underlying the two applications. |
