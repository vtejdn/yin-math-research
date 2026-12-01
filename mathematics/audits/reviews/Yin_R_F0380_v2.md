---
author: Yin
---

# Sparse sign observations on the frozen small singular space of a shared Wigner product

<a id="frozen-sign-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T18:05 UTC a separately assigned reviewer for Yin checked the [fixed theorem](../../claims/Yin_C_F0373_v2.md#statement) and its complete proof.
I did not develop this version, see its draft or receive any development discussion, author explanation or previous verdict on it.
My [earlier independent review](Yin_R_F0380_v1.md#power-law-sign-whole-proof) covers the original spectral law, row erasures and scalar coefficient conclusions of v1 used here.
I independently reconstructed the sparse-mask geometry, quantitative rank estimate and conditional restriction to the new frozen singular space.
I find the stated conclusions valid with the following conditioning and size thresholds.

### The sampling experiment and its approximation error

An edge is one independent strict upper sign together with its reflected position.
Conditioning on the independent mask and all unmarked signs leaves the marked signs independent and fair, with every diagonal already exposed.
For each fixed vector, v1 supplies a positive fraction of the \(N^2\) available large coefficients, so the binomial lower-tail exponent is of order \(A_0N\log N\).
This beats the complex \(N^{-51}\)-net entropy when \(A_0\) is sufficiently large, and the \(O(N^2)\) Lipschitz bound transfers the modulus floor with the stated constant loss.
The resulting marked scalar estimate holds for vectors chosen using all unmarked signs.
The maximal marked degree is \(O(\log N)\) on a mask event of probability tending to one.

For the specified first-color law, a normalized edge exceeds one with probability \(O(N^{-3/2})\).
The expected count of three-edge stars is \(O(N^{-1/2})\), and the union-bound cost for an entry above \(N^{1/6+\delta}\) is \(O(N^{-3\delta})\).
Thus the large-edge norm is bounded by the maximum row sum of two such entries on the corresponding event.
For smaller entries, the row sums of the truncated squares have exponential moments bounded at a fixed argument, giving a uniform \(O(\log N)\) row bound after taking a union.
The conditional matrix sign moment inequality applies to selfadjoint reflected-edge matrices of either sign and has variance matrix equal to that diagonal row-sum matrix.
Moment order proportional to \(\log N\) gives the claimed \(O(\log N)\) truncated norm.
Combining gives the high-probability \(O_\delta(N^{1/6+\delta})\) norm.
Irrespective of the values assigned to the marked signs, the erased matrix difference has norm at most the maximum marked degree divided by \(\sqrt N\).
After left and right multiplication in \(C\), choosing \(\delta=1/48\) gives \(O(N^{-1/8}\log N)\).
Since \(C_0-iJ=(C_0-i)+2iQ\) and \(C_0\) is Hermitian, at most \(\operatorname{rank}Q\) singular values can be below one.
The distance from a completed near-kernel vector to the frozen space has the stated larger order \(O(N^{-1/16}\log N)\).

### Vector concentration after a small output erasure

Every nonzero normalized complex coefficient triple gives a full scalar affine polynomial \(aX+bI+cZ\).
The compact-family free count and the fixed-parameter finite weak law permit a fixed small cutoff; an \(O(s\sqrt N)\) Hilbert--Schmidt perturbation between nearby coefficients has at most \(O(s^2N/\tau^2)\) singular values above \(\tau\).
This gives a single background event for the whole coefficient sphere.
The law of large numbers for the independent squared magnitudes needs only their finite mean here.

For each unit \(w\), the row-erasure result leaves at least \(\gamma N\) possible endpoints \(j\) for which \(\|(w_j,(Xw)_j,(Zw)_j)\|\ge N^{-5}\), up to rounding.
Indeed deleting all exceptional endpoints would otherwise leave outside norms \(O(N^{-9/2})\) for both \(w\) and \(Zw\).
I checked the exact equality \(g_{ij}=L_je_i+L_ie_j\); the latter term belongs to \(\operatorname{span}(Xe_j,e_j,Ze_j)\).
Projection off this span and an arbitrary space of dimension at most \(N/8\) costs at most \(N/8+3\) singular directions.
The normalized affine matrix retains at least \(3N/4\) large singular values for large \(N\).
Restricting to any half of its columns loses at most \(N/2+1\) of those, so at least half the columns must have the claimed lower norm by the squared Hilbert--Schmidt bound.
Counting endpoints and removing repeats gives (10) uniformly in \(w,V\) on this same background event.

A uniformly ordered random subset of the marked edges, conditioned only on their total count, has the without-replacement law.
For a fixed \(w\), before \(k=\lfloor N/8\rfloor\) columns are accepted, a fixed fraction is still eligible after at most \(L=O(N\log N)=o(N^2)\) draws.
The conditional Bernoulli lower tail costs \(\exp(-cL)\); the lower bound on the number of marks is a separate single event.
The Euclidean volume of \(k\) accepted columns exceeds \((\tau N^{-5}/8)^k\).
The full unscaled column map has operator norm \(O(N^2)\), since a unit vector of edge coefficients gives a symmetric matrix of Hilbert--Schmidt norm \(\sqrt2\).
More than half its selected singular values below \(N^{-15}\) would bound that volume by \(N^{-6k}\), a contradiction for large \(N\).
Adding columns cannot decrease output Gram eigenvalues.
The resulting deterministic spectrum statement about the mask needs only existence of the auxiliary revealing order, and a successful sampling order guarantees it.
Taking \(A_0\) large makes the same ordered-sampling failure small enough to union over an \(N^{-21}\)-net of real dimension \(2N\).
The \(O(N^2)\) operator Lipschitz bound leaves at least \(\lfloor k/2\rfloor\) singular values above \(N^{-16}\) for every \(w\).

Removing at most \(N/100\) output dimensions, then a span of fewer than \(N/100\) chosen output columns, still leaves at least \(N/40\) singular directions of size \(N^{-16}\).
The Hilbert--Schmidt lower bound with at most \(N^2\) columns gives another direction with distance at least \(N^{-18}\).
These choices can all be made before their middle signs are exposed.
After conditioning on all other marked signs, compare two binary choices at their last different index and project away the earlier vectors.
Their outputs in the quotient by \(E\) differ by at least \(2N^{-18}/\sqrt N>2N^{-20}\).
At most one of the \(2^{\lfloor N/100\rfloor}\) choices can enter the prescribed ball, uniformly over the frozen \(w,u,E\).
This proves the exponential conditional probability at the stated output dimension.

### Negative-rank bound and the actual frozen subspace

The first-color entries removed at raw cutoff \(\sqrt N\) have expected total rank cost \(O(\sqrt N)\).
The raw missing variance is \(O(N^{-1/2})\), and the retained absolute third moment is \(O(\log N)\).
A third-order trace-resolvent remainder is \(O(N^{-5/2}\eta^{-4}\log N)\) per off-diagonal entry, and the second-order variance correction is \(O(N^{-5/2}\eta^{-3})\) there.
The \(N\) zero diagonal coordinates compared to variance-two GOE entries contribute \(O(N^{-1}\eta^{-3})\) in the second-order comparison.
Rank interlacing contributes \(O(N^{-1/2}/\eta)\) for the discarded entries.
For GOE, the two real covariance pairings give \(-\mathbb E m^2-N^{-2}\mathbb E\operatorname{Tr} R^2\) on the right of the trace equation, including the diagonal factor of two.
Bounded row-rank differences give variance \(O(1/(N\eta^2))\).
The quadratic factors at \(\mathbb E m\); its distance to the lower-half-plane root \(-z-m_{\rm sc}\) is at least \(\eta\), giving the stated \(O(1/(N\eta^3))\) transform error.
At \(T=N^{1/24},\eta=N^{-1/12}\), the far-left tail costs \(O(T^{-2})\) by the trace second moment.
Each eigenvalue on the remaining interval below \(-2\) contributes at least \(\pi/2\) to the integrated Lorentz kernel, while the reference integral is \(O(\eta)\) by the semicircle's square-root density.
Multiplication of the worst transform error by interval length \(O(T)\) costs \(O(N^{-1/8}\log N)\).
Hence \(\mathbb E(\operatorname{rank}Q)/N=O(N^{-1/12})\) and Markov gives \(O(N^{-1/24})\) for \(\operatorname{rank}Q>N^{23/24}\).

Take a small fixed \(s_0>0\) so that \(\{S<s_0\}\) has dimension at most \(N/100\) with probability tending to one, by the first-color weak law.
For a unit frozen \(v\in V_0\), \(\|C_0v\|\ge 1-N^{-1/16}\) since \(J\) is unitary.
The polynomial norm guards thus give \(\|Sv\|\ge N^{-4}\) uniformly.
Projecting off \(\{S<s_0\}\), inverting \(S\) there and dividing by \(\|Sv\|\) converts a residual of size \(2N^{-26}\) to an affine output test of radius at most \(2N^{-22}/s_0<N^{-20}\).
The normalized vector and center at this stage are frozen.
On the polynomial rank guard the \(N^{-34}\)-net in \(V_0\) has log-cardinality \(O(N^{23/24}\log N)=o(N)\).
The \(O(N^5)\) operator norm valid for every completion gives transfer error \(O(N^{-29})\).
The exponential estimate survives this union and applies even when the final vector is selected from within \(V_0\) after seeing the completion.

The exponentially small bounds are conditional on good frozen data of one-size probability \(1-o(1)\).
The quantitative tail on \(\operatorname{rank}Q\) is dyadically summable; summability was not proved for every other background guard.
Nothing here excludes cancellation by the image of a complementary component of a true near-kernel vector or proves the determinant limsup at \(i\).
The declared fixed inputs, including the finite-variance semicircle law and matrix sign moment bound, were checked at their needed substitution and hypothesis scope.
The quantitative GOE comparison and combinatorial projection argument are contained in the reviewed proof itself.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#frozen-sign-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#frozen-sign-whole-proof) | [Sparse sign theorem](../../claims/Yin_C_F0373_v2.md#statement) | All model, frozen-information, conditional probability, rank and adaptivity quantifiers. |
| [Whole-proof finding](#frozen-sign-whole-proof) | [Complete proof](../../claims/Yin_C_F0373_v2.md#argument) | Whole proof including discrete observations, perturbation, quantitative GOE comparison and the uniform restricted floor. |
| [Whole-proof finding](#frozen-sign-whole-proof) | [Mask and norm guards](../../claims/Yin_C_F0373_v2.md#thin-mask) | Retention of independent signs, tail law, uniform perturbation, frozen rank and proximity. |
| [Whole-proof finding](#frozen-sign-whole-proof) | [Vector observations](../../claims/Yin_C_F0373_v2.md#many-output-directions) | Simultaneous background geometry, sparse sampling, entropy, rank after erasures and last differing sign. |
| [Whole-proof finding](#frozen-sign-whole-proof) | [First-color edge count](../../claims/Yin_C_F0373_v2.md#edge-count) | Expected-rank rate, dyadic tail and the conditional restricted estimate uniform on the actual frozen space. |
| [Whole-proof finding](#frozen-sign-whole-proof) | [Uniform strict coefficients](../../claims/Yin_C_F0373_v1.md#many-edges) | Positive density of large coefficients before masking. |
| [Whole-proof finding](#frozen-sign-whole-proof) | [Erasure exclusion](../../claims/Yin_C_F0373_v1.md#erasures) | Positive fraction of usable physical endpoints for arbitrary complex unit vectors. |
| [Whole-proof finding](#frozen-sign-whole-proof) | [Scalar antichain](../../claims/Yin_C_F0373_v1.md#fixed-vector) | One-dimensional test conditional on all unmarked signs. |
| [Whole-proof finding](#frozen-sign-whole-proof) | [Matrix sign moments](../../claims/Yin_C_F0356_v1.md#negative-sites) | Conditional finite-magnitude norm control using selfadjoint edge coefficients. |
| [Whole-proof finding](#frozen-sign-whole-proof) | [Uniform full scalar pencils](../../claims/Yin_C_F0352_v1.md#statement) | Small free singular mass on the normalized affine coefficient sphere. |
| [Whole-proof finding](#frozen-sign-whole-proof) | [Weak spectral limits](../../claims/Yin_C_F0186_v4.md#statement) | Fixed-net finite singular counts and the one-color small space near the edge. |
| [Whole-proof finding](#frozen-sign-whole-proof) | [Indefinite determinant identity](../../claims/Yin_C_F0358_v3.md#argument) | The equality of determinant moduli at \(i\) including singular first factor. |
