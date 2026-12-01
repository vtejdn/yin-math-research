---
author: Yin
---

# Prescribed free-resolvent determinants for complex critical Wigner inputs

<a id="statement"></a>
## Complex upper laws and original conditional radii

The [free-resolvent comparison for arbitrary scalar and matrix polynomials](Yin_C_F0380_v8.md#statement), including its entire dyadic sequence, arbitrary size couplings, exact spectral test and exterior algebraic exceptional curve, holds for the following original complex Hermitian Wigner colors.
The raw strict-upper laws \(\xi\) are centered with \(\mathbb E|\xi|^2=1\), and the independent original real diagonals have fixed centered finite-second-moment laws.
Each bounded upper law is unrestricted within these conditions.
For every unbounded upper law write \(\xi=e^{i\Phi}V\) with \(\Phi\in[0,\pi)\) the unoriented support line of the sampled complex number, and \(V\) its signed real coordinate (make any fixed choice at zero).
Assume \(\Pr(|\xi|>T)\le CT^{-3}\) for all sufficiently large \(T\).
Under the conditional law given \(|\xi|>T,\Phi\), require for almost every such angle the uniform bound
\[
  \sup_{w\in\mathbb C}\Pr\bigl\{|V-w|\le h|w|\mid |\xi|>T,\Phi\bigr\}
                  \le C(h+T^{-1}),\qquad 0<h<1/2 .
\]
This covers real laws without a symmetry assumption when they satisfy the two tail conditions, and complex critical radii independent of their angles when their signed or unsigned radial law has this bound.
The real and imaginary parts of a single upper entry may be dependent.
Each direction below the diagonal is always the conjugate of the original direction above it.

For clarity, at any fixed free resolvent point the sufficient test is the same univariate free pulse \(P_{j,t}=P(s_1,\ldots,s_j+tP_\Omega,\ldots)\), \(t\in\mathbb R\), for each unbounded color \(j\).
No continuum of different auxiliary matrix tests for the physical angles is needed.
In particular at every tested point the original normalized ordinary log converges in probability, almost surely on all dyadics, and attains the stated full almost-sure limsup.
This applies directly at center zero to square affine pencils passing the test.

<a id="argument"></a>
## A centered complex core with a summable free gap

Take \(T=K\sqrt N\) for the unbounded colors.
As in the [independent background construction](Yin_C_F0380_v3.md#base), fill each flagged site by an independent conditional-small alternative, producing a complete conditional-small array independent of the flag graph.
For one such color write \(\xi^0\) for an entry in this background and \(T_0=\sqrt N/\log^3(N+3)\).
At zero diagonal form its centered small core with upper entries
\[
  N^{-1/2}\bigl(\xi^0\,\mathbf1_{\{|\xi^0|\le T_0\}}
          -\mathbb E[\xi^0\,\mathbf1_{\{|\xi^0|\le T_0\}}]\bigr).
\]
For a bounded color use its actual centered upper entries and zero diagonal.
Across colors these matrices are independent and each unordered edge is one independent centered Hermitian summand.
We apply [Brailovskaya and van Handel, Theorem 3.29](../literature/pdf/BvH24--author-20240625.pdf#page=29) on the bounded whole-entry summands, with the [covariance interpretation for genuine complex entries](Yin_C_F0376_v14.md#bounded-core).
The mean is zero, the expected square of each matrix is \((1-1/N)\operatorname{Var}(\xi^0\mathbf1_{|\xi^0|\le T_0})I\to I\), interpreting complex variance as the centered squared modulus (and using variance one for bounded colors).
The covariance of vectorized entries is block diagonal on the two reflections of each physical edge, each covariance block of norm \(O(N^{-1})\), since the trace of that positive block is at most \(C/N\).
Both the maximal summand norm and its root-mean-square size bound are \(O(\log^{-3}(N+3))\) deterministically.
These verify all the logarithmically weighted hypotheses on p. 29; no independence within a summand or symmetry of its law is used.

On a product coupling independent over sizes the theorem gives strong joint convergence of the core colors to standard free semicirculars.
To pass from scalar to fixed matrix polynomials, first take a common almost-sure countable dense set of scalar polynomials with rational complex coefficients and the norm bounds on the generators.
The evaluation map from the generated free \(C^*\)-algebra into the product modulo norm-null sequences is an isometric unital star homomorphism, hence completely isometric.
Applying this argument also on every subsequence of a realization with scalar norm convergence gives full matrix-norm convergence: any subsequence with a fixed discrepancy would have a further subsequence where the bounded matrix norms converge, whereas its quotient norm must be the same free norm.
For an invertible free matrix polynomial \(P(s)-zI\), use \(I-(P-zI)^*(P-zI)/b\) for \(b\) larger than the free squared norm and the limiting squared norms.
Its free norm is strictly below one, so the fixed singular floor fails only finitely often on the independent product coupling.
Failures at a fixed smaller positive floor are independent over sizes there; the second Borel--Cantelli lemma gives summability of their marginal probabilities.
The same reasoning applies to a fixed core norm ceiling above two.
Only these one-size probability bounds are transferred to the original coupling.

The discarded conditional intermediate matrix has norm at most \(2K\) except on a summably bad dyadic event: its raw entries between \(T_0,T\) have a graph of maximum degree at most two outside \(O_K(N^{-1/2}\log^{27}(N+3))\) probability.
The mean subtracted in the core is \(\mathbb E(\xi\mathbf1_{|\xi|\le T_0})/\Pr(|\xi|\le T)\) and has modulus \(O(T_0^{-2})\) by centering and the cubic tail bound.
The corresponding normalized deterministic Hermitian matrix has norm \(O(\sqrt N T_0^{-2})=o(1)\) by row sums even for a nonreal mean.
The original diagonal norms are small at fixed tolerance with summable dyadic costs by their second moments.
For fixed sufficiently small \(K\), polynomial telescoping preserves a uniform ordinary inverse bound of \(P(W^0)-z\) on this background. The core tends to the same free limit at every fixed \(K\); its fixed singular floor can be chosen from the free polynomial.
As in the [original background log comparison](Yin_C_F0380_v8.md#conditional-small), the event that the required norms and inverse bounds hold is measurable in the background.

<a id="sites"></a>
## Site accuracy and erasure before the angular draws

For a uniform site's diagonal channel block of the affine inverse retain the \(\log^{-H}(N+3)\) accuracy with polynomially small site failure on the global guards, allowing a separate summable dyadic global failure.
Use the [increasing-word argument](Yin_C_F0380_v6.md#moments) with the additional comparison upper entries clipped to zero at \(N^{1/8}\) and centered after that cutoff.
Their expected normalized squared Hilbert-Schmidt difference from the independent background is \(O(N^{-1/8})\): the tail second moment is \(O(N^{-1/8})\), the clip-centering shift contributes the square of a mean \(O(N^{-1/4})\), and the omitted diagonals contribute \(O(1/N)\).
These centered clipped cores have a fixed norm ceiling with summable failure by the very same Theorem 3.29 (maximal normalized summand \(O(N^{-3/8})\)).
For a rooted word every singleton still vanishes; moments of any orientations are bounded by the same absolute moments at each colored edge.
In a leading closed tree walk the two traversals of an edge have opposite orientations, so the surviving paired moment is its centered squared modulus, regardless of pseudo-variance.
For the variance the second walk is conjugated and the same absolute bound and shared-edge loss apply.
Thus fixed channel coefficient sums, the logarithmic-logarithmic word length, and the approximation of the base log and the affine inverse all have the same quantitative estimates.

For every unbounded color, erase the conditional-small substitutes on *all* flags to zero before inserting any true marked values.
With probability \(1-O_K(N^{-1/4})\) every such substitute has raw magnitude at most \(N^{1/4}\): the expected number of flags is \(O_K(\sqrt N)\), the independent substitute tail is \(O(N^{-3/4})\), and there are only finitely many colors.
Together with the fixed maximum degree two on the flag graphs this bounds the operator change by \(O(N^{-1/4})\).
The erased base and its affine inverse therefore differ from the independent ones by \(O(N^{-1/4})\) on the guards (for the inputs and the two inverses respectively); their ordinary normalized logs differ by \(o(1)\) by the uniform singular floor.
Perform the site and geometric selection on the *independent* complete background before any amplitude observations.
For every retained matching the compression of the erased inverse differs from that of the independent inverse by \(O(N^{-1/4})\) in operator norm since compression is contractive.
This transfers the full operator approximation even though the erased matrices themselves depend on the flag geometry.
All reference and erasure guards are determined without sampling the original flagged values.

<a id="radii"></a>
## Restoring signed real coordinates on their genuine complex lines

At a physical pair the Hermitian perturbation of input \(j\) in the affine linearization is \(C_j\otimes V D_\Phi/\sqrt N\), where \(D_\phi=\left(\begin{smallmatrix}0&e^{i\phi}\\e^{-i\phi}&0\end{smallmatrix}\right)\) is a selfadjoint unitary with eigenvalues \(1,-1\).
The ideal vacuum compression is \(M(z)\otimes I_2\).
Consequently its pair determinant on a signed normalized radius \(t\) is precisely \(p_{j,z}(t)p_{j,z}(-t)\) for every angle, with \(p_{j,z}(t)=\det(I+t C_j M(z))\).
Under the pulse criterion the smallest singular floor for \(|t|\le\log(N+3)\) is \(c(1+\log(N+3))^{-(2m-1)}\) in \(2m\) coordinates as in the [full dyadic proof](Yin_C_F0380_v6.md#return).
Inter-pair error after multiplication by the cap is \(O(\log(N+3)(N^{-1/32}+N^{-1/4}))\), and the on-site error uses \(H=2m+2\).
Thus simultaneous placement of the retained moderate values into the erased base incurs only \(O_K(\sqrt N\log\log(N+3))\) total possible downward log loss.

At each suppressed edge reveal its angle just before restoring its raw signed coordinate from the full tail; at each retained far edge condition also on its recorded magnitude category.
Both start from zero, even when the background substitute had a different angle.
The ordinary determinant ratio as a polynomial of the signed coordinate along that line has degree at most \(2m\) and constant one.
Before the first failure, a ratio of modulus less than \(N^{-4m}\) forces a root \(w\ne0\) satisfying \(|V-w|<N^{-2}|w|\) by factoring that polynomial at zero.
After revealing the angle, each root is measurable before the true signed coordinate is sampled.
The assumed conditional tail bound gives \(O_m(N^{-2}+T^{-1})\) per suppressed draw, and the same bound at threshold \(\sqrt N\log(N+3)\) for each far draw.
The expected suppressed count on the geometric and site guards is \(O_K(\sqrt N N^{-c})\); this follows from the same unconditional site bounds, the independent flags and the [fourth-trace restriction](Yin_C_F0373_v13.md#selection).
The expected far count is \(O(\sqrt N\log^{-3}(N+3))\).
Therefore the two first-failure bounds together are \(O(N^{-c'})+O(\log^{-4}(N+3))\) apart from the separate global guard costs.
These are summable on all dyadics and tend to zero through all sizes.
The log losses, true-law return, and pathwise upper bound finish the ordinary comparison.
The spectral and algebraic conclusions are those of the [free-resolvent proof](Yin_C_F0380_v8.md#exterior) because the free limit and the real-amplitude one-site tests are the same.

## Current assessment
[Selected decision](#decision-complex-radii-reviewed)

## Assessment history

### Decision complex-radii-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:49 |
| status | open |
| reason | A genuine complex critical core has a bounded ordinary gap at free resolvent points, and erasing all flagged alternatives allows true signed-radius restoration at each disclosed line angle. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Complex critical Wigner models](#statement) | Bounded unrestricted complex upper entries, or complex cubic tails with the conditional signed-radius bound, genuine finite-second-moment diagonals and each fixed nonresonant free resolvent point. |
| argument | [Summable gap in the core](#argument) | Whole complex edge summands, triangular-array strong convergence, complete isometry and marginal summability on an independent product. |
| support | [Complex site comparisons](#sites) | Opposite orientations in leading trees, full flag erasure and transfer of the independent-base geometry. |
| support | [True signed radii](#radii) | Angle-independent free pair test, zero anchor, two stopped tail returns and all dyadic dimensions. |

### Decision complex-radii-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:52 |
| status | proved |
| reason | Strong convergence of the centered complex core and erasure of the flagged alternatives supply the original zero-anchored radial comparison in all physical directions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original complex upper laws](#statement) | Arbitrary bounded complex upper laws or the stated critical signed-radius control, at each fixed nonresonant free resolvent point. |
| argument | [Complex reference and gap](#argument) | Whole edge variables, centered small core, summable marginal norm and inverse guards. |
| support | [Restoration by genuine signed radii](#radii) | Exact angular exchange and true conditional draws for all dyadics. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0386_v9.md#complex-radii-whole-proof) | Core, erasure, angular conditioning, whole-law return and allowable size couplings. |
