---
author: Yin
---
# Deleting points under a normalized change of a determinantal kernel

There is a direction of change of a determinantal law which can be realized by deletions even though the operator derivative need not be negative.
For the part of the change assigned to a site \(i\), condition on the bit at \(i\).
When the bit is one, the conditional derivative vanishes.
When it is zero, the change on the other sites has rank at most one and the desired sign.

I developed this criterion for Yin on 24 December 2026 UTC under torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It allows a comparison with the [determinant parameters in Chen, Theorem 1.4](../audits/literature/Che26b/readme.md#unaudited-discovery-overview) without ordering the two operators.
The construction uses the [rate comparison of C1636](Yin_C_A1636_v1.md#statement) and [stabilization of C1637](Yin_C_A1637_v1.md#statement).

## Statement

Use the countable group, site set \(I\), stationary background \(\mathcal A\) and determinantal laws of [C1638](Yin_C_A1638_v1.md#statement).
Write \(\operatorname{diag}J\) for the diagonal operator with the same diagonal as \(J\).
For a nonnegative diagonal operator \(A\) define
\[
 \begin{split}
          P&=\operatorname{diag}K,\\
          \mathcal D_A(K)&=\tfrac12(APK+KPA)-KAK .
 \end{split}                                                       \tag{1}
\]
Let \(K_t\) be a path on \(0\le t\le1\) of positive contractions in the background with common finite propagation and margins \(\delta\,1\le K_t\le(1-\delta)1\), \(0<\delta<1/2\).
Use continuously norm differentiable paths with uniformly bounded derivatives, allowing also finitely many common pieces with these properties and continuous matching at their ends.
Let \(A_t\) be measurable uniformly bounded nonnegative diagonal operators.
All data are covariant.
Suppose
\[
                  \|\dot K_t-\mathcal D_{A_t}(K_t)\|\le\rho
                                                                    \tag{2}
\]
almost everywhere, where \(\rho\ge0\).

Then there is a stationary coupling \(X_0,X_1\) of the conditional laws with kernels \(K_0,K_1\) such that at every site
\[
       \mathbb P((X_0)_y=0,\ (X_1)_y=1\mid\mathcal A)
                                                     \le \rho .    \tag{3}
\]
In particular a path with zero residual admits a decreasing coupling.
The same statement on a finite interval of length \(l\) has \(l\rho\) on the right by rescaling the time and the diagonal coefficients.

## Argument

### Conditioning on one bit

Fix time and background and abbreviate \(K=K_t\), \(A=A_t\), \(a_i=A_{ii}\), \(p_i=K_{ii}\), \(e_i=\delta_i\), \(k_i=Ke_i\).
The derivative in (1) is the sum over sites of
\[
             D_i=a_i\left[\tfrac12p_i(e_i k_i^*+k_i e_i^*)
                                            -k_i k_i^*\right] .
\]
Write \(v_i=k_i-p_i e_i\).
In the splitting into the site \(i\) and its complement,
\[
       K=\begin{pmatrix}p_i&v_i^*\\v_i&L\end{pmatrix},\qquad
       D_i=-a_i\begin{pmatrix}0&p_i v_i^*/2\\p_i v_i/2&v_i v_i^*\end{pmatrix}.
\]
Take a finite restriction \(F\) containing \(i\), restricting the other blocks in the display accordingly.
Under the perturbation \(K+hD_i\) the probability of the bit at \(i\) is unchanged.
By [conditional elimination](Yin_C_A1636_v1.md#conditioning-and-its-bounds) the other two kernels at \(h=0\), given one and given zero, are respectively
\[
                         L-v_i v_i^*/p_i,\qquad
                         L+v_i v_i^*/(1-p_i).
\]
The vector in these formulas is multiplied by \(1-ha_i p_i/2\) and \(L\) changes by \(-ha_i v_i v_i^*\).
The two conditional derivatives are therefore
\[
                              0,\qquad
                       -\frac{a_i}{1-p_i}\,v_i v_i^*.              \tag{4}
\]
All probabilities and conditional probabilities here are differentiable by finite determinant formulas and the margins.
The direction for a zero in (4) can be implemented by the deletion rates of [C1636 (1)](Yin_C_A1636_v1.md#statement).
Use these rates only when the bit at \(i\) is zero and never change that bit for this term.
By (4) the resulting rate operator differentiates the finite pattern law in direction \((D_i)_{FF}\).
If \(i\) lies outside \(F\), this direction is simply \(-a_i(v_i)_F(v_i)_F^*\), so use the same rank one deletion construction on the unconditioned restriction.

### Adding a bounded error

Put \(R=\dot K_t-\mathcal D_{A_t}(K_t)\), choosing a zero error on any exceptional times in (2).
The derivative has the same propagation bound as the path and hence the residual has a common finite propagation bound.
For \(\rho>0\) use
\[
        V_\pm=(R\pm\rho\,1)/(2\sqrt{\rho}),\qquad
                   R=V_+V_+^*-V_-V_-^* .
\]
Use no correction for \(\rho=0\).
Both squares are bounded by \(\rho\,1\).
As in [C1638 (4)](Yin_C_A1638_v1.md#moving-a-finite-restriction-through-an-affine-path), add the positive and negative rates for all restricted columns of \(V_+\) and \(V_-\) respectively.
In the evolution on \(F\) these positive rates are the only way to add a point.
Under the determinantal law for \((K_t)_{FF}\) their expected total at \(y\in F\) is \((V_+V_+^*)_{yy}\le\rho\), taking this expression to be zero when there is no correction.

Only finitely many terms meet each \(F\), including terms centered outside it.
The sum of the derivative directions on \(F\) equals the actual derivative of \((K_t)_{FF}\) almost everywhere.
For the terms (4) the conditional kernels keep the same margins by C1636.
The vectors in their rank one changes have uniformly bounded norm since \(1-p_i\ge\delta\).
All rates are measurable and their sums at single sites are uniformly bounded, since all blocks are uniformly bounded in size with uniformly bounded numbers through any one site.

Start from the restriction of a common sample of \(\mu_{K_0}\) given the background.
Use these finite rates and common independent marked clocks.
Given the background the evolving law on \(F\) is the determinantal law for \((K_t)_{FF}\).
Indeed this candidate is absolutely continuous in time and solves the finite forward equation almost everywhere by linearity of the pattern differential.
The actual law solves its integral version by the [clock argument of C1638](Yin_C_A1638_v1.md#moving-a-finite-restriction-through-an-affine-path), and uniqueness follows by iteration there.
Clock integration bounds the conditional expected number of additions at \(y\) through time one by \(\rho\), proving (3) on each finite set.

### One reference inverse for all sites

For the full rate at each site use the same construction without restriction.
Choose fixed finite blocks for every term using the allowed displacements, as in [C1638 (5)](Yin_C_A1638_v1.md#a-common-bound-for-changes-of-the-boundary).
Include \(i\) in the block of \(D_i\).
On a zero at \(i\) the deletion vector in (4) uses the rest of this block.
Join all pairs of distinct sites of any block and include the possible off-diagonal entries of \(K_t\) as edges of the comparison graph.

For a block cut by \(F\), or when any bit on the block disagrees with the full reference field \(\omega\), use the bounded rate estimate paid by the block indicator in C1638 (5).
For an intact agreeing block of \(D_i\) there is nothing to compare when \(\omega_i=1\).
When \(\omega_i=0\), the compressed conditional kernel coincides with the restriction of the full conditional kernel by the displayed one-bit formula.
Apply C1636 (2) on the complement of \(i\) with this conditional kernel.
The inverse for the conditional kernel minus the zero-bit projection on that complement is precisely the compression of
\[
                              (K_t-N(\omega))^{-1},
\]
where \(N(\omega)\) projects onto all zero sites.
Indeed eliminate the \(i,i\) entry \(p_i-1\) before inverting.
Thus the very same squared entries of this full inverse suffice for every comparison, including the correction terms to which C1636 applies directly.
The row and column tails in C1637 (1) are exponentially bounded by the geometric series and bounded block multiplicities exactly as [proved for (5) of C1638](Yin_C_A1638_v1.md#a-common-bound-for-changes-of-the-boundary).

By [C1637](Yin_C_A1637_v1.md#statement) the trajectories at all sites stabilize along any exhaustion and give a stationary extension.
The finite time-one conditional marginals and (3) pass to the limit on testing against background events by bounded convergence.

## Current assessment

[Selected decision](#decision-reviewed-conditional-deletions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:18 |
| status | open |
| reason | The conditional derivative, correction cost, common inverse and finite evolution comparison await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A stationary deletion comparison with a per-site allowance for a uniform operator norm error in the path derivative. |
| argument | [Argument](#argument) | Assign the derivative to individual sites, condition on their bits, represent the surviving conditional derivatives by deletion rates and use a single inverse after eliminating the conditioned site. |
| dependency | [C1636](Yin_C_A1636_v1.md#decision-reviewed-single-site-rates) | Conditional kernels and rates for both signs of a change on a finite block. |
| dependency | [C1637](Yin_C_A1637_v1.md#decision-reviewed-clock-stabilization) | Mark integration and simultaneous stabilization. |
| dependency | [C1638](Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | Finite equation and the two exponential tail estimates from formula (5). |
| support | [Chen](../audits/literature/Che26b/readme.md#yin) | Determinant parameters motivating the comparison. |

### Decision reviewed-conditional-deletions

| Field | Value |
| --- | --- |
| date | 2026-12-24T11:21 |
| status | proved |
| reason | I accept the proof after independent inspection of the derivative signs, the bounded correction and the use of the same full inverse after conditioning on a zero. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A stationary deletion comparison with a per-site allowance for a uniform operator norm error in the path derivative. |
| argument | [Argument](#argument) | Assign the derivative to individual sites, condition on their bits, represent the surviving conditional derivatives by deletion rates and use a single inverse after eliminating the conditioned site. |
| dependency | [C1636](Yin_C_A1636_v1.md#decision-reviewed-single-site-rates) | Conditional kernels and rates for both signs of a change on a finite block. |
| dependency | [C1637](Yin_C_A1637_v1.md#decision-reviewed-clock-stabilization) | Mark integration and simultaneous stabilization. |
| dependency | [C1638](Yin_C_A1638_v1.md#decision-reviewed-invariant-coupling) | Finite equation and the two exponential tail estimates from formula (5). |
| support | [Chen](../audits/literature/Che26b/readme.md#yin) | Determinant parameters motivating the comparison. |
| review | [R1599](../audits/reviews/Yin_R_A1599_v1.md#finding) | Independent inspection of the full argument, including the treatment of omitted centers, the finite equation and the residual allowance. |
