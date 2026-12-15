---
author: Yin
---

# Independent review of the disk average criterion for shifting an inverse pole

<a id="finding"></a>
## Independent finding

At 2026-12-15T23:43 UTC I independently checked the complete [F0481 v1 candidate of 2026-12-15T23:40 UTC](../../claims/Yin_C_F0481_v1.md#decision-average-candidate) for Yin.
I worked in an isolated Codex context and had no part in developing the proof.
I formed my findings from the candidate, its mathematical inputs, the Task and the applicable rules before consulting the reviews of the inputs.
I received no development dialogue, strategy notes or proposer defenses.

The proof establishes (1) as the exact criterion for the universal equivalence with a prescribed sequence of radii.
When (1) fails, the construction gives a counterexample for a particular deterministic sequence.
For the separate question of existence at some speed, the divergent planar integral gives an obstruction on a whole disk of shifts, and the finite integral suffices when the limiting law misses a neighborhood of the pole.
This concerns a single shift of the scalar output and the indicated growth classes in F0012 v4.
It leaves Task completion open.

### Radial tests and selection

The [affiliated input review](Yin_R_F0484_v1.md#finding) covers the atomless Brown law and its reciprocal image for the stated nonscalar output, including unbounded affiliated values.
For each sample with weak convergence and \(h_n\to0\), bounded Lipschitz tests give the same weak limit after any admissible translations.
The only discontinuity of the reciprocal map is a null point of this limit.
Triangularization gives its exact finite image law on avoiding that point.
The test \(1+G(|y|)\) belongs to the class and its integral is the stated distance integral for the reciprocal image.
Conversely every test in the class is globally bounded in modulus by a constant times this radial test, by continuity on compact sets.
Continuous cutoffs at increasing output radii leave errors controlled by the corresponding radial tails since \(G\) increases to infinity.

At each fixed upper truncation \(M\), the truncated distance function extends continuously through the pole with value \(M\).
Clipping the distance at \(h_n\) leaves this truncation unchanged eventually on each such sample.
Bounded convergence gives all finite positive error moments for the truncated means.
Subtracting these means and letting the deterministic target tail decrease to zero gives exactly the excess criterion for finite targets.
Splitting a probability threshold or bounding \((x+y)^r\le 2^{\max(0,r-1)}(x^r+y^r)\) for nonnegative errors covers probability and all \(r>0\).
The event of weak convergence and vanishing radial tails works simultaneously for every test in the almost sure assertion.

For \(u<1\) the integral up to \(u/2\) is at least \(u^2g(u/2)/8\).
Thus (1) gives doubling, also valid for \(u\ge1\) since \(g(u/2)\le g(1/2)\) and \(g(u)\ge1\).
The shifted distance is at most twice the clipped one, so the clipped value is bounded by a constant times the shifted value.
In the reverse direction, at distances exceeding \(2h\) the shifted value is bounded by a constant times the original value.
Both comparisons transfer excesses by rescaling \(M\).

For the remaining fraction \(q_n\) of indices, the average over the shift disk is bounded per index by \(2h^{-2}\int_0^{3h}u g(u)\,du\).
This is \(O(g(2h))\) by (1) when \(3h<1\), and bounded otherwise since the integral up to three is finite.
With the matrix and radius fixed, the strict doubled bound for a nonempty group holds on a set of positive area.
Deleting the finitely many forbidden points still leaves an open set of successes by continuity.
For an empty group only avoidance matters.
Testing the first success in a scaled countable dense list is Borel by measurable root ordering, even for a radius depending on the matrix.
The auxiliary average needs no independence assumption on the random inputs.

The closed neighborhood bound and absence of an atom give \(q_n\to0\) almost surely and in every positive moment.
Writing \(J_{ni}\) for the clipped values gives
\[
  q_n g(2h_n)\le M q_n+n^{-1}\sum_i(J_{ni}-M)^+ .
\]
The selected near contribution therefore vanishes in the required mode.
For powers the singular integral reduces to \(\int_0^1 v^{1-\gamma}\,dv\), divergent already at two.
For log powers the scaled logarithm is \(\log(1/h)+\log(1/v)\), and every fixed power of the second term is integrable against \(v\,dv\).

With only planar integrability, choose a fixed closed disk centered at the pole inside the null neighborhood.
For \(h=1/k\) sufficiently small the selected contribution there is bounded by its empirical mass times a finite constant depending on \(k\), using \(g(1/k)\) beyond distance \(2/k\).
For each fixed \(k\) this bound tends to zero almost surely and in all positive moments.
Choose stage starts with probability at most \(2^{-k}\) of exceeding \(1/k\) anywhere on the remaining tail and with moments through integer order \(k\) at most \(1/k\) there.
Summability and comparison with larger integer moments give all modes, and the shifted test outside the disk stays bounded.
The same choice for errors from the fixed clipped targets, followed by monotone convergence of those targets, gives (2) alone whenever its target is finite.

### Failure at prescribed radii

If the ratio is unbounded it is arbitrarily large near zero, since a divergent integral diverges at every upper endpoint and a finite integral gives a bounded ratio away from zero.
The disk of radius \(2H_k\) contains the translated support of \(f_k\) for every allowed shift.
Continuous cutoffs on compact subannuli give the required integral, and uniform continuity controls the common cell approximation.
Approximating the finite weights by rational probabilities costs at most the supremum of \(f_k\) times the total absolute weight error, uniformly in the shift.

Taking independent fair signs also on the rare edges gives centering and second moment \(e^{-n}e^n/n=1/n\).
Each exceptional pair contributes at most one to the raw second moment tail and their fraction is \(O(\theta_k)\).
The normalized diagonals are uniformly bounded on a fraction at most \(\theta_k\) and zero elsewhere, proving (D-trunc) and every asserted moment limit.
The two positive diagonal signs have probability \(1/4\) independently across sites.
For \(m=\lfloor n\theta_k/L_k\rfloor\) sites per label, the probability of fewer than \(m/8\) successes is bounded by \([e^{s/8}(3/4+e^{-s}/4)]^m\), exponentially small for small fixed \(s>0\).
No conditioning on the vanishing of exceptional edges is needed for the union bound.
On success the sites are isolated, and \(m\ge n\theta_k/(2L_k)\) gives the lower bound \(\theta_k k^4g(H_k)/32=k^3/32\).
Passing from \(f_k\) to \(G\) loses at most one in the empirical mean including Drazin values at zeros.

On the unassigned compression the squared coefficients of the real quadratic form sum to \(4\sum_{i<j}v_i^2v_j^2/n\le2/n\).
The exponential moment is at most \(e^{s^2/n}\), giving the two-sided bound \(2e^{-25n}\) at ten.
The net costs \(9^n\) and the approximation loses at most half the norm.
Thus \(20\sqrt2<30\) bounds the ordinary block norm on the good event.
There the bounded distance test clipped at one differs in mean from (2) by at most \(\theta_k g(H_k)=1/k\), entirely on the assigned block.
On the bad event the error is at most \(1+g(H_k)\).
At each fixed stage the bounds decay exponentially, so the tail sum can be made less than \(2^{-k}\) even after multiplication by \((1+g(H_k))^k\).
This suffices for every fixed positive error moment and for almost sure convergence under each coupling.

### A disk of simultaneous obstructions

The edge law has second moment \(b(100/b)/(100n)=1/n\) and normalized magnitude at most \(\sqrt{120/b}\le1/k\).
In both examples the coefficient vector has squared norm one and the free sum has operator norm at most \(2\sqrt2\), strictly below the pole modulus.
The [affine convergence review](Yin_R_F0459_v1.md#finding), with the [separate first-direction review](Yin_R_F0458_v1.md#finding), supplies weak convergence for each coupling under the verified hypotheses.
The free targets are finite because the pole has positive distance from the free spectrum.

The [tree argument](Yin_R_F0468_v1.md#finding) applies to the colored indicators alone.
With \(2b+1\) vertices each injection costs \(2b\) present edges and at most \(O_b(n)\) absent edges, giving an expected count bounded below by a positive stage constant times \(n\) after dividing by \((2b+1)!\).
The count changes by at most two per indicator.
Comparison with its absent value bounds each conditional variance by \(4b/(100n)\), with total at most \(C_k n\).
Iteration of the centered exponential bound gives failure probability at most \(\exp(-s d_k n+2s^2 C_k n)\) for the deficit \(d_k n\), exponentially small at fixed sufficiently small \(s>0\).

Conditioning on the whole colored support fixes the components and leaves independent continuous squared magnitudes on their edges.
The center row times its transpose equals \((S_1+iS_2)/2\), so each star supplies one root on the chosen branch.
Both sums have continuous densities positive throughout \((80,120)\) by convolution on interior intervals.
The map \(z\mapsto 2z^2\) has area Jacobian \(16|z|^2\) and is injective on a sufficiently small disk about \(a\).
The disk can be fixed independently of \(b\), while the positive density minimum may depend on the stage.

Removing the integrable constant one leaves a divergent planar integral for \(G(1/|z|)\), allowing the stated compactly supported \(F_k\).
For \(|t|\le r_0\) its translated support stays within \(2r_0\) of \(a\).
Given a good support the conditional mean is at least \(d_k n c_k\int F_k\,d^2z>4kn\).
For \(B_k=\sup F_k\) each centered summand has modulus at most \(B_k\).
With at most \(n\) independent summands, the lower deviation \(kn\) costs at most \(\exp(-skn+2s^2 B_k^2n)\) for \(s B_k\le1\).
Choosing \(s>0\) sufficiently small gives exponential decay uniformly over good supports.
The finite net is chosen at fixed stage, and its extension loses at most \(kn\).
After the finite union bound and removal of the conditioning, a sufficiently late stage start makes the sum of failure probabilities at most \(2^{-k}\).
The resulting bound holds for every data-dependent shift on the same good event.
All remaining summands are nonnegative and \(F_k(0)=0\).

For smoothing, compactness at fixed size replaces the finite support used in the tree proof.
Continuity of the multiset of roots gives uniform control of the full empirical mean of \(F_k\) on the compact product with the shift disk, without tracking individual stars after perturbation.
One deterministic positive amplitude loses at most \(k\) from the lower bound \(2k\).
The rescaled independent noise preserves strict upper second moments and identical laws, gives joint density in Hermitian coordinates and bounds raw diagonals by \(1/n\).
At zero matrices the unshifted determinant equals \((-a)^n\ne0\), so its zero set is null at each size.
The bad probabilities for the smoothed laws inherit the summable marginal bounds, valid under every coupling.
The finite-target stage choice gives (2) for both laws even while (3) holds.

I found no unresolved source or attribution issue in the new deductions.
I used the fixed findings above for their indicated inputs and did not repeat the full predecessor chains or external proof audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_F0481_v1.md#statement) | Exact hypotheses, universal equivalence, modes, test classes, integrability and counterexample quantifiers. |
| [Finding](#finding) | [All speeds](../../claims/Yin_C_F0481_v1.md#strong) | Uniform divergence, two array laws, deterministic radii and the converse with a null neighborhood. |
| [Finding](#finding) | [Disk average](../../claims/Yin_C_F0481_v1.md#proof) | Whole proof of both implications under (1), examples of growth and the two slow radius arguments. |
| [Finding](#finding) | [Prescribed radii](../../claims/Yin_C_F0481_v1.md#failure) | Full construction, uniform discretization, array conditions, concentrations, norm bound and weighted stage choice. |
| [Finding](#finding) | [Stars](../../claims/Yin_C_F0481_v1.md#stars) | Entire argument including support conditioning, density, uniformity in shifts, perturbation and every coupling. |
| [Finding](#finding) | [Scalar input](../../claims/Yin_C_F0480_v1.md#statement) | Nonscalarity, matching, finite multiplicities, Drazin rule and mode conventions. |
| [Finding](#finding) | [Array model](../../tasks/Yin_T_F0013_v2.md#input-model) | Independence, centering, variance normalization, (L-off), (D-trunc) and coupling. |
| [Finding](#finding) | [Growth tests](../../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Scope of the continuous test questions for the inverse at one pole. |
| [Finding](#finding) | [Reciprocal law](../../claims/Yin_C_F0480_v1.md#proof) | Atomlessness and Brown image formula for the affiliated inverse. |
| [Finding](#finding) | [Tails](../../claims/Yin_C_F0480_v1.md#tails) | Excess comparison in all modes and measurable ordering of roots. |
| [Finding](#finding) | [Shift selection](../../claims/Yin_C_F0480_v1.md#shift) | Strict bound, finite exclusions, dense search and near contribution. |
| [Finding](#finding) | [Slow radii](../../claims/Yin_C_F0480_v1.md#slow) | Deterministic starts, pathwise convergence and all positive moments. |
| [Finding](#finding) | [Affine limit](../../claims/Yin_C_F0455_v1.md#statement) | Applicability to the two normalized coefficient pairs under each coupling. |
| [Finding](#finding) | [Component count](../../claims/Yin_C_F0464_v1.md#count) | Injection bound and martingale argument adapted to a linear deficit in support counts. |
| [Finding](#finding) | [Density perturbation](../../claims/Yin_C_F0464_v1.md#smoothing) | Independent noise, rescaling, uniform compact support argument and determinant null set. |
