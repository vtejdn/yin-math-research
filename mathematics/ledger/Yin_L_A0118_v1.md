---
author: Yin
---

# From a relative rank to the initial singular distribution

On 20 December 2026 UTC the main research agent for Yin developed [S61](../strategies/Yin_S_A0061.md#route) and [S63](../strategies/Yin_S_A0063.md#route) for [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones).
Yin authorized taking over corresponding strategies of earlier tasks when new observations pointed to a possible substantial advance.
Here the specific decision in [S35](../strategies/Yin_S_A0035.md#route) concerned the regularization-uniform bound on the positive-time integral and the calibration of the remaining short-time interval.
Each claim below was checked by a separate reviewer outside proof development, with the finding linked from the selected decision.

## Two kernels and an approximate kernel

For a pencil \(A_0+\sum_i A_i\otimes x_i\) with tracial operator coefficients, take the right kernel \(K\), the support \(q\) of its partial trace and the left kernel of the restriction to \(q\).
Contract the two kernels against the commutator relation \([x_j,D_i]=\delta_{ij}P_\Omega\).
The vacuum compression forces all coefficient ranges of \(q\) into the range of the restricted pencil.
The resulting dimension difference is optimal, and every maximizing projection must contain the initial kernel.
The original calculation used bounded duals.
One can also try differentiating a free rotation that keeps the kernel trace fixed.
[C883](../claims/Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) uses a more general trace-class cycle criterion.
For a fixed list it identifies the precise family of cycles tested, and for all lists it gives the greatest rank with prescribed tracial rank on the coefficient algebra.
The [free mixture logarithm](Yin_L_A0117_v1.md) and the [discrete comparison of C408](../claims/Yin_C_A0408_v1.md#comparing-with-a-larger-ring) retain their separate scopes.
The tensor substitution here makes the variables commute with the coefficient algebra.

For a small singular subspace the support of its partial trace alone can be misleading.
[C884](../claims/Yin_C_A0884_v1.md#decision-reviewed-dual-power-estimate) uses a gap between consecutive eigenvalues of that finite matrix.
With \(n\) inputs and bounded duals of norm at most \(D\), the nonzero mass below \(s\) is at most \(C D s^{2^{1-n}}\) for fixed coefficients and a fixed bound on the variables.
A separate estimate bounds the product of the two partial inverse squares in the fourth term of the drift.
That estimate does not require the singular values to stay away from zero.

## What happens for positive time

For a fresh unitary of circle density bounded by \(D\) with respect to normalized Haar measure, [C885](../claims/Yin_C_A0885_v1.md#decision-reviewed-positive-time) constructs a dual of norm at most \(D\).
The construction survives left multiplication of arbitrary initial unitaries by the independent fresh ones in a free product.
At positive Brownian time the free nullity is attained.
For every \(0<t_0\le T\le\infty\),
\[
         \left|\int_{t_0}^T \Psi_\epsilon'(t)\,dt\right|
                       \le C_A(1+\log^+(1/t_0)),\qquad 0<\epsilon\le1 .
\]
This is the signed integral in [C637](../claims/Yin_C_A0637_v1.md#decision-reviewed-linearization-and-free-ito-drift).
The fourth term separately is bounded by a constant times \(1+1/t\).
Thus the positive-time question in S35 has a uniform answer, including the improper upper endpoint.
It gives no absolute integral estimate on the five terms separately.
The original arithmetic problem is confined to the initial endpoint.

## Which singular values leave zero?

[C886](../claims/Yin_C_A0886_v1.md#decision-reviewed-jet-constant) divides on the right at each successive kernel and retains the ordered product of the corresponding projections.
An injective column made from the divided operator and this product computes the constant term even when it is \(-\infty\).
[C887](../claims/Yin_C_A0887_v1.md#decision-reviewed-analytic-brownian-laws) realizes the Brownian law at each time \(h^2\) by a curve analytic in \(h\) near zero.
It does not identify a joint law at different times with that of the Brownian process.

The positive-time bound gives an order at which the remainder after regularization is negligible.
[C888](../claims/Yin_C_A0888_v1.md#decision-reviewed-initial-expansion) therefore computes both the logarithmic slope and the terminal constant by a finite list.
A double zero shows that the two kernel traces alone do not give the slope.
For an affine pencil [C889](../claims/Yin_C_A0889_v1.md#decision-reviewed-flag-formula) sharpens the order bound to the free rank and computes the dimensions by flags of ordinary scalar subspaces and ranks of original compressions.
[C890](../claims/Yin_C_A0890_v1.md#decision-reviewed-stable-constant) stabilizes the constants at the same index.

[C906](../claims/Yin_C_A0906_v1.md#decision-reviewed-quantile-profiles) identifies each group of positive singular values in increasing quantile order.
After division by \(h^j\) its limit is the positive law of the graph at order \(j\) in the input corner.
The graph can be unbounded.
Even then the scaled resolvents give a uniform approximation to the logarithmic derivative in every regularization.
For the logarithm itself the proof needs both tails.
The singular values of the ordered products above control the positive logarithms, and convergence of the terminal residual then gives convergence in integral of the negative logarithms.
Finiteness of the constants at each intervening half-order is necessary and sufficient for this convergence in logarithmic coordinates.
[L119](Yin_L_A0119_v1.md) describes the first derivative for a minimal fractional input.

## Calibrations at zero

[C907](../claims/Yin_C_A0907_v1.md#decision-reviewed-short-time) gives the exact criterion for uniform smallness of the entire initial signed integral over all regularizations and a family of markings of one fixed pencil.
The initial nullity must equal the free one and the absolute logarithms on the initial punctured spectrum near zero must be uniformly integrable.
Excess nullity alone forces divergence at any fixed positive endpoint by a term proportional to \(|\log\epsilon|\).
Matching removes that term and still permits divergence on the punctured spectrum.

Each invertible integral example of [C462](../claims/Yin_C_A0462_v1.md#decision-proved) has an initial gap of its own.
Its cost through time \(h^2\) is \(O_m(h)\) uniformly in \(\epsilon\), even though the full signed integral in the limit is at least \(m k_0\theta\log 2\).
The index \(m\) must remain fixed in the short-time estimate.

For the [lamplighter pencil](../claims/Yin_C_A0634_v1.md#decision-reviewed-exact-lamplighter-series) the actual nonidentity coefficients span the entire scalar matrix algebra.
At every algebraic parameter the first derivative is full between the kernels and has finite logarithm.
This gives a uniform transition formula there for all ratios \(h/\epsilon\).
At almost every parameter the initial kernel vanishes and the logarithm is finite.
For a common dense set of transcendental parameters with infinite negative logarithm, every prescribed countable list of scales with \(h/\epsilon\to\infty\) admits subsequences of arbitrarily large cost and of vanishing cost.
The exact window quantifiers are in [C907, (7)](../claims/Yin_C_A0907_v1.md#a-lamplighter-pencil).
This excludes a conclusion by the size of the perturbation alone.
The individual integral determinant-class question of [A0006](../tasks/Yin_T_A0006_v2.md#contract) still requires arithmetic information on the initial spectrum.
