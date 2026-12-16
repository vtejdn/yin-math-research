---
author: Yin
---

# Positive rank-one energy and almost-sure Brown convergence

## Finding

At 2026-12-16T03:44 UTC I independently reviewed the entire [F0526 v1 candidate of 2026-12-16T03:40 UTC](../../claims/Yin_C_F0526_v1.md#decision-atomic-candidate) for Yin.
I worked as an isolated Codex reviewer outside proof development.
I formed my findings from the candidate, necessary mathematical inputs, Task scope and applicable rules before consulting prior reviews of the inputs.
I received no development discussion, strategy notes or proposer defenses.

The proof establishes the stated limits for each fixed realization and coupling, with each deterministic positive noise sequence considered separately.
The projected skew option applies only to the stated original subsequences.
The scalar offsets in (2) can depend on the sample and size.
The argument leaves their size uncontrolled and does not imply conditional convergence given a rare success.

### Removal of the projected loss

The energy is continuous on the compact phase torus by expansion in the second moments, so deterministic minimizers exist.
Choose \(\zeta\) below both \(1/10\) and the positive lower limit in (1).
The deterministic size sets with \(e_{d,n}\ge\zeta\) for individual rank-one colors cover all sufficiently large sizes.
One can intersect the finitely many corresponding events and choose a qualifying color at each size.
The two channel changes preserve strict expansion by transporting source spaces and image spans.
Their log absolute determinants enter with identical weights in the finite log divided by \(n\) and the free log multiplied by \(q\).

For each normalized tuple the deterministic principal perturbation makes the changed principal and full matrices invertible over the field on the sizes in use.
The inverse of the resulting Schur complement is the ordinary block of the changed full inverse.
The Schur correction uses only the allowed exposed data and has the two required range inclusions by Hermitian reflection.
Thus the ordinary tail and both rank-one estimates apply to this same matrix, including when the original principal block was singular.

Taking sums of the two spaces in each orientation further compresses the inverse by contractions.
For \(\ell_1<2\ell_2+2an\), the full projection estimate bounds its normalized positive log by \(2a+3/(\log n)^2\).
In the complementary range, including equality, the first singular value is simple and \(s_1^{-1}=e^{\ell_1}\).
The energy bound rules out the phase alternative (2) of F0525.
Since \(\tau=a/20<a/10\), both distances in its (1) apply, bounding the projected first term by
\[
                 e^{\ell_1}\big(e^{-\ell_1/2+\tau n}\big)^2=e^{2\tau n}.
\]
Each of the next \(h-1\) terms costs at most \(e^{n/(\log n)^2}\) by one projection, since \(s_i^{-1}\le e^{\ell_i}\).
The remaining sum has norm at most \(s_{h+1}^{-1}\le e^{O((\log n)^2)}\) before compression.
Here \(h=O_q(\log n)\) is eventually below the ordinary dimension.
The sum gives the asserted bound on the normalized positive log.

At stage \(j\) one can budget \(1/(4j)\) of \(n\) for each of the four spaces on the retained compact region, using the all-sheet statements.
Intersecting countably many events permits increasing the stage along each path after its dimension, area and norm bounds hold.
The removed neighborhoods and further exceptional sets have area at most \(2/j\) on the stage disk.
Every fixed disk is eventually covered up to this error.
The transfer to the original inverse adds at most \((\log 2)/n\) to the normalized positive log outside a further vanishing area.

The right transpose projection is the orthogonal projection off \(\overline{\widetilde V}\).
Both omitted site spaces and the extra ordinary space on the left still cost \(o(n)\) dimensions altogether.
The resulting compression has constant multipliers across the level and sheets at each size, so the uniform centered exponential estimate applies to \(J_1(C)/n\).
Convergence to zero in measure on one disk of positive area bounds the centers, giving uniform integrability of every finite power on each disk.
This proves norm convergence with the sheet maximum.
The least active rank is one, so the extra left inclusion permits cutoff one in the strict comparison.
Its scalar replacement now gives (2) simultaneously on all disks.

### Block assembly, regularizations and modes

On \(P_n\ne0\) the field factorization forces invertibility of every diagonal block.
The two basis terms cancel, a noiseless block contributes its free value exactly, and an equivalent constant tuple contributes a scalar difference.
The sparse estimate uses \(a_n=o(n)\) with a fixed cutoff.
For the skew option the least rank one reduces the cutoff to zero on the qualifying subsequence.
The free denominator contributes its finite weighted log, taken as zero when absent.
These finitely many comparisons require no independence between blocks.

For actual degree \(d_n\) and leading coefficient \(A_n\), the roots give \(n^{-1}\log|P_n|=n^{-1}\log|A_n|+mU_{\nu_n}\), with finite mass \(d_n/(mn)\), even for \(d_n=0\).
Testing against the Laplacian of a compactly supported smooth function kills every scalar and gives vague convergence by local \(L^1\) control.
The limit has mass one, so compact cutoffs give spherical weak convergence, vanishing mass at infinity and planar convergence after reassignment.
On exact sizes the top coefficient is \((-1)^{mn}\det Q(W)\), and Schur elimination gives the eigenvalue probability.
For an everywhere exact polynomial realization bounded convergence gives the weak limit of the means.

Independence and centering remove the mixed energy terms.
The Gaussian term is independent of all phases, giving the exact perturbed minimum
\[
               \frac{e_{d,n}+2t_n^2(n-1)/n}{1+t_n^2}.
\]
This keeps the lower limit of the maximum positive even for unbounded or vanishing scales.
In the sparse test the small-scale change costs a derivative factor at most \(\sqrt 2\), while for \(t_n>1\) the two Gaussian coordinates have standard deviations at least \(1/(2\sqrt n)\).
The two array conditions persist, and the positive-scale densities and large-size denominator witnesses give eventual exactness.
These arguments use no skew assumption.

At each sufficiently large size analyticity and the nonzero top coefficient at countably many positive rational scales give a nonzero Taylor germ almost surely.
Continuity of projective roots after dividing by the first nonzero power permits a deterministic approximation with tolerance \(1/n\) and failure probability below \(n^{-3}\).
Summability transfers the limit for any coupling.
For the conditional means one may retain the input path law and integrate against fresh independent Gaussian tuples.
Bounded convergence for a countable dense family of spherical tests gives the almost-sure limit by Fubini.
These averages depend only on the individual inputs and represent the required conditional means by the one-size product laws.

The centered kernel is bounded and continuous into every indicated disk norm, with value zero at infinity.
It gives uniform error bounds, hence convergence of every positive finite moment with the stated measurable event convention.
The difference between ordinary and centered errors on a disk of area \(A>0\) has norm \(A^{1/v}|\ell(\nu_n)-\ell(\mu)|\), where \(\ell\) integrates \(\log^+|y|\) over the finite part.
Both triangle inequalities and \((x+y)^r\le\max(1,2^{r-1})(x^r+y^r)\) give the scalar equivalence also for \(0<r<1\).
If a positive log moment is infinite, the ordinary potential is infinite almost everywhere on the disk because the centered kernel is integrable there, so both corresponding errors are infinite.

### Examples and source scope

An ordered pair contributes \(2(1+\operatorname{Re}(p_i\bar p_l m_{il}))/n^2\).
This gives the claimed lower bound and, for real entries, the displayed sum by subtracting the diagonal terms from the full double sum.
The latter energy has lower limit at least two uniformly in the phases.
Pure imaginary entries give zero at equal phases.
The sparse real law has second absolute moment \((\lambda_n/n)/\lambda_n=1/n\) and maximal modulus tending to zero, which suffices for every fixed Lindeberg cutoff.

I checked the applicable independent findings on [ordinary sites](Yin_R_F0506_v1.md#finding), [exponential bounds](Yin_R_F0510_v1.md#finding), [strict comparison](Yin_R_F0513_v1.md#finding), [full projections](Yin_R_F0528_v1.md#finding) and [the isolated loss](Yin_R_F0529_v1.md#finding).
For the other block options I checked [sparse directions](Yin_R_F0519_v1.md#finding), [sparse determinants](Yin_R_F0520_v1.md#finding) and [the skew reduction](Yin_R_F0515_v1.md#finding).
I used the [affiliated logarithm rules](../literature/HS07/Yin_U001.md#affiliated-logarithms) and the checks on [free injectivity](Yin_R_F0422_v6.md#finding), [projective roots](Yin_R_F0422_v5.md#finding), [block identities](Yin_R_F0514_v1.md#finding) and [noise and potential modes](Yin_R_F0521_v1.md#finding) at the interfaces above.
The generic large-size witness comes from F0418 v6, so the use of the Taylor construction from v5 requires no zero-input numerator assumption here.
I found no missing substantive source for the new arguments.
I did not re-audit the original publications or every preceding proof.
The result concerns the specified block classes and leaves the general question in F0012 v4 open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Brown convergence](../../claims/Yin_C_F0526_v1.md#statement) | Entire statement, including block options, couplings, selected sizes, exact and projective evaluations, noise, conditional means and potential modes. |
| [Finding](#finding) | [Strict limit](../../claims/Yin_C_F0526_v1.md#strict) | Complete proof starting with normalization, two projection estimates, exhaustion, compressions and the scalar comparison. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_F0526_v1.md#assembly) | All block choices, field identities, leading coefficient, weak convergence, regularizations and norm conclusions. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_F0526_v1.md#examples) | Ordered pairs, real and imaginary entries, variance fractions and sparse laws. |
| [Finding](#finding) | [Arrays](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, normalization, both negligibility conditions and arbitrary cross-size coupling. |
| [Finding](#finding) | [Affine model](../../claims/Yin_C_F0418_v6.md#statement) | Free injectivity, affiliated interpretation, exact domain and probability normalizations. |
| [Finding](#finding) | [Flag](../../claims/Yin_C_F0418_v6.md#generic) | Gaussian witnesses, free log finiteness, field changes and strict diagonal blocks. |
| [Finding](#finding) | [Direction condition](../../claims/Yin_C_F0515_v1.md#statement) | Size-dependent active color, mixture, degree and derivative scale. |
| [Finding](#finding) | [Sparse comparison](../../claims/Yin_C_F0516_v1.md#statement) | Formula (3) at sublinear scale on invertible sizes with one scalar across sheets. |
| [Finding](#finding) | [Taylor form](../../claims/Yin_C_F0418_v5.md#projective) | Analytic construction, measurability and continuity of projective roots at large sizes. |
| [Finding](#finding) | [Skew reduction](../../claims/Yin_C_F0511_v1.md#statement) | Hypothesis (1), rank-one consequence (3) and pathwise subsequence restriction. |
| [Finding](#finding) | [Block identities](../../claims/Yin_C_F0510_v1.md#comparison) | Both basis terms, channel weights, denominator, noiseless blocks and degree deficit. |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_F0509_v1.md#statement) | Simultaneous choices, site and extra inclusions, cutoff one and scalar replacement. |
| [Finding](#finding) | [Principal change](../../claims/Yin_C_F0509_v1.md#ordinary) | Deterministic perturbation, allowed correction, field invertibility and inverse transfer. |
| [Finding](#finding) | [Full projections](../../claims/Yin_C_F0524_v1.md#statement) | Normalization, both singular flags, dimensions, estimates (2) and (3) on common compacts. |
| [Finding](#finding) | [Isolated loss](../../claims/Yin_C_F0525_v1.md#statement) | Deterministic minimizer, threshold including equality, simultaneous distances and phase exclusion. |
| [Finding](#finding) | [Ordinary tail](../../claims/Yin_C_F0502_v1.md#statement) | Site count, exposure restrictions, two range conditions and tail starting at the next index after the cutoff. |
| [Finding](#finding) | [Exponential bounds](../../claims/Yin_C_F0506_v1.md#statement) | Constant compression maps, bounded entry degree and centered bound (2) for the first singular logarithm. |
| [Finding](#finding) | [Convergence criterion](../../claims/Yin_C_F0506_v1.md#limit) | Bounded centers and all finite local powers with sheet maximum. |
| [Finding](#finding) | [Root comparison](../../claims/Yin_C_F0517_v1.md#proof) | Projective normalization, Laplacian, compact cutoffs and exact sizes. |
| [Finding](#finding) | [Perturbations](../../claims/Yin_C_F0517_v1.md#perturbations) | Sparse stability, array tests, exactness, summable approximation and conditional means. |
| [Finding](#finding) | [Potential modes](../../claims/Yin_C_F0517_v1.md#modes) | Centered kernel, all positive norm moments and ordinary scalar equivalence. |
| [Finding](#finding) | [Triangular arrays](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Scope of the intermediate result and examples only. |
| [Finding](#finding) | [Input noise](../../claims/Yin_C_F0418_v6.md#limits) | Both array conditions and the large-size analytic germ under free injectivity. |
| [Finding](#finding) | [Affiliated logarithms](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Matrix amplification, logarithmic class and multiplicativity for changes of basis. |
