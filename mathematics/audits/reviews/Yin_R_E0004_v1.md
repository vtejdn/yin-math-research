---
author: Yin
---

# Independent review of the graph comparison at fixed filters

## Finding

At 2026-12-29T11:16 UTC I found that the full [argument of E4](../../claims/Yin_C_E0004_v1.md#argument) establishes its [statement](../../claims/Yin_C_E0004_v1.md#statement), including the simultaneous comparison and the transfer of closed conditions.
I reviewed the initial version (Git blob 5c3dcee01fa4c19db34df2f7b9dbb7c456ec9abc) for Yin as a separate agent with no role in development or repair.
I received the fixed Claim and its mathematical dependencies without proposer discussion, defenses or prior findings on E4.

### Filters and the common row

The last-coordinate compression of the kernel projection has trivial kernel because a vector in that kernel lifts into the range of \(L^*\) and \(T^*\) is injective by equality of the two support traces.
Thus \(\psi\) tends to zero and the first excluded set of scales is bounded.
The other two exclusions cost at most \(32\) and \(2\psi(0)\) by integration of \(32e^{-s}\) and \(-2\psi'\).
Differentiation under the probability integral is valid since \(|\partial_s f_s|\le 1/4\).
Even at equality in the derivative test, the second moment is at least \(\psi/2\) before multiplication by \(1-t\).
The losses in the first and second moments for the column are at most \(e^{-s}\) and \(2e^{-s}\psi\), respectively, giving all strict inequalities in (1).

I checked the input to E2 in [E3](../../claims/Yin_C_E0003_v1.md#combining-the-two-spectral-scales) against the following Claims at commit 634fa68e86ea572a427ec41c641acaf2c2e3949b.
The bound (2) of [C2179](../../claims/Yin_C_A2179_v1.md#statement) and injectivity in [C2170 v2, part 2](../../claims/Yin_C_A2170_v2.md#statement) allow a common small cutoff \(v\) and then a common \(N_0\) giving summed mass at most \(1/2\).
With one column, [C1699 (2)](../../claims/Yin_C_A1699_v1.md#statement) gives \(\lambda_0=v(\sqrt{1+1/(2n)}-1)^2\) and \(K_0=2\).
Left multiplication by the adjoint of the [dyadic unitary](../../claims/Yin_C_A1693_v1.md#dyadic-sizes-and-short-words) makes the column constant with common rational denominators and preserves these bounds.

For scalar slots, positivity gives \(p_X(e)=\alpha_X=m\), so E2 (3) applies with two identical slots.
For the solution column the bound is needed in terms of \(E_0^*Z\).
The contraction \(P_0^{-1/2}E_0\) and \(\|E_0\|^2\le K_0\) give \(\alpha_Z\le 4K_0m/\lambda_0\) using (1).
In [E2 (5)](../../claims/Yin_C_E0002_v1.md#changing-the-row) the old identity coefficient has the same auxiliary squared norm \(3^{-s}\) as every other old coefficient before the independent initial letter is added.
The disjoint words therefore allocate at most \(p_Z(g)/l\) to any one site.
The additional lower bound on the power of four \(l\) can be imposed after choosing \(\delta\) from \(Q,B\) and taking the smaller of \(\delta\) and the desired tolerance.
All choices work across the family and precede the filters.

### Comparison and convergence

The quantile has the required law even at atoms.
Both functions \(F\) have centered interval superlevel sets in the circle coordinate.
Since \(a\le m<16a/7<1/32\), levels above \(1/16\) have \(|n|w\le1/2\) in (5).
Their integrated length exceeds \(3a/8\) by (1), so the two sinc bounds give a Fourier coefficient at least \(a/(8\pi)\).
All coefficients have modulus at most \(a\).

For the largest two values \(m_1\ge m_2\) on an edge, Cauchy–Schwarz bounds the normalized row and column sums by \(1/\sqrt{m_1m_2}\le\sqrt B\,l_e\).
The site operations are bijections, leaving at most one common scalar peak.
Every other entry has a factor at most \(\sqrt\delta\).
In the all-permutation term, connectivity gives at most one assignment per label in the smallest window.
In each other term, every remainder edge after permutation contraction is a loop or still has an alternate path.
Thus a spanning tree in the contracted image omits a remainder, and deleting cycles cannot increase the tree product.
At most \(Q+1\) leaf sums and \(2^Q\) terms give (7).
The entry bound alone handles one vertex and singleton windows.

The minimizing tree exchange bounds each integer difference by \(l_e/32\) and each label by \(n_v/32\).
The increment counts give \(\gamma W\) with the stated \(\gamma\), leaving at least \(\gamma W/2\) beyond the constant assignments if \(\gamma W\ge2n_*\).
In the other case, shifting one label by one works from at least \(n_*-1\) constant assignments for \(n_*\ge2\), and from zero at a nonsingleton window otherwise.
Each shifted assignment contributes at least \(\kappa^Q\) because \(l_e/32>1\) on every edge and all differences belong to \(\{-1,0,1\}\).
Together the two cases give at least \(\kappa^Q\gamma W/4\) beyond the constant contribution, sufficient for the stated choice of \(\delta\).
Nested level sets and multiplication over components preserve the inequality.
For a single pin, exhaustion is bounded by the unscaled tree sum, and translation invariance makes each attached component contribute its pinned value across a probability bridge.

The clipping and polynomial approximation use only the law.
The cosine levels have measure zero, and positive rational samples in the binomial average preserve positivity and give rational Fourier coefficients.
Clearing denominators gives boundedly invertible \(A_j\), with the factor \(h_j^{-1}\) canceling in column normalization.
Convergence in measure yields weak convergence and \(L^2\) convergence for every fixed \(F\).
The positive limiting norms and continuity of the ordered slot values give eventual admissibility for each finite list, without requiring persistence of (3).
Fourier isometry and telescoping with two square-summable factors give \(\ell^1\) convergence per edge.
A tree containing a specified nonloop error edge bounds its contribution to a pinned sum by this error norm, and a loop needs only the supremum bound.
Thus the same sequence works for each test at a given model, with no uniform starting index.
Relative closedness applies to the joint limit before the sum coordinates are decreased.

I checked the project dependencies at these uses and found no unresolved source input in E4.
This review does not reassess the earlier spectral constructions in full or address Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [E4 statement](../../claims/Yin_C_E0004_v1.md#statement) | Both slot types, admissible scales, finite windows, probability bridges with one pin, simultaneous limits and closed conditions. |
| [Finding](#finding) | [E4 argument](../../claims/Yin_C_E0004_v1.md#argument) | Entire proof through (4), including the order of choices, Fourier bounds, both counts and integral realization. |
| [Finding](#finding) | [E1 v2](../../claims/Yin_C_E0001_v2.md#decision-reviewed-graph-comparison) | Graph conventions, indicator reduction, permutation contractions and the two tree counts. |
| [Finding](#finding) | [E2](../../claims/Yin_C_E0002_v1.md#decision-reviewed-row-comparison) | Coefficient normalization, preservation of law, scalar peaks and disjoint column weights for larger powers of four. |
| [Finding](#finding) | [E3](../../claims/Yin_C_E0003_v1.md#decision-reviewed-wreath-limit) | Common input bounds, constant column and parameter choices for the full family. |
