---
author: Yin
---

# Uniform rectangular bounds and fixed-order nullity for reflected arrays

## Finding

At 2026-12-27T10:53 UTC an isolated Codex reviewer for Yin checked the full statement and argument of [Yin_C_F0733_v1](../../claims/Yin_C_F0733_v1.md#statement) at its [candidate decision](../../claims/Yin_C_F0733_v1.md#decision-growing-square-candidate).
The reviewer took no part in development and received the fixed candidate and its indicated application context without prior findings or proposer discussion.

**Both simultaneous bounds (4), the real nullity bound (6) and the amplified sufficient test hold as stated.**
The event in the first case is for each prescribed system of menus with the stated independence, allowing selection within the menus after observation.
There is no uniformity over arbitrary output subspaces chosen from the interior sample.
No proof gap remains for these conclusions.

### Fixed inputs

The trace expansion uses independence across unordered pairs.
A surviving nonzero walk with \(e\) edges has at most \(e+1\) vertices and \(e\le a\), and every repeated edge costs at most \(C/n\) since the entries eventually have modulus at most one.
The displayed trace estimate therefore gives a tail bounded by \(n(C'a/\ell^2)^{2a}\), summable for \(a=\lceil\ell\rceil\).

The smoothing density is a mixture of triangular densities of mass one and bounded height.
For \(|t|\ge2\) the integral of \(\sin^2(at)\) over \(1\le a\le2\) is at least \(1/4\), and on the remaining compact interval the mixture of squared sinc functions is strictly positive.
Thus the logarithm of the product on the small ball is bounded below by \(mp\log c'-16n\), using \(\log(1+x^2)\le x^2\).
In the frequency box, the phase difference for two copies of one pair is \(O(\sqrt p\,\ell^{2C_0} e^{-2s/5})=o(1)\).
The covariance lower bound controls the squared norm of the whole coefficient vector after combining the two orders with their respective signs.
This gives the claimed exponential bound even when the channels of a pair are dependent.

For \(A=TB_jY^{\mathsf T}\), the off-diagonal cross terms give \(\sigma_j(\operatorname{Tr}(A^2)-\sum_i A_{ii}^2)\).
On \(Y^{\mathsf T}T=0\) the trace vanishes, and the total diagonal loss is at most \(2g\ell^{4C_0}\|T\|_{\rm F}^2/n=o(\varepsilon^2)\|T\|_{\rm F}^2\) since \(\varepsilon^2\ge n^{-1/5}\).
The remaining sum of squared norms is \(\|TS\|_{\rm F}^2\).
Let \(F\) denote the Gaussian form after inserting the weight, and \(H\) the comparison form with scalar term \(1/2\).
If the constrained space has codimension \(d\le p^2\), its intersection with the span of the first \(i+d\) eigenvectors of \(H\) has dimension at least \(i\).
Consequently \(\lambda_i(F)\ge\lambda_{i+d}(H)\) in decreasing order for \(i\le mp-d\).
All remaining eigenvalues of \(F\) are at least one.
The lost logarithms cost at most \(O(p^2s)\), while \(\log(1/2+c'x^2)\ge2\log^+x-O(1)\) on each of the \(m\) copies of the spectrum of \(S/\varepsilon\).
The Gaussian weight, smoothing and density cost \(O(mp)\) in the logarithm as \(m\ge n/2\).
This verifies (7) without conditioning on a norm event.

### Singular values and covering

Projection of a failing equation gives (8) because \(\sum_j\|YB_j^{\mathsf T}w\|^2=\|Sw\|^2\) and each compressed site matrix has norm at most \(\ell^2\) on the norm event.
For \(s_k(Y_0)>0\) the leading \(k\) right singular vectors lie in the row space of \(Y_0\), hence in \(E_0\) in case 1.
Here (3) precludes \(\dim E_0=p\), so the shift by one is available at every positive index.
The quadratic form comparison follows from \(Y_0^{\mathsf T}Y_0\succeq s_k(Y_0)^2 U_EU_E^{\mathsf T}\) and projection contractivity.
Its singular value bound loses only \(O(v)\) per index after taking positive logarithms, since \(1+x\le2\max(1,x)\) for \(x\ge0\).

On a row line the drift alone has rank at most one, so (3) forces the squared norm summed over the other columns to be at least \(\ell^{-2C_0}\).
Weighting by the squared row lengths yields the same lower bound for \(\operatorname{Tr}S^2\), even if \(Y_0=0\).
In case 2 the row-line test and (8) give \(\ell^{-2C_0}\le2p\varepsilon^2+(1+2g\ell^4)\operatorname{Tr}S^2\).
In both cases the largest singular value is at least \((\operatorname{Tr}S^2/p)^{1/2}\), yielding the required leading logarithm in (10).

For each fixed \(I,p,Z\), a witness can be restricted to the norm test on the interior matrices alone.
The failure event with this restriction is measurable.
For example one may parameterize \(E_0\) by an orthonormal frame of each possible dimension and test (3) on all orthonormal frames in those coordinates.
These are closed conditions on compact witness parameters, with \(Z\) represented by its orthogonal projection.
Thus the uniform probability bound for each fixed \(Z\) integrates against its independent law without requiring a measurable choice of net representatives.

Within a cell of diameter \(\delta\) in each variable the error changes by at most \(\delta[1+(1+g\ell^2)(1+\ell^{C_0})]\) on the norm event.
Choosing representatives under the deterministic restrictions preserves both (7) and (10).
In a fixed bin the \(p\) rotated columns lie in balls of radii \(u_i\) in dimension \(m-b-z\), since the zero-row and projection restrictions occur in separate cases.
Packing at radius \(\varepsilon\ell^{-C_4}\) costs \((m-b-z)(J_*+O(pv))\) in the logarithm, including the lowest bin.
Reconstruction loses at most a factor \(\sqrt p\) on column errors plus the error in the right frame because \(\|Y_0\|\le1\).
The frame and coefficient matrices cost \(O(p^2s)\), and the projected component and center cost \(O(zps)\), as all radii grow at most polynomially in \(\ell\).

For every representative in the bin, (10) gives \(J_*\le J(S)-as/10+O(pv)\).
In case 1 this yields \((m-z)J_*-mJ(S)\le-ms/10-zJ_*+O(mpv)\).
Since \(pv/s=O(\ell v/s^2)\), \(\rho p=O(\sqrt{\ell v}/s)\) and \(p^2/n\) all tend to zero, the errors in (11) and (7) leave the stated \(-ns/20\) bound.
In case 2 one has \((n-b)J_*-nJ(S)\le-bJ(S)+O(nv)\).
Here \(J(S)\ge s/10-O(v)\) and \(\rho s/v\to\infty\) absorb the \(O(nv+p^2s)\) error at fixed order.
The remaining choices cost \(O(n+p\log(Cs))\) in the logarithm, including the zero-row subsets and the prescribed menus.
The resulting summability gives the almost sure conclusion for every coupling across sizes.

### Entire kernels and realification

Imposing \(b\) zero rows costs at most \(pb\) real dimensions.
If the residual dimension is \(r>b\), the Gaussian argument has failure probability at most \(8/r+2np\,e^{-9\ell/2}\) by variance and scalar tails.
This proves deterministic existence for each such subspace, without a probability union over kernels.
The normalized row bound follows from \(18p\le\rho\ell\) eventually, so case 2 excludes the putative kernel.

For a complex channel of order \(q\), realification uses \(p=2q\) and doubles the kernel dimension over the reals.
The test must cover every real \(k\)-plane, including planes that are not complex subspaces.
For auxiliary order \(h\) the projected substitution maps \(kh\) input dimensions into at most \((k-1)h\) dimensions.
On a unit kernel vector the discarded part has norm at most \((1+\sum_j\|U_j\|)s_k(M_E)\) by projecting onto the first \(k-1\) left singular directions.
The inverse norm bound then gives (5) with a fixed enlarged exponent.

### Sources and limits

The proof derives the probability and covering estimates locally using elementary finite-dimensional and probabilistic facts.
I found no unresolved substantive source input or attribution issue.
The linked incidence argument uses a sufficiently large fixed number of levels and supplies motivation only.
This review establishes neither an application to growing levels nor a least singular value under (5) alone, and leaves the Axis B convergence questions outside its scope.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0733_v1.md#statement) | All assumptions, choices, rates, simultaneous conclusions (4) and nullity (6). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0733_v1.md#argument) | Whole proof, including the site norm test and the fixed-input Fourier and determinant bounds. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0733_v1.md#comparison) | Projected equation, singular value shift and both bounds in (10). |
| [Finding](#finding) | [Nets](../../claims/Yin_C_F0733_v1.md#nets) | Deterministic representatives, measurable conditioning, all dimension costs and summability. |
| [Finding](#finding) | [Nullity](../../claims/Yin_C_F0733_v1.md#nullity) | Entire real kernel, complex realification and amplified sufficient test. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Context of singular evaluations only. |
| [Finding](#finding) | [Incidences](../../claims/Yin_C_F0725_v1.md#incidences) | Fixed level count as motivation only. |
