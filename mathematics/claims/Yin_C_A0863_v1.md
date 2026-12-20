---
author: Yin
---

# A trace pairing computes the least cost of a tracial similarity

The simultaneous spectral problem in [A0009](../tasks/Yin_T_A0009_v1.md#flexible-milestones) calls for one metric on a finite algebra, even if the spectral resolutions do not commute.
We first treat the underlying algebra representation.
There is no continuity, boundedness or star condition on its original images.

## Statement

### Dual formula

Let \(\mathcal A_0\) be a unital star subalgebra dense in a unital \(C^*\)-algebra \(\mathcal A\), with the same unit.
Let \((\mathcal M,\tau)\) be a von Neumann algebra with a faithful normal tracial state.
Take a unital complex algebra homomorphism
\[
                        \phi:\mathcal A_0\longrightarrow L^0(\mathcal M).
\]
Call an affiliated unit \(S\) admissible if \(S,S^{-1}\in L^2(\mathcal M)\) and \(a\mapsto S\phi(a)S^{-1}\) takes bounded values and extends to a star representation of \(\mathcal A\) in \(\mathcal M\).
Define \(c(\phi)=\inf_S\|S\|_2\|S^{-1}\|_2\), with value \(+\infty\) for the empty set.

For \(x=\sum_i a_i\otimes b_i^{\mathrm{op}}\in\mathcal A_0\odot\mathcal M^{\mathrm{op}}\) use the maximal tensor norm
\[
        \|x\|_{\max}=\sup_{\pi,\rho}
                \left\|\sum_i\pi(a_i)\rho(b_i^{\mathrm{op}})\right\| ,
\]
where \(\pi,\rho\) are commuting unital star representations of \(\mathcal A,\mathcal M^{\mathrm{op}}\) on a common Hilbert space.
There is no normality condition on \(\rho\).
If all \(\phi(a)\) are integrable, form
\[
             \ell_\phi(x)=\sum_i\tau(\phi(a_i)b_i).
\]
Then
\[
          c(\phi)=\sup_{\|x\|_{\max}\le 1}|\ell_\phi(x)|,              \tag{1}
\]
where the right hand side is defined to be \(+\infty\) if any \(\phi(a)\) is nonintegrable.
The tensor norm uses no representation or metric chosen from the admissible set.

### Attainment and stability

If \(c=c(\phi)<\infty\), there is a unique positive affiliated unit \(G\) such that \(G^{1/2}\) is admissible and \(\tau G=\tau G^{-1}=c\).
The minimizers are exactly \(sVG^{1/2}\) for positive scalars \(s\) and unitaries \(V\in\mathcal M\).
Cost one is equivalent to \(\phi\) already extending as a star representation.
Both \(c\) and \(G\) are unchanged on passing to a larger von Neumann algebra by a unital normal trace-preserving inclusion.

For two positive units \(H_i\) with \(H_i^{1/2}\) admissible and \(\tau H_i=\tau H_i^{-1}=h_i\), write \(t=(h_1+h_2)/2\).
Then
\[
          \max\{\|H_1-H_2\|_1,\|H_1^{-1}-H_2^{-1}\|_1\}
                                  \le 2\sqrt{t^2-c^2}.               \tag{2}
\]
For any directed increasing union of unital star subalgebras \(\mathcal A_0=\bigcup_j\mathcal A_j^0\), take the restriction costs with the inherited norm and completions in \(\mathcal A\).
Their supremum equals \(c\).
For \(c<\infty\) the corresponding normalized metrics and inverses converge in trace norm to \(G,G^{-1}\).

## Argument

### An upper bound and a coefficient representation

We use [tracial integration](../literature/pdf/AP18.pdf#page=119) and [convergence in measure](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) as in [C859](Yin_C_A0859_v1.md#conventions-and-scope).
In particular \(L^1\) pairs isometrically with \(\mathcal M\) as its predual and \(L^2L^2\subset L^1\) with cyclicity of the trace.
Use inner products linear in the second variable.
If \(S\) is admissible with conjugated representation \(\pi_S\), then \(\phi(a)=S^{-1}\pi_S(a)S\) is integrable.
Left multiplication by \(\pi_S(a)\) and right multiplication by \(b\) on \(L^2(\mathcal M)\) give
\[
         \tau(\phi(a)b)=\langle (S^{-1})^*,\,\pi_S(a) S b\rangle.
\]
This bounds the right side of (1) by every admissible cost, including the convention for nonintegrable images.

Conversely suppose the right side of (1) is \(C<\infty\), necessarily at least one.
Extend \(\ell=\ell_\phi\) by continuity to the maximal tensor completion \(\mathcal D\).
We recall the coefficient construction to keep track of the exact norm.
On the self-adjoint linear system with scalar diagonal entries in \(M_2(\mathcal D)\), use the complex linear functional
\[
          \begin{pmatrix}\lambda I&x\\ y^*&\delta I\end{pmatrix}
          \ \longmapsto\ C(\lambda+\delta)+\ell(x)+\overline{\ell(y)} .
\]
On a positive block \(y=x,\ \lambda,\delta\ge0\), and \(\|x\|\le\sqrt{\lambda\delta}\) by testing pairs of vectors in a faithful representation.
So this functional is positive.
Its norm on the self-adjoint part is its value at the identity, by the order bounds.
Real Hahn–Banach extends it with that norm to the self-adjoint part of the full matrix algebra, still positively since a positive contraction is at distance at most one from the identity.
Complexification gives a positive functional on the whole algebra.
Represent it by left multiplication on the completion of the algebra modulo zero seminorm for the inner product obtained by evaluating \(u^*v\).
Left multiplication is bounded by the algebra norm by positivity.
With \(\Omega\) the class of the identity, take \(\eta=e_{11}\Omega,\ \xi=e_{12}\Omega\) in the \(e_{11}\) corner, using the scalar matrix units.
Both have squared norm \(C\).
The corner representation of \(\mathcal D\) yields commuting actions \(\pi,\rho\).
Writing \(u b=\rho(b^{\mathrm{op}})u\), we have
\[
          \langle\eta,\pi(a)\xi b\rangle=\tau(\phi(a)b)              \tag{3}
\]
for \(a\in\mathcal A_0,\ b\in\mathcal M\).

### Recovering a normal density from the coefficient

Work on the closed linear span of \(\pi(d)^*\eta f\), \(d\in\mathcal A_0,\ f\in\mathcal M\).
This space contains \(\eta\) and reduces both actions since the two algebras are star closed and commute.
Replace \(\xi\) by its orthogonal projection there.
Identity (3) is unchanged and \(\|\xi\|^2\le C\).
For every spanning vector,
\[
   \langle\pi(d)^*\eta f,\xi b\rangle
                  =\tau(\phi(d)b f^*)=\tau(f^*\phi(d)b).
\]
Approximation of \(\xi\) in the first entry gives convergence in functional norm by \(\|\xi b\|\le\|\xi\|\|b\|\).
By completeness of the predual, \(b\mapsto\langle\xi,\xi b\rangle\) therefore has density \(G\in L^1_+(\mathcal M)\), with \(\tau G=\|\xi\|^2\le C\).
Positivity of the density follows by testing the positive functional against spectral projections.
This step allows singular right representations in the initial supremum.

For \(\epsilon>0\) put \(b=(G+\epsilon I)^{-1}\).
Equation (3) at the unit and Cauchy–Schwarz give
\[
          \tau(b)^2\le C \|\xi b\|^2
                      =C\tau(G b^2)\le C\tau(b).
\]
Monotone convergence shows that \(G\) has zero kernel and \(\tau(G^{-1})\le C\).

### Multiplication forces the metric identities

For \(a\in\mathcal A_0\), let \(p=1_{[0,n]}(|\phi(a)|)\).
Then \(\phi(a)p\) is bounded and
\[
                      \pi(a)\xi p=\xi(\phi(a)p).                   \tag{4}
\]
Indeed pairing the left side with \(\pi(d)^*\eta f\) gives \(\tau(\phi(da)p f^*)\) by (3), equal by multiplicativity in \(L^0\) to the pairing of the right side.
Both products under the trace are integrable, since on the right we have cut down the final factor.
The chosen vectors have dense linear span.

For every \(b\in\mathcal M\) we have \(\|\xi(\phi(a)p)b\|\le\|a\|\|\xi p b\|\).
Using \(\langle\xi x,\xi y\rangle=\tau(x^* G y)\) for bounded \(x,y\), and testing the resulting trace inequality on all \(b\), gives
\[
                 p\phi(a)^* G\phi(a)p\le \|a\|^2 p Gp.
\]
Likewise let \(q=1_{[0,n]}(|\phi(a^*)|)\).
Evaluating \(\langle\xi q,\pi(a)\xi p b\rangle=\langle\pi(a^*)\xi q,\xi p b\rangle\) using (4) and all \(b\) gives
\[
                 qG\phi(a)p=q\phi(a^*)^*G p .
\]
Let \(n\) tend to infinity in measure.
The positive cone is closed there.
Indeed self-adjointness passes to the limit, and a nonzero spectral projection of the limit below \(-\delta\) would intersect a projection where the error has norm at most \(\delta/2\) nontrivially for all large \(n\).
One can first restrict the negative interval to a bounded one of positive mass and intersect also with a sufficiently large bounded spectral cutoff of the approximating element.
On the common subspace the quadratic forms contradict positivity.
We obtain
\[
        \phi(a)^*G\phi(a)\le \|a\|^2 G,\qquad
                  G\phi(a)=\phi(a^*)^*G.                              \tag{5}
\]
Conversely for any positive affiliated unit \(G\) with it and its inverse integrable, these conditions are precisely admissibility of \(G^{1/2}\).
Conjugating the inequality on both sides by \(G^{-1/2}\) bounds the modulus of \(G^{1/2}\phi(a)G^{-1/2}\) by \(\|a\|\), and the other identity respects the involution.
Congruence preserves positivity in the affiliated algebra by factoring a positive element as a square.
The bounded homomorphism extends by density.
Necessity follows by reversing the calculation using contractivity of star representations.
Thus the constructed similarity has cost at most \(C\).
The upper bound already proved forces equality and \(\tau G=\tau G^{-1}=C\).

### Two means and the stability estimate

Call a positive unit satisfying the admissibility criterion (5) with both integrals finite a feasible metric.
Let \(K=(H_1+H_2)/2\).
It has zero kernel since its restriction to a kernel projection forces each positive summand to vanish there, by congruence and faithfulness of squares.
Define
\[
             D=\tfrac12 K^{-1/2}(H_1-H_2)K^{-1/2},\qquad
             L=\left(\tfrac12(H_1^{-1}+H_2^{-1})\right)^{-1}.
\]
Thus \(I\pm D\) are positive units, \(D\) is a self-adjoint contraction, and scalar calculus in \(D\) gives
\[
             L=K^{1/2}(I-D^2)K^{1/2}\le K,\qquad
             K^{-1}\le L^{-1}.
\]
In particular \(K,L\) and their inverses are integrable.
Linearity in the metric in (5) proves feasibility of \(K\).
Apply the same reasoning to \(\psi(a)=\phi(a^*)^*\), also a unital homomorphism.
A feasible metric for \(\phi\) has inverse feasible for \(\psi\) and conversely, since the conjugated star representations then agree.
Thus \(L^{-1}\) is feasible for \(\psi\), so \(L\) is feasible for \(\phi\).

Since \(\tau K=\tau L^{-1}=t\), feasibility gives \(\tau L\ge c^2/t\).
Hence
\[
     \|H_1-H_2\|_1\le 2\|K^{1/2}\|_2\|D K^{1/2}\|_2
                   =2\sqrt{t\,\tau(K-L)}\le 2\sqrt{t^2-c^2}.
\]
The dual homomorphism has the same cost by the inverse correspondence and polar decomposition, giving the other bound in (2).
At equality of both individual costs to \(c\), the estimate forces uniqueness.
Every admissible \(S\) has positive part \((S^*S)^{1/2}\) with the same cost.
Scaling to equalize the two squared norms proves the assertion on all minimizers.
At \(c=1\), \(\|G^{1/2}-G^{-1/2}\|_2^2=2c-2=0\) gives \(G=I\).
The converse follows using the identity similarity.

### Inclusions and directed unions

In a larger tracial algebra every old similarity still works by the trace-preserving inclusion, which extends in measure by truncation.
On tensors with second factor in the original algebra, the maximal norm for the larger algebra is at most the original one by restriction of the commuting actions.
The numerators agree.
So (1) gives the opposite cost inequality as well, including the case of a nonintegrable image.
Uniqueness gives the same normalized metric at finite cost.

For the directed union let \(c_j\) be the restriction costs and \(m=\sup_j c_j\le c\).
Only \(m<\infty\) needs proof.
The normalized restriction metrics \(G_j\) and their inverses are Cauchy in trace norm.
Indeed for \(k,l\ge j\), use (2) at the \(j\)-th restriction, where both are feasible with traces at most \(m\), to bound both differences by \(2\sqrt{m^2-c_j^2}\).
The nets have positive limits of trace \(m\) and are mutual inverses by continuity of multiplication in measure.
For every \(a\in\mathcal A_0\) the two relations in (5) hold eventually with the same norm of \(a\), so they pass to the limit just as before.
Thus \(c\le m\).
This also proves the claimed convergence, without assuming that maximal tensor products preserve the norm on every included subalgebra.

## Current assessment

[Selected decision](#decision-reviewed-trace-duality)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T04:38 |
| status | open |
| reason | Check the converse for affiliated images and possibly singular right actions, then the sharp metric bounds and arbitrary directed restrictions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any unital algebra representation of a dense star subalgebra into the affiliated algebra, exact maximal tensor norm, stability, inclusions and directed unions. |
| argument | [Argument](#argument) | Coefficient extension, normality on the cyclic subspace, a density and inverse estimate, metric tests with cutoffs, dual arithmetic means and trace norm limits. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=119) | Lemma 7.4.3 through Theorem 7.4.5 on tracial products, pairing and closed normal functionals. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Truncation and continuity of sums, products and adjoints in measure. |
| support | [C859](Yin_C_A0859_v1.md#conventions-and-scope) | Conventions for finite tracial integration, norms and two-factor cyclicity. |

### Decision reviewed-trace-duality

| Field | Value |
| --- | --- |
| date | 2026-12-20T04:42 |
| status | proved |
| reason | Normality of the compressed vector functional gives the density and the unit controls its inverse. The two cutoff identities force admissibility at the dual norm. Dual arithmetic means give the stability estimate and the restriction limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Any unital algebra representation of a dense star subalgebra into the affiliated algebra, exact maximal tensor norm, stability, inclusions and directed unions. |
| argument | [Argument](#argument) | Coefficient extension, normality on the cyclic subspace, a density and inverse estimate, metric tests with cutoffs, dual arithmetic means and trace norm limits. |
| dependency | [AP18](../literature/pdf/AP18.pdf#page=119) | Lemma 7.4.3 through Theorem 7.4.5 on tracial products, pairing and closed normal functionals. |
| dependency | [FK86](../audits/literature/FK86/Yin_U001.md#measure-topology-interface) | Truncation and continuity of sums, products and adjoints in measure. |
| support | [C859](Yin_C_A0859_v1.md#conventions-and-scope) | Conventions for finite tracial integration, norms and two-factor cyclicity. |
| support | [Rie11](../audits/literature/Rie11/readme.md#yin) | Attribution for the coefficient realization proved locally, Lemma 3.3, p. 8, applied after dividing the functional by its norm. |
| review | [R819](../audits/reviews/Yin_R_A0819_v1.md#finding) | Independent check of the full statement and proof with singular right actions, unbounded products, stability, inclusions and directed unions. |
