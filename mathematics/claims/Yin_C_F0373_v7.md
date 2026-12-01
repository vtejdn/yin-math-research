---
author: Yin
---

# Ordinary nonreal determinant upper limits for the critical integer-tail product under independent dimensions

<a id="statement"></a>
## Positive marginal recurrence for the critical raw law

Fix a nonreal \(z\), including the prescribed point \(z=i\).
Use the original [critical integer model](Yin_C_F0373_v1.md#statement) for the [scalar determinant Task](../tasks/Yin_T_F0014_v1.md#contract): the zero-diagonal first color has independent symmetric strict upper entries \(M_{ab}/(\sigma\sqrt N)\), \(\Pr(|M_{ab}|=k)=k^{-4}/\zeta(4)\), \(\sigma=\sqrt{15}/\pi\).
The independent symmetric \(Y,Z\) have independent signs divided by \(\sqrt N\) on and above the diagonals.
Let \(P=(2+X)(XY+YX+ZYZ)\), \(U_N(z)=N^{-1}\log|\det(P-z)|\), and \(u(z)=\tau\log|(2+s_x)(s_xs_y+s_ys_x+s_zs_ys_z)-z|\) at free standard semicirculars.
The logarithms are ordinary, with \(\log0=-\infty\).

There is \(c_z>0\) such that, for every \(\varepsilon>0\),
\[
 \liminf_N\Pr\{U_N(z)>u(z)-\varepsilon\}\ge c_z .
\]
This implies \(\limsup_j U_{2^j}(z)=\limsup_N U_N(z)=u(z)\) almost surely under size-independent sampling or, more generally, under any coupling with trivial size-tail sigma-field.
For every cross-size coupling, including those with nontrivial tail field, the same event has probability at least \(c_z\).
The proof gives another sufficient condition for probability one when, conditional on the joint environment from all sizes, the dyadic flagged arrays are independent and each array has the product law of its original signed tail coordinates.
These conclusions do not estimate the marginal lower failures by \(o(1)\), which remains the missing assertion for almost-sure limsup under unrestricted coupling.

<a id="argument"></a>

<a id="critical-recurrence"></a>
## The original critical law under independent size completions

For the pure \(k^{-4}\) mass, the original one-size marginals already yield the exact dimension-limsup for every fixed nonreal \(z\) when the dimensions are sampled independently.
Indeed even under an arbitrary coupling the event
\[
        \limsup_j U_{2^j}(z)=\limsup_N U_N(z)=u(z)
\]
has probability at least a constant \(c_z>0\).
In particular any coupling with trivial size-tail sigma-field gives this event probability one.
This statement alone does not give probability one for unrestricted couplings.

Choose a sufficiently small fixed \(K>0\), depending on the prescribed nonreal point, and start the [restoration path](Yin_C_F0373_v4.md#raw-tail-restore) at \(T=K\sqrt N\) in raw integer units.
The [closed-walk norm comparison](Yin_C_F0373_v5.md#core-norm) for the symmetrically truncated core at \(T_0=\sqrt N/\log^3(N+3)\) uses only entry symmetry, the variance bound and the normalized size cutoff.
It therefore applies to the present \(\Pr(V>T)\asymp T^{-3}\) law.
The probability of three incident edges above \(T_0\) is \(O(N^{-1/2}\log^{27}(N+3))\) by the same count, which is summable on all dyadic dimensions.
Thus, except with vanishing probability and eventually on all dyadic sizes almost surely, the strip up to \(K\sqrt N\) adds a symmetric matrix of norm at most \(2K/\sigma\).
In particular, for \(K\le1\), the truncated first color and both sign inputs have norms bounded by fixed constants independent of \(K\) on guards of these types, and \(\|(A_T)_-\|\le 2K/\sigma+o(1)\).
All limits in probability and dyadic almost-sure bounds for the Hermitian reference \(N^{-1}\log|\det(C_T-z)|\to u(z)\) in the [bounded reference argument](Yin_C_F0373_v5.md#reference) apply at this *fixed* cutoff multiplier.
They use only the bounded norms, \(J_T/N\to0\) and fixed-polynomial weak limits.
The negative-rank fraction \(\operatorname{rank}Q_T/N\to0\) in probability and almost surely along the dyadics, by interlacing with the original first color (rank difference at most \(2J_T\)) and the atomless semicircle at \(-2\).
Choose \(K=K_z>0\) small enough that
\[
 (2/|\operatorname{Im}z|)\|B_T\|\sqrt{\|A_T\|\|(A_T)_-\|}\le1/2
\]
on the guards with probability tending to one and eventually almost surely on the dyadics.
For example first fix common upper norm guards using \(K\le1\), then take \(K\) so small that their constant multiple of \(\sqrt{3K/\sigma}\) is below \(1/2\).
The negative-space compression is within \(1/2\) of minus the identity.
Its normalized log is bounded in absolute value by \((\log 2)\operatorname{rank}Q_T/N\), which tends to zero.
This gives the ordinary starting log limit at this particular fixed \(K_z\), as well as an eventually nonzero determinant almost surely on dyadic sizes.

Given the flags at \(T=K_z\sqrt N\), all nonexceeding entries and \(Y,Z\), a nonzero starting determinant permits successive conditional successes with probability at least \(1-C(N^{-4}+T^{-1})\) at each step, up to the first failure.
Induction now gives the *product* lower bound
\[
 \Pr\{\text{every restoration succeeds}\mid\text{flags and fixed values}\}
       \ge [1-C(N^{-4}+T^{-1})]^{J_T}
\]
on such a starting sample, with the success threshold \(N^{-48}\) for each ratio.
Here \(J_T\) is binomial with mean at most \(C_{K_z}\sqrt N\); a fixed larger bound \(J_T\le C'_{K_z}\sqrt N\) fails with at most \(e^{-c_{K_z}\sqrt N}\) by binomial concentration.
For large \(N\) the displayed conditional probability is consequently at least \(c_z>0\) on these starting guards; its constant can be small and is independent of \(N\) and the desired log tolerance.
On complete success \(U_N(z)\ge U_N^{[T]}(z)-48J_T\log N/N\).
Since the starting log tends to \(u(z)\) in probability, every fixed lower neighborhood \(U_N(z)>u(z)-\varepsilon\) has \(\liminf_N\) probability at least \(c_z\).

For the asserted statement on arbitrary couplings, define \(G_N\) as complete success on a nonzero starting determinant with \(J_T\le C'_{K_z}\sqrt N\).
Its one-size probabilities have limit inferior at least \(c_z\).
For any coupling, the probability of infinitely many of the dyadic \(G_N\) is at least this constant, by the elementary lower bound for the probability of a limsup of events.
On an event of probability one the starting statistics converge along those dimensions and the [original upper bound](Yin_C_F0186_v4.md#statement) holds on all dimensions.
This yields the positive-probability limsup equality.
The equality of the two limsups with \(u(z)\) is a size-tail event, so in particular it has probability one when this tail field is trivial.
Independent dimensions are one instance; alternatively complete-success events from independent dyadic samples satisfy the second Borel--Cantelli lemma directly.
A further sufficient coupling condition concerns the sigma-field generated by the flags, all nonexceeding first-color values and both other colors at every size.
Given this entire sigma-field, require that the flagged dyadic arrays be conditionally independent across dyadic sizes and that the conditional law of each whole array be the product, over its flagged coordinates, of the original signed law of \(M\) conditional on \(|M|>K_z\sqrt N\) at that size.
For almost every such environment the nonzero and count guards hold eventually along the dyadics, and the same conditional product lower bound and Borel--Cantelli give infinitely many successes.
The unrestricted-coupling problem still asks for one-size lower failure probabilities tending to zero along favorable dimensions, which a fixed positive success probability cannot provide.

## Current assessment
[Selected decision](#decision-critical-recurrence-reviewed)

## Assessment history

### Decision conditional-product-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:01 |
| status | open |
| reason | This candidate specifies the full within-size product tail law after conditioning on the all-size environment, together with independence between the dyadic arrays. The one-size and other coupling conclusions retain their original scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original critical law](#statement) | Fixed nonreal shifts, uniform lower neighborhoods, every-coupling positive probability and the stated sufficient conditions for probability one. |
| argument | [Full proof](#argument) | Small fixed physical cutoff, bounded negative compression, uniform conditional product probability and limsup events. |
| support | [Critical restoration and recurrence](#critical-recurrence) | Actual raw-law exposure and binomial flags, positive one-size marginal probabilities and the three coupling regimes. |
| dependency | [Bound on the core spectral edge](Yin_C_F0373_v5.md#core-norm) | Truncated symmetric-entry moment argument and the sparse additive strip at and below a fixed small physical magnitude. |
| dependency | [Bounded reference and free limit](Yin_C_F0373_v5.md#reference) | Fixed-polynomial rank comparison and compact approximation of the positive first factor. |
| dependency | [Relative-root restoration estimate](Yin_C_F0373_v4.md#raw-tail-restore) | Single-edge degree and conditional tail atom bound of the critical integer law. |
| dependency | [Negative-subspace factorization](Yin_C_F0358_v3.md#argument) | Finite reference identity at a fixed nonreal point. |
| dependency | [Original regularized upper bound](Yin_C_F0186_v4.md#statement) | All-size upper limit under every coupling and the first-color semicircle limit. |

### Decision critical-recurrence-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:03 |
| status | proved |
| reason | The critical first-color law gives a uniform positive marginal success probability and the ordinary upper limit under each stated recurrence hypothesis. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original critical integer law](#statement) | Each prescribed nonreal point, full and dyadic upper limits and their exact coupling quantifiers. |
| argument | [Tail recurrence proof](#argument) | Fixed small truncation, successive original-tail recovery, tail triviality and conditional product sampling. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0380_v7.md#critical-product-law-whole-proof) | Includes the joint conditional product-law requirement for each flagged array and the positive lower bound for arbitrary couplings. |
