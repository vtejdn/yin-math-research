---
author: Yin
---

# Finite certificates for detecting small losses of variance in a matrix quadratic

<a id="statement"></a>
## The infinitesimal test and a terminating search on the positive cases

For [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) take any fixed selfadjoint matrix quadratic \(P\) on \(g\ge1\) letters.
Use just the specified list in all variance tests.
Use the [paired tree moments](Yin_C_F0840_v1.md#uniform) for symmetric site tables \(S_j\) with entries in \([0,1]\), writing \(J\) for the all-ones table,
\[
      D_j=J-S_j,\quad d_j(i)=E_l D_j(i,l),\quad
      m_j=E_i d_j(i),\quad \delta=\sum_jm_j ,
\]
where the sites are independent and uniform.
Put
\[
  W_K(S)=\big(M_k(P;J)-M_k(P;S)\big)_{k=1}^K\in\mathbb R^K .
\]
Consider a uniform estimate on **all** finite tables
\[
                   \|W_K(S)\|_\infty\ge c\delta
                      \qquad(K<\infty,\ c>0).                        \tag{1}
\]
The following two conditions together are equivalent to existence of (1).

* Mean weak convergence at \(P\) to its free semicircular evaluation law forces (L-off) on every listed letter for the [independent arrays and diagonal hypothesis](Yin_C_F0843_v1.md#statement).
* For some finite \(K\), the compact convex set \(\mathcal C_K\) given [below](#stars) does not contain zero.

For every fixed \(K\), \(\mathcal C_K\) is exactly the set of all subsequential limits of \(W_K(S)/\delta\) as \(\delta>0\) tends to zero, allowing the site counts to vary.
It has an explicit finite real polynomial description.
The second condition therefore excludes losses that disappear to first order in every fixed moment.

We give a search over finite systems that certifies (1), returning a valid order and positive rational constant.
For algebraic input coefficients it terminates whenever (1) holds, including when a proof by compactness gave only existence of the two constants.
It can use any exact decision procedure for real polynomial systems as a subroutine.
There is no stopping assertion when (1) fails.
The [bounded-site tests at fixed deficit](Yin_C_F0843_v1.md#finite) alone have a separate tolerance parameter and do not provide this search at arbitrarily small deficits.

<a id="stars"></a>
## The finite list of polynomials in a direction and a size

For a fixed \(K\), expand all the paired tree sums defining the \(K\) moments.
Count every coefficient occurrence, with the normalized trace on matrix coefficients, taking real parts since the tree weights are real and the moments are real.
For one term write \(T\) for its finite tree and \(w\) for this real coefficient.
The full minus tested contribution equals
\[
        w\sum_{\varnothing\ne A\subseteq E(T)}
               (-1)^{|A|+1}\,
               E\prod_{e\in A}D_{j(e)}(i_e,l_e),                     \tag{2}
\]
where each vertex has an independent site, with \(i_e,l_e\) at the two ends of the edge of color \(j(e)\).
An empty tree contributes zero here.
Take the compact semialgebraic parameter set
\[
 \Theta=\{(\theta,t):\theta_j\ge0,\ \sum_j\theta_j=1,\quad
                       0\le t\le g,\quad t\theta_j\le1\}.
\]
Define \(F_K(\theta,t)\) by the same signed and weighted sums as (2), replacing the expectation there by the following numbers.

* For a single edge of color \(j\), use \(\theta_j\).
* For \(h=|A|\ge2\) edges incident to one common vertex, use
  \(\tfrac12 t^{h-1}\prod_{e\in A}\theta_{j(e)}\).
* In every other case use zero.

Set
\[
             \mathcal C_K=\operatorname{conv}
                    \{F_K(\theta,t):(\theta,t)\in\Theta\}.
\]
At most \(K+1\) terms in convex combinations suffice.
Indeed with more terms a nontrivial affine dependence permits varying weights in both directions preserving their sum and barycenter, until at least one becomes zero.
This also gives compactness and the stated finite description.
Write \(B_K\) for any rational upper bound at least one for one plus the sum of \(|w|2^{|E(T)|}\) over all the paired terms up to order \(K\).
In particular \(\|F_K\|_\infty\le B_K\).

<a id="upper"></a>
## Approximating arbitrary small losses

For \(0<\delta\le1\) we claim
\[
           \operatorname{dist}_\infty(W_K(S)/\delta,\mathcal C_K)
                         \le (2g+3) B_K\delta^{1/3}.                  \tag{3}
\]
A set of at least two tree edges without a common vertex contains two disjoint edges.
Indeed if all pairs meet, pick two meeting at a vertex and any edge missing that vertex would have to complete a triangle.
The two disjoint edges have independent site variables, so each discarded expectation before division by \(\delta\) is at most \(\delta^2\).
A set of \(h\ge2\) edges with a common vertex contributes \(E_i\prod_{e\in A}d_{j(e)}(i)\) by conditioning on the site at that vertex.

Write \(t_i=\sum_jd_j(i)\), let \(\rho=\delta^{1/3}\), and put \(H=\{i:t_i>\rho\}\).
The fraction of sites in \(H\) is at most \(\delta/\rho\).
For a set of several edges with a common vertex, the contribution outside \(H\) to its expectation is at most \(\rho\delta\) by using two of its factors.
On \(H\) give the points \((d(i)/t_i,t_i)\in\Theta\) weights \(2t_i/(n\delta)\) in our list, where \(n\) is the site count.
This gives every such contribution on \(H\) exactly after division by \(\delta\), by the factor \(1/2\) in the definition of \(F_K\).

The contributions to the single-edge terms by this list are
\(a_j=2 E_i\mathbf1_H(i)d_j(i)/\delta\).
The desired values are \(b_j=m_j/\delta\), with sum one.
By symmetry, the two ordered cuts of \(D_j\) between \(H\) and its complement have the same weight.
Consequently \(a_j-b_j\) is the weight inside \(H\times H\) minus that on the complementary square, divided by \(\delta\).
Thus \((a_j-b_j)_+\le(\delta/\rho)^2/\delta=\rho\).
Add weight \((b_j-a_j)_+\) at \((e_j,0)\), where \(e_j\) is the \(j\)-th coordinate vector.
These points change no terms with several edges.
The total weight of the enlarged list is now \(\sum_j\max(a_j,b_j)\in[1,1+g\rho]\).
Before normalization the errors in every substituted term are at most \(\rho\), using \(\delta\le\rho\) for the discarded terms.
Normalizing to a convex combination costs at most \(g\rho B_K\) more, proving (3).

<a id="realization"></a>
## Attaining every point of the convex set

Take a finite convex combination with weights \(w_s\) and parameters \((\theta^s,t_s)\).
For a small positive parameter \(\epsilon\), reserve one class of sites of proportion
\(\epsilon w_s/(2t_s)\) for each \(t_s>0\).
Use a remaining class of proportion tending to one.
Take the site counts to infinity so that rounding errors in these proportions are \(o(\epsilon)\).
Let the missing tables \(D_j\) be zero on all pairs of reserved sites.
On both cuts from class \(s\) to the remaining sites put \(D_j=t_s\theta^s_j\).
On the square of the remaining class put
\[
                           D_j=\epsilon\sum_{s:t_s=0}w_s\theta^s_j .
\]
These are symmetric tables in \([0,1]\) for all sufficiently small \(\epsilon\).

Each \(m_j=\epsilon\sum_s w_s\theta_j^s+o(\epsilon)\), giving \(\delta=\epsilon+o(\epsilon)\).
The reserved row degrees tend to \(t_s\theta^s\) in each reserved class of positive weight.
On the remaining class the degrees are \(O(\epsilon)\).
Thus each term with several edges at a common vertex, after division by \(\delta\), tends to exactly the indicated combination of \(\tfrac12 t_s^{h-1}\prod_{e\in A}\theta^s_{j(e)}\).
All other terms with several edges tend to zero in this normalization by the disjoint-edge estimate.
This proves attainability and, with (3), the exact assertion about subsequential limits.

<a id="certificate"></a>
## Separation at a fixed deficit and the finite search

If (1) holds, the compact limit reduction gives the mean weak converse and the limit description excludes zero from \(\mathcal C_K\).
Conversely suppose both conditions of the statement hold.
A failure of (1) for every \(K,c\) supplies a sequence of positive deficits with every fixed moment error \(o(\delta)\).
If along a subsequence \(\delta\) is bounded away from zero, pass to limits of all \(m_j\).
The [realization on changing tables](Yin_C_F0843_v1.md#realization) then gives mean weak convergence to the compact free target law with failure of (L-off) on at least one letter.
If \(\delta\to0\), (3) contradicts exclusion of zero at the specified order.
This proves the equivalence.

Here is an explicit procedure for the finite search.
Enumerate triples \((K,c,\eta)\) with \(K\ge1\) integral and \(0<c,\eta\le1\) rational, eventually testing every triple.
Require
\[
      \operatorname{dist}_\infty(0,\mathcal C_K)>2c,\qquad
                    (2g+3) B_K\eta^{1/3}\le c .                       \tag{4}
\]
These two tests certify (1) at \(0<\delta\le\eta\) by (3).
At zero deficit the inequality is automatic.

For the other deficits, take a finite list consisting of all individual tree averages in the first \(K\) moments before expansion in missing edges, and the \(g\) single-edge averages giving the \(m_j\).
Let \(N\) be the length of the list.
With
\[
        \gamma=\frac{c\eta}{4(B_K+g+1)},\qquad
        r=1+\left\lceil 8N(K+1)^2/\gamma^2\right\rceil
\]
require, on **all** symmetric tables in \([0,1]\) of size \(r\),
\[
             \delta\ge\eta/2\quad\Longrightarrow\quad
                             \|W_K(S)\|_\infty\ge2c\delta .            \tag{5}
\]
Indeed by the [sampling argument](Yin_C_F0843_v1.md#finite), with \(K+1\) the bound on vertices, every model can be sampled to this size with all individual errors at most \(\gamma\).
In particular \(\delta\) changes by at most \(g\gamma\), and \(W_K\) by at most \(B_K\gamma\) in sup norm.
For an original \(\delta\ge\eta\), the sampled model has deficit at least \(\eta/2\).
A success in (5) therefore gives
\[
             \|W_K(S)\|_\infty\ge2c\delta-(2cg+B_K)\gamma
                                      \ge c\delta
\]
on the original model.
Thus (4) and (5) are sufficient.
If (1) holds at some order with constant \(c_0>0\), our limit description gives distance at least \(c_0\) at that order.
Choose a rational \(c<c_0/2\) in the search range and then a sufficiently small rational \(\eta\).
All three checks pass.
This proves termination in the asserted cases, with no complexity bound.

For such a certificate one can also give an explicit radius for perturbing the matrix coefficients of \(P\) at the same order of the polynomial.
Take \(A\ge1\) at least one larger than every word coefficient norm.
In all \(k\)-fold products with \(k\le K\) use the full list of words of length at most two, including zero coefficients.
Let \(N'_K\) count all terms with their pairings on these lists, including empty words.
If every coefficient moves by at most \(0<\epsilon\le1\) in operator norm, each product moves by at most \(K A^{K-1}\epsilon\) by telescoping.
Each paired tree average differs from one by at most \(K\delta\), by telescoping its edge weights, since the endpoints are independent and uniform.
Thus
\[
             N'_K K^2 A^{K-1}\epsilon\le c/2
\]
guarantees (1) with \(c/2\) for the perturbed selfadjoint matrix quadratic, hence the array converse by the compact limit reduction.
The same reasoning applies to varying channel orders when the starting bound and coefficient norms are uniform, with each order fixed for the array limit.

## Current assessment

[Selected decision](#decision-star-certificate-reviewed)

## Assessment history

### Decision star-certificate-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:10 |
| status | open |
| reason | The first order table errors range over a compact convex hull of star terms. Its combination with bounded table sampling gives a proposed finite search for uniform moment estimates. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite certificates](#statement) | Equivalence, exact set of infinitesimal moment vectors and search with termination on positive cases. |
| argument | [Star polynomials](#stars) | Finite semialgebraic description of the convex set. |
| argument | [Upper estimate](#upper) | Disjoint edges and the cost of the large degree sites. |
| argument | [Realization](#realization) | Realization of any convex combination with vanishing total deficit. |
| argument | [Certificate](#certificate) | Both implications, effective search with a real decision subroutine, and explicit perturbation radius. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [paired tree moments](Yin_C_F0840_v1.md#uniform) | Paired moments and missing variance. |
| dependency | [independent arrays and diagonal hypothesis](Yin_C_F0843_v1.md#statement) | Compact limit reduction for all matrix quadratics. |
| dependency | [sampling argument](Yin_C_F0843_v1.md#finite) | Explicit approximation by a bounded number of sites. |
| dependency | [realization on changing tables](Yin_C_F0843_v1.md#realization) | Converse construction at positive limiting deficits. |

### Decision star-certificate-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T23:15 |
| status | proved |
| reason | Independent review verifies the convex hull of all normalized limits, realization of the boundary directions, the site approximation and finite certificate search. Termination is asserted precisely on cases with a uniform finite order estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite certificates](#statement) | Equivalence, exact set of infinitesimal moment vectors and search with termination on positive cases. |
| argument | [Star polynomials](#stars) | Finite semialgebraic description of the convex set. |
| argument | [Upper estimate](#upper) | Disjoint edges and the cost of the large degree sites. |
| argument | [Realization](#realization) | Realization of any convex combination with vanishing total deficit. |
| argument | [Certificate](#certificate) | Both implications, effective search with a real decision subroutine, and explicit perturbation radius. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Per-letter necessity. |
| dependency | [paired tree moments](Yin_C_F0840_v1.md#uniform) | Paired moments and missing variance. |
| dependency | [independent arrays and diagonal hypothesis](Yin_C_F0843_v1.md#statement) | Compact limit reduction for all matrix quadratics. |
| dependency | [sampling argument](Yin_C_F0843_v1.md#finite) | Explicit approximation by a bounded number of sites. |
| dependency | [realization on changing tables](Yin_C_F0843_v1.md#realization) | Converse construction at positive limiting deficits. |
| review | [Independent review](../audits/reviews/Yin_R_F0850_v1.md#finding) | Independent review of the star expansion, infinitesimal test, sharp realization, finite search and perturbation radius. |
