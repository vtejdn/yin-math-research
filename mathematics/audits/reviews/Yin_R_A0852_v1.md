---
author: Yin
---

# Random walk tails and centers for finitely additive averages

## Finding

At 2026-12-20T07:38 UTC I independently checked the full statement and argument of [C895 v1 registered at 2026-12-20T07:34 UTC](../../claims/Yin_C_A0895_v1.md#decision-initial).
I was the separate review agent for Yin and had no role in developing the proof.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and human requirements, with [A0009](../../tasks/Yin_T_A0009_v1.md#completion-criteria) for scope.
I received no proposer discussion, defense or earlier finding on C895.
I formed my findings from the proof and its inputs before consulting [R828](Yin_R_A0828_v1.md#finding) and [R851](Yin_R_A0851_v1.md#finding) on the unchanged parts of C872 and C894.

I find the proof valid for the stated countable groups and all generating laws, with the additional one-sided test under symmetry.
The extension of the center theorem holds for an arbitrary mean satisfying (3).
This review concerns C895 alone and makes no completion judgment on A0009.

### Estimates under a mean

In [C766](../../claims/Yin_C_A0766_v1.md#families-of-affiliated-matrices) the cut at \(s\) leaves a bounded part of norm at most \(s\) and an error of rank \(N_x(s)\).
The product error is \((x-x_0)y+x_0(y-y_0)\) for bounded parts \(x_0,y_0\), so the discarded ranks add as upper bounds for both products and sums.
The [dimension comparison](../../claims/Yin_C_A0698_v1.md#cost-of-a-single-approximation-in-rank) on bounded spectral intervals and normality give the strict tails used here.
At threshold \(a>0\), one can cut the tight factor at \(L\) and the vanishing factor at \(a/L\), in either order.
The mean of the first error is uniformly small for large \(L\), and the second tends to zero at this fixed \(L\).

For a bounded family \(Y_i\), pairing its mean \(Y\) with a contraction attaining its trace norm gives \(\|Y\|_1\le m_i\|Y_i\|_1\).
Expanding \(m_i\|Y_i-Y\|_2^2\) gives the squared norm inequality in C895 by the predual pairing of [C872](../../claims/Yin_C_A0872_v1.md#statement).
If \(Z_n\to Z\) in measure among positive units, their inverse square roots converge in measure and are bounded in measure.
Subtracting the two outside factors successively in \(Z_n^{-1/2}A_iZ_n^{-1/2}\) thus gives convergence in averaged tails uniformly over the stated means.
The resolvent identity adds only contraction factors.
The difference of two positive contractions has norm at most one, so the bound \(a^2+m_iN_{Y_i}(a)\) for that difference gives equicontinuity into \(L^2\) by letting \(a\) decrease to zero.

For [C872 on bounded intervals](../../claims/Yin_C_A0872_v1.md#bounded-intervals) both inversions act away from zero at each clipping level.
The increasing iteration has an \(L^2\) limit and the inverse identities give uniform continuity in the input index, sufficient to pass through the mean.
In the [compression estimate](../../claims/Yin_C_A0872_v1.md#tail-control-and-covariance) the equation gives \(\tau(e)/2\) and the retained part costs at most \(\tau(e)/4\).
The remaining cost is at most the mean of the individual discarded ranks, giving (4).
The relative inverse has complementary resolvent, which gives the inverse bound.
Clipping does not enlarge either tail above \(s>1\).
The resolvent error for replacing the input by its clipping factors through the two discarded tails at \(k\), hence its mean tends to zero in trace norm by (3).

### Uniform separation and the center

In [C872's comparison](../../claims/Yin_C_A0872_v1.md#separation-of-approximate-solutions) clipping each candidate costs at most twice its discarded rank in the resolvent, uniformly in the input.
For each fixed comparison the bounded \(D\) gives a norm derivative through the inverse of \(e^{tD}+B^{-1/2}A_iB^{-1/2}\), whose lower bound before inversion is \(e^{-\|D\|}I\).
The derivative is \((DZ_i+Z_iD)/2-Z_iDZ_i\).
The sign inequality in C872 follows from the symmetric weights \(\|pZ_iq\|_2^2=\|qZ_ip\|_2^2\) for spectral projections of \(D\) and monotonicity of the sign function.
The estimate \(\tau(Ef_i)\ge\beta-\tau(I-f_i)\) follows by bounding \(\tau(E(I-f_i))\) by \(\tau(I-f_i)\), without assuming commutation.
On the range of \(f_i\), \(Z_i(I-Z_i)\) is bounded below by \(M/(1+M)^2\).

For \(M=L^5\) and \(L>1\), the two product estimates give, for every \(t\in[0,1]\),
\[
  \tau(I-f_i)\le 4\big(N_{e^D}(L)+N_{e^{-D}}(L)\big)
  +2\big(N_{B^{1/2}}(L)+N_{B^{-1/2}}(L)\big)
  +N_{A_i}(L)+N_{A_i^{-1}}(L).
\]
Indeed each exponential factor is \(e^{\pm tD/2}\), and inversion reverses the signs in both pairs of outside factors.
The two clipped centers and their inverses are tight, so the same holds for \(e^{\pm D}\).
Thus one \(L\) makes the mean of this bound less than \(\beta/2\) throughout the offending subsequence.
Integration for each input followed by the mean gives at least \(\alpha\beta M/(2(1+M)^2)\).
The endpoint residuals each retain their trace norm under their own fixed unitary conjugation, contradicting this positive bound.
No interchange of integration and a finitely additive mean is required.

Consequently \(D\to0\) in measure, and multiplication by the tight outside factors gives convergence of the differences of centers and then of inverses.
Comparison of two arbitrary subsequences gives both Cauchy assertions.
The limits are mutual positive inverses, and equicontinuity gives the equation since \(L^2\) convergence implies trace norm convergence.
Comparison with constant solutions gives uniqueness and stability.
Fixed congruence preserves (3) and conjugates the relative resolvents by a unitary independent of the input.
Restriction of normal functionals gives the same center in the generated subalgebra.

### Visits and invariance

Writing \(g=S^{-1}U_gS\) gives uniform tails for the group and its inverses by the product bounds, proving necessity.
Conversely the Cesàro difference under right convolution consists only of the two endpoint laws divided by \(m_j\).
On bounded functions the series over the letters converges uniformly, so a weak-star cluster mean is right stationary even for countably infinite support.
Polar decomposition identifies \(N_{A_g^{\pm1}}(s^2)\) with \(N_{g^{\pm1}}(s)\), giving (3) for that mean.
For the visit set, the union bound under each countably additive \(q_{m_j}\) costs at most \(\sum_{l\ge1}2^{-l-3}=1/8\).
An eventual visit probability below \(3/4\) would contradict those Cesàro bounds.
The defining cuts of \(B\) give uniform tails in both directions tending to zero along \(s_l\), hence at infinity by monotonicity.

In [C894's tests](../../claims/Yin_C_A0894_v1.md#testing-the-translates-of-a-stationary-mean) right stationarity applied at \(gw\) gives \(ghw\), matching left multiplication of the word by the next letter.
The group is countable, so its polar factors and rational spectral cuts generate a tracial algebra with separable \(L^2\).
Clipping to bounded order intervals gives the countable dense tests.
The weighted vectors have norm at most one, making all conditional averages and the [second moment identities](../../claims/Yin_C_A0894_v1.md#a-walk-with-simultaneous-convergence) valid for countable support.
Among the arbitrarily large times of visit probability at least \(3/4\), choose deterministic \(n_k\) with \(e-e_{n_k}\le 2^{-4k}\).
The expected successive distances are at most \(2^{-2k}\) and the expected squared differences for each letter \(h\) are at most \(2^{-4k}/p(h)\).
Summability gives simultaneous convergence almost surely by countability.
The limsup of the visit events has probability at least \(3/4\) by continuity from above of probability on the tail unions.
Restricting a path in both events to visiting words preserves every convergence.

For each fixed \(h\), the visits and their left translates by \(h\) are tight in both directions.
Thus \(A_{gu}=u^*A_gu\) gives uniform averaged tails for both sequences of translated means.
Testing each scalar tail separately passes the bounds to a cluster mean of the visiting translates.
As in [C894's return argument](../../claims/Yin_C_A0894_v1.md#a-single-equation-at-the-starting-point), bounded densities identify every coordinate limit with the cluster mean along a subnet.
Equicontinuity then gives both limits at its center \(K\), even though \(K\) was chosen after the path.
For \(V=u^{-1}\), \(V^*A_{gu}V=A_g\), so the residual at \(V^*KV\) for the original mean is unitarily conjugate to \(F_u(K)-I/2\).
The candidates and their inverses \(uK^{-1}u^*\) are tight.
Stability gives the same limit \(H\) for both sequences, and \((hv_k)^{-1}=v_k^{-1}h^{-1}\) gives invariance under \(h^{-1}\).
This suffices for the generated group, and \(H^{1/2}gH^{-1/2}\) has adjoint equal to its inverse, hence is a bounded unitary.

### Symmetric laws and source scope

Symmetry makes every convolution power invariant under inversion by reversing the independent letters.
The shared suffix cancels exactly, and independence of \(X,X'\) gives the length \(2k\) law.
The product tail estimate uses only the two length \(n\) marginals, so it holds for every \(n\ge k\).
Taking the lower limit at fixed \(s,k\) gives a bound independent of \(k\).
The identity has zero tail for \(s\ge1\), and one extra letter has vanishing averaged tail by countable additivity.
This gives uniform bounds over all lengths and their inverses, hence (1).
If (2) fails, the decreasing function of \(s\) given by the lower limit has positive infimum.
Any smaller positive \(c\) works for the given law and all thresholds, with the starting length allowed to depend on the threshold.
This is a bound on expectations.

I found no unresolved source dependency at these uses.
I checked the [C869 inversion estimate](../../claims/Yin_C_A0869_v1.md#error-of-the-disk-cut) and used the [FK86 finite trace interface](../literature/FK86/Yin_U001.md#measure-topology-interface) for completeness and the algebra operations.
The [BHL21 sequential restriction](../literature/BHL21/Yin_U001.md#separability-in-the-applications) and [continuous calculus](../literature/BHL21/Yin_U001.md#continuous-functions-in-measure) apply to the sequences of centers, independently of the size of the input family.
I reused R828's checks of [AP18, Section 7.4](../../literature/pdf/AP18.pdf#page=119) for tracial pairings and [Pálfia's bounded case](../literature/Pal16/readme.md#yin) for attribution.
I did not re-audit the original external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0895_v1.md#statement) | All generating laws on countable groups, the Cesàro subsequence criterion, the symmetric lower limit and eventual bound, and the center theorem under (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0895_v1.md#argument) | Whole proof including averaged tails, equicontinuity, clipping, comparison uniform in the path parameter, both limits, simultaneous visits, return by congruence, symmetry and all direct dependencies at use. |
