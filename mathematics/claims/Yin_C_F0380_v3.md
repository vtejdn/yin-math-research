---
author: Yin
---

# Prescribed nonreal determinants for free positive symmetrizers with critical tails

<a id="statement"></a>
## A test on individual pulses

Fix independent real symmetric Wigner colors \(W_{1,N},\ldots,W_{g,N}\) with the normalization, original fixed centered upper laws of variance one and centered finite-second-moment diagonal laws of [F0014](../tasks/Yin_T_F0014_v1.md#contract).
Each raw upper law is either bounded, or symmetric and satisfies for some fixed \(C\), at all sufficiently large \(T\),
\[
 \Pr(|\xi|>T)\le C T^{-3},\qquad
 \sup_{w\in\mathbb C}\Pr(|\xi-w|\le h|w|\mid |\xi|>T)\le C(h+T^{-1})
 \quad(0<h<1/2)
\]
whenever the conditioning event has positive probability.
Different colors may have different laws and any coupling is allowed across sizes.

Fix \(\alpha\ge2\), a real-coefficient formally selfadjoint scalar polynomial \(B\) in all the colors, and set \(P=(\alpha+x_1)B\).
Let \(s\) denote the independent standard semicirculars in the real Fock representation, \(P_\Omega\) the vacuum projection, \(z\notin\mathbb R\) a fixed point, and \(u(z)=\log\Delta_\tau(P(s)-z)\).
If the first upper law is unbounded, assume that \(z\) is not an eigenvalue of the genuine free pulse \(P(s_1+tP_\Omega,s_2,\ldots,s_g)\) for any real \(t\).
There is no pulse assumption if the first upper law is bounded.
Then under the original laws
\[
  N^{-1}\log|\det(P(W_N)-z)|\longrightarrow u(z)
               \quad\text{in probability through all dimensions}.
\]
Along a deterministic dyadic subsequence the convergence holds almost surely under every coupling, and the full-sequence almost-sure limsup equals \(u(z)\).
The proof does not give a common probability-one event for uncountably many \(z\).

In particular, if simultaneous sign reversal of a specified subset of the variables other than \(x_1\) sends \(B\) to \(-B\), these conclusions hold for every prescribed \(z\) with both real and imaginary parts nonzero.
Finite bounded upper laws in the sign-reversed colors do not have to be sign-symmetric: the sign involution used here is that of the *free* semicircular representation.
Multiple raw colors can have critical tails.
For the specific integer model and \(B=xy+yx+wyw\) the [stronger two-channel calculation](Yin_C_F0380_v2.md#statement) also gives convergence on the entire dyadic sequence off the axes.

<a id="argument"></a>
## Free pulses and exact affine representation

At the free sample \(A=\alpha+s_1\ge0\), the nonzero spectrum of \(AB(s)\) agrees with that of the selfadjoint sandwich \(A^{1/2}B(s)A^{1/2}\) off zero by the cyclic inverse identity.
The normalized free logarithms of the two operators at nonzero \(z\) agree by the same two triangular determinant eliminations as in the [free positive-factor calculation](Yin_C_F0358_v1.md#free-inertia).
In particular \(u(z)\) is finite.

Take the [exact word-chain linearization](../ledger/Yin_L_F0058_v2.md#exact-linearization) of \(P-z\), denoted by \(\mathcal L_z=C_0+\sum_c C_c x_c\) with fixed channel dimension \(m\).
Its auxiliary pivot is triangular with unit diagonal before and after every perturbation.
Schur elimination thus preserves finite determinant ratios exactly, and equivalence at the free realization uses bounded triangular polynomial multipliers.
Let \(G=(\operatorname{id}\otimes\tau)(\mathcal L_z(s)^{-1})\).
For a real pulse of color \(j\) the finite-rank update on the Fock vacuum coordinates gives the scalar polynomial \(p_j(t)=\det(I_m+t C_jG)\).
In particular \(p_j(0)=1\).
If \(p_j(t)=0\), the inverse of \(\mathcal L_z(s)\) applied to a vacuum-channel vector gives a nonzero kernel vector of the perturbed \(\mathcal L_z\); the unit auxiliary triangular pivot then gives an eigenvector at \(z\) of the pulsed physical product.
For \(j\ne1\) this cannot occur at a nonreal \(z\), since the first factor is unchanged and positive and the perturbed second factor is selfadjoint.
For an unbounded first color it is excluded by the stated hypothesis.
In the sign-reversal case the pulsed first factor has negative index at most one.
The free sign involution fixes the first variable and the vacuum projection, and real conjugation fixes the product.
The [isotropic-subspace argument](Yin_C_F0380_v2.md#argument) excludes every off-axis eigenvalue.
For each relevant color the limiting reflected polynomial is \(p_j(t)p_j(-t)\), by diagonalizing the exchange of two equivalent endpoint coordinates.
For each fixed \(L<\infty\) these finitely many polynomials have a uniform strictly positive modulus on \(|t|\le L+1\).
No assertion on their degrees at infinity is used.

<a id="base"></a>
## An independent bounded reference with small negative first part

For the unbounded upper laws flag the unordered strict edges of raw magnitude exceeding \(T=K\sqrt N\), where \(K\le1\) is fixed sufficiently small below; use the original entries at unflagged edges and independent conditional-small substitutes at the flags.
No marks are needed in bounded colors.
The resulting complete background is independent of every flag.
The expected total number of flags over all colors is \(O_K(\sqrt N)\).
Its normalized diagonal noises are \(o_{\Pr}(1)\) since \(N\Pr(|\zeta|>\epsilon\sqrt N)\to0\) for each fixed \(\epsilon>0\).

For each unbounded color split its symmetric conditional-small entries at raw threshold \(\sqrt N/\log^3(N+3)\).
The smaller part is centered with normalized variance at most \((1-\Pr(|\xi|>T))^{-1}/N\); its norm is at most \(2+o_{\Pr}(1)\) in the sense of exceeding any fixed \(2+\epsilon\) with vanishing probability, by the [even-walk sharp core bound](Yin_C_F0373_v5.md#core-norm).
The chance that any site has three intermediate incident edges is \(O_K(N^{-1/2}\log^{27}(N+3))\) by the tail inequality and independence.
The remaining intermediate edge matrix has norm at most \(2K\) by row sums.
For each bounded centered real upper law the zero-diagonal native Wigner norm is at most \(2+o_{\Pr}(1)\) by [Anderson's spectral confinement](../literature/pdf/And13--arxiv-v3.pdf#page=4), with zero diagonal and bounded real coordinates satisfying the paper's five input assumptions.
Thus background norms are bounded by fixed constants and, for \(A_0=\alpha+W^0_1\), \(\|(A_0)_-\|\le 2K+o_{\Pr}(1)\) in the same fixed-slack sense.
Write \(B_0=B(W^0)\).
The bound for \(\|B_0\|\) depends on the fixed polynomial and a common norm bound for the colors, uniformly for \(K\le1\).

The empirical laws of fixed selfadjoint background polynomials converge weakly in probability to the same free laws as the original polynomials by the original weak law and a rank \(O_{\Pr}(\sqrt N)\) comparison for each fixed word expansion.
In particular the normalized negative index of \(A_0\) tends to zero since \(\alpha+s_1\) has no atom at zero and is nonnegative.
On the norm guards approximate \(|A_0|^{1/2}\) uniformly by fixed real polynomials on the common spectral interval.
This gives the free weak limit of the bounded Hermitian sandwich \(|A_0|^{1/2} B_0 |A_0|^{1/2}\).
Take \(K\) sufficiently small depending on \(B,z\) that the bound
\((2/|\operatorname{Im}z|)\|B_0\|\sqrt{\|A_0\|\|(A_0)_-\|}<1/2\) holds with probability tending to one.
The [negative-space determinant and cyclic inverse comparisons](Yin_C_F0373_v9.md#physical-tail-space) now bound the physical inverse of \(P(W^0)-z\) uniformly and show that its ordinary normalized log tends to \(u(z)\) in probability.
These identities use only that \(A_0,B_0\) are selfadjoint, and the determinant correction is bounded by a constant times the vanishing negative rank after normalization.
The triangular multipliers also give a uniform bound for \(\mathcal L_z(W^0)^{-1}\).

<a id="pair"></a>
## Sampled pairs on a fixed compact amplitude interval

At a uniformly sampled site each diagonal physical block of that affine inverse converges in probability on the guards to its free trace \(G\).
Here one can approximate each inverse on the common norm and inverse-norm guards by fixed polynomials in the actual inputs using the singular-square inverse and the adjoint, to any fixed operator-norm accuracy.
For clarity, diagonal entries of any fixed background word have the required convergence at a typical site.
For the unbounded colors couple the background to the original entries symmetrically clipped at a fixed raw height \(H<T\), using the original unflagged values and the independent substitute at each flag.
The expected normalized squared Hilbert--Schmidt difference is bounded by \(C(\mathbb E[|\xi|^2\mathbf1_{|\xi|>H}]+\Pr(|\xi|>T))\).
Remove the diagonal noises in both samples at an \(o_{\Pr}(1)\) operator cost.
For fixed \(H\) the symmetrically clipped centered colors have norm at most a fixed constant with probability tending to one, uniformly in the choice of the fixed large \(H\) as a bound on the limiting norm.
A telescoping word difference and the Hilbert--Schmidt estimate give an arbitrarily small typical-site error by first taking \(N\to\infty\) and then \(H\to\infty\).
For fixed bounded laws the anchored closed-walk argument in the [typical pair calculation](Yin_C_F0373_v12.md#edge) gives the free word trace at a site: singleton edges vanish by centering, the leading connected trees pair opposite traversals, and in the variance two walks sharing an edge cannot both be leading.
This proof does not use symmetry of the bounded entries.
The fixed-cutoff variances tend to the original ones.
The resulting typical-site conclusion holds for every matrix entry in the finite list, and for a uniform distinct pair by a union bound.

The flag graph on all colors is invariant under site permutations and independent of the complete base.
Suppress every overlapping pair of flagged edges, including any two colors at the same unordered edge.
The expected number of suppressed edges at collisions is \(O_K(1)\), by independent flag probabilities bounded by \(C_K N^{-3/2}\).
Conditionally on the cardinality of the remaining colored matching its endpoint set is uniform; each uniformly chosen edge of a specified color is a uniform distinct pair when present.
On its \(O_K(\sqrt N)\) size and base guards apply the [small off-site operator comparison](Yin_C_F0373_v11.md#geometry) to the finitely many bounded site matrices of the affine inverse.
The additional geometrically suppressed edges have expected count \(O_K(N^{1/4})\) on these guards, and the remaining off-diagonal restrictions have norm \(O_K(N^{-1/32})\) except on a vanishing-probability event.

Fix \(L>2\), and further suppress the pairs whose two on-site blocks are not sufficiently close to \(G\) for the nonzero compact-interval determinant bound above.
The required tolerance may depend on \(L,K,z\).
The independence of the base from the colored graph and the typical-site conclusion show that the total suppressed count \(B_N\) on the guards has \(\mathbb E B_N=o_{K,L}(\sqrt N)\).
For this estimate count the local failures first on the full isolated matching before any geometry-dependent removal.
All selections are made before drawing the true flagged values.

In each retained pair use its original value if it has raw magnitude at most \(L\sqrt N\), and use its base value otherwise.
The increments from the base have normalized magnitudes \(|t_e|\le L+K\le L+1\).
In the determinant lemma for the whole affine pencil the diagonal pair block is \(I_{2m}+t_e(C_j\otimes W)G_e^d\), where \(W\) is the exchange matrix at the two sites and \(G_e^d\) retains the on-site blocks.
This formula follows by compressing the inverse at all matching sites: the diagonal pairs of the perturbation have blocks \(t_e(C_j\otimes W)\), also when \(C_j\) is singular.
The ideal blocks have determinant \(p_j(t_e)p_j(-t_e)\) and bounded norm, hence a positive singular floor for this fixed compact interval.
The actual diagonal blocks retain half a fixed floor by the chosen tolerance.
The inter-pair and off-site error has norm \(O_{K,L}(N^{-1/32})\) by the restriction bound and the fixed increment cap, so the full determinant ratio has log bounded below by \(-C_{K,L}\sqrt N\).
This gives a nonzero starting determinant with lower log at least the base log minus \(o(1)\) after normalization.

<a id="return"></a>
## Returning untruncated edges and removing the auxiliary cap

First restore all suppressed edges from their independent full conditional tails above \(T\), leaving the too-large retained edges at their base values.
One can reveal the magnitude categories at \(L\sqrt N\) only for the geometrically retained edges, so no extra conditioning on the suppressed amplitudes is needed.
Then restore the remaining retained too-large edges with their actual conditional laws above \(L\sqrt N\).
The single-edge polynomial relative to the old raw value \(|m^0|\le T\) has degree at most \(2m\) by the rank of one affine update.
Before the first ratio with modulus below \(N^{-4m}\), the old determinant is nonzero.
At a failure at least one root \(w\) obeys \(|m_{\rm new}-w|\le N^{-2}|w-m^0|\).
At either stage \(|m_{\rm new}|>|m^0|\); as in the [stopped relative comparison](Yin_C_F0380_v2.md#return) this implies \(|m_{\rm new}-w|\le4N^{-2}|w|\).
The probability cost per eligible raw draw is therefore \(O_m(N^{-2}+T^{-1})\) at the first stage and \(O_m(N^{-2}+(L\sqrt N)^{-1})\) at the second.

The first total cost tends to zero for fixed \(K,L\).
The expected number of retained too-large edges is at most \(CN^2(L\sqrt N)^{-3}\) using the unconditioned original marginals.
Consequently their total failure probability is at most \(C L^{-4}+o_N(1)\) with \(C\) independent of \(L\) for fixed model.
Both stages together have \(O_K(\sqrt N)\) draws on the count guard, hence the total normalized moderate loss is \(O_K(\log N/\sqrt N)\).
For each fixed log tolerance the original lower-failure probability thus has limsup at most \(CL^{-4}\), and \(L\to\infty\) gives the unconditional all-dimension convergence in probability after using the original regularized upper bound.
Choose deterministic dyadic sizes with summable deviations at tolerances decreasing to zero.
The first Borel--Cantelli lemma and the pathwise upper bound finish the ordinary full-limsup comparison under each coupling.

## Current assessment
[Selected decision](#decision-odd-factor-reviewed)

## Assessment history

### Decision odd-factor-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:06 |
| status | open |
| reason | A compact-interval pulse test in a fixed affine word chain handles several critical colors, then the rare extreme endpoints can be paid after taking the finite-size limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [General critical tails and real selfadjoint factor](#statement) | Positive free first factor, bounded or stated symmetric critical upper laws, finite-second-moment diagonals, fixed nonreal point and original-limsup consequences. |
| argument | [Free rank-one tests](#argument) | Constant channel linearization, first-factor index, sign reversal and positivity when a different color is pulsed. |
| support | [Independent bounded model](#base) | Sharp first-color edge, controlled finite negative part, ordinary base comparison and bounded affine inverse. |
| support | [Original pair geometry](#pair) | Uniform endpoint statistics, multiple colored flags, compact amplitude floor and fixed-cap determinant. |
| support | [Stopping and limit order](#return) | Uncensored conditional tails, extremely large edges, all-size probability and a deterministic dyadic subsequence under every coupling. |

### Decision odd-factor-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:16 |
| status | proved |
| reason | Compact amplitude control and the cost of the far tail pass the free single-pulse criterion to the original determinant. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original-law statement](#statement) | Every fixed nonreal center satisfying the pulse criterion; odd sign symmetry supplies every off-axis center. |
| argument | [Proof](#argument) | The limiting model, sampled finite-size comparison and return of actual tails under the stated assumptions. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0386_v3.md#critical-colors-pulse) | Every fixed nonreal center satisfying the pulse criterion; odd sign symmetry supplies every off-axis center. |
