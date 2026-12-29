---
author: Yin
---

# Sharp moment stability under free compression and a fixed precision for the two translations

A free compression preserves coordinatewise order of positive contraction moments.
At compression ratio \(c\), the sharp Lipschitz constant through degree \(k\) for the maximum error in the moments is \((1-(1-c)^k)/c\).
Thus the loss stays bounded as the observation time increases.
For the two walks of [C2258](Yin_C_A2258_v1.md#tests), even their finite implication can be tested using only moments of the original Gram matrix with precision of order \(1/n\) independent of time.

I obtained this project deduction for Yin on 29 December 2026 UTC as a quantitative refinement for [A0009 v4](../tasks/Yin_T_A0009_v4.md#contract) along [S110](../strategies/Yin_S_A0110.md#route).
The stability estimate concerns the moments of an operator with spectrum in \([0,1]\), without a restriction on its mass at either endpoint.

## Statement

### Compression of moments

For a probability law on \([0,1]\) let \(F(z)=\sum_{k\ge0}f_k z^k\) be the series of its moments, \(f_0=1\).
For \(0<c\le1\) set
\[
  \eta(z)=1-1/F(z),\qquad \phi(z)=c+(1-c)\eta(z),\qquad
  w=z\phi(w),\qquad F_c(z)=1+\frac{F(w)-1}{c}.                       \tag{1}
\]
Use the unique series \(w\) with zero constant term.
If \(Q\) is a positive contraction of this law in a tracial von Neumann algebra with a faithful normal tracial state, and \(E\) a projection of trace \(c\) free from \(Q\), then \(F_c\) is the normalized moment series of \(EQE\) in the \(E\) corner.
In any case its coefficients decrease from one and are nonnegative.

For a second law write \(\widetilde F\) for its moment series and use tildes on the outputs.
For \(s\in[0,1]\) let \(\phi_s\) correspond to the interpolation \((1-s)F+s\widetilde F\).
Then for \(k\ge1\)
\[
 \boxed{\quad
  [z^k](\widetilde F_c-F_c)
    =\frac1c\sum_{i=1}^k(\widetilde f_i-f_i)
                     \int_0^1 [z^{k-i}]\phi_s(z)^k\,ds .
 \quad}                                                            \tag{2}
\]
These weights are nonnegative.
Consequently \(f_i\le\widetilde f_i\) for \(1\le i\le k\) gives the same order after compression through degree \(k\), and
\[
 \max_{1\le i\le k}|[z^i](\widetilde F_c-F_c)|
       \le\frac{1-(1-c)^k}{c}\max_{1\le i\le k}|\widetilde f_i-f_i| .
                                                                    \tag{3}
\]
For each \(k,c\) the constant is best possible.

### Computation at the two original column counts

Use [C2258 (1)](Yin_C_A2258_v1.md#tests), including its normalization, \(j,N,m\), and either of its lists of inputs and templates.
For the exact input take \(F\) from
\[
             f_k=1-\frac{3n}m+\frac3m\mathrm t\big((I-B^*B/9)^k\big).
                                                                    \tag{4}
\]
For \(i=j,N\) put \(d_i(z)=1-(1-z)F_{i/m}(z)\).
Then the same two identities hold at each of the two addresses.
\[
 \sum_{l\ge0}a_l z^{l+1}
     =\frac{F_{N/m}d_N}{m-Nd_N},\qquad
 \sum_{l\ge0}v_l z^{l+1}
     =\frac{d_j}{(1-d_j)(m-jd_j)} .                                 \tag{5}
\]
Write \(S_L=\sum_{l=0}^L v_l\) as in C2258.
Thus the moment input through degree \(L+1\) suffices for both lists through step \(L\), without expanding any words in the two free generators.
For a replacement moment law through that degree with maximum error \(\delta\),
\[
                    |\widetilde a_l-a_l|\le5\delta/N
                                     \qquad(0\le l\le L).           \tag{6}
\]

### Uniform precision

For each separate reading at time \(l\) or \(L\), allow **any** substitute probability law on \([0,1]\) whose moments through degree \(l+1\) or \(L+1\), respectively, differ from (4) by at most
\[
                               \delta=\frac1{5000m}.
\]
In each \(\widetilde S_L\) compute the entire sum from its one chosen law.
The laws may otherwise vary from one reading to the next.
Each complex strong Atiyah assertion in [C2258](Yin_C_A2258_v1.md#tests) is equivalent to requiring every corresponding test to satisfy (7) for every such choice of readings.
\[
      \boxed{\quad
        \widetilde S_L>1\quad\Longrightarrow\quad
            \exists l\ge0\qquad \widetilde a_l<\frac{n}{18m^2N}
                 \qquad(L\ge0).
      \quad}                                                       \tag{7}
\]
It is equivalent even to requiring that for each test **some** such choice satisfy (7) for all \(L\).
In the negative case there is one test for which all allowed choices have \(\widetilde S_L>1\) for all sufficiently large \(L\), and none has the indicated drop at any \(l\).

For a reading through degree \(k\), it suffices to query \(O(m(1+\log k))\) selected original moments to absolute error \(1/(40000m)\), taking the reported numbers rational.
A finite procedure produces a suitable substitute law with rational support and weights from these data.
No polynomial time bound for determining group moments or for this search is asserted.

The precision order \(1/m\) is necessary for distinguishing \(S_L\le2/3\) for all \(L\) from eventual growth beyond one uniformly over the larger list, even for integral inputs over the trivial group.
This last sharpness assertion concerns that distinction, without claiming a complexity lower bound for deciding either conjecture.

## Argument

### Substitution and the derivative of one coefficient

The recursion \(w=z\phi(w)\) determines the coefficient in each successive degree from earlier degrees.
All these series converge in a neighborhood of zero by analytic inversion of \(w\mapsto w/\phi(w)\) at zero, with \(\phi(0)=c\).
Suppose first \(Q\ne0\) in the stated free realization.
Write \(\Psi=F-1\).
The \(S\)-transform in [C1694 (1), (3)](Yin_C_A1694_v1.md#statement), applied with no eliminated projection and retained projection \(E\), is \(S_{EQE}(y)=S_Q(cy)\) near zero.
The equality on a negative interval gives the analytic identity there and at zero, since the two first moments are positive.
Writing \(y\) for the moment series of the compression minus one, and \(\Psi(w)=cy\), the defining inverse relation gives
\[
             \frac{1+y}{y}z=\frac{1+cy}{cy}w .
\]
This is (1) since \(w/z=c(1+y)/(1+cy)=1-(1-c)/F(w)\).
For \(Q=0\) both moment series are one.
The coefficient bounds for all other laws and ratios follow by approximation.
Use finite discrete laws with rational weights and rational \(c\), represent the law by a diagonal matrix with repeated entries and \(c\) by a constant projection of matching size, and conjugate the first by [C1693 (1)](Yin_C_A1693_v1.md#statement).
This realizes freeness.
Finite partitions of the interval and approximation of the weights suffice for convergence of any finite list of moments.
The coefficients in (1) depend continuously on those moments and \(c>0\).

For every probability law here, \(\eta\) has nonnegative coefficients of sum at most one.
To see this use multiplication by the coordinate on its \(L^2\) space and decompose off the constant unit vector.
For block matrix \(\left(\begin{smallmatrix}a&b^*\\b&D\end{smallmatrix}\right)\), the upper left entry of the resolvent of the form \((I-zQ)^{-1}\) is \(F(z)\), so
\[
                      \eta(z)=za+z^2 b^*(I-zD)^{-1}b .
\]
Positivity of \(D\) gives the coefficients, and \(\eta(z)\le1\) on \(0<z<1\) gives the sum.
In particular \(\phi\) has constant term \(c\), nonnegative coefficients and sum at most one.

Write a dot for differentiation along the interpolation, suppressing \(s\) in the functions.
In (1) the derivative of \(1-(1-c)/F\) with respect to the value \(F\) is \((1-c)/F^2\).
Consequently
\[
 c\dot F_c(z)=\dot F(w)+F'(w)\dot w
          =\frac{\dot F(w)}{1-z\phi'(w)}.                           \tag{8}
\]
Indeed \(\dot w=z((1-c)\dot F(w)/F(w)^2+\phi'(w)\dot w)\).
In Cauchy's formula for the coefficient of degree \(k\) in (8) change variables to \(w\) by \(z=w/\phi(w)\).
The differential is \(dz=(1-z\phi'(w))dw/\phi(w)\), so the coefficient is \([w^k]\dot F(w)\phi(w)^k\).
This is a local change of variable about a simple zero, and every coefficient is differentiable in \(s\) by the finite recursion.
Integration gives (2).

The sum of coefficients through degree \(k-1\) of \(\phi^k\) is at most \(1-(1-c)^k\).
Indeed only products using at least one constant term contribute, and the sum of the other terms of \(\phi\) is at most \(1-c\).
This proves (3), also for every lower degree since the bound increases with \(k\).
For sharpness start with the point mass at one and move a proportion \(s\) to zero.
At \(s=0\) one has \(\phi=c+(1-c)z\) and \(\dot f_i=-1\) for every \(i\ge1\).
The degree \(k\) derivative attains the full bound in absolute value, proving sharpness by taking \(s\) down to zero.

### Reading the two series

Formula (4) includes all the zero padding from C2258 and the three identical copies.
Use (1) on the contraction \(I-X^*X\) for the [mixed columns of C2254 v2](Yin_C_A2254_v2.md#a-rational-choice-of-columns).
For \(i=j,N\) the compression series is the normalized block trace series.
Thus \(d_i\) is the corresponding series in [C2254 v2 (14)](Yin_C_A2254_v2.md#positivity-at-each-step).
The first identity of (5) follows from that formula, and the second from [C2257 (8)](Yin_C_A2257_v1.md#the-two-coefficient-sequences).
All recursions use rational arithmetic when the moment list is rational.

To prove (6), put \(c=N/m\), \(P=F_c,\ d=d_N\), and use tildes on the second set.
Both \(d,\widetilde d\) have zero constant term, nonnegative coefficients and sum at most one by the decreasing moment coefficients.
The difference of the first series in (5), multiplied by \(m\), factors as
\[
 (P-\widetilde P)
   \left(\frac{d}{1-cd}
       -\frac{(1-z)\widetilde P}{(1-cd)(1-c\widetilde d)}\right).
\]
Since \((1-z)\widetilde P=1-\widetilde d\), the sum of absolute coefficients of the parenthesis is at most
\(1/(1-c)+2/(1-c)^2<5\), using \(c\le1/4\).
The largest coefficient difference of \(P,\widetilde P\) through degree \(L+1\) is at most \(\delta/c\) by (3).
Their convolution with this parenthesis proves (6).

### Why precision need not grow

Let \(P=F_{j/m}\), \(p_h=[z^h]P\), \(c=j/m\) and \(d=d_j\), this time on the \(j\) columns.
The sum of coefficients of \(d\) through degree \(h\) is \(1-p_h\).
By (5),
\[
 m\sum_{l\ge0}v_l z^{l+1}
         =\sum_{q\ge1}(1+c+\cdots+c^{q-1}) d^q .                    \tag{9}
\]
For \(S_L\) only the truncation of \(d\) through degree \(L+1\) matters.
Taking all powers of that truncation and evaluating at one gives
\[
           S_L\le\frac{1-p_{L+1}}{m p_{L+1}(1-c+c p_{L+1})}
                                                               \tag{10}
\]
when \(p_{L+1}>0\).
Conversely for integers \(q_0,h\ge1\) with \(q_0 h\le L+1\), keeping just the first \(q_0\) powers of the degree \(h\) truncation gives
\[
                          S_L\ge\frac{q_0}{m}(1-p_h)^{q_0}.           \tag{11}
\]
These estimates also hold for any substitute law.

Put \(r=\operatorname{rk}T\) as in C2258.
For the exact input \(p_h\) decreases to \((1-r/j)_+\) by the [compression rank calculation of C2257](Yin_C_A2257_v1.md#rank-spectral-gap-and-domination).
By (3), a replacement law at time \(L\) changes each \(p_h\), \(h\le L+1\), by at most \(1/(5000j)\).
If \(r\le j-1\), we have \(\widetilde p_{L+1}\ge1/(2j)\) and hence
\(\widetilde S_L\le2j/(m-j)\le2/3\).
If \(r>j\), choose \(h\) so large that \(p_h<1/(10m)\).
Since \(m<24n\le24j\), we have \(\widetilde p_h<1/(8m)\) for every \(L+1\ge h\).
Take \(q_0=2m\) in (11).
For all \(L+1\ge2mh\),
\[
                 \widetilde S_L\ge2(1-1/(8m))^{2m}\ge3/2 .
\]

An integral rank of \(B\) therefore rules out the antecedent in the deficient case.
In the full case \(r=3n>N\) so \(a_l\rightarrow0\) by [C2257 (5) and the gap estimate](Yin_C_A2257_v1.md#quantitative-bounds).
The tolerance in (6) is \(1/(1000mN)< n/(36m^2N)\).
This proves (7) for every choice under either corresponding complex assertion.

Under failure take [C2258 (7)](Yin_C_A2258_v1.md#a-simultaneous-obstruction).
Then \(r>j\) and \(N-r>1/3\).
Every column of \(B\) is nonzero since the nullity is less than one.
By integrality of the coefficients \(\mathrm t(B^*B)\ge n\), so \(\mu\ge n/(3m)\).
By [C2257 (5)](Yin_C_A2257_v1.md#quantitative-bounds),
\[
                  a_l\ge\frac{\mu(N-r)}{mN}
                           >\frac{n}{9m^2N}\qquad(l\ge0).
\]
Thus (6) prevents the indicated drop even if every degree is read from a different approximation.
This gives both quantifiers of (7).

### Sampling and a comparison over the trivial group

Let \(D=40000m\).
Read the moments from degree one to \(k\) by advancing from degree \(i\) by \(\max(1,\lfloor i/D\rfloor)\), stopping at \(k\) or taking \(k\) as a shortened final step.
Above \(2D\) the step before shortening is at least \(i/(2D)\), giving the asserted query count.
On \([0,1]\), \(x^i(1-x)\le1/(i+1)\) by summing \(x^j(1-x)\) over \(0\le j\le i\).
Use the preceding observation on any skipped indices.
With the allowed measurement error this gives a list within \(2/D\) in every coordinate.

Approximate the unknown law by rounding each support point down on the grid of mesh \(1/(Dk)\).
Every moment through degree \(k\) changes by at most \(1/D\) by the derivative bound.
Search rational probability weights on this grid whose moments differ from the filled list by less than \(4/D\) through degree \(k\).
This search terminates since the rounded law has differences at most \(3/D\) and rational weights are dense in the finite simplex.
The resulting moments are within \(6/D<1/(5000m)\) of the original ones.
One need not know the rounded law or have exact equality tests in the free extension to run this step.

Finally take \(B=I_n\) or \(B=\operatorname{diag}(0,1,\ldots,1)\) over the trivial group in the larger template list.
The two exact lists (4) differ by \(3(1-(8/9)^k)/m\) in degree \(k\).
Their average is itself a probability moment sequence, within \(3/(2m)\) of both uniformly at all degrees.
Yet one true input has \(r>j\) and the other \(r\le j-1\), so their exact \(S_L\) separate as proved above.
Consequently any procedure relying solely on such moment data at that larger error cannot uniformly distinguish these two behaviors.

## Current assessment

[Selected decision](#decision-reviewed-uniform-precision)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:45 |
| status | open |
| reason | The moment sensitivity and uniform error tolerances await a separate independent check. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive moment derivative, sharp maximum error bound, finite evaluation and fixed precision for both complex rank tests. |
| argument | [Argument](#argument) | Compression transform, series differentiation and coefficient substitution, two estimates for the finite sum and rational laws from sparse moment data. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Compression with no eliminated projection, used near zero for the moment substitution. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Finite approximation by diagonal laws and free constant projections. |
| dependency | [C2254 v2](Yin_C_A2254_v2.md#decision-reviewed-two-translations) | Marked block trace and first coefficient series in (14). |
| dependency | [C2257](Yin_C_A2257_v1.md#decision-reviewed-three-ranges) | Second coefficient series, ranks, lower bound and decay of the first reading. |
| dependency | [C2258](Yin_C_A2258_v1.md#statement) | Normalization and sparse tests for both complex assertions. |
| dependency | [C2258 interval](Yin_C_A2258_v1.md#a-simultaneous-obstruction) | Existence of an input with nullity in (4/9,5/9) on failure, even in the restricted classes. |

### Decision reviewed-uniform-precision

| Field | Value |
| --- | --- |
| date | 2026-12-29T05:54 |
| status | proved |
| reason | I accept the proof after checking the inverse substitution, positive derivative and truncation estimates against the independent review. The time-independent error bound applies to readings from probability laws with the thresholds of (7). It gives no bound on response time. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive moment derivative, sharp maximum error bound, finite evaluation and fixed precision for both complex rank tests. |
| argument | [Argument](#argument) | Compression transform, series differentiation and coefficient substitution, two estimates for the finite sum and rational laws from sparse moment data. |
| dependency | [C1694](Yin_C_A1694_v1.md#decision-reviewed-schur-interval) | Compression with no eliminated projection, used near zero for the moment substitution. |
| dependency | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Finite approximation by diagonal laws and free constant projections. |
| dependency | [C2254 v2](Yin_C_A2254_v2.md#decision-reviewed-two-translations) | Marked block trace and first coefficient series in (14). |
| dependency | [C2257](Yin_C_A2257_v1.md#decision-reviewed-three-ranges) | Second coefficient series, ranks, lower bound and decay of the first reading. |
| dependency | [C2258](Yin_C_A2258_v1.md#statement) | Normalization and sparse tests for both complex assertions. |
| dependency | [C2258 interval](Yin_C_A2258_v1.md#a-simultaneous-obstruction) | Existence of an input with nullity in (4/9,5/9) on failure, even in the restricted classes. |
| review | [R2227](../audits/reviews/Yin_R_A2227_v1.md#finding) | Independent review of the entire statement and argument, including the two quantifiers and the scope of the precision lower bound. |
