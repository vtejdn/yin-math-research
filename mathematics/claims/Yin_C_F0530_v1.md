---
author: Yin
---

# Brown limits with a logarithmic number of random entry changes

<a id="statement"></a>
## A mixture criterion for the original law

Take the [independent arrays and fixed affine realization](Yin_C_F0418_v6.md#statement) with (L-off), (D-trunc), any coupling across sizes and \(Q(s)\) injective in the free semicircular model.
Use
\[
          R=D-CQ^{-1}B,\qquad L_z=\begin{pmatrix}D-z I_m&C\\ B&Q\end{pmatrix},
                \qquad \mu=\mu_{R(s)}^{\rm Br} .
\]
Use the affiliated evaluation and normalized matrix traces.
Allow an absent denominator.
In one [strict algebraic flag](Yin_C_F0418_v6.md#generic) of the numerator, require in each noisy diagonal block of size \(q\) the [mixture test](Yin_C_F0529_v1.md#statement) in one active color.
Use fixed \(0<c<1/2,\ 0<\epsilon\le1\) and require the following at all sufficiently large sizes.

* On at least \(c n^2\) strict uppers the normalized entry has a component of weight at least \(C_0(q,c,\epsilon/2)\log n/n^2\).
* This component satisfies the [two-coordinate polynomial test (1)](Yin_C_F0528_v1.md#statement) through degree \(2q\), with exponent \(\epsilon\) and \(a_n=o(n/\log n)\).

The parameters and colors may be chosen separately in different blocks, with colors allowed to vary with size.
Then the following hold.

1. Almost surely along all sizes where \(\det L_z(W)\) is a nonzero polynomial, its root probability in degree \(mn\), with missing roots at infinity, converges weakly on the sphere to \(\mu\).
   On all exact sizes, where \(\det Q(W)\ne0\), the empirical eigenvalue probability of \(R(W)\) converges weakly on the plane to \(\mu\).
2. The [input noise and Taylor conclusions](Yin_C_F0517_v1.md#statement) hold through all sufficiently large sizes.
   This uses any deterministic \(t_n>0\) in \(W(t_n)=(W+t_nG)/\sqrt{1+t_n^2}\) with independent normalized GUE inputs \(G\), or the first nonzero Taylor form of the homogeneous numerator determinant at zero in the same noise parameter.
   The first evaluations are eventually exact almost surely.
   In the Taylor case the almost-sure projective limit applies to both the random root probability and its conditional mean given \(W\).
   Missing mass can be placed at zero for planar weak limits.
3. The centered potentials, with kernel \(\log|z-y|-\log^+|y|\) for finite \(y\) and zero at infinity, converge almost surely in every finite local \(L^v,\ 1\le v<\infty\), and every positive finite moment of each disk norm error tends to zero.
   Use zero error off the specified events for statements on selected sizes.
   The corresponding ordinary potential limit in each mode is equivalent to convergence in that mode of the positive log moments of the finite parts.

For a matrix polynomial use an [everywhere exact word-chain realization](Yin_C_F0394_v1.md#planar).
Under the block condition this gives almost-sure weak Brown convergence through all sizes and weak convergence of mean probabilities.
The [additional polynomial modes](Yin_C_F0517_v1.md#polynomials) also hold under the bounded average raw diagonal second moments there.

Other blocks with a [positive rank-one energy, constant tuple after algebraic equivalence or the earlier derivative hypothesis](Yin_C_F0526_v1.md#statement) can be included in the same realization.
There is no test on the directions of colors used solely in the denominator outside the stated numerator tests.
These results concern [almost-sure convergence](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) for the given law and do not imply eventual exactness of the original rational evaluation.

<a id="changes"></a>
## Small changes to arbitrary triangular arrays

Start with **any** arrays satisfying the two original array conditions.
Fix the realization.
There is a finite \(K\) such that the following modification gives all the preceding conclusions for the modified inputs.
Independently at each strict upper in each color, with probability
\[
                           p_n=\min(1,K\log n/n^2)
\]
replace its normalized value \(w\) by
\[
                 \frac{w+\sigma_n Z}{\sqrt{1+\sigma_n^2}},
       \qquad 0<\sigma_n\le1,\qquad \log(1/\sigma_n)=o(n/\log n).         \tag{1}
\]
Here the \(Z\)'s are independent centered circular Gaussians of second absolute moment \(1/n\), independent of the inputs and the coins.
Use Hermitian reflection and leave all diagonals unchanged.
Alternatively each \(Z\) may have independent real and imaginary coordinates uniform on centered equally spaced grids of \(\lceil n^3\rceil+1\) points, each coordinate scaled to variance \(1/(2n)\).
Use the same independence across entries and from the original data.
Thus an entirely atomic implementation is possible with atomic inputs.
The parameter \(\sigma_n\) is deterministic.

Almost surely eventually only \(O(\log n)\) strict uppers are selected in total.
The difference of each input matrix from its original has rank \(O(\log n)\) and operator norm \(O(n^2\sigma_n\log n)\) almost surely eventually.
For example one may take \(\sigma_n=e^{-\sqrt n}\).
In particular this construction gives almost-sure weak Brown convergence of every fixed matrix polynomial of the modified arrays for a suitable \(K\).
It supplies no transfer of the eigenvalue limit back to the original nonnormal matrices merely from the smallness of the changes.

<a id="proof"></a>
## From the block test to the spectral probability

At each noisy strict block satisfying the mixture hypothesis apply (3) of the mixture test, using exponent \(\epsilon/2\).
The logarithm of \(B_T\) divided by \(n\) differs from one real scalar by a term tending to zero in all the stated norms with the maximum absolute error over sheets, as in the [exposed minor comparison](Yin_C_F0516_v1.md#comparison).
Indeed the minors in \(B_T\) have degree \(O(1+|T|)=o(n)\) and give a nonzero vector over the field on the invertible sizes.
The strict comparison up to a scalar follows for every such block, with no relation among the chosen colors of different blocks required.
Use the [assembly of blocks](Yin_C_F0526_v1.md#assembly), also for the allowed other blocks.
On each nonzero numerator size the diagonal blocks are invertible over the field, and the log modulus of the numerator determinant divided by \(n\) differs from \(m\) times the free Brown potential by a scalar and an error tending to zero in all the indicated disk norms.
The Laplacian and the finite Schur identity give the first claim.

For the full-sequence noise conclusion we verify the component hypothesis after normalization.
When \(t_n\le1\), condition on the added Gaussian at a distinguished position, keeping the same mixture coin.
With probability \(1-O(n^{-5})\) this Gaussian has modulus at most \(n^2\) by its second moment.
The transformation of the old component is a dilation by a factor between \(1/\sqrt2\) and one followed by translation by at most \(n^2\).
For every polynomial \(P\) of degree at most \(2q\), its composition with this map has coefficient norm at least \(n^{-C_q}\|P\|_{\rm coef}\), by expanding the composition back with the inverse map.
Thus the new component satisfies the value test with \(a_n+C_q\log n\) and error probability at most \(n^{-1-\epsilon}+O(n^{-5})\).

When \(t_n>1\) use the whole law as component and condition on the original entry instead.
Again \(|w|\le n^2\) except with probability at most \(n^{-5}\).
The real Gaussian coordinates now have standard deviation at least \(1/(2\sqrt n)\) and means of modulus at most \(n^2\) on that event.
Use the [two-coordinate interpolation bound](Yin_C_F0528_v1.md#laws) with interval radius \(n^{-6}\) to obtain cost \(O_q(\log n)\) and failure at most \(n^{-1-3/4}+n^{-5}\) eventually, including the exceptional event.
In both cases the test thus holds at exponent \(\epsilon/2\) with a common enlarged scale \(a_n+O_q(1+\log n)=o(n/\log n)\).
The component weight still suffices for this exponent.

The [noise and Taylor passage](Yin_C_F0517_v1.md#perturbations) now gives the second conclusion.
It uses the two array hypotheses after normalization, generic exactness, and the exact limit for every positive deterministic sequence, including a sufficiently small one approximating the Taylor probability with summable errors.
The conditional mean follows by integrating fresh independent Gaussians over almost every input path.
The [centered kernel and polynomial estimates](Yin_C_F0517_v1.md#modes) use only the resulting weak limits and the extra diagonal hypothesis for the additional polynomial modes.
Thus they apply here as well.

<a id="verify"></a>
## Verifying the small changes

Modification (1) preserves centering, second absolute moment and independence within each size.
In the off-diagonal Lindeberg sum the contribution on selected positions is at most \(p_n\) by the second moments alone.
The contribution on unselected positions is bounded by the original sum.
The diagonal assumption is unchanged.

Take \(c=1/4,\ \epsilon=1/2\) and choose \(K\) large enough for the finitely many blocks of the fixed realization.
Conditionally on selection the old entry still has the original law.
Outside probability \(n^{-5}\) its modulus is at most \(n^2\).
Conditional on such an old value the new real coordinates are independent with means bounded by \(n^2\).
In the Gaussian case their standard deviations are at least \(\sigma_n/(2\sqrt n)\).
In the grid case their spacings are at least \(c'\sigma_n n^{-7/2}\) for an absolute \(c'>0\), by the variance of equally spaced points.
The latter coordinates are bounded by \(n^3\) for large \(n\).
In both cases take interval radius \(\rho_n=\sigma_n n^{-6}\).
Each interval then has probability at most \(n^{-3}\) eventually, by the Gaussian density bound or by counting one grid point.
Use two-coordinate interpolation with exponent \(3/4\), then add the old-entry exception.
This proves the test at exponent \(1/2\) with
\(a_n=O_q(1+\log n+\log(1/\sigma_n))=o(n/\log n)\).

Finally if \(S\) counts selected positions across all colors then \(\mathbb E e^S\le\exp((e-1)\mathbb E S)\) with \(\mathbb E S=O(\log n)\).
Exponential Markov at a sufficiently large multiple of \(\log n\) gives summable failure.
Every old entry and new noise value has modulus at most \(n^2\) eventually almost surely by the union bound and the same second moment estimate.
Since \(0\le1-(1+\sigma_n^2)^{-1/2}\le\sigma_n^2\), each pair contributes an operator of rank at most two and norm at most \(2n^2\sigma_n\).
This proves the asserted bounds.

## Current assessment

[Selected decision](#decision-logarithmic-reviewed)

## Assessment history

### Decision logarithmic-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T03:56 |
| status | open |
| reason | The logarithmic indicator count supplies each required strict limit. The same tests persist under normalized input noise, and both Gaussian and grid changes realize them on any starting arrays. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Mixture criterion](#statement) | All spectral, regularized and potential conclusions with the indicated events and block choices. |
| argument | [Proof of the criterion](#proof) | Scalar offsets, aggregation, noise stability, Taylor passage and moments. |
| support | [Sparse changes](#changes) | Two random modifications of arbitrary input arrays, number and size of changes. |
| support | [Verification](#verify) | Original array conditions, concentration, scale and norm bounds. |
| dependency | [Independent arrays and fixed affine realization](Yin_C_F0418_v6.md#statement) | Model, denominator, sizes and normalized trace conventions. |
| dependency | [Strict algebraic flag](Yin_C_F0418_v6.md#generic) | Strict diagonal blocks over a common extension. |
| dependency | [Mixture test](Yin_C_F0529_v1.md#statement) | Logarithmic count and relative strict determinant limit. |
| dependency | [Two-coordinate polynomial test (1)](Yin_C_F0528_v1.md#statement) | Value test, degree and normalization. |
| dependency | [Input noise and Taylor conclusions](Yin_C_F0517_v1.md#statement) | Precise regularization and potential conclusions. |
| dependency | [Everywhere exact word-chain realization](Yin_C_F0394_v1.md#planar) | Universal finite polynomial realization. |
| dependency | [Additional polynomial modes](Yin_C_F0517_v1.md#polynomials) | Additional modes with diagonal second moments. |
| dependency | [Positive rank-one energy, constant tuple after algebraic equivalence or the earlier derivative hypothesis](Yin_C_F0526_v1.md#statement) | Other sufficient block tests and energy after input noise. |
| support | [Almost-sure convergence](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure question. |
| dependency | [Exposed minor comparison](Yin_C_F0516_v1.md#comparison) | Scalar replacement of the exposed minor term. |
| dependency | [Assembly of blocks](Yin_C_F0526_v1.md#assembly) | Sum of strict limits, potentials and root probabilities. |
| dependency | [Two-coordinate interpolation bound](Yin_C_F0528_v1.md#laws) | Two-coordinate estimates, Gaussian and discrete grids. |
| dependency | [Noise and Taylor passage](Yin_C_F0517_v1.md#perturbations) | Generic exactness, Taylor approximation and conditional mean. |
| dependency | [Centered kernel and polynomial estimates](Yin_C_F0517_v1.md#modes) | Centered kernel, ordinary scalar test and polynomial modes. |

### Decision logarithmic-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T04:00 |
| status | proved |
| reason | The inspected proof supplies the spectral conclusions under the original mixture test and for the two modified laws. The size bound on old entries uses only strict uppers, with no changes to the diagonals. The estimates do not imply spectral transfer to arbitrary unmodified inputs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Mixture criterion](#statement) | All spectral, regularized and potential conclusions with the indicated events and block choices. |
| argument | [Proof of the criterion](#proof) | Scalar offsets, aggregation, noise stability, Taylor passage and moments. |
| support | [Sparse changes](#changes) | Two random modifications of arbitrary input arrays, number and size of changes. |
| support | [Verification](#verify) | Original array conditions, concentration, scale and norm bounds. |
| dependency | [Independent arrays and fixed affine realization](Yin_C_F0418_v6.md#statement) | Model, denominator, sizes and normalized trace conventions. |
| dependency | [Strict algebraic flag](Yin_C_F0418_v6.md#generic) | Strict diagonal blocks over a common extension. |
| dependency | [Mixture test](Yin_C_F0529_v1.md#statement) | Logarithmic count and relative strict determinant limit. |
| dependency | [Two-coordinate polynomial test (1)](Yin_C_F0528_v1.md#statement) | Value test, degree and normalization. |
| dependency | [Input noise and Taylor conclusions](Yin_C_F0517_v1.md#statement) | Precise regularization and potential conclusions. |
| dependency | [Everywhere exact word-chain realization](Yin_C_F0394_v1.md#planar) | Universal finite polynomial realization. |
| dependency | [Additional polynomial modes](Yin_C_F0517_v1.md#polynomials) | Additional modes with diagonal second moments. |
| dependency | [Positive rank-one energy, constant tuple after algebraic equivalence or the earlier derivative hypothesis](Yin_C_F0526_v1.md#statement) | Other sufficient block tests and energy after input noise. |
| support | [Almost-sure convergence](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Almost-sure question. |
| dependency | [Exposed minor comparison](Yin_C_F0516_v1.md#comparison) | Scalar replacement of the exposed minor term. |
| dependency | [Assembly of blocks](Yin_C_F0526_v1.md#assembly) | Sum of strict limits, potentials and root probabilities. |
| dependency | [Two-coordinate interpolation bound](Yin_C_F0528_v1.md#laws) | Two-coordinate estimates, Gaussian and discrete grids. |
| dependency | [Noise and Taylor passage](Yin_C_F0517_v1.md#perturbations) | Generic exactness, Taylor approximation and conditional mean. |
| dependency | [Centered kernel and polynomial estimates](Yin_C_F0517_v1.md#modes) | Centered kernel, ordinary scalar test and polynomial modes. |
| review | [Independent review](../audits/reviews/Yin_R_F0534_v1.md#finding) | Entire criterion and modifications, all block options, exact and projective events, Taylor and Gaussian regularizations, centered and polynomial modes. |
