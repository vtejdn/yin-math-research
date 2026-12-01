---
author: Yin
---

# Review of the ordinary nonreal determinant with a logarithmic improvement in the first-color tail

<a id="thinner-first-color-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T18:51 UTC a separately assigned agent acting for Yin checked the [fixed fifth version](../../claims/Yin_C_F0373_v5.md#statement) and its necessary fixed mathematical inputs.
The reviewer had independently checked the earlier fourth version but did not develop this version, inherit its substantive development context or consult the working draft, development dialogue, author explanations or previous findings on this revision.
The new proof is valid at its stated distributional, spectral and probability scopes.

The symmetric integer law gives centered upper entries with variance one under the specified \(\sigma\)-normalization and positive finite \(\sigma\).
In the truncated-core moment proof, symmetry annuls any shape with an odd edge count and the zero diagonal excludes loops.
For \(v\) vertices and \(e\) different edges, the ratio of \(N^{v-1-e}u^{2\ell-2e}\) to \(u^{2\ell-2(v-1)}\) is \((Nu^2)^{v-1-e}\le1\).
There are at most \(\ell+1\) vertices, so \(d=\lceil u^{-2}\rceil+\ell\) gives \(d-v+1\ge u^{-2}\); normalized injective GOE labelings therefore suffice for every shape.
The extra Gaussian shapes have nonnegative expectation, and the even Gaussian moments for each matching off-diagonal edge are at least one.
This proves the normalized trace moment comparison without a missing multiplicity or a raw fourth-moment assumption.

For the unnormalized GOE, the increment variance of the sphere-indexed quadratic form is \(4(1-(x^{\mathsf T}y)^2)\), bounded by the \(8(1-x^{\mathsf T}y)\) of the stated comparison process.
The finite smooth-maximum interpolation differentiates into the nonnegative \(p_ip_j\)-weighted increment-variance differences.
This gives \(\mathbb E\lambda_{\max}\le 2\sqrt d\), while Gaussian concentration with Lipschitz constant \(\sqrt2\) and symmetry for the lower edge give the two-edge norm tail with the same leading constant.
Integration adds \(O(\sqrt\ell)\) to the \(2\ell\)-moment norm.
Here \(u\sqrt d\to1\), \(u\sqrt\ell\to0\), and \(\ell=\lceil\log^2(N+3)\rceil\) absorbs the factor \(N\) when the trace bound becomes a norm probability.
Consequently the limsup norm bound two has summable fixed-\(\varepsilon\) failures along all dimensions.
For the intermediate edges above \(T_0\), a degree-three star costs at most \(CN^{-1/2}\log^{27}(N+3)\) by independence at that vertex.
Outside this event, the row norm of the retained intermediate entries is at most \(2/(\sigma\log^a(N+3))\).
The former bound is summable along dyadics, giving the truncated norm excess over two tending to zero both as claimed in probability and along dyadics almost surely.

The two sign colors have a fixed large norm bound outside exponential failures.
The original Hermitian polynomial limits apply before the \(N\)-dependent cut; the rank difference between corresponding fixed polynomial evaluations is \(O(J_T)\).
The bound on \(\mathbb E J_T/N\) and Markov control this rank in all-size probability and along dyadics almost surely under every coupling.
On the common bounded-norm region, uniform polynomial approximants to \(\sqrt{|t|}\) transfer Hermitian spectral convergence to the truncated sandwich \(C_T\).
The real spectra there lie in a fixed compact interval, so the log at the prescribed nonreal point is bounded and continuous.
The free first factor \(2+s_x\) is positive, with spectrum reaching zero, and free determinant cyclicity at \(z\ne0\) gives exactly \(u(z)\).
The negative part of the finite \(A_T\) has vanishing norm in the required modes.
The exact finite factorization works for singular and indefinite first factors; the displayed estimate makes \(D_T(z)\) close to \(-I\) on the negative subspace.
Whenever the distance is below one, the normalized compressed log is bounded in absolute value by the largest log deviation in \([1-d,1+d]\), because the subspace dimension is at most \(N\).
Thus the starting ordinary determinant is nonzero with probability tending to one and almost surely eventually along dyadics, including an empty negative subspace.

For an original flagged integer, the single reflected-edge perturbation changes at most six row directions after a constant invertible row operation, each quadratically in the scalar raw variable.
The bound of twelve on the determinant degree holds at this arbitrary fixed \(z\) and for the present normalization.
Conditional on the masks and nonexceeding entries, the still-hidden flagged entries retain independent conditional tail laws.
On a nonzero starting configuration the ratios are used only up to the first failure, and every preceding successful ratio preserves nonvanishing.
A newly zero value is itself a failure, detected by a relative disk around a nonzero root.
The stopped union bound therefore needs no transcendence, algebraic exclusion or nonvanishing of every possible completion.
If the tail event is empty there are no flagged steps.
With a nonempty tail the relative-interval assumption controls each disk for complex roots uniformly in all previously exposed entries.
The restoration error contains the factor \(N^2T^{-4}\log^{-p}(e+T)=O(\log^{4a-p}(N+3))\).
The \(N^{-4}\) term is smaller, and \(48J_T\log N/N\) converges to zero in all-size probability with dyadically summable Markov bounds.
For \(p>0\), \(4a<p\) suffices for probability; for \(p>1\), \(4a<p-1\) gives summability across all dyadic dimensions.

The all-size regularized upper bound for the original fixed polynomial follows from a countable decreasing family of regularizers and the finite free target.
Together with the one-sided lower comparison this gives full-sequence convergence in probability; a deterministic subsequence with summable lower deviations then provides the lower limsup in every coupling.
The stronger summable tail bound and the truncated comparison directly imply convergence on all dyadics for \(p>1\).
The assertion is for each prescribed nonreal shift and does not require the same probability-one event for every shift.
Counting occupied integers in the relative disks gives the asserted tail condition for both explicit families, using \(|w|\ge T/(1+h)\) and comparability of logarithms across a fixed relative disk.
The pure \(k^{-4}\) magnitude law has a constant multiple of \(T^{-3}\) as its tail and fails the required logarithmic improvement for every \(p>0\).
The proof leaves its critical fixed-point determinant lower bound open.

The Gaussian concentration, finite-variance polynomial limits, free cyclicity, negative-subspace determinant and the older reflected-edge degree estimate were checked at their cited interfaces.
The GOE domination, dyadic and marginal exponents, stopping argument and the two examples were checked directly.
No prior fourth-version claim about nonvanishing at every original integer tuple was assumed for this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Thinner-first-color whole proof](#thinner-first-color-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Thinner-first-color whole proof](#thinner-first-color-whole-proof) | [Exact statement](../../claims/Yin_C_F0373_v5.md#statement) | Symmetric integer model, relative intervals, full-size probability, pointwise arbitrary-coupling limsup, stronger dyadic case and explicit examples. |
| [Thinner-first-color whole proof](#thinner-first-color-whole-proof) | [Complete proof](../../claims/Yin_C_F0373_v5.md#argument) | Core norm, triangular truncation, nonreal determinant and restoration to the original law. |
| [Thinner-first-color whole proof](#thinner-first-color-whole-proof) | [Core norm](../../claims/Yin_C_F0373_v5.md#core-norm) | Normalized even-shape enumeration, GOE comparison dimension and constant, Gaussian moments, and sparse intermediate entries. |
| [Thinner-first-color whole proof](#thinner-first-color-whole-proof) | [Truncated reference](../../claims/Yin_C_F0373_v5.md#reference) | Input ranks, polynomial sandwiches, free logarithm and nonzero starting event without a finite positive spectral gap. |
| [Thinner-first-color whole proof](#thinner-first-color-whole-proof) | [Original-law restoration](../../claims/Yin_C_F0373_v5.md#restore) | First-failure stopping at relative roots, precise probability costs and the all-coupling and dyadic deductions. |
| [Thinner-first-color whole proof](#thinner-first-color-whole-proof) | [Gaussian concentration](../../claims/Yin_C_F0186_v8.md#goe-concentration) | Standard Gaussian Lipschitz concentration with the correct raw GOE Hilbert--Schmidt normalization. |
| [Thinner-first-color whole proof](#thinner-first-color-whole-proof) | [Fixed finite-variance polynomial laws](../../claims/Yin_C_F0186_v4.md#statement) | Hermitian weak limits of the original tuple and the regularized pathwise upper bound. |
| [Thinner-first-color whole proof](#thinner-first-color-whole-proof) | [Free cyclicity](../../claims/Yin_C_F0358_v1.md#free-inertia) | Equality between the product free potential and the Hermitian sandwich at nonzero nonreal shifts. |
| [Thinner-first-color whole proof](#thinner-first-color-whole-proof) | [Negative-subspace factorization](../../claims/Yin_C_F0358_v3.md#argument) | Exact determinant identity without invertibility of the finite first factor. |
| [Thinner-first-color whole proof](#thinner-first-color-whole-proof) | [Old reflected-edge calculation](../../claims/Yin_C_F0373_v4.md#raw-tail-restore) | Degree and relative-root implication only, with nonzero constant terms now supplied predictably. |
