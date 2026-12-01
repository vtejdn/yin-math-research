---
author: Yin
---

# Review of the logarithmically weighted second-moment alternating determinant

<a id="weighted-second-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T19:56 UTC a separately assigned agent acting for Yin checked the [fixed ninth version](../../claims/Yin_C_F0376_v9.md#statement) and its necessary fixed mathematical inputs.
The reviewer had independently inspected the preceding power-surplus proof but had no substantive development context for the logarithmic cutoff, deficit cost or short terminal schedule.
No working draft, development discussion, author explanation or previous conclusion on this revision was consulted.
For \(R>5\) the original even-size ordinary log converges in probability and both almost-sure limsups equal the free value.
For \(R>9\) convergence holds almost surely on the whole dyadic sequence under every cross-size coupling.

Writing \(l=\log(N+3)\), the weighted second moment gives \(\Pr(|\xi|>T)\le C T^{-2}l^{-R}\) and \(|\mathbb E[\xi\,\mathbf1_{|\xi|>T}]|\le C T^{-1}l^{-R}\) at \(T=\sqrt{n_0}/l^{2+e}\), since \(n_0/N\to1\).
Thus the per-edge flag mean is \(O(N^{-1}l^{4+2e-R})\) and its incident-site mean is \(o(1)\).
A factorial bound gives \(O_D(l)\) maximal incident degree and upper endpoint cardinality \(Np/2\) at arbitrary polynomial confidence when \(p=l^{4+2e-R+\omega}\).
This density dominates the actual number of distinct sites after counting both ends of a flag.
The conditional-small base is drawn independently of locations, and conditional on its size the real endpoint set is uniform, so the two-stage Bernoulli restriction applies without pretending the endpoint indicators are independent.
The conditional raw means, variances and normalized cutoff give a quadratic mean error \(O(l^{\theta-R})+o(1)\) at height \(a=C_0l^{-\theta}\); the linear mean cost is \(o(1/l)\).
Centered quadratic fluctuations include the term \(O_D(l^{-e})\), and the off-diagonal row estimate is \(O_D(\sqrt{l/(Na)}+l^{-1-e})+o(1/l)\).
The hypothesis \(R>5+2e+\theta+2\omega\) makes \(pl/a\) and \(l\mu\) tend to zero.
Thus the norm-moment bound, grid union, positive boundary margin and exact Hermitian range formula give bounded true blocks, true site mass \(O(a)\), and a uniform \(O(\sqrt a)\) bound for the replacement applied to the true low space.
At larger heights a fixed deterministic resolvent bound suffices.
Native drift and common upper cutoff change by negligible factors over the original prefixes; the diagonal comparison costs one slow error.
There is no appeal to a positive upper power surplus.

The geometry-selected independent base values at flags have norm \(O_D(l^{-(1+e)})\), and the summed tail mean costs \(O(l^{2+e-R})=o(1)\).
The centered middle trace comparison needs only the small tail variance at a fixed lower raw cutoff and a normalized maximal entry \(O(l^{-2-e})\), so its product with the square root of the \(O(l^2)\) trace order tends to zero.
The fixed bounded-core norm and uniform stacked pure-channel gap give failure \(O_{R_0}(1/M)\) per prefix and transversality on the true low subspace as in the direct tail-energy comparison.
The unmarked operator is bounded and has a positive density of macroscopic cross singular values by the fixed raw boxes in every balanced cut; the marked rank \(O(Np)=o(N)\) preserves a macroscopic count in the real matrix.
The polynomial true norm guard and slow diagonal charges use just finite second moments.

With \(H=\lceil A\log l\rceil\), \(b=\lceil N/l^m\rceil\) and \(0<m<\theta\), \(Na=o(b)\), so the initial trim discards sufficiently many low values.
At a growing deficit \(d\), fixed channel tests on each real projected border have lower floor \(c\sqrt{d/N}\) with conditional error \(Ce^{-c'd}\).
For the whitened real border its diagonal site covariance block is \(2I_3/N\) since the whitened raw vector has covariance \(I_3\) and \([r]_\times[r]_\times^{\mathsf T}=\|r\|^2 I-rr^{\mathsf T}\).
The off-site expectations vanish by independence and centering.
Thus both old projections, of rank at most \(d\), have expected projected squared Hilbert--Schmidt norm \(O(d/N)\), conditional on the old history.
A norm bound \(C e^{td}\sqrt{d/N}\) costs \(O(e^{-2td})\) once on the true border.
A mesh on the real two-sphere at spacing \(c_1e^{-td}\) costs \(O(e^{2td})\) only against the fixed-direction lower errors.
For sufficiently small \(t,c_1>0\), the joint projected floors in all channels have \(O(e^{-c_3d})\) failure without independence between the two panels.

Their two three-column volumes together contribute at least a constant times \((d/N)^3\).
The paired inequality therefore costs \(C+3\log(N/d)\) per applicable step.
An old-only step costs \(6\log(1/a)=O(\log l)\).
Since the deficits decrease by three per passage, the high-dimensional cost is \(O(b(1+\log(N/b))+H\log N)=o(N)\), and the old-only cost \(O(b\log l)\) is also \(o(N)\).
Summing conditional failure along that same progression gives \(O(e^{-c_3H})\), not the number of steps times its worst endpoint value.
Choose fixed \(A\) large enough for summability of this term on dyadics.
The fixed-core failure sum is \(O_{R_0}(b/N+H/N)=O_{R_0}(l^{-m})\); \(m>0\) gives marginal decay and \(m>1\) gives dyadic summability.

The rank comparison with the padded prefixes uses fixed lower and upper clips \(d_0,L_0\).
Thus ranks and \(o(N)\) omitted test terms cost \(o(N)\) before normalization irrespective of \(m\).
Each descending singular value of a compressed prefix is at most the corresponding full singular value, giving the same upper-tail control for its positive logarithm under the original weak and positive-log theorem.
Below a fixed lower clip the retained initial values are at least \(a\); integration of \(O(Nt)\) from \(a\) to \(d_0\) costs \(O(Nd_0)\).
The fixed clips and the true sequential comparison yield both final trimmed normalized products.
Their difference implies \(H\log^-t_{2H+1}=o(N)\) on the successful positive paths in the corresponding modes.
This avoids any \(b\log N/N\) cost when \(m\le1\).

At the terminal \(j=2,3\) frame tests the maximal real raw coefficient is \(O(l^{-\theta/2})\) and the covariance remains uniformly transverse.
Fourier smoothing at \(l^{-b_0}\) stays in the quadratic characteristic-function regime when \(b_0<\theta/2\).
A raw matrix norm \(l^{a_0}\) costs \(O(l^{-2a_0})\) by the second moment.
The fixed-direction \(O(l^{-j b_0})\) estimate times a \((j-1)\)-sphere mesh of size \(O(l^{(a_0+b_0)(j-1)})\) costs at most \(O(l^{2a_0-b_0})\).
For \(0<2a_0<b_0<\theta/2\) these probabilities tend to zero after \(O(\log l)\) sites; with \(\theta>4\) both decay exponents can be strictly larger than one.
The normalized projected floor is still inverse polynomial.
By deleting \(l^\nu\) sites with \(0<\nu<\theta\), the total removed low squared mass is \(o(1)\), and the true inverse cross block retains macroscopic rank at scale \(cN^{-4}\).
The raw quadratic and cubic coefficients, their original-color tensor preimages and the true independent-copy sign substitutions from the preceding proof therefore give conditional failure \(l^{-\nu/2+o(1)}\).
When \(\theta>4\) one may take \(\nu>2\).
All three initial gap remainders concern true physical odd or even prefixes, and the total remaining logarithmic penalty \(O(H^3\log N)\) is \(o(N)\).

For every \(R>5\) there is sufficient slack for some positive \(\theta,e,\omega\), then \(m,a_0,b_0,\nu\) as required for the marginal estimates.
The resulting even marginal convergence allows a deterministic further subsequence of powers of two with summable deviations at tolerances tending to zero.
Borel--Cantelli and the unrestricted almost-sure clipped upper bound give both almost-sure limsups under every prescribed coupling.
When \(R>9\) one may first take \(4<\theta<R-5\) and then make \(e,\omega\) sufficiently small; \(1<m<\theta\), \(2a_0>1\), \(b_0-2a_0>1\), \(b_0<\theta/2\) and \(2<\nu<\theta\) are simultaneously possible.
Now the whole dyadic lower-error series, including the slow original-diagonal charge, converges.
The odd dimension \(3N\) forces the skew determinant to vanish at every odd \(N\).
The same real coefficient congruence adds \((\log\det(VV^{\mathsf T}))/6\) in normalization \(1/(3N)\) and at the free limit.
The symmetric example with tail comparable to \(x^{-2}(\log x)^{-(R+2)}\) satisfies the specified weighted second moment and no positive power surplus, by elementary tail integration.
The proof gives neither a full dyadic convergence statement for its \(5<R\le9\) hypothesis alone nor a uniform individual polynomial floor.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Weighted second-moment theorem](#weighted-second-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Weighted second-moment theorem](#weighted-second-whole-proof) | [Statement](../../claims/Yin_C_F0376_v9.md#statement) | Original real full-rank overlapping colors and drift, the two distinct log thresholds, parity and coupling scopes. |
| [Weighted second-moment theorem](#weighted-second-whole-proof) | [Exponent choices](../../claims/Yin_C_F0376_v9.md#argument) | No power surplus, original laws and two limiting regimes. |
| [Weighted second-moment theorem](#weighted-second-whole-proof) | [Logarithmic-height comparison](../../claims/Yin_C_F0376_v9.md#log-local) | Conditional base means, logarithmic endpoint density, principal restrictions, unbounded replacements and true low space. |
| [Weighted second-moment theorem](#weighted-second-whole-proof) | [Deficit-dependent trims](../../claims/Yin_C_F0376_v9.md#trim-cost) | Covariance, the two actual three-column volumes, channel net and summation over distinct deficits. |
| [Weighted second-moment theorem](#weighted-second-whole-proof) | [Both fixed clips](../../claims/Yin_C_F0376_v9.md#fixed-clips) | Original upper-tail inheritance by compression, initial integration, two products and adjacent loss. |
| [Weighted second-moment theorem](#weighted-second-whole-proof) | [Terminal tests and quantifiers](../../claims/Yin_C_F0376_v9.md#terminal) | Finite-variance Fourier and MNV rates, two different dyadic statements and ordinary products. |
| [Weighted second-moment theorem](#weighted-second-whole-proof) | [Base continuation](../../claims/Yin_C_F0374_v1.md#continuation) | Variable-height row estimates and root isolation. |
| [Weighted second-moment theorem](#weighted-second-whole-proof) | [Two-sided sampled blocks](../../claims/Yin_C_F0374_v4.md#compression) | Substitution of the actual logarithmic density and off-diagonal decay. |
| [Weighted second-moment theorem](#weighted-second-whole-proof) | [True tail energy](../../claims/Yin_C_F0376_v8.md#tail-energy) | Weighted resolvent bound uniform in arbitrary original tail amplitudes. |
| [Weighted second-moment theorem](#weighted-second-whole-proof) | [First and second trims](../../claims/Yin_C_F0376_v8.md#trim) | Actual raw projections, old-only alternative, decreasing deficits and inherited gap strategy. |
| [Weighted second-moment theorem](#weighted-second-whole-proof) | [Terminal skew transfers](../../claims/Yin_C_F0376_v8.md#return) | Three remainders, inverse commutator and genuine alternating Pfaffian ratios. |
| [Weighted second-moment theorem](#weighted-second-whole-proof) | [Physical pair inequality](../../claims/Yin_C_F0366_v1.md#statement) | Six-factor gain on the same reflected raw border. |
| [Weighted second-moment theorem](#weighted-second-whole-proof) | [Positive logarithms](../../claims/Yin_C_F0186_v4.md#log-statistics) | Original-law pathwise and marginal tail control and removal of the fixed upper clip. |
| [Weighted second-moment theorem](#weighted-second-whole-proof) | [Whitened free value](../../claims/Yin_C_F0376_v5.md#statement) | Finite trace log with the fixed coefficient shift under the scalar normalization. |
