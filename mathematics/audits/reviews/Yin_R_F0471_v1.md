---
author: Yin
---

# Independent review of the sharp power thresholds at infinity for an affine input

## Finding

At 2026-12-15T22:39 UTC I checked the [F0467 v1 candidate of 2026-12-15T22:36 UTC](../../claims/Yin_C_F0467_v1.md#decision-power-candidate) for Yin in an isolated Codex context outside proof development.
I formed my initial findings from the candidate, the relevant Task and model, applicable rules and mathematical inputs before consulting earlier reviews of the inputs.
I received no development dialogue, strategy notes or proposer defenses.

The argument establishes all four rows, the log-power conclusions and the unadjusted planar potential limits.
For each fixed \(S,X\) the positive assertions hold under every admissible coupling.
For each excluded exponent and mode the proof supplies an admissible law and coupling for that same expression.
The examples can depend on the exponent and mode.
This is an intermediate result for F0012.

### Reduction and endpoint moments

Delete inactive colors.
The bounded average raw diagonal second moment implies (D-trunc) with bound \(O(1/n)\) even without centering.
Fixed laws satisfy (L-off) by integrability of the squared raw modulus.
Dividing the linear part by \((\sum_j|c_j|^2)^{1/2}>0\) permits the affine weak limit of F0455 in both cases.
The degree-one hypotheses of F0393 then hold.

For a unit right eigenvector \(v\) the eigenvalue \(v^*X_nv\) lies in \(E\) because each \(v^*W_jv\) is real.
This closed set also carries the compactly supported weak limit.
Finite characteristic poles outside \(E\) have positive distance from it, so their scalar tests are bounded and continuous on \(E\).
Their errors vanish almost surely and in every positive finite moment.
The characteristic coefficients extend across the other denominator zeros in \(E\), and the assigned Drazin kernel there is \(\delta_0\).
Consequently the root bound on the compact input support gives compact output Brown support, even when an entry has a pole.

The only remaining scalar power statistic in F0463 is \(I_n(a)=\int |t|^a\,d\nu_n(t)\) with \(a=\gamma\).
F0393 gives the common pathwise event through one for fixed laws and strictly below one for arrays.
The scalar truncation argument of F0463 then works for every test on the same event.
Mean absolute convergence through two gives convergence in probability and, by concavity, convergence in absolute mean of each order \(0<r\le1\).
For \(r>1\) and \(r\gamma\le2\), writing \(I(\gamma)\) for the limiting integral gives
\[
  |I_n(\gamma)-I(\gamma)|^r\le 2^{r-1}\big(I_n(r\gamma)+I(\gamma)^r\big).
\]
The right side converges in \(L^1\), hence supplies uniform integrability also at equality.
Convergence in probability therefore gives the claimed moment limit.
The same modes transfer to the output by F0463.
At order one the radial estimate ensures integrability against the mean measures, and the mean test error is bounded by the expected absolute error.

For any fixed finite positive moment order, a sufficiently small positive \(\beta\) covers every finite log power and the pathwise assertion in both models.
In particular the infinity correction uses the first log power, and every finite pole correction already vanishes.
The potential criterion therefore gives the unadjusted limits for every \(1\le q<\infty\) almost surely and every positive finite moment of each disk norm error.
No pointwise logarithmic limit is required.

### A single large entry

Conditioning within size leaves the chosen raw diagonal vector with a density.
The coefficient of its full product in \(\det(X_n-aI)\) is \((c/\sqrt n)^n\ne0\).
The polynomial zero set is null by successive one-variable integration.
Taking finite unions over roots and a countable union over sizes proves simultaneous exactness in all examples.

For either sign the isolated edge is normal with simple eigenvalues \(cA,-cA\) away from zero.
The circle about \(cA\) stays at least \(|c|A/2\) from the entire unperturbed spectrum.
The product of the resolvent norm and the perturbation norm is less than \(1/2\), so the count inside remains one throughout the homotopy, even for a nonnormal sum.
A coefficient attaining \(\kappa\) has a nonzero leading term at infinity, uniformly in direction.
The elementary symmetric function bound gives \(\rho(S(t))\ge c_1 |t|^\kappa\) for all large \(|t|\).
One output eigenvalue of weight \(1/(mn)\) thus gives (1) with a constant independent of the law and size.

For a fixed \(n\ge2\), bounding every other raw entry costs positive probability independently of the specified edge.
Eventually (1) exceeds twice the finite target, so the \(r\)-th power of the absolute error dominates a positive size-dependent multiple of the raw modulus to power \(\gamma r\).
The proposed density has finite variance and infinite such moment whenever \(2<\theta<\gamma r\).
Taking \(r=1\) also gives an infinite radial integral of the mean measure for \(\gamma>2\).

### Fixed distributions and the triangular endpoint

The target is determined by the free tuple, so the choice of \(C\) precedes the choice of masses.
The variance contribution at level \(j\) is \(C^2N_j^{1+2/\gamma-d}\), with strictly negative exponent in each proposed range.
The stated spacing and large initial size make both sums small and leave a bounded symmetric background of positive magnitude.
On the block, \(Mp_j\asymp N_j^{2-d}\) and the mass of all levels at least \(j\) is at most \(2p_j\).
Thus the factor excluding the other large edges is bounded below uniformly, including for \(d=2\).

Conditioning on \(E_{n,j}\) and the exceptional location restricts each remaining strict upper entry of that color separately to smaller magnitudes, preserving independence and symmetry.
A nonzero closed-walk expectation has at most \(u\) distinct unordered edges and at most \(u+1\) vertices by connectedness.
The trace bound follows with \(n^{-u}\) from normalization.
Since \(\|V\|^{2u}\le\operatorname{Tr}V^{2u}\), the finite sum over colors gives the displayed failure bound uniformly over the block and location.
The bounded scalar and diagonal terms are negligible compared with \(N_j^{1/\gamma}\).
The choice \(2u>\gamma\) permits each \(N_j\) to be enlarged after fixing the preceding magnitudes, with no dependence on future levels.

On success \(A^\gamma/n\ge(C/\sqrt2)^\gamma/2\).
For \(d=2\) the probabilities of an absolute error of at least one stay bounded below along the blocks.
This precludes convergence in probability and in every positive absolute mean, including \(0<r<1\) with \(\gamma r\le2\).
For \(d=3\) each disjoint block contributes at least a fixed positive sum of probabilities.
Independent sizes then give infinitely many errors almost surely.
These fixed laws also satisfy the triangular hypotheses.

At \(\gamma=1\) the triangular background is real and bounded eventually, with the exceptional part contributing \(C^2/\log n\) to the raw second moment.
The background restores unit variance and eventually falls below each fixed normalized cutoff.
Exactly one exceptional edge has probability \(Mp_n(1-p_n)^{M-1}\asymp 1/(n\log n)\).
The remainder has norm \(O(\sqrt n)\) by its entry bounds, while \(A=Cn\).
Equation (1) and independent sizes give infinitely many unit errors for large enough \(C\).

### Sources and scope

After the initial inspection I checked the prior findings on [power tests](Yin_R_F0397_v1.md#power-tests), [affine weak convergence](Yin_R_F0459_v1.md#finding) and [substitution and pole tests](Yin_R_F0467_v1.md#finding) at the unchanged interfaces used here.
F0466 supplies definitions only.
The argument needs none of its counterexamples or conclusions about finite poles.
The upper root estimate has its attribution and elementary proof in F0463.
I found no unresolved mathematical or source issue in the new deductions.
I did not repeat the full earlier proof chains or original literature audits, or review completion of F0012.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0467_v1.md#statement) | Both models, fixed expressions, four sharp ranges, log powers, planar potentials and exact examples. |
| [Finding](#finding) | [Upper guarantees](../../claims/Yin_C_F0467_v1.md#proof) | Reduction to one exponent, compact support, all modes and endpoints. |
| [Finding](#finding) | [Exceptional entry](../../claims/Yin_C_F0467_v1.md#large) | Simultaneous exactness, perturbation argument, radial bound and infinite moments. |
| [Finding](#finding) | [Fixed distributions](../../claims/Yin_C_F0467_v1.md#blocks) | Variance, spacing, conditioning, trace estimate and both failure regimes. |
| [Finding](#finding) | [Triangular endpoint](../../claims/Yin_C_F0467_v1.md#endpoint) | Marginal hypotheses, probabilities and independent-size failure at one. |
| [Finding](#finding) | [Affine rational class](../../claims/Yin_C_F0466_v1.md#statement) | Definitions of the affine set, reachable poles and evaluation convention. |
| [Finding](#finding) | [Fixed laws](../../claims/Yin_C_F0186_v47.md#statement) | Fixed input distributions, independence and normalization. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, moments, (L-off), (D-trunc) and cross-size freedom. |
| [Finding](#finding) | [Axis C](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Test, mean measure and disk norm questions in this subclass. |
| [Finding](#finding) | [Affine weak limit](../../claims/Yin_C_F0455_v1.md#statement) | Shift, nonzero dilation and weak limit for arbitrary couplings. |
| [Finding](#finding) | [Power bounds](../../claims/Yin_C_F0393_v1.md#statement) | Degree-one pathwise and mean absolute ranges. |
| [Finding](#finding) | [Growth criteria](../../claims/Yin_C_F0463_v1.md#growth) | Power and log-power transfer, simultaneous tests and moment orders. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_F0463_v1.md#statement) | Finite and free kernel identities with zero shift and normalized weights. |
| [Finding](#finding) | [Potential criterion](../../claims/Yin_C_F0463_v1.md#offset) | Vanishing pole corrections and all disk modes. |
| [Finding](#finding) | [Root bounds](../../claims/Yin_C_F0463_v1.md#tests) | Uniform growth at infinity, bounded parts and scalar tail transfer. |
| [Finding](#finding) | [Endpoint law](../../claims/Yin_C_F0393_v1.md#sharp) | Signed triangular distribution and its second-moment adjustment. |
