---
author: Yin
---

# Radial Brown mass and degenerate spectral disks for zero pseudo-covariance pencils

## Revision overview and proof-version status

Record kind: revised complete proof version of [Yin_C_F0170_v1](Yin_C_F0170_v1.md#statement) with unchanged mathematical statement and hypotheses.
Date: 2026-12-11.
Goal: [Yin_T_F0008](../tasks/Yin_T_F0008_v1.md#yin_t_f0008).
This version preserves [Yin_C_F0170_v1](Yin_C_F0170_v1.md) untouched as historical alternative support, and retains the reviewed `v1` decision in `Current assessment` until this candidate proof passes isolated independent review.
The proof-version transition is recorded in the [affine proof-simplification ledger](../ledger/Yin_L_F0079_v3.md).

Compared with [Yin_C_F0170_v1](Yin_C_F0170_v1.md), this version removes the duplicate Stein-equation, Neumann-series and completely-positive-norm derivation of the centered spectral disk \(\sigma(T)=\{|z|^2\le r(\eta)\}\) in Section 4 by specializing the general \(\rho=0\) affine spectral region and exterior potential already proved independently in [Yin_C_F0171_v2](Yin_C_F0171_v2.md#2-explicit-spectral-regions-and-exterior-potential-when-rho0) to \(a_0=0\), and derives the finite-regularization normalization bound directly from the positive critical-point block of [Yin_C_F0126_v2](Yin_C_F0126_v2.md#argument).

## Statement

Let \((M,\tau)\) be a finite von Neumann algebra with faithful normal tracial state, and let \(s_1,\ldots,s_n\in M\) be freely independent standard semicircular elements, allowing \(n=0\).
Let \(a_1,\ldots,a_n\in M_m(\mathbb C)\) be arbitrary complex coefficient matrices such that the centered pencil
\[
 T:=\sum_{j=1}^n a_j\otimes s_j\in M_m(M)
\]
has vanishing pseudo-covariance,
\[
 \eta(X):=\sum_{j=1}^n a_jXa_j^*,\qquad
 \rho(X):=\sum_{j=1}^n a_jXa_j=0\qquad\text{for all }X\in M_m(\mathbb C),
\]
with \(\varphi:=\operatorname{tr}_m\otimes\tau\), \(\operatorname{tr}_m:=\operatorname{Tr}/m\) and \(E:=\operatorname{id}_{M_m(\mathbb C)}\otimes\tau\); no irreducibility, flatness, invertibility or positive-capacity hypothesis is imposed on \(\eta\).
Then:

1. The logarithmic potential \(u(z):=\log\Delta_\varphi(T-zI_m)\) depends only on \(s=|z|^2\) via \(u(z)=f(|z|^2)\), where
\[
 f(s)=\frac1{2m}\inf_{R>0}\bigl\{\log\det H_R-\log\det R-m+s\operatorname{Tr}(H_R^{-1}R)\bigr\},
 \qquad H_R:=I_m+\eta(R),
 \tag{1}
\]
is finite, continuously differentiable, nondecreasing and concave on \((0,\infty)\).
2. The Brown measure \(\mu_T\) is rotation invariant, carries no mass on any circle of positive radius, and has radial distribution function \(F(s):=\mu_T(\{w:|w|^2\le s\})=2sf'(s)\) (\(s>0\)) which is locally Lipschitz on \((0,\infty)\) with \(F(s)/s\) nonincreasing; writing \(\alpha:=\mu_T(\{0\})=\lim_{s\downarrow 0}F(s)\), one has
\[
 \mu_T=\alpha\delta_0+\frac1\pi F'(|z|^2)\,d^2z,\qquad
 0\le\frac1\pi F'(|z|^2)\le\frac{F(|z|^2)}{\pi|z|^2}\le\frac1{\pi|z|^2}
 \qquad\text{a.e. }z\ne 0,
 \tag{2}
\]
and every disk of positive radius carries positive Brown mass (so \(0\in\operatorname{supp}\mu_T\)).
If in addition \(\operatorname{cap}(\eta)>0\), then \(\alpha=0\) and \(\mu_T\ll d^2z\) on all of \(\mathbb C\).
3. For every \(s>0\) and \(\varepsilon>0\), the unique regularized minimizer \(R_\varepsilon(s):=E[((T-zI_m)^*(T-zI_m)+\varepsilon^2 I_m)^{-1}]\) depends only on \(s=|z|^2\), and
\[
 F(s)=\frac{s}{m}\lim_{\varepsilon\downarrow 0}\operatorname{Tr}\bigl((I_m+\eta(R_\varepsilon(s)))^{-1}R_\varepsilon(s)\bigr).
 \tag{3}
\]
4. The full operator spectrum is the closed disk
\[
 \sigma(T)=\{z\in\mathbb C:|z|^2\le r(\eta)\},
 \tag{4}
\]
with \(f(s)=\frac12\log s\) and \(F(s)=1\) for all \(s>r(\eta)\).

No equality between \(\operatorname{supp}\mu_T\) and the full disk \(\sigma(T)\), no monotonicity of the pointwise density \(F'(s)/\pi\), no finite density bound at zero and no convergence rate in (3) are asserted.

## Proof dependencies and inputs

The proof uses four direct inputs (with no dependency cycle, as [Yin_C_F0171_v2](Yin_C_F0171_v2.md) does not depend on `Yin_C_F0170`):

- [Yin_C_F0126_v2](Yin_C_F0126_v2.md#argument) for the unregularized and regularized variational formulas, the inner solve and the positive critical-point matrix \(P_\varepsilon\).
- [Yin_C_F0123](Yin_C_F0123_v1.md#brown-measure-and-the-local-source-boundary) for the compactly supported Brown logarithmic potential representation and normalization.
- [Yin_C_F0172](Yin_C_F0172_v1.md#2-positive-covariance-capacity-excludes-every-brown-atom-for-every-mean) for removal of the origin atom when \(\operatorname{cap}(\eta)>0\).
- [Yin_C_F0171_v2](Yin_C_F0171_v2.md#2-explicit-spectral-regions-and-exterior-potential-when-rho0) for the general \(\rho=0\) affine spectral region and exterior potential specialized at \(a_0=0\).

## Argument

### 1. Concave radial envelope and potential representation

For \(R>0\), put \(H_R:=I_m+\eta(R)\), \(A(R):=\log\det H_R-\log\det R-m\), and \(B(R):=\operatorname{Tr}(H_R^{-1}R)>0\).
Since \(\rho=0\), the inner equation \(H_RZR^{-1}+\rho(Z^*)=-zI_m\) of [Yin_C_F0126_v2](Yin_C_F0126_v2.md#statement) has the explicit solution \(Z_R=-zH_R^{-1}R\), giving \(\operatorname{Re}\operatorname{Tr}((-zI_m)^*Z_R)=|z|^2B(R)\).
Thus \(u(z)=f(|z|^2)\) with \(f(s)=\frac{1}{2m}\inf_{R>0}\{A(R)+sB(R)\}\), proving (1).
As an infimum of affine functions of \(s\) with positive slopes, \(f\) is nondecreasing and concave on \((0,\infty)\).

By [Yin_C_F0123](Yin_C_F0123_v1.md#brown-measure-and-the-local-source-boundary), \(\mu_T=\frac{1}{2\pi}\Delta_z u\) is a compactly supported probability measure with \(u(z)=\int\log|z-w|\,d\mu_T(w)\).
Radiality of \(u\) makes \(\mu_T\) rotation invariant.
Let \(\nu:=(w\mapsto|w|^2)_\#\mu_T\).
Using the angular average \((2\pi)^{-1}\int_0^{2\pi}\log|r-te^{i\theta}|\,d\theta=\log\max\{r,t\}\) (proved by factoring out the larger radius and expanding the convergent logarithmic Fourier series, and by an integrable limit when \(r=t\)), compactness bounds the positive part while this identity bounds the integrated negative part, so Fubini's theorem yields finiteness for every \(s>0\) and
\[
 f(s)=\frac12\int_{[0,\infty)}\log\max\{s,t\}\,d\nu(t)
 \qquad (s>0).
 \tag{5}
\]

### 2. Radial mass, absence of circle singularities and density bounds

For \(s>0\), let \(F(s):=\nu([0,s])=\mu_T(\{w:|w|^2\le s\})\).
Differentiating (5) from the left and right gives
\[
 f'_-(s)=\frac{\nu([0,s))}{2s},\qquad
 f'_+(s)=\frac{\nu([0,s])}{2s}.
\]
Concavity gives \(f'_-(s)\ge f'_+(s)\), while monotonicity of \(\nu\) gives the reverse inequality.
Therefore \(\nu(\{s\})=0\) for every \(s>0\), \(f\in C^1((0,\infty))\), \(F(s)=2sf'(s)\), and \(F(s)/s=2f'(s)\) is nonincreasing on \((0,\infty)\).
In particular, \(\mu_T\) has no mass on any circle of positive radius.

For \(0<s_1<s_2\), monotonicity of \(F(s)/s\) yields
\[
 0\le F(s_2)-F(s_1)
   =s_2\frac{F(s_2)}{s_2}-s_1\frac{F(s_1)}{s_1}
   \le(s_2-s_1)\frac{F(s_1)}{s_1}
   \le\frac{s_2-s_1}{s_1}.
\]
Thus \(F\) is locally Lipschitz on \((0,\infty)\), hence locally absolutely continuous with \(0\le F'(s)\le F(s)/s\le 1/s\) almost everywhere.
Using polar coordinates \(d^2z=\frac12\,ds\,d\theta\) and \(\alpha:=\mu_T(\{0\})=\lim_{s\downarrow 0}F(s)\) yields (2).
Every disk of positive radius carries positive Brown mass: if \(F(s_0)=0\) for some \(s_0>0\), then \(0\le F(s)/s\le F(s_0)/s_0=0\) for all \(s\ge s_0\), contradicting \(\lim_{s\to\infty}F(s)=1\); hence \(0\in\operatorname{supp}\mu_T\).
If \(\operatorname{cap}(\eta)>0\), [Yin_C_F0172](Yin_C_F0172_v1.md#2-positive-covariance-capacity-excludes-every-brown-atom-for-every-mean) shows \(u(0)>-\infty\) and hence \(\alpha=0\), so (2) implies \(\mu_T\ll d^2z\) on all of \(\mathbb C\).

Note that monotonicity of \(F(s)/s\) does not imply monotonicity of the pointwise density \(F'(s)/\pi\): the abstract radial distribution \(F(s)=0.4s\) on \([0,1]\), \(0.3+0.1s\) on \([1,2]\), \(0.1+0.2s\) on \([2,4.5]\), \(1\) on \([4.5,\infty)\) has \(F(s)/s\) nonincreasing while \(F'\) increases at \(s=2\).

### 3. Radial mass from regularized minimizers

For \(\varepsilon>0\), write \(f_\varepsilon(s):=\log\Delta_\varepsilon(T-zI_m)\) (\(s=|z|^2\)).
By [Yin_C_F0126_v2](Yin_C_F0126_v2.md#rescaling-to-remove-regularization-ms24-recovery-and-bounded-inverse-attainment),
\[
 f_\varepsilon(s)
   =\frac1{2m}\min_{Q>0}\bigl\{\log\det C_Q-\log\det Q+\operatorname{Tr}Q-m+s\operatorname{Tr}(C_Q^{-1}Q)\bigr\},
 \qquad C_Q:=\varepsilon^2 I_m+\eta(Q),
\]
with unique minimizer \(Q_\varepsilon(s)=\varepsilon^2 R_\varepsilon(s)\), where \(R_\varepsilon(s)=E[((T-zI_m)^*(T-zI_m)+\varepsilon^2 I_m)^{-1}]\) depends only on \(s\) by uniqueness.
Uniform coercivity on compact \(s\)-intervals and uniqueness justify the envelope derivative (or direct differentiation of the smooth minimizer along \(z=\sqrt s\)), giving
\[
 f'_\varepsilon(s)
   =\frac1{2m}\operatorname{Tr}\bigl(C_{Q_\varepsilon}^{-1}Q_\varepsilon\bigr)
   =\frac1{2m}\operatorname{Tr}\bigl((I_m+\eta(R_\varepsilon(s)))^{-1}R_\varepsilon(s)\bigr).
\]
(As an additional normalization check, the strict positivity \(P_\varepsilon=C_{Q_\varepsilon}^{-1}-Y_\varepsilon Q_\varepsilon^{-1}Y_\varepsilon^*>0\) from [Yin_C_F0126_v2](Yin_C_F0126_v2.md#argument) at \(Y_\varepsilon=-zC_{Q_\varepsilon}^{-1}Q_\varepsilon\) reads \(C_{Q_\varepsilon}^{-1}-sC_{Q_\varepsilon}^{-1}Q_\varepsilon C_{Q_\varepsilon}^{-1}>0\), showing \(0<\frac{s}{m}\operatorname{Tr}(C_{Q_\varepsilon}^{-1}Q_\varepsilon)<1\) for every \(s>0\).)
Because each \(f_\varepsilon\) is concave, \(f_\varepsilon\downarrow f\) pointwise as \(\varepsilon\downarrow 0\), and \(f\) is differentiable at every \(s>0\), bounding \(f'_\varepsilon(s)\) between left and right secant slopes at a fixed increment, letting \(\varepsilon\downarrow 0\), and then letting the increment tend to \(0\) gives \(f'_\varepsilon(s)\to f'(s)\).
Since \(F(s)=2sf'(s)\), this proves (3).

### 4. Exact centered spectrum by specialization of `Yin_C_F0171_v2`

Apply [Yin_C_F0171_v2](Yin_C_F0171_v2.md#2-explicit-spectral-regions-and-exterior-potential-when-rho0) (whose proof uses only `Yin_C_F0126_v2` and `Yin_C_F0127_v4` and is independent of `Yin_C_F0170`) with \(a_0=0\) and \(\rho=0\).
Then \(a_z=-zI_m\) and \(\sigma(a_0)=\{0\}\), while for \(z\ne 0\) the map \(X\mapsto a_z^{-1}\eta(X)a_z^{-*}\) is simply \(|z|^{-2}\eta\), which has spectral radius \(|z|^{-2}r(\eta)\).
Equation (3) of [Yin_C_F0171_v2](Yin_C_F0171_v2.md#2-explicit-spectral-regions-and-exterior-potential-when-rho0) therefore immediately yields
\[
 \sigma(T)=\{0\}\cup\bigl\{z\ne 0:|z|^{-2}r(\eta)\ge 1\bigr\}=\{z\in\mathbb C:|z|^2\le r(\eta)\},
\]
proving (4) (including \(r(\eta)=0\), where \(\sigma(T)=\{0\}\) and \(\mu_T=\delta_0\)).
Furthermore, equation (4a) of [Yin_C_F0171_v2](Yin_C_F0171_v2.md#2-explicit-spectral-regions-and-exterior-potential-when-rho0) gives \(f(s)=u(z)=\frac1m\log|\det(-zI_m)|=\frac12\log s\) for every \(s=|z|^2>r(\eta)\), hence \(F(s)=2sf'(s)=1\) for all \(s>r(\eta)\).

### 5. Elementary checks and bounded literature comparison

For a scalar circular variable of variance \(v>0\) (\(\eta(R)=vR\)), setting \(t:=v+R^{-1}>v\) in (1) gives \(f(s)=\frac12\inf_{t>v}\{\log t-1+s/t\}\), which equals \(\frac12(\log v-1+s/v)\) for \(0\le s\le v\) and \(\frac12\log s\) for \(s\ge v\), recovering \(F(s)=\min\{s/v,1\}\).
When \(\eta=0\), \(T=0\) gives \(f(s)=\frac12\log s\) and \(\mu_T=\delta_0\); more generally \(T=\operatorname{diag}(c,0)\) yields half the standard circular law plus \(\frac12\delta_0\), showing that \(\alpha>0\) must be allowed when \(\operatorname{cap}(\eta)=0\).

The [AK20 source reading](../audits/literature/AK20/Yin_U001.md#ak20-u001) records the targeted primary-source check of Alt and Kr\"uger, *Inhomogeneous Circular Law for Correlated Matrices*, arXiv:2005.13533 (2021-02-25), Proposition 2.9 and Theorem 2.5 (p. 8), which establish analyticity and two-sided positive density bounds inside the disk under two-sided flatness \(c\operatorname{tr}_m(R)I_m\le\eta(R)\le C\operatorname{tr}_m(R)I_m\); that article is a related-work comparison under stronger hypotheses and is not a proof dependency here.

## Scope and review boundary

This revision proves the exact same radial envelope, cumulative-mass formulas, absence of non-origin singularities, density bounds, positive-capacity planar absolute continuity, regularized-minimizer slope reconstruction and degenerate spectral disk as [Yin_C_F0170_v1](Yin_C_F0170_v1.md), while replacing the duplicate Section 4 spectral-disk proof by direct specialization of [Yin_C_F0171_v2](Yin_C_F0171_v2.md#2-explicit-spectral-regions-and-exterior-potential-when-rho0) and deriving the optional finite-regularization check directly from [Yin_C_F0126_v2](Yin_C_F0126_v2.md#argument).
No equality between \(\operatorname{supp}\mu_T\) and \(\sigma(T)\) or convergence rate is claimed.
The reviewed `v1` assessment remains selected from [Yin_C_F0170_v1](Yin_C_F0170_v1.md#decision-adopted-retained-proof) until this revised proof passes isolated independent review.

## Current assessment
[Selected decision](#decision-isolated-review-v2-20261211)

## Assessment history

Prior decisions are retained in [Yin_C_F0170_v1](Yin_C_F0170_v1.md#assessment-history).

### Decision isolated-review-v2-20261211

| Field | Value |
| --- | --- |
| date | 2026-12-11T18:08 |
| status | proved |
| reason | Adopt the independently reviewed simplified proof in Yin_C_F0170_v2 specializing the independently proved rho=0 spectral region and exterior potential of Yin_C_F0171_v2 at a_0=0 and using P_epsilon>0 from Yin_C_F0126_v2; all four parts of the statement and all non-assertions are unchanged, and Yin_C_F0170_v1 remains preserved as historical alternative support. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exact statement](#statement) | Exact four-part statement for centered zero-pseudo-covariance pencils: concave radial envelope, radial distribution function and density bounds, regularized-minimizer slope reconstruction and exact spectral disk. |
| argument | [Radial envelope, regularized-slope and Yin_C_F0171_v2 specialization proof](#argument) | Complete revised proof across Sections 1-5, including acyclic specialization of Yin_C_F0171_v2 Section 2 at a_0=0 in Section 4 and direct P_epsilon>0 normalization check from Yin_C_F0126_v2 in Section 3. |
| dependency | [Yin_C_F0126_v2 general formula](Yin_C_F0126_v2.md#argument) | Unregularized and regularized variational formulas, inner solve and strict positivity of P_epsilon. |
| dependency | [Yin_C_F0123 Brown measure boundary](Yin_C_F0123_v1.md#brown-measure-and-the-local-source-boundary) | Compactly supported Brown logarithmic potential representation and normalization. |
| dependency | [Yin_C_F0172 positive-capacity atomlessness](Yin_C_F0172_v1.md#2-positive-covariance-capacity-excludes-every-brown-atom-for-every-mean) | Removal of the origin atom when cap(eta)>0. |
| dependency | [Yin_C_F0171_v2 rho=0 spectral region](Yin_C_F0171_v2.md#2-explicit-spectral-regions-and-exterior-potential-when-rho0) | General affine rho=0 spectral region and exterior potential specialized to a_0=0 (acyclic dependency). |
| review | [Isolated v2 whole-proof finding](../audits/reviews/Yin_R_F0392_v3.md#c-f0170-v2-finding) | Complete isolated independent mathematical review of Yin_C_F0170_v2 and its direct interfaces performed at 2026-12-11T18:03 UTC. |

