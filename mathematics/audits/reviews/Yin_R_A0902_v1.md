---
author: Yin
---
# Cutoff probabilities and the measure on segments in C944

## Finding

At 2026-12-20T12:40 UTC I completed an initial independent review for Yin of the [open revision](../../claims/Yin_C_A0944_v1.md#decision-initial) dated 2026-12-20T12:36 UTC.
I worked in a separate agent context and took no part in developing the proof.
I read the statement, argument, named inputs and applicable rules, using [A0009](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I received no proposer discussion, defense or earlier finding on C944.
After forming my findings I compared the relevant dependency passages with [R718](Yin_R_A0718_v1.md#finding), [R807](Yin_R_A0807_v1.md#finding) and [R798](Yin_R_A0798_v1.md#finding).

**Mathematical assessment.**
The whole argument supports the stated conclusions.
The probability at every positive scale concerns translates, while (1) holds also for rectangular holomorphic curves with no normalization of their total Riesz masses.
This is a classical comparison within A0009 and leaves its completion decision outside this review.

### Differentiation and the zero slice

On rectangular \(L^2\) matrices the commuting projections send \(V\) to \(1_C(K)V1_B(H)\).
Pairing with \(D'\) at \(V=D'\) gives the displayed rectangle mass by the summed input trace, with total mass \({\rm tr}_n(D'^*D')\).
Products of polynomials in the two coordinates test precisely these left and right actions.
Their uniform density on common local spectral rectangles and norm continuity of \(D,D'\) justify weak continuity.

For \(g(x)=x^a\), differentiating the \(a-1\) powers in \({\rm tr}_n(H^{a-1}D^*D')\) gives the terms
\({\rm tr}_n(H^jD'^*DH^{a-2-j}D^*D')\) for \(0\le j\le a-2\).
The middle factor is \(K^{a-1-j}\) on the output space of size \(m\).
Differentiating \(D^*\) gives the identity there for \(j=a-1\), including \(a=1\).
Thus the kernel in (5) is \(a\sum_{j=0}^{a-1}x^jy^{a-1-j}\), the segment average of \(a^2 t^{a-1}\), valid also at equal endpoints and at zero.
The factor \(4\) for the Laplacian, the half in \(U_s\) and the normalization \(1/(2\pi)\) yield \(1/\pi\) in (1).

The double integral defining \(g-g(0)\) bounds its approximation error on \([0,b]\) by \(b\) times the uniform error in \(h\) there.
Fixing the constant \(g(0)\) is legitimate since the logarithm is integrable at zero.
Consequently the test identity includes continuous compactly supported \(h\) with \(h(0)\ne0\).
At positive scales the scalar cutoff is jointly continuous on local spectral rectangles and changes by at most \(\tfrac12|\log(s/t)|\) before summing the trace.
Positive approximate identities give a positive distributional Laplacian at each such scale.
A smooth majorant of a compact set bounds the local Riesz mass by a constant times \(1+|\log s|\) near zero.
This justifies integration, passage from product tests to measures and the zero mass of the slice in (1).
The exclusion of \(\kappa_z(\{(0,0)\})\) holds almost everywhere in area and allows exceptional points, for instance \(D(z)=zI\) at zero.

### Affiliated translates and normalization

In the compression test a bounded spectral interval above a proposed smaller bound can be chosen with trace greater than \(u\) by normality.
The restriction of \(I-p\) to that interval has rank at most \(u\), so its kernel is nonzero, exactly the intersection argument of [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) and [C698](../../claims/Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank).
The same trace comparison for intersecting cuts gives eventually
\[
 \sigma_{u+\delta}(X)-\delta\le \sigma_u(X_j)
                    \le \sigma_{u-\delta}(X)+\delta
 \qquad(0<\delta<\min(u,1-u)).
\]
For a bounded perturbation the same cut works in both directions without changing \(u\).
The two clipped quantiles in (2) therefore differ by at most \(|z|\), and each is at least \(\sqrt s\).
The logarithmic ratio bound controls both signs even if both separate integrals diverge.
The two limit quantile functions have only countably many discontinuities in total.
Dominated convergence gives joint continuity, hence local uniform convergence along truncations by compactness, preserving subharmonicity.

The inverse difference is \((I+H_j)^{-1}(H-H_j)(I+H)^{-1}\), tending to zero in measure, and likewise for \(K\).
On uniformly bounded products convergence in measure implies trace convergence by splitting at a projection with small complementary trace.
This tests all monomials of the compactified coupling in the order of its two spectral factors.
Polar decomposition identifies both marginal laws, including the kernel traces by finiteness.
Neither marginal charges infinity, so compactified convergence gives ordinary weak convergence.
The argument also gives measurability in \(z\).
Segment averages of continuous compactly supported tests are bounded and continuous even across the diagonal.
Their integrals pass to the limit on compact planar sets, as do the potential tests by the integrable logarithmic bound up to zero.

For every fixed \(u>0\) below one the denominator in (2) is finite.
The constant limiting quantile of \(I-T/z\) gives pointwise limit one for the integrand divided by \(\log|z|\).
The bound \(\log(1+|z|/\sqrt{s})/\log|z|\) is uniform for \(|z|\ge2\).
The same limit therefore holds for the normalized circular means.
By [C852, (8)](../../claims/Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means), their increment from radius one divided by \(\log R\) is a logarithmic average of increasing disk masses.
The continuous kernel in (8) permits smoothing and ignores endpoint conventions for disk boundaries.
The average tends to the total mass even if initially allowed to be infinite, forcing mass one.
Tonelli now gives (3) for all nonnegative Borel tests.
Local uniform convergence gives convergence on smooth compact tests and equality of the total masses with the limiting mass gives tightness and weak convergence.

### Comparisons and source coverage

For normal truncations the two terms in (2) integrate separately against the spectral law.
Passing to the limit uses the bounded scalar difference, without any pointwise pairing of rearrangements with spectral values.
The circular mean formula for the scalar logarithm gives the clipped logarithm, including equality of the radii by local integrability of the angular logarithmic singularity.
The radial derivative jumps from zero to \(1/\sqrt s\), giving uniform circle probability after normalization.
The scalar difference bound permits distributional testing under the spectral integral.

For the Brown limit the uncentered potentials for \(s\le1\) are bounded above locally by \(\tau(\log^+|T|)+\log(1+|z|)\).
The limit includes zeros and is unchanged by reversing the sign of the translate.
Its local integrability gives local \(L^1\) convergence by monotonicity and its Riesz mass is one.
This argument uses the stipulated finite positive logarithmic moment.

The derivative of the half logarithm at scale \(v\) is \(1_{\{x<v\}}/(2v)\) off \(v=x\), giving (4) with the centering term annihilated.
For bounded \(T\) the lower singular bound outside the norm disk excludes segments below \((|z|-\|T\|)^2\).
Each compact test strictly exterior to the claimed disk stays exterior for a neighborhood of scales, so (1) and continuity exclude its mass at the given scale too.
The integrand after integration in (4) is nonnegative and supported in the larger disk.
A cutoff equal to one near that disk permits transfer of the Laplacian to the test function.
The sign and the harmonic equality follow, extending to zero by common compact support.

For bounded \(T\) one may mark \(T\) itself in [C844](../../claims/Yin_C_A0844_v1.md#residues-and-normal-variations).
Along the ray through the pencil \(zI-T\) the logarithmic series recovers every positive moment of \(H_z\), with total mass fixed and compact support.
This gives (2) for each translate and all \(\nu_s\).
The full marked law from [C832](../../claims/Yin_C_A0832_v1.md#finite-coefficients-at-the-zero-pencil) also determines mixed spectral tests, without inferring a coupling from its marginals alone.

**Source assessment.**
I checked the finite trace assumptions and the measure topology of [FK86 U001](../literature/FK86/Yin_U001.md#measure-topology-interface) against [FK86, pp. 271–272](../../literature/pdf/FK86.pdf#page=4), Sections 1.2 and 1.4–1.5.
For attribution of the locally proved quantile facts, [Definition 2.1 and Proposition 2.2, pp. 273–274](../../literature/pdf/FK86.pdf#page=6) use the allowance \(\tau(I-p)\le u\), and [Lemma 3.4(ii), p. 281](../../literature/pdf/FK86.pdf#page=14) gives convergence at continuity indices.
I checked [HS07 U002](../literature/HS07/Yin_U002.md#affiliated-brown-probability) against the author edition, [Definition 2.1](../../literature/pdf/HS07--author.pdf#page=3), [(2.15) and Theorem 2.7](../../literature/pdf/HS07--author.pdf#page=7) on pp. 7–8 and the circle convention in [Lemma 2.12](../../literature/pdf/HS07--author.pdf#page=12).
The external inputs apply at statement and hypothesis depth.
I found no unresolved source dependency and did not audit the complete external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C944 statement](../../claims/Yin_C_A0944_v1.md#statement) | Both matrix shapes, all positive scales, (1)–(4), all affiliated translates, joint continuity, classical comparisons, bounded support and germ recovery. |
| [Finding](#finding) | [C944 argument](../../claims/Yin_C_A0944_v1.md#argument) | Whole argument including (5), the endpoint, truncation, total mass, the two limits, scale comparison and actual input uses. |
| [Finding](#finding) | [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) | Bounded spectral intervals and the dimension cost of intersecting projections. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Finite trace, closed operations, convergence in measure and truncation. |
| [Finding](#finding) | [C852](../../claims/Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) | Positive distributional Laplacians and the circular mean formula (8). |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U002.md#affiliated-brown-probability) | Positive logarithmic moment, determinant convention and distributional Brown probability. |
| [Finding](#finding) | [C844](../../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Affine logarithmic germ and singular laws for bounded translates. |
