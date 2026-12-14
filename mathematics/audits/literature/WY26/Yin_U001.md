---
author: Yin
---

# Main results of Wei and Yin on matrix approximation of free SDEs

<a id="wy26-u001"></a>

The [public preprint WY26, arXiv:2612.18397v1](https://arxiv.org/abs/2612.18397v1) (margin date 11 December 2026, title-page date 14 December 2026) has [36 pages](../../../literature/pdf/WY26.pdf#page=1) with one-to-one printed and PDF pagination.
The main agent for Yin inspected the full PDF on 14 December 2026 to record the setting, hypotheses, main results and proof architecture.

## Setting and hypotheses

In [Section 1.1, pp. 2–3](../../../literature/pdf/WY26.pdf#page=2), the authors study the \(N\times N\) Hermitian matrix stochastic differential equation
\[
dX_t^{(N)} = \alpha(X_t^{(N)})\,dt + \sum_{i=1}^{\ell}\beta_i(X_t^{(N)})\,dW_t^{(N)}\,\gamma_i(X_t^{(N)})
\]
driven by a normalized GUE Brownian motion \(W_t^{(N)}\) together with the limiting free stochastic differential equation
\[
x_t = x_0 + \int_0^t \alpha(x_s)\,ds + \sum_{i=1}^{\ell}\int_0^t \beta_i(x_s)\,dw_s\,\gamma_i(x_s)
\]
driven by a free Brownian motion \(w\) in a tracial von Neumann algebra \((\mathcal{A},\tau)\).
Here \(\alpha,\beta_i,\gamma_i:\mathbb{R}\to\mathbb{R}\) act by functional calculus, \(k(u,v)=\sum_{i=1}^{\ell}\beta_i(u)\gamma_i(v)\) is the diffusion kernel, and \(\mu_t^{(N)}\) denotes the empirical spectral distribution of \(X_t^{(N)}\).

The standing hypotheses in [Sections 1.2–1.4, pp. 3–4, 7, 9](../../../literature/pdf/WY26.pdf#page=3) are:
- **A-1**: \(\alpha,\beta_i,\gamma_i:\mathbb{R}\to\mathbb{R}\) are locally Lipschitz.
- **A-2**: \(k(u,v)=k(v,u)\) (preserving self-adjointness) and \(0\le k(u,v)^2\le K(1+u^2+v^2)\) for a constant \(K\ge 0\) independent of \(u,v,N\).
- **A-3**: \(u\alpha(u)\le c_\alpha(1+u^2)\) for some \(c_\alpha\ge 0\), which is a one-sided drift growth condition weaker than linear growth and without requiring monotonicity.
- **A-4**: \(\alpha,\beta_i,\gamma_i\) are locally operator Lipschitz on self-adjoint operators, which implies A-1.
- **I-1**: \(U_1:=\sup_N\mathbb{E}\bigl[\frac{1}{N}\operatorname{tr}|X_0^{(N)}|^2\bigr]<\infty\).
- **I-2**: the initial matrices \(X_0^{(N)}\) are deterministic and converge strongly to \(x_0\).

## Global well-posedness and uniform bounds

[Theorem 1.4, p. 5](../../../literature/pdf/WY26.pdf#page=5) (proved in [Section 2.2, pp. 12–13](../../../literature/pdf/WY26.pdf#page=12)) establishes that under A-1–A-3 the free SDE has a unique global self-adjoint solution with \(\sup_{0\le t\le T}\|x_t\|<\infty\) for every \(T<\infty\).
The proof applies the traced functional free Itô formula to \(u^{2p}\) and bounds the even moments \(m_{2p}(t)\le \mathrm{Cat}_p S(t)^p\) inductively via the Catalan convolution identity of Lemma 2.1, yielding \(\|x_t\|\le 2\sqrt{S(t)}\).

[Theorem 1.5, p. 5](../../../literature/pdf/WY26.pdf#page=5) (proved in [Section 2.3, pp. 14–16](../../../literature/pdf/WY26.pdf#page=14)) shows that under A-1–A-3 the matrix SDE has a unique global continuous Hermitian strong solution for every \(N\), without assuming distinct eigenvalues or non-collision.
When \(U_p:=\sup_N\mathbb{E}\bigl[\frac{1}{N}\operatorname{tr}|X_0^{(N)}|^{2p}\bigr]<\infty\), it also gives uniform-in-\(N\) \(2p\)-th moment bounds and maximal tail bounds on \([0,T]\) with rate constant \(c_p=4pc_\alpha+3Kp(2p-1)\).

[Theorem 1.6, p. 5](../../../literature/pdf/WY26.pdf#page=5) (proved in [Section 2.4, pp. 16–19](../../../literature/pdf/WY26.pdf#page=16)) shows that under A-1–A-3 and a uniform deterministic initial norm bound \(\|X_0^{(N)}\|\le B\) almost surely, for every \(T>0\) there exist \(B_T<\infty\) and \(c>0\) independent of \(N\) such that \(\mathbb{P}\bigl(\sup_{0\le t\le T}\|X_t^{(N)}\|\ge B_T\bigr)\le e^{-cN}\), so \(\sup_{N\ge 1}\sup_{0\le t\le T}\|X_t^{(N)}\|<\infty\) almost surely.
The proof relies on a sphere-covering exponential martingale inequality for Hermitian matrix stochastic integrals ([Proposition 2.2, pp. 16–17](../../../literature/pdf/WY26.pdf#page=16)) rather than \(p\to\infty\) moment limits.

## Weak convergence via Cauchy transforms

[Proposition 1.8, p. 7](../../../literature/pdf/WY26.pdf#page=7) (proved in [Section 3.1, pp. 19–20](../../../literature/pdf/WY26.pdf#page=19)) derives the matrix Cauchy-transform equation (1.18) for \(G_z(\mu_t^{(N)})\) and shows that its martingale term \(M_t^{(N)}(z)\) converges uniformly on \([0,T]\) to \(0\) almost surely.

[Theorem 1.10, p. 7](../../../literature/pdf/WY26.pdf#page=7) (proved in [Section 3.2, pp. 20–27](../../../literature/pdf/WY26.pdf#page=20)) proves that under A-1–A-3 and I-1 the empirical spectral measure processes \(\{\mu^{(N)}\}\) are tight in \(C([0,T],\mathcal{P}(\mathbb{R}))\), and every subsequential limit \(\mu\) almost surely satisfies the limiting Cauchy-transform integral equation (1.20) for all \(t\in[0,T]\) and \(z\in\mathbb{C}^+\).
The argument controls unbounded drift tails via the nonnegative auxiliary function \(\Phi_\alpha(u)=c_\alpha(1+u^2)-u\alpha(u)\ge 0\) ([Proposition 3.1, pp. 21–22](../../../literature/pdf/WY26.pdf#page=21)).

[Corollary 1.11, p. 8](../../../literature/pdf/WY26.pdf#page=8) (proved on [p. 27](../../../literature/pdf/WY26.pdf#page=27)) deduces weak convergence in probability \(\mu^{(N)}\to\mu_x\) in \(C([0,T],\mathcal{P}(\mathbb{R}))\) when, in addition, \(\mu_0^{(N)}\to\mu_{x_0}\) in probability and equation (1.20) has a unique solution.

## Almost-sure strong convergence uniformly in time

[Theorem 1.13, p. 9](../../../literature/pdf/WY26.pdf#page=9) (proved in [Section 4, pp. 27–34](../../../literature/pdf/WY26.pdf#page=27)) establishes that under A-2–A-4 and I-2, on a single event of probability one, for every \(T<\infty\), every \(m\ge 1\), and every noncommutative \(*\)-polynomial \(P\), both the normalized traces and the operator norms of \(P(X_{t_1}^{(N)},\dots,X_{t_m}^{(N)})\) converge uniformly over \((t_1,\dots,t_m)\in[0,T]^m\) to \(\tau P(x_{t_1},\dots,x_{t_m})\) and \(\|P(x_{t_1},\dots,x_{t_m})\|\).

The proof combines three steps for fixed-step Euler schemes \(Y^{(N,h)}\) and \(y^{(h)}\):
- almost-sure strong convergence of the Euler iterates as \(N\to\infty\) by Male's theorem and induction ([Proposition 4.2, pp. 28–29](../../../literature/pdf/WY26.pdf#page=28));
- operator-norm \(O(\sqrt{h})\) convergence of the free Euler scheme via the free Burkholder–Gundy inequality and discrete Gronwall ([Proposition 4.3, pp. 29–31](../../../literature/pdf/WY26.pdf#page=29));
- simultaneous almost-sure \(O(\sqrt{h})\) operator-norm approximation of \(X^{(N)}\) by \(Y^{(N,h)}\) for all dyadic step sizes \(h=2^{-k}\) via Proposition 2.2, dyadic energy slicing, Borel–Cantelli and Gronwall ([Theorem 4.4, pp. 31–33](../../../literature/pdf/WY26.pdf#page=31)).

As an immediate consequence, [Corollary 1.14, p. 9](../../../literature/pdf/WY26.pdf#page=9) (proved on [p. 34](../../../literature/pdf/WY26.pdf#page=34)) gives almost-sure weak convergence \(\mu^{(N)}\to\mu_x\) in \(C([0,T],\mathcal{P}(\mathbb{R}))\) under A-2–A-4 and I-2 without assuming uniqueness of the Cauchy-transform equation (1.20).

## Inspection scope

This record summarizes the statements, hypotheses and proof architecture directly from the retained PDF.
It is not a line-by-line independent proof audit of every theorem or technical estimate in the preprint.
