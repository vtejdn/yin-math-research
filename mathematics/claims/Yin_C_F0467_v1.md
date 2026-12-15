---
author: Yin
---

# Sharp power thresholds at infinity for rational functions of an affine form

<a id="statement"></a>
## The exponent from the characteristic polynomial

Use the [matrix rational functions of an affine form](Yin_C_F0466_v1.md#statement), with no reachable finite pole.
Thus \(X=b+\sum_j c_j x_j\) with at least one active color, and \(S(t)\) has matrix coefficients but a single scalar letter.
Use the specified scalar denominator, zero shift, Drazin inversion on failure and normalized eigenvalue and Brown probabilities \(\mu_n,\mu\).
Assume a pole at infinity of some characteristic coefficient.
For
\[
    \det(wI_m-S(t))=w^m+\sum_{j=1}^m e_j(t)w^{m-j},
        \qquad\kappa=\max_{1\le j\le m}\frac{\text{pole order of }e_j
                                    \text{ at infinity}}{j}>0
\]
use order zero for a coefficient without a pole.
Consider either of the following models with arbitrary couplings.

* The [fixed laws](Yin_C_F0186_v47.md#statement).
* The [triangular model](../tasks/Yin_T_F0013_v2.md#input-model) with (L-off), centered strict upper entries of second absolute moment \(1/n\), and bounded average **raw** diagonal second moments for each active color.

The following are the exact guarantees over the indicated laws for each fixed \(S,X\).
For \(\beta>0\) take all continuous real tests of growth \(O(1+|y|^\beta)\) and put \(\gamma=\beta\kappa\).

| Convergence of integrals to the Brown integrals | Fixed laws | Triangular model |
| --- | --- | --- |
| Almost surely, on one event for the test class | \(\gamma\le1\) | \(\gamma<1\) |
| In probability | \(\gamma\le2\) | \(\gamma\le2\) |
| In absolute mean of order \(r>0\) | \(\gamma\max(1,r)\le2\) | \(\gamma\max(1,r)\le2\) |
| For the mean measures | \(\gamma\le2\) | \(\gamma\le2\) |

All target integrals are finite in this setting.
Every log-power test converges almost surely and in all positive finite absolute means, and all unadjusted potential conclusions in [F0012, Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) hold.
Every negative part of the table holds already for the radial test \(|y|^\beta\), even with almost-sure exact evaluation at every size and bounded centered raw diagonals.
For example if the entries of \(S\) are polynomial, the threshold is decided by the characteristic coefficients even when their degrees are much smaller than the entry degrees would allow.

<a id="proof"></a>
## Upper guarantees

The input \(X_n=X(W)\) has [almost-sure weak convergence](Yin_C_F0455_v1.md#statement).
For its eigenvalue probabilities \(\nu_n\), with free limit \(\nu\), the [power and potential bounds](Yin_C_F0393_v1.md#statement) apply with degree one.
Use the [single-letter growth tests](Yin_C_F0463_v1.md#growth).
By the absence of a reachable finite pole the only remaining scalar test for power growth is \(|t|^\gamma\).
The input free law has compact support and the output free law does too, by the [substitution formula](Yin_C_F0463_v1.md#statement) and boundedness of the characteristic coefficients on the bounded part of \(E=b+\operatorname{span}_{\mathbb R}\{c_j\}\) after removing removable singularities.
The input result yields the first two rows, the last row by absolute mean and the third row for \(0<r\le1\).

For \(r>1\) and \(r\gamma\le2\), the input integral of \(|t|^{r\gamma}\) converges in absolute mean by the same result, so these integrals are asymptotically uniformly integrable.
They dominate the \(r\)-th powers of the input integrals of \(|t|^\gamma\) by Jensen.
This proves the third row by convergence in probability.
Log powers are dominated by every positive power at infinity.
For any desired \(r\) apply the guarantees with a sufficiently small positive \(\beta\).
Then the [potential criterion](Yin_C_F0463_v1.md#offset) or the bounded centered kernel argument gives all asserted potential modes.

<a id="large"></a>
## One exceptional entry

Choose an active color with coefficient \(c\ne0\).
Take real symmetric matrices with independent signs above the diagonal in the other colors, of normalized modulus \(1/\sqrt n\).
In all colors take independent uniform raw diagonals on \([-1,1]\).
Conditional on the strict uppers and all other diagonals, the characteristic determinant \(\det(X_n-aI)\) at every denominator root \(a\) is a polynomial with nonzero top product coefficient in the chosen raw diagonal.
Thus evaluation is exact almost surely, by the polynomial null-set argument, including simultaneously over sizes.

Suppose a strict upper entry of the chosen color is \(\pm A\) in **normalized** units.
The contribution of this edge and its reflection is a normal rank-two matrix with nonzero eigenvalues \(\pm c A\).
If the rest of \(X_n\), including the constant, has norm below \(|c|A/4\), some eigenvalue has modulus at least \(|c|A/2\).
Indeed on the circle of radius \(|c|A/2\) around \(cA\), the unperturbed inverse at the spectral level has norm at most \(2/(|c|A)\).
The whole homotopy adding the rest stays invertible there by the geometric series, so the number of eigenvalues inside stays one by root continuity.

By the [root estimate at infinity](Yin_C_F0463_v1.md#tests), for all sufficiently large \(A\) on this event
\[
                     \int |y|^\beta\,d\mu_n(y)\ \ge\ c_* A^\gamma/n       \tag{1}
\]
for some fixed \(c_*>0\).
For \(\gamma r>2\), take a fixed symmetric centered raw upper law of variance one with infinite absolute moment of order \(\gamma r\), for instance a rescaled power density proportional to \((1+|v|)^{-1-\theta}\) with \(2<\theta<\gamma r\).
At any \(n\ge2\) take one specified edge and restrict all other entries to bounded raw magnitudes, an independent event of positive probability.
For this fixed size the rest has bounded norm.
Sending the specified entry into the tail in (1) gives infinite \(r\)-th moment of the error.
In particular \(r=1\) proves sharpness for the mean measures.

<a id="blocks"></a>
## Fixed laws on widely separated sizes

To defeat the almost-sure guarantee when \(\gamma>1\), put \(d=3\).
To defeat the probability guarantee when \(\gamma>2\), put \(d=2\).
Choose \(C\) so large that \(c_*(C/\sqrt2)^\gamma/2\) is greater than the limiting integral by at least two.
For a rapidly increasing sequence of integers \(N_j\), take a single fixed symmetric raw upper law for the chosen color.
It puts mass \(p_j=N_j^{-d}\), divided equally between signs, at modulus
\[
                          a_j=C N_j^{1/2+1/\gamma}.
\]
Choose \(N_{j+1}\ge N_j^2\) and \(N_1\) large.
Since \(1+2/\gamma-d<0\), we may require \(\sum p_j<1/2,\ \sum p_j a_j^2<1/2\).
Put the remaining mass equally at the two signs of the magnitude making the variance one, which is bounded by two.

For \(N_j\le n\le2N_j\) let \(E_{n,j}\) be the event that exactly one upper edge in the chosen color has raw modulus \(a_j\) and all other upper edges in that color have smaller magnitude.
With \(M=n(n-1)/2\) we have
\[
       \mathbb P(E_{n,j})=M p_j(1-\textstyle\sum_{l\ge j}p_l)^{M-1}
                            \ge c_0 N_j^{2-d}.
\]
Indeed the tail probability is at most \(2p_j\) and \(M p_j\) stays bounded.
Given this event and the distinguished edge, the other strict uppers are still independent and centered, and raw magnitudes in all colors are bounded by \(B_j=2+\sum_{l<j}a_l\).

For a zero-diagonal Hermitian color \(V\) with that raw bound after removing the distinguished entry where appropriate, take a fixed integer \(u>\gamma/2\).
The unnormalized trace satisfies
\[
                 \mathbb E\operatorname{Tr} V^{2u}\le C_u n B_j^{2u}
\]
under the conditional law.
Indeed in the walk expansion every contributing edge appears at least twice.
A contributing walk therefore has at most \(u+1\) vertices, yielding \(O_u(n^{u+1})\) possibilities, each costing at most \(B_j^{2u}n^{-u}\).
Since the sum of the fixed number of weighted norms controls the norm of the remaining sum, Markov's inequality gives conditional failure probability at most
\[
                     C' B_j^{2u} N_j^{\,1-2u/\gamma}
\]
for the norm condition preceding (1), at all large \(N_j\).
Here the scalar and bounded normalized diagonals cost only \(O(1)\), and the distinguished normalized modulus is at least \((C/\sqrt2)N_j^{1/\gamma}\).
We can and do choose \(N_j\) successively so that this failure probability is at most \(1/2\), since \(B_j\) depends only on earlier choices.

Consequently the error is at least one with probability at least \(c_0 N_j^{2-d}/2\) throughout these blocks.
For \(d=2\) this disproves convergence in probability and hence in every positive absolute mean.
For \(d=3\) the probabilities summed over the disjoint blocks diverge, so independent sizes disprove the almost-sure assertion.
The fixed laws are also admissible triangular arrays.

<a id="endpoint"></a>
## The missing triangular endpoint

At \(\gamma=1\) use an independent array over sizes.
At each sufficiently large size the chosen color has independent upper raw magnitudes \(C n^{3/2}\) with probability \(p_n=1/(n^3\log n)\), and otherwise the common magnitude
\[
                     \sqrt{(1-p_n C^2 n^3)/(1-p_n)}.
\]
Use independent fair signs and arbitrary bounded initial laws with the required moments.
As in the [scalar endpoint example](Yin_C_F0393_v1.md#sharp) the variance is one and (L-off) holds since the contribution of the large entries is \(C^2/\log n\).
A single exceptional edge occurs with probability comparable to \(1/(n\log n)\).
On that event \(A=Cn\) while the remaining matrix has norm \(O(\sqrt n)\) by its entry bounds.
Choose \(C\) sufficiently large in (1).
The errors are then bounded below by one infinitely often almost surely.
This proves all the excluded cases.

## Current assessment

[Selected decision](#decision-power-reviewed)

## Assessment history

### Decision power-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:36 |
| status | open |
| reason | The scalar input test at infinity has exponent given by the characteristic polynomial. Single-edge events and fixed sparse tails test each excluded exponent. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Thresholds](#statement) | All four modes for each fixed expression, log powers, and ordinary potentials. |
| argument | [Power transfer](#proof) | Sufficiency including the higher error moments. |
| support | [A single edge](#large) | Nonnormal perturbation, exact evaluations and infinite expected powers. |
| support | [One fixed distribution](#blocks) | Lacunary masses, norm control and probability or pathwise failure. |
| support | [Triangular endpoint](#endpoint) | Failure for the effective exponent one. |
| dependency | [Matrix rational functions of an affine form](Yin_C_F0466_v1.md#statement) | Notation, absence of finite reachable poles, Drazin convention. |
| dependency | [Fixed laws](Yin_C_F0186_v47.md#statement) | Input laws on the fixed baseline. |
| dependency | [Triangular model](../tasks/Yin_T_F0013_v2.md#input-model) | Triangular hypotheses. |
| dependency | [F0012, Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Growth tests and unadjusted potentials. |
| dependency | [Almost-sure weak convergence](Yin_C_F0455_v1.md#statement) | Weak input law. |
| dependency | [Power and potential bounds](Yin_C_F0393_v1.md#statement) | Degree-one mean and pathwise powers. |
| dependency | [Single-letter growth tests](Yin_C_F0463_v1.md#growth) | Unbounded test equivalence in each mode. |
| dependency | [Substitution formula](Yin_C_F0463_v1.md#statement) | Free and finite eigenvalue kernels. |
| dependency | [Potential criterion](Yin_C_F0463_v1.md#offset) | Ordinary potential equivalence. |
| dependency | [Root estimate at infinity](Yin_C_F0463_v1.md#tests) | Lower and upper spectral radius estimates. |
| dependency | [Scalar endpoint example](Yin_C_F0393_v1.md#sharp) | Triangular endpoint distribution. |

### Decision power-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T22:40 |
| status | proved |
| reason | The input power transfer covers the endpoints in the table. The single large edge survives the other colors, and the fixed laws put enough independent opportunities in the selected size intervals. Independent review supports sharpness for every fixed expression. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Thresholds](#statement) | All four modes for each fixed expression, log powers, and ordinary potentials. |
| argument | [Power transfer](#proof) | Sufficiency including the higher error moments. |
| support | [A single edge](#large) | Nonnormal perturbation, exact evaluations and infinite expected powers. |
| support | [One fixed distribution](#blocks) | Lacunary masses, norm control and probability or pathwise failure. |
| support | [Triangular endpoint](#endpoint) | Failure for the effective exponent one. |
| dependency | [Matrix rational functions of an affine form](Yin_C_F0466_v1.md#statement) | Notation, absence of finite reachable poles, Drazin convention. |
| dependency | [Fixed laws](Yin_C_F0186_v47.md#statement) | Input laws on the fixed baseline. |
| dependency | [Triangular model](../tasks/Yin_T_F0013_v2.md#input-model) | Triangular hypotheses. |
| dependency | [F0012, Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Growth tests and unadjusted potentials. |
| dependency | [Almost-sure weak convergence](Yin_C_F0455_v1.md#statement) | Weak input law. |
| dependency | [Power and potential bounds](Yin_C_F0393_v1.md#statement) | Degree-one mean and pathwise powers. |
| dependency | [Single-letter growth tests](Yin_C_F0463_v1.md#growth) | Unbounded test equivalence in each mode. |
| dependency | [Substitution formula](Yin_C_F0463_v1.md#statement) | Free and finite eigenvalue kernels. |
| dependency | [Potential criterion](Yin_C_F0463_v1.md#offset) | Ordinary potential equivalence. |
| dependency | [Root estimate at infinity](Yin_C_F0463_v1.md#tests) | Lower and upper spectral radius estimates. |
| dependency | [Scalar endpoint example](Yin_C_F0393_v1.md#sharp) | Triangular endpoint distribution. |
| review | [Independent review](../audits/reviews/Yin_R_F0471_v1.md#finding) | All four modes, log powers and potential conclusions, and admissibility and exactness of the counterexamples. |
