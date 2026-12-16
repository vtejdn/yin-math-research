---
author: Yin
---

# Signed logarithmic-potential entropy, Gaussian-covariance duality, and amortized linear-pencil bounds

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) | Decide individual determinant-class finiteness $\mathcal P_G(B)>-\infty$, fixed-size complexity bounds, and the generator linear-pencil specific potential-entropy rate $h_{\mathrm{pot}}(G;S)>-\infty$ across discrete and torsion-free groups via Gaussian-covariance duality, planar and torus subharmonic Riesz bounds, and amortized submodular heights. |
| [Yin_T_A0001_v1](../tasks/Yin_T_A0001_v1.md#contract) | Supply or refute microstate-free and sign-free $-C_{G,S} k$ linear-pencil logarithmic lower bounds and graph-of-groups permanence feeding complex rank continuity (C726) and algebraic-to-complex coefficient transfer (S24) on torsion-free groups. |
| [Yin_T_A0004_v1](../tasks/Yin_T_A0004_v1.md#contract) | Test $h_{\mathrm{pot}}(G;S)>-\infty$ and local subharmonic Riesz-mass bounds on the universal finitely presented torsion-free group $U$ and on the representation-trivial torsion-free group $V_*$ (C561). |

## Route

| Field | Value |
| --- | --- |
| disposition | active |
| priority | Test the least linear loss on boundedly invertible pencils using C773, look for a low-cost computation of the losses in C480 using C769, and determine whether a positive finite loss passes to free products. |

## Feedback and lineage

| Relation | Source | Scope |
| --- | --- | --- |
| feedback | [Yin_S_A0024](Yin_S_A0024.md#route) | Supplies the target linear-pencil bound $\mathcal P_G\ge -Ck$ needed by C726 for tracial-limit complex rank convergence and $\mathrm{DC}_{\overline{\mathbb Q}}(G)$ without requiring $D(G)$. |
| feedback | [Yin_S_A0035](Yin_S_A0035.md#route) | Complements positive-time free-Itô liberation smoothing on $[t_0,\infty)$ with static variational, subharmonic, and arithmetic bounds at $t=0$ where Fack--Kosaki singular-number perturbation blocks pure norm continuity. |
| feedback | [Yin_S_A0041](Yin_S_A0041.md#route) | Generalizes the C676 nonnegative submodular height characterization of $D(G)$ to amortized heights carrying a per-coordinate deficit rate on groups where $D(G)$ fails or is unknown. |
| feedback | [Yin_S_A0042](Yin_S_A0042.md#route) | Tests whether one can extend the C691 free-sum variational saddle point and C736 scalar-coefficient-independent graph-of-groups bound beyond $D$-positive vertex groups. |

## Current question and mechanism

For a finite symmetric generating set \(S\) consider the least \(\kappa\in[0,\infty]\) such that
\[
  \mathcal P_G\left(A_0+\sum_{g\in S}A_g g\right)\ge-\kappa k
            \qquad(A_0,A_g\in M_k(\mathbb Z),\ k\ge1).
\]
Here \(\mathcal P\) integrates the logarithm over the positive singular values with the summed trace.
The specific rate \(h_{\mathrm{pot}}(G;S)\) is \(-\kappa\).
The value zero is the determinant sign condition.
Finiteness of \(\kappa\) implies individual determinant class and supplies the fixed-tuple bound used for complex rank convergence in [C726](../claims/Yin_C_A0726_v1.md#decision-reviewed-tracial-limits).
The complexity bounds in [A0006](../tasks/Yin_T_A0006_v2.md#contract) allow dependence on the coefficient norm and need not give this estimate.

### Counting the translations used in a computation

In [C769](../claims/Yin_C_A0769_v1.md#decision-reviewed-pencil-height) and [R721](../audits/reviews/Yin_R_A0721_v1.md#finding), \(c_S(T)\) counts the least total width of square pencils applied in a linear computation of \(T\).
Integral scalar operations and copying are free.
The same \(\kappa\) works in \(\mathcal P_G(T)\ge-\kappa c_S(T)\) for all rectangular integral group matrices.
There is an equivalent submodular height inequality on subspaces defined over the actual rational-coefficient regular closure.
It charges the computation on the full space, even if its input is restricted to a small subspace.
The proof repeats the computation on a chain to control the endpoint subspaces.
An arbitrary shear need not preserve the omitted-zero logarithm of a singular matrix.

### Passing to bounded inverses

By [C773](../claims/Yin_C_A0773_v1.md#decision-reviewed-invertible-limit) and [R725](../audits/reviews/Yin_R_A0725_v1.md#finding), a bound on boundedly invertible pencils after adjoining two free generators gives the same bound on all original pencils.
The construction detects a small spectral subspace by free rows at one end of the chain.
There is no common bound on the inverse norms.
For all groups and separately for torsion-free groups, a uniform bound \(-C\|T\|_{\ell^1}\) is equivalent up to constants to a bound \(-C'k\) on boundedly invertible matrices with absolute coefficient sum at most three in each row and column.

### A pair of elements in a fixed group

By [C774](../claims/Yin_C_A0774_v1.md#decision-reviewed-uniform-tests) and [R726](../audits/reviews/Yin_R_A0726_v1.md#finding), finiteness of the rate for each marking in the class is equivalent to a uniform linear lower bound on the tests
\[
   A+xP+yQ,\qquad \det(A+XP+YQ)=\pm X^iY^j .
\]
Here \(A\) is integral scalar, \(P,Q\) are disjoint diagonal projections, \(X,Y\) commute and the group matrix has a bounded inverse.
The pair \(x,y\) ranges over one fixed finitely presented group of [C561](../claims/Yin_C_A0561_v1.md#the-two-universal-groups) for the chosen class.
In the torsion-free case one may instead take \(x=b,\ y=s^{-l}bs^l\) in [C413](../claims/Yin_C_A0413_v1.md#an-orbit-with-prescribed-odd-distances), with a common constant for all positive odd \(l\).
A bound using the lengths of the two elements in the ambient generators may still grow with \(l\).
For a disproof it suffices to make the negative logarithm grow faster than the number of translations weighted by the logarithms of their inverse frequencies, as in C774 (2).
The separate linear coefficient bound needs only three-term rows and columns over the fixed group with unimodular augmentation, allowing arbitrary labels.

### The cost of individual translations

In the fixed finitely presented torsion-free group of [C782](../claims/Yin_C_A0782_v1.md#decision-reviewed-logarithmic-loss), reviewed in [R734](../audits/reviews/Yin_R_A0734_v1.md#finding), boundedly invertible integral matrices of size \(k\) have \(-\mathcal P\asymp k\log k\) and a computation with \(O(k)\) translations.
The largest frequency of any one translated label is \(O(k^{1/3})\).
Every weight \(o(\log t)\) on the inverse frequency ratio \(t\) fails in C774 (2).
The logarithmic cost is optimal up to constants for this example if all translations are applied directly to integral scalar combinations of the original inputs.
A computation composing translations could cost less.
Neither coefficient norm nor matrix size is fixed in this example.

### Keeping the coefficient norm fixed

For every finite list of integral word matrices, [C781](../claims/Yin_C_A0781_v1.md#decision-reviewed-fixed-sparse) and [R732](../audits/reviews/Yin_R_A0732_v1.md#finding) preserve the closure of the simultaneous nullity and logarithm values on one fixed two-generator group \(J_0\) for all groups and \(J_1\) for torsion-free groups.
Here the word variables range over all tuples in the fixed group.
One can require any finite pattern of distinct labels, so the infima for fixed size and coefficient norm are unchanged.
This preserves the complexity question including a possible infimum of \(-\infty\).
It gives no individual matrix attaining such an infimum.

## Inputs and obstructions

[C462](../claims/Yin_C_A0462_v1.md#statement) gives arbitrarily negative logarithms at fixed size while the coefficients or group support change.
On the universal finitely presented torsion-free group \(U\), [C480](../claims/Yin_C_A0480_v1.md#statement) gives \(\mathcal P_U(A_N)\le-k_NN/4\) with \(N^2<k_N\le N^{1242}\) and \(\|A_N\|_{\ell^1}\le N^{10000}\).
A computation of cost \(o(k_N N)\) on fixed generators would force \(\kappa=\infty\).
A larger cost for one implementation gives no lower bound on the least cost.
The free product estimate in [C736](../claims/Yin_C_A0736_v1.md#statement) uses the sign hypothesis on the vertex groups.
The height above does not supply invariance under arbitrary translations when \(\kappa>0\).

## Next step and decision conditions

1. In C782 test whether one set of group labels can serve several primes at once.
   Compare the logarithm of their product with the full cost of the integral corrections on the lines, including translations with different labels at different primes.
2. In the [free sum argument](../claims/Yin_C_A0691_v1.md#statement), bound the cost of intermediate subspaces without charging again for every refinement.
   Test whether the estimate can depend on the dimension on which a translation acts.
3. For an individual injective integral Gram matrix \(A\) as in [C461](../claims/Yin_C_A0461_v1.md#decision-reviewed-uniform-nullities), test bounded positive invertible covariances \(C\) with \(\operatorname{Tr}_G(AC)=k\).
   Trace concavity gives \(\mathcal P_G(A)\le-\operatorname{Tr}_G\log C\), with equality in the infimum by normalizing \((A+\varepsilon I)^{-1}\) and letting \(\varepsilon\downarrow0\).
   A sequence with unbounded log volume for this same \(A\) proves individual divergence.
   Disk averages of the planar logarithmic potential alone do not bound a value at an arithmetic point, and a sequence of finite losses per coordinate tending to infinity need not give a single divergent integral.
   For the [central torus test](Yin_S_A0036.md#a-derivative-detecting-the-finite-characters), distinguish the value at zero from the slope there.
