---
author: Yin
---

# Joint spectral mass and recovery on the abelian summand

## Finding

At 2026-12-20T02:55 UTC an isolated agent acting for Yin independently checked the full [statement](../../claims/Yin_C_A0847_v1.md#statement) and [argument](../../claims/Yin_C_A0847_v1.md#argument) of the [initial revision](../../claims/Yin_C_A0847_v1.md#decision-initial) dated 2026-12-20T02:51.
The reviewer had no part in proof development and received the fixed claim, its cited inputs and the [classical test](../../tasks/Yin_T_A0009_v1.md#flexible-milestones) for scope, without proposer discussion, defenses or prior findings on this claim.
The argument establishes the stated conclusions, including the distinction between the limiting spectral mass and the approximate joint spectrum.
This finding covers the first classical test and leaves Task completion outside its scope.

### Metric variation

The change of coordinates preserves \(B_y^*GB_y\) and divides \(c_G\) by the absolute Jacobian.
The column bound controls the derivative integrands by a polynomial times a Gaussian locally uniformly on the positive definite cone, also for \(A\) outside \(N\).
In direction \(G^{-1}v\) the derivative of \(C\) is \(2Z\), so spatial integration by parts expresses the contribution of \(\tfrac12 v^{\mathsf T}G^{-1}v\) as the inner integral in (5).
Both endpoint values of the scalar trapezoid identity have vector integral \(\tau(Z^2e^C)\) by cyclicity.
The squared spectral difference integrates to \(\|[C,Z]\|_2^2\), with weight bounded below by \(e^{\inf\sigma(C)}/12\).
Thus equality on the metric segment forces vanishing for every positive eigendirection of \(H\) and every \(y\) by nonnegativity, continuity and faithfulness.
Invertibility of the metric separates the coefficients of the generators, after which the constant term tests \(A\).
This gives exactly the range condition in both directions, including \(H=0\).

Comparison with \(sI\le G\) for small \(s\) gives the upper bound and the strict deficit for a noncommuting tuple at \(A=0\).
After rescaling, the scalar shift drops out of the commutator and the divided bounds have the stated integrable majorant.
The Gaussian covariance \(I/2\) gives \(4/(12\cdot2)=1/6\) for the limit of \(-M'_s(0)/s\) per ordered commutator square.
Integration gives \(1/12\) in (1).

### Kernels, limits and support

The common kernel in a faithful normal representation reduces every generator by right extension of the words.
Its projection belongs to \(N\) by spectral calculus and commutes with \(N\), so the empty word and the converse inclusion identify the largest abelian summand.
For length \(h\) the difference of the two words costs at most \(2hK^{h-1}\|B_y\xi\|\) in the inner region and \(2K^h\|B_y\xi\|\) outside it.
Squaring and counting \(d^{j+2}\) terms at length \(j+2\) verifies the single \(C_m\) for all \(y\).
Trace exponential monotonicity on the complementary corner and the ratio \(c_s/c_{s/2}=2^{d/2}\) give (2) without requiring \(e\) central in \(\mathcal M\).
First taking \(s\) to infinity at fixed \(m\) leaves the complementary kernel trace, which decreases to zero by normality.
The additional tilted limit uses \(A\in N\), so the two corners reduce it.

For the closed spectral cutoff, normality gives convergence of continuous majorants in \(L^1\) at every \(y\).
It vanishes for \(|y|>R+\delta\), so the integral exists in \(L^1\).
The operator norm convergence on the abelian corner concerns the resulting integrals, with no norm measurability assumption on this projection field.
There scalar integration against the spectral measure gives the three convolutions, uniformly convergent on the compact spectrum by the common tail argument for each fixed profile.
On the complement the cutoff mass is bounded by \(\exp(1)\pi^{d/2}/v_d\) times the heat mass at \(s=\delta^{-2}\).
In (6) the mixing law has shape \(p-d/2>0\) and total mass one.
The unit bound on the integrated heat trace permits dominated convergence for every fixed such \(p\), and strict monotonicity at each positive mixing parameter persists under integration.
Positivity gives the asserted \(L^1\) bounds for all bounded continuous tests, including the cases \(e=0\) and \(e=1\).

Faithfulness detects each nonempty relatively open subset, and compactness and continuous functional calculus give the pushforward and its support.
The infimum in a faithful unital representation depends only on \(\sigma(Q_y)\).
At a zero infimum a single approximating sequence works for each fixed polynomial by telescoping, so scalar evaluation is well defined and contractive on the polynomial algebra.
Its multiplicative extension and the converse noninvertibility argument use the unital \(C^*(X)\) throughout.
In the product example the spectral values \(1/n^2\) isolate the blocks, which generate their full product by strong closure.
The trace weights sum to one and \(Q_0=2I/n^2\) on block \(n\), verifying the example even though every nonzero block is nonabelian.

### Inputs and source scope

For the width-one column the [rectangular logarithm](../../claims/Yin_C_A0832_v1.md#statement) has the factor \(1/2\).
Differentiating at \(r>0\) gives \((-1)^{p-1}(p-1)!/2\) times the inverse-power trace, and each padded input adds \(\log\epsilon\).
The [marked reconstruction](../../claims/Yin_C_A0844_v1.md#which-germs-occur) uses the [cyclic coefficient](../../claims/Yin_C_A0832_v1.md#finite-coefficients-at-the-zero-pencil) with the summed matrix trace.
The \(l\) possible starts cancel the factor \(1/l\), including the single-entry case, and identity slots allow arbitrary adjoint patterns.
Thus all real and imaginary coordinates are determined together.
The [inclusion argument](../../claims/Yin_C_A0836_v1.md#inclusions) preserves their spectral calculus by the faithful normal trace representation.
This agrees with [de la Salle, (1.3)](../../literature/pdf/dlS10--journal.pdf#page=6) for the cyclic pattern and [Lemma 3.3](../../literature/pdf/dlS10--journal.pdf#page=24) for the generated algebra, with [AP18, §2.6](../../literature/pdf/AP18.pdf#page=51) for the GNS convention.

I accept the standard commutative calculus at the stated scope.
[AP18, PDF p. 58](../../literature/pdf/AP18.pdf#page=58) illustrates the Gelfand representation.
The general statement is in [Appendix A.1](../../literature/pdf/AP18.pdf#page=317), applicable to the unital abelian algebra generated by the commuting coordinates, which separate its characters.
The [vector measure construction](../../literature/pdf/AP18.pdf#page=37) applies to continuous functions on that compact spectrum just as for one self-adjoint operator.
No cyclicity or separability hypothesis on the ambient representation from Theorem 3.1.4 is needed.

[CLV23, Proposition II.1](../../literature/pdf/CLV23--arxiv-v1.pdf#page=4) and [CLL25, (5.2)–(5.4)](../../literature/pdf/CLL25--arxiv-v2.pdf#page=9) identify the comparison with the shifted column and its Gram matrix.
Only right singular vectors for the least singular value minimize the matrix error, and the operator argument allows an unattained infimum.
Expanding the [Han08 power commutators](../../literature/pdf/Han08.pdf#page=3) with the chosen trace and weight \(e^C\) gives precisely the integrand in (5) after integration in the power.
These comparisons supply attribution.
The cited passages and their applicability were checked directly, without a full review of the external proofs.
No unresolved source input affects this claim.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0847_v1.md#statement) | All hypotheses and conclusions, including metric equality, the small-scale coefficient, abelian mass, three kernels, classical inversion and approximate eigenvalues. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0847_v1.md#argument) | Entire proof, uniform word estimates, changes of scale, integration and convergence, support, character equivalence, example and cited interfaces. |
| [Finding](#finding) | [Marked model](../../claims/Yin_C_A0844_v1.md#decision-reviewed-spectral-model) | Reconstruction from all unstarred matrix logarithm germs for real and imaginary parts. |
| [Finding](#finding) | [Rectangular convention](../../claims/Yin_C_A0832_v1.md#statement) | Input width, trace normalization and regularization for the column and zero padding. |
| [Finding](#finding) | [Commutative model](../../literature/pdf/AP18.pdf#page=58) | Gelfand representation with the general scope checked in Appendix A.1. |
| [Finding](#finding) | [CLV23](../literature/CLV23/readme.md#unaudited-discovery-overview) | Shifted column and minimum error, checked against Proposition II.1. |
| [Finding](#finding) | [CLL25](../literature/CLL25/readme.md#unaudited-discovery-overview) | Quadratic gap and sum of squares in (5.2)–(5.4). |
| [Finding](#finding) | [Han08](../../literature/pdf/Han08.pdf#page=3) | Power commutator normalization in the matrix comparison. |
