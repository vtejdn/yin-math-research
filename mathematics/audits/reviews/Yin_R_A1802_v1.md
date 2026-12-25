---
author: Yin
---

# Conditional cumulants and Gaussian block limits on the polynomial factor

## Finding

At 2026-12-25T02:47 UTC I found the full statement and argument of [C1839 v1 through its initial decision](../../claims/Yin_C_A1839_v1.md#decision-initial) correct.
I reviewed the proposal in a separate agent context without participating in its development.
I read the fixed proposal, the mathematical inputs at their uses and the applicable rules.
I received no proposer discussion, defense or earlier review of this submission.
This finding concerns the fixed-system limits in C1839 and makes no assessment of Task completion.

### Factor and connected relations

Common multiples of the periods and maxima of the nilpotence exponents give a subgroup \(P\) preserved in both time directions.
Its character algebra is closed under conjugation and generates the factor, so its closed linear span is the factor \(L^2\).
Invariance forces each Fourier coefficient on an infinite orbit to vanish by square summability.
The remaining orbits lie in \(P\), giving the asserted inclusion of sigma fields by applying this argument to invariant indicators.
This works for unbounded periods and even for \(P=H\), when \(g=V=0\).
With no nonzero periodic label, the last nonzero iterate before annihilation by a power of \(\alpha^m-I\) would be periodic, so \(P=0\) and the fixed-observable case reduces to that of C1829.

The square-free logarithm and exponential in [C1829](../../claims/Yin_C_A1829_v1.md#connected-sets-of-indices) are finite identities over the commutative algebra of factor functions with all finite moments.
For each subset the character product splits across graph components, and its membership indicator splits too, since every zero sum in \(H/P\) partitions into minimal ones.
This proves the required vanishing without assuming that the factor is pointwise fixed.
The [minimal pattern bound](../../claims/Yin_C_A1828_v1.md#statement) applies directly in \(H\), includes coincident times and is uniform over the entire box.
In its [reconstruction](../../claims/Yin_C_A1828_v1.md#reconstruction-of-a-tuple), merging two indices in a minimal relation of length greater than two retains a label outside \(P\) and at most doubles the number of generators.
The unit case uses the [exponent count](../../claims/Yin_C_A1827_v1.md#statement) only for distinct shifted exponents in a minimal subsum, with bounded length and coefficient bound polynomial in \(M\).
Thus taking signed differences and paths of length at most \(k-1\) preserves the polynomial bound in \(1+\log M\).

### Bounds and limits

For a part of size \(l\), conditional contraction and Hölder give its subset moment in \(L^{ks/l}\) with norm bounded by the product of the \(L^{ks}\) norms.
Products over a partition therefore lie in \(L^s\), also for \(s=q/k\).
The dyadic projection removes the constant and costs at most two in norm.
The sum of \((1+\max_i m_i)^D 2^{-c_{ks}\sum_i m_i}\) over all nonnegative indices is finite, justifying expansion and absolute summation in (1).
Joint translation preserves the norm, and \(\sum_j |b_j b_{j+d}|\le\|b\|_{\ell^2}^2\) for each fixed difference \(d\).
In (4) bounding the remaining weights by \(\|b\|_2\) gives the correct power for every nonsingleton part, proving (2).

At fixed lag \(d\) the shifted intersection changes by at most \(O(1+|d|)\) lattice points, including adjacent or empty intervals.
On a difference \(w-w\circ T\) an average over \(N\) consecutive times has \(L^2\) norm at most \(2\|w\|_2/N\) uniformly in its starting time.
Closure and interpolation give the stated finite-norm limits.
The summable majorant from (1) permits the lag sum, and \(E_I A_d=E_I(g_0g_d)\).
The limit for one unit interval is nonnegative by convergence of conditional variances.
For each \(k>2\) the conditional cumulant of order \(k\) of any fixed linear combination is \(O(n^{1-k/2})\) in each finite norm.
Hölder and polarization thus leave the Gaussian pairing moments with the same invariant \(V\) in all blocks.

The event \(V\le R\) is factor measurable, so the Taylor remainder after conditioning is controlled there by the conditional even moment divided by \((2m)!\).
The limiting bound in the proposal tends to zero for fixed \(R\), and the complement costs at most \(2\Pr(V>R)\).
This argument includes zero variance and needs no determinacy of the unconditional mixture.
For the smoothed compactly supported test the Fourier integrand is dominated, up to normalization, by twice the test's \(L^1\) norm times the integrable Gaussian multiplier.
Uniform Lipschitz approximation and second-moment tail control on both sides justify (3).

### Source check

The initial text proves the averaging step locally but lacks its attribution.
I checked [Tao, Lecture 8, Theorem 2, equation (5)](../literature/Tao08b/readme.md) against the retained original statement of the von Neumann mean ergodic theorem.
The closed span of all integer translates of \(A_d\) is a separable reducing subspace for the unitary composition operator, so its fixed projection agrees there with the ambient projection.
This supplies the source identification for the local argument.
I did not audit the lecture's proof or use it as an additional premise.
The cited C1828 and C1829 interfaces suffice for the other substantive inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1839_v1.md#statement) | All hypotheses, uniform estimates, random variance, conditional joint moments and bounded Lipschitz convergence. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1839_v1.md#argument) | Full proof from Fourier restriction through conditional characteristic functions and truncation. |
| [Finding](#finding) | [C1828](../../claims/Yin_C_A1828_v1.md#decision-reviewed-short-relations) | Common relative time patterns for minimal relations modulo \(P\), including repeated times. |
| [Finding](#finding) | [C1829](../../claims/Yin_C_A1829_v1.md#decision-reviewed-cumulant-sums) | Formal cumulant identities and connectivity transferred to conditional moments. |
