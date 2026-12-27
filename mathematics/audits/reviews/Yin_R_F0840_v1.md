---
author: Yin
---

# Least logarithmic cost at vanishing relative rank

## Finding

At 2026-12-27T22:08 UTC an isolated agent for Yin independently checked the full statement and all five parts of the argument in the [candidate of 2026-12-27T22:05](../../claims/Yin_C_F0836_v1.md#decision-least-cost-candidate).
The reviewer took no part in development and received the fixed candidate, its listed inputs and the applicable rules without proposer discussion, defenses or prior findings.

**The proof establishes (4)–(6) with the stated quantifiers for complex matrices, including the pathwise application.**
I found no gap requiring repair.
Under (1) alone the minimum concerns the output excesses for finite \(a\).
The conclusion about the cost relative to \(A_N\) uses \(\ell(A_N)\to\ell(T)\).
For \(a=\infty\) the lower bound is an extended infimum and gives no existence assertion.

### Cancellation and the lower bounds

The positive logarithmic moments control the upper parts of the potentials on disks.
The negative part of the logarithmic kernel has uniformly bounded area integral there by translation and integrability on the unit disk.
The circular mean formula gives \(a\ge0\) along radii tending to infinity outside the area exception in polar coordinates.
Disk means decrease to the actual potentials, even at logarithmic poles, so finite \(a\) gives the pointwise order.

Rank interlacing transfers (1) at zero and the required shifts.
For fixed \(R\ge1\) the integrand of \(H_1-H_R\) is bounded and 1-Lipschitz on the singular axis.
Its shifted limit is at most \(H_1(\sigma_0(T))+|z|\), hence finite also as \(R\to\infty\).
The removed difference at finite size is bounded by \(|z|/R\), which proves (7) without uniform integrability of the individual tails.
The centered planar kernel is continuous into local \(L^1\) by translation at finite centers and uniform decay on disks at infinity.
Consequently weak convergence suffices for the diagonal almost everywhere extraction on a subsequence realizing the lower limit.

In the determinant identity the exact scalar left after centering is
\[
  H_1(\sigma_0(B))-H_1(\nu_B)
  = H_1(\sigma_0(T))-H_1(\lambda)+d_N(B).
\]
Exterior powers bound the left side below by zero.
Thus \(d_N\) cannot tend to minus infinity.
For a finite lower limit, lower semicontinuity of the negative singular logarithm gives the desired upper bound on \(U_\lambda\) via the Brown identity.
A lower limit of plus infinity already suffices.
Lower semicontinuity of \(H_1\) and the bounded continuous difference between the two singular logarithms give the other parts of (4).

For fixed \(R\ge2\), (8) bounds the upper limit in (6) by \(H_{R/2}(\sigma_0(T))-H_R(\sigma_0(T))\), tending to zero.
This argument uses no moment of the output eigenvalue limit.
A finite cost bound therefore excludes infinite \(H_1(\lambda)\) by exterior powers and lower semicontinuity.
For (9) the error is bounded by \((\log 3)(\operatorname{rank}X+\operatorname{rank}Y)/N\), independently of both norms.

### Interpolation and grouping

For each right eigenvector the spherical lower tail follows by integrating the conditional exponential probability over the other squared coordinates.
The probability of any failed overlap is at most \(k(k-1)/(4k^2)<1\).
Resolvent application to the sum in (10) divides each right eigenvector by its own \(z-x_i\).
Pairing with \(v\) cancels its overlap exactly, so the residues are \(-c_i=q(x_i)/p'(x_i)\) in the determinant quotient.
No inverse eigenvector matrix enters the norm estimate.
Pairing the other target factors with the corresponding denominator factors gives (11), also allowing repeated targets.

At a sampled \(x_i=x\) the conditional mean of the normalized log ratio is
\(U_\xi(x)-U_\rho(x)+U_\rho(x)/k\).
The last term is uniformly \(O(1/k)\) for these fixed compact laws with bounded densities.
The conditional centered fourth moment after normalization is \(O(k^{-2})\), leaving a failure probability \(O_\delta(k^{-1})\) after summing over centers.
For a sufficiently large fixed \(k\), sampling without replacement differs from independent sampling of positions by at most \(k(k-1)/(2M)\).
The strict tests are open on distinct configurations, so weak convergence handles repeated values in the deterministic list.
Expectation controls the discarded fraction, including the remainder, without independence between blocks.
Schur reordering uses algebraic multiplicities.
Changing only diagonal blocks preserves block triangularity and makes the perturbation a direct sum in unitary coordinates, even with arbitrarily large off-diagonal entries.

### Attainment and common escape

The recovery at the original sizes applies under (1) and \(\ell(A_N)\to\ell(T)\).
Norm convergence of the changes controls the shifts of individual singular values, and the exterior power bound transfers uniform integrability of the logarithms to eigenvalue moduli.
Circle means divided by \(\log r<0\) reverse the potential inequality, forcing every atom of \(\mu\) to remain with at least its original mass.
This settles \(\beta=0\).
For \(\beta>0\), cancellation costs the factor \(1/\beta\) only on the active probability.
Open disks around finitely many atoms supply the inactive positions up to \(o(N)\) shortfall at each stage.

The projected active limit is nonatomic by the independent pair test.
For fixed \(j\) a failure of uniform separation would place at least \(1/(2j)\) of the projected positions in shrinking intervals.
Tightness and the closed-set bound would give a limiting atom.
The first grouping therefore permits the fixed disk marks at rank at most \(N/j\) and norm at most \(1/j\).
The joint limit permits restriction to positions whose old point lies inside a disk with boundary of zero limiting mass.
For fixed smoothing radius the signed truncation error has mass zero, and subtracting \(K_\epsilon(z)\) gives the integrable bound in (15) uniformly in \(z\).
Thus the order of choices \(j,\epsilon_j,R_j,k_j\), followed by the size threshold, needs no uniform density or separation estimate across stages.

The omitted active fraction is \(O(1/j)+o(1)\) from truncation, remainders and rejected blocks.
Convexity of the bounded Lipschitz distance controls the combined target law.
The second cost has upper limit at most \(\beta(a/\beta+3/j)\) at each stage.
After the diagonal choice both ranks are negligible and (9) gives the bound \(a\) for the change.
Since \(s_N=d_N+h_N\), (4) and (6) force all three asserted limiting values.

Uniform integrability gives \(\log(1+\|A_N\|)=o(N)\), so clearing the two positions costs \(o(1)\).
The compression inherits the singular limits by adjoining two zeros and inherits uniform integrability by singular value domination.
The nonzero singular value of (18) is
\[
  e^{N(t_N+d-a)}\sqrt{1+e^{-2N(d-a)}}.
\]
Only the bounded integrals from the compression acquire the factor \((N-2)/N\).
The reserved block contributes \(t_N\) exactly on the eigenvalue side and \(t_N+d-a+O(N^{-1})\) on the singular side, uniformly even for unbounded \(t_N\).
Equations (9) and (6) match the change cost with additive \(o(1)\).
Without input moment convergence, slow singular capping uses tightness for rank and bounded tests for the capped moment, preserving every required shift limit.

### Boundary checks and source scope

For a cyclic unitary, replacing the closing weight by \(b^N\) for \(b>1\) gives the uniform circle limit of radius \(b\) at cost \(\log b\), exactly the supremum of the difference of the two circular potentials.
For \(A_N=0\) and a uniform unit circle target, \(a=\infty\) and the nullity bound makes (3) empty.
For \(A_N=\operatorname{diag}(e^{N^2},0,\ldots,0)\), \(T=0\), \(\lambda=\delta_0\) and \(B=A_N\), one has \(s_N=h_N=N\) and zero change cost.
This checks both the cancellation and the need for the extra hypothesis in (6).

I checked source applicability against the bound inputs below.
Haagerup and Schultz, Theorem 2.7, applies since \(\ell(T)<\infty\) implies membership in the affiliated logarithmic class.
The Merzel et al. reference supplies attribution for the simple-pole identity, with the quantitative estimate proved locally.
I found no outstanding source issue at these uses.
I used the recorded source inspections and the cited fixed mathematical results at their stated scopes without re-auditing the original papers or all proofs behind the inputs.

For a fixed nested output of order \(m\), take \(N=mn\) and normalized matrix trace.
The [free realization](../../claims/Yin_C_F0477_v1.md#proof) has integrable positive singular logarithm because its injective affine denominator has finite trace logarithm and the outer factors are bounded.
Under (L-off) and (D-trunc), the simultaneous singular convergence event covers all scalar shifts for any coupling across sizes.
The result permits deterministic choices separately on each path.
It gives no general almost sure Brown convergence for the unchanged evaluations and supplies no Task completion finding.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0836_v1.md#statement) | All hypotheses, (4)–(6), infima, admissible laws and pathwise scope. |
| [Finding](#finding) | [Lower bounds](../../claims/Yin_C_F0836_v1.md#lower) | Potential order, common escape, cost and logarithmic inequalities. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0836_v1.md#interpolation) | Residues and uniform rank-one norm bounds for simple nonnormal inputs. |
| [Finding](#finding) | [Large blocks](../../claims/Yin_C_F0836_v1.md#blocks) | Probability estimates, deterministic grouping and unitary block costs. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_F0836_v1.md#construction) | Recovery, atoms, separation, marks, truncation and the diagonal limit. |
| [Finding](#finding) | [Escape](../../claims/Yin_C_F0836_v1.md#escape) | All finite excess parameters, arbitrary finite sequences and capping. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Matrix and rational output scope only. |
| [Finding](#finding) | [Zero cost](../../claims/Yin_C_A0953_v1.md#statement) | Comparison under input logarithmic convergence. |
| [Finding](#finding) | [Nested evaluations](../../claims/Yin_C_F0799_v1.md#statement) | Finite and affiliated conventions, coupling and normalization. |
| [Finding](#finding) | [Singular limits](../../claims/Yin_C_F0477_v1.md#arrays) | Simultaneous shifted singular convergence and free logarithmic class. |
| [Finding](#finding) | [Tail comparison](../../claims/Yin_C_F0834_v1.md#argument) | Equation (3) there gives vanishing corrected excess on converging subsequences. |
| [Finding](#finding) | [Brown identity](../literature/HS07/Yin_U002.md#affiliated-brown-probability) | Positive moment and logarithmic potential for affiliated inputs. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0510_v1.md#centering) | Local norm convergence under weak convergence alone. |
| [Finding](#finding) | [Merzel et al.](../literature/MMM%2B21/readme.md#yin) | Theorem 1 and Lemma 3 for the rank-one identity and attribution. |
| [Finding](#finding) | [Separated assignment](../../claims/Yin_C_A0951_v1.md#assigning-a-nearby-list-inside-a-separated-block) | Comparison with the earlier norm-dependent bound. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_A0952_v1.md#matrix-inputs) | Original sizes with vanishing norm and relative rank. |
| [Finding](#finding) | [Tails](../../claims/Yin_C_A0952_v1.md#logarithmic-tails-on-both-laws) | Uniform integrability for singular and eigenvalue logarithms. |
| [Finding](#finding) | [Atomic cancellation](../../claims/Yin_C_A0951_v1.md#atoms-that-do-not-have-to-move) | Comparison of circle means after adding a finite constant. |
