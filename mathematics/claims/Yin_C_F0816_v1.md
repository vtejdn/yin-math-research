---
author: Yin
---

# Uniform escape estimates near integer resonances with one fixed drift

<a id="statement"></a>
## A common coefficient for all the degree sequences

For [ordinary potentials in Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) use the [bounded free inverse realization (29)](Yin_C_F0811_v1.md#third) and the [perturbation of the centered indicator arrays](Yin_C_F0815_v1.md#near).
There are 57 real symmetric letters with zero diagonals, common probability \(p=d/n\le1/2\), normalized values \((M-p)/\sqrt{np(1-p)}\) off the diagonal and independent strict upper indicators \(M\) across positions and colors at each size.
The perturbation uses the same independent uniforms for all thresholds within a size.
Allow any coupling of these experiments over sizes.
Use
\[
  \lambda=\sqrt{np(1-p)}=k,\qquad
          k=k_n\in\mathbb N,\quad k\to\infty,\quad
                       k\le(\log n)^{1/3}/10.
\]
Use any deterministic \(h_n\) with \(h_n/(n\log n)\to\infty\), and allow **all** real degree changes
\[
       0<|\hat d-d|\le e^{-h_n},\qquad \hat p=\hat d/n,\qquad
       \hat\lambda=\sqrt{n\hat p(1-\hat p)},\qquad
                       L=\log(1/|\hat\lambda-k|).                      \tag{1}
\]
The two coefficients of the second coordinate drift in \(B,C\) are the same fixed real number \(u\) as in [the several-eigenvalue comparison](Yin_C_F0815_v1.md#many).
Use the specified Moore–Penrose convention and write \(\widehat R_n(u)\) for the perturbed \(n\)-square output.
All eigenvalues are counted with algebraic multiplicity.

There is a single set of full Lebesgue measure in \([0,1]\), independent of the choices of \(k_n,h_n\), the changes in (1) and the coupling, with the following conclusions for each fixed \(u\) in the set.
It contains [a computable real number](#computable) specified below.
For each choice of the sequences \(k_n,h_n\) and each coupling, almost surely eventually, simultaneously for all the changes in (1), the indicators agree, and
\[
       r=\dim\ker Q(W)-\dim\ker Q(\widehat W)
                  \ \ge n^{1-28/1000+o(1)},\qquad r=o(n).
\]
The integer \(r\) on this event is independent of the change in (1).
Write \(\zeta_1,\ldots,\zeta_n\) for the eigenvalues of \(\widehat R_n(u)\) ordered by decreasing modulus.
Then
\[
 \begin{split}
        \log|\zeta_i| &=2L+O(n\log n) &&(1\le i\le r),\\
        \sum_{i\le r}\log|\zeta_i| &= 2rL+O(n\log n),\qquad
                   \sum_{i>r}\log^+|\zeta_i|=O(n\log n),\\
        \frac1\pi\int_{|z|\le1}\frac1n
           \log|\det(\widehat R_n(u)-zI)|\,dA(z)
                       &=\frac{2rL}{n}+O(\log n).
 \end{split}                                                         \tag{2}
\]
The error in the sum of the first \(r\) logarithms does not include a factor \(r\).
In particular **exactly** \(r\) eigenvalues have log modulus greater than \(L\) eventually.

For each fixed deterministic choice of the perturbed probabilities in (1), the empirical probabilities still converge weakly almost surely through all sizes to the free Brown probability with the original trace.
This last conclusion uses its own probability-one event for each deterministic sequence.
No claim of a common weak event over arbitrary choices based on the samples is made.
There is no arithmetic exclusion on \(\hat\lambda\), apart from distinctness in (1).
The singular product estimate and the construction of the common set of drifts were obtained for Yin on 2026-12-27.

<a id="argument"></a>
<a id="rank"></a>
## The vanishing order in a rectangular minor

Use the notation of (29).
Write \(\mathcal T(t)\) for the \(6n\)-by-\(2n\) matrix with the normalized differences in \(T\) replaced by the corresponding indicator differences, and the single identity replaced by \(tI\).
Write \(J_y\) for insertion into the second input coordinate, \(I'_y\) for insertion into the second output coordinate.
Fix the indicators at \(k\).
Put
\[
      K_0=\ker\mathcal T(k),\qquad K_1=K_0\cap\ker J_y^*,\qquad
       r=\dim K_0-\dim K_1,\qquad a_*=\operatorname{rank}\mathcal T(k).
\]
Every \(\mathcal T(t)\) kills \(K_1\).
The change is \((t-k)I'_yJ_y^*\).
The first two rows in channel notation form the selfadjoint matrix of [the local equations (27)](Yin_C_F0811_v1.md#threshold) at \(k\).
Thus the insertion of \(K_0\) in the first two output coordinates lies in the left kernel at \(k\).
Pairing the derivative with these vectors on the left and vectors of \(K_0\) on the right gives exactly the form \(\langle J_y^*v,J_y^*w\rangle\) on \(K_0\).
Its rank is \(r\).

Consequently some minor of order \(a_*+r\) has **exact** vanishing order \(r\) at \(k\).
Indeed choose orthonormal right and left coordinates for the nonzero singular block at \(k\).
Append a basis of \(K_0\ominus K_1\) on the right and its first-two-coordinate insertion on the left.
In this square compression the first nonzero coefficient of its determinant occurs at degree \(r\) in \(t-k\).
It is the determinant of the invertible singular block times the determinant of the positive Gram form on the appended basis.
Every coordinate minor of this order vanishes to order at least \(r\) by rank and column expansion.
Expanding the compression by minors proves the assertion, including order zero with the empty convention.

For this coordinate minor all coefficients in \(t-k\) are integers bounded by \(e^{C n\log n}\), uniformly over all patterns and \(k\) in the permitted range, by the determinant expansion.
Its first nonzero coefficient has modulus at least one.
With \(t=\hat\lambda\), we have \(L\ge h_n-O(\log n)\) by the derivative of \(\sqrt{d(1-d/n)}\).
Thus the minor has modulus at least \(e^{-rL}/2\) by summing the higher terms.
The rank cannot exceed \(a_*+r\) by the common kernel.
This proves \(\ker\mathcal T(\hat\lambda)=K_1\) for every such change of parameter at fixed indicators.

The probability of changing any indicator anywhere in (1) is at most \(114n e^{-h_n}\) by the common uniforms.
Hence the fixed indicator calculation applies simultaneously almost surely eventually.
By [the chain bases (15)](Yin_C_F0810_v1.md#border) the same rank loss \(r\) describes the two denominator kernels.
The [two-star count at the original degree](Yin_C_F0815_v1.md#near) gives the displayed lower bound on \(\dim J_y^*K_0=r\).
The [small common support](Yin_C_F0811_v1.md#small-support) gives the upper bound \(o(n)\).
All vectors of \(K_1\) have vanishing second coordinate.
Thus the [kernel criterion for (29)](Yin_C_F0811_v1.md#classify) gives the stated weak conclusion for each deterministic perturbation, since \(d\) and \(\hat d\) both tend to infinity in the sparse range and the drift argument there applies also at the present \(u\).

<a id="product"></a>
## A bound for the whole singular product and its partial products

For a matrix \(M\) put \(p_+(M)=\prod_{\sigma>0}\sigma\) over all positive singular values with multiplicity.
Since \(\widehat T=\mathcal T(\hat\lambda)/\hat\lambda\), the exterior power norm and the minor just proved give
\[
        p_+(\widehat T)\ge e^{-rL-O(n\log n)}.
\]
The product \(p_+(\widehat A)\) for the leading block of (29) equals \(p_+(\widehat T)^2\).
Indeed each positive singular value \(\sigma\) gives the two-channel block
\(\left(\begin{smallmatrix}0&\sigma\\\sigma&1\end{smallmatrix}\right)\), with product \(\sigma^2\), and the other blocks have only zeros or ones.
In a maximal minor of \(\widehat Q=Q(\widehat W)\) take all three identity groups and a maximal minor of \(\widehat A\).
Their ranks add by triangularity with the last three groups invertible.
Some such minor has modulus at least \(e^{-O(n)}p_+(\widehat A)\), since the top nonzero exterior power of \(\widehat A\) has at most \(e^{O(n)}\) entries and norm \(p_+(\widehat A)\).
The determinant of the last three groups is one.
Since the original affine entries at the perturbed parameters are polynomially bounded, we have
\[
      p_+(\widehat Q)\ge e^{-2rL-O(n\log n)},\qquad
              \sum_i\log^+s_i(\widehat Q^\dagger)\le 2rL+O(n\log n). \tag{3}
\]
Indeed the second sum equals the sum of positive log singular values of \(\widehat Q\) minus \(\log p_+(\widehat Q)\).

At least \(r\) positive singular values of \(\widehat T\) are at most \(e^{-L}/\hat\lambda\).
Use \(K_0\ominus K_1\) and the variational principle on \(K_1^\perp\).
On the corresponding right singular subspace for \(\widehat T\), send \(v\) to \((v,-\widehat T v,0,0,0)\), using the two leading groups of sizes two and six, then the three identity groups.
These columns are perpendicular to the actual right kernel of \(\widehat Q\) and have norm at least \(\|v\|\).
Their images have only the component \(-\widehat T^*\widehat T v\) of norm at most \(e^{-2L}\|v\|/\hat\lambda^2\).
Thus the first \(r\) log singular values of \(\widehat Q^\dagger\) in decreasing order are each at least \(2L\) eventually.
Subtracting the unused ones from (3) and using the [variational bound for the output](Yin_C_F0815_v1.md#trace) with polynomially bounded affine factors gives, for every \(1\le l\le n\),
\[
       \sum_{i\le l}\log^+|\zeta_i|
           \le\sum_{i\le l}\log^+s_i(\widehat R_n(u))
                           \le 2\min(l,r)L+O(n\log n).               \tag{4}
\]
The first inequality follows by taking the spectral radius on the exterior power of order equal to the number of positive logs in that prefix.

<a id="single"></a>
## One denominator for the elementary symmetric polynomial

As in [the positive compression in (34)](Yin_C_F0815_v1.md#trace), the coefficient of \(u^2\) in \(\widehat R_n(u)\) is
\[
                  H=J_y^*(\widehat T^*\widehat T)^\dagger J_y .
\]
This uses just \(J_y^*K_1=0\).
The [inequality from (36)](Yin_C_F0815_v1.md#many) gives \(H\) at least \(r\) eigenvalues at least \(\hat\lambda^2 e^{2L}\) by testing on \(J_y^*K_0\).
In particular \(f_r(u)=e_r(\widehat R_n(u))\), the elementary symmetric polynomial of order \(r\) in the eigenvalues, has degree \(2r\) and leading coefficient at least \(e^{2rL}\).

Use the [Laurent parameter](Yin_C_F0815_v1.md#cubic)
\[
      w=\sqrt{p/(1-p)},\qquad
      W_j(w)=\big((w+w^{-1})M_j-w(\mathbf1\mathbf1^{\mathsf T}-I)\big)/\sqrt n ,
\]
with \(w_0\) the original value and \(\hat w\) the new one.
Holding the indicators fixed, write \(D,Q,B,C\) for the affine blocks in this parameter and drift \(u\).
Take \(N=qn\), \(\nu=\dim\ker\widehat Q\), and put
\[
 \begin{split}
 b(w)&=[t^\nu]\det(Q^{\mathsf T}Q+t I_N),\\
 P(w,u)&=(nw)^{2(N+n)}
  [z^r t^\nu]\det\begin{pmatrix}
          I_n-zD& z C\\ -Q^{\mathsf T}B&Q^{\mathsf T}Q+t I_N
                         \end{pmatrix}.
 \end{split}                                                         \tag{5}
\]
Then
\[
                  (-1)^r f_r(u)=
               \frac{P(\hat w,u)}{(n\hat w)^{2(N+n)} b(\hat w)} .
                                                                    \tag{6}
\]
In fact the Schur complement at \(t>0\) contains the regularized inverse \((Q^{\mathsf T}Q+t I_N)^{-1}Q^{\mathsf T}\), which tends to the Moore–Penrose inverse at these real inputs.
The lower right determinant starts at \(t^\nu\) with a positive coefficient there.
The determinant identity and the limit give (6) by taking coefficients.
Before specializing \(w\), the same Schur complement over the rational function field shows that the coefficient of \(z^r\) has degree at most \(2r\) in \(u\), since the regularized output has degree at most two and the denominator is independent of \(u\).
The matrix entries of (5) use at most two affine factors.
Thus this single extraction has degree \(O(n)\) in \(w\) after clearing and coefficients in \(\mathbb Z[\sqrt n]\) of conjugate moduli at most \(e^{O(n\log n)}\), by expansion using at most \((N+n)!\) permutation terms with at most polynomially many choices per entry.
This bound applies uniformly for all patterns and indices.

<a id="drift"></a>
## Exceptional intervals independent of the perturbation

For every pattern of indicators and integer \(1\le k\le\sqrt n/2\), use the original \(w_0\) given by \(k w_0^2-\sqrt n\,w_0+k=0\), taking the smaller positive root.
For every \(1\le r\le n\), \(0\le\nu\le N\), expand (5) as
\[
                        P(w,u)=\sum_j A_j(u)(w-w_0)^j .
\]
Ignore polynomials identically zero.
Otherwise use the first nonzero \(A_j\), writing \(A\) for this polynomial in \(u\) and \(M\) for the maximum modulus of its coefficients.
This \(A\) is distinct from the leading block of the pencil.
As in the Laurent calculation, \(k w_0\) is an algebraic integer in a number field of degree at most four, with polynomially bounded conjugates.
Consequently all the coefficients in the expansion are bounded by \(e^{O(n\log n)}\), and each nonzero one is at least \(e^{-O(n\log n)}\) in modulus.
Indeed after multiplication by \(k^{C n}\) for a sufficiently large integer \(C\) they are algebraic integers with the same type of upper bound on all conjugates, and their nonzero field norms have modulus at least one.
In particular \(M\ge e^{-O(n\log n)}\).

At each \(n\ge2\) take \(\eta=n^{-40r}\).
Cover \(\{u\in[0,1]: |A(u)|\le \eta M\}\) by a finite union of **closed rational intervals** on which \(|A(u)|\le 2\eta M\).
Use the uniform mesh dividing the interval into \(12r^2 n^{40r}\) equal cells, keeping the closed cells whose midpoints have modulus at most \(3\eta M/2\) under \(A\).
This works because the derivative has modulus at most \(3r^2 M\) there.
All tests are comparisons of real algebraic numbers given by the displayed radicals.
They can be performed exactly, for instance by moving one radical term to the opposite side and comparing signs before squaring successively down the tower.

Each union has length at most \(24r n^{-20}\).
Indeed a nonzero constant gives no such cells.
For a nonconstant \(A\) of degree \(l\le2r\) with leading coefficient \(a_l\) and roots \(\theta_j\), \(M\le |a_l|\prod_j(1+|\theta_j|)\).
At a point in the union some factor satisfies
\[
                 \frac{|u-\theta_j|}{1+|\theta_j|}
                        \le (2\eta)^{1/l}\le 2n^{-20}.
\]
Since \(1+|\theta_j|\le 2+|u-\theta_j|\), the point lies within \(6n^{-20}\) of the real part of that root.
Summing the lengths proves the bound.

For each pattern and \(k\) take the union of the kept sets over the indicated indices \(r,\nu\).
For each \(k\), give the pattern its probability at the original degree solving \(np(1-p)=k^2\).
Let \(g_n(u)\) be the sum over the indicated integers \(k\) of the probabilities that this union contains \(u\).
There are at most \(n\) such integers, so
\[
                      \int_0^1 g_n(u)\,du\le 24(q+1)n^{-16}.
\]
Hence the sets \(D_n=\{g_n\ge n^{-3}\}\) have lengths at most \(24(q+1)n^{-13}\).
They are finite unions of closed rational intervals, including possibly isolated endpoints, because all sums use nonnegative weights and finite unions of such intervals.
To obtain the endpoints it suffices to test the finitely many cells and endpoints using the corresponding pattern probabilities.
At a fixed \(k\) these probabilities are in a real quadratic extension or rational.
Finite sums across \(k\) use only radicals of rational numbers, which can again be compared by successive sign tests.

Take \(u\) outside \(\limsup D_n\).
For each deterministic sequence of \(k\)'s the probability that the chosen pattern gives an exceptional interval containing \(u\) is at most \(n^{-3}\) eventually.
Thus almost surely eventually there is no such exception at any relevant \(r,\nu\), without imposing anything on the coupling over sizes.
This is one full measure set of drifts independent of all the choices in the statement.

<a id="lower"></a>
## Recovering every one of the first logarithms

Use this event on the original patterns together with the common indicator and rank events above.
Uniformly for (1), \(0<|\hat w-w_0|\le e^{-h_n+O(\log n)}\) by the derivative of the positive parameter on this interval.
For the actual \(r,\nu\) the polynomial in (5) is nonzero by (6) and the leading coefficient bound for \(f_r\).
At its first index \(j\) in the expansion, we have \(|A_j(u)|\ge\eta M\ge e^{-O(n\log n)}\).
All later terms, after the common factor \((\hat w-w_0)^j\) is taken out, have sum of moduli at most \(e^{-h_n+O(n\log n)}\).
Thus
\[
        |P(\hat w,u)|\ge e^{-O(n\log n)}|\hat w-w_0|^j,\qquad
          |[u^{2r}]P(\hat w,u)|\le e^{O(n\log n)}|\hat w-w_0|^j.
\]
Use the common denominator (6) and the bound on the leading coefficient of \(f_r\).
This gives
\[
          2rL-O(n\log n)\le\log|f_r(u)|
                       \le\log\binom nr+\sum_{i\le r}\log|\zeta_i|.   \tag{7}
\]
For \(r>1\) subtract (4) at \(r-1\) from this lower bound on the sum to obtain \(\log|\zeta_r|\ge 2L-O(n\log n)\).
For \(r=1\) use (7) directly.
The upper bound at the first eigenvalue and the bounds on the sum and on the remaining positive logarithms follow from (4) and (7).
Finally [the disk formula](Yin_C_F0815_v1.md#near) changes the sum of positive log moduli by at most \(n/2\) before normalization.
This proves (2).

<a id="computable"></a>
## Specifying one real drift without a choice of laws

The estimates give a terminating procedure for each desired precision, with no bound on computational cost intended.
Choose the smallest \(n_0\ge2\) for which \(2(q+1)(n_0-1)^{-12}<1/2\).
The closed sets \(D_n\) for \(n\ge n_0\) have total length below \(1/2\) by the integral bound for the series.
For a rational interval \(I\) its measure remaining outside their union is computable to any positive accuracy.
Compute the union for \(n_0\le n\le M\) by the finite tests above and bound the whole omitted tail by \(2(q+1)M^{-12}\).

Start with \(I_0=[0,1]\).
At stage \(l\ge1\) select a closed rational subinterval \(I_l\) of the interior of \(I_{l-1}\), of positive length at most \(2^{-l}\), missing every \(D_n\) from \(n_0\) through \(n_0+l\), with certified positive remaining measure.
More explicitly, search pairs of such rational endpoints and integers \(M\ge n_0+l\) in order of increasing sum of the numerators, positive denominators in reduced form and \(M\), breaking ties lexicographically on these integers.
Require that the remaining length after removal through \(M\) exceed the omitted tail bound.
This search ends.
Indeed the previous remaining set has positive measure by induction.
The part inside the open complement of the finitely many required closed sets and in the previous interior still has positive measure.
It is covered there by countably many rational subintervals of the specified lengths disjoint from the required closed sets.
Some one of them has positive remaining measure, which the finite test certifies for large enough \(M\).
The unique point of all the \(I_l\)'s is computable and lies outside every \(D_n\) from \(n_0\) on.
This proves the assertion without assigning the strengthened conclusion to a preselected algebraic drift.

## Current assessment

[Selected decision](#decision-fixed-escape-reviewed)

## Assessment history

### Decision fixed-escape-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:58 |
| status | open |
| reason | The proposed full measure set and one computable coefficient work independently of the parameter sequences. The rank derivative, singular products, extraction with one denominator, uniform exceptional intervals and individual logarithms require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform escape](#statement) | All sufficiently small real changes from either side, all degree sequences with the same full measure set of drifts, individual and total logarithms, and scope of the weak conclusion. |
| argument | [Rank](#argument) | Derivative on the two kernels and exact vanishing order at a fixed indicator pattern. |
| argument | [Product](#product) | Singular product cost and simultaneous upper bounds on all prefixes of eigenvalues. |
| argument | [One extraction](#single) | Gram regularization and one determinant denominator independent of the order of the elementary symmetric polynomial. |
| argument | [Drift set](#drift) | Uniform algebraic heights, finite closed covers and exceptional probabilities over all relevant powers. |
| argument | [Lower estimates](#lower) | A bound at the first Laurent coefficient and recovery of each of the top logarithms. |
| support | [Computable choice](#computable) | Construction of one coefficient in the full measure set without sampling the arrays. |
| support | [ordinary potentials in Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Ordinary disk averages and the spectral scale on singular samples. |
| dependency | [bounded free inverse realization (29)](Yin_C_F0811_v1.md#third) | Pencil, two-coordinate drift and realization of the bounded free inverse. |
| dependency | [the disk formula](Yin_C_F0815_v1.md#near) | Original sampling comparison, two-star counts for the resonant tuple and disk integration formula. |
| dependency | [inequality from (36)](Yin_C_F0815_v1.md#many) | Variable drift convention and the variational lower bound on the positive compression. |
| dependency | [the local equations (27)](Yin_C_F0811_v1.md#threshold) | The first two rows and their selfadjoint form in the scaled parameter. |
| dependency | [the chain bases (15)](Yin_C_F0810_v1.md#border) | The two kernel bases in the triangular chain. |
| dependency | [small common support](Yin_C_F0811_v1.md#small-support) | Sublinear dimension of the kernel on the original samples. |
| dependency | [kernel criterion for (29)](Yin_C_F0811_v1.md#classify) | All-size spectral consequence on the perturbed kernels with second coordinate zero. |
| dependency | [the positive compression in (34)](Yin_C_F0815_v1.md#trace) | Compression identity, trace argument and variational bound for the affine output. |
| dependency | [Laurent parameter](Yin_C_F0815_v1.md#cubic) | Laurent representation and uniform bounds on the degree and algebraic constants. |

### Decision fixed-escape-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:04 |
| status | proved |
| reason | The independent review verifies the exact order of the minors, the uniform product error without a factor for the nullity loss, and the computable drift. The escape statement is simultaneous over the allowed perturbations while the weak conclusion applies to each fixed deterministic choice. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform escape](#statement) | All sufficiently small real changes from either side, all degree sequences with the same full measure set of drifts, individual and total logarithms, and scope of the weak conclusion. |
| argument | [Rank](#argument) | Derivative on the two kernels and exact vanishing order at a fixed indicator pattern. |
| argument | [Product](#product) | Singular product cost and simultaneous upper bounds on all prefixes of eigenvalues. |
| argument | [One extraction](#single) | Gram regularization and one determinant denominator independent of the order of the elementary symmetric polynomial. |
| argument | [Drift set](#drift) | Uniform algebraic heights, finite closed covers and exceptional probabilities over all relevant powers. |
| argument | [Lower estimates](#lower) | A bound at the first Laurent coefficient and recovery of each of the top logarithms. |
| support | [Computable choice](#computable) | Construction of one coefficient in the full measure set without sampling the arrays. |
| support | [ordinary potentials in Axis C](../tasks/Yin_T_F0012_v4.md#axis-c-modes) | Ordinary disk averages and the spectral scale on singular samples. |
| dependency | [bounded free inverse realization (29)](Yin_C_F0811_v1.md#third) | Pencil, two-coordinate drift and realization of the bounded free inverse. |
| dependency | [the disk formula](Yin_C_F0815_v1.md#near) | Original sampling comparison, two-star counts for the resonant tuple and disk integration formula. |
| dependency | [inequality from (36)](Yin_C_F0815_v1.md#many) | Variable drift convention and the variational lower bound on the positive compression. |
| dependency | [the local equations (27)](Yin_C_F0811_v1.md#threshold) | The first two rows and their selfadjoint form in the scaled parameter. |
| dependency | [the chain bases (15)](Yin_C_F0810_v1.md#border) | The two kernel bases in the triangular chain. |
| dependency | [small common support](Yin_C_F0811_v1.md#small-support) | Sublinear dimension of the kernel on the original samples. |
| dependency | [kernel criterion for (29)](Yin_C_F0811_v1.md#classify) | All-size spectral consequence on the perturbed kernels with second coordinate zero. |
| dependency | [the positive compression in (34)](Yin_C_F0815_v1.md#trace) | Compression identity, trace argument and variational bound for the affine output. |
| dependency | [Laurent parameter](Yin_C_F0815_v1.md#cubic) | Laurent representation and uniform bounds on the degree and algebraic constants. |
| review | [Independent review](../audits/reviews/Yin_R_F0820_v1.md#finding) | Independent review of the simultaneous escape estimates on both sides of integer resonances and of the computable drift. |
