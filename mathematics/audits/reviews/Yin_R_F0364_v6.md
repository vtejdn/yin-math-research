---
author: Yin
---

# Independent proof review of Hermitian pencils with a positive diagonal support difference

<a id="diagonal-support-whole-proof"></a>
## Finding for the full input-law extension

Review performed on 2026-12-01T18:19 UTC for Yin.
A separately assigned reviewer outside development of this distributional extension examined the fixed [statement](../../claims/Yin_C_F0356_v6.md#statement), complete [argument](../../claims/Yin_C_F0356_v6.md#argument) and necessary mathematical inputs below.
The reviewer had independently inspected the preceding v4 and v5 sign-model arguments.
No working draft, development dialogue, author explanation or previous review of v6 was consulted before this finding.
The claimed original-law floor and ordinary logarithmic conclusions follow at every prescribed real energy under the stated assumptions.
In particular, the argument allows the real and imaginary parts of a single upper entry to be dependent, and the two endpoint components need not be atoms.
The high-probability row and diagonal bounds use the stated all-moments assumption.

### The row and the scalar Dyson roots

Further reduction to irreducible variable coefficients preserves their scalar square sum, drift and positive support difference.
On each such summand the difference is a positive definite real linear combination and therefore excludes a joint anticommuting direction.
This is the only use of its sign in the v5 root analysis.
The same scalar semicircle solution has an isolated root throughout the complex channel algebra at interior, exterior and edge energies.
Wick recursion on each reducing summand gives the asserted semicircle target with the usual channel-dimension weight.

In a column from a fresh physical site, each strict upper random coordinate occurs just once, as itself or its Hermitian conjugate depending on which side of that site it lies.
The coordinates remain independent from one another and the minor, with mean zero and absolute second moment one in either orientation.
The quadratic expectation of \(x^* D x\) is \(\operatorname{Tr}D\); no unpaired second moment of a complex coordinate enters.
The block map bound and two independent parts of a random split yield \(C_p\|D\|_{\rm HS}\) for the off-diagonal centered form, using conditional symmetrization and the scalar sign inequality.
For the diagonal terms, \(|x_j|^2-1\) uses the raw \(2p\)-th moments and the same linear moment estimate.
This handles fixed moments separately for each desired probability exponent and pays the \(O(N^5)\) site and grid count by choosing \(p>128(D+7)\).
The threshold is conditional on the minor before any norm guard on the full resolvent.
Under the site-block guard, Ward's identity gives a centered error \(O(N^{1/128}/\sqrt{N\eta})=O(N^{-1/128})\) down to \(\eta=N^{-31/32}\).
The partial-trace replacement error is \(O((N\eta)^{-1})\), and the all-diagonal guard contributes \(O(N^{-1/2+\delta})\).
Thus the v5 positive-height contraction, compact annular gap and \(N^{-4}\)-mesh induction apply on the full complex algebra with the required arbitrary polynomial failure.

### Exact diagonal law and predictable path

Continuity of the Hermitian coefficient sum and strict positivity at the two support points give disjoint bounded neighborhoods with a common lower and upper increment bound.
For \(\alpha\) equal to their smaller mass, subtraction of \(\alpha\mu_-\) and \(\alpha\mu_+\) from \(\mu\) leaves a nonnegative measure because the neighborhoods are disjoint.
At an active site, averaging the two independent candidate endpoints has mass \(\alpha\) on each component; the normalized residual law at inactive sites restores the entire law \(\mu\) exactly.
Thus the observed tuple has the original joint coordinate law even though the components separately can correlate its colors; independent sites and strict upper entries retain their original independence.
When \(2\alpha=1\) the residual part is absent, and a deterministic diagonal in some unused colors causes no change to the construction.
For the original sign model, any allowed sign difference \(2d\) is realized by two actual joint support words.

Conditional on the number \(r\) of active sites, the binomial count \(Q\) is independent of every candidate endpoint and of the uniformly ordered path.
Conditional on that count, the selected upper sites form precisely a uniform subset of the active set.
The remaining lower sites are therefore correctly transferred together with the observed matrix by conditioning the augmented sample on the central pair of counts.
The central tails are \(O(N^{-10})\), and the central probabilities lose at most a fixed power of \(N\) when \(p=2\alpha\) is fixed; the first count is deterministic if \(p=1\).
No local law is conditioned on specified endpoint values.
For the separate path-wide diagonal guard, active values belong to bounded sets and the residual law is dominated by \(\mu/(1-p)\) when \(p<1\).

The deleted-diagonal projection depends only on the off-diagonal inputs.
On the original guard the all-diagonal removal has norm \(O(N^{-1/2+\delta})=o(N^{-1/3})\) for \(\delta<1/6\).
The resolvent comparison and Ward identity bound \(PD_iP\) by \(C N^{-1/3}\).
The original active-lower selectors are independent Bernoulli variables of parameter \(\alpha\), independent of this projection.
Symmetrizing them and conditioning on the magnitudes of the differences gives independent fair signs on the retained indices, with variance sum bounded by \(C N^{-1/3}I\).
The stated matrix sign moment bound gives arbitrary polynomial failure at threshold \(\alpha/2\).
This present-state estimate survives central conditioning.
With endpoints exposed and the ordering revealed only through \(q\), the next \(l\) positions are still uniform in \(J_q\).
The weighted sampling estimate on \(V_q\) costs net entropy \(O(N^{1/32}\log N)\), dominated by the \(l/(Na)\) lower-tail exponent, with arbitrary polynomial failure before the union over future states.

### Crossing, normalization and probability limits

All realized batch increments are positive semidefinite and dominate the same fixed multiple of \(N^{-1/2}\) on their sampled sites.
The min-max comparison gives a change greater than \(2N^{-3}\) and hence at most \(l\) visits for each eligible index.
Shifting the initial near-zero spectrum to \(2a\) changes each inertia count by at most \(O(Na)\); the dyadic bound gives \(\operatorname{Tr}|K'|^{-1}=O(N\log N)\).
At this stage the filtration includes every candidate increment but no future position.
Averaging the still-uniform subset and using its deterministic upper matrix bound controls the conditional displacement by \(C(q_+-q_-)/(\sqrt N(r-q_-))\) times the identity.
It can be tested against the initial \(|K'|^{-1}\) and its own guard.
This yields \(O((\log N)^{3/2})\) in the expected index count; no later events were conditioned upon for this estimate.
The two endpoint counts, maximum binomial atom and visit bound thus give \(O(lN^{-1/2}(N^{1/32}+(\log N)^{3/2}))=O(N^{-1/4})\).
A finite union over the original summands allows separate endpoint couplings and does not impose independence across summands.

Finally, finiteness of the weighted free logarithm justifies the polynomially clipped almost-sure limit on all dimensions using the two-moment part of v40.
The ordinary log equals the clip outside the floor failures; their probabilities vanish on the full sequence and sum on dyadic sizes.
The clipped value is an upper bound in every dimension.
These three facts establish precisely convergence in probability, dyadic almost-sure convergence and the every-coupling full-dimension almost-sure limsup at each prescribed energy.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Distributional extension](#diagonal-support-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Distributional extension](#diagonal-support-whole-proof) | [Exact v6 theorem](../../claims/Yin_C_F0356_v6.md#statement) | Original entry laws, support and coefficient conditions, all energy and coupling quantifiers. |
| [Distributional extension](#diagonal-support-whole-proof) | [Complete v6 proof](../../claims/Yin_C_F0356_v6.md#argument) | Complex upper-coordinate estimates, the original diagonal law, spectral flow and logarithmic limits. |
| [Distributional extension](#diagonal-support-whole-proof) | [Complex Schur rows](../../claims/Yin_C_F0356_v6.md#upper-rows) | Reflections, absolute second moment, higher moments, grid error and unbounded diagonal guard. |
| [Distributional extension](#diagonal-support-whole-proof) | [Endpoint mixture](../../claims/Yin_C_F0356_v6.md#endpoints) | Original joint diagonal law, normalized residual, random endpoints and central count conditioning. |
| [Distributional extension](#diagonal-support-whole-proof) | [Available lower sites](../../claims/Yin_C_F0356_v6.md#available) | Deleted projection, Bernoulli selectors and next-site predictability. |
| [Distributional extension](#diagonal-support-whole-proof) | [Random increment comparison](../../claims/Yin_C_F0356_v6.md#crossing) | Uniform lower increment, expectation at the initial endpoint, all-size floor and limiting logarithms. |
| [Distributional extension](#diagonal-support-whole-proof) | [Reducing blocks and free log](../../claims/Yin_C_F0356_v5.md#argument) | Scalar-square Wick calculation and direct-sum channel normalization. |
| [Distributional extension](#diagonal-support-whole-proof) | [Root isolation](../../claims/Yin_C_F0356_v5.md#dyson-roots) | Positive combination and isolation at interior, exterior and both spectral edges. |
| [Distributional extension](#diagonal-support-whole-proof) | [Bounded-block continuation](../../claims/Yin_C_F0356_v5.md#weak-law) | Positive-height initialization and descent from the simultaneous conditional error event. |
| [Distributional extension](#diagonal-support-whole-proof) | [Sign moments and sampling](../../claims/Yin_C_F0356_v1.md#negative-sites) | Conditional matrix moment estimate and fixed-size projection sampling. |
| [Distributional extension](#diagonal-support-whole-proof) | [Min-max and inertia](../../claims/Yin_C_F0356_v1.md#crossings) | Deterministic gain and rank cost of the endpoint surgery. |
| [Distributional extension](#diagonal-support-whole-proof) | [Two-count path](../../claims/Yin_C_F0356_v2.md#argument) | Central tail and atom bounds applied to fixed positive active mass. |
| [Distributional extension](#diagonal-support-whole-proof) | [Endpoint index count](../../claims/Yin_C_F0356_v2.md#crossings) | Expected eligible count and marginal floor from the independent binomial index. |
| [Distributional extension](#diagonal-support-whole-proof) | [Clipped logarithm](../../claims/Yin_C_F0186_v40.md#determinant) | Finite-target clipped limit before the separate translation-modulus estimate. |
