---
author: Yin
---

# A uniform rectangular test for two types of sites

<a id="statement"></a>
## Recovering all but few coordinates linearly

Use the [independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) \(W_j\), with centered strict upper entries of second absolute moment \(1/n\), (L-off) and (D-trunc).
All site spaces are given Euclidean direct sum norms.
Use fixed complex linear maps on finite-dimensional complex inner product spaces
\[
                D,B_j:V\to H,\quad T:V\to L,\quad 1\le j\le g .
\]
Take \(K=\bigcap_j\ker B_j,\ V_0=K^\perp,\ V_1=\ker T\), and suppose \(K\cap V_1=0\).
Let \(P_0,P_1\) be orthogonal projections on \(H\) with \(P_1=I\).
Require the [weighted inequality (2)](Yin_C_F0493_v1.md#statement) for some fixed \(0<\rho<1/2\), all \(v\in[\rho,1-\rho]\) and all pairs \(E_s\subseteq V_s\) not both zero.
One can use the maps and projections constructed there.

Take **any** \(J\subseteq[n]\) of size between \(\rho n\) and \((1-\rho)n\).
Write \(s(i)=1\) on \(J\) and \(0\) elsewhere.
Admit inputs \(x_i\in V_0\) on \(J^c\) and \(x_i\in V\) on \(J\).
Let \(\mathcal A_J\) map \(x\) to the pair
\[
       \left(\left(P_{s(i)}\left(D x_i+
                     \sum_{j,l} W_{j,il} B_j x_l\right)\right)_{i=1}^n,
                    (T x_i)_{i\in J}\right) .                          \tag{1}
\]
For each fixed \(0<\theta<1\), there is \(c>0\) such that, except with probability \(O(e^{-c'n})\) for some \(c'>0\), simultaneously for all such \(J\),
\[
       \#\{i:\|x_i\|\ge1\}\ge\theta n
                         \quad\Longrightarrow\quad
                            \|\mathcal A_J x\|\ge c\sqrt n .             \tag{2}
\]
Moreover, on the same event for all large \(n\), for each \(J\) there are a set \(R_J\) of size at most \(\theta n\) and a linear map \(L_J\) of norm at most \(n^2\) with
\[
                      \pi_{R_J^c} x=L_J\mathcal A_J x                   \tag{3}
\]
for every admitted input.
Here \(\pi\) is coordinate restriction, keeping all channels.
These constants may depend on the fixed maps.
Even when \(\mathcal A_J\) has a kernel, (3) controls unbounded inputs and does not require an inverse norm bound on \(R_J\).
We use this in [the almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).

<a id="cap"></a>
## Reducing to a bounded maximum off a small set

We may assume \(V_0,V_1\) are not both zero.
Otherwise the only possible inputs are on \(J\), with \(T\) injective there, and both claims follow directly.
Use the [uniform input bounds](Yin_C_F0399_v1.md#proof).
In particular, off any fixed positive fraction of rows (chosen for the vector), each zero-diagonal \(W_j^\circ\) maps any scalar \(y\) to entries bounded by \(C\|y\|/\sqrt n\).
This holds for finitely many components and bounded maps by taking smaller exceptional fractions.
Also, above 3 the number of singular values of each \(W_j^\circ\) is below any prescribed positive fraction of \(n\), hence so for each principal restriction.
Apply the input bound to the zero-diagonal model.
By (D-trunc) and concentration of bounded independent indicators, the number of sites with any diagonal entry above any fixed positive cutoff in modulus is also below any fixed positive fraction of \(n\).
All these estimates have exponentially small failure and will be imposed at finitely many fixed choices.

We first explain what normalization will suffice.
Fix \(\beta=\rho/4\), and take \(\delta>0\) small enough in terms of the maps, \(\theta,\rho\).
It can be decreased further by fixed amounts before proceeding.
Suppose the hypothesis in (2) holds and \(\|\mathcal A_J x\|\le c\sqrt n\), for \(c\) to be made sufficiently small.
Take \(F\) to be the \(\lfloor\delta n\rfloor\) largest sites by input norm and \(a\ge1\) their smallest norm, taking \(\delta<\theta/2\).
On \(V_0\) the combined noise map is bounded below and on \(V\) the combined map of the noise and \(T\) is bounded below.
Consequently on at least \(\delta n/2\) sites in \(F\) we have \(\max_j\|B_j x_l\|\ge c_0 a\), for fixed \(c_0>0\).
Indeed the failed sites must be in \(J\) with \(\|T x_l\|\ge c_0 a\), too few by the residual if \(c\) is small.

Take \(\lfloor\beta n\rfloor\) rows \(I\subset J\setminus F\).
Apply the [independent rectangle test (2)](Yin_C_F0428_v1.md#rows) to the arrays
\(u_{j,l}=B_j x_l/(a\sqrt n)\) on \(F\), zero on all other columns outside \(I\).
The entire space has dimension at most \(\delta n\dim V\).
Use exponent \(A_0=10\) there and choose \(\delta\) sufficiently small for this dimension, then take the count fraction \(\delta/2\) and threshold \(c_0\).
With exponentially small failure, uniformly in \(I,F\) by a union bound, more than half the rows in \(I\) give
\[
                     \left\|\sum_j\sum_{l\in F} W_{j,il} B_j x_l\right\|
                                    > h a
\]
for fixed \(h>0\), with \(j\) ranging over all colors.
Here \(P_1=I_H\).
Outside fewer than \(\beta n/8\) rows the contribution from \(F^c\) including drift is at most \(C_\beta\|x_{F^c}\|/\sqrt n\), by the input bounds, removing diagonal entries above one and using the squared norm bound for the other diagonal and drift terms.
Outside another \(\beta n/8\) rows the residual is at most \(C_\beta c\).
Thus for small enough \(c\) we obtain
\[
               \|x_{F^c}\|\ge b\sqrt n\, a
\]
for some fixed \(b>0\).
Dividing by \(\|x_{F^c}\|\) gives an input with norm one off \(F\), maximum there at most \(1/(b\sqrt n)\), and residual at most \(c/b\).
The order of choices allows \(b\) to depend on \(\delta\).

<a id="ranks"></a>
## Counting the directions after an old principal block is frozen

We prove that for sufficiently small fixed \(\delta>0\) and any fixed \(M<\infty\), except with exponentially small probability, no \(J\), set \(F\) of at most \(\delta n\) sites and admitted \(x\) satisfy
\[
      \|x_{F^c}\|=1,\qquad
         \max_{i\notin F}\|x_i\|\le M/\sqrt n,\qquad
                         \|\mathcal A_J x\|\le a_*                     \tag{4}
\]
for sufficiently small fixed \(a_*>0\).
There is no restriction on \(x_F\).
This finishes (2) using \(M=1/b\) and \(c<b a_*\) above.
The proof adapts the [rectangular projection estimate](Yin_C_F0399_v1.md#flat).

For a nonzero pair of subspaces \(E_s\subseteq V_s\) write \(r_s=\dim E_s\), \(\Pi_s=\pi_{E_s}\) for orthogonal projections, and set
\[
      \Phi=\sum_j\sum_{t=0,1} B_j\Pi_t B_j^*,\qquad
      C_s=P_s(D\Pi_s D^*+\Phi)P_s ,
\]
where in \(\Phi\) the index \(j\) runs over all noise colors and \(t\) over both types.
There are \(\lambda,\zeta>0\) such that if \(d_s\) counts eigenvalues of \(C_s\) at least \(\lambda\), then
\[
           (1-v)(d_0-r_0)+v(d_1-r_1)\ge 4\zeta
                               \qquad(\rho\le v\le1-\rho).              \tag{5}
\]
Indeed the ranks are the image dimensions in the weighted inequality.
The minimum of the positive weighted gain for the actual ranks is bounded below since there are only finitely many possible dimension lists and it suffices to test the two endpoints.
For the thresholded assertion take a convergent subsequence of any counterexamples as the threshold goes to zero, keeping the two input dimensions fixed.
Every positive eigenvalue at the limit is eventually counted.
This contradicts the rank bound with a smaller positive margin.

Let \(d=\dim V_0+\dim V_1\).
On \(F^c\) form \(y_i=\pi_{V_{s(i)}} x_i\), so \(\|x_{F^c}-y\|\le C a_*\) by the observation in (1).
The covariance \(Q\) is the direct sum of \(\sum y_i y_i^*\) on each type, summing only over the corresponding sites in \(F^c\).
For \(a_*\) small it has trace in \([1/2,1]\).
Use a large integer \(h\), with tiers \(\eta_1=1/(2d),\ \eta_{l+1}=\eta_l/h^2\) through \(d+1\).
There is a leading subspace \(E_0\oplus E_1\) of dimension \(r\ge1\) with eigenvalues at least \(\eta_r\), and remaining eigenvalues below \(\eta_{r+1}\).
Take the first index with this gap, counting absent eigenvalues as zero.
Divide \(F^c\) into \(h\) groups of size at most \(\lceil n/h\rceil\).
Some union \(U\) of at most \(d^2+1\) groups contributes covariance at least \(Q/h\).
Indeed the average belongs to the convex hull of the group covariances and Carathéodory's theorem gives such a representation, whose weighted sum is dominated by the unweighted sum of those groups.

Take nets of mesh \(\epsilon=c_1\eta_r/h\) for the two planes in projection norm and the unit ball of inputs on \(U\) with the cap \(M/\sqrt n\) in Euclidean distance.
Use centers in these sets and total cardinality at most \((C/\epsilon)^{C(1+|U|)}\) by packing.
Denote the approximating planes and projections by \(E'_s,\Pi'_s\), and the center for the **actual** \(x_U\) by \(w\).
Then
\[
       \sum_{l\in U} w_l w_l^*\succeq
         (\eta_r/h)(\Pi'_0+\Pi'_1)-C(\epsilon+a_*)I_V .                \tag{6}
\]
In fact add the two covariance inequalities for the projected inputs on \(U\) as operators on \(V\).
Both projections are approximated in norm and replacing \(y_U\) by \(w\) costs at most twice the vector error by Cauchy–Schwarz.

Write \(I=U^c\).
Freeze the zero-diagonal principal arrays on \(I\).
Let \(P=\bigoplus_{i\in I}P_{s(i)}\), and on the old sites set
\[
              A=P\left(I_I\otimes D+\sum_j W_{j,I}^\circ\otimes B_j\right),
\]
where the subscript \(I\) means principal restriction.
For each possible erasure set \(R\subseteq I\) of size at most \(4\tau n\), take the orthogonal projection \(\mathcal P\) in \(H^I\) perpendicular to the following spaces.

* The image under \(A\) of \(\bigoplus_{i\in I} E'_{s(i)}\).
* The image under \(A\) of all input columns on \(F\).
* All output coordinates on \(F\cup R\).
* The images under \(P\) of each high left singular space of \(W_{j,I}^\circ\), above 3, tensored with \(H\).

Use the common high singular count bound so that the last item costs at most \(\zeta n/2\) dimensions.
Choose \(\delta,\tau\) small and \(h\) large, independently of the cap, so the second and third items together cost at most \(\zeta n/2\) and \(|U|\dim H\le\zeta n\) for large \(n\).
Then \(\|\mathcal P A\|\le C\) since the high parts vanish.
Use primes on \(\Phi,C_s\) for the approximating planes.
For \(v=|J|/n\), (5) implies
\[
       \operatorname{Tr}\mathcal P\left(\bigoplus_{i\in I} C'_{s(i)}\right)
                                               \ge 2\zeta\lambda n .
\]
Indeed the count before dropping \(U\) exceeds the summed input dimensions by at least \(4\zeta n\), and each dimension removed can lose at most one unit of trace of the corresponding spectral projection.

The same trace with just the noise part satisfies
\[
       \operatorname{Tr}\mathcal P P(I_I\otimes\Phi')P\ge c_2 n .        \tag{7}
\]
To check this, let \(M_s\) be the coordinate projection on the old sites of type \(s\).
Annihilating the old image of that type gives
\[
 \mathcal P P(M_s\otimes D\Pi'_s)=
             -\sum_j \mathcal P P(I_I\otimes B_j\Pi'_s)
                                ((W_{j,I}^{\rm low}M_s)\otimes I_V),
\]
where the low part keeps singular values at most 3 of the old zero-diagonal array.
Take squared Hilbert–Schmidt norms and sum over the two types.
The drift trace is at most \(9g\) times the noise trace.
This proves (7) even if the two input planes overlap as spaces in \(V\).

<a id="cross"></a>
## Comparing the new rows at fixed accuracy

For the fixed center on \(U\), let
\[
                    Z_i=\sqrt n\sum_j\sum_{l\in U} W_{j,il} B_j w_l,
                                         \qquad i\in I.
\]
The rows are independent of each other and of the frozen data.
Their complex covariance is \(\sum_{j,l} B_j w_l w_l^* B_j^*\), summing over the same indices.
The operator in (7) compressed to the range of \(\mathcal P\) has bounded norm and hence at least \(c_3 n\) eigenvalues at least \(c_3>0\).
Using (6) for \(c_1\) small and \(a_*\le\epsilon\) gives at least \(c_3 n\) eigenvalues at least \(c_4\eta_r/h\) in the covariance of \(\mathcal P P Z\).
We need only centers satisfying (6).

Use independent centered real Gaussian rows \(G_i\) with the actual real covariances of the \(Z_i\), under realification.
As in the [cross row comparison](Yin_C_F0399_v1.md#cross), the covariance of \(\mathcal P P G\) plus its conjugation by multiplication by \(i\) gives the realification of the projected complex covariance.
Thus at least \(c_3 n/2\) real eigenvalues exceed or equal \(c_4\eta_r/(2h)\) by the eigenvalue sum inequality.
For fixed sets, centers and frozen data satisfying the old singular count bound,
\[
              \mathbb P\{\|\mathcal P P G\|\le c_5\sqrt{n\eta_r/h}\}
                                                    \le e^{-12n} .      \tag{8}
\]
Here \(c_5>0\) can be taken independent of \(h\) and the tier.
Indeed compare to the sum of squares of that many independent standard normals, using \(\mathbb E e^{-t G_0^2}=(1+2t)^{-1/2}\) for one such normal, first taking \(t\) large and then \(c_5\) small.

Use the same row coupling as in that comparison.
The cap on \(w_l\) bounds the size of each summand of \(Z_i\) by \(C M |W_{j,il}|\).
By (L-off), except on \(o(n)\) deterministic sites, their second moment tails sum to \(o(1)\) uniformly at some threshold tending to zero.
The covariances are bounded.
The fixed-dimensional Lindeberg argument there therefore couples each such row within \(c_5\sqrt{\eta_r/h}/8\) with arbitrarily small fixed failure probability for large \(n\), uniformly for the tests at this fixed cap.
This includes degenerate real covariances.
Make the couplings independently across rows conditionally on the old data, with failure probability small enough that more than \(\tau n\) failures have probability at most \(e^{-12n}\).
No particular erasures are conditioned on in (8).

For a putative witness to (4) erase these failures and the deterministic bad rows.
Erase also at most \(\tau n\) rows so that the unscaled cross input replacement \(x_U\mapsto w\) costs at most \(C_\tau\epsilon\) in total output norm, by the uniform zero-diagonal row bound.
Erase at most \(\tau n\) sites with a diagonal entry above a fixed \(a_*\) in modulus.
This fits in \(R\).
Outside \(F\) the retained diagonal terms cost at most \(C a_*\) in norm by the normalization.
The values on \(F\) never have to be bounded.
Projection kills their old image and their diagonal output.
On \(I\setminus F\), the norm of the input off its approximating planes is at most \(C a_*+\sqrt{d\eta_{r+1}}+C\epsilon\).
Consequently
\[
    \|\mathcal P P G\|/\sqrt n
         \le C_\tau(a_*+\epsilon+\sqrt{d\eta_{r+1}})
                              +c_5\sqrt{\eta_r/h}/8 .
\]
Take \(c_1\) sufficiently small, \(h\) sufficiently large, and \(a_*\) sufficiently small for all tiers.
The right side is at most \(c_5\sqrt{\eta_r/h}\), since \(\sqrt{\eta_{r+1}}=\sqrt{\eta_r}/h\).

There are at most \(2^{4n}\) choices for \(J,F,U,R\).
The net and tier cost in log cardinality is \(O((\log h)n/h)+O_h(1)\) for fixed maps and mesh constant, since \(|U|\le(d^2+1)\lceil n/h\rceil\).
Take \(h\) large enough that this cost is at most \(n\) eventually.
For each fixed \(J,F,U\) and centers the coupling can be taken separately, summing (8) over \(R\) inside that comparison.
All common input failures are counted only once.
The union bound proves (4) with exponential failure, and hence (2).

<a id="inverse"></a>
## A common exceptional set for the inverse rows

Use (2) with \(\theta/8\) and the same \(J\).
Let \(A=\mathcal A_J\), and take
\[
                           B=[A^\dagger,\ t\pi_{\ker A}]
\]
for any \(t>0\), using the Moore–Penrose inverse.
Then \(\|A B\|_{\rm HS}^2\le C n\).
Fewer than \(\theta n\) site blocks of \(B\) can have Hilbert–Schmidt norm above \(n\) for large \(n\).
Otherwise on each such site the image under \(B\) of a standard complex Gaussian has norm at least \(n/2\) with probability at least \(9/32\).
Indeed its squared norm has second moment at most twice the squared mean, so apply the second moment inequality at one quarter of the mean.
By the expected count and the upper bound \(n\) on that count, with fixed positive probability at least \(\theta n/8\) sites have this norm.
On this event (2) scaled by \(n/2\) forces the squared residual to be at least \(c^2 n^3/4\), contradicting its mean bound for large \(n\).

Choose \(t\) large enough that every nonzero site block of the kernel projection scaled by \(t\) exceeds \(n\) in Hilbert–Schmidt norm.
Use the exceptional blocks of \(B\) for \(R_J\).
The remaining inverse has norm at most \(n^{3/2}\) and the remaining kernel projection vanishes.
The identity \(x=A^\dagger A x+\pi_{\ker A}x\) gives (3), with the stated norm bound.
This is the row selection principle of the [exterior inverse argument](Yin_C_F0434_v1.md#inverse), here deduced from a vector test.

## Current assessment

[Selected decision](#decision-site-reviewed)

## Assessment history

### Decision site-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:06 |
| status | open |
| reason | The projection budget gives a test simultaneous over every admissible observed set. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two site types](#statement) | Uniform spread exclusion and common inverse rows. |
| argument | [Large sites](#cap) | Full proof starting with a cap off a small set. |
| support | [Weighted surplus](#ranks) | Type-dependent old outputs, drift and remaining covariance. |
| support | [Independent cross rows](#cross) | Fixed-accuracy comparison with arbitrarily large fixed exponent. |
| support | [Inverse rows](#inverse) | Selection for the inverse and kernel simultaneously. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Normalization and independence assumptions. |
| dependency | [Weighted inequality (2)](Yin_C_F0493_v1.md#statement) | Only the stated weighted inequality is used as a hypothesis. |
| dependency | [The almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Application only. |
| dependency | [Uniform input bounds](Yin_C_F0399_v1.md#proof) | Leakage and high singular counts. |
| dependency | [Independent rectangle test (2)](Yin_C_F0428_v1.md#rows) | Uniform cap reduction. |
| dependency | [Rectangular projection estimate](Yin_C_F0399_v1.md#flat) | Covariance grouping and old-output projection method. |
| dependency | [Cross row comparison](Yin_C_F0399_v1.md#cross) | Real covariance and uniform coupling proof at fixed accuracy. |
| dependency | [Exterior inverse argument](Yin_C_F0434_v1.md#inverse) | Model for the row selection step. |

### Decision site-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T01:12 |
| status | proved |
| reason | The weighted surplus survives projection of the old high singular spaces, leaving an exponential test with sufficient margin for all observation sets. Independent inspection checked the inverse extraction as well. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two site types](#statement) | Uniform spread exclusion and common inverse rows. |
| argument | [Large sites](#cap) | Full proof starting with a cap off a small set. |
| support | [Weighted surplus](#ranks) | Type-dependent old outputs, drift and remaining covariance. |
| support | [Independent cross rows](#cross) | Fixed-accuracy comparison with arbitrarily large fixed exponent. |
| support | [Inverse rows](#inverse) | Selection for the inverse and kernel simultaneously. |
| dependency | [Independent Hermitian arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Normalization and independence assumptions. |
| dependency | [Weighted inequality (2)](Yin_C_F0493_v1.md#statement) | Only the stated weighted inequality is used as a hypothesis. |
| dependency | [The almost-sure problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Application only. |
| dependency | [Uniform input bounds](Yin_C_F0399_v1.md#proof) | Leakage and high singular counts. |
| dependency | [Independent rectangle test (2)](Yin_C_F0428_v1.md#rows) | Uniform cap reduction. |
| dependency | [Rectangular projection estimate](Yin_C_F0399_v1.md#flat) | Covariance grouping and old-output projection method. |
| dependency | [Cross row comparison](Yin_C_F0399_v1.md#cross) | Real covariance and uniform coupling proof at fixed accuracy. |
| dependency | [Exterior inverse argument](Yin_C_F0434_v1.md#inverse) | Model for the row selection step. |
| review | [Independent review](../audits/reviews/Yin_R_F0498_v1.md#finding) | Entire conditional two-type assertion, including arbitrary observed inputs, uniformity, and the second moment calculation. |
