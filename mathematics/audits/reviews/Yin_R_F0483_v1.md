---
author: Yin
---

# Independent review of stability from matching shifted singular laws

## Finding

At 2026-12-15T23:34 UTC I independently reviewed the full [F0479 v1 candidate](../../claims/Yin_C_F0479_v1.md#decision-stable-candidate) of 2026-12-15T23:32 UTC for Yin.
I was a separate Codex reviewer outside proof development.
I formed my findings from the candidate, necessary mathematical inputs, Task and applicable rules before checking the input decisions and earlier reviews.
I received no development dialogue, strategy notes or proposer defenses.
The argument establishes (2) for either individual sequence, (3) under the matching assumption and the deterministic and mean limits under the additional hypothesis.
The moment assertions for potential differences use the individual positive logarithmic means.
The review covers this intermediate comparison only.

### Tightness and centering

For each allowed coupling intersect the countably many matching events.
The singular lists at two shifts differ coordinatewise by at most the shift distance, by the min-max formula.
Thus the distance in (1) is 2-Lipschitz in the shift and tends to zero uniformly on compact sets by finite nets.
In particular the primed array has the same limiting singular probability at zero, so both arrays separately satisfy F0475.
For the perturbation criterion the convergence in measure concerns singular fractions on each good path.
Cutting at a sufficiently slowly decreasing threshold leaves an error of vanishing norm and a remainder of rank \(o(n)\).
Intersecting with the kernel of the latter bounds the change of each distribution function by its rank fraction.
The shifted lists are tight by the shift bound and convergence at zero.
On a fixed bounded interval the unit Lipschitz tests admit uniform step approximations with bounded total variation, so the rank estimate suffices even with unrestricted exceptional values.

Fix \(r>4\) and then \(b\ge\log(2r)\).
The fixed clip costs at most \(2b\operatorname{rank}(L)/n\) upon discarding \(L\).
On the right singular subspace of \(Y\) below \(\sqrt r\), \(Y-zI\) expands by at least \(|z|-\sqrt r>1\).
This gives the stated lower count without clipping away the lower bound.
The upper bound follows from \(s_j(Y-zI)\le |z|+s_j(Y)\).
Uniform integrability of \(\log(1+s_j(Y))\) gives \(p(\sqrt r)\log r\to0\) and makes the upper excess vanish by first cutting at a fixed large singular value.
For the negative part the analogous subspace below \(r-1\) expands by more than one.
The complementary fraction is at most \(p_n(r-1)\), and interlacing with \(X_n-zI\) supplies a second limiting bound \(2e^{-t}\) at every fixed \(t\ge0\).
The integrand is bounded by one on the finite product of the annulus with \([0,b]\).
Reverse Fatou therefore bounds its averaged integral in the size limit by \(\int_0^\infty\min(p(r-1),2e^{-t})\,dt\), which tends to zero by domination.
This bound is independent of \(b\) after the size limit, allowing F0475 to remove the clip at fixed \(r\) before sending \(r\) to infinity.

The circle mean of each log distance is \(\log\max(r,|y|)\), also when \(|y|=r\) by integrability of the angular singularity.
The means on the annuli with inner radii \(r\) and \(r/2\) respectively bound \(H_n(r)\) from below and above after subtraction of \(\log|z|\).
Thus (4) gives (5) with the same scalar at both radii.
Subtracting the estimates at \(r\) and \(2r\) bounds the tail mass, and finitely many initial measures do not affect tightness.
One large fixed cutoff bounds \(e(\mu_n)-c_n^0\) eventually.
At any larger fixed cutoff the truncated mean converges along a weakly convergent subsequence, with limiting error controlled by (5).
Monotone convergence then gives finiteness of \(e(\mu)\) and the scalar limit.
Continuity of the centered kernel gives (2) with simultaneous finite exponents by integer disks and exponents, restriction and Hölder.

### Regularity without a prescribed operator

Subtracting the upper excess from the regularized logarithm leaves the doubly clipped logarithm plus \(\tfrac12\log(1+\min(s,\eta)^2/\max(s,\eta)^2)\).
This term is at most \(\eta^2/(s^2+\eta^2)\), including at zero, and the upper excess is \(\eta\)-Lipschitz.
Thus (6) holds and the error from using the excess at zero on \(D_R\) is at most \(\eta R\).
The first estimate of F0476 bounds \(\alpha_n\) and \(|q_n|\) by \(1+o(1)\) locally at each fixed height.
For each disk \(D_j\) one can therefore fix a sufficiently small height before selecting a sufficiently late index on the given subsequence.
This order works simultaneously for the norm approximation, both finite height estimates and any requested comparison at that height.

Local \(L^1\) convergence and the local gradient bounds give uniform convergence on compact sets by the fixed disk argument in the candidate.
The continuous limit is globally 1-Lipschitz by segment integration.
Disk averages of the logarithmic kernel decrease to its pointwise value as the radius shrinks, with an integrable upper bound from \(e(\mu)<\infty\).
Consequently the continuous limit equals the actual potential everywhere.
The right increment of its circular mean is at least \(\mu(\overline D(z,r))\log(1+h/r)\) and at most \(h\), giving the closed disk bound.
For \(\beta>0\) the second estimate gives the gradient modulus \(|z-z'|/(1-|\rho|)+1/(j\beta)\).
Dense point extraction and finite nets give a continuous subsequential gradient limit, identified by integration on segments.
The sign \(\nabla L=-q_n\) gives the 1-Lipschitz field \(\beta\nabla U_\mu+\rho\bar z\).
The real trace of \(z\mapsto\rho\bar z\) is zero and the diagonal difference quotients of the field are bounded above by one.
Thus \(2\pi\beta\mu=\beta\Delta U_\mu\le2\,d^2z\).
These uses of the disk and gradient arguments need no limiting operator.

### Frozen traces and uniqueness

On compact positive height intervals the scalar height kernel has uniformly bounded supremum and Lipschitz constant.
The logarithmic kernel clipped above at \(K\) has the same property for fixed \(K\), and the discarded part has slope at most \(1/K\).
Thus its contribution to a spatial increment costs at most \(|w-v|/K\) for either array, even if the individual logarithmic means diverge.
Differentiating the normalized regularized log determinant \(F_n\) in direction \(h\) gives \(-\operatorname{Re}(\bar h Q_n)\).
The resolvent identity gives a gradient Lipschitz bound \(\lambda^{-2}\).
Each coordinate difference quotient with step \(u>0\) therefore costs at most \(u/(2\lambda^2)\) per array.
Taking the size limit for increments on a slightly larger compact set and then shrinking \(u\) proves uniform agreement of \(Q_n,Q'_n\).

Conditioning separately on the respective deformation at each size preserves the within-array independence required for F0476.
The two concentration events can be intersected regardless of the coupling.
The conditional means give parameters \(w=z+\rho\bar q\) and \(\lambda=\eta+\alpha\) with \(\lambda\ge\eta\) and \(|q|,\alpha\le1/\eta\).
The local uniform estimates therefore apply even at these random arguments.
At the primed parameters the replacement of the frozen matrix preserves the partial trace up to \(o(1)\) and its squared resolvent trace up to \(o(1)\) by the formula \(a_n/\lambda\).
Both traces now use the same matrix size.
The contraction factor is at most \(1/(1+\eta^2)+o(1)\), strictly below one on the fixed compact height range.
The difference of inverse resolvents has norm \(\sqrt{(\Delta\alpha)^2+|\rho\overline{\Delta q}|^2}\), at most the norm of the conditional trace difference even when \(|\rho|=1\).
This proves convergence of the conditional differences and then of the actual differences by concentration.

Tightness gives simultaneous weakly convergent further subsequences, excluding mass at infinity in the compactification.
Taking the smoothing choices jointly and integrating the gradient difference on segments gives limiting potentials differing by a constant.
Their distributional Laplacians give equal probabilities, so the potentials themselves coincide.
This proves both convergences in (3) by subsequences.
The bounded Lipschitz distance is at most two, and the centered kernel has a deterministic bound in each finite disk norm.
These bounds give all stated positive finite moments by domination after centering by \(e\).
With fixed shifted input limits the same argument compares any two good paths at sizes tending independently to infinity.
The replacement first compares scalar traces at the two sizes, then uses only the first size in the resolvent identity.
Hence every cluster measure is the same for the prescribed laws and \(\rho\), and bounded convergence gives weak convergence of mean measures.

### Sources and limits

I found no missing substantive source for the new deductions.
I checked the earlier independent findings and bindings for [the additive comparison](Yin_R_F0479_v1.md#finding), [the conditional equation and regularity](Yin_R_F0480_v1.md#finding) and [the centered kernel](Yin_R_F0397_v1.md#power-tests) at the unchanged input scopes used here.
This review checks their applications without repeating the underlying proof chains.
The Task identifies the Lindeberg and potential questions.
The general deformation comparison extends beyond the Task's fixed polynomial setting and supplies no Task completion finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0479_v1.md#statement) | All hypotheses, individual conclusions, matching, deterministic limits, means and moment quantifiers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0479_v1.md#proof) | Entire argument beginning with the dense shifts, perturbation test, annuli, tightness and scalar convergence. |
| [Finding](#finding) | [Smoothing](../../claims/Yin_C_F0479_v1.md#smooth) | Clip identity, order of limits, actual potential, disk mass, gradient and density. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_F0479_v1.md#compare) | Scalar increments, frozen replacement, conditioning, contraction, unequal sizes, uniqueness, means and moments. |
| [Finding](#finding) | [Additive model](../../claims/Yin_C_F0475_v1.md#statement) | Fixed normalized noise, independent deformations, finite limiting positive log moment and common disk centering. |
| [Finding](#finding) | [Regularity bounds](../../claims/Yin_C_F0476_v1.md#limit) | Exact constants and gradient sign used as the target bounds. |
| [Finding](#finding) | [F0012 v4](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Input and coupling questions only. |
| [Finding](#finding) | [Finite estimates](../../claims/Yin_C_F0476_v1.md#statement) | Fixed heights, uniform compact bounds and closed singular intervals. |
| [Finding](#finding) | [Splitting](../../claims/Yin_C_F0475_v1.md#proof) | Vanishing exceptional rank and uniform integrability of bulk singular logarithms after noise. |
| [Finding](#finding) | [Centered kernel](../../claims/Yin_C_F0393_v1.md#kernel) | Deterministic disk norm bound and continuity under weak convergence. |
| [Finding](#finding) | [Disk argument](../../claims/Yin_C_F0476_v1.md#heights) | Circular means, shrinking averages and mass of closed disks. |
| [Finding](#finding) | [Gradient argument](../../claims/Yin_C_F0476_v1.md#density) | Gradient compactness, sign, distributional divergence and density constant. |
| [Finding](#finding) | [Conditional equation](../../claims/Yin_C_F0476_v1.md#proof) | Separate conditioning, concentration and shifted trace formula (3). |
| [Finding](#finding) | [Contraction](../../claims/Yin_C_F0476_v1.md#contraction) | Replacement of the factor in (4) and comparison on the common frozen matrix. |
| [Finding](#finding) | [Triangular model](../../tasks/Yin_T_F0013_v2.md#input-model) | Fixed finite colors, normalized strict upper entries and averaged Lindeberg condition. |
