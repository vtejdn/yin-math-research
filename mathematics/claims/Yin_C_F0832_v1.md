---
author: Yin
---

# Positive Gaussian corrections and correlated pairs of columns

<a id="statement"></a>
## The same sharp ranks with a positive semidefinite correction

In the [rank and amplitude test](Yin_C_F0831_v1.md#statement) for [regularization in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) the two Gaussian matrices can coincide.
Thus a **positive semidefinite** correction with the same singular weights in its middle factor gives the same uniform guarantee, with precisely the same necessary and sufficient condition.
We give a more general statement.

Use \(N=mn\), \(k=o(n)\), and let \(F_n\) be any complex matrix of order \(N\).
Condition on the data at this size, including \(F_n\), \(k\) and numbers \(d_i\in\mathbb C\), \(1\ge |d_1|\ge\cdots\ge |d_k|\).
Write \(b_i=-\log|d_i|\), taking \(+\infty\) at zero.
Let \(G,H\) have columns \(g_i,h_i\in\mathbb C^N\).
The pairs \((g_i,h_i)\) are conditionally independent over \(i\).
Each is a centered jointly circular complex Gaussian vector, with
\[
             \mathbb E[g_i g_i^*\mid\text{data}]
               =\mathbb E[h_i h_i^*\mid\text{data}]=I_N/n.
\]
Joint circularity means invariance under multiplying both vectors by the same unit scalar.
Allow singular covariances and every admissible cross covariance, including \(h_i=g_i\).
Use arbitrary couplings of the resulting one-size laws.

For \(T_n=F_n+G\operatorname{diag}(d_i)H^*\) we have, almost surely in local area measure,
\[
  \frac{\log|\det(zI-T_n)|-\log|\det(zI-F_n)|
              -\sum_{i=1}^k(\log^-s_i^\uparrow(zI-F_n)-b_i)^+}{N}
                            \longrightarrow0 .                         \tag{1}
\]
Here \(s_i^\uparrow\) uses increasing singular values, and all summands at \(b_i=\infty\) are zero.
If \(H=G\) a normal middle matrix chosen before the Gaussian draw is allowed, with \(d_i\) its eigenvalues in the given order, by using its orthonormal eigenbasis in the columns of \(G\).
In particular \(d_i\ge0\) gives the positive case.
We also give a [fixed positive correction tending to zero in norm](#positive) on an existing kernel.

<a id="argument"></a>
## Removing the dependence on selected pairs of columns

Fix a level off the spectrum, \(L=(zI-F_n)^{-1}\), \(D=\operatorname{diag}(d_i)\), and use decreasing singular values \(s_i=s_i^\downarrow(L)\).
The determinant ratio is \(\det(I_k-H^*LGD)\).
The exponential of the sum in (1) is
\[
                     Q=\prod_{i=1}^k\max(1,s_i |d_i|).
\]
Use \(1\le k\le n\), the zero case being immediate.
There is a fixed \(M\ge1\) such that \(\|G\|,\|H\|\le M\) except with probability \(O(e^{-n})\) by the [Gaussian net estimate](Yin_C_F0627_v1.md#gaussian) applied to their separate laws.
The exterior power expansion of the determinant gives the upper bound \((1+M^2)^k Q\), without any use of independence between the two matrices.
Indeed the absolute trace in exterior order \(j\) is at most \(\binom{k}{j} M^{2j}\prod_{i\le j}s_i|d_i|\).

Set \(c=(2M^2)^{-1}\), take \(a\) to count the indices with \(s_i|d_i|>c\), and use \(I=[a]\).
For each \(i\in I\) make two independent copies \((g_i',h_i')\), \((g_i'',h_i'')\), independent also between indices and of the untouched pairs.
Replace the \(i\)-th pair by
\[
                    \frac{(g_i',h_i')+w_i(g_i'',h_i'')}{\sqrt2}
\]
using independent uniform unit phases \(w_i\).
For fixed phases the conditional joint Gaussian law is unchanged by circularity and the identical covariance.

Expand the determinant ratio in principal minors.
It has degrees between \(-1\) and \(1\) separately in each \(w_i\), since a selected column and its corresponding row occur at most once.
The coefficient of \(\prod_{i\in I} w_i\) uses only principal minors containing every selected index.
Each selected column in \(G\) is taken from \(g_i''\) and each corresponding row in \(H^*\) from \((h_i')^*\), with total factor \(2^{-a}\).
These two selected lists are now independent, including when the original two matrices were identical.

Let \(L=V\Sigma W^*\) in singular bases with positive diagonal \(\Sigma\).
The selected parts of \(W^*G''\) and \(V^*H'\) have independent circular entries of variance \(1/n\).
In the coefficient just obtained, multiply each of the first \(a\) rows of the first selected list and each of the first \(a\) rows of the conjugate of the second selected list by further independent unit phases.
This leaves the law of the coefficient unchanged.
Extract degree one in all the new phases.
The resulting coefficient has modulus
\[
  2^{-a}\left(\prod_{i\le a}s_i|d_i|\right)
     |\det G_a|\,|\det H_a|\,
     |\det(I_{k-a}-H_0^* L_0 G_0 D_0)| ,                              \tag{2}
\]
where \(G_a,H_a\) are the two selected top squares in these bases.
Here \(G_0,H_0,D_0\) use the untouched indices and \(L_0\) is \(L\) with the first \(a\) singular values replaced by zero.
Indeed a principal term with indices \(I\cup J\) expands through a singular index set of that size.
The new phases require this set to contain \([a]\), all used on the selected columns in both row expansions.
The first squares then factor out by Laplace expansion, with the remaining determinants using only rows beyond \(a\).
Summing these remaining products first over the extra singular indices and then over \(J\) gives the final determinant by Cauchy–Binet and the principal minor expansion.
The common sign before absolute values is \((-1)^a\).
The new degrees are at most one per phase.

On the event that the two untouched norms are at most \(M\), the last product \(H_0^* L_0 G_0 D_0\) has norm at most \(1/2\), since \(s_{a+1}|d_{a+1}|\le c\) when \(a<k\).
The last determinant in (2) therefore has modulus at least \(2^{-(k-a)}\).
The empty case uses determinant one.
The product in parentheses is at least \(c^a Q\).
Thus the loss before the two independent square volumes is \(O(k)\) on the logarithmic scale.
This explains the choice of the cutoff below one even when the directions with product between \(c\) and one contribute nothing to \(\log Q\).

For the probability estimate take \(0<\alpha<1/2\).
A polynomial of degree at most two on the unit circle has inverse \(\alpha\)-moment of its modulus at most \(C_\alpha\) times the inverse \(\alpha\)-power of the modulus of its leading coefficient.
Indeed factor it and use Cauchy–Schwarz, since the integrals of \(|w-u|^{-2\alpha}\) are uniformly bounded in complex \(u\).
For \(1/2\le |u|\le2\) use the chord distance to \(u/|u|\) times \(1/\sqrt2\) as a lower bound for \(|w-u|\).
Outside that annulus use \(1/2\).
Use infinite upper bounds at a zero requested coefficient.
Multiplying the first Laurent polynomials by the phases themselves reduces the requested degrees to leading coefficients of degree two.
Iterate this inequality with the original phases, then in expectation introduce and use the new phases on the selected lists.
The event on the untouched norms is independent of every phase and of the two selected lists.
For the resulting two determinants in (2), the [square Gaussian computation](Yin_C_F0627_v1.md#gaussian) gives the product bound \(C_\alpha^{2a}(n^a/a!)^\alpha\) on their inverse moments.
Hence on imposing the untouched norm event the expectation of the inverse \(\alpha\)-power of the ratio, multiplied by its event indicator, is at most
\[
                        Q^{-\alpha}\exp(C_\alpha' k\log(e n/k)).
\]
Here \(a\log(e n/a)\le k\log(e n/k)\).
At \(a=0\) the last determinant bound suffices directly.
Markov and the two norm bounds give error \(O(k\log(e n/k)+\log n)\) in logarithms at the fixed level except with conditional probability \(O(n^{-12})\).
The constants are independent of the correlations.
Integrating on each disk, then applying Markov at bad area \(n^{-2}\) and summing, gives (1) on almost every path since \(k=o(n)\).
All the [sufficiency and necessity arguments after the log comparison](Yin_C_F0831_v1.md#oscillation), including the explicit examples, depend on the corrections only through (1) and the [criterion for potential differences](Yin_C_F0510_v1.md#centering).
Thus they apply to every such choice of the pairs.

<a id="positive"></a>
## Positive semidefinite corrections of vanishing norm

Take the [kernel construction for nested inputs](Yin_C_F0828_v1.md#statement) with \(\pi=UU^*\) of rank \(k=o(n)\) almost surely on \(qn\) coordinates.
Take independent \(N\)-by-\(qn\) and \(qn\)-square matrices \(G,Z\) with independent centered circular Gaussian entries of variance \(1/n\), independent of the original data within each size.
In place of two independent outside lists use
\[
                            F_n+G\pi Z^*\pi Z\pi G^*.                  \tag{3}
\]
The correction is positive semidefinite and has norm tending to zero almost surely, and rank exactly \(k\) eventually almost surely.
Indeed conditionally on the original data \(Z_0=U^*ZU\) is a \(k\)-square Gaussian of the same variance.
The [compressed estimates (12)](Yin_C_F0828_v1.md#amplitude) give \(\|Z_0\|=o(1)\) and \(J_k(Z_0^{-1})=o(n)\) on nonempty sizes.
The outside \(GU\) has bounded norm eventually and full column rank when \(k\le n\), almost surely.
After revealing \(Z_0\), use (1) with identical outside lists and the normal middle matrix \(Z_0^*Z_0\), whose norm is at most one eventually.
The sum of all attenuation costs is then \(2J_k(Z_0^{-1})=o(n)\).
Thus (3) has the same two-level criterion as [the unweighted independent correction (9)](Yin_C_F0828_v1.md#gaussian).
In particular both sufficient ranks there apply.
This covers every fixed nested input under qualitative (L-off) and (D-trunc) by the [deterministic rank choice](Yin_C_F0828_v1.md#floor).

For an affine reference realization and an affine \(L_0\) defining \(\pi=\pi_{\ker L_0^*}\), (3) has a single fixed affine realization by the [triangular projection construction](Yin_C_F0828_v1.md#amplitude).
Use three successive pairs of equations \(L_0r_j+v_j=b_j,\ L_0^*v_j=0\) with right sides \(G^*y,\ Zv_1,\ Z^*v_2\), respectively, for input column \(y\).
Take the output \(Gv_3\) as an addition to \(F_n y\), using the negative output block in the Schur convention.
All three pairs are consistent and fix their \(v_j=\pi b_j\) on every solution.
The appended triangular denominator is injective at the free tuple, and the added term vanishes there.
Each Gaussian block can be formed from two independent GUE letters as in the original construction.
Thus this is a fixed positive correction to the output, and its limit statement concerns that corrected output on the singular sizes.

## Current assessment

[Selected decision](#decision-positive-correction-reviewed)

## Assessment history

### Decision positive-correction-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:31 |
| status | open |
| reason | The paired phase argument for correlated Gaussians and the positive fixed correction await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Correlated corrections](#statement) | Arbitrary proper complex Gaussian column pairs with independent pairs, including identical lists and normal middle factors. |
| argument | [Conditional comparison](#argument) | Selection by singular product, separation by phases and the two square determinants. |
| support | [Positive realization](#positive) | A fixed positive semidefinite correction of vanishing norm at the two sufficient ranks. |
| dependency | [rank and amplitude test](Yin_C_F0831_v1.md#statement) | Ranks, amplitudes, budgets and sharp uniform scope. |
| support | [regularization in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized convergence in the presence of finite kernels. |
| dependency | [square Gaussian computation](Yin_C_F0627_v1.md#gaussian) | Norm and square determinant bounds for the Gaussian lists. |
| dependency | [sufficiency and necessity arguments after the log comparison](Yin_C_F0831_v1.md#oscillation) | Oscillation proof and necessity tests once the determinant comparison is available. |
| dependency | [criterion for potential differences](Yin_C_F0510_v1.md#centering) | Potential differences and weak limits. |
| dependency | [kernel construction for nested inputs](Yin_C_F0828_v1.md#statement) | Singular projections and free value. |
| dependency | [triangular projection construction](Yin_C_F0828_v1.md#amplitude) | Small compressed Gaussian, fixed affine realization of successive projections. |
| dependency | [the unweighted independent correction (9)](Yin_C_F0828_v1.md#gaussian) | Identification of the criterion after a sublinear total log cost. |
| dependency | [deterministic rank choice](Yin_C_F0828_v1.md#floor) | Applicable rank for any fixed nested expression. |

### Decision positive-correction-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:35 |
| status | proved |
| reason | Independent review verifies the separation by paired phases before the second coefficient extraction, the determinant estimate at all correlations and the positive fixed realization. Identical outside Gaussian lists therefore suffice with the same rank criterion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Correlated corrections](#statement) | Arbitrary proper complex Gaussian column pairs with independent pairs, including identical lists and normal middle factors. |
| argument | [Conditional comparison](#argument) | Selection by singular product, separation by phases and the two square determinants. |
| support | [Positive realization](#positive) | A fixed positive semidefinite correction of vanishing norm at the two sufficient ranks. |
| dependency | [rank and amplitude test](Yin_C_F0831_v1.md#statement) | Ranks, amplitudes, budgets and sharp uniform scope. |
| support | [regularization in Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularized convergence in the presence of finite kernels. |
| dependency | [square Gaussian computation](Yin_C_F0627_v1.md#gaussian) | Norm and square determinant bounds for the Gaussian lists. |
| dependency | [sufficiency and necessity arguments after the log comparison](Yin_C_F0831_v1.md#oscillation) | Oscillation proof and necessity tests once the determinant comparison is available. |
| dependency | [criterion for potential differences](Yin_C_F0510_v1.md#centering) | Potential differences and weak limits. |
| dependency | [kernel construction for nested inputs](Yin_C_F0828_v1.md#statement) | Singular projections and free value. |
| dependency | [triangular projection construction](Yin_C_F0828_v1.md#amplitude) | Small compressed Gaussian, fixed affine realization of successive projections. |
| dependency | [the unweighted independent correction (9)](Yin_C_F0828_v1.md#gaussian) | Identification of the criterion after a sublinear total log cost. |
| dependency | [deterministic rank choice](Yin_C_F0828_v1.md#floor) | Applicable rank for any fixed nested expression. |
| review | [Independent review](../audits/reviews/Yin_R_F0836_v1.md#finding) | Independent review of correlated column pairs, the sharp positive correction and a fixed expression vanishing in norm. |
