---
author: Yin
---
# Brown approximation and the mass at scale zero in C947

## Finding

At 2026-12-20T12:58 UTC I completed the initial independent review for Yin of the [open C947 v1 revision](../../claims/Yin_C_A0947_v1.md#decision-initial) registered at 2026-12-20T12:55 UTC.
I worked in a separate agent context and took no part in developing the proof.
I read the statement, argument, governing rules and named mathematical inputs, using the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I received no proposer discussion, defense or earlier review of C947.
After forming my findings I compared the unchanged dependency passages with [R902](Yin_R_A0902_v1.md#finding), [R904](Yin_R_A0904_v1.md#finding) and [R807](Yin_R_A0807_v1.md#finding).

**Mathematical assessment.**
The whole argument establishes (2), (3), the everywhere potential order and all five equivalent criteria under (1), including for different finite tracial algebras.
This finding covers the classical approximation question in C947 and makes no assessment of completion of A0009.

### From scalar tests to the segment law

The compression formula of C944 compares the quantiles at two parameters on the same projection, in both directions, for each input separately.
A bounded Lipschitz test therefore has the same Lipschitz bound in the parameter for every input.
The full area set is dense, and convergence on any dense set extends to every point by this bound.
For uniformly bounded inputs, star moments give the required second moment and every moment of each squared modulus on a common compact interval at fixed \(z\).
Polynomial approximation and the continuous square root give the asserted singular laws.

On \(|z|\le R\) all translated second moments are bounded by \((R+\sup_j\|T_j\|_2+\|T\|_2)^2\).
At fixed \(s>0\) the cutoff logarithm is bounded below and its growth divided by the squared singular value tends to zero.
Truncation thus gives convergence of its traces, including at the centering parameter zero, and uniform bounds on the disk.
Testing against the Laplacian of a smooth compact test proves convergence of the cutoff measures there.
Unit mass for every input and the limit gives tightness and weak convergence at this \(s\).

The segment mean of \((t+u)^{-2}\) equals \(((x+u)(y+u))^{-1}\) also when \(x=y\).
C944 gives no mass on the zero slice after area integration.
Its identity of measures in \(z,s\) therefore gives the stated \(k_j\,dA\), of mass \(\pi/u\), and \((s+u)^{-2}\) is integrable in \(s\) for the weak limit.
The self-adjoint block has fixed domain in \(z\) for each input since the change is bounded.
The resolvent difference has norm at most \(|z-w|/u\).
Dividing its diagonal blocks by \(i\sqrt u\) gives the inverse differences, so the trace of the product has Lipschitz constant at most \(2u^{-5/2}\).
Averaging against a continuous unit mass in a ball of radius \(r\) thus costs at most \(2ru^{-5/2}\), uniformly in \(j\) and for the limit.
This proves pointwise convergence at every positive scale.

For any compactified subsequential limit of segment laws the inverse square tests agree with the desired law for each \(u>0\).
Integration from \(u\) to infinity is dominated by the inverse square of the parameter and gives the simple inverse test.
All derivatives of each fixed order are uniformly bounded in \(x\) near parameter one.
They give the positive moments of \((1+x)^{-1}\), and total mass gives the constant test.
Polynomial density on \([0,1]\) identifies the limit including the point corresponding to infinity.
The target gives that point zero mass.
This uses no convergence of joint spectral couplings across algebras.
Expanding the square now gives convergence of \(e_{T_j}\) by the mixed term and the equal marginal laws.
The bound \(2/(\pi u)\) suffices for local \(L^1\) convergence in the open region.
By C946 the mixed term integrates to \(\pi/u\) in area and the two marginal tests are finite, giving scale marginal \(N_u-1\) at each \(u>0\).

### Logarithms and spatial mass

The segment first moment is the translated second moment.
Hence \(\log^+ x=o(x)\) controls its upper tail uniformly on disks, while C946 (4) gives area error \(\pi\delta/2\) for the half logarithm cut below at \(\delta\le1\).
For the Brown laws C946 (2) bounds the second moments, giving tightness and the same bound on any weak limit by truncation.
On fixed disks the upper logarithmic tail is uniformly negligible since \(\log^+(R+|w|)=o(|w|^2)\).
The lower cutoff at distance \(\epsilon\) costs at most \(2\pi\int_0^\epsilon r\log(\epsilon/r)\,dr=\pi\epsilon^2/2\).
The doubly truncated tests are bounded and continuous, so both local \(L^1\) passages follow.

C946 (1) now gives local \(L^1\) limit \(W_T+D\).
Along a further subsequence converging almost everywhere on exhausting disks, Fatou in scale gives \(W_T+D\ge W_T\).
For a fixed center the scalar circular mean is \(\log\max(r,|z-w|)\), including equality of the radii by the integrable angular logarithm.
The positive part is controlled by the logarithmic moment, and the mean is bounded below by \(\log r\) for fixed \(r>0\).
Integration in \(w\) and decreasing the disk radii therefore recover the potentials even at value \(-\infty\).
Their order holds everywhere, while their difference is needed only almost everywhere.

Angular averaging about zero gives the nonnegative kernel \(\log^+(|w|/r)\) after subtracting \(\log r\).
The factor \(4\int_0^b r\log(b/r)\,dr=b^2\) verifies the mass of \(D\) by subtracting two finite limits.
The normalization \(\Delta\log|z|=2\pi\delta_0\) gives \(\Delta D=4(\mu_T-\lambda)\).
By (1) and lower semicontinuity of the Brown second moment, the upper limit of the masses of \(W_{T_j}\) is at most \(\|T\|_2^2-m_2(\lambda)\).
This is precisely the mass of the local limit by C946 and the integral of \(D\).
Positivity bounds it by the lower limit of the masses.
Equality forces convergence of the Brown second moments to \(m_2(\lambda)\) and uniformly small spatial tails after retaining a large disk, giving global \(L^1\) convergence.

### Scale limits and the five tests

For \(x\ge0\), \(x^2/(u^2(x+u)^2)\le x/u^3\).
Subtracting the common scalar inverse from both terms gives the asserted \(2\|zI-T_j\|_2^2/(\pi u^2)\) bound, integrable at infinity uniformly on each disk.
The spatial marginal controls the complement of the disk.
After subtracting \(f(z,0)\), uniform continuity on the disk times \([0,1]\) and bounded total masses control the small scales.
Interior convergence handles the remaining compact region, and restoring \(f(z,0)\) leaves exactly \(D\,dA\otimes\delta_0\) in addition to the interior measure.
The minimum of the two densities converges in \(L^1\) by domination by \(e_T\).
Subtracting twice its integral gives the asserted absolute difference limit.

On each weakly convergent Brown subsequence both density distances tend to \(\int D\,dA=m_2(\mu_T)-m_2(\lambda)\).
Its vanishing is equivalent to equality of the laws by positivity and (3).
Every subsequence has such a further subsequence, proving the first four equivalences.
The fourth implies the fifth by the scale marginal and integrability of \(e_T\).
Conversely a continuous scale cutoff between zero and one supported below \(\delta\) and equal to one at zero bounds the extra mass from above by the limsup in the fifth test.
Sending \(\delta\) down to zero forces equality of the laws on every limiting subsequence.

### Source assessment

The finite trace and \(L^2\) hypothesis give the settings of [FK86 U001](../literature/FK86/Yin_U001.md#measure-topology-interface) and [HS07 U002](../literature/HS07/Yin_U002.md#affiliated-brown-probability), including the positive logarithmic moment and the full logarithm convention.
I used their recorded statement and applicability checks and the corresponding input reviews above, without re-auditing the external proofs.
I checked [Śniady, arXiv v4, Section 2.6, pp. 5–6](../../literature/pdf/Sni02--arxiv-v4.pdf#page=5).
The nilpotent shifts converge in star moments to a Haar unitary with respective Brown laws \(\delta_0\) and uniform circle probability.
They give \(D(z)=(2/\pi)\log^+(1/|z|)\) almost everywhere, of mass one, consistent with (2).
Lemma 2 gives the upper bound at a fixed translate for deterministic matrices as a special case.
The printed polynomial comparison on p. 6 uses \([0,\|x\|]\) before evaluating at \(|x-\lambda|\).
For that use the interval must cover the translated modulus, as when applying the zero-translate argument to the translated variable.
This source serves as a comparison only.
I found no unresolved proof dependency or missing attribution in C947 at the inspected scope.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C947 statement](../../claims/Yin_C_A0947_v1.md#statement) | All assumptions, dense and bounded specializations, subsequential assertions, (2)–(3) and the five equivalent tests. |
| [Finding](#finding) | [C947 argument](../../claims/Yin_C_A0947_v1.md#argument) | Whole argument from scalar convergence through segment recovery, logarithm estimates, tightness, exact limiting masses and both directions of the criteria. |
| [Finding](#finding) | [C944](../../claims/Yin_C_A0944_v1.md#decision-reviewed-circle-probability) | Quantile perturbation, cutoff potentials, probabilities and the affiliated segment measure identity including the zero slice. |
| [Finding](#finding) | [C946](../../claims/Yin_C_A0946_v1.md#decision-reviewed-second-moment-loss) | Density and mass identities, inverse square integrals, segment lower cutoff error and angular integration. |
| [Finding](#finding) | [C852](../../claims/Yin_C_A0852_v1.md#subharmonic-functions-and-circle-means) | Circular means of the logarithmic kernel and their Laplacian normalization. |
| [Finding](#finding) | [Śniady comparison](../literature/Sni02/readme.md#unaudited-discovery-overview) | Section 2.6, nilpotent shifts and the direction of Lemma 2 in arXiv v4, pp. 5–6. |
