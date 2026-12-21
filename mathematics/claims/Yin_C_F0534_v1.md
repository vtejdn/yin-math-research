---
author: Yin
---

# Rotated semicircle law for permanental roots of finite-variance Wigner matrices

<a id="statement"></a>
## Fixed laws and all dimensions

Let \(H_N\), \(N\geq 1\), be Hermitian Wigner matrices on a common probability space.
At each size use independent strict upper entries \(\xi_{uv}/\sqrt N\) with a fixed centered complex law \(\xi\) satisfying \(\mathbb E|\xi|^2=1\), and independent diagonal entries \(\zeta_u/\sqrt N\) with a fixed centered real law \(\zeta\) satisfying \(D=\mathbb E\zeta^2<\infty\).
The two families are independent, and the lower entries are the conjugates of the upper entries.
Allow any dependence between the real and imaginary parts of \(\xi\) and any coupling of the complete size marginals.

Put \(P_N(z)=\operatorname{per}(zI_N-H_N)\), where the permanent is the sum of \(\prod_{u=1}^N a_{u,\sigma(u)}\) over all permutations \(\sigma\) of the indices.
Let \(\nu_{P_N}\) count its zeros with algebraic multiplicity and mass \(1/N\) each.
Set \(\widetilde\mu=(x\mapsto ix)_\#\mu_{\rm sc}\) for the standard semicircle probability \(\mu_{\rm sc}\).
On one event of probability one, through all sizes,
\[
  \nu_{P_N}\Rightarrow\widetilde\mu,\qquad
  \frac1N\log|P_N(z)|\longrightarrow U_{\widetilde\mu}(z)
  \quad\text{in } L^q_{\rm loc}(\mathbb C),\qquad 1\leq q<\infty,
\]
where \(U_\nu(z)=\int\log|z-y|\,d\nu(y)\) and the local norms use planar area.
On the same event, for the same matrices,
\[
  \frac1N\log|P_N(z)|-\frac1N\log|\det(zI_N-iH_N)|
     \longrightarrow 0
  \quad\text{in each of these local norms}.
\]
In particular the common limiting potential is \(\tau\log|z-is|\) for a standard semicircular element \(s\) in a finite tracial von Neumann algebra.

<a id="argument"></a>
## Proof by orthogonal cycle expansions

Rotate to the monic polynomial \(R_N(x)=i^{-N}P_N(ix)=\operatorname{per}(xI_N+iH_N)\).
For a polynomial \(f\) use the Gaussian norm
\[
  \|f\|_N^2=\int_{\mathbb R}|f(x)|^2e^{-Nx^2/2}\,dx.
\]
At ambient size \(N\) the monic Hermite polynomial of degree \(m\) and its squared norm are
\[
  \pi_{m,N}(x)
  =\sum_{j=0}^{\lfloor m/2\rfloor}
     \frac{m!}{2^j j!(m-2j)!}(-1/N)^j x^{m-2j},
  \qquad h_{m,N}=\sqrt{2\pi/N}\,\frac{m!}{N^m}.
\]
These formulas use the scaling of the probabilists' Hermite polynomials to the weight \(e^{-Nx^2/2}\).
The Gaussian \(L^2\) and weighted supremum conventions agree with [FY26, Section 4](https://arxiv.org/html/2608.26038v1#S4).

<a id="cycle-second-moment"></a>
### Second moment with centered transpositions

Fix a subset \(I\) of \(m\) vertices in \(\{1,\ldots,N\}\), retaining the scale \(N^{-1/2}\) for its principal submatrix.
In a permutation cycle expansion let an unmarked fixed point contribute \(x\) and a marked fixed point contribute \(i\zeta_u/\sqrt N\).
Split each transposition into a constant \(-1/N\) and a centered term \(-A_{uv}/N\), where \(A_{uv}\) is the same centered real function of \(\xi_{uv}\) at each edge and \(b=\mathbb E A_{uv}^2<\infty\).
Use the original long cycles of \(xI_N+iH_N\) and denote the resulting polynomial on \(I\) by \(Q_{I,N}\).
The true transposition weight is \(-|\xi_{uv}|^2/N\).

For a cycle of length \(k\geq3\), combine the two orientations into one coefficient \(i^k N^{-k/2}(Z+\overline Z)\).
Here \(Z\) is the product of the \(k\) raw upper entries or their conjugates along one orientation.
Each undirected edge in this cycle occurs once, so \(\mathbb E|Z|^2=1\) and the second moment of the coefficient is at most \(4N^{-k}\).

Group terms by configurations of disjoint components consisting of marked fixed points, marked transpositions and undirected long cycles.
If a configuration uses \(l\) vertices, the other \(m-l\) vertices can have only unmarked fixed points and constant transpositions.
Summing those remaining permutation terms gives \(\pi_{m-l,N}(x)\) by the matching count in its formula.
The random coefficient of the configuration is the product over its components.

The raw variables used by a configuration determine it uniquely.
A diagonal variable marks a vertex, an isolated edge marks a transposition, and the other connected components of the edge set are undirected cycles.
A coefficient has conditional mean zero in each of its raw variables, holding all the others fixed.
For marked vertices and transpositions this follows by centering, and for a long cycle it follows from the linear occurrence of the chosen edge variable or its conjugate in each orientation.
Two distinct configurations have a variable used by just one of them, so the two coefficients are orthogonal in complex \(L^2\).
All products in this argument are integrable since disjoint components use independent raw variables and the component second moments are finite.

After extracting \(N^{-k}\) from the second moment of a size-\(k\) component, the bound is \(D\) for a vertex, \(b\) for a transposition and \(4\) for an undirected cycle of size \(k\geq3\).
For \(k\) specified vertices there are \((k-1)!/2\) such cycles.
The weighted sum over configurations covering exactly \(l\) specified vertices is therefore at most \(l!\,[t^l]F_b(t)\), where
\[
  F_b(t)=\exp\!\left(Dt+\frac b2 t^2+\sum_{k\geq3}\frac{2t^k}{k}\right).
\]
This exponential formula results from partitioning the \(l\) labels into components, choosing each component on its labels, and dividing by the factorial of the number of components of each size.
For each \(l\), the factor for choosing and then removing the \(l\) active vertices is
\[
  \binom ml l!N^{-l}\frac{h_{m-l,N}}{h_{m,N}}=1.
\]
Thus integration and orthogonality give
\[
 \frac{\mathbb E\|Q_{I,N}\|_N^2}{h_{m,N}}
   \leq [t^m]\frac{F_b(t)}{1-t}
   \leq \binom{m+2}{2}\exp(D+b/2).
\]
For the last inequality, \(\exp(\sum_{k\geq3}2t^k/k)\) is dominated coefficientwise by \((1-t)^{-2}\).
In the resulting convolution with \(\exp(Dt+bt^2/2)\), the binomial coefficient of any term of degree at most \(m\) is at most \(\binom{m+2}{2}\).

When \(\mathbb E|\xi|^4<\infty\) one may take \(A_{uv}=|\xi_{uv}|^2-1\).
For the GOE, \(D=b=2\) and the oriented pair contributes exactly \(4N^{-k}\) in second moment.
For the GUE, \(D=b=1\) and the second moment is \(2N^{-k}\), because \(\mathbb E\xi^2=0\) makes \(\mathbb E Z^2=0\).
The two exact generating functions for the norm ratio are then \((1-t)^{-3}\) and \((1-t)^{-2}\).
They give \(\binom{N+2}{2}\) and \(N+1\), as in [FY26, Theorem 3.2](https://arxiv.org/html/2608.26038v1#S3).

<a id="large-transpositions"></a>
### Restoring the large transpositions in first moment

For \(Y=|\xi|^2\), define
\[
  \epsilon_N=\mathbb E[Y\,\mathbf 1_{Y>N}],\qquad
  A_N=Y\mathbf 1_{Y\leq N}-\mathbb E[Y\,\mathbf 1_{Y\leq N}],
  \qquad B_N=Y\mathbf 1_{Y>N}-\epsilon_N .
\]
Then \(Y=1+A_N+B_N\), \(\mathbb E|B_N|\leq 2\epsilon_N\) and \(\epsilon_N\to 0\).
Also \(b_N=\mathbb E A_N^2=o(N)\) since \(b_N/N\leq\mathbb E[Y(Y/N)\mathbf 1_{Y\leq N}]\to0\) by dominated convergence.
For each edge use its copies \(A_{uv,N}, B_{uv,N}\).

Take \(Q_{I,N}\) with the centered term from \(A_N\) only.
In every term of the full expansion, the transpositions labeled by \(B_N\) form a matching.
Writing \(\mathcal E\) for a matching and \(V(\mathcal E)\) for its vertices gives
\[
  R_N(x)=\sum_{\mathcal E}
      \prod_{\{u,v\}\in\mathcal E}(-B_{uv,N}/N)
      \,Q_{\{1,\ldots,N\}\setminus V(\mathcal E),N}(x).
\]
At a fixed matching of size \(r\), the \(r\) raw edge variables and the entire remaining principal submatrix are independent.
The independence estimate applies separately to each matching.
The Gaussian norm triangle inequality, the second moment bound for \(Q_{I,N}\), and \(\mathbb E|B_N|\leq2\epsilon_N\) yield, with \(m=N-2r\) and \(C_D=e^{D/2}\),
\[
\begin{aligned}
 \frac{\mathbb E\|R_N\|_N}{\sqrt{h_{N,N}}}
 &\le C_D(N+1)e^{b_N/4}
   \sum_{r=0}^{\lfloor N/2\rfloor}
    \frac{N!}{m!\,2^r r!}\left(\frac{2\epsilon_N}{N}\right)^r
        \sqrt{\frac{h_{m,N}}{h_{N,N}}} \\
 &= C_D(N+1)e^{b_N/4}
     \sum_{r=0}^{\lfloor N/2\rfloor}\frac{\sqrt{N!/(N-2r)!}}{r!}\,\epsilon_N^r\\
 &\le C_D(N+1)\exp(b_N/4+N\epsilon_N)=:K_N .
\end{aligned}
\]
The bound used \(\sqrt{\binom{m+2}{2}}\leq N+1\), and \(\log K_N=o(N)\).

<a id="limits"></a>
### Almost-sure limits and comparison with the determinant

Markov's inequality gives
\[
 \mathbb P\{\|R_N\|_N>N^2 K_N\sqrt{h_{N,N}}\}\leq N^{-2}.
\]
The first Borel–Cantelli lemma thus yields \(\|R_N\|_N\leq e^{o(N)}\sqrt{h_{N,N}}\) eventually almost surely for any size coupling.
The Gaussian weighted supremum estimate in [FY26, Lemma 4.2](https://arxiv.org/html/2608.26038v1#S4) applies to \(R_N\) because its degree is \(N\) and the weight and norm have the same \(N\)-scaling.
It gives \(\sup_{x\in\mathbb R}|R_N(x)|e^{-Nx^2/4}\leq\sqrt{CN}\|R_N\|_N\) for a universal \(C\).
Since \(h_{N,N}^{1/(2N)}\to e^{-1/2}\), the [weighted extremality criterion](Yin_C_F0533_v1.md#statement) yields the weak and local norm limits after rotation.
The deterministic implication in that criterion holds for all finite local norms on every sample path satisfying the bound.

For the determinant, the model above is the one-color fixed-law model of the [all-size Brown theorem](Yin_C_F0186_v47.md#statement).
Apply it to \(P(X)=iX\) to obtain the almost-sure weak limit of the eigenvalues of \(iH_N\).
The [local norm result of C393 v1](Yin_C_F0393_v1.md#statement) applies with degree \(1\) and gives convergence of its normalized ordinary determinant potential in every finite local \(L^q\).
The spectral law of the normal element \(is\) is \(\widetilde\mu\), and its tracial logarithm is \(U_{\widetilde\mu}\).
Intersecting the two probability-one events proves the comparison for the same matrices.

<a id="scope"></a>
## Relation to the Brown-measure and prescribed-point results

The permanent is basis-dependent.
The unitarily conjugate matrices \(\operatorname{diag}(1,-1)\) and \(\begin{pmatrix}0&1\\1&0\end{pmatrix}\) have permanental polynomials \(z^2-1\) and \(z^2+1\), respectively.
The link to [F0012 v3](../tasks/Yin_T_F0012_v3.md#contract) here comes from the identical limiting potentials for the two specified scalar polynomials in \(z\), whose finite-size roots can differ.

The weighted zero-distribution theorem uses the Gaussian weight on the real axis.
For example, the monic polynomials \(z^N\) minimize the unweighted supremum on the unit circle by Cauchy's coefficient formula, while their zero measures are concentrated at the origin and the circle's equilibrium measure is uniform on the circle.
A bound on the Gaussian weighted norm also allows zeros at prescribed points.
For instance \(\pi_{N,N}(0)=0\) for odd \(N\), and \(\|\pi_{N,N}\|_N^2=h_{N,N}\) still gives the asymptotically extremal bound.
The proof gives planar norm convergence for this permanental problem.
The prescribed-point questions in [F0013](../tasks/Yin_T_F0013_v3.md#contract) and [F0014](../tasks/Yin_T_F0014_v3.md#contract) use separate control of the ordinary determinant.

## Current assessment

[Selected decision](#decision-independently-reviewed)

## Assessment history

### Decision independently-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-21T11:14 |
| status | proved |
| reason | The independent finding checks the cycle orthogonality and the restoration of large centered transpositions in first moment. The resulting weighted bound gives the almost-sure weak and local norm limits and the determinant comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Fixed laws and all dimensions](#statement) | Weak and local norm limits and comparison with the determinant for the stated fixed laws and couplings. |
| argument | [Cycle expansion and truncation](#argument) | Orthogonality, second moment on principal subsets, restoration in first moment and almost-sure convergence. |
| dependency | [C533 v1 weighted extremality](Yin_C_F0533_v1.md#statement) | Zero measures and all finite local logarithmic norms under the weighted supremum bound. |
| dependency | [FY26 source inputs](../audits/literature/FY26/readme.md#checked-inputs) | Lemma 4.2 for the Gaussian weighted supremum estimate of degree-(N) polynomials. |
| dependency | [C186 v47 Brown weak law](Yin_C_F0186_v47.md#statement) | The all-size weak law for the determinant at (P(X)=iX). |
| dependency | [C393 v1 potential norms](Yin_C_F0393_v1.md#statement) | Local determinant potential norms for the fixed-law degree-one evaluation. |
| review | [Independent finding](../audits/reviews/Yin_R_F0537_v1.md#finding) | Complete cycle and truncation argument, the weighted conclusion and the determinant comparison. |
