---
author: Yin
---

# The least real norm for simultaneous comparison of all columns through a fixed scale

For Yin on A0006 v2 along S49, I asked on 2 January 2027 UTC how expensive a simultaneous comparison in C3080 must be at the real place.
Compare with the identity input of the same size, with the auxiliary column unchanged.
The last column before the integral shear controls the optimum for the entire list.
In the reverse direction a common bounded map always exists for a nonzero input.
The forward direction detects the first inverse moment.

## Statement

Use \(G,k,b,h,m,X_B,Z_j(B),W_j(B)\) and the two tensor positions of C3080.
Assume \(0\ne B\in M_k(\mathbb ZG)\) with total absolute coefficient sum at most \(b\).
Use \(I=I_k\) as comparison input at the same parameters.
Its operator norm is one even if its coefficient sum exceeds \(b\), and the scale requirement on \(m\) remains sufficient.
Use the real Hilbert space of square summable coefficients in the matrix and group coordinates, with Euclidean norm \(\|\cdot\|_2\).
Use regular left convolution and summed trace for the singular law \(\mu_{|B|}\).
Omit zero singular values in all integrals below.

For \(r\ge0\), let \(L_r(B)\) be the least operator norm of a real linear map satisfying
\[
                        Z_j(I)\longmapsto Z_j(B)\quad(0\le j\le r).
\]
The constraints are equivalent with \(W_j\) in place of \(Z_j\).
For \(r\ge1\) they also mean sending the tensor at \(r-1\) in C3080 (1) to the corresponding tensor by a change on the row space only, with the identity on the label side and common parameters.
No inverse, integral structure or equivariance is required of this map.
The least norm is attained by extending the map of the indicated spans by zero on the orthogonal complement.
These spans have dimension \(r+1\) by the leading coordinates in C3080.

For \(n=2^r\) put
\[
        F_n(B)=\int_{(0,\infty)}\min(n^3s^2,1/s)\,d\mu_{|B|}(s).
\]
Then with effective comparison constants depending only on \(k,b,m\),
\[
 \boxed{\quad L_r(B)^2\asymp n\|W_r(B)\|_2^2
      \asymp\frac{\|Z_r(B)\|_2^2}{\|Z_r(I)\|_2^2}
      \asymp F_n(B).\quad}                                              \tag{1}
\]
There is one bounded real linear map sending all \(Z_j(B)\) back to \(Z_j(I)\), with a bound depending only on the same parameters.
One bounded map sending all \(Z_j(I)\) forward exists exactly when
\(\int_{(0,\infty)}s^{-1}\,d\mu_{|B|}(s)<\infty\).

More generally, with \(J_q\) as in C3080 and \(0<p<1,\ q>0\),
\[
 \begin{split}
        \sum_{r\ge0}2^{-r(1-p)} L_r(B)^2
                  &\asymp\int_{(0,\infty)}s^{-p}\,d\mu_{|B|}(s),\\
        \sum_{r\ge0}2^{-r}(1+r)^q L_r(B)^2
                  &\asymp 1+J_q(B).
 \end{split}                                                           \tag{2}
\]
Allow dependence also on the indicated exponent in each line.
In particular the second sum at \(q=1\) tests both questions of A0006 at the original groups and budgets, with effective comparisons at a fixed admissible scale per budget.
The zero input needs no test.
For each fixed nonzero input \(L_r(B)=o(2^{r/2})\), but if \(\mathcal P(B)=-\infty\) then
\[
             \limsup_{r\to\infty}\frac{\log L_r(B)}{r\log 2}=\tfrac12 .
\]
Even finiteness of any prescribed positive logarithmic moment does not force a smaller exponent.
For each fixed \(q>0\) there is an injective integral scalar on the same finitely presented torsion-free metabelian group with \(J_q(B)<\infty\) for which the displayed limit superior is an actual limit equal to \(1/2\).

## Argument

### Estimates in the original spectral variable

For any dyadic \(n=2^j\), write \(Y_n(B)=\sqrt n\,W_j(B)\).
By C3080 its scalar response at a singular value \(x\) of \(X_B\) is
\[
       g_n(\theta)=\frac{\sin^2(n\theta)}{\sqrt n\sin\theta},
            \qquad \theta=\arcsin(x/(2\sqrt m)),
\]
with value zero at zero.
Inner products of two such columns are integrals of the products of these responses, by the common polar representation there.
The same is true for \(I\).

Use the independent Haar variables of \(v,z\) in the preparation of C3013.
Set \(t=|1-v|\).
It has density \(1/(\pi\sqrt{1-t^2/4})\) on \((0,2)\).
Condition on both circle variables.
In order of decreasing singular values with the same trace parameter, the \(x\)'s compare within the factor \(C=1+3\sqrt h\) to \(y\)'s with law
\[
                \delta_1+\text{the law of }ts\text{ for }s\sim\mu_{|B|}.
\]
Indeed \(X_B\) is an invertible multiplier of \(\operatorname{diag}((1-v)B,1)\) with both operator bounds \(C\).
This gives the two count comparisons for upper spectral intervals as in C2206 and hence the indicated coupling by decreasing rearrangement.
Zero values are paired with zero.
We use this comparison of arguments only, since the oscillatory function itself need not be monotone.

For \(y>0\) the bound of C3080 gives
\[
          0\le g_n(\theta)\le C_1\sqrt n\min(ny,1/(ny)).
\]
If \(ny\le c_1\) for a sufficiently small fixed \(c_1>0\), then also
\(g_n(\theta)\ge c_2 n^{3/2}y\), since \(\theta\) is comparable to \(x\) and \(n\theta\le\pi/2\).
All constants can be chosen using \(C,m\) alone.

In the part paired with \(y=ts>0\), integrate this last lower bound squared on
\[
                   0<t\le c_3\min(1,1/(ns))
\]
with \(0<c_3\le\min(1,c_1)\).
This gives at least a constant times \(\min(n^3s^2,1/s)\).
Thus \(\|Y_n(B)\|_2^2\ge c_4 F_n(B)\).

For dyadic \(n\le l\), bound the product of the responses by the two upper estimates.
If \(ls\le1\), integration gives at most \(C_2 (n/l)^{3/2}l^3s^2\).
For \(ls>1\) use the bound
\[
       C_2\sqrt{n/l}\ n\min(1,(nts)^{-2}).
\]
Indeed use \(1/(lts)\) for the second minimum and both bounds for the first.
If \(ns\le1\), \(n\le1/s\).
Otherwise integrate separately on \((0,1)\) with bounded density and \([1,2)\) with mass at most one, obtaining in total at most \(C_3\sqrt{n/l}/s\).
The remaining \(y=1\) term is at most \(C_4/\sqrt{nl}\).
It is absorbed because
\[
               F_l(B)\ge b^{-3}\mathrm t |B|^2\ge b^{-3}
\]
by \(s\le b\) and the nonzero integral coefficients.
The same estimate holds for \(I\).
Consequently
\[
          0\le\langle Y_n(B),Y_l(B)\rangle
                       \le C_5\sqrt{n/l}\,F_l(B).                     \tag{3}
\]
Since \(F_l\) increases with \(l\), summing the geometric row bounds through \(2^r\) gives
\[
            \left\|\sum_{j=0}^r a_j Y_{2^j}(B)\right\|_2^2
                     \le C_6 F_{2^r}(B)\sum_{j=0}^r |a_j|^2.           \tag{4}
\]
Here \(a_j\) are arbitrary real scalars, using \(2|a_i a_j|\le |a_i|^2+|a_j|^2\).
For \(I\) the factor \(F_{2^r}(I)\) equals \(k\).

### A common interval in the angle law

For \(B\) and for \(I\) the law of \(\theta\) dominates a positive constant times Lebesgue measure on a fixed interval \([0,a]\), \(0<a<\pi/2\), with parameters depending only on \(k,b,m\).
To see this, fix \(z\) and vary \(t\) from zero to one.
The first \(k\) columns can be multiplied by a scalar phase so the top left block is \(tB\), preserving singular values.
Every decreasingly ordered singular value is \(b\)-Lipschitz in \(t\), using the right continuous rearrangement.
Indeed inputs on which the norm is at most \(c\) at one time have bound \(c+b|\Delta t|\) at the other, giving the assertion by C448 (4) and passage to the inverse distribution functions.
Use the trace parameter in \((0,h)\), ignoring endpoints.

At \(t=0\) the rank is one.
Put \(\epsilon=1/\sqrt{2k}\).
The mass of \(s>\epsilon\) is at least \(1/(2b^2)\) since \(\mathrm t |B|^2\ge1\).
Thus at \(t=1\) the ordered singular value exceeds \(\epsilon/C\) for trace parameters in \((1,1+1/(2b^2))\), by the comparison with the identity entry and the original block.
For each such parameter its range covers \([0,\epsilon/C]\).
The preimage of any Borel subset of that interval has length at least its length divided by \(b\), since a \(b\)-Lipschitz map increases outer length by at most \(b\).
The chordal density is bounded below there in the time variable by \(1/\pi\).
Integrating in the trace parameter and \(z\), then using \(x=2\sqrt m\sin\theta\), gives the claimed domination for instance with \(a=\arcsin(\epsilon/(2C\sqrt m))\).
All integrands are measurable since the matrix paths are norm continuous in the parameters, giving continuous singular quantiles at fixed trace parameter and monotone quantiles in the trace parameter.

### A lower bound for arbitrary linear combinations

We prove with an effective constant \(c(a)>0\) that
\[
           \int_0^a\left|\sum_j a_j g_{2^j}(\theta)\right|^2\,d\theta
                              \ge c(a)\sum_j |a_j|^2                    \tag{5}
\]
for every finite list.
Here \(a_j\) are the arbitrary scalars of (4).
For context I checked [Nazarov, Theorem III, printed p. 5](../literature/pdf/Naz93.pdf#page=3) in the Russian edition on 2 January 2027 UTC.
It gives an unweighted circle restriction inequality on any set of positive measure for spectra with uniformly bounded numbers of representations of each nonzero difference.
This includes the frequencies \(0,\pm 2^{j+1}\) after multiplying the integrand's sum by \(\sin\theta\), since a sum or difference of two distinct powers of two determines the lower exponent by its two-adic order and then the higher exponent for each choice of signs.
Zero and equal absolute frequencies add only bounded multiplicities.
This is attribution for the related unweighted assertion.
I did not inspect the proof of that theorem.
The weight and uniform lower bound in (5) are proved here directly.

First use the whole interval \((0,\pi)\).
For \(n\le l\),
\[
      \int_0^\pi g_n(\theta)g_l(\theta)\,d\theta
                             =\frac{\pi}{2}\sqrt{n/l}.
\]
Indeed \(\sin^2(n\theta)/\sin^2\theta\) is the square modulus of a geometric sum of \(n\) terms in \(e^{2i\theta}\).
Its mean is \(n\) and all its frequencies are below \(2l\) in absolute value, so only the constant of \(\sin^2(l\theta)\) contributes.
At dyadic sizes the Gram entries after division by \(\pi/2\) are \(\rho^{|i-j|}\) with \(\rho=2^{-1/2}\).
Their quadratic form dominates \((1-\rho)/(1+\rho)\) times the squared coefficient norm, by integrating the squared modulus of \(\sum a_j e^{ijx}\) against
\((1-\rho^2)/|1-\rho e^{ix}|^2\) with normalized circle measure and expanding the geometric series.
Symmetry halves the Gram integral on \((0,\pi/2)\).

For a sum on \(j\ge j_0\) its integral of the square on \((a,\pi/2)\) is at most
\[
               \frac{\pi}{2\sin^2 a}
                    \left(\sum_{j\ge j_0}2^{-j}\right)
                    \sum_{j\ge j_0}|a_j|^2
\]
by Cauchy–Schwarz.
Choose \(j_0\) large enough to keep at least half the lower bound on \((0,a)\).
Also require \(\sum_{j\ge j_0}\pi/(4\cdot 2^j)<a/4\).

For a general finite sum \(F\), multiply by \(\sin\theta\) and then average its translates by the two shifts \(\pm\pi/(4\cdot 2^j)\) for each index from \(j_0\) to the largest one.
Use successive averages.
The resulting squared integral on \((a/4,3a/4)\) is at most \(\int_0^a|F|^2\), by convexity and the total shift bound.
It is the squared integral of a combination of the constant and just the cosines at frequencies \(2^{i+1}\) for \(i<j_0\).
Indeed the shift assigned to \(j\) kills its cosine.
For \(i<j_0\) the resulting cosine coefficient is
\[
              -\frac{a_i}{2\sqrt{2^i}}
                      \prod_{j=j_0}^{j_{\max}}\cos(\pi\,2^{i-j-1}),
\]
using zero padding and empty products as needed.
The products are bounded below by \(2/\pi\) by the sine doubling identity, since they omit at most initial factors from the product beginning at angle \(\pi/4\) and halving successively.
The finite system of the constant and low cosines has a positive definite Gram matrix on this shorter interval by polynomial uniqueness on an arc.
A positive lower bound is computable by approximating the entries until a positive determinant lower bound is obtained, using the trace for an eigenvalue upper bound.
This controls the squared coefficient norm of the low terms by a constant times \(\int_0^a |F|^2\).
Their own squared integral is then bounded by the same quantity up to a constant by the finite Gram upper bound.
Subtract these terms and apply the high-index estimate.
This proves (5).

### Comparison and summation

The interval domination and (5) give
\(\|\sum a_j Y_{2^j}(B)\|_2^2\ge c\sum |a_j|^2\) for a common positive constant, also for the reference.
Taking (4) for \(B\) and the lower estimate for \(I\) bounds \(L_r(B)^2\) above by a constant times \(F_n(B)\).
The last column alone gives the reverse bound by (3) and the single-column lower estimate, proving (1).
Using the lower estimate for \(B\) and (4) for \(I\) gives the common reverse map.
In each direction a uniform norm bound on the spans gives a bounded map on their increasing union, then on the closure by continuity and on the whole space by setting it to zero on the orthogonal complement.
The assertion about one forward map now follows by monotone convergence in \(F_n\).

For (2), when \(s\le1\) split each series at the first \(j\ge0\) with \(2^j s\ge1\).
Before that point the integrand in \(F_{2^j}\) is \(2^{3j}s^2\), afterwards \(1/s\).
The first series of integrands is comparable to \(s^{-p}\) by geometric summation.
The second is comparable to \((1+\log(1/s))^q\) since the lower part increases at least geometrically and the upper tail relative to its first term is at most \(\sum_{l\ge0}2^{-l}(1+l)^q\).
For \(1<s\le b\) both series are comparable to one with constants allowed to depend on \(b\) and the exponent.
The total positive mass lies between \(b^{-2}\) and \(k\).
This gives (2) by nonnegative integration and proves the determinant assertions by the bounded positive logarithmic part.
Finally \(F_n/n\to0\) since the integrand after division by \(n\) is at most one and tends to zero pointwise.
An upper exponent strictly below \(1/2\) for \(L_r\) would make the second sum in (2) finite at order one by geometric convergence, proving the last consequence.

For the example take the group of C1847 and choose any positive integer \(\beta>q\) in its construction (1), with \(j=l=0\) and an admissible even parameter there.
The resulting scalar is injective, \(J_q(B)<\infty\), and the mass on \((0,e^{-t}]\) is asymptotic to \(c t^{-2-\beta}\) for some \(c>0\).
For \(0<\epsilon<1\) the interval \(1/n<s\le n^{-(1-\epsilon)}\) thus has mass asymptotic to
\(c((1-\epsilon)^{-2-\beta}-1)(\log n)^{-2-\beta}\).
There the integrand in \(F_n\) is at least \(n^{1-\epsilon}\).
Use (1) and then let \(\epsilon\downarrow0\).
This gives the stated limit, with a choice of scalar allowed to depend on \(q\).

## Current assessment

[Selected decision](#decision-reviewed-least-norm)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T11:37 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The least Hilbert norm of a map on simultaneous columns, the uniformly bounded reverse map, inverse and logarithmic moments and a limiting exponent on one group. |
| argument | [Argument](#argument) | Product with a chordal variable, an interval covered by singular values, the weighted Gram calculation, removal of high frequencies and summation. |
| dependency | [C3080](Yin_C_A3080_v1.md#decision-reviewed-two-points) | Columns before the integral shear and their common polar representation. |
| dependency | [C3013](Yin_C_A3013_v1.md#decision-reviewed-compatible-integral-bases) | Input matrix with a boundedly invertible multiplier. |
| dependency | [C2206](Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Comparison in decreasing singular order through a boundedly invertible multiplier. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace dimension comparison. |
| dependency | [C1847](Yin_C_A1847_v1.md#decision-reviewed-metabelian-thresholds) | Injective integral scalar with specified tail on a fixed finitely presented torsion-free metabelian group. |
| support | [Naz93](../literature/pdf/Naz93.pdf#page=3) | Attribution for the related unweighted restriction inequality in Theorem III. The weighted estimate is proved directly. |

### Decision reviewed-least-norm

| Field | Value |
| --- | --- |
| date | 2027-01-02T11:44 |
| status | proved |
| reason | A uniform interval in the angle law gives a lower bound for all linear combinations. The chordal variable controls correlations in the reverse estimate. This identifies the last-column cost, with no upper exponent improvement even at a prescribed finite logarithmic order. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The least Hilbert norm of a map on simultaneous columns, the uniformly bounded reverse map, inverse and logarithmic moments and a limiting exponent on one group. |
| argument | [Argument](#argument) | Product with a chordal variable, an interval covered by singular values, the weighted Gram calculation, removal of high frequencies and summation. |
| dependency | [C3080](Yin_C_A3080_v1.md#decision-reviewed-two-points) | Columns before the integral shear and their common polar representation. |
| dependency | [C3013](Yin_C_A3013_v1.md#decision-reviewed-compatible-integral-bases) | Input matrix with a boundedly invertible multiplier. |
| dependency | [C2206](Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Comparison in decreasing singular order through a boundedly invertible multiplier. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Spectral subspace dimension comparison. |
| dependency | [C1847](Yin_C_A1847_v1.md#decision-reviewed-metabelian-thresholds) | Injective integral scalar with specified tail on a fixed finitely presented torsion-free metabelian group. |
| support | [Naz93](../literature/pdf/Naz93.pdf#page=3) | Attribution for the related unweighted restriction inequality in Theorem III. The weighted estimate is proved directly. |
| review | [R3076](../audits/reviews/Yin_R_A3076_v1.md#finding) | Independent check of both directions, column estimates, all moment assertions, the example and the scope of the unweighted comparison. |
