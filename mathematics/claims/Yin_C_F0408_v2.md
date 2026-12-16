---
author: Yin
---

# Site relations and signed coefficients for a pencil with arbitrary drift

<a id="statement"></a>
## The input and output site maps can differ

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) with centered strict upper entries of second absolute moment \(1/n\), (L-off) and (D-trunc).
Write \(X_j\) for the zero-diagonal parts and let
\[
         M=D\otimes1_n+\sum_{j=1}^g B_j\otimes W_j,\qquad
                 A=(D,B_1,\ldots,B_g)
\]
for deterministic tuples from a fixed compact set satisfying [strict expansion](Yin_C_F0424_v1.md#statement), with all \(g\ge1\) noise coefficients nonzero.
For \(i\ne l\) put \(\rho_{il,j}=n\mathbb E[(W_j)_{il}^2]\), where the square is inside the expectation.
Use \(d_n(\sigma),r(A,\sigma)\) as in that statement.
The independent choice of a tuple and of the following parameter families before observing the data is also allowed with the same uniform bounds.

Use the [site hypotheses](Yin_C_F0408_v1.md#statement), replacing the monic pencil by \(M\).
Explicitly, \(T_i(t)\) are uniformly bounded and uniformly Lipschitz deterministic functions into the \(q\)-square matrices on a fixed compact subset of a finite-dimensional Euclidean space.
Set \(\mathcal T(t)=\operatorname{diag}_i T_i(t)\) in site order.
For \(\kappa,\epsilon>0\) there are \(\delta,\gamma>0\) such that for **each fixed** cap \(L<\infty\), with probability tending to one the following holds simultaneously.
If \(|F|\le\delta n\) and there are \(t,u,v\) with
\[
 \begin{split}
  \kappa 1_q\preceq\sum_{l\notin F}u_l u_l^*&\preceq1_q,\qquad
  \kappa 1_q\preceq\sum_{l\notin F}v_l v_l^*\preceq1_q,\\
             \max_{l\notin F}(\|u_l\|+\|v_l\|)&\le L/\sqrt n,\\
   \|M u\|+\|M^{\mathsf T}v\|
                  +\|\pi_{F^c}(u-\mathcal T(t)v)\|&\le\gamma ,
 \end{split}                                                           \tag{1}
\]
then
\[
                       \min_\sigma(d_n(\sigma)+r(A,\sigma))<\epsilon . \tag{2}
\]
There is no bound on the coordinates on \(F\).
This assertion concerns the signed alternatives, without requiring that one common site map act on both sides of the drift.

<a id="law"></a>
## Uniform comparison even for arbitrary output maps

For site matrices \(T_l,H_i\) of norm bounded by a fixed \(K\), set
\[
      Z=\sum_j B_j\otimes X_j,\qquad
      F_n(T,H)=n^{-1}\|Z\mathcal T-\mathcal H Z^{\mathsf T}\|_{\rm HS}^2 ,
                  \qquad \mathcal H=\operatorname{diag}_i H_i.
\]
In this section the \(T_l\) too may be arbitrary.
With probability tending to one,
\[
                 \sup_{T,H}|F_n(T,H)-\bar F_n(T,H)|=o(1),              \tag{3}
\]
where \(\bar F_n\) is the expectation at each fixed pair of lists, namely the second line of (3) in [the coefficient test](Yin_C_F0424_v1.md#statement).
Indeed this formula follows by expanding the squared norm on each oriented edge and using centering and independence across colors.

Here is the uniformity argument.
Each unordered edge contributes a nonnegative independent summand before division by \(n\) at fixed lists.
It is bounded by \(C\sum_j |(X_j)_{il}|^2\).
Discard edges on which any modulus exceeds a fixed \(\eta>0\).
The total discarded envelope divided by \(n\) tends to zero in mean by (L-off), by using the largest modulus on an edge.
The retained summands are bounded by \(C'\eta^2\) and their total expectation is \(O(n)\).
For each fixed tolerance \(s>0\) the probability of a deviation of their sum by \(sn\) is at most
\[
                           2\exp(-c_s n/\eta^2).
\]
Indeed let \(b=C'\eta^2\), and apply the exponential Markov estimate with parameters \(\pm u/b\), \(0<u<1\).
For \(0\le x\le b\), \(e^{\pm ux/b}\le1\pm ux/b+2u^2 x/b\), so the log moment of the centered sum is bounded above by \(C u^2 n/b\).
Take \(u\) sufficiently small in terms of \(s\).

For a fixed small mesh in the maximum site norm, nets for the two lists have cardinality at most \(\exp(C_{\rm mesh} n)\) by finite dimensionality at each site.
The Lipschitz constant of \(F_n\) for this metric is at most \(C n^{-1}\sum_j\|X_j\|_{\rm HS}^2\), bounded by a fixed constant with probability tending to one by the [input truncation](Yin_C_F0408_v1.md#input), equation (4) there.
The expected version is bounded by the second moments.
Use the mesh needed for \(s\), then take \(\eta\) small enough for the union bound.
This proves (3) by letting \(s\) tend to zero slowly.
In particular we may use (3) on the site maps fitted from the observed vectors and edges.

<a id="projection"></a>
## Fitting two graphs

We give the changes in the [projected covariance proof](Yin_C_F0408_v1.md#projection).
The [two joint noise margins](Yin_C_F0424_v1.md#pairs) are uniform and positive.
Write \(\mathcal M\) for the sitewise direct sum of \(M,M^{\mathsf T}\).
Form the [row covariances](Yin_C_F0408_v1.md#covariance) \(C_i\) from \(x_l=(u_l,v_l)\) off \(F\), zero on \(F\), using the complex second moments of
\[
              \binom{w B_j u_l}{\bar w B_j^{\mathsf T}v_l},
                          \qquad w=\sqrt n(X_j)_{il},
\]
summed over \(l,j\), with the same auxiliary unit-variance rule for \(i=l\).
The marginal covariances are bounded and bounded below by a fixed positive multiple of the identity by (1) and the joint margins.
Take \(H_i\) equal to the upper right block times the inverse lower right block of \(C_i\).
They are uniformly bounded independently of \(L\).
With \(G_i=\binom{H_i}{1_q}\), the same Schur inequality gives \(C_i\succeq c G_i G_i^*\).

For each sufficiently small fixed \(a>0\) use the projected covariance proof through (9) there.
It supplies small \(\delta,\gamma>0\) independently of \(L\).
With probability tending to one, for every witness in (1) there is a set \(J\subset F^c,\ |J|\le2an\), complement \(I\), and a projection \(P\) on the doubled output over \(I\) satisfying
\[
 \begin{split}
       \operatorname{rank}P&\ge q|I|-Ca n-o(n),\\
       \operatorname{Tr}(P\operatorname{diag}_{i\in I} C_i)&\le an .
 \end{split}                                                           \tag{4}
\]
Also \(P\) kills the image under \(\mathcal M_{I,I}\) of the direct sum of the graphs \(\binom{T_i(t')}{1_q}\) at a net parameter within \(a\) of \(t\).

Indeed the sampling estimate (7) there uses just the cap, the bounded row covariance and the two margins.
The net argument on the old part projects away the full images of the unrestricted columns and of those graphs under the **actual** \(\mathcal M_{I,I}\).
Its norm bound after projection uses bounded drift and the projections away from the large diagonals and high left singular spaces, with the same rank cost.
The error relative to a graph is therefore bounded by \(C(\gamma+\eta')\) with net mesh \(\eta'\).
In the cross rectangle \(I,J\) there is no drift term.
Thus the covariance comparison (10)–(11), Gaussian coupling, erasures and cardinality estimates are unchanged with the indicated uniform bounds.
In particular the sampling fraction, erasure fractions and mesh can be taken below \(a\) in the order given there, before fixing the cap.

<a id="identification"></a>
## Reading the drift and noise separately

Let \(\Pi=\operatorname{diag}_{i\in I}\Pi_i\) project onto the orthogonal complements of the graphs of \(H_i\).
By the [projection comparison](Yin_C_F0408_v1.md#identify) through (13) there,
\[
                 \|P-\Pi\|_{\rm HS}^2\le Ca n+o(n),\qquad
                      \sum_{i\in I}\|H_i\|_{\rm HS}^2\ge c_1 n .        \tag{5}
\]
In detail, \(G_i^*G_i\succeq1_q\), so \(\operatorname{Tr}(P(1-\Pi))\le Ca n\) by (4).
The ranks give the squared distance estimate, hence \(\sum_i\operatorname{Tr}(\Pi_i C_i)\le C\sqrt a\, n+o(n)\) over \(I\) by Hilbert–Schmidt Cauchy–Schwarz.
For a pair \((x,y)\) the norm of \(x-H_i y\) is at most \(C\|\Pi_i(x,y)\|\).
Using \(\|x\|^2\le2\|H_i y\|^2+2\|x-H_i y\|^2\) with the two covariance margins and small \(a\) gives the second estimate with fixed \(c_1>0\), independent of \(a,L\).

Retain columns only at sites of \(I\) with all diagonal inputs of magnitude at most one.
The matrix \(\mathcal M_{I,I}\) on these columns is bounded in norm up to an error of Hilbert–Schmidt norm \(o(\sqrt n)\), by the same input truncation and boundedness of \(D\).
Multiply on the right by the site graphs \(\binom{T_l(t')}{1_q}\) on the retained sites.
Projection by \(P\) gives zero.
Thus projection by \(\Pi\) gives Hilbert–Schmidt norm at most \(C\sqrt{an}+o(\sqrt n)\) by (5), since the projection difference has norm at most two on the error.
The same estimate holds with \(t\) in place of \(t'\) by the uniform Lipschitz bound.
Apply the maps \((x,y)\mapsto x-H_i y\), which annihilate the complementary projections.

The diagonal blocks of the resulting matrix are \(D T_i(t)-H_i D^{\mathsf T}\) up to errors with total squared norm \(o(n)\) by (D-trunc).
Restoring the missing sites in this deterministic drift expression costs at most \(Ca n+o(n)\) in squared norm.
The off-diagonal blocks are precisely those of \(Z\mathcal T-\mathcal H Z^{\mathsf T}\) with \(\mathcal T=\mathcal T(t)\).
Restoring all missing rows and columns costs \(O(\sqrt{an})+o(\sqrt n)\) in Hilbert–Schmidt norm by the bounded part and the error decomposition of the \(X_j\), since at most \(2an+o(n)\) sites are missing on either side.
Consequently
\[
       n^{-1}\sum_i\|D T_i(t)-H_i D^{\mathsf T}\|_{\rm HS}^2
                              +F_n(T,H)\le Ca+o(1).
\]
Use (3) and the second bound in (5).
By [the three-site sign argument](Yin_C_F0424_v1.md#triangles) this implies (2) if \(a\) was chosen sufficiently small in terms of \(\epsilon\) and the uniform bounds, which do not use \(L\).
All estimates for fixed deterministic prior data are uniform, so conditioning on independent prior choices gives the same conclusion.

## Current assessment

[Selected decision](#decision-arbitrary-reviewed)

## Assessment history

### Decision arbitrary-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:37 |
| status | open |
| reason | The projected covariance fixes a separate output map at each site. A uniform estimate on all bounded pairs of map lists allows their use in the reflected coefficient test. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Site test](#statement) | Strict expansion with arbitrary drift, independent specifications and all cap choices. |
| argument | [Uniform energy](#law) | Full proof beginning with truncation and two independent lists in the nets. |
| support | [Projection](#projection) | Separate graph maps from the fitted row covariance. |
| support | [Identification](#identification) | Reading the two residuals and applying the sign test. |
| dependency | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments and negligibility conditions. |
| dependency | [Coefficient criterion](Yin_C_F0424_v1.md#statement) | Strict expansion, distances and uniform separation. |
| dependency | [Site setting](Yin_C_F0408_v1.md#statement) | Original site hypotheses and conventions. |
| dependency | [Input truncation](Yin_C_F0408_v1.md#input) | Decomposition (4) and clipped row bounds only. |
| dependency | [Projected rows](Yin_C_F0408_v1.md#projection) | Gaussian comparison and nets through (9), with the bounded drift change here. |
| dependency | [Joint margins](Yin_C_F0424_v1.md#pairs) | Both noise kernel bounds without a drift hypothesis. |
| dependency | [Covariance](Yin_C_F0408_v1.md#covariance) | Sampling and graphs of the row covariances. |
| dependency | [Projection comparison](Yin_C_F0408_v1.md#identify) | Rank, graph and norm estimates through (13). |
| dependency | [Three sites](Yin_C_F0424_v1.md#triangles) | Synchronization in the two-sided drift equation. |

### Decision arbitrary-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T18:41 |
| status | proved |
| reason | Truncation at a fixed small cutoff pays for both site lists. The projected covariance supplies the second list even for singular drift. Independent inspection verifies the error bounds and parameter order. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Site test](#statement) | Strict expansion with arbitrary drift, independent specifications and all cap choices. |
| argument | [Uniform energy](#law) | Full proof beginning with truncation and two independent lists in the nets. |
| support | [Projection](#projection) | Separate graph maps from the fitted row covariance. |
| support | [Identification](#identification) | Reading the two residuals and applying the sign test. |
| dependency | [Array model](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments and negligibility conditions. |
| dependency | [Coefficient criterion](Yin_C_F0424_v1.md#statement) | Strict expansion, distances and uniform separation. |
| dependency | [Site setting](Yin_C_F0408_v1.md#statement) | Original site hypotheses and conventions. |
| dependency | [Input truncation](Yin_C_F0408_v1.md#input) | Decomposition (4) and clipped row bounds only. |
| dependency | [Projected rows](Yin_C_F0408_v1.md#projection) | Gaussian comparison and nets through (9), with the bounded drift change here. |
| dependency | [Joint margins](Yin_C_F0424_v1.md#pairs) | Both noise kernel bounds without a drift hypothesis. |
| dependency | [Covariance](Yin_C_F0408_v1.md#covariance) | Sampling and graphs of the row covariances. |
| dependency | [Projection comparison](Yin_C_F0408_v1.md#identify) | Rank, graph and norm estimates through (13). |
| dependency | [Three sites](Yin_C_F0424_v1.md#triangles) | Synchronization in the two-sided drift equation. |
| review | [Independent review](../audits/reviews/Yin_R_F0412_v2.md#finding) | Uniform estimate over all bounded site lists, projection and signed coefficient conclusion for arbitrary drift. |
