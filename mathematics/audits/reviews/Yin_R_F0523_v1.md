---
author: Yin
---

# Independent review of logarithmic offsets and root moments for prescribed determinants

## Finding

At 2026-12-16T03:10 UTC I independently checked the statement and complete argument of the [F0519 v1 candidate of 2026-12-16T03:06 UTC](../../claims/Yin_C_F0519_v1.md#decision-offset-candidate) for Yin.
I worked in an isolated Codex context outside proof development.
I formed my findings from the candidate, the two Task contracts and the necessary mathematical inputs before consulting the findings on those inputs.
I received no strategy notes, development dialogue or proposer defenses.
The proof establishes (1)–(5) and the second moment consequence at the stated levels of hypotheses.

### Normalization and zeros

A deficit of \(h>0\) for the coefficient image of a subspace forces finite nullity at least \(nh\) and positive free kernel trace.
In its absence, restriction to a tight subspace and passage to the quotient preserve absence of deficits, since a quotient deficit would lift to the original tuple.
Separate orthonormal bases thus yield strict diagonal blocks, with invertible drift in every noiseless block.
The triangular free log identity depends only on the coefficients and the semicircular tuple.
For the word chains the unit triangular pivot leaves exactly \(P-z\) as Schur complement and contributes zero to the free log.
The auxiliary channel count therefore cancels from the normalization, even at \(z=P(0)\).
Every nonconstant \(P-z\) has finite free log by the cited scalar result.
The constant case includes the identically zero evaluation.

On the finite free log branch the contribution of a block of size \(q\) to \(x\) is \(q l/m\), with \(m=1\) for polynomials.
For a noisy block the numerical comparison gives \(n^{-1}\log(|\det M|/B_T)=q l+o(1)\) along its invertible sizes under \(a_n=o(n/\log n)\).
Each block uses its own eligible active color and the direction test at degree \(2q\).
The finite intersection of the block events suffices despite shared entries.
On simultaneous invertible sizes summing and dividing by \(m\) gives (1).
On eventual common zeros the multiplicative equality holds with zero exponent error by the separate rank equivalence, which needs no growth bound.
If all blocks are noiseless, the empty product is one and the determinant modulus is constant after taking the root.

Fix the deterministic schedule from F0502 using the sequence of marginal laws.
The measurable site selection then uses only the sample at that size, so the failure events in (1) are independent under the product coupling of complete sizes.
For fixed tolerance, divergence of either failure sum would make the probability of avoiding that failure on each fixed tail zero, by bounding the tail product by the exponential of the negative sum.
This contradicts (1) for that coupling and proves summability for the common marginals.

### Diagonal criterion and modes

For each noisy block F0518 uses both joint kernel tests and the column bound without exceptions on the selected colors.
The directional color need not belong to this subset.
Eventual invertibility requires no rate on \(a_n\).
With the stated rate the singleton evaluation gives precisely the block contribution to \(F(y_i)\), including zero singular values with zero contribution.
The same divisor \(mn\) gives (2).
Since \(x\) is finite and \(R>0\), the pathwise limits and upper limits follow, including an infinite upper limit.
The tail product argument applied to \(S_n>\varepsilon\) proves necessity for all couplings, and a union bound on tails at countably many rational tolerances proves sufficiency.
These arguments restrict to each prescribed infinite set of sizes.

All colors and blocks at site \(i\) enter a single \(u_i\), and these variables are independent across sites.
For nonnegative \(S_n\), convergence to zero in probability is equivalent to \(\mathbb E e^{-S_n}\to1\) by boundedness and the positive deficit at every fixed positive threshold.
The product of the individual Laplace factors lies between one minus the sum of their deficits and the exponential of the negative sum.
This proves (3) by comparison with \(\min(u_i,1)\).
For \(a_i=\mathbb E(e^{p u_i}-1)\), the bounds \(1+\sum_i a_i\le\prod_i(1+a_i)\le e^{\sum_i a_i}\) give the equivalence of (4) with \(\mathbb E G_n^p\to1\), also allowing infinite expectations.

### Upper estimate and necessity for every positive power

Apply the row bound separately to the diagonal factors of the triangular pencil.
In sitewise singular bases the divided diagonal noise has norm at most one, and division contracts the drift and every off-site block.
The latter blocks have squared row norms bounded by a fixed multiple of \(\sum_j|W_{j,il}|^2\) for each \(l\ne i\).
The product of all row divisors is \(e^{mnS_n}\).
Thus Hadamard gives (5) with the stated \(Z_n\), using \(b_0\) rows per site.
The bound is independent of the choices of singular bases and involves no diagonal data.
Each complex upper entry and its reflection constitute one independent coordinate incident to two factors.
Successive Cauchy–Schwarz and concavity at \(r b_0/(mn)\le1\) yield
\[
  \mathbb E Z_n^r
  \le\prod_i(\mathbb E H_i^2)^{r b_0/(2mn)}
  \le [C^2(1+d)]^{r b_0/(2m)}
\]
for large \(n\), using unit raw upper second moments in \(d\) colors.
This requires no independence of the real and imaginary parts.

Under (4), \(G_n^p\ge1\) gives convergence to one in absolute mean and hence \(G_n\to1\) in probability.
On \(G_n>2\), \(G_n^p\le (G_n^p-1)/(1-2^{-p})\), so independence of \(Z_n\) and \(G_n\) makes the contribution of \(R_n^p\) there tend to zero.
On the complement (5) gives an eventual uniform bound on \(\mathbb E[R_n^{2p}\mathbf1_{\{G_n\le2\}}]\).
These estimates also control the powers of the differences by \(|R_n-R|^p\le 2^p(R_n^p+R^p)\).
Together with (2) they give convergence in absolute mean of order \(p\).

For necessity, a failure of uniformity at fixed tolerance would give a subsequence and deterministic choices of one site and one real vector per size with failure probabilities bounded away from zero.
Leaving other sizes unchanged constructs one admissible array, since the cost in each truncated diagonal average is at most \(1/n\) and all off-diagonal tests are unchanged.
Formula (2) for that array contradicts those probabilities.
The event uses the offset recomputed after replacement, so integrating the remaining coordinates against their unchanged product law yields the conditional success bound given \(y_i\).
This bound holds for each site separately and does not condition on the other diagonal vectors simultaneously.

The pointwise lower bound \(G_n^p\ge1+\sum_i(e^{p u_i}-1)\) only needs the conditional estimate on each individual term.
Truncating those terms and then increasing the truncation gives the claimed lower bound even for infinite expectations once \(\delta_n<1\).
Absolute mean convergence implies \(\mathbb E R_n^p\to R^p\) by the reverse norm inequality for \(p\ge1\) and \(|a^p-b^p|\le|a-b|^p\) for \(a,b\ge0\) and \(0<p<1\).
Hence \(\limsup_n\sum_i a_i\le e^{p\varepsilon}-1\) for every \(\varepsilon>0\), proving (4).

### Second moments and review limits

One may take \(C_1\) at least the total noisy channel count and \(C_2\) at least every \(\sum_j\|B_{\alpha j}\|\), both at least one.
For \(Y_i=C_2\max_j|W_{j,ii}|\), (D-trunc) bounds the mean exceedance probability at one by \(o(1)\).
Cauchy–Schwarz against that indicator and the normalized second moment bound give \(\sum_i\mathbb E(Y_i-1)^+=o(n)\).
Independence then gives the exponential moment bound at \(mn/C_1\), hence a tail bound \(\exp(-mn\varepsilon/C_1+o(n))\) and, by concavity at \(pC_1/(mn)\), \(\mathbb E G_n^p\to1\).
Bounded average raw second moments imply both diagonal assumptions after division by \(\sqrt n\).

I checked the applicable prior coverage for [the free identities](Yin_R_F0389_v15.md#all-affine-scalar-contracts), [array normalization](Yin_R_F0395_v4.md#finding), [site selection](Yin_R_F0506_v1.md#finding), [directions](Yin_R_F0519_v1.md#finding), [exposed minors](Yin_R_F0520_v1.md#finding), [diagonal contributions](Yin_R_F0522_v1.md#finding) and [independent products](Yin_R_F0469_v1.md#finding).
For sources I reused the checks of [Meckes, Theorem 2.1, p. 7](Yin_R_F0512_v1.md#finding) for complex singular bases and [the row estimate](Yin_R_F0395_v1.md#parity-and-moments) for Hadamard and the two-incidence case of Finner's inequality.
I found no unresolved source issue in the new argument.
I accepted the established inputs at the checked interfaces without re-auditing their full chains or external proofs.
The moment criteria concern roots and give no negative logarithm integrability.
The additional entry tests restrict the array class, and this review makes no completion decision for either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Prescribed determinants](../../claims/Yin_C_F0519_v1.md#statement) | Both normalizations, degenerate cases, direction hypotheses, zeros, ratio and summability in (1). |
| [Finding](#finding) | [Diagonal criteria](../../claims/Yin_C_F0519_v1.md#column) | Additional conditions, (2)–(4), all modes, upper limits, subsequences and second moments. |
| [Finding](#finding) | [Block product](../../claims/Yin_C_F0519_v1.md#blocks) | Complete proof beginning with the triangular product, rank events, coupling and Laplace arguments. |
| [Finding](#finding) | [Independent bound](../../claims/Yin_C_F0519_v1.md#upper) | Row contractions, incidence, exponents, (5) and sufficiency of (4). |
| [Finding](#finding) | [One site](../../claims/Yin_C_F0519_v1.md#lower) | Uniform replacements, conditioning, truncation and necessity for every fixed positive power. |
| [Finding](#finding) | [Second moments](../../claims/Yin_C_F0519_v1.md#second) | Exceedance probability, exponential bound, summability and all fixed powers. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Normalization, independence, arbitrary coupling, (L-off) and uncentered (D-trunc). |
| [Finding](#finding) | [Affine scope](../../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Fixed matrix tuple, free value and modes on the stated class. |
| [Finding](#finding) | [Scalar scope](../../tasks/Yin_T_F0014_v2.md#strengthened-conclusions) | Fixed polynomial and prescribed shift, singular cases and root power range. |
| [Finding](#finding) | [Word chains](../../claims/Yin_C_F0385_v15.md#linearization) | Pivot, finite and free determinants, scaling and nonconstant case. |
| [Finding](#finding) | [Strict blocks](../../claims/Yin_C_F0385_v15.md#blocks) | Deficits, tight flags, orthonormal bases and constant blocks. |
| [Finding](#finding) | [Free triangular identity](../../claims/Yin_C_F0385_v15.md#coupling) | Coefficient-only identity for the weighted sum of free logarithms. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0385_v19.md#proof) | Common finite and free divisor for pencils and scalar evaluations. |
| [Finding](#finding) | [Site choice](../../claims/Yin_C_F0502_v1.md#ordinary) | Deterministic schedule and measurable choice under the product coupling. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_F0515_v1.md#statement) | Normalized entries, active color, degree, tests and growth rate by block. |
| [Finding](#finding) | [Exposed determinant](../../claims/Yin_C_F0516_v1.md#statement) | Numerical zero criterion and (4) on random invertible sizes. |
| [Finding](#finding) | [Column tests](../../claims/Yin_C_F0518_v1.md#statement) | Joint kernels and truncated variance in all columns of the selected colors. |
| [Finding](#finding) | [Diagonal formula](../../claims/Yin_C_F0518_v1.md#strict) | Eventual invertibility and numerical (5), including applicability after replacement. |
| [Finding](#finding) | [Laplace products](../../claims/Yin_C_F0465_v1.md#modes) | Independent nonnegative site variables and both product criteria. |
| [Finding](#finding) | [Row estimate](../../claims/Yin_C_F0385_v16.md#moments) | Hadamard and two incidences per complex upper entry with modified exponents. |
| [Finding](#finding) | [Row sources](Yin_R_F0395_v1.md#parity-and-moments) | Reused Hadamard and Finner source checks. |
| [Finding](#finding) | [Singular bases](Yin_R_F0512_v1.md#finding) | Reused source check for singular decomposition of complex site matrices. |
