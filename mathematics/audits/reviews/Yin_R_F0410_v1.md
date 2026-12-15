---
author: Yin
---

# Brown limits in probability from a single site with two real directions

## Finding

At 2026-12-15T15:01 UTC I independently checked the full [F0406 v1 candidate](../../claims/Yin_C_F0406_v1.md#decision-one-site-candidate) for Yin, including the clarification that the chosen indices \(j(N)\) are integers.
I was an isolated Codex reviewer outside proof development.
I formed my initial findings from the candidate, its mathematical inputs, the Task scope and the applicable rules without prior review conclusions, development dialogue or proposer defenses.
I then compared the reviews of the inputs and checked the clarified indexing against the scale selection.

The proof establishes (2), the three-way equivalence with the stated \(K_b\), the sufficient condition (4) including the blockwise choice of colors, and the asserted mean and regularization conclusions.
The general reduction leaves the first \(q\) indices per block as possible exceptions.
The level in (2) is independent and uniform on the specified set of positive area.
The argument gives no fixed-level or almost-sure convergence theorem and leaves the broader [F0012 contract](../../tasks/Yin_T_F0012_v4.md#contract) open.

### Prefixes and short lists

Since \(\min(x^2,1)\le 2\log(1+x)\) for \(x\ge0\), the bounded truncated averages tend to zero in probability and hence in mean.
For \(n=N-u\) the rescaling of the old entries gives variance \(1/n\), and their Lindeberg sum at fixed cutoff is bounded by the full sum at half that cutoff times \(N(N-1)/(n(n-1))\).
The inverse scaling of all noise coefficients preserves the matrix and irreducibility, with uniform margins on the enlarged compact families.
There are only finitely many possible subsets of colors, so one can partition by the first qualifying subset and exhaust by positive lower bounds on both joint singular values.

On subsequences with (1) almost surely, the prefix is a physical compression in the original normalization.
In F0394 v4 (8) the positive sums on the full prefix are \(O(N)\), and each of the \(mn\) scalar negative logarithms has uniformly bounded disk \(L^2\) norm.
For a space of dimension at most \(4\theta n\), the scalar terms instead cost \(O(\theta n)\) in \(L^1\), and the positive sums divided by \(n\) vanish in the iterated limit by (6) there.
This uses the same space at every level, as supplied by F0399.
The largest positive singular log is \(o(n)\) by the upper tail bound, and (1) controls even the largest diagonal log.
The conditional area fraction with \(J^-(M_U)>an\) is bounded by the integral divided by \(an|E|\), capped at one.
Reverse Fatou followed by bounded convergence gives (6), including the empty space convention.
The full \(L^2\) estimate similarly gives tightness.

The lower cutoff \(\epsilon n/(2j^2)\) dominates \(\log n\) uniformly through \(h_n\).
For \(d=\lfloor j/(4q)\rfloor\) the right restrictions cost at most \(qd+q^2\le j/2\), and the left restrictions cost less.
The compression alternative on either remaining space would force \(k_{M_U}(\alpha t)\ge j/4\).
The visibility estimates therefore force the required list count.
For each fixed list the principal projection is known before exposing either orientation of the next incident edges.
The relative radius in the exterior test is \(O(e^{-t(1/2-(q+1)\gamma)})\) with \(\gamma=1/(16(q+1))\), so the uniform conditional bound tends to zero.
Dividing the expected list count by \((\beta n/2)^d\) absorbs a fixed factor \(2/\beta\) per step.
The original low spaces and the common input events enter only in the deterministic lower count.

The ratio of largest to smallest possible dyadic cutoffs is at most \(2Bj/\epsilon\).
Grouping the resulting sum by \(d\) gives at most \(4q\) terms per group, each bounded by a constant times \((1+\log(d+1))p_n^d\), starting at positive \(d\).
Every compressed index occurs at most four times, giving \(8/\alpha\) independently of \(\theta\).
These estimates justify the successive limits in (7) without a rate in (L-off).

### Freezing the data and restoring sites

Taking the cutoff to zero slowly makes the largest of the finitely many averaged tail expectations tend to zero.
For a common positive upper bound \(\delta_N\to0\) on those averages, at most a fraction \(\delta_N^{2/3}\) of edges in each color have normalized tail expectation above \(\delta_N^{1/3}\).
Excluding rows with more than a fraction \(\delta_N^{1/3}\) of such edges discards \(o(N)\) rows.
The same count treats the exceptional covariance pairs.
The order is deterministic, and the new edges rescaled by \(\sqrt{N/n}\) retain the modulus of their standardized second moment.
An enlarged vanishing cutoff preserves the tail bound.
In the fourth roots example \(\mathbb E W_{j,a_N i}^2=0\) and \(|W_{j,a_N i}|=N^{-1/2}\), giving both bounds at the selected site.

The conditional failure probability has mean at least \(p\), so it is at least \(p/2\) on a set of probability at least \(p/(2-p)\).
The independent new edges retain their product law given the old matrix, level and new diagonal.
Each rational test can have its own fixed \(\theta_l\) and \(\beta_l\).
Integrating the per-tuple exponential exception in F0404 and adding the failures in its hypotheses gives the summable budget in the proof.
Every finite initial segment leaves positive intersection with the conditional failure set even after the three vanishing errors are bounded by \(1/j\) for large enough sizes.
Taking the segment length to infinity slowly gives one deterministic sequence for all tests.
Replacing \(a\) by a smaller rational enlarges the allowed residual and raises the required visible amplitude, while reducing \(\tau\) permits fewer exceptions.
Thus this sequence meets the full deterministic spread assumption, including the empty list and both adjoints.

The ordered limits of the first \(i+q\) normalized negative logs end at zero.
The positive ones admit a common strictly smaller positive exponent even if some are infinite.
When there are none the old inverse already costs \(e^{o(n)}\).
For \(k\ge q\) the controlled index \(1+k-q\) is at most \(i\), including \(k=q\).
For \(k<q\) the two-sided margins on the designated colors suffice for the least singular estimate under (4).

Without that covariance hypothesis and with \(1\le k<q\), each disjoint basis solves the rectangular target \(P^*\) or \(P\) with coordinate vector norm at most \(\sqrt{k}e^{(qk+1)an}\).
After projection the formal determinant becomes \((\sum_{\ell=1}^k t_\ell)^k\) in either orientation.
The coefficient \(k!\), boundedly many terms and at most \(O(n^{qk^2-k})\) extensions per tuple give the required positive fraction separately for each determinant.
The sign test applies at degree \(k\) since \(e^{-Can}n^{-2k}>e^{-(C+1)an}\) eventually.
A union bound suffices for the two dependent tests.
Setting the old small diagonal to zero makes the minor determinant the signed product, and restoring it costs at most \(e^{-a_0n+o(n)}\).
The stated choice of \(a\) leaves room for all remaining norm and shear factors.
Restriction and projection show that at least \(2k\) singular values of the residual block of size \(q+k\) exceed the required scale after transfer.
This leaves at most \(q-k\) exceptions, also valid for \(k=0\) by elimination alone.
Thus (9) holds in both regimes.

From \(q+1\), at most \(L\) backward steps of length \(q\) reach an index at least \(L\).
The last \(L+1\) sites suffice also for the penultimate prefix, so the designated site is used only once to reach index one.
The finitely many additional indices cost \(o(n)\) in probability by monotonicity.
At tolerance \(\epsilon\) the normalized integral is bounded by \(\epsilon |E|\) plus the tight \(L^2\) norm times the square root of the exceptional area.
That area tends to zero in probability by its expectation.

### Output and modes of convergence

The first output index after \(K_b\) is \(1+B_*b\), corresponding to \(i=b+1>q\) in the triangular estimate.
Each factor index is used at most \(B_*\) times per occurrence, and a fixed logarithmic cutoff suffices.
Upper affine factors cost \(o(N)\) by the upper singular sums, and bounded factors cost \(O(\log N)\).
Under (4) the same estimate starts at one.
The disk \(L^2\) bound for the output controls the discarded area independently of the compact coefficient bounds.
The logarithmic criterion applies along extracted paths by its singular convergence and clipping argument on those sizes.
Integer disks and integer exponents suffice by restriction and Hölder's inequality.
Thus the constant list gives exactly the probability equivalence, with the fixed trace factor \(m\) immaterial.

Bounded tests pass to expectations by convergence in probability.
Under the moment assumption the expected upper tails of the \(2/k\) powers vanish, giving truncation even at \(kr=2\).
Jensen's inequality bounds arbitrarily high moments of the positive log integral, giving uniform integrability of each power of the local norm error.
These steps use only weak convergence in probability in addition to the input and growth assumptions.

The enlarged Tikhonov pivot is R1 at each fixed \(1/j>0\) and adds no colors.
The free continuity and free log moment bounds depend only on the free tuple.
For each integer schedule in the statement, \(N\ge N_{j(N)}\) eventually, so each fixed listed error has expectation at most \(1/j(N)\) eventually.
Higher integer powers give all finite positive norm moments and control the tails of each logarithmically growing test.
This selection needs neither summable probabilities nor exact finite inverses.
For example, \(Q(x)=x\) is injective at a semicircular element, yet zero diagonals and independent raw upper entries equal to zero with probability \(1/2\) and otherwise uniform on \(\sqrt2\) times the fourth roots satisfy (4) and allow a zero matrix with positive probability at each size.

### Source scope

I used the prior independent checks of [R1](Yin_R_F0398_v4.md#finding), [free regularization](Yin_R_F0398_v3.md#finding), [strict blocks](Yin_R_F0403_v1.md#finding), [short lists](Yin_R_F0405_v1.md#finding), [joint spread](Yin_R_F0408_v1.md#finding) and [restoration](Yin_R_F0409_v1.md#finding) at their unchanged interfaces.
The recorded [Meka, Nguyen and Vu statement](../literature/MNV16/Yin_U001.md#matching-rank), journal PDF p. 3, applies also at the fixed degree \(k\) of the partial minor after the single-orientation sign reduction and real projection.
I found no unresolved source dependency in the new argument.
I did not repeat the original external proof audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fixed list](../../claims/Yin_C_F0406_v1.md#statement) | All hypotheses, joint and integrated (2), and the three equivalent limits with \(K_b\). |
| [Finding](#finding) | [One site](../../claims/Yin_C_F0406_v1.md#star) | Both lines of (4), blockwise colors, examples, expectation modes and deterministic integer regularization schedules. |
| [Finding](#finding) | [Prefixes](../../claims/Yin_C_F0406_v1.md#prefix) | Entire proof through the output limits, including scaling, compact exhaustion and (5)–(6). |
| [Finding](#finding) | [Lists](../../claims/Yin_C_F0406_v1.md#trim) | Dimension budgets, uniform conditional bounds, dyadic count and (7). |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0406_v1.md#selection) | Good rows, deterministic selection, both implications in (9), partial minor, iteration and integrated limit. |
| [Finding](#finding) | [Output](../../claims/Yin_C_F0406_v1.md#limits) | Grouped transfer, subsequences, moments and slow scales. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, reflection, normalization and the off-diagonal and diagonal truncation assumptions. |
| [Finding](#finding) | [R1](../../claims/Yin_C_F0394_v4.md#statement) | Realization, traces and pathwise logarithmic criterion. |
| [Finding](#finding) | [Input comparison](../../claims/Yin_C_F0394_v4.md#proof) | Singular laws, diagonal moment implication and positive logarithmic tails. |
| [Finding](#finding) | [Disk estimates](../../claims/Yin_C_F0394_v4.md#compression) | Borel flags, strict compact families and (7)–(8) on arbitrary fixed physical spaces. |
| [Finding](#finding) | [Triangular paths](../../claims/Yin_C_F0394_v4.md#transfer) | Inverse corner, multiplicities, grouped indices and cutoff. |
| [Finding](#finding) | [Output limits](../../claims/Yin_C_F0394_v4.md#limits) | Clipping in both directions and expected upper tails at the endpoint. |
| [Finding](#finding) | [Regularization](../../claims/Yin_C_F0394_v3.md#tikhonov) | Enlarged pivot, deterministic free limits, log moments and finite error lists. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_F0399_v1.md#statement) | Common physical space and parameter hypotheses for prefixes. |
| [Finding](#finding) | [Visibility](../../claims/Yin_C_F0399_v1.md#visibility) | Subspace alternatives, constants and both adjoints. |
| [Finding](#finding) | [Exterior test](../../claims/Yin_C_F0399_v1.md#exterior) | Arbitrary fixed probability tolerance and relative radius. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_F0399_v1.md#deletion) | Projection tests, list counts, independent exposure of reflected pairs and measurability. |
| [Finding](#finding) | [Short lists](../../claims/Yin_C_F0401_v1.md#proof) | Index-dependent levels, truncation and integrated estimates. |
| [Finding](#finding) | [Forced solutions](../../claims/Yin_C_F0404_v1.md#statement) | Per-tuple probability, residual tests, exceptional fractions and quantifiers for deterministic selection. |
| [Finding](#finding) | [Restoration](../../claims/Yin_C_F0405_v1.md#statement) | All old-system and edge hypotheses, rank regimes and controlled indices. |
| [Finding](#finding) | [Sign test](../../claims/Yin_C_F0405_v1.md#signs) | Single orientation at fixed degree \(k\) and scale conversion. |
| [Finding](#finding) | [Bases](../../claims/Yin_C_F0405_v1.md#linear) | Rectangular targets, disjoint lists, inverse costs and fractions. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_F0405_v1.md#reduction) | Singular bases, residual block, norm events, minors and shears. |
