---
author: Yin
---

# Fixed clusters at the imaginary point for the shared three-color product

<a id="fixed-cluster-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T18:21 UTC a separately assigned reviewer for Yin checked the [fixed theorem](../../claims/Yin_C_F0373_v3.md#statement) for \(M=SBS-iJ\) in the specified heavy-tailed first-color and two sign-color model.
I independently reviewed the preceding [coefficient](Yin_R_F0380_v1.md#power-law-sign-whole-proof) and [sparse-mask](Yin_R_F0380_v2.md#frozen-sign-whole-proof) versions and reused those findings within their respective scopes.
I did not develop this version, see its draft, receive a proof-generation discussion or author explanation, or consult a previous review of it.
I checked the new tolerances, global edge counts, perturbation estimates, finite-dimensional Gaussian argument and return to the original marginals.
I find the stated joint probability limit justified for every fixed \(k\), together with the conditional rate explicitly given for \(k=1\).

### True flips and simultaneous relative tests

The physical update has exactly the three terms \(XETE^{\mathsf T}+ETE^{\mathsf T}X+ZETE^{\mathsf T}Z\) before the \(S\) factors and the \(2/\sqrt N\) flip size.
Under a unitary Takagi congruence, each lift \(W_\pm\) has low coordinates \(I\) and its high residual is zero for its own matrix.
Expanding the mixed product using these two identities and ordinary transpose gives \(F_+-F_-=W_+^{\mathsf T}(M_+-M_-)W_-\).
Subtracting the high-block equations at the two completions gives (2) with the inverse from the plus state.
The uniform masked perturbation and fixed cutoff \(1/2\) give inverse norm at most three at both states.
This bounds the bilinear error in (3) by \(6\|U_e\|^2\|\xi_-\|^2/\sqrt N\) also for complex lifts.

To strengthen the erasure tolerances, keep the spectral cutoff and net constants from [the fixed erasure proof](../../claims/Yin_C_F0373_v1.md#erasures), then decrease \(\delta_0\).
The \(X\)-residual bound with weight \(1+|\mu|\) cancels the stretching of the net coordinates outside \(I\).
Rounding either center on the \(N^{-15}\) mesh costs \(o(1)\) even after multiplication by \(1+|\mu|\le1+2N^6\).
The projected \(Z\)-residual fits the same independently tested rectangle radius, with the original entropy slack.
Rows off \(I_*\) equal the corresponding rows of the truncated first color and have operator norm collectively \(O(L)\), where \(L=K_1\log N\).
Their column norms have the same bound by symmetry.
The sum of squared features on these sites is consequently \(O(L^2)\).
Removing the additional sites with excessive features uses only the allowed fixed fraction of vertices.

For remaining rows \(a,b,c'\), if \(\|a\|\) is small, \(\|c'\|^2\le\delta+2L\|a\|\) contradicts the first erasure exclusion at sufficiently small \(\delta<cL^{-4}\).
Otherwise \(|\mu|=O(L)\), \(|\lambda|=O(L^2)\); the transpose projections from the rank-three calculation bound the weighted \(X\)-residual by \(CL^2(\delta+K\sqrt\delta)\) and the \(Z\)-residual by \(\sqrt\delta\).
The second exclusion therefore applies on the same event.
Successive deletions and the diagonally dominant order-four test give a linear matching and then a positive fraction of strict upper edges at the \(c/(NL^4)\) coefficient threshold.
The argument leaves a fixed positive budget also after the further \(\gamma N/8\) prescribed deletions needed for a cluster.
Mark-sampling tails of order \(\exp(-cA_0N\log N)\) cover the \(N^{-10}\)-mesh of all vectors and the \(2^N\) additional deletion sets.
The \(O(N^{-8})\) change in \(G\) and the \(O(LN^{-10})\) change in the light-site features preserve both thresholds.
Consequently these are a simultaneous geometric property of the frozen background and marks even when \(w\) depends on the full configuration.

For a low residual the lift \(v=W(y)x\) obeys \(\|v\|\ge1\) and \(\|M(y)v\|=\|F(y)x\|\).
With the uniform norm control on \(Y(y)\) and \(\delta'=1/48\), \(\|Sv\|\ge cN^{-1/4-3\delta'/2}\).
Setting \(w=Sv/\|Sv\|\) gives \(\xi^{\mathsf T}K_e\xi=2\|Sv\|^2G_{ab}(w)\) and \(\|\xi\|^2=\|Sv\|^2(\|f_a(w)\|^2+\|f_b(w)\|^2)\).
At the strong edges their relative comparison is at least \(cL^{-6}\), whereas the actual flip error coefficient is \(O(N^{-1/3+\delta'}L^2)\).
The resulting absolute lower bound \(cN^{-2-3\delta'}L^{-4}\) exceeds \(N^{-9/4}\).
The stated rotating-kernel example has the claimed affine lift and cancels all pure squares in its effective entry.
Its remaining kernel moves with \(t\), and the fixed-vector response is exactly \(4/(k^2(1+t^2))\).
It correctly identifies why single-edge responses alone cannot prove the marginal theorem.

### An isolated value and the refresh distribution

Starting at an arbitrary configuration in the isolated event, the uniform sample of \(\ell=\lfloor N^{1/200}\rfloor\) marks is independent of that configuration's own Takagi coordinates.
The high-probability \(|I_*|\le N^{2/3}\), the maximal marked degree and the feature-energy estimate bound the probability of sampling any bad endpoint by \(O(\ell(N^{-1/3}+N^{-2/100}))\).
A positive fraction of marks are strong; the hypergeometric variance controls failure to retain a positive fraction of the sampled ones by \(O(1/\ell)\).
On the good sample the entire batch change is \(O(\ell N^{-1/3+\delta'}L^2)=o(g)\), \(g=N^{-1/4}\), for all assignments of the refreshed signs.
Its complementary inverse norm is then at most \(2/g\).
After scaling relative to \(b_*=\|Sv\|^2N^{-3/2}L^{-4}\), the Schur error is \(O(\ell^2 N^{-1/3+\delta'+1/4+2/100}L^8)=o(1)\).
Also \(N^{-3}=o(b_*)\) and the triangular factors have inverse norms at most two.
Thus small \(s_1\) at the refreshed configuration forces the scalar affine part into a disk of radius \(o(b_*)\).
The surviving linear sign coefficients have modulus at least \(cb_*\).
Projection onto a real component and the sign antichain estimate give \(O(\ell^{-1/2})\); this and the batch failures together are \(O(N^{-1/400})\).
The adaptive old vector is fixed during this conditional comparison.

Conditional on the chosen marks to refresh and the outside signs, old and new signs on these coordinates are independent with the same uniform law.
Jensen gives the lower bound \(p^2\) on the joint probability of the original event in both copies, where \(p\) is its probability given the frozen information.
This is applied to the full refresh operation, including the batches previously charged as failures.
The upper bound is \(p\,O(N^{-1/400})\) on a background of probability \(1-o(1)\).
It gives the stated conditional rate for the joint event, without conditioning on spectral separation alone.

### Finite clusters and arbitrary symmetric drifts

In the event \(s_1\le N^{-3},\ s_{k+1}\ge g\), the Takagi low space below \(g\) has dimension \(1\le d\le k\).
Every unit vector there has residual at most \(g\), giving the same uniform lower estimate on \(\|Sv\|\).
Consequently \(W=(U_l^*S^2U_l)^{-1/2}\) exists, \(\|W\|\le CN^{1/4+3\delta'/2}\), and \(SU_lW\) is an isometry.
For the \(d\) fixed basis vectors of its range, deleting the light sites with excessive features uses at most \(\gamma N/8\) vertices by choosing \(C_k\) large.
Their common regular set therefore leaves sufficiently many strong edges separately for each direction.
The \(N^{-5}\)-net in this \(d\)-dimensional sphere costs only \(\exp(O_k(\log N))\), smaller than the \(\exp(-c\ell)\) sampling tail for each point.
The net error in \(G\) preserves the strong-edge lower bound.
The looser bound needed on all sampled endpoints has failure \(o_k(1)\) by the same degree estimate applied to the \(d\) basis vectors.

The off-diagonal coupling in the old Takagi basis has norm \(o(g)\).
After the congruence by \(W\), the uniform sampled feature bounds control the correction in operator norm by \(o_k(b)\), \(b=N^{-3/2}L^{-4}\).
Congruence costs at most \(\|W\|^2\) in the upper bound inferred for the low least singular value.
Hence the normalized affine matrix, after division by \(b\sqrt\ell\), must have least value \(o_k(\ell^{-1/12})\) if the refreshed full matrix has \(s_1\le N^{-3}\).
The nonregular sampled signs can be frozen at arbitrary values: their contribution changes the drift, while the independent regular signs provide matrices of norm \(O_k(L^6)\) and the uniform covariance floor (12) in every complex bilinear direction.

Smoothing the small-singular-value indicator in fixed-dimensional real Hilbert--Schmidt coordinates at \(\rho=\ell^{-1/12}\) gives the claimed majorant/minorant by the singular-value Lipschitz bound.
Replacing signs with real Gaussians costs \(O_k(\rho^{-3}L^{18}\ell^{-1/2})=o_k(1)\).
The covariance square root requires at most \(d(d+1)\) real Gaussian coordinates with matrices \(H_j\) of norm \(O_k(L^6)\).
The bilinear-direction variance floor survives every complex isometric congruence including that chosen later from a deterministic Takagi drift decomposition.

In each nonzero compression, any further unit Takagi coordinate \(x\) detects some \(H_j\) with \(|x^{\mathsf T}H_jx|\ge c_k\).
Starting from at least one large singular value of a detected matrix, adding one of \(\pm tH_j\), \(t=c_ka/L^{12}\), to a combination with \(r\) large coordinates of size at least \(a\) produces an invertible \((r+1)\)-coordinate block with least value at least another constant times \(t\).
Indeed the old inverse costs \(2/a\), the new scalar has modulus at least \(tc_k\) for one sign, and its Schur error is \(O_k(t^2L^{12}/a)\).
The triangular elimination has uniformly bounded factors.
Compression interlacing transfers these \(r+1\) singular values to the whole matrix.
Iteration at most \(k\) times and normalization give an actual real unit coefficient direction with determinant at least \(L^{-D_k}\).

For unbounded deterministic drift one of the \(k+1\) disjoint scale intervals is empty of its at most \(k\) singular values.
The large drift block remains invertible on \(\|G\|\le L^8\); the latter bound has probability \(1-o_k(1)\) by fixed Gaussian dimension.
Eliminating that block costs \(2L^{16-M_{j+1}}\) in the small block; its own norm is at most \(L^{M_j}+L^8\).
The prescribed finite list of exponents makes the inferred upper bound on the uncorrected low determinant at most \(L^{-D_k-2}\), even after multiplying by the other \(q-1\) low singular values.
This also covers the all-low case; the all-high case cannot have a small value on the norm guard.
Rotate the independent Gaussian coordinates along the detected real direction in this low space before imposing the norm guard.
Conditional on the orthogonal coordinates its degree-\(q\) determinant has leading coefficient of modulus at least \(L^{-D_k}\).
An absolute value smaller than \(L^{-D_k-2}\) thus requires distance at most \(L^{-2/q}\) to one of at most \(q\) complex roots, giving \(O(qL^{-2/q})=o_k(1)\) under a bounded real Gaussian density.
This is uniform in the drift and hence in the values of the frozen nonregular signs.

The full refresh and Jensen argument now applies to the joint event with \(s_{k+1}\ge g\); a refreshed configuration satisfying that event in particular has small \(s_1\).
Averaging the conditional bound over the good background and adding its \(o(1)\) exceptional probability proves the claimed all-dimension marginal limit for each prescribed fixed \(k\).
The constants and decay thresholds in the net, covariance and Gaussian determinant bounds depend on \(k\); the proof furnishes neither a growing-cluster statement nor a summed deviation rate across dimensions.
It also leaves the ordinary determinant limsup at \(i\) open.

The fixed v1 and v2 inputs were checked at their already-reviewed scopes, and their changed use in (5), (6), the transfer to every completion and the new batch probabilities were checked directly.
The elementary Takagi, binomial, Gaussian comparison and polynomial arguments were verified at their stated finite-dimensional interfaces; no external proof of an unrestricted least-value theorem is assumed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#fixed-cluster-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#fixed-cluster-whole-proof) | [The joint marginal event](../../claims/Yin_C_F0373_v3.md#statement) | Both scales, fixed cluster size, all dimensions, frozen rate in the isolated case and unrestricted across-size couplings. |
| [Whole-proof finding](#fixed-cluster-whole-proof) | [Full proof](../../claims/Yin_C_F0373_v3.md#argument) | Exact sign model, finite-rank update, simultaneous response, multi-sign refresh, comparison and marginal conclusion. |
| [Whole-proof finding](#fixed-cluster-whole-proof) | [Physical edge update](../../claims/Yin_C_F0373_v3.md#flips) | Factoring all three appearances of a strict upper middle sign. |
| [Whole-proof finding](#fixed-cluster-whole-proof) | [Mixed two-lift identity](../../claims/Yin_C_F0373_v3.md#mixed-flip) | Takagi-space normalization, actual complementary inverse and relative error. |
| [Whole-proof finding](#fixed-cluster-whole-proof) | [Simultaneous strong edges](../../claims/Yin_C_F0373_v3.md#relative-edges) | Strengthened erasures, feature regularity, matching, mask concentration and adaptive vectors. |
| [Whole-proof finding](#fixed-cluster-whole-proof) | [Moving-kernel example](../../claims/Yin_C_F0373_v3.md#rotating-kernel) | Affine lift with a moving singular vector at all sign vertices. |
| [Whole-proof finding](#fixed-cluster-whole-proof) | [Isolated-value probability](../../claims/Yin_C_F0373_v3.md#isolated-marginal) | Sampled edges, quantitative remainder, scalar antichain and conditional-to-marginal passage. |
| [Whole-proof finding](#fixed-cluster-whole-proof) | [Fixed finite clusters](../../claims/Yin_C_F0373_v3.md#finite-clusters) | Isometric normalization, frozen common regular sites, finite-dimensional net and arbitrary cluster rotations. |
| [Whole-proof finding](#fixed-cluster-whole-proof) | [Uniform Gaussian estimate](../../claims/Yin_C_F0373_v3.md#finite-gaussian) | All complex symmetric drifts, compressed covariance, invertible real direction and polynomial sublevel bound. |
| [Whole-proof finding](#fixed-cluster-whole-proof) | [Row erasures](../../claims/Yin_C_F0373_v1.md#erasures) | Independence and the weighted-net proof with the recalibrated residual tolerances. |
| [Whole-proof finding](#fixed-cluster-whole-proof) | [Rank-three count](../../claims/Yin_C_F0373_v1.md#matching) | Transpose projection, diagonal-dominance thresholds and count after further physical deletions. |
| [Whole-proof finding](#fixed-cluster-whole-proof) | [Sparse marked signs](../../claims/Yin_C_F0373_v2.md#thin-mask) | Original sample, maximum degree, uniform perturbation and truncated/large first-color bounds. |
