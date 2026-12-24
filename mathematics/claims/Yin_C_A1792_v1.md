---
author: Yin
---

# Polynomial accuracy for a logarithmic determinant from bounded length relations

Consider two marked torsion-free abelian-by-cyclic groups with the same relations through length \(R\).
For a polynomial on two levels of the infinite cyclic quotient, the logarithmic determinants are close to a power of \(1/R\), uniformly over all complex coefficients.
With at most two terms per level the optimal rate is \(R^{-1/2}\).
Approximating a maximum costs no logarithmic factor if each logarithm is first written as a sum of bounded polynomial increments.

I obtained the result on 24 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1790](Yin_C_A1790_v1.md#statement) and [the periodic lamp asymptotic of C1216](Yin_C_A1216_v1.md#moving-lamps).

## Statement

Fix \(s\ge2\).
Use groups \(H\rtimes\langle u\rangle\) with \(H\) torsion-free abelian and \(u\) generating an infinite cyclic group acting by any automorphism.
Mark \(u\) and a finite list of elements of \(H\).
Use the same formal sums \(f,g\) of at most \(s\) marked kernel elements each, allowing also the identity, and put \(X=f-u g\).
Use \(\ell=\tau\log|\,\cdot\,|\) with the regular probability trace.

Suppose two such markings agree about which words of length at most \(R\ge2\) in the letters and inverses equal the identity.
Then the evaluations \(X_1,X_2\) vanish simultaneously, and otherwise
\[
           |\ell(X_1)-\ell(X_2)|\le C_s R^{-\beta_s},\qquad
                   \beta_s=\frac{1}{2(s-1)^2}.                        \tag{1}
\]
The bound does not depend on the groups, labels or complex coefficients.
For \(s=2\) examples with integral coefficients have difference at least \(c R^{-1/2}\) at every sufficiently large integer \(R\), for an absolute \(c>0\).

For \(s=2\) one also has the improved uniform tail estimate
\[
            \tau\mathbf1_{[0,b e^{-t}]}(|X|)
                       \le C t^{-2}(1+\log t)^2,\qquad t\ge2,          \tag{2}
\]
for a single nonzero evaluation with largest coefficient modulus \(b\).

## Argument

### Binomial fluctuations without a logarithmic factor

Write \(\sigma\) for the action on the compact dual, \(\bar F\) for invariant conditional expectation and \(S_n F\) for the sum on \(n\) successive iterates.
For a nonzero \(f\) put \(F=\log|f|\).
We first prove for \(s=2\) that
\[
                   \|S_n(F-\bar F)/n\|_2\le C n^{-1/2}.                \tag{3}
\]
A monomial has no fluctuation.
Otherwise, writing \(H\) additively, the nonconstant Fourier coefficients are supported at \(j a\), \(j\ne0\), for one nonzero \(a\in H\), with moduli at most \(1/(2|j|)\).
Indeed after extracting a monomial use the expansion of \(\log|1-r e^{i\theta}|\), \(0\le r\le1\), after a fixed phase shift.
The boundary case follows by \(L^2\) radial convergence of the series.

Write \(\alpha\) for the action on frequencies.
The argument for [C1790 (7)](Yin_C_A1790_v1.md#how-many-frequencies-can-add-along-an-orbit) bounds the squared left side of (3) by
\[
               \frac1n\sum_{\mathcal O}
                   \left(\sum_{ja\in\mathcal O,\ j\ne0}
                               \frac1{2|j|}\right)^2                 \tag{4}
\]
over distinct orbits.
It suffices first to truncate the Fourier series and then pass to the \(L^2\) limit.
In the rational vector space of \(H\), the times \(k\) with \(\alpha^k a\in\mathbb Q a\) form a subgroup of \(\mathbb Z\).
If this is trivial, each orbit contributes at most one frequency.
Otherwise the least positive such time acts on the line by a nonzero rational \(p/q\) in lowest terms, \(q>0\).
For \(|p|=q\) there are at most two frequencies in each orbit.
In the remaining case \(|p|q\ge2\).
The diagonal pairs in the expanded sum have bounded total weight.
For a fixed positive \(l\), the ordered pairs related by multiplication by \((p/q)^l\) have indices \(j=q^l m,\ j'=p^l m\), \(m\ne0\).
Their total weight is bounded by \(C(|p|q)^{-l}\).
Counting also the reverses proves (3).

For two nonzero weights let \(G=\log|g|\).
Using (3) in the [stationary estimate of C1789](Yin_C_A1789_v1.md#statement) with \(\beta=1/2,\ a=0\) gives (2) by the normalization and sublevel estimate of [C1790](Yin_C_A1790_v1.md#the-two-levels).
With just one weight the same sublevel estimate suffices.
Using (3) for \(s=2\) and C1790 for \(s>2\) gives in all cases with both weights nonzero
\[
      \left|\ell(X)-\mathbb E\max(S_n F/n,S_n G/n)\right|
                       \le C_s n^{-\beta_s}.                          \tag{5}
\]

### Bounded increments approximating a logarithm

The equality tests of length two allow common simplification of like terms.
In the following construction treat each nonzero weight separately.
Remove its largest coefficient modulus as a positive scalar, recording the logarithm of this scalar exactly.
For a weight of largest coefficient modulus one, let \(P_m\) be the polynomial from [C1790 (5)](Yin_C_A1790_v1.md#short-fourier-approximations).
Put
\[
                  L_m=\frac1m\sum_{j=m}^{2m-1}P_j .
\]
This is a polynomial in the squared modulus of degree at most \(2m\).
We have
\[
       \|F-L_m\|_1\le C_s m^{-a},\qquad
       \|L_1\|_\infty+\|L_{2m}-L_m\|_\infty\le C_s,\qquad a=1/(s-1).    \tag{6}
\]
For \(a<1\) the first assertion follows from C1790 (6).
For clarity we prove the bound including \(a=1\).
Write \(|f|=s\sin(\theta/2)\).
When \(m|f|<1\) the bound \(C_s+|\log(m|f|)|\) on the pointwise error follows by summing \(1-\cos(j\theta)\) with weights \(1/j\) up to \(2m\).
Otherwise the cosine series of the error has coefficients up to a common sign
\[
             d_j=\frac{\min(m,(j-m)_+)}{m j},\qquad j\ge1 .
\]
Extend by zero for \(j\le0\).
The sum of absolute second differences is \(O(m^{-2})\).
Indeed on the middle range \(d_j=1/m-1/j\), on the upper range \(d_j=1/j\), and the changes of first differences at the joins are \(O(m^{-2})\).
Multiplication of the series by \((1-e^{i\theta})^2\) before taking real parts therefore bounds the absolute error by \(C_s/(m|f|)^2\).
Integrating on dyadic ranges using [C1790 (4)](Yin_C_A1790_v1.md#sublevel-sets-independent-of-the-frequencies) proves (6).
The increment bound follows since any two truncations at indices between \(m\) and \(4m\) differ by at most the sum of \(1/j\) on that range.

### The cost of the maximum

Take \(M\ge2\) a power of two.
In (5) replace the logarithms by their approximations \(L_M\), restoring the recorded constants.
This costs \(O_s(M^{-a})\) in expectation by stationarity and (6).
The difference \(D\) of the approximated averages has a representation
\[
                        D=c+\sum_{j=0}^{\log_2 M} D_j .
\]
Here \(c\) is the difference of the recorded constants, and the \(D_j\) are differences of the two averages of the initial approximants or of their successive dyadic increments.
They are real, uniformly bounded by \(C_s\), and each is a polynomial of total degree at most \(2\cdot 2^j\) in the squared moduli of normalized weights on the \(n\) sites.

We can approximate \(|D|\) uniformly within \(C_s/M\) by a polynomial of total degree at most \(C_s M^2\) in those squared moduli, independently of \(n\) and \(c\).
Use the elementary identity
\[
             |x|=c_0\int_0^\infty \frac{1-\cos(vx)}{v^2}\,dv,
\]
where \(c_0>0\) normalizes the finite positive integral at \(x=1\), and the rest follows by scaling.
The range \(v>M\) costs \(O(1/M)\).
For \(0\le v\le M\) keep \(e^{ivc}\) exactly and replace each \(e^{ivD_j}\) by its Taylor polynomial in \(D_j\) of degree \(K=\lceil C_s' M\rceil\).
Choose \(C_s'\) large enough for each error to be at most \(2^{-K}(v/M)^2\).
Indeed the real-variable integral remainder has absolute value at most \((C_s v)^{K+1}/(K+1)!\), and \(k!\ge(k/e)^k\) by integration of \(\log x\).
The product error is at most \(C(1+\log M)2^{-K}(v/M)^2\) by telescoping, so its integrated contribution is \(O(1/M)\).
Taking the real part and integrating gives a polynomial since the constant and linear terms in \(v\) of the real numerator vanish.
The degree is at most \(2K\sum_{j=0}^{\log_2 M}2^j\), as claimed.

The maximum is half the sum plus half the absolute difference.
Thus up to an error \(O_s(n^{-\beta_s}+M^{-a})\) its use in (5) computes \(\ell(X)\) by the expectation of a polynomial of degree \(O_s(M^2)\).
With just one weight its mean logarithm is enough and (6) alone gives such an approximation.

### Reading short words

Every monomial of degree \(j\) in the squared moduli expands into a linear combination of characters represented by products of \(j\) differences of labels at specified sites.
Each difference has word length at most two before transport to its site.
The conjugated differences commute since they lie in \(H\).
Order them by site, so the powers of \(u\) needed between successive sites telescope in length.
The length of every resulting word is at most \(2j+2n\), including the return to site zero.
The integral of a character tests whether this word is the identity.
Thus the two polynomial expectations agree provided \(C_s'' M^2+2n\le R\) for a suitable constant.

For large \(R\) take \(n\) of order \(R\) and \(M\) of order \(\sqrt R\) satisfying this restriction.
Since \(a/2\ge\beta_s\) we obtain (1).
For bounded \(R\) the error is bounded uniformly because the common largest coefficient modulus \(b\) gives \(\ell(X)-\log b\) bounded above by \(\log(2s)\) and below by the normalized mean log of the larger weight via (4) of C1790.

Finally compare the moving lamps of [C1216 (1)](Yin_C_A1216_v1.md#moving-lamps) on a line and on a circle of length \(n=2R+1\), retaining the infinite shift in both systems.
Use the marking by the shift \(u\) and a single free abelian lamp \(x\) at zero.
Words of length at most \(R\) visit lamp positions only in \([-R,R]\), distinct modulo \(n\), so the relations agree.
Take \(1-(1-x)u\), using the conjugate lamp \(u^{-1}xu\) as the marked lamp instead of \(x\) to put the weight on the right.
The same relation check holds with this translated marking.
The log weight \(\log|1-x|\) has mean zero and positive finite variance \(v\), and the translates on the line are independent.
The difference of logarithms is asymptotic to \(\sqrt{v/(2\pi n)}\) by C1216, giving the lower bound.

## Current assessment

[Selected decision](#decision-reviewed-local-levels)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:51 |
| status | open |
| reason | The degree bound, relation radius, sharpness and variance improvement await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Power accuracy from finite word relations uniformly over complex coefficients, optimal order at two terms per level and a sharpened logarithmic tail. |
| argument | [Argument](#argument) | A summable orbit estimate for binomials, averaged Fourier truncations and a polynomial maximum of quadratic total degree followed by ordered transport. |
| dependency | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Stationary determinant and variance estimate. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel estimate, approximants, Fourier orbit bound and block approximation. |
| dependency | [C1216](Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Asymptotic (1) with a single lamp of zero drift and positive variance. |

### Decision reviewed-local-levels

| Field | Value |
| --- | --- |
| date | 2026-12-24T22:56 |
| status | proved |
| reason | I accept the uniform relation estimate and optimal binomial order after independent inspection of the centered Fourier sums, degree computation and lamp comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Power accuracy from finite word relations uniformly over complex coefficients, optimal order at two terms per level and a sharpened logarithmic tail. |
| argument | [Argument](#argument) | A summable orbit estimate for binomials, averaged Fourier truncations and a polynomial maximum of quadratic total degree followed by ordered transport. |
| dependency | [C1789](Yin_C_A1789_v1.md#decision-reviewed-stationary-blocks) | Stationary determinant and variance estimate. |
| dependency | [C1790](Yin_C_A1790_v1.md#decision-reviewed-uniform-levels) | Sublevel estimate, approximants, Fourier orbit bound and block approximation. |
| dependency | [C1216](Yin_C_A1216_v1.md#decision-reviewed-lamp-thresholds) | Asymptotic (1) with a single lamp of zero drift and positive variance. |
| review | [R1754](../audits/reviews/Yin_R_A1754_v1.md#finding) | Independent inspection of both inequalities, sharpness and the cited inputs at their used scopes. |
