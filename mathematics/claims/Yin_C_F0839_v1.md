---
author: Yin
---

# Three positive and two negative square terms with arbitrary linear and mixed terms

<a id="statement"></a>
## Per-letter necessity for the second sign pattern with five squares

Use the [selfadjoint scalar quadratics and independent arrays](Yin_C_F0823_v1.md#statement) for [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
In particular strict upper entries in matrix units are centered of second absolute moment \(1/n\) with no condition on pseudovariances.
Use independent real diagonals with (D-trunc) and any coupling across sizes.
For
\[
           P(x)=c+\sum_j a_j x_j+\sum_{j,k}b_{jk}x_jx_k,
                \qquad c,a_j\in\mathbb R,\quad b=b^* ,
\]
suppose, after a possible overall change of sign, that at most three \(b_{jj}\) are positive and at most two are negative.
There is no bound on the number of linear or mixed terms.
Then weak convergence of the mean empirical probabilities to the free semicircular evaluation law forces (L-off) on every active letter.
Here a letter is active if it has nonzero linear coefficient or a nonzero row of \(b\).
All weak and potential implications in the cited statement hold, including for any invertible complex affine change of the output.

Together with the [weighted third moment argument](Yin_C_F0838_v1.md#statement), this gives the converse for **every** real linear combination of at most five squares.
For this last deduction use also the [four-square and common sign cases](Yin_C_F0823_v1.md#four), with an overall sign reversal as needed.
The four-positive and one-negative case with additional mixed or linear terms is outside this deduction.

<a id="degrees"></a>
## Two estimates on degree profiles

Write \(E\) for the uniform average over one site and use independent sites for \(E_{il}\).
Let \(D\) be a real symmetric table in \([0,1]\), \(d(i)=E_l D(i,l)\), and \(p=E d\).
We need
\[
 \begin{split}
 E d^2&\le\max\{p^{3/2},\,2p-1+(1-p)^{3/2}\},                         \tag{1}\\
 4 E d^2+6E(p-d)_+^2&<2p+3p^2\qquad (0<p<1/4).                         \tag{2}
 \end{split}
\]
The bound in (2) will be uniform for \(p\) in any compact subinterval of \((0,1/4)\).
The first is the normalized form of the graph result of Ahlswede and Katona, [their Theorem 2 as quoted by Ábrego et al., p. 3](../audits/literature/AFNW09/readme.md#yin-degree).
We give the reduction and both proofs because the second objective also needs the squared deficit below the mean.

For a fixed density \(p\) use the strictly convex function
\[
                \phi(z)=z^2\quad\text{or}\quad
                \phi(z)=4z^2+6(p-z)_+^2 .
\]
It suffices to bound the limiting average of \(\phi\) of normalized vertex degrees in simple graphs with edge density tending to \(p\).
Indeed replace each site by an equal number of copies and take each distinct unordered pair independently with its given table probability, including the diagonal value for two different copies of the same site.
Normalize degrees by the new number of vertices \(N\).
Their expected average squared deviation from the prescribed row means is at most \(1/N+1/N^2\), by the variance bound and the omitted loop.
Deterministic approximations follow by taking a realization at most this far from the row means.
The two constant endpoint tables in (1) are immediate, so take \(0<p<1\).

At each resulting size maximize the sum of \(\phi\) at the given edge count.
Order vertices by decreasing degree.
An edge from a later vertex to a third vertex can be moved to an earlier vertex if the latter lacks that edge.
The resulting strict increase follows from strict convexity, even when the two original degrees are equal.
Thus the neighborhoods away from the compared pair are nested.
There is an initial clique and the rest is independent, with edges across the two parts forming a diagram closed towards both initial ends.
Indeed if \((i,k)\) is an edge with \(i<k\), every pair in the first \(i+1\) vertices is an edge by the nesting.
Take a largest initial clique.
This is the threshold graph structure also used in [§2.1 of Ábrego et al.](../literature/pdf/AFNW09--arxiv-v2.pdf#page=5).

After adding loops on the clique only for normalization at a cost \(O(1/N)\) in both averages, write \(c\) for its fraction and \(L=1-c\).
In unit interval coordinates let the diagram have nonincreasing row lengths \(x(s)\in[0,L]\) on \([0,c]\), and area \(a\).
The density including these loops is \(c^2+2a\).
The objective is
\[
              \int_0^c\phi(c+x(s))\,ds+
                    L\phi(0)+\int_0^c\phi'(s)x(s)\,ds .              \tag{3}
\]
Indeed on the independent part integrate \(\phi'\) from zero to the column length and change the order of integration.
All integrals here are those of a diagram with rows of equal height \(1/N\).

<a id="rectangle"></a>
## Reduction to a single rectangle incident to one full side

For fixed \(c,a\) the expression (3) is convex in the row lengths.
Under ordering, bounds and prescribed sum, its maximum is attained on a list consisting of \(L\) on an initial segment, a single intermediate value on the next segment, and zeros thereafter.
Indeed if there are two different intermediate plateaus, move their values in opposite directions, preserving the sum, until a bound or merger is reached in each direction.
One endpoint does at least as well by convexity, and the number of distinct intermediate values decreases.
The resulting list has the form
\[
        x=L\ \text{on }[0,u],\qquad
        x=v=(a-Lu)/(w-u)\ \text{on }(u,w],\qquad x=0\ \text{later},
\]
where \(0\le u\le a/L\le w\le c\), with degenerate cases understood by continuity.
For \(0<a<cL\) and fixed \(w>a/L\), the clique contribution in (3) is
\[
              u\phi(1)+(w-u)\phi(c+v)+(c-w)\phi(c).
\]
It is convex in \(u\) since the middle term is a perspective of a convex function, directly by taking weighted averages with weights proportional to \(w-u\).
The independent contribution is
\[
                 L\phi(w)-(Lw-a)\frac{\phi(w)-\phi(u)}{w-u}.
\]
It too is convex, since the quotient is the integral of the concave function \(\phi'\) along the segment from \(u\) to \(w\) with uniform parameter, hence is concave in \(u\).
Take \(u=0\) or \(u=a/L\).
This gives a rectangle of height \(w\in[a/L,c]\) and width \(a/w\), allowing a new \(w\) at the second endpoint.

For such a rectangle the objective equals
\[
     w\phi(c+a/w)+(c-w)\phi(c)+L\phi(0)+a\frac{\phi(w)-\phi(0)}w .      \tag{4}
\]
For \(\phi(z)=z^2\) it is convex in \(w\) by the same perspective inequality and linearity of the last term.
For the other function it is convex on \(w\le p\) since the quotient there is \(10w-12p\).
On \(w\ge p\) we have \(c\ge p\), and the terms depending on \(w\) reduce to
\(4aw+a(4a-6p^2)/w\).
They give either a convex or an increasing function.
If the latter interval starts at \(p\) and its function is convex, the left and right derivatives agree since \(\phi\) is continuously differentiable.
If it is increasing, the value at \(p\) is bounded by the value at the right endpoint.
Thus either full height \(w=c\) or full width \(w=a/L\) always suffices.
The cases of an empty or full diagram give the same conclusion directly.

Passing to subsequences in \(c\), the limiting parameters satisfy
\[
     c_0=1-\sqrt{1-p}\le c\le\sqrt p,\qquad
     a=(p-c^2)/2,\quad k=a/c,\quad h=a/(1-c).
\]
In particular \(0<c<1\) for the interior densities considered here.
By continuity it remains to bound only
\[
 \begin{split}
    U(c)&=c\phi(c+k)+k\phi(c)+(1-c-k)\phi(0),\\
    V(c)&=h\phi(1)+(c-h)\phi(c)+(1-c)\phi(h).                         \tag{5}
 \end{split}
\]

<a id="objectives"></a>
## Evaluating the two objectives

For the ordinary square we have \(U(c)=-c^3/4+pc+p^2/(4c)\).
Its derivative is \((p-c^2)(3c^2-p)/(4c^2)\), so its maximum is at an endpoint.
The complementary graph of the full width diagram has the full height form with clique fraction \(1-c\) and density \(1-p\), up to a reversal of the ordering inside each part.
Its average squared degree differs by the constant \(1-2p\).
Thus the full width choice also has its maximum at an endpoint.
At \(c=c_0\) the upper graph is a star in the sense that all edges meeting the initial fraction \(c_0\) are present.
At \(c=\sqrt p\) there is just a clique on this fraction.
Their squared degree averages give the two values in (1).

Now take the other objective and \(0<p<1/4\).
The three values \(c_0,p,\sqrt p\) are ordered as written.
Since \(c+k=(c^2+p)/(2c)\ge\sqrt p\) and \(h\le p\) (its derivative in \(c\) is nonpositive), substitution gives
\[
 U(c)=
 \begin{cases}
 -4c^3+7pc+p^2/c+6pc^2-6p^2c,&c\le p,\\
 -c^3+(4p-3p^2)c+p^2(1-3p)/c+6p^2,&c\ge p .
 \end{cases}
\]
On the first interval \(U''=-24c+12p+2p^2/c^3>0\).
On the second \(U''=-6c+2p^2(1-3p)/c^3\) is decreasing and \(U'(\sqrt p)=0\).
Therefore the derivative on the second interval can change sign in its interior only from negative to positive, by concavity of \(U'\).
The maximum of \(U\) is among the three stated points.

For \(V\) put \(s=1-c,\ q=1-p\).
As a function of \(s\) it is
\[
 \begin{cases}
 (5q^2/2+3q^3)/s+4-8q-12q^2+(10q+3q^2)s-5s^3/2,&c\le p,\\
 5q^2/(2s)+4-8q-6q^2+(7q+6q^2)s-6qs^2+s^3/2,&c\ge p .
 \end{cases}
\]
In the first case \(q\le s\le\sqrt q\), and multiplying the derivative by \(s^2\) gives
\[
                 \tfrac{15}2(q-s^2)(s^2-q/3-2q^2/5)\ge0
\]
since \(q>3/4\).
In the second case \(s\le q\), and the second derivative \(5q^2/s^3-12q+3s\) decreases.
The first derivative at \(s=q\) is \(-5/2+7q-9q^2/2>0\).
Again there is no interior maximum exceeding both endpoints.
In particular the value \(V(p)\) is bounded by \(V(c_0)\).

The differences of \(2p+3p^2\) from the objective at the star, the clique and \(U(p)\), respectively, are
\[
  c_0^3(10-15c_0+6c_0^2),\qquad
  p(1-2\sqrt p)(2-3p),\qquad p(1-2p)^2 .
\]
They are all strictly positive, uniformly on the stated compact subintervals.
This proves (2).

<a id="covariance"></a>
## A strict bound for negative covariance

Take two symmetric tables \(D,H\) with entries in \([0,1]\), with positive respective means \(p,q\).
Write \(s=d/p,\ t=h/q\) for the normalized degrees, with \(h(i)=E_l H(i,l)\), and put
\[
       v=E(s-1)^2,\quad w=E(t-1)^2,\quad
       A=1/p-1-2v,\quad B=1/q-1-2w,\quad C=-E(s-1)(t-1).
\]
In this section \(A,B,C\) are scalars.
We claim that
\[
                      6(C_+)^2 < (1+2A)(1+w+2B).                      \tag{6}
\]
The same strict inequality applies to limits of these statistics whenever the limiting means are positive.

Indeed the orthogonal projection of \(D(i,l)/p\) onto the sum of functions of the two single sites is \(s(i)+s(l)-1\), by the [two-endpoint decomposition](Yin_C_F0823_v1.md#argument).
Its squared norm is \(1+2v\), and the original squared norm is at most \(1/p\).
Thus \(A\ge0\) and the residual has squared norm at most \(A\), with the corresponding assertion for \(B\).
Taking the inner product of the two normalized tables gives
\[
                   2C\le1+\sqrt{AB},\qquad C^2\le vw .                 \tag{7}
\]
For the first inequality use nonnegativity of the inner product and bound the contribution of the residuals by Cauchy–Schwarz.
The second is ordinary Cauchy–Schwarz on the degrees.

If \(0<p<1/4\), use \(C=E(1-s)t\) and \(t\ge0\).
By (2),
\[
         6(C_+)^2\le6E(1-s)_+^2(1+w)
                   <(1+2A)(1+w),
\]
since \(p^2(1+2A)=2p+3p^2-4E d^2\).
This also works for limiting \(p\) in that open interval by uniformity.

For \(p\ge1/4\) use the inequality
\[
     \frac{(1+\sqrt{AB})^2}{1+w+2B}
                 \le \frac1{1+w}+\frac A2                             \tag{8}
\]
by Cauchy–Schwarz in two coordinates.
A failure of (6) requires \(C>0\) and both
\[
             \frac1{1+w}\ge\frac23+\frac56 A,\qquad
                         6v w\ge(1+2A)(1+w)                            \tag{9}
\]
by (7) and (8).
For \(p\le1/2\) the second candidate in (1) is the larger one.
Indeed their difference is \(2p-1+(1-p)^{3/2}-p^{3/2}\), concave on \([0,1/2]\) and zero at its ends.
Consequently \(A\ge(1-p)/(1+\sqrt{1-p})^2\) there by (1).

* If \(1/4\le p\le3/10\), this gives \(A>1/5\) and \(v<7/5\).
  The first constraint in (9) gives \(w<1/5\), and the second gives \(w>1/5\).
* If \(3/10\le p\le1/2\), we have \(A>1/6,\ v<13/12\).
  The second constraint gives \(w>8/31\), so \(1/(1+w)<31/39<29/36\), violating the first.
* If \(p>1/2\), we have \(v<1/2\) since \(A\ge0\).
  Then the second constraint gives \(w>1/2\) and the first gives \(w\le1/2\).

All bounds from (1), (7) and (8) pass to limits, with the case split made at the limiting value.
This proves (6).

<a id="application"></a>
## Applying the covariance estimate on the missing variances

Assume mean weak convergence.
Erase the diagonals and truncate and center just the letters occurring squared as in [the moment reduction (2)](Yin_C_F0823_v1.md#argument).
Its hypotheses up to that equation require no subset condition.
Use the missing variance tables \(D_j\), their degree functions \(d_j\) and means \(m_j\) from that reduction.
Thus \(0\le D_j\le1\), and letters without square terms have \(d_j=1/n\).
Write \(\beta_j=b_{jj}\).
Take a subsequence so that all means and pairwise degree inner products converge, and in the following estimates write the scalar quantities at their limits.
Put \(T=\sum_j\beta_jd_j\).
The cited reduction gives
\[
 \begin{split}
 E T&=0,\\
 0&\ge\sum_j a_j^2m_j+\sum_{j\ne k}|b_{jk}|^2 E(d_j+d_k-d_jd_k)
                 +\sum_j\beta_j^2(2m_j-E d_j^2)-E T^2 .              \tag{10}
 \end{split}
\]
The first two sums in the inequality are nonnegative.
Only letters with \(m_j>0\) and \(\beta_j\ne0\) enter the last two terms, since \(d_j^2\le d_j\).
If this list is nonempty both signs occur by the first line.

For a positive letter write \(u_i=\beta_i m_i>0,\ s_i=d_i/m_i\), and for a negative letter write \(z_j=-\beta_j m_j>0,\ t_j=d_j/m_j\).
Here each normalization uses the corresponding finite mean before taking limits.
Use \(v_i,A_i\) from (6) on the positive side and \(w_j,B_j\) on the negative side.
The costs of these letters in the last sum of (10) are respectively
\[
                        u_i^2(1+3v_i+2A_i),\qquad
                        z_j^2(1+3w_j+2B_j).
\]
Since \(E T=0\) in the limit, use the centered normalized degrees for computing \(E T^2\).
Cauchy–Schwarz on at most three positive and at most two negative terms gives
\[
 E T^2\le3\sum_i u_i^2 v_i+2\sum_j z_j^2w_j
                            +2\sum_{i,j} u_i z_j C_{ij},
        \qquad C_{ij}=-E(s_i-1)(t_j-1).
\]
By (6) and the arithmetic-geometric mean inequality,
\[
           2u_i z_j C_{ij}<
                 \tfrac12u_i^2(1+2A_i)+\tfrac13 z_j^2(1+w_j+2B_j).
\]
Summing uses at most two copies of each positive term and at most three of each negative term.
It follows that \(E T^2\) is strictly less than the last sum of (10), a contradiction.

Thus every square letter has vanishing mean deficit along every subsequence.
The missing variance dominates its Lindeberg tail at every fixed threshold eventually, apart from the normalization factor \(n/(n-1)\).
Also the entire expression on the right of (10) tends to zero.
Hence the second moments about the target mean after this truncation converge to the target second moment about its mean.
The [conditional projection argument](Yin_C_F0537_v1.md#mixed) now forces (L-off) on each other active letter, using just those moment conclusions and the square truncations.
The [passage to weak and potential modes](Yin_C_F0537_v1.md#modes) gives the assertions in the statement.

## Current assessment

[Selected decision](#decision-degree-profiles-reviewed)

## Assessment history

### Decision degree-profiles-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:32 |
| status | open |
| reason | The two degree objectives give a strict bound on negative covariance for each pair of positive limiting deficits. Its application to the converse and the five-square consequence await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Three and two](#statement) | All mixed and linear terms in the stated sign pattern and the consequence for any five pure squares. |
| argument | [Degree profiles](#degrees) | Two table inequalities and reduction to nested graph neighborhoods. |
| argument | [Rectangles](#rectangle) | Convexity at fixed area and reduction to one full side. |
| argument | [Extrema](#objectives) | The two objective calculations including the strict bound. |
| argument | [Covariance](#covariance) | Strict two-table estimate also valid for limits at positive densities. |
| argument | [Application](#application) | Per-letter necessity on any convergent subsequence of moment data and transfer to the other modes. |
| dependency | [selfadjoint scalar quadratics and independent arrays](Yin_C_F0823_v1.md#statement) | Conventions and convergence modes. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Necessity for individual active letters. |
| dependency | [weighted third moment argument](Yin_C_F0838_v1.md#statement) | Four positive square coefficients with one negative coefficient. |
| dependency | [four-square and common sign cases](Yin_C_F0823_v1.md#four) | Four or fewer square terms or a single sign. |
| support | [their Theorem 2 as quoted by Ábrego et al., p. 3](../audits/literature/AFNW09/readme.md#yin-degree) | Secondary attribution for the ordinary graph degree maximum. |
| support | [§2.1 of Ábrego et al.](../literature/pdf/AFNW09--arxiv-v2.pdf#page=5) | Threshold graph comparison. |
| dependency | [the moment reduction (2)](Yin_C_F0823_v1.md#argument) | Variance reduction and pair decomposition before imposing any subset test. |
| dependency | [conditional projection argument](Yin_C_F0537_v1.md#mixed) | Passage to active letters outside the square terms. |
| dependency | [passage to weak and potential modes](Yin_C_F0537_v1.md#modes) | Weak and potential implications. |

### Decision degree-profiles-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T22:40 |
| status | proved |
| reason | The independent review verifies the full covariance proof and the five-square consequence. The two constant terms of the full width objective were corrected in place to the exact expressions checked in the review. The derivatives and endpoint comparisons from (5) are unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Three and two](#statement) | All mixed and linear terms in the stated sign pattern and the consequence for any five pure squares. |
| argument | [Degree profiles](#degrees) | Two table inequalities and reduction to nested graph neighborhoods. |
| argument | [Rectangles](#rectangle) | Convexity at fixed area and reduction to one full side. |
| argument | [Extrema](#objectives) | The two objective calculations including the strict bound. |
| argument | [Covariance](#covariance) | Strict two-table estimate also valid for limits at positive densities. |
| argument | [Application](#application) | Per-letter necessity on any convergent subsequence of moment data and transfer to the other modes. |
| dependency | [selfadjoint scalar quadratics and independent arrays](Yin_C_F0823_v1.md#statement) | Conventions and convergence modes. |
| support | [Axis A.1](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Necessity for individual active letters. |
| dependency | [weighted third moment argument](Yin_C_F0838_v1.md#statement) | Four positive square coefficients with one negative coefficient. |
| dependency | [four-square and common sign cases](Yin_C_F0823_v1.md#four) | Four or fewer square terms or a single sign. |
| support | [their Theorem 2 as quoted by Ábrego et al., p. 3](../audits/literature/AFNW09/readme.md#yin-degree) | Secondary attribution for the ordinary graph degree maximum. |
| support | [§2.1 of Ábrego et al.](../literature/pdf/AFNW09--arxiv-v2.pdf#page=5) | Threshold graph comparison. |
| dependency | [the moment reduction (2)](Yin_C_F0823_v1.md#argument) | Variance reduction and pair decomposition before imposing any subset test. |
| dependency | [conditional projection argument](Yin_C_F0537_v1.md#mixed) | Passage to active letters outside the square terms. |
| dependency | [passage to weak and potential modes](Yin_C_F0537_v1.md#modes) | Weak and potential implications. |
| review | [Independent review](../audits/reviews/Yin_R_F0843_v1.md#finding) | Independent review of the degree profile inequalities, both corrected constant terms, covariance, array application and five-square consequence. |
