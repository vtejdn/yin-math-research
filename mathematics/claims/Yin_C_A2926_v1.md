---
author: Yin
---

# Uniform recovery of the exterior Brown radius by a prescribed integer vector

On 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) I asked for one explicit coefficient calculation in place of the column infimum in [C2925](Yin_C_A2925_v1.md#statement).
I considered using the free compression column of [C1693](Yin_C_A1693_v1.md#statement) and the conditional inverse calculation in [C1950](Yin_C_A1950_v1.md#conditional-resolvents).
It suffices to add scalar sums of squares in different free factors.
A disk estimate on the Brown potential gives enough projections to make the lower bound uniform.

## Statement

### A recursion and three estimates of the radius

Use the hypotheses and notation of [C2925](Yin_C_A2925_v1.md#statement), including \(0\ne B\in M_k(\mathbb ZG)\) with total absolute coefficient sum at most \(b\), the integer \(m\ge b^4+b^2\), and either of the matrices \(T=T_m\) of size \(l=k^2+1\) over the wreath product \(J\).
Take the regular probability trace \(\tau\) on scalars and sum it on matrix diagonals for \(\mathrm t\).
Set
\[
 R=\max(m,\rho(T)),\qquad \beta=\log(R/m),
 \qquad E=\exp(\mathrm t\log(I+B^*B)-2\mathcal P_G(B)).
\]
Here \(\rho\) denotes the outer Brown radius.

Use an extra free infinite cyclic factor with generator \(v\).
In \(\mathbb Z[J*\langle v\rangle]\) form
\[
  W_j=\sum_{a,c=1}^l ((T^j)_{ac})^*(T^j)_{ac},\qquad
            S_0=l,\quad S_n=m^2 v S_{n-1}v^{-1}+W_n .                 \tag{1}
\]
Choose an integer \(C_0=C_0(k,b)\ge1\) bounding the total absolute coefficient sum of \(T\) after removing \(m\) times the diagonal projection in [C2922 (3)](Yin_C_A2922_v1.md#statement).
One may bound each sum in that construction by addition, each product by multiplication and each lamp and shift by one before any cancellations.
Define for \(n\ge1\)
\[
 \begin{split}
   U_n&=l(n+1)(m+C_0)^{2n},\qquad h_n=\lceil U_n/m^{2n}\rceil,\\
   \xi_n&=(2U_n-S_n)^{h_n},\qquad
        R_n=\frac{\langle \xi_n,S_n\xi_n\rangle}{\|\xi_n\|_2^2}.
 \end{split}                                                          \tag{2}
\]
The inner product and norm are of the coefficient vectors, and \(S_n\) acts by left convolution.
This prescribed vector is nonzero and \(R_n\) is a positive rational computed by finite integer sums and one division, given equality of group words.

For any of
\[
  Q_n=\min\sigma(S_n),\qquad Q_n=(\tau(S_n^{-1}))^{-1},
                       \qquad Q_n=R_n
\]
using the regular spectrum, one has
\[
     \boxed{\quad
       |\log Q_n-2n\log R|\le C\sqrt{n\log(n+2)} .
     \quad}                                                           \tag{3}
\]
Here and below the positive constants are computable in \(k,b,m\), independent of the input, all groups and row orders.
Moreover when \(E\le m^{1-\varepsilon}\) for \(0<\varepsilon<1\), one has
\[
                0\le \log(Q_n/m^{2n})
                         \le C_\varepsilon\log^2(n+2),                \tag{4}
\]
allowing the constant to depend also on \(\varepsilon\).

For label lengths measured in the group elements of the support of \(T\) and \(v\), the vector in (2) uses words of length at most \(2n h_n\).
In particular, for any prescribed \(\gamma>0\), the choice of sufficiently large \(m\) in terms of \(k,b,\gamma\) gives length at most \(e^{\gamma n}\) for all sufficiently large \(n\).
This does not bound the number of terms by \(e^{\gamma n}\).

### The threshold and the column infimum

For either version,
\[
       E\le m\quad\Longleftrightarrow\quad
                    \liminf_n \frac1n\log(R_n/m^{2n})=0 .             \tag{5}
\]
For a nonempty family of inputs at fixed \(k,b\), the liminf condition at a common \(m\) holds for each member if and only if the corresponding sequence tends to zero uniformly in the family.
Thus a fixed parameter making this hold is equivalent to the original uniform lower bound, with the explicit transfers of C2925.
A single input, all inputs at given \(k,b\), and those on one fixed original group are allowed.
The zero input again needs no test.
All group extensions preserve torsion-freeness.

For \(D_{n,d}\) of [C2925 (1)](Yin_C_A2925_v1.md#statement), in either the last power or the direct sum version there, set \(s=\min(n,\log(d(n+2)))\).
For every allowed \(n,d\),
\[
  n\beta-C\left(\sqrt{n\log(n+2)}+n/d\right)
          \le\log^+D_{n,d}\le n\beta+C\sqrt{ns}.                       \tag{6}
\]
In particular a single multiplicity \(d=n+2\) gives the radius uniformly up to the same order of error in the logarithm as (3).
These estimates leave open whether the threshold in (5) exists for all torsion-free inputs.

## Argument

### Upper moments measured at the actual radius

Use \(\Phi\) from [C2922 (2)](Yin_C_A2922_v1.md#statement), \(H=B^*B,\ w_0=R-m\).
By the crossing equation of C2922 and the common exterior potential in [C2923](Yin_C_A2923_v1.md#moment-comparisons), \(\Phi(w_0)\le\log R\) with equality if \(w_0>0\).
At zero use \(\Phi(0+)=\log E\).
The construction and the choice of \(C_0\) give \(\|T\|\le m+C_0\), so \(R\le m+C_0\).

For \(h_w(x)=\log(1+x/(w+x^2))\) on \(x>0\), set \(h_w(0)=0\).
For \(w>w_0,\ 0<x\le b^2\),
\[
 \begin{split}
  h_{w_0}(x)-h_w(x)
       &\ge\frac{(w-w_0)x}{(w+x^2)(w_0+x^2+x)}\\
       &\ge\frac{w-w_0}{1+b^2} h_w(x)^2 .
 \end{split}
\]
The first inequality applies \(\log(1+z)\ge z/(1+z)\) to the ratio.
For the second use \(h_w(x)\le x/(w+x^2)\) and \(x(w_0+x^2+x)/(w+x^2)\le x+1\).
The resulting comparison holds at zero by definition.
Use the proof of C2925 (5) with
\[
                 w=w_0+k^2(1+b^2)p+1/n,\qquad 0<p\le1 .
\]
The upper bound on the scalar pivot logarithms is still \(1/(2\sqrt w)\), so
\[
       \log\Lambda_{kp}(w)
          \le\Phi(w)+k^2p\,\mathrm t h_w(H)^2\le\Phi(w_0)\le\log R.
\]
Thus [C2923 (8)](Yin_C_A2923_v1.md#moment-comparisons) gives the required bound on the circle at \(m+w\).

In the moving circle argument for C2925 (9), keep \(m+w\) as the radius but divide the \(j\)-th power by \(R^j\).
The proof uses \(w\ge1/n\) for the sampling error and norm estimates.
The upper bound on \(w\) there can be increased by \(C_0\), changing only the constants.
The remaining factor is now bounded by
\[
   ((m+w)/R)^{jp}\le\exp\big((k^2(1+b^2)np^2+p)/R\big)
                                                \qquad(0\le j\le n).
\]
We obtain a computable \(C_1\ge1\) with
\[
      \sum_{j=0}^n\mathrm t|T^j/R^j|^p
                   \le (n+2)^{C_1}\exp(C_1 n p^2).                   \tag{7}
\]
In (7) multiplying each block by \((R/m)^j\) costs at most \(e^{np\beta}\).
This and C2925 (7) with \(p=\sqrt{s/n}\) give the upper side of (6) when \(s<n\).
Otherwise take the zero approximation and use \(\|T\|\le m+C_0\).

### A uniform amount of spectrum just inside the outer radius

Let \(\mu_T\) be Brown measure in summed trace, and put
\[
  G(t)=\int\log^+(|z|/t)\,d\mu_T(z),\qquad
  F(z)=\Phi(z-m)-\log|z|\quad(|z|>m).
\]
For \(t>m\), \(G(t)\) is the circular mean of \(F_+\) at radius \(t\).
Indeed the circular mean of the potential \(\ell(zI-T)\) is \(l\log t+G(t)\) by the circle formula as used in [C1505 (6)](Yin_C_A1505_v1.md#argument).
In [C2922 (8)](Yin_C_A2922_v1.md#the-outer-radius), also valid for the independent copies by C2923, each triangular diagonal term contributes \(k\log t\) to this mean since its underlying selfadjoint spectrum is in \([0,m]\).
The last term contributes \(\log t\) plus the mean of \(F_+\).
In particular these means decrease weakly as \(t\) increases.

Suppose \(0<\delta\le1,\ \beta>\delta\).
Let \(r=R e^{-\delta},\ z_0=R e^{-\delta/2}\) and \(a=m\delta/4\).
The closed disk of center \(z_0\) and radius \(a\) lies in \(r\le |z|\le R\) since \(r>m\) and \(e^{\delta/2}-1\ge\delta/2\).
The harmonic function \(F\) has value at least \(\delta/2\) at the center by monotonicity of \(\Phi\) on the positive ray and \(\Phi(R-m)=\log R\).
Integrate \(F_+\) on the disk and on the containing annulus \(z_0-a\le |z|\le z_0+a\).
The mean value property on the disk and monotonicity of \(G\) give
\[
  \pi a^2\delta/2\le4\pi z_0 a\, G(r),\qquad
               G(r)\ge c_0\delta^2,\quad c_0=\frac{m}{32(m+C_0)} .     \tag{8}
\]

By C1505 (6) at \(T/r\), rescaling the trace to mass \(l\),
\[
                  \mathrm t \log^+(|T^j|/r^j)\ge j G(r) .
\]
Above \(2j\delta\) in this logarithm, (7) and the moment tail inequality give
\[
 \begin{split}
 \mathrm t\big(\log^+(|T^j|/r^j)-2j\delta\big)_+
 &\le \int_{j\delta}^\infty \mathrm t|T^j/R^j|^p e^{-pu}\,du\\
 &\le p^{-1}(j+2)^{C_1}\exp(C_1jp^2-pj\delta).
 \end{split}
\]
Apply (7) with last index \(j\) and take \(p=\delta/(2C_1)\).
For a computable \(A\ge1\) and every \(n/2\le j\le n\), the last bound is at most \(c_0 j\delta^2/2\) provided
\[
                      \delta\ge A\sqrt{\log(n+2)/n} .
\]
Indeed \(1/\delta\le\sqrt n,\ j\delta^2\ge A^2\log(n+2)/2\), and the exponential factor is at most \((n+2)^{-A^2/(8C_1)}\).
Increasing \(A\) absorbs all constants.
The part truncated at \(2j\delta\) then yields
\[
           \mathrm t\mathbf1_{(r^j,\infty)}(|T^j|)
                    \ge c_1\delta,\qquad c_1=c_0/4.                  \tag{9}
\]

To prove the lower side of (6), take
\[
            \delta=A\sqrt{\log(n+2)/n}+2/(c_1 d).
\]
If \(\delta>1\) or \(\beta\le\delta\), that bound follows by \(\beta\le\log(1+C_0/m)\) after increasing \(C\).
Otherwise at least \(c_1\delta/2\) of the mass in (9) for \(j=n\) remains after removing \(1/d\).
The identity [C2925 (2)](Yin_C_A2925_v1.md#statement) now gives \(D_{n,d}^2\ge(c_1\delta/2)\exp(2n(\beta-\delta))\).
The logarithm of \(c_1\delta/2\) costs at most \(O(\log(n+2))\).
This proves (6).

### Free translates of sums of squares

For \(M_j=(T^j)^*T^j\), one has \(W_j=\sum_i(M_j)_{ii}\) and for \(t>0\)
\[
 \begin{split}
  l^{-1}\mathrm t\mathbf1_{(lt,\infty)}(M_j)
                 &\le \tau\mathbf1_{(t,\infty)}(W_j),\\
  \tau\mathbf1_{(lt,\infty)}(W_j)
                 &\le l\,\mathrm t\mathbf1_{(t,\infty)}(M_j).
 \end{split}                                                          \tag{10}
\]
For the first inequality use \(M_j\le l\operatorname{diag}((M_j)_{ii})\) and \((M_j)_{ii}\le W_j\).
For the second, intersect the low spectral subspaces of the \(l\) diagonal entries, each of whose upper tails is bounded by the upper tail of \(M_j\) by compression.
These are the spectral comparisons used in [C2923](Yin_C_A2923_v1.md#the-fixed-exponent-and-a-single-torsion-free-example).

Expansion of (1) gives
\[
              S_n=\sum_{j=0}^n m^{2(n-j)}
                                  v^{n-j}W_j v^{-(n-j)} .
\]
The shifted terms are free.
Indeed the distinct conjugates of \(J\) generate their free product by the reduced word form.
Expanding products of centered group-ring elements then gives trace zero for alternating factors, and approximation in trace square norm one variable at a time gives the same for spectral projections.
Here \(\|W_j\|\le l\|T\|^{2j}\), so
\[
                         l m^{2n}\le S_n\le U_n.                       \tag{11}
\]
In particular \(\xi_n\ne0\).

Take \(\delta=A\sqrt{\log(n+2)/n}\).
In the case of (9) put \(q=\lceil4l/(c_1\delta)\rceil\).
We can assume \(q\le n/2\), since the excluded \(n\)'s are computably bounded.
For each of the last \(q\) indices use the shifted spectral projection of \(W_j\) above \(r^{2j}/l\).
Its trace is at least \(c_1\delta/l\) by (9)–(10).
By [C1342 (6)](Yin_C_A1342_v1.md#the-bottom-of-a-sum-of-free-projections), free projections whose traces sum to at least four have sum at least the identity.
Thus
\[
              S_n\ge l^{-1} m^{2n} \exp(2(n-q)(\beta-\delta)).
\]
Since \(q=O(1/\delta)\), this gives the lower bound in (3) for the bottom of the spectrum.
If \(\beta\le\delta\), \(\delta>1\), or \(n\) was excluded, (11) suffices after increasing the constant.
The other quantities \(Q_n\) are at least the spectral minimum.

### An upper bound on half the space

For every \(L>0\), (10) shows that the sum of the probabilities for \(W_j\) above \(l R^{2j}e^{2L}\) is at most
\[
           l e^{-pL}\sum_{j=0}^n\mathrm t|T^j/R^j|^p .
\]
For \(n\ge2\) take \(p=\sqrt{\log(n+2)/n}\) and \(L=C_2\sqrt{n\log(n+2)}\).
By (7) the displayed bound is at most \(1/2\) for computable \(C_2\) sufficiently large.
For \(n=1\) use the norm bound and increase \(C_2\).
Consequently on the intersection of the shifted low spectral subspaces the compression of \(S_n\) is at most
\[
                       t=l(n+1)R^{2n}e^{2L}.
\]
That intersection has trace at least \(1/2\) by subadditivity of codimensions.
Hence \(\tau\mathbf1_{[0,t]}(S_n)\ge1/2\), since a larger complementary projection would have nonzero intersection with this subspace.
Replacing \(t\) by \(\min(t,U_n)\) retains this conclusion.

If \(E\le m^{1-\varepsilon}\), use \(R=m\).
The proof of the second bound of [C2925](Yin_C_A2925_v1.md#the-two-estimates) gives instead
\[
                \sum_{j=0}^n\mathrm t|T^j/m^j|^p\le(n+2)^{C_3}
\]
with \(p\ge c_\varepsilon/\log(n+2)\) for some choice \(0<p\le1\).
Indeed take \(w=\log(n+2)/n\) and \(p=c/\log(e/w)\) there for \(n\ge2\), and use C2925 (9) with \(npw\le\log(n+2)\).
The initial power is bounded separately.
Thus now \(L=C_4\log^2(n+2)\) suffices with constants depending also on \(\varepsilon\).

### The fixed integer choice

A spectral mass of at least half through \(t\) gives \(\min\sigma(S_n)\le t\) and \((\tau S_n^{-1})^{-1}\le2t\).
For (2) let \(\nu\) be the spectral probability of \(S_n\) at the identity vector, and put \(f(x)=(2U_n-x)^{2h_n}\) on \([0,U_n]\).
Then
\[
        R_n=\frac{\int x f(x)\,d\nu(x)}{\int f(x)\,d\nu(x)} .
\]
For \(t\le x\le U_n\),
\[
         f(x)/f(t)\le\exp(-h_n(x-t)/U_n)
                      \le\exp(-(x-t)/m^{2n}).
\]
Since \(\int f\,d\nu\ge f(t)/2\), taking the supremum of \(y e^{-y/m^{2n}}\) for \(y\ge0\) gives \(R_n\le t+2m^{2n}/e\).
This proves all upper estimates in (3) and (4).

Every term of \(W_j\) has length at most \(2j\), with inverses allowed.
Its conjugation in \(S_n\) adds at most \(2(n-j)\).
This gives the length bound for (2).
For the prescribed \(\gamma\) take \(2\log(1+C_0/m)<\gamma\) and absorb the polynomial factors using the strict inequality.
The inner product in (2) is a sum of squares with integer weights by (1).

Finally \(R=m\) exactly for \(E\le m\) by [C2922 (4)](Yin_C_A2922_v1.md#statement) and C2923, so (3) gives (5) with the uniform assertion.
This use of the family statement fixes \(k,b,m\) throughout.
An element of finite order in the free product belongs up to conjugacy to one factor, since a cyclically reduced word of length at least two has noncancelling powers.
Together with the shift quotient argument in C2922 this verifies the group condition.

## Current assessment

[Selected decision](#decision-reviewed-integer-vector)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T15:27 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recovery of the radius in (3) by an integer vector, the spectral minimum and the reciprocal trace estimate, including (4)–(6), length and family scope. |
| argument | [Argument](#argument) | Moment estimate at the actual radius, disk integral and singular mass, scalar sums on free translates, and concentration for the integer test. |
| dependency | [C2925](Yin_C_A2925_v1.md#decision-reviewed-single-column) | Column error identity and estimates, regularization decrease and moving circle argument, original quantifiers and explicit transfer. |
| dependency | [C2923](Yin_C_A2923_v1.md#decision-reviewed-shrinking-moments) | Two constructions, common exterior potential and radius, spectral comparisons for compressions and power estimates. |
| dependency | [C2922](Yin_C_A2922_v1.md#decision-reviewed-radius-thresholds) | Integral matrix, exterior potential (8), crossing equation and torsion-free extensions. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Circular mean and the positive logarithm lower bound (6) at every power. |
| dependency | [C1342](Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Lower bound (6) for the sum of free projections with possibly different traces. |
| support | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | The free column option considered before shifting different scalar powers. |
| support | [C1950](Yin_C_A1950_v1.md#decision-reviewed-compression-domain) | Conditional inverse for the free compression, for comparison only. |

### Decision reviewed-integer-vector

| Field | Value |
| --- | --- |
| date | 2027-01-01T15:32 |
| status | proved |
| reason | I accept (1)–(11) after R2916. The disk estimate yields a uniform mass at finite powers, and the prescribed vector recovers the radius with the same logarithmic error as the bottom of the spectrum. Its word length estimate permits an exponentially long expansion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Recovery of the radius in (3) by an integer vector, the spectral minimum and the reciprocal trace estimate, including (4)–(6), length and family scope. |
| argument | [Argument](#argument) | Moment estimate at the actual radius, disk integral and singular mass, scalar sums on free translates, and concentration for the integer test. |
| dependency | [C2925](Yin_C_A2925_v1.md#decision-reviewed-single-column) | Column error identity and estimates, regularization decrease and moving circle argument, original quantifiers and explicit transfer. |
| dependency | [C2923](Yin_C_A2923_v1.md#decision-reviewed-shrinking-moments) | Two constructions, common exterior potential and radius, spectral comparisons for compressions and power estimates. |
| dependency | [C2922](Yin_C_A2922_v1.md#decision-reviewed-radius-thresholds) | Integral matrix, exterior potential (8), crossing equation and torsion-free extensions. |
| dependency | [C1505](Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Circular mean and the positive logarithm lower bound (6) at every power. |
| dependency | [C1342](Yin_C_A1342_v1.md#decision-reviewed-free-geometric-sums) | Lower bound (6) for the sum of free projections with possibly different traces. |
| support | [C1693](Yin_C_A1693_v1.md#decision-reviewed-free-basis) | The free column option considered before shifting different scalar powers. |
| support | [C1950](Yin_C_A1950_v1.md#decision-reviewed-compression-domain) | Conditional inverse for the free compression, for comparison only. |
| review | [R2916](../audits/reviews/Yin_R_A2916_v1.md#finding) | Independent review of both versions, finite-power masses, free projections, the explicit vector, uniform error estimates and original quantifiers. |
