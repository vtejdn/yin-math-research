---
author: Yin
---

# Independent proof review of the two critical real shifts for correlated sign forms

<a id="critical-shifts-whole-proof"></a>
## Finding for both critical shifts

Review performed on 2026-12-01 at 17:42 UTC for Yin.
A separately assigned reviewer outside the development of this proof checked the fixed [statement](../../claims/Yin_C_F0356_v4.md#statement), complete [argument](../../claims/Yin_C_F0356_v4.md#argument) and the mathematical inputs specified below.
The reviewer knew the subject and the preceding result's two exceptional parameters from the Task records.
The working draft, proof-generation dialogue, author explanations and earlier review texts were not used to form this finding.
The claimed two floors and logarithmic conclusions follow at both stated critical shifts under the original independent sign law.
The result gives an almost-sure limsup through all dimensions and an almost-sure limit along the dyadic dimensions for every cross-size coupling.
The argument supplies no almost-sure full-sequence limit at the critical shifts.

### Dyson equation and the cusp

Both diagonal covariance coefficients are \(\nu=5\sqrt2\); the off-diagonal covariance is \(k=5\sigma\).
Substitution of \(t=(\nu+k)/\sqrt\nu\) into the scalar equation in \(R=\nu+d\) gives the displayed \(d^3(a_0+d)\) identity.
Since \(a_0=(\nu-k)(\nu+k)/\nu>0\) for both signs, its positive small branch has \(c_0^3=\nu^2(\nu+k)/(\nu-k)\).
The implicit-function argument applies after division by \(w^2\) in the variable \(d/w^{2/3}\).
In the upper half-plane the positive branch agrees on the imaginary axis with the resolvent trace, which identifies the germ by analytic continuation.
At either real boundary ray \(\operatorname{Re}(-iE)^{1/3}=(\sqrt3/2)|E|^{1/3}\), giving the stated density and local mass.
The boundary values are continuous and bounded near zero, so inversion adds no singular part there.
Substituting \(h^2=(\nu-k)d/(\nu^2(\nu+k))+O(d^2)\) into the two-channel determinant gives \(3(\nu-k)d/\nu^2+O(d^2)\).
The other eigenvalue on this plane is \(1-k/\nu+O(d)\), as its trace changes by \(O(d)\).
The two anticommuting modes stay separated from zero and the off-diagonal entries mixing the first two channels are \(O(h)\).
This verifies the unique small eigenvalue, its direction, and the inverse-norm scale.

### Isolation and the random resolvent

Subtracting the two diagonal zero-height equations gives \((p-q)(1/D-\nu)=0\).
The second factor stays nonzero near \(D=-1/\nu\).
For \(p=q\ne0\) the equations force \(D=-1/\nu,\ u=1/\sqrt\nu,\ p^2=0\).
The remaining scalar equation has derivative \((k-\nu)/\sqrt\nu\ne0\) at that root.
This isolates the desired root throughout the complex symmetric slice, the slice containing all physical diagonal blocks and their average.

In the deleted-row Schur identity the conditional quadratic form uses two independent signs per remaining physical site.
The conditional mean has exactly the covariance in the Dyson equation; centered cross terms have conditional \(p\)-norm at most \(Cp\|G^{(i)}\|_{\rm HS}/N\) by random splitting and two sign inequalities.
Testing the bounded-rank resolvent difference against a channel matrix costs \(O((N\eta)^{-1})\) in normalized trace.
Under the current diagonal-block guard the Ward bound consequently gives a uniform Schur error \(O_D(\log N/\sqrt{N\eta}+(N\eta)^{-1}+N^{-1/2})=o(1)\).
The conditional probability estimate is taken before imposing the guard, providing one event for all sites and the polynomial mesh.
At fixed positive initial height the resolvents are bounded and the imaginary part of the limiting inverse equation forces strict positivity.
For instance its symmetric solution has equal diagonals: the alternative \(D=1/\nu\) from subtraction would give a negative imaginary trace.
In the basis diagonalizing \(X\) the resulting two scalar Dyson equations have positive weights \((\nu\pm k)/2\).
Their positive solutions are unique by the usual imaginary-part contraction: normalize the difference of two solutions in each channel by the geometric mean of their imaginary parts.
For each channel, Cauchy--Schwarz bounds the coefficient row sum by the geometric mean of the corresponding normalized covariance sums of the two solutions, both strictly below one because the height is positive.
This also verifies that the initialized limit is the explicit solution.
The compact symmetric annulus has a strictly positive residual at zero height.
Within its outer boundary the inverse in the residual is uniformly bounded.
A mesh step of size at most \(N^{-4}\) moves a resolvent by \(O(N^{-4+62/32})\).
Thus the next site guard can use the existing error event, restore the bound by inversion, and exclude the annulus by averaging.
No quantitative inverse stability at the cusp or conditional local law with fixed diagonal words enters this induction.

### Floors and logarithms

For \(\sigma=1\) take the difference \(2(1,0)\), and for \(\sigma=-1\) take \(2(-1,1)\); the latter gives \(D_2-D_1=\operatorname{diag}(r,2/r)>0\).
The path representation in v2 is exactly the original sign law at an independent binomial index conditional on the number of active sites.
Its central count conditioning costs only a polynomial factor.
The new diagonal-block bound covers \(b,2a\) and every dyadic test height used to count eigenvalues down to \(a=N^{-31/32}\).
Removing all random diagonal blocks at scale \(b=N^{-1/3}\) costs \(O(N^{-1/2}/b)=o(1)\); the resulting projection is independent of the diagonal words.
The matrix sign bound and sampling without replacement then give the claimed mass on the next \(\ell=\lceil N^{1/8}\rceil\) sites.
The scalar sampling exponent \(\ell/(Na)\) dominates \(Na\log N\).
The min-max increment exceeds \(2N^{-3}\); each eligible index therefore has at most \(\ell\) visits.
The two Schur complements give the stated inertia upper bound even at a zero endpoint eigenvalue.
The conditional expectation of the positive displacement is taken at the initial endpoint before observing its future sampling set.
Together the count \(O(N^{1/32}+(\log N)^{3/2})\) and the maximal binomial atom \(O(N^{-1/2})\) give the floor error \(O(N^{-1/4})\).

The swapped block pivot contributes \(t^N\) in absolute value, canceling the reciprocal power from the complement \(-(\sigma/t)(VU-z_\sigma)\).
Its inverse corner gives \(s_{\min}(UV-z_\sigma)\ge t\,s_{\min}(H)\), with simultaneous singularity in the zero case.
The same unit triangular operations yield the factor of two for the normalized free logarithms.
The free cusp density gives integrability of its negative logarithm near zero, and the free pencil is bounded.
For this finite target the polynomially clipped logarithm at \(N^{-3}\) has its almost-sure limit under the two-moment hypotheses, before any use of translation regularity.
The dyadic floor probabilities are summable, and in every dimension the clipped quantity bounds the ordinary logarithm from above.
These facts give convergence in probability, the dyadic almost-sure limit and the full-sequence almost-sure limsup under each permitted coupling.
The noncritical chords in v3 cover both signs in their stated ranges, and the zero shift adds the two scalar log limits on the same sequence, without independence between the forms.
These checks concern each prescribed real shift of this fixed pair of forms.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Critical shifts](#critical-shifts-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Critical shifts](#critical-shifts-whole-proof) | [v4 statement](../../claims/Yin_C_F0356_v4.md#statement) | Both shifts, sign laws, tail probabilities, logarithms, normalization and coupling. |
| [Critical shifts](#critical-shifts-whole-proof) | [v4 argument](../../claims/Yin_C_F0356_v4.md#argument) | Whole proof for this pair of correlated forms. |
| [Critical shifts](#critical-shifts-whole-proof) | [Critical Dyson solution](../../claims/Yin_C_F0356_v4.md#cusp) | Critical exponent, density, modes and stability direction. |
| [Critical shifts](#critical-shifts-whole-proof) | [Zero-height root](../../claims/Yin_C_F0356_v4.md#isolation) | Local isolation in the complex symmetric slice. |
| [Critical shifts](#critical-shifts-whole-proof) | [Diagonal blocks](../../claims/Yin_C_F0356_v4.md#weak-law) | Schur concentration, Ward estimate, annular exclusion and continuation. |
| [Critical shifts](#critical-shifts-whole-proof) | [Critical sign flow](../../claims/Yin_C_F0356_v4.md#spectral-flow) | New input to the original-law comparison and the log limits. |
| [Critical shifts](#critical-shifts-whole-proof) | [Balanced Dyson equations](../../claims/Yin_C_F0356_v3.md#stability) | Positive ray solution and stability decomposition; noncritical parameters. |
| [Critical shifts](#critical-shifts-whole-proof) | [Block and free determinants](../../claims/Yin_C_F0356_v3.md#argument) | Scalar floor, unit triangular reduction and normalized free logarithm. |
| [Critical shifts](#critical-shifts-whole-proof) | [Remaining real shifts](../../claims/Yin_C_F0356_v3.md#statement) | Application to noncritical parameters and zero. |
| [Critical shifts](#critical-shifts-whole-proof) | [Two sign words](../../claims/Yin_C_F0356_v2.md#argument) | Conditional central laws and their polynomial cost. |
| [Critical shifts](#critical-shifts-whole-proof) | [Available sites](../../claims/Yin_C_F0356_v2.md#negative-sites) | Diagonal removal, projected negative sites and predictable sampling. |
| [Critical shifts](#critical-shifts-whole-proof) | [Endpoint estimates](../../claims/Yin_C_F0356_v2.md#crossings) | Eligible indices, binomial atoms and final floor exponent. |
| [Critical shifts](#critical-shifts-whole-proof) | [Sampling estimates](../../claims/Yin_C_F0356_v1.md#negative-sites) | Matrix sign moment bound and sphere net at the stated scales. |
| [Critical shifts](#critical-shifts-whole-proof) | [Min-max and inertia](../../claims/Yin_C_F0356_v1.md#crossings) | Visit bound, both Schur complements and the dyadic trace estimate. |
| [Critical shifts](#critical-shifts-whole-proof) | [Polynomial cutoff](../../claims/Yin_C_F0186_v40.md#determinant) | Finite-target clipped logarithm under only the original moment hypotheses. |
