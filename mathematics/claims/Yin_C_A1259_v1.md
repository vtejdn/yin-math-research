---
author: Yin
---
# A common set of partial isometries for the Haagerup spaces

A partial isometry in the continuous core records an element of any one of the Haagerup spaces with finite exponent.
The same partial isometry at a different exponent gives exactly the Mazur map.
The coordinates preserve convergence in both directions, uniformly on bounded sets, although they do not preserve linear combinations.

I developed these coordinates for Yin on 22 December 2026 UTC for the [weight and Banach space tests of A0009](../tasks/Yin_T_A0009_v2.md#flexible-milestones-for-calibration).
There is a direct precedent for the positive case at exponent one.
[Haagerup and Størmer, Lemmas 3.1 and 3.5](../audits/literature/HS90/readme.md#yin), give the mass and the range of the projection of a bounded normal positive functional.
[Hiai, Section 11](../audits/literature/Hia20/Yin_U003.md#the-measurable-case-and-the-exponent), gives the homogeneous model, polar decomposition and spectral tail formula used below.
For \(1\le p,q<\infty\), [Ricard](../audits/literature/Ric15/readme.md#unaudited-discovery-overview) proves Hölder estimates for the map between the two spaces.
Here the question concerns both maps between one such space and a fixed subset of a Hilbert space.

## Statement

### Partial isometries ordered by restriction

Use a continuous core \((\mathcal N,\theta,\tau)\) of \(\mathcal M\) with [the indicated trace normalization](../audits/literature/Hia20/Yin_U003.md#hia20-u003).
For partial isometries in \(\mathcal N\) write \(v\sqsubseteq w\) when \(v^*v\le w^*w\) and \(v=wv^*v\).
Consider the set
\[
  \mathcal V=\{v\in\mathcal N:\ v\text{ is a partial isometry},\
       \tau(v^*v)<\infty,\ \theta_t(v)\sqsubseteq v\text{ for }t\ge0\}      \tag{1}
\]
with distance \(\|v-w\|_{2,\tau}=\tau((v-w)^*(v-w))^{1/2}\).
Here \(L^2(\mathcal N,\tau)\) uses the semifinite trace on the core.

For each \(0<p<\infty\), use Haagerup \(L^p(\mathcal M)\), the space of \(\tau\)-measurable operators with \(\theta_s(x)=e^{-s/p}x\).
Use the norm or quasi-norm \(\|x\|_p=\operatorname{tr}(|x|^p)^{1/p}\).
For the polar decomposition \(x=u|x|\) with initial projection the support of \(|x|\), the formula
\[
             J_p(x)=u1_{(1,\infty)}(|x|),\qquad
             \|J_p(x)\|_{2,\tau}^2=\|x\|_p^p                              \tag{2}
\]
defines a bijection onto \(\mathcal V\).
If \(v=J_p(x)\), then
\[
       u=\mathop{\mathrm{s}\!-\!\lim}_{t\rightarrow-\infty}\theta_t(v),
       \qquad
       u1_{(r,\infty)}(|x|)=\theta_{p\log r}(v)\qquad(r>0).                 \tag{3}
\]
The positive cone corresponds to the projections in (1).
For \(p=1\) these give exactly the [coordinates of C1257](Yin_C_A1257_v1.md#statement) for bounded normal positive functionals.

### Geometry and changes of exponent

Both \(J_p\) and \(J_p^{-1}\) are uniformly continuous on every bounded subset of their respective domains.
In particular the predual norm topology on the normal states is exactly the relative \(L^2(\mathcal N,\tau)\) topology on the decreasing projections of trace one.
The statement also holds at every matrix level using the summed matrix trace on the core.

The map respects adjoints and block direct sums.
It intertwines multiplication on either side by fixed unitaries of \(\mathcal M\) and satisfies
\[
       J_p(c x)=\frac{c}{|c|}\theta_{-p\log |c|}(J_p(x))\quad(c\ne0),
       \qquad
       J_q^{-1}J_p(x)=u|x|^{p/q}.                                          \tag{4}
\]
Thus the change of exponent is uniformly continuous in both directions on bounded sets.
For a nonzero algebra the coordinate map is not additive.
When \(p\ne q\) the change of exponent also fails additivity.

## Argument

### Recovering all cuts and the polar part

By [Hiai, Lemma 11.1 and Sections 11.1–11.2](../audits/literature/Hia20/Yin_U003.md#the-measurable-case-and-the-exponent), the action on measurable operators respects polar decomposition.
Uniqueness therefore gives \(\theta_s(u)=u\), so \(u\in\mathcal M\).
It also gives \(\theta_s(|x|)=e^{-s/p}|x|\).
Hence the positive spectral cuts of \(|x|\) translate as in (3).
They have traces
\[
          \tau(1_{(r,\infty)}(|x|))=r^{-p}\|x\|_p^p.                        \tag{5}
\]
This follows from (11.7) of that source applied to \(|x|^p\), homogeneous of degree one, at \(r^p\).
It holds also below one.
The cuts give both parts of (2) and the restriction property of \(J_p(x)\).

Conversely, given \(v\in\mathcal V\), write \(e=v^*v\).
The operators \(v_t=\theta_t(v)\) extend one another as \(t\) decreases.
Put \(e_t=\theta_t(e)\).
For \(s<t\),
\[
                  \|(v_s-v_t)\xi\|^2=\|(e_s-e_t)\xi\|^2
\]
on the represented Hilbert space, since \(v_t=v_s e_t\).
The initial projections increase towards \(e_*=\bigvee_t e_t\) as \(t\rightarrow-\infty\).
Thus the strong limit \(u\) exists, belongs to \(\mathcal N\), has \(u^*u=e_*\) and satisfies \(v_t=u e_t\).
By translating the limit ultraweakly, \(u\in\mathcal M\).

The projection \(e\) is decreasing under forward translations.
In [C1257 (2)](Yin_C_A1257_v1.md#a-projection-and-its-translates) let \(d\) be its associated contraction.
Its spectral projection at one is zero since \(\tau(e_t)=e^{-t}\tau(e)\rightarrow0\) as \(t\rightarrow\infty\).
Thus \(H=(d/(1-d))^{1/p}\) is densely defined, positive and affiliated with \(\mathcal N\), with cuts
\[
                          1_{(r,\infty)}(H)=e_{p\log r}.
\]
It is \(\tau\)-measurable by [Hiai, Proposition 4.7](../literature/pdf/Hia20--arxiv-v1.pdf#page=34), since these traces tend to zero.
Translation gives \(\theta_s(H)=e^{-s/p}H\) and its support is \(e_*\).
Then \(x=uH\) has all the required properties and (3) determines it uniquely.
A projection \(v=e\) gives \(u=e_*\), hence \(x=H\), as required.

For the identification at \(p=1\), let \(H=h_\varphi\) be the positive density of a bounded normal positive functional \(\varphi\).
By the defining correspondence [(11.1) on p. 104](../literature/pdf/Hia20--arxiv-v1.pdf#page=104), the normal weight \(\tau(H\,\cdot)\) is \(\varphi\circ T\) with \(T=\int\theta_s\,ds\).
Take the slice \(w\) of [C1257 (1)](Yin_C_A1257_v1.md#a-projection-and-its-translates).
On \(y=h^{1/2}wh^{1/2}\) with \(h\in\mathcal M_+\), the integral defining \(T\) is bounded and equals \(h\) by [Hiai, Theorem 10.13(a)](../literature/pdf/Hia20--arxiv-v1.pdf#page=96) and (1) of C1257.
On the other hand \(\tau(H\,\cdot)\) equals \(W_d\) in (6) of C1257 with \(d=H/(1+H)\), since the regularizers \(H/(1+\epsilon H)\) of [Hiai (9.3)](../literature/pdf/Hia20--arxiv-v1.pdf#page=83) at \(\epsilon=1/(n+1)\), multiplied by \(n/(n+1)\), give \(g_n(d)\).
Equations (5) and (7) of C1257 now give
\(\varphi(h)=\tau(e h e)\) for \(e=1_{(1,\infty)}(H)\).
This uses the standard predual identification for bounded functionals only.

### From differences in \(L^p\) to differences of partial isometries

Write \(a\in N(\epsilon,\delta)\) if \(\tau(1_{(\epsilon,\infty)}(|a|))\le\delta\).
By [Hiai, Lemma 4.4 and Definition 4.6, pp. 33–34](../literature/pdf/Hia20--arxiv-v1.pdf#page=33) and [Proposition 4.10 through Theorem 4.12, pp. 35–36](../literature/pdf/Hia20--arxiv-v1.pdf#page=35), these sets for positive \(\epsilon,\delta\) give the neighborhoods of zero in measure on the algebra of measurable operators.
Adjunction preserves them, sums add the two parameters and products multiply the first parameters and add the second.
In particular a sequence tending to zero in measure times a sequence bounded in measure in either order tends to zero in measure.
Here bounded in measure means that for each \(\delta>0\) a single finite \(\epsilon\) suffices for the family.
By (5), boundedness and convergence to zero in \(L^p\) are respectively equivalent to boundedness and convergence to zero in measure within this homogeneous space.

For \(p\ge1\) the norm property is [Hiai, Theorem 11.25(a)](../literature/pdf/Hia20--arxiv-v1.pdf#page=112).
For each \(p>0\) the sum rule with both first parameters equal to one gives \(\|x+y\|_p^p\le 2^p(\|x\|_p^p+\|y\|_p^p)\) by (5), enough for the quasi-norm convention.

Let \(\|x_j\|_p^p,\|y_j\|_p^p\le M<\infty\), with \(\|x_j-y_j\|_p\rightarrow0\).
Use the bounded transforms
\[
             D_x=1-(1+x^*x)^{-1},\qquad B_x=x(1+x^*x)^{-1}.
\]
The product rules give \(x_j^*x_j-y_j^*y_j\rightarrow0\) in measure.
The resolvent identity with the two contractive inverses gives \(D_{x_j}-D_{y_j}\rightarrow0\) in measure, then \(B_{x_j}-B_{y_j}\rightarrow0\) in measure.
For every fixed continuous \(f\) on \([0,1]\) the same holds for
\[
                     B_{x_j}f(D_{x_j})-B_{y_j}f(D_{y_j}).           \tag{6}
\]
Indeed this follows first for polynomials by the product rules.
For uniform approximation one can use the polynomial \(\mathbb E[f(K/n)]\) with \(K\) binomial of parameters \(n,t\) at argument \(t\).
The probability of \(|K/n-t|>\epsilon\) is at most \(1/(4n\epsilon^2)\) by its variance, and uniform continuity handles the complement.
Uniform errors give operator norm errors in (6) because \(\|B_x\|\le1/2\).

Fix \(1<1+\eta<L\).
Choose a continuous function \(b:[0,\infty)\rightarrow[0,1]\), zero on \([0,1]\) and \([2L,\infty)\), one on \([1+\eta,L]\) and linear on the intervening intervals.
Set \(f(r^2/(1+r^2))=b(r)(1+r^2)/r\) for \(r>0\) with zero endpoint values.
Then \(B_x f(D_x)=u b(|x|)\), whose distance squared from \(J_p(x)\) in \(L^2(\mathcal N,\tau)\) is at most
\[
                   M\big(1-(1+\eta)^{-p}+L^{-p}\big)                \tag{7}
\]
by (5).
For fixed \(\eta,L\) the expressions in (6) are bounded in operator norm by two, and the support of their absolute value has trace at most \(2M\), being dominated by the join of the two initial projections.
Indeed the excess of a join over the first projection is the final projection of the polar part of the second multiplied on the left by the complement of the first.
It is equivalent to a subprojection of the second.
Thus the squared \(L^2\) norm of (6) is at most \(2M\epsilon^2+4\delta\) as soon as (6) belongs to \(N(\epsilon,\delta)\).
It tends to zero.
Now (7) can be made arbitrarily small, proving convergence of the differences of the coordinates.

### From partial isometries to differences in \(L^p\)

Conversely assume the same bound \(M\) and \(\|J_p(x_j)-J_p(y_j)\|_{2,\tau}\rightarrow0\).
For \(0<a<L\) form
\[
     T_{a,L}(x)=\int_a^L\theta_{p\log r}(J_p(x))\,dr
                   =u(\min(|x|,L)-a)_+ .
\]
This is an \(L^2(\mathcal N,\tau)\) integral as well as a scalar spectral integral after left multiplication by \(u\).
Indeed the squared \(L^2\) distance of the integrands at \(r,s\) for a fixed \(x\) is \(|r^{-p}-s^{-p}|\|x\|_p^p\) by nesting.
Riemann sums converge in \(L^2\) to the displayed operator by the scalar formula, with uniform scalar error at most the mesh and support under \(1_{(a,\infty)}(|x|)\) of finite trace.
Hence
\[
   \|T_{a,L}(x_j)-T_{a,L}(y_j)\|_{2,\tau}
           \le\left(\int_a^L r^{-p/2}\,dr\right)
                      \|J_p(x_j)-J_p(y_j)\|_{2,\tau}.
\]
The truncated differences tend to zero in measure by the trace bound on their squared absolute values.
For either input \(x\), the difference \(x-T_{a,L}(x)\) has size at most \(a\) below and at level \(L\) of \(|x|\).
It belongs to \(N(a,ML^{-p})\), with any positive second parameter if \(M=0\).
Taking \(a\) small and \(L\) large gives convergence of \(x_j-y_j\) in measure, hence in \(L^p\) by (5).
Failure of uniform continuity on any bounded set in either direction would give sequences of pairs contradicting the respective implication.
For positive functionals the predual assertion now follows from [Definition 11.6](../literature/pdf/Hia20--arxiv-v1.pdf#page=106) and the identification at \(p=1\).

### Matrix levels and operations

For the reference weight \(\varphi_0\) defining the core take \(\sum_i\varphi_0(x_{ii})\) on \(M_n(\mathcal M)\).
Its GNS space is the array of \(n^2\) copies of the original one with the matrix left action.
Indeed the defining squared norm is the sum of the entrywise squared norms.
On the adjoint core, adjunction applies the old Tomita operator entrywise and transposes the array.
Taking its closure gives this same description with the closed Tomita operator, by the finite direct sum.
Thus its modular operator is the entrywise old modular operator and its modular action is entrywise by the [GNS and modular formulas](../audits/literature/Hia20/Yin_U002.md#hia20-u002).
In the crossed product representation the copies of the matrix units are constant and the implementing translations act diagonally.
The generated algebra is \(M_n(\mathcal N)\) with entrywise dual action.
In [the construction of the trace in Theorem 10.15(2)](../literature/pdf/Hia20--arxiv-v1.pdf#page=100) the implementing generator is diagonal with the same operator \(A\) in each entry on the diagonal.
The dual weight sums the diagonal dual weights by the integral in (10.5), and regularization by \(A^{-1}\) acts diagonally.
This gives the summed trace and supplies all the same hypotheses at each level.

Block direct sums and adjoints commute with (2) by polar decomposition, with \(1_{(1,\infty)}(|x^*|)=u1_{(1,\infty)}(|x|)u^*\).
The same reasoning gives left and right unitary equivariance.
Scaling the threshold gives the first identity in (4), and raising \(|x|\) to \(p/q\) preserves the cut at one and changes homogeneity to exponent \(q\), proving the second.
Use any nonzero positive normal functional for a nonzero example at \(p=1\) and then (4) at any exponent.
Doubling a nonzero partial isometry does not give a partial isometry.
For the change of exponent the doubling factor is \(2^{p/q}\).
These give the two failures of additivity.

## Current assessment

[Selected decision](#decision-reviewed-partial-isometries)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T08:39 |
| status | open |
| reason | I checked the polar reconstruction, low and high cutoffs and the exponent conventions. The two comparisons in the introduction concern existing work. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common range for all finite positive exponents, uniform equivalences, predual, operations, matrix levels and failures of additivity. |
| argument | [Argument](#argument) | Polar reconstruction, normalization of the positive functional, both uniform implications and amplification. |
| dependency | [C1257](Yin_C_A1257_v1.md#decision-reviewed-decreasing-projection) | The decreasing cuts, bounded integral, slice and inverse including the endpoint tests. |
| dependency | [Hia20 U003](../audits/literature/Hia20/Yin_U003.md#hia20-u003) | Continuous core, (11.1), measurable operators and the predual and Haagerup space conventions, tail formula and scaling. |
| dependency | [Hia20 U002](../audits/literature/Hia20/Yin_U002.md#hia20-u002) | GNS and modular action in the matrix amplification. |
| dependency | [Hiai, (9.3)](../literature/pdf/Hia20--arxiv-v1.pdf#page=83) | Resolvent regularization of a homogeneous density. |
| dependency | [Hiai, Theorems 10.13 and 10.15](../literature/pdf/Hia20--arxiv-v1.pdf#page=96) | Integrated action, dual weight and construction of the trace through p. 100. |
| dependency | [Hiai, Section 4.1](../literature/pdf/Hia20--arxiv-v1.pdf#page=33) | Neighborhoods in measure, operations, spectral tails and measurability on pp. 33–36. |
| dependency | [Hiai, Theorem 11.25(a)](../literature/pdf/Hia20--arxiv-v1.pdf#page=112) | Banach norm for exponents at least one. |

### Decision reviewed-partial-isometries

| Field | Value |
| --- | --- |
| date | 2026-12-22T08:45 |
| status | proved |
| reason | I accept the recovery and both uniform implications checked in R1210, including the two nonadditivity assertions for a nonzero algebra. The [shift in Remark 11.9](../audits/literature/Hia20/Yin_U004.md#the-cut-in-remark-119) has the wrong sign in arXiv v1. The proof uses homogeneity and (11.7) directly. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Common range for all finite positive exponents, uniform equivalences, predual, operations, matrix levels and failures of additivity. |
| argument | [Argument](#argument) | Polar reconstruction, normalization of the positive functional, both uniform implications and amplification. |
| dependency | [C1257](Yin_C_A1257_v1.md#decision-reviewed-decreasing-projection) | The decreasing cuts, bounded integral, slice and inverse including the endpoint tests. |
| dependency | [Hia20 U003](../audits/literature/Hia20/Yin_U003.md#hia20-u003) | Continuous core, (11.1), measurable operators and the predual and Haagerup space conventions, tail formula and scaling. |
| dependency | [Hia20 U002](../audits/literature/Hia20/Yin_U002.md#hia20-u002) | GNS and modular action in the matrix amplification. |
| dependency | [Hiai, (9.3)](../literature/pdf/Hia20--arxiv-v1.pdf#page=83) | Resolvent regularization of a homogeneous density. |
| dependency | [Hiai, Theorems 10.13 and 10.15](../literature/pdf/Hia20--arxiv-v1.pdf#page=96) | Integrated action, dual weight and construction of the trace through p. 100. |
| dependency | [Hiai, Section 4.1](../literature/pdf/Hia20--arxiv-v1.pdf#page=33) | Neighborhoods in measure, operations, spectral tails and measurability on pp. 33–36. |
| dependency | [Hiai, Theorem 11.25(a)](../literature/pdf/Hia20--arxiv-v1.pdf#page=112) | Banach norm for exponents at least one. |
| review | [R1210](../audits/reviews/Yin_R_A1210_v1.md#finding) | Full argument, seven dependencies, matrix levels and comparisons with Haagerup–Størmer and Ricard. |
