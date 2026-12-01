---
author: Yin
---

# Hermitian Wigner determinants with an arbitrary positive smooth component on selected diagonals

<a id="statement"></a>
## Full-sequence ordinary logarithms with just two moments

Let \(H_N=A_0\otimes I_N+\sum_{c=1}^g A_c\otimes W_{c,N}\) have fixed Hermitian coefficients of size \(m\), fixed independent centered [F0013 laws](../tasks/Yin_T_F0013_v1.md#input-model) and their original second moments.
Let \(J_0\) be a subset of colors whose real raw diagonal laws have a nonzero absolutely continuous component.
Its mass can be arbitrarily small and its density need not be bounded.
The remaining parts of these laws, all strict uppers and all other diagonal laws may be arbitrary under the contract.
Assume the selected channel matrices satisfy the [pure-state condition](Yin_C_F0378_v1.md#sites)
\[
       \inf_{\|w\|=1}\max_{c\in J_0}|w^*A_c w|>0 .
\]
Use complex unit vectors, or real unit vectors if the entire pencil is real symmetric.
At every prescribed real \(E\), under every coupling across dimensions, the normalized ordinary \((mN)^{-1}\log|\det(H_N-E)|\) converges almost surely through all dimensions to its free logarithm.
At a finite free value and for each \(D>0\) there is a fixed \(K_D<\infty\) such that \(\Pr(s_{\min}(H_N-E)\le N^{-K_D})=O_D(N^{-D})\).
There is no physical Dyson-root or higher-moment condition.

<a id="argument"></a>
## The marked sites and their complement

It suffices to treat a finite free value.
Split off in each selected diagonal law a component of mass strictly between zero and one with bounded density and bounded support.
Indeed a positive part of its absolutely continuous measure belongs to a bounded interval where its density is bounded, and its mass can be reduced if necessary.
Draw all these mixture labels independently as part of the original product sampling.
Call a site marked if every selected color there uses its chosen component.
The set \(I\) of marked sites is an iid Bernoulli selection with fixed probability \(\alpha\in(0,1)\); write \(J=I^c\), \(q=1-\alpha\), \(n=|J|\).
The upper entries are independent of every label.
Outside probability \(2\exp(-cN^{1/3})\) we have \(|n-qN|\le N^{2/3}\), and both sizes are proportional to \(N\).
Conditioning on the whole label array preserves independence between physical sites, even though diagonal distributions can vary with the labels.
The conditional diagonal second moments are uniformly bounded, since the finite list of component and residual laws has fixed positive mixture probabilities.

We first bound the dimension of \(V=\operatorname{ran}\mathbf1_{[-r,r]}(H_{JJ}-E)\) at \(r=N^{-\kappa}\) for some small fixed \(\kappa>0\).
Let \(H^0_{JJ}\) denote the reference with the diagonal noise removed.
In its native \(n\)-site normalization, compare with the fixed auxiliary pencil \(A_0-E+\sqrt q\sum_c A_c W_{c,n}^0\).
The original affine polynomial at \(E\) is full, since a factorization through a smaller channel size would give a free kernel of positive trace and hence free logarithm minus infinity.
Nonzero dilation of all variables is an automorphism of the free polynomial algebra, so the auxiliary pencil is full as well.
Its [free small-value bound](Yin_C_F0352_v1.md#statement) gives a finite free logarithm.
The [finite-variance mean counting estimate](Yin_C_F0186_v40.md#statement) therefore bounds its expected normalized mass in \([-Cr,Cr]\) by \(C'r^\theta\) for some \(\theta>0\), on choosing \(0<\kappa<1/3\) sufficiently small.
Indeed multiplying \(H^0_{JJ}-E\) by \(\sqrt{qN/n}\) produces that auxiliary random part and changes its fixed drift by \(O(N^{-1/3})=o(r)\) on the size guard.
The upper estimates and source constants are independent of the identities of the marked sites: the ordered principal restriction has the native law, including the original conjugate reflection.

Expose one physical strict-upper row at a time in this zero-diagonal reference.
Replacing the row and its reflection has rank at most \(2m\), hence its spectral interval count has bounded differences \(O(m)\).
The bounded-differences inequality shows, for any fixed \(h>0\), that the count within \(2r\) is at most \(hN/(2\log N)\) except on an \(\exp(-c_h N/\log^2 N)\) event.
The small mean above holds also for this enlarged interval.
For the actual diagonal noise on \(J\), the conditional probability per site that its block norm exceeds \(r\) is at most \(C/(Nr^2)\).
The independent site count of such exceptions exceeds \(hN/(4m\log N)\) only with arbitrary polynomially small probability, by the Bernoulli factorial bound and the mean \(O(N^{2\kappa})\).
The remaining diagonal perturbation has norm at most \(r\), and the exceptional blocks have total rank at most \(m\) times their count.
Eigenvalue perturbation and the two-endpoint rank bound for an interval now give
\[
                        \dim V\le hN/\log N
\]
with arbitrary polynomial confidence for any fixed \(h>0\).
The whole subspace is known when the labels and the actual \(J,J\) block are drawn.

<a id="rectangle"></a>
## Testing the old space on the original rectangular rows

For a fixed unit vector \(x\) on the complementary sites, the row vector \(Y_i=\sqrt N(H_{IJ}x)_i\), \(i\in I\), is a sum of the independent centered terms \(A_c x_j\) times the actual raw upper coordinate or its conjugate, according to site order.
The different \(i\)'s use disjoint unordered edges and are conditionally independent given the preceding data.
We have
\[
 c_1\le\mathbb E\|Y_i\|^2=\sum_{j,c}\|A_c x_j\|^2\le C .
\]
The lower bound follows because the channel condition implies \(\sum_c\|A_c u\|^2\ge c_1\|u\|^2\), on the indicated real or complex space.
These row norms have uniformly integrable squares over all unit vectors, sizes and site orderings.
In fact truncating and centering the whole raw components at a fixed large cutoff produces a sum \(Z_i\) with \(\sup\mathbb E\|Y_i-Z_i\|^2\to0\) as the cutoff grows.
At fixed cutoff \(\sup\mathbb E\|Z_i\|^4<\infty\), by expansion using independence and centering, \(\sum_j\|x_j\|^2=1\) and fixed channel size.
Using \(\Pr(\|Y_i\|>L)\le C/L^2\), the tail second moment is bounded by twice the squared approximation error plus \(2(\mathbb E\|Z_i\|^4)^{1/2}\sqrt C/L\).
It follows that there are constants \(c_2,c_3>0\) with \(\Pr(\|Y_i\|\ge c_2)\ge c_3\) uniformly.
By a scalar lower tail for the independent indicators, \(\|H_{IJ}x\|\ge c_4\) except on an \(\exp(-c_5 N)\) event on the size guard.

Choose \(M\ge2\) large in terms of \(D\).
The unconditional Hilbert--Schmidt second moment gives \(\Pr(\|H_N\|>N^M)=O(N^{1-2M})\).
On its complement \(\|H_{IJ}\|\le N^M\).
A net of radius \(c_4/(2N^M)\) in the unit sphere of \(V\) costs at most \(\exp(2hN(M+O(1)))\), hence is absorbed by the single-vector exponent after fixing \(h\) sufficiently small.
Take the net conditional on the old block, before applying the rectangular tests.
Intersect afterwards with the unconditional norm guard.
Thus \(\|H_{IJ}x\|\ge c_4\|x\|/2\) simultaneously on \(V\) except on an \(O_D(N^{-D})\) event after enlarging \(M\).
No new law is conditioned on a norm guard to draw the rows.

<a id="observation"></a>
## A polynomial lower bound for the mass on marked sites

For any unit eigenvector \(w=(w_I,w_J)\) with energy within \(\eta\) of \(E\), put \(x=P_V w_J\).
The \(J\)-row equation and the spectral theorem give \(\|w_J-x\|\le r^{-1}(\eta+N^M\|w_I\|)\).
The \(I\)-row then gives
\[
 \|H_{IJ}x\|\le (N^M+|E|+\eta)\|w_I\|+
                 N^M r^{-1}(\eta+N^M\|w_I\|).
\]
For \(L=2M+\kappa+2\), \(\eta\le N^{-L}\) and \(\|w_I\|\le N^{-L}\) would imply \(\|x\|\to1\) and \(\|H_{IJ}x\|\to0\), contradicting the preceding uniform lower bound.
This also excludes that case when \(V=0\).
Thus the marked mass satisfies \(\|w_I\|\ge N^{-L}\) on the good event, including for every vector in a repeated eigenspace.

<a id="coarea"></a>
## Using the marked diagonal law

Conditional on all labels, every selected diagonal coordinate at a marked site has its fixed bounded density and remains independent of the other actual draws.
The [one-coordinate coarea and differentiability argument](Yin_C_F0378_v1.md#argument) therefore applies to each of those coordinates.
When a near eigenvector exists on the good event, some marked site has squared mass at least \(N^{-2L-1}\), hence some marked coordinate detects its ordered eigenvalue with absolute derivative at least \(c N^{-(2L+3/2)}\).
Use the coarea bound on the derivative event without conditioning any raw draw on the good event or on the identity of a chosen eigenvector.
Sum over the at most \(gN\) eligible coordinates, each with a perturbation of rank at most \(m\), and then average the labels.
This bounds the probability of a near eigenvalue by
\[
                   O_D(N^{-D})+C N^{2L+5/2}\eta .
\]
Choosing \(\eta=N^{-K_D}\) with \(K_D>2L+5/2+D\) proves the stated floor.
The [original polynomial clipping and upper bound](Yin_C_F0378_v1.md#ordinary) complete both the finite-value and minus-infinite-value conclusions.

## Current assessment
[Selected decision](#decision-marked-sites-reviewed)

## Assessment history

### Decision marked-sites-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:04 |
| status | open |
| reason | Independent original rectangular rows prevent a low eigenvector from avoiding every site with the smooth detecting diagonal components. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Mixed diagonal laws](#statement) | Any positive absolutely continuous component on each detecting color, arbitrary original two-moment uppers, every prescribed real energy and full-sequence ordinary convergence. |
| argument | [Conditional complementary window](#argument) | Marked component sampling, rescaling the native pencil, finite-variance mean counting and the actual conditional diagonal laws. |
| support | [Original rectangular tests](#rectangle) | Uniform two-moment lower probability, independent marked rows and the polynomial-norm net cap. |
| support | [Mass on marked sites](#observation) | Actual eigenvector equations and the polynomial overlap on every eligible eigenspace. |
| support | [Coordinate coarea](#coarea) | Marked-coordinate derivatives, unconditioned guard failures and summable original floors. |

### Decision marked-sites-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:07 |
| status | proved |
| reason | Original rectangular rows force polynomial mass on sites carrying the selected smooth components. Individual-coordinate integration then gives summable least-value failures. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Positive smooth diagonal components](#statement) | Pure-state detection, arbitrary independent finite-variance Hermitian upper laws, finite-second-moment diagonals and full-size ordinary convergence. |
| argument | [Random complement](#argument) | Correct conditional diagonal laws, rescaled common auxiliary polynomial and a thin complementary spectral space. |
| support | [Fresh marked physical rows](#rectangle) | Uniform integrability under the original laws, row small balls, conditional finite nets and original norm exceptions. |
| support | [Detecting the ordinary determinant](#coarea) | Polynomial mass in all near eigenvectors, genuine marked coordinate densities and arbitrary coupling. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0384_v2.md#marked-components-whole-proof) | Both moment and density scopes, repeated eigenvalues, normalization and full-sequence conclusions. |
