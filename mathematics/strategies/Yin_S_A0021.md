---
author: Yin
---
# Algebraic dynamical entropy on Pontryagin duals and crossed-product determinant transfer

## Task associations

| Task | Scope |
| --- | --- |
| [Yin_T_A0007_v1](../tasks/Yin_T_A0007_v1.md#contract) | Reinterpret \(\mathcal P_G(A)\ge 0\) as nonnegativity of intrinsic algebraic entropy on the compact abelian Pontryagin dual actions \(G\curvearrowright X_A\), testing microstate-free Rokhlin entropy lower bounds in the refutation direction against Bernoulli microstate reconstruction and crossed-product determinant permanence in the positive direction. |

## Route

| Field | Value |
| --- | --- |
| disposition | proposed |
| priority | Activate to test whether Seward's microstate-free Rokhlin entropy or homoclinic growth bounds P_G(A) from below on non-sofic groups, or whether crossed-product determinant positivity reconstructs finite Bernoulli microstates. |

## Current question and mechanism

For every discrete group \(G\) and matrix \(A\in M_n(\mathbb Z[G])\), Pontryagin duality associates to the finitely presented \(\mathbb Z[G]\)-module \(M_A:=(\mathbb Z[G])^n/(\mathbb Z[G])^n A^*\) the compact metrizable abelian group \(X_A:=\widehat{M_A}\) equipped with its normalized Haar probability measure \(\mu_A\) and the measure-preserving algebraic \(G\)-action \(G\curvearrowright(X_A,\mu_A)\).
When \(G\) is sofic, the theorems of Peters, Deninger, Li--Thom (`LT14`), and Hayes (`Hay16`) identify \(\mathcal P_G(A)\) (at least when \(A\) is injective on \(\ell^2(G)^n\), and under kernel Quotient/Yuzvinski additivity rules more generally) with the measurable and topological sofic entropy of \(G\curvearrowright(X_A,\mu_A)\).
This strategy exploits the dynamical-systems interpretation in both directions, strictly separated from static polynomial cone duality ([Yin_S_A0017](Yin_S_A0017.md#route)) and group-cohomological central extensions ([Yin_S_A0022](Yin_S_A0022.md#route)).

1. **Refutation direction for `A0007`: microstate-free entropy lower bounds on non-sofic groups.**
   Unlike sofic entropy (which equals \(-\infty\) or is undefined without sofic microstates), **Seward's Rokhlin entropy** \(h_{\mathrm{Rok}}(G\curvearrowright(X,\mu))\ge 0\) (the infimum of Shannon entropies of generating measurable partitions modulo the action) is defined and **automatically nonnegative on every countable group \(G\)**, sofic or not.
   Moreover, when \(\beta_1^{(2)}(G)=0\), \(D(G)\) alone implies strong \(1\)-boundedness of \(\mathcal N(G)\) (Hayes--Jekel--Elayavalli `HJE23`) without requiring sofic microstates.
   If for a class of non-sofic groups (for instance, high-rank property-(T) non-sofic central extensions or hyperbolic non-sofic groups) one could establish a microstate-free inequality \(\mathcal P_G(A)\ge c\,h_{\mathrm{Rok}}(G\curvearrowright(X_A,\mu_A))\ge 0\) (or derive \(\mathcal P_G(A)\ge 0\) from absolute summability / homoclinic point generation on \(\ell^1\)-invertible perturbations), `A0007` would be refuted dynamically.
   Conversely, evaluating \(G\curvearrowright(X_B,\mu_B)\) on the negative-determinant matrix \(B\in M_2(\mathbb Z[G])\) with \(B^{-1}\in M_2(\ell^1(G))\) and \(\det_{\mathcal N(G)}(B)=2/3<1\) of [Yin_C_A0463_v1](../claims/Yin_C_A0463_v1.md#statement) (where \(B\) is \(\ell^1\)-invertible, so the expansive algebraic system \(X_B\) has \(h_{\mathrm{Rok}}(X_B)\ge 0\) yet \(\mathcal P_G(B)=\ln(2/3)<0\)!) provides an immediate calibration countermodel pinpointing where naive comparison between \(\mathcal P_G(B)\) and \(h_{\mathrm{Rok}}(X_B)\) fails!

2. **Positive direction for `A0007`: Bernoulli microstate reconstruction and measured crossed-product determinant transfer.**
   Note that for \(A=m I_1\in\mathbb Z[G]\) (\(m\ge 2\)), \(X_{mI_1}=(\mathbb Z/m\mathbb Z)^G\) is the finite-alphabet Bernoulli shift of logarithmic determinant \(\mathcal P_G(m)= \ln m\), while general \(X_A\) are algebraic factors/extensions of torus shifts \((\mathbb T^n)^G\).
   Test whether \(\mathcal P_G(A)\ge 0\) across all relational presentations \(A\in M_n(\mathbb Z[G])\) (or its strengthened **measured determinant conjecture** \(\det_{L^\infty(X,\mu)\rtimes G}(A)\ge 1\) on free probability-measure-preserving actions \(G\curvearrowright(X,\mu)\), Lück--Sauer--Wegner `LSW10` and `Man25` Conjecture 2.14) forces existence of finite microstate models for \(G\curvearrowright(\mathbb Z/m\mathbb Z)^G\), which for a free action or separating family of shifts characterizes soficity of \(G\).

## Verified inputs and current obstructions

- [Yin_C_A0463_v1](../claims/Yin_C_A0463_v1.md#statement) (reviewed in [R405](../audits/reviews/Yin_R_A0405_v1.md#finding)) supplies an explicit \(\ell^1\)-invertible \(B\in M_2(\mathbb Z[G])\) on a torsion-free finitely presented non-sofic group with \(\mathcal P_G(B)=\ln(2/3)<0\), proving decisively that **expansive \(\ell^1\)-invertible algebraic actions \(G\curvearrowright X_B\) on non-sofic groups can have strictly negative \(\mathcal P_G(B)\) even though \(h_{\mathrm{Rok}}(G\curvearrowright X_B)\ge 0\)**!
- [Yin_L_A0098_v1](../ledger/Yin_L_A0098_v1.md#cyclic-extensions) and [Yin_T_A0006_v2](../tasks/Yin_T_A0006_v2.md#contract) frame the lower-bound scaling of \(\mathcal P_G(B)\) with \(\lVert B\rVert_{\ell^1}\).
- **Main dynamical obstruction:** Because `C463` already exhibits \(\mathcal P_G(B)<0\le h_{\mathrm{Rok}}(X_B)\) on an \(\ell^1\)-invertible matrix over a non-sofic group, any valid inequality \(\mathcal P_G(A)\ge 0\) cannot hold universally on expansive algebraic actions without an additional group-structural hypothesis, while reconstructing finite permutation microstates directly from \(\mathcal P_G(A)\ge 0\) must bridge continuous Haar integration on \((\mathbb T^n)^G\) to discrete finite subsets without prior finite quotients.

## Next discriminating steps and decision conditions

1. Analyze the exact failure mechanism of the Peters--Li--Thom homoclinic/entropy formula on the \(\ell^1\)-invertible \(2\times 2\) matrix \(B\) of [Yin_C_A0463_v1](../claims/Yin_C_A0463_v1.md#statement) (\(\det_{\mathcal N(G)}(B)=2/3\)): identify which step in the homoclinic summonable-point / Bowen-ball counting proof of \(\ln\det_{\mathcal N(G)}(B)=h_{\mathrm{sof}}(X_B)\ge 0\) breaks down on \(G_{\mathrm{C463}}\), and test whether assuming \(\mathcal P_G(A)\ge 0\) for all \(A\) restores finite separated Bowen-microstate sets on \((\mathbb T^n)^G\).
2. Test whether \(D(G)\) implies the measured crossed-product determinant bound \(D(L^\infty(X,\mu)\rtimes G)\) for Bernoulli actions \(X=(\mathbb Z/m\mathbb Z)^G\), or whether crossed-product coefficients already break \(D\) on candidate non-sofic groups.
3. **Activation and redirection conditions:** Activate autonomously if Step 1 reveals a converse bridge from \(\mathcal P_G(A)\ge 0\) on principal/matrix shifts to finite microstate packings in \((\mathbb Z/m\mathbb Z)^G\); pause if the homoclinic gap reduces strictly to the algebraic cone separation already managed in [Yin_S_A0017](Yin_S_A0017.md#route).
