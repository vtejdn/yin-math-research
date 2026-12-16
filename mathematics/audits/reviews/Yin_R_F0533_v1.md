---
author: Yin
---

# Independent review of logarithmically many distinguished entries

## Finding

At 2026-12-16T03:58 UTC I checked the complete [F0529 v1 candidate of 2026-12-16T03:54 UTC](../../claims/Yin_C_F0529_v1.md#decision-count-candidate) for Yin.
I was an isolated Codex reviewer outside proof development.
I formed my findings from the candidate, its mathematical inputs, the Task contracts and applicable rules before consulting the findings on the inputs.
I received no development discussion, strategy notes or proposer defenses.

The argument establishes (2), the eventual rank criterion, (3) and the stated numerical specialization.
The growth hypothesis \(a_n=o(n/b)\) applies to (3) and to the volume criterion for the **unadjusted** numerical log determinant.
The rank criterion holds without that growth hypothesis.
The minimum allowed weight gives an expected count of order \(\log n\) and larger weights are allowed.

### Original arrays and replacements

The scheduled bound \(|T|+|A|=o(n)\) loses at most \(n(|T|+|A|)\) specified pairs.
The size test is measurable from the revealed entries.
For each possible \(T\), its selection uses just the diagonals and the entries meeting \(A\).
Revealing the remaining entries meeting this \(T\) leaves the product law on the interior.
This fixes both correction ranges and the measurable choice of \(K\).

At a fixed point the tail test gives \(\log^-s_{h+1}=O(b^2)<b^4\) outside failure \(O(n^{-40})\).
For the two frame tests take no extra omissions in F0502 and use F0495 at a fixed observation fraction with zero observation space.
The scheduled omissions fit the fixed allowance eventually.
The omitted-column and exterior tests there have exponentially small failure, and the independent indicators of large diagonals have total mean \(o(n)\), giving the same rate for exceeding a fixed positive fraction.
Each zero-diagonal array has expected squared Hilbert–Schmidt norm \(n-1\), so the probability that any operator norm exceeds \(n^2\) is at most \(g(n-1)n^{-4}\).
This controls the iteration and all base entries.
Together these give the claimed \(O(n^{-3})\) cost uniformly on the regular compact set, including the transpose.
The finitely many eligible active coefficients have common positive lower and finite upper norm bounds after the indicated exclusions.

Freeze the original arrays passing these tests.
F0528 applies with density \(c/2\), since \(\eta<c/200\), and with \(K_0=10^4q^2\).
The sampled strict uppers have just one orientation per pair and fresh independent entries with the required conditional value test.
In the proof of F0528 the directed choices exclude at most \(3\eta n^2\) pairs per step, giving conditional miss probability below \(1/10\).
The complex evaluation of the real coordinates cancels the reflected increment and gives the coefficient bound with cost \(O(b^7)\).
Each of the \(m\) substitutions costs at most \(a_n\) in the logarithm outside probability \(n^{-1-\epsilon}\).
On the cap the change has rank at most \(2qm\) and norm at most \(n^4\), so the two clipped sums differ by \(O(m(b^4+b)+qn/n^2)\) even for unbounded \(\|K\|\).
The initial clipping loss above the gap is at most \(h(4h+3)b^5=O(b^7)\).
This checks the replacement estimate used here.
The cap on all final interior entries implies the selected cap and depends only on the resulting arrays.
Integrating over the base and charging its failures once proves (4) without any estimate of the cap probability under the distinguished laws.

### Density and exceptional area

Conditional on the exposed data, forcing a fixed set of \(m\) indicators and redrawing the corresponding entries has the law obtained by conditioning on those \(m\) successes.
Their probability is \(p_n^m\).
Exactly \(\binom Sm\) sets are compatible with the final indicators, so averaging gives the stated density on indicators and final entries even if the component laws overlap.
This gives density one when \(p_n=1\).
Thinning a larger weight moves the excess distinguished mass into the other component while preserving the entry law.

Under the original conditional law, \(\mathbb E e^{-\delta S}\le\exp(\lambda(e^{-\delta}-1))\).
Using \(e^{-\delta}\le1-\delta+\delta^2/2\) gives the tail bound \(e^{-\delta^2\lambda/2}\).
Since \(m\le2K_0 b\) eventually, it suffices that \(cC_0/2\ge\max(2K_0/\delta,10/\delta^2)\).
On the retained event \(S-j\ge(1-2\delta)\lambda\) and \((N_0-j)p_n\le\lambda\) for every factor.
Thus \(D\ge e^{-4\delta m}\ge n^{-\epsilon/4}\).
For the capped violation restricted to these counts and successful site sizes, its original probability is at most \(n^{\epsilon/4}\) times its modified probability.
The original cap failure costs at most the preceding norm failure.
Integrating on a compact chart, summing over the fixed number of sheets and dividing by area threshold \(n^{-\epsilon/4}\) gives failure
\[
             O\big(n^{-3+\epsilon/2}+b n^{-1-\epsilon/2}\big).
\]
This is summable for \(0<\epsilon\le1\), as is the fixed-point bound.
Countable exhaustion suffices under arbitrary cross-size coupling because only single-size probabilities were compared.

### Full matrix and limits

The deterministic shift of the exposed block can be chosen before the sample for every finite \(D_n\).
At fixed size the forbidden field shifts form a finite set per sample for the principal block and also for the full matrix on invertible sizes.
On singular sizes with \(B_T>0\), the prescribed-minor norm is positive almost everywhere on all sheets, since adding the ordinary block preserves its zero set by cofactor expansion in both directions.
Thus continuity gives (8) of F0516 for small shifts at each such evaluation, while on invertible sizes it gives the unit inverse difference bound.
Bounded convergence for the failing area and exclusion of a null set of shifts give both tests with summable failures.
For numerical tuples the same reasoning uses the failure indicator.

Hermitian reflection places the ranges of \(V\) and \(U^*\) in the allowed space.
The correction through the shifted principal inverse uses only exposed data, so (2) applies without conditioning on the rank event.
On the fixed chart the Schur complement then gives an inverse block of norm at most \(e^{D_n}\).
The prescribed-minor ratio in (7) of F0516 is at most \((1+e^{2D_n})^{qn/2}\), contradicting (8) there wherever the tests intersect.
The retained area is eventually positive.
The kernel identity for (1) of F0516 gives the two rank tests at regular evaluations and hence over the field, since a nonzero field minor is nonzero almost everywhere on every sheet.
Necessity follows by restricting an invertible matrix to the prescribed columns and rows.
For \(T=\varnothing\) the exposed test is one.

On invertible sizes the changed ordinary inverse block has top \(h\) positive singular logarithms summing to the left side of (2).
A unit norm error increases each singular value by at most one by the subspace minimum-maximum formula, hence each positive log by at most \(\log 2\).
The total normalized cost tends to zero in area when \(a_n=o(n/b)\).
Taking only the two prescribed site spaces gives \(d=2q|T|=o(n)\) and exterior degree zero in F0509.
The centered exponential bounds for the normalized inverse sum apply at \(h=o(n)\), with centers bounded by convergence in measure on one disk.
They give convergence to zero in every stated local norm.
Replacing the prescribed minor by \(B_T\) costs \(o(n)\) in logarithm on regular compacts by the positive singular log bound for the ordinary block and the binomial sum through \(d\).
Both log norms divided by \(n\) differ from scalars by vanishing local errors since the minor degrees are \(O(1+d)\).
The compact comparison forces the scalar difference to tend to zero, giving the replacement on all disks.
The factor \(q\) comes from division by \(n\) with normalized channel trace.

Under (5) of F0516 the extra log factors in its volume bounds (9) are \(o(n)\), as are the positive parts of the Gram logs.
The two upper bounds therefore force both normalized Gram logs to vanish if \(n^{-1}\log B_T\to0\), and the lower bound gives the converse together with the positive part estimates.
If singular sizes recur along a subsequence, at least one Gram determinant vanishes infinitely often and the unadjusted log determinant cannot converge to the finite free value.
Otherwise (3) gives the equivalence on that subsequence.

### Inputs and sources

I checked the use of the [F0528 candidate](../../claims/Yin_C_F0528_v1.md#decision-few-candidate) directly through its replacement proof and clipping argument, independently of any assessment of its examples.
I then compared the [independent finding on F0528](Yin_R_F0532_v1.md#finding) for the joint failure bound under the cap.
I used the existing findings on [directed changes](Yin_R_F0518_v1.md#finding), [partial recovery](Yin_R_F0499_v1.md#finding), [ordinary sites](Yin_R_F0506_v1.md#finding) and [exposed minors](Yin_R_F0520_v1.md#finding) at their unchanged scopes.
The direction test serves only as a comparison.
For example, a mixture on two lines can admit that test while a nonzero quadratic vanishes on its support.
I found no missing substantive source input for the new deductions.
I did not re-audit external proofs or the full chains behind the established inputs.
This review concerns a restricted class of entry laws and gives no completion verdict for F0012 v4 or F0013 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Mixed laws](../../claims/Yin_C_F0529_v1.md#statement) | Complete statement, count scale, point and area quantifiers, ranks, determinant limits and numerical criterion. |
| [Finding](#finding) | [Base tests](../../claims/Yin_C_F0529_v1.md#base) | Complete argument starting with the uniform failure costs and both orientations. |
| [Finding](#finding) | [Indicator comparison](../../claims/Yin_C_F0529_v1.md#comparison) | Exposure, resampling, cap, density, constants, tails, integration and summability. |
| [Finding](#finding) | [Full pencil](../../claims/Yin_C_F0529_v1.md#full) | Principal shift, rank equivalence, inverse transfer, local norms and subsequences. |
| [Finding](#finding) | [Ordinary hypotheses](../../claims/Yin_C_F0502_v1.md#statement) | Strict tuple, sites, model, information, ranges and transpose. |
| [Finding](#finding) | [Random pairs](../../claims/Yin_C_F0528_v1.md#statement) | Conditional value test and replacement conclusion at density at least half the specified fraction. |
| [Finding](#finding) | [Exposed test](../../claims/Yin_C_F0516_v1.md#statement) | Ranks, prescribed minors, normalization, (5) and (6). |
| [Finding](#finding) | [Numerical objectives](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Scope of the fixed determinant criterion. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_F0515_v1.md#statement) | Alternative component test and weight scale for comparison. |
| [Finding](#finding) | [Site schedule](../../claims/Yin_C_F0502_v1.md#ordinary) | Measurability, sizes and failure rates. |
| [Finding](#finding) | [Tail](../../claims/Yin_C_F0502_v1.md#tail) | Uniform single-level failure and the cutoff at the next index. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0502_v1.md#spread) | Empty extra omission and zero observation space on both orientations. |
| [Finding](#finding) | [Omitted columns](../../claims/Yin_C_F0495_v1.md#omissions) | Uniform exponential failure for fixed fractions. |
| [Finding](#finding) | [Exterior recovery](../../claims/Yin_C_F0495_v1.md#exterior) | Fixed enlargement, large diagonals and zero-diagonal norm cost. |
| [Finding](#finding) | [Principal shift](../../claims/Yin_C_F0516_v1.md#regularize) | Information, shifts for arbitrary finite loss, (7) and (8). |
| [Finding](#finding) | [Cutoff comparison](../../claims/Yin_C_F0516_v1.md#comparison) | Transfer at the logarithmic cutoff and replacement of the minor norm. |
| [Finding](#finding) | [Volumes](../../claims/Yin_C_F0516_v1.md#volumes) | Both directions of (9) and singular subsequences. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization, Lindeberg and diagonal truncation. |
| [Finding](#finding) | [Planar scope](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Restricted input class and arbitrary coupling only. |
| [Finding](#finding) | [Directed choices](../../claims/Yin_C_F0514_v1.md#changes) | Sequential exclusions, spectral gap and directed determinant bound. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_F0528_v1.md#proof) | Sampling and coefficient estimates for the invocation in F0529. |
| [Finding](#finding) | [Clipping](../../claims/Yin_C_F0528_v1.md#clip) | Uniform capped singular log estimate with unrestricted correction norm. |
| [Finding](#finding) | [Replacement review](Yin_R_F0532_v1.md#finding) | Probability of the capped failure with the original deterministic base tests. |
| [Finding](#finding) | [Rank identity](../../claims/Yin_C_F0516_v1.md#exposed) | Kernel and field equivalence. |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_F0509_v1.md#statement) | Site spaces, cutoff and normalization in (1). |
| [Finding](#finding) | [Positive tails](../../claims/Yin_C_F0509_v1.md#ordinary-limit) | Ordinary block and full matrix under the extra diagonal condition. |
| [Finding](#finding) | [Inverse estimates](../../claims/Yin_C_F0508_v1.md#statement) | Centered exponential bounds for the positive inverse logs. |
| [Finding](#finding) | [Minor comparison](../../claims/Yin_C_F0508_v1.md#separation) | Two directions at order at most twice the exposed dimension. |
| [Finding](#finding) | [Algebraic norms](../../claims/Yin_C_F0506_v1.md#statement) | Common scalars for nonzero vectors of minors on all sheets. |
| [Finding](#finding) | [Local powers](../../claims/Yin_C_F0506_v1.md#limit) | Convergence in measure with fixed exponential bounds. |
