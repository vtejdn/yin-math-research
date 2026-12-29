---
author: Yin
---

# Independent review of the delay sum at one translation

## Finding

At 2026-12-29T06:29 UTC I found the full [statement of C2269 v1](../../claims/Yin_C_A2269_v1.md#statement) established by its [argument](../../claims/Yin_C_A2269_v1.md#argument) at Git blob `1d352143358d40fd81607cc8d4ed203568fd3001`.
I reviewed the proof for Yin as an isolated agent with no role in its development or repair.
I formed my findings from the fixed proposal, contracts and necessary mathematics before comparing the earlier findings listed below.
I received no proposer discussion or defense.
The other bound inputs are at commit `27e107dc29206024f59e12903c7ccce2d11de81d`.
This review covers the estimates and all three equivalences, with no Task completion assessment.

### Information in a reading

Direct sums preserve both term bounds, so the operator norm remains at most three by rowwise Cauchy–Schwarz and the column count.
The three scaled copies of \(B^{\oplus M}\) occupy \(3d\le m/4\) columns.
In normalized trace the moment of the complementary Gram matrix has the contribution \(1-3d/m\) from padding and \(3M/m\) times the original summed moment, including \(f_0=1\).
C2260 (5) uses moments only up to the requested degree for the two coefficients at the preceding walk time.
All the exact inputs are rational by finite word comparisons.
For a finite selection, multiplying the cost by a common denominator of its weights gives the logarithm of a product of integer powers of positive rationals, using \(\max(1,k/h)\) for a ratio.
The same multiplication on \(\log r\) gives the claimed finite comparison.

For any fixed family of readings, choices of pairs at distinct multiplicities are independent.
Finite choices approximate the sum over any finite set of indices with bounded costs, omitting empty sets.
One unbounded term alone gives arbitrarily large costs.
Nonnegative summation therefore gives the stated supremum even for infinite total cost.
No monotonicity of substituted readings is needed.

### The three times

Under injectivity, normality gives \(u(t)\downarrow0\), so every positive level has finite \(q\).
The superlevel sets are initial intervals, and strict inequalities on time avoid any convention at their right endpoints.
For \(\log(32k)<q(a/M)\) one can choose \(t\) between these two numbers.
The padded low projection has summed trace \(m-3d+3Mu(t)\).
Intersection with the \(N\) columns leaves more than \(3a-1=7/20\).
This space is disjoint from the strict upper spectral space of \(Z^*Z\) at \(e^{-t}\) by the quadratic form bound, giving the same lower bound for the compressed low mass.

C2254 v2 (10) gives the diagonal trace \(\mathrm t(Q^{k-1})/N\), and its (3) bounds the negated marked coefficient of \(Q^k\) below by \(\mu/m\) times this trace.
No column can vanish and the evaluated coefficients are integral, hence \(\mu\ge d/(3m)\).
The low mass contributes a power at least \(1-(k-1)e^{-t}\ge31/32\), including \(k=1\).
In units of \(d/(m^2N)\) the lower bound is \(217/1920>1/9\).
The error in C2260 (6) costs at most \(m/(1000d)<24/1000\) in these units, leaving more than \(1/18\).
This excludes a response in both conventions.

At \(t=q(s/M)+1\) the high projection has summed trace at least \(3d-3s\).
For \(s=b,c\) its excess over the respective column count \(j,N\) is at least \(1/5,1/4\).
Both normalized traces are positive and at most \(1/4\).
Freeness gives zero kernel on the smaller corner, and rationalizing the difference of square roots in the lower edge gives at least a quarter of the squared trace difference.
The bound \(e^{-t}/(100m^2)\) follows for each compressed Gram matrix.
None of these projection or trace estimates requires torsion-freeness.

At the stated large \(k\), the exact coefficient is at most \(1/(100m^2N)\).
Even in the above units the upper bound after substitution is at most \(1/100+24/1000<1/18\).
For \(v\) in the trigger estimate the normalized compressed moment is at most \(1/(10m)\).
The law chosen for the whole sum through degree \(h=2mv\) controls the degree \(v\) moment by C2260 (3), with error at most \(1/(5000j)\).
Since \(m<24d\le24j\), the resulting value is below \(1/(8m)\), even at \(d=j=1\).
C2260 (11) retains \(2m\) powers of the truncation, giving at least \(2(1-2m/(8m))=3/2\).
Taking logarithms of the two sufficient degrees costs at most \(C\log(d+1)\) beyond the corresponding \(q\), since \(m<24d\), \(N<3d\) and the ceiling in \(v\) adds at most a factor two.
Thus (4) holds uniformly for all permitted laws, also when the two readings use different laws at the same degree.

### Integration over the levels

The largest integer strictly below \(x=e^{q(a/M)}/32>1\) is at least \(x/2\), including integer \(x\).
Pairing this degree with the guaranteed trigger loses at most \(\log64\) from the absolute lower bound and also the trigger logarithm from the ratio bound.
When \(x\le1\) the zero bound suffices.
The upper bounds follow since any nonresponse has bounded logarithm and \(h\ge1\).
In particular (6) proves finiteness at each multiplicity under injectivity.

The ratio \(\lfloor4M/3\rfloor/M\) is at least \(6/5\) for \(3\le M\le7\), and \(4/3-1/M>6/5\) for \(M\ge8\).
The upper ratio \(4/3=b/a\) ensures \(b/M_{i+1}\ge a/M_i\), with the upper endpoint included even at equality.
The intervals starting at index one thus cover down from \(b/4=a/3=3/20\) to arbitrarily small positive levels.
Each covered value \(u\) contributes at least \(u/b\), while larger values are counted by the absolute first term.
Conversely the reciprocal tail from the first qualifying \(M_i\) is at most \(6/M_i<6u/c\) and at most \(6/M_1\).
The separate indicator vanishes up to \(c/3\), giving the asserted upper comparison with the truncation, including \(u=0\).
Both ratio bounds together give summable errors bounded by \(C\log(n+1)\) since \(\log M_i=O(i+1)\).

The differences of indicators are nonnegative and integrated at finite levels before summing, so neither direction subtracts infinite integrals.
Each spectral parameter \(0<\lambda\le1\) contributes a time interval of length \(-\log\lambda\).
Injectivity excludes mass at zero, and the summed log integral equals \(2n\log3-2\mathcal P(B)\).
The pointwise truncation loses at most a factor \(20n/3\), proving (3) also for infinite loss.

### Rank and determinant quantifiers

Nullity at least one gives \(3(d-M\nu(B))\le j-1\).
The exact and substituted bounds on \(S\) then exclude every trigger, including at the zero input.
Together with injectivity this exhausts integral nullities.
Conversely C781 test 1 supplies an allowed pencil under failure of the complex assertion, with nullity in \((4/27,5/27)\).
Three copies put it in \((4/9,5/9)\) before the additional tripling of C2258.
Thus the amplified rank lies strictly between \(j+1/3\) and \(N-1/3\).
The obstruction uses only these margins and nonzero integral columns, so it applies to the direct sum.
A fixed trigger and arbitrarily large nonresponding degrees defeat even the ratio cost for every choice of laws.

C1397 part 1 at \(k=1\) gives both the rank implication and the reduction to injective Gram tests without assuming the rank conjecture.
Thus a determinant bound handles singular tests by the deficient case and injective tests by (2)–(3), with coefficient sum at most \(3n\).
Conversely the ratio variant suffices individually since an injective input already has finite absolute first cost.
The uniform implication uses the absolute cost to control the full length above \(3/20\).

In C447 the first HNN extension alone embeds the support subgroup and keeps torsion-freeness.
Substituting \(a=y^{-1}xy\) into the relation for each \(h_i\) gives word length bounded in terms of \(i\le r\), without an algorithm for the marked word problem.
Right cosets preserve the regular spectral measure.
Copies, letter steps and additions use boundedly many new coordinates in terms of \(l,r\), each with one unit pivot and at most two later uses.
The \(l\) output equations give a square matrix with the required row and column bounds.
Projection onto the original inputs is a bounded inverse on the graph of the solved definitions, preserving summed dimension.
The graph over the low spectral space of \(|W|\) has output norm at most \(y\) times its enlarged input norm, so its intersection with the strict upper space of \(|B|\) is zero.
This gives the stated inequality in the direction needed to bound the negative logarithmic part of \(W\) by that of \(B\).
The latter is at most half the log loss of \(H\) since all singular values are at most three.
Only finitely many sparse sizes arise at bounded \(l,r\), and naming the distinct labels as letters gives finitely many templates.
Conversely each fixed template bounds the evaluated coefficient sum.
These are existence statements across torsion-free groups, with no effective uniform constant asserted.

### Source scope

I found no missing source input or attribution at these uses.
I used the recorded Collins–Kemp law, equation (1.6) on pages 3–4 of arXiv v3, with the normalized trace and endpoint conventions of CK14 U001.
I used prior coverage of the free basis, compression formulas, sparse tests, normal forms and injective reduction at their bound scopes without repeating the original external proofs.
Removing the later decisions and restoring the initial selectors recovers the reviewed proposal blobs of C2254 v2, C2258 and C2260 in R2221, R2225 and R2227 respectively.
For C2257 the selected file matches the blob in R2225.
I compared the other earlier findings with the actual mathematical passages used here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2269 v1 statement](../../claims/Yin_C_A2269_v1.md#statement) | Both reading conventions, finite selections, estimates (1)–(3) and all three equivalences. |
| [Finding](#finding) | [C2269 v1 argument](../../claims/Yin_C_A2269_v1.md#argument) | Whole proof including (4)–(6), level coverage, extended values, both quantifiers of substitution and both determinant transfers. |
| [Finding](#finding) | [A0001 v1](../../tasks/Yin_T_A0001_v1.md#contract) | Complex rectangular matrices on all discrete torsion-free groups with summed kernel trace. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) | Torsion-free individual finiteness and existence of bounded-complexity and template bounds for the omitted-zero integral. |
| [Finding](#finding) | [A0009 v4](../../tasks/Yin_T_A0009_v4.md#contract) | Operational rank test and transfer to the secondary determinant question. |
| [Finding](#finding) | [A0009 construction](../../tasks/Yin_T_A0009_v4.md#decision-reviewed-marked-walks) | Identity of the marked walks used here. |
| [Finding](#finding) | [C2254 v2](../../claims/Yin_C_A2254_v2.md#decision-reviewed-two-translations) | Selected free basis and signed coefficient estimate. |
| [Finding](#finding) | [C2254 columns](../../claims/Yin_C_A2254_v2.md#a-rational-choice-of-columns) | Formula (3) at the first word for a padded contraction. |
| [Finding](#finding) | [C2254 diagonal](../../claims/Yin_C_A2254_v2.md#from-a-block-trace-to-the-marked-column) | Formula (10) in the block of size \(N\). |
| [Finding](#finding) | [C2258](../../claims/Yin_C_A2258_v1.md#decision-reviewed-finite-implication) | Selected large family, rank cases and free compression. |
| [Finding](#finding) | [C2258 tests](../../claims/Yin_C_A2258_v1.md#tests) | Normalization and (1) at \(g=\beta\) after direct sum. |
| [Finding](#finding) | [C2258 deficiency](../../claims/Yin_C_A2258_v1.md#avoiding-both-transition-ranks) | Exact bound for rank at most \(j-1\). |
| [Finding](#finding) | [C2258 obstruction](../../claims/Yin_C_A2258_v1.md#a-simultaneous-obstruction) | Strict interior margins in (7). |
| [Finding](#finding) | [C2258 cutoff](../../claims/Yin_C_A2258_v1.md#a-spectral-cutoff-from-finite-data) | Lower edge calculation for both column counts. |
| [Finding](#finding) | [C2257 compression](../../claims/Yin_C_A2257_v1.md#rank-spectral-gap-and-domination) | Compression rank and absence of corner kernel for the larger spectral projection. |
| [Finding](#finding) | [C2257 estimates](../../claims/Yin_C_A2257_v1.md#quantitative-bounds) | (4)–(5) for deficiency and the strict interior case. |
| [Finding](#finding) | [CK14 U001](../literature/CK14/Yin_U001.md#ck14-u001) | Recorded free projection law, support and atom weights. |
| [Finding](#finding) | [C2260](../../claims/Yin_C_A2260_v1.md#decision-reviewed-uniform-precision) | Selected compression and precision results. |
| [Finding](#finding) | [C2260 compression](../../claims/Yin_C_A2260_v1.md#compression-of-moments) | Error in (3) at ratio \(j/m\). |
| [Finding](#finding) | [C2260 series](../../claims/Yin_C_A2260_v1.md#computation-at-the-two-original-column-counts) | (4)–(6), degree requirements and absolute coefficient error. |
| [Finding](#finding) | [C2260 readings](../../claims/Yin_C_A2260_v1.md#uniform-precision) | Choice of laws and thresholds of (7). |
| [Finding](#finding) | [C2260 truncations](../../claims/Yin_C_A2260_v1.md#why-precision-need-not-grow) | (10)–(11) and the uniform deficient and obstructed cases. |
| [Finding](#finding) | [C781](../../claims/Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) | Selected torsion-free interval construction and sparse pencil. |
| [Finding](#finding) | [C781 tests](../../claims/Yin_C_A0781_v1.md#sparse-tests-of-the-rank-lattice) | Test 1 with the interval \((4/27,5/27)\). |
| [Finding](#finding) | [C781 construction](../../claims/Yin_C_A0781_v1.md#a-sparse-pencil-with-the-same-kernel-dimension) | Copy trees, unit pivots and inverse-letter equations. |
| [Finding](#finding) | [C779](../../claims/Yin_C_A0779_v1.md#three-equivalent-tests) | Integral square witness under failure in the torsion-free class, used in C781. |
| [Finding](#finding) | [C1397](../../claims/Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Selected injective reduction in the unrestricted presentation class. |
| [Finding](#finding) | [C1397 statement](../../claims/Yin_C_A1397_v1.md#statement) | Both implications of part 1 with trivial finite subgroup. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#statement) | Injective divergence from rank failure at \(k=1\) without finite presentation, used in C1397. |
| [Finding](#finding) | [C447 embedding](../../claims/Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) | First HNN construction for a finite generating list and uniform coding by a pair. |
| [Finding](#finding) | [R2221](Yin_R_A2221_v1.md#finding) | Independence and coverage of the corrected signs and block trace in v2. |
| [Finding](#finding) | [R2224](Yin_R_A2224_v1.md#finding) | Prior coverage of the compression rank, spectral edge and coefficient series. |
| [Finding](#finding) | [R2225](Yin_R_A2225_v1.md#claim-finding) | Prior coverage of the exact test, rank margins and free projection law. |
| [Finding](#finding) | [R2227](Yin_R_A2227_v1.md#finding) | Prior coverage of the two series and error estimates for substitute laws. |
| [Finding](#finding) | [R731](Yin_R_A0731_v1.md#finding) | Prior coverage of the complex-to-integral reduction in C779. |
| [Finding](#finding) | [R732](Yin_R_A0732_v1.md#finding) | Prior coverage of the sparse construction and open interval witnesses. |
| [Finding](#finding) | [R1351](Yin_R_A1351_v1.md#finding) | Prior coverage of the rank failure alternative used by C1397. |
| [Finding](#finding) | [R1352](Yin_R_A1352_v1.md#finding) | Prior coverage of both determinant reductions and the rank implication. |
| [Finding](#finding) | [R389](Yin_R_A0389_v1.md#rank-jumps) | Prior coverage of the embedding and normal forms in C447. |
