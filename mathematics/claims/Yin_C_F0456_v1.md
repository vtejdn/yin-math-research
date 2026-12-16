---
author: Yin
---

# Spread for an additive Wigner term with an independent matrix

<a id="statement"></a>
## Small residuals modulo a prescribed space

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\) and (L-off) on all active colors.
Remove all diagonals and set
\[
             Z=\sum_j c_j W_j^\circ,\qquad
                         \sum_j |c_j|^2=1
\]
with fixed complex coefficients.
Take \(R,C<\infty\) positive.
Use an arbitrary matrix \(A\) with \(\|A\|\le C\), and an arbitrary complex subspace \(H\subset\mathbb C^n\), both fixed independently of the strict upper entries.
Probability bounds below are uniform in these fixed data and allow conditioning on them.

Given \(0<\kappa<1\), there is \(\delta>0\) such that for \(\dim H\le\delta n\) the following holds.
For every \(\theta,a>0\) there is \(c>0\) such that with failure at most \(e^{-c' n}\), \(c'>0\), the implication below holds simultaneously for \(|z|\le R\), all sets \(E\) of at most \(\delta n\) sites and all vectors \(v\).
Use coordinate restriction for subscripts.
If
\[
 \begin{split}
       &\|v_{E^c}\|\le1,\qquad
           \#\{i\notin E: |v_i|\ge a/\sqrt n\}\ge\theta n,\\
       & \operatorname{dist}\big((Z+A-zI)v,H+\mathbb C^E\big)\le c ,
 \end{split}                                                           \tag{1}
\]
then fewer than \(\kappa n\) coordinates have modulus at most \(c/\sqrt n\).
The coordinates on \(E\) need no bounds.
The same result applies to the adjoint and transpose noises with arbitrary independent data.
This is for the [additive-color question](../ledger/Yin_L_F0080_v10.md#deformation) of [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="minor"></a>
## Few small singular values for an arbitrary fixed shift

Write \(M=Z+A-zI\).
For each \(0<\eta<1\) there exists \(b>0\) such that except with exponentially small probability, simultaneously for \(|z|\le R\) and \(|J|\ge n/2\), the principal matrix \(M_{J,J}\) has at most \(\eta n\) singular values below \(b\).
For this assertion the norm bound on \(A\) is unnecessary.

First take a deterministic \(J,z\) and \(0<\theta_0<1\), and consider having at least \(\theta_0 n\) singular values at most \(v>0\).
By the trace of the right singular projection there are at least \(\theta_0 n/2\) sites \(i\in J\) where a unit vector in that space has coordinate of modulus at least \(\sqrt{\theta_0/2}\).
For each such \(i\), put \(J'=J\setminus\{i\}\) and let \(Q_i\) be the left singular projection of \(M_{J',J'}\) up through \(v\).
It has rank at least \(\theta_0 n-1\), by imposing zero coordinate \(i\) in the original right space and dropping a row.
Projecting the original residual onto \(Q_i\) after dropping that row gives
\[
              \|Q_i M_{J',i}\|\le 2v/\sqrt{\theta_0/2} .                \tag{2}
\]
For each fixed \(i\), \(Q_i\) is independent of this new column.
On the required rank event at least \(\theta_0 n/4\) diagonal entries are at least \(\theta_0/4\) for large \(n\).
Use the [projection estimate (7)](Yin_C_F0398_v1.md#proof) on the adjoint noise with arbitrary translation.
It applies on the sublist \(J'\), for all but \(o(n)\) deterministic sites, uniformly over these choices.
Thus the probability of the rank event together with (2) is at most \(C_{\theta_0}(\sqrt v+o(1))\) for small fixed \(v\).
By counting the required sites, the probability of the original count is bounded by the same form with a larger constant.

Choose \(\theta_0=\eta/16\), then \(b>0\) small enough that with \(v=3b\) this probability is below \(\eta/16\).
The expected sum of \(f_b(x)=\min(1,(3b-x)^+/b)\) over the singular values is at most \(\eta n/8\).
Apply the [erasure and concentration argument for principal restrictions](Yin_C_F0428_v1.md#minor).
More explicitly, erase the strict upper entries in the individual colors above \(\epsilon_n\downarrow0\) in modulus, and their reflections, with the cutoff chosen slowly enough for the expected number erased to be \(o(n)\) by (L-off).
This costs \(o(n)\) in the expected sum by the rank inequality for this monotone test.
On the erased array the sum is the size plus the difference of convex sums of \((s_i-3b)^+\) and \((s_i-2b)^+\) divided by \(b\).
The [convex concentration estimate](Yin_C_F0187_v2.md#argument) applies to each sum with Lipschitz constant \(O(\sqrt n)\) in the independent upper entries, unchanged under translation.
The probability that the sum of \(f_b\) exceeds \(\eta n/2\) is therefore at most \(C_b e^{-c_b n/\epsilon_n^2}\) for large \(n\).
Take a union over the \(2^n\) choices and a finite \(b/2\)-net of levels.
The number of erased pairs is at most \(\eta n/8\) except with exponentially small probability by independent indicators.
Use interlacing for their rank cost and the norm of the level change for the net error.
This proves the assertion.

<a id="rectangle"></a>
## A rectangular test allowing translations

Take disjoint sets \(I,J\) with \(|I|=\lfloor\beta n\rfloor\), \(0<\beta<1/4\).
Use a subspace \(\mathcal V\subset\mathbb C^J\oplus\mathbb C^I\) of complex dimension at most \(\gamma n\), determined before sampling the unordered pairs across \(I,J\), with all other data frozen.
For any \(B>0\) there is \(\gamma>0\) depending only on \(\beta,B\) and the fixed model such that the following holds.
Given \(\theta_1,a_1>0\), there is \(h>0\) with conditional probability at most \(e^{-Bn}\) for large \(n\) that some \((u,w)\in\mathcal V\) satisfies
\[
 \begin{split}
       & \#\{j\in J: |u_j|\ge a_1/\sqrt n\}\ge\theta_1 n ,\\
       & |(Z_{I,J}u+w)_i|\le h/\sqrt n
                                     \quad\text{on at least }|I|/2
                                                 \text{ sites of }I .
 \end{split}                                                           \tag{3}
\]
Indeed in the [copied row test](Yin_C_F0428_v1.md#rows) use the unknown pair \((u,w)\) in the subspace.
For each fixed pair the concentration estimate (6) of the projection reference applies with an arbitrary translation at each tested row.
The sampled rows use only the indicated rectangle.
For the hyperplane count on \(L\) copies each coordinate test including the translation is still real linear in at most \(2\gamma n\) real parameters.
Consequently the pattern count is at most \(\sum_{i\le2\gamma n}\binom{4Ln}{i}\).
The choice of \(L\), then \(\gamma\), then \(h\), and the relaxed success and count thresholds for dense search are exactly those of the cited argument.
This proves (3), allowing \(w\) to be unbounded.
One can require a fixed fraction other than one half of \(|I|\) in (3) with the same order of choices, changing the fraction one third used for good successes in that proof to any smaller positive fraction.

<a id="proof"></a>
## Erasing the small coordinates

Let \(\beta=\kappa/8\) and take \(\gamma\) from (3) at \(B=5\).
Choose \(\delta,\eta,\tau>0\) so small that
\[
           \delta<\kappa/4,\qquad
           \eta+4\delta+\tau<\gamma,\qquad 5\tau<\beta/4 .
\]
Use \(b\) from the principal count for this \(\eta\).
Suppose (1) holds and the conclusion fails at \(c<a\).
Choose \(I\) of size \(\lfloor\beta n\rfloor\) among the small sites outside \(E\), and put \(J=(I\cup E)^c\).
Then \(|J|\ge n/2\), and all the large coordinates counted in (1) are in \(J\).
Choose \(h_0\in H\) so the residual on \(E^c\) after subtracting \(h_0\) has norm at most \(c\).

We use the [leakage estimate](Yin_C_F0399_v1.md#proof) for \(Z\).
For any input of norm at most \(d\), the output of \(Z\), or of a restriction after zero extension, is bounded by \(C_\tau d/\sqrt n\) per site off at most \(\tau n\) sites, with exponentially small failure simultaneously for all inputs.
The same estimate for \(A-zI\) follows by its norm bound and counting.
Use smaller fractions as needed when combining these two bounds.

Use a finite \(\xi\)-net \(z_*\) inside the disk with \(|z-z_*|\le\xi\), writing \(M_*=Z+A-z_*I\).
On \(J\) one has
\[
          M_{*,J,J}v_J\in\mathcal H+\{\|y\|\le C_\tau'(c+\xi)\},
\]
where \(\mathcal H\) is the sum of the restriction \(H_J\), the range of \((Z+A)_{J,E}\) and at most \(\tau n\) axes in \(J\).
Indeed \(\|v_I\|\le c\), so these axes suffice for the error from deleting \(v_I\), and \(\|v_J\|\le1\).
There is no approximation on \(v_E\).
Invert \(M_{*,J,J}\) on singular values at least \(b\), taking zero on the other output directions, and write \(G\) for this inverse.
Thus \(v_J\) is within \(C_\tau'(c+\xi)/b\) of some \(u\) in the sum of \(G\mathcal H\) and the right singular space below \(b\).
On the principal count event the dimension of this sum is at most \((2\delta+\tau+\eta)n\).

For the test on \(I\) take all pairs with \(u\) in this sum and
\[
              w\in A_{I,J}u+\operatorname{ran}(Z+A)_{I,E}+H_I .
\]
The dimension is at most \((4\delta+\tau+\eta)n\).
For each fixed choice of the sets, the axes and \(z_*\) the space is known off the rectangle from \(I\) to \(J\).
Use the zero space if its own dimension exceeds \(\gamma n\).
Apply (3) with \(\theta_1=\theta/2,\ a_1=a/2\), prior to imposing the other events.

Indeed take \(w=A_{I,J}u+(Z+A)_{I,E}v_E-(h_0)_I\).
For \(c,\xi\) sufficiently small the norm error on \(J\) gives the required large count for \(u\).
On \(I\) use leakage for the terms from \(v_I\) and \(v_J-u\) and count the residual coordinates exceeding \(c/\sqrt{\tau n}\).
Outside at most \(3\tau n\) sites this gives
\[
             |(Z_{I,J}u+w)_i|
                      \le C_\tau'' (1+1/b)(c+\xi)/\sqrt n .
\]
Choose \(c,\xi\) to make this at most \(h/\sqrt n\).
All these constants can be fixed after the dimension choices.
There are at most \(4^n\) choices of the labels \(I,E\), exceptional axes in \(J\) and other sites, and a fixed number of net points.
Summing the conditional bounds and adding the common exceptional probabilities proves the claim.
The proof applies without change to the two other orientations since each is a sum of independent Hermitian colors with possibly conjugated coefficients or entries.

## Current assessment

[Selected decision](#decision-shift-reviewed)

## Assessment history

### Decision shift-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:46 |
| status | open |
| reason | A single independent restoration gives the expected singular count uniformly in the shift, and a translated rectangle test gives spread. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Shifted spread](#statement) | Simultaneous tests on a disk with arbitrary erased entries and a fixed residual space. |
| argument | [Small sites](#proof) | Inverting the complementary minor and including translations in the conditional test. |
| support | [Principal counts](#minor) | Uniform low singular dimensions at fixed small thresholds for all large restrictions. |
| support | [Translated tests](#rectangle) | Exponential cost with subspace parameters shared across rows. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Normalized variance, independence and Lindeberg assumption on the active upper arrays. |
| dependency | [Additive-color question](../ledger/Yin_L_F0080_v10.md#deformation) | Motivation for conditioning on several other colors. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar convergence context. |
| dependency | [Projection estimate (7)](Yin_C_F0398_v1.md#proof) | Estimates (6) and (7) with translations and independent projections. |
| dependency | [Erasure and concentration argument for principal restrictions](Yin_C_F0428_v1.md#minor) | Erasure thresholds and convex concentration with the fixed complex drift. |
| dependency | [Convex concentration estimate](Yin_C_F0187_v2.md#argument) | Concentration for convex Lipschitz functions on bounded independent coordinates. |
| dependency | [Copied row test](Yin_C_F0428_v1.md#rows) | Copy counting, choice of thresholds and hyperplane bound. |
| dependency | [Leakage estimate](Yin_C_F0399_v1.md#proof) | Vector leakage with a fixed exceptional fraction in both triangular directions. |

### Decision shift-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T21:49 |
| status | proved |
| reason | The estimate holds for sufficiently large sizes with the matrix and residual space jointly independent of the noise, by restoration, convex concentration and a translated test. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Shifted spread](#statement) | Simultaneous tests on a disk with arbitrary erased entries and a fixed residual space. |
| argument | [Small sites](#proof) | Inverting the complementary minor and including translations in the conditional test. |
| support | [Principal counts](#minor) | Uniform low singular dimensions at fixed small thresholds for all large restrictions. |
| support | [Translated tests](#rectangle) | Exponential cost with subspace parameters shared across rows. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Normalized variance, independence and Lindeberg assumption on the active upper arrays. |
| dependency | [Additive-color question](../ledger/Yin_L_F0080_v10.md#deformation) | Motivation for conditioning on several other colors. |
| dependency | [F0012](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar convergence context. |
| dependency | [Projection estimate (7)](Yin_C_F0398_v1.md#proof) | Estimates (6) and (7) with translations and independent projections. |
| dependency | [Erasure and concentration argument for principal restrictions](Yin_C_F0428_v1.md#minor) | Erasure thresholds and convex concentration with the fixed complex drift. |
| dependency | [Convex concentration estimate](Yin_C_F0187_v2.md#argument) | Concentration for convex Lipschitz functions on bounded independent coordinates. |
| dependency | [Copied row test](Yin_C_F0428_v1.md#rows) | Copy counting, choice of thresholds and hyperplane bound. |
| dependency | [Leakage estimate](Yin_C_F0399_v1.md#proof) | Vector leakage with a fixed exceptional fraction in both triangular directions. |
| review | [Independent review](../audits/reviews/Yin_R_F0460_v1.md#finding) | Proof of the uniform principal counts, the conditional rectangular test and the spread implication for both noise orientations. |
