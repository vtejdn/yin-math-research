---
author: Yin
---

# Returns at the critical radius of the two-height logarithm series

I obtained the estimates and the criterion below on 29 December 2026 UTC for Yin on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
A research delegate for Yin supplied the family built from groups of orders two and three and the use of positive returning words there.
The [centred walk criterion of Dougall and Sharp](../audits/literature/DS24/Yin_U001.md#ds24-u001) identifies the role of amenability.
I include a direct argument in this setting.

## Statement

### Lower bound and radius

Let \(G=\langle g,h\rangle\) have a surjection to \(\mathbb Z\) with values \(m>l>0\) on \(g,h\) respectively.
Set
\[
  \xi=l/m,\quad X_r=2-e^r g-e^{-r}g^{-1},\quad
  Y_r=2-e^{\xi r}h-e^{-\xi r}h^{-1},\quad X=X_0,\quad Y=Y_0 .
\]
Use the group trace \(\tau\) and full logarithmic determinant \(\ell\).
Let \(r>0\) maximize
\[
            \gamma_r=\frac{e^{\xi r}+e^{-\xi r}-2}{e^r+e^{-r}+2}.
\]
It is unique, with \(\tanh(r/2)\tanh(\xi r/2)=\xi\).
Write
\[
    \gamma=\gamma_r,\quad B=Y_r^{-1}X_r,\quad D=-\gamma B,
    \qquad L(z)=-\sum_{n\ge1}\frac{\tau(D^n)}n(z/\gamma)^n .
\]
Then \(\xi^2/6\le\gamma\le\xi^2\).
On the **closed** disk \(|z|\le\gamma\),
\[
 \ell(Y+zX)\ \ge\ \operatorname{Re} L(z),\qquad
 \sum_{n\ge1}\frac{|\tau(D^n)|}{n}(|z|/\gamma)^n
     \le\frac{C(|z|/\gamma)^l}{m\sqrt{l(1-l/m)}}
     \le\frac{C'(|z|/\gamma)^l}{m}.                                \tag{1}
\]
The order \(1/m\) in the lower bound is necessary even for infinite cyclic groups at a fixed fraction of this radius.
The order of the absolute sum at the boundary is sharp for every coprime pair of heights, also on the infinite cyclic group.

The power series \(L\) has radius exactly \(\gamma\) if and only if all three conditions hold.

1. The assignment \(h\mapsto 1,\ g\mapsto -1\) extends to a sign character on \(G\).
2. The set
   \[
                   S=\{h^{-j}g^\sigma:j\ge1,\ \sigma=0,1,-1\}
   \]
   generates \(G\) as a semigroup.
3. \(G\) is amenable.

This concerns a series giving a harmonic lower bound.
It asserts neither equality with the full logarithm nor a comparison outside the disk simply from convergence.

### Small radius with a uniform lower bound on a larger disk

The following two families are torsion-free, nonabelian and have no common nontrivial power of \(g,h\).

* In \(\mathbb Z_b\rtimes\mathbb Z_h\) with \(h b h^{-1}=b^{-1}\), take \(g=b h^m\) for even \(m\ge2,\ l=1\).
  The radius is exactly \(\gamma\).
* Write \(\alpha,\beta\) for the standard generators of \(C_2*C_3\) and take
  \[
    k=(3,\alpha),\quad h=(2,\beta),\quad G=\langle k,h\rangle
         \ \le\ \mathbb Z\times(C_2*C_3).
  \]
  Put \(d=6a+1,\ g=k h^d,\ m=2d+3,\ l=2,\ a\ge1\) an integer.
  The radius is at most \(1/(da)\).

In both examples the radius is of order \(m^{-2}\), yet for some fixed \(C_0,\delta>0\)
\[
                     \inf_{|z|\le1}\ell(Y+zX)\ge -C_0 m^{-\delta}.   \tag{2}
\]
More generally (2) holds for a fixed pair of words giving \(g,h\) in any of the following families whenever the subgroup they generate has the stated height.
Start with fixed marked finite groups.
Use a fixed finite sequence of free products and adjunctions of independent direct factors which are torsion-free abelian groups with arbitrary markings of fixed length.
The constants can depend on the words and this construction, and \(l\) may vary.

## Argument

### Returning words

Differentiating \(\log\gamma_r\) gives \(\xi\coth(\xi r/2)-\tanh(r/2)\), so strict increase of the product of the two hyperbolic tangents from zero to one gives the unique maximum.
Testing \(r=1\) gives the lower bound on \(\gamma\).
For the upper bound use \(\sinh(\xi r/2)\le\xi\sinh(r/2)\).
The series calculation and supporting line in [C2233](Yin_C_A2233_v1.md#extreme-terms-and-a-radial-parameter) give the first inequality of (1) on the open disk with \(u=z,v=1\).
In particular \(\tau(B^n)\) is unchanged by varying the positive deformation parameter in \(B\).

Let \(q=e^{-\xi r}\).
Sample independent \(J,\sigma\) with laws
\[
   \Pr(J=j)=(1-q)^2 j q^{j-1}\quad(j\ge1),\qquad
   \Pr(\sigma=0,1,-1)=\frac{(2,e^r,e^{-r})}{2+e^r+e^{-r}}
\]
where the second display lists the three probabilities in order.
The series for \(Y_r^{-1}\) gives
\[
                      D=\mathbb E[(-1)^\sigma h^{-J}g^\sigma] .
\]
For \(n\) independent samples write \(S_n=\sum J_i,\ K_n=\sum\sigma_i\).
Every return to the identity requires
\[
                  S_n=m b,\qquad K_n=l b,\qquad b\ge1
\]
for an integer \(b\), by the height and coprimality.
In particular \(n\ge lb\).
The trace is the signed probability of returns.
Thus
\[
            |\tau(D^n)|\le \sum_{b\ge1}
                     \Pr(S_n=m b)\Pr(K_n=l b).
\]

### Summing at the boundary

The probability generating function of \(J\) is \(x(1-q)^2/(1-qx)^2\).
Summing the positive powers of this function gives
\[
           \frac{x(1-q)^2}{(1-x)(1-q^2x)}.
\]
Thus with \(T=\tanh(r/2),\ U=\tanh(\xi r/2)\),
\[
             \sum_{n\ge1}\Pr(S_n=m b)=U(1-q^{2mb})\le C\xi
\]
since \(U=\xi/T\), and \(\xi=TU\le \xi r/2\) gives \(r\ge2\).

Now \(K_n+n\) is binomial with \(2n\) trials and probability \(p=e^r/(1+e^r)\).
We have
\[
          1-T\asymp 1-\xi,\qquad 1-U\asymp 1-\xi .
\]
Indeed \(1-T\le1-U\le1-\xi\le2(1-U)\).
For \(\xi\le1/2\), \(r\le4\) by \(\tanh(2)\tanh(2\xi)\ge2\xi\tanh(2)\tanh(1)>\xi\).
Otherwise \(1-\xi\le4e^{-\xi r}\) implies
\[
      e^{-r}\ge((1-\xi)/4)^{1/\xi}\ge(1-\xi)/(16e),
\]
using \((1-\xi)\log(1-\xi)\ge-\xi\).
Consequently \(p(1-p)\asymp 1-\xi\).
By Fourier inversion, bounding the integrand in modulus by
\((1-4p(1-p)\sin^2(t/2))^n\) and integrating the Gaussian upper bound on \([-\pi,\pi]\),
\[
                   \sup_j\Pr(K_n=j)\le C/\sqrt{n(1-\xi)} .
\]
Combining the two estimates,
\[
       \sum_{n\ge1}\frac{|\tau(D^n)|}n
       \le \frac{C\xi}{\sqrt{1-\xi}}\sum_{b\ge1}(lb)^{-3/2}
       \le \frac{C'}{m\sqrt{l(1-\xi)}}.
\]
Here \(l(1-\xi)=l(m-l)/m\ge1/2\).
The vanishing for \(n<l\) supplies the indicated factor for smaller \(|z|\).
Absolute uniform convergence and upper semicontinuity of the full logarithm as the infimum of continuous positive regularizations give (1) at the boundary.

### Sharp estimates on the circle

For \(g=t^m,\ h=t\) in the infinite cyclic group and \(z=-\theta\gamma\) with \(0<\theta<1\),
\[
           Y+zX=|1-t|^2
                 \big(1-\theta\gamma |1+t+\cdots+t^{m-1}|^2\big).
\]
Since \(\gamma\le 1/m^2\), the second factor is positive.
The first has zero logarithm in circle mean.
Using \(\log(1-s)\le-s\) and orthogonality gives
\[
                  \ell(Y+zX)\le-\theta\gamma m\le-\theta/(6m).
\]

In fact the absolute sum in (1) at the boundary has the asserted order for **every** coprime \(m,l\) on taking \(g=t^m,h=t^l\).
To see this first ignore signs.
A return occurs precisely at the two sum conditions already given.
Moreover its sign is \((-1)^{lb}\).
For odd \(l\) there could be cancellations between different \(b\) for the same \(n\).
Put \(V=l(1-\xi)\), \(n_*=l/T=mU\), and use just the integers
\[
                        \max(l,n_*-\sqrt V-1)\le n\le n_* .
\]
They number at least \(c\sqrt V\), since \(n_*-l\ge c_1 V\) and the range includes \(\lfloor n_*\rfloor\).
All satisfy \(n<2l\), hence only \(b=1\) contributes and the signs agree.

For these integers
\[
 \Pr(K_n=l)\ \ge\ c/\sqrt V,\qquad
 \Pr(S_n=m)=\frac{2n}{m+n}
       \Pr\big(\operatorname{Bin}(m+n,1-q)=2n\big)
           \ \ge\ c\xi/\sqrt V.
\]
The identity counts failures before the \(2n\)-th success, since \(J-1\) counts failures before two successes.
For the first binomial the deviation from the mean is \(|l-nT|=O(\sqrt V)\), and for the second it is \((1+q)|mU-n|=O(\sqrt V)\).
Their variances are comparable to \(V\) by the bounds on \(T,U\), \(1-q\asymp \xi\) and \(q\asymp1-\xi\).
Here one can use the following elementary estimate.
For \(M\) trials of probability \(s\in(0,1)\) and an integer \(0\le i\le M\) within \(C\sqrt V\) of the mean, with \(Ms(1-s)\asymp V\ge1/2\), the point mass is at least \(c/\sqrt V\).
Indeed Stirling's bounds, writing \(a=i/M\), give a lower bound
\[
 \frac{c_0}{\sqrt{1+Ma(1-a)}}\,
    \exp\!\left(-M\left[a\log(a/s)+(1-a)\log((1-a)/(1-s))\right]\right)
\]
including the endpoints by limits.
Use \(\log x\le x-1\) to bound the expression in brackets by \((a-s)^2/(s(1-s))\), and \(Ma(1-a)\le Ms(1-s)+|i-Ms|\).
Summing over the chosen integers gives the lower bound \(c/(m\sqrt V)\) as claimed.

### The equality criterion

Since \(D\) is a contraction, equality of the series radius with \(\gamma\) means
\(\limsup|\tau(D^n)|^{1/n}=1\).
It forces \(\|D\|=1\).
For unit vectors \(v_i\) with \(\|D v_i\|\to1\), the images under any two fixed signed summands of the average approach one another in norm.
Indeed the mean squared distance to \(D v_i\) is \(1-\|D v_i\|^2\), and each fixed summand has positive weight.
Compare \(h^{-1},h^{-2},-h^{-1}g\) to get
\[
                   \|hv_i-v_i\|+\|gv_i+v_i\|\longrightarrow0 .
\]
Applying the triangle inequality along each fixed identity word proves the sign character condition.

If every element of \(S\) occurs in a positive-length return word in \(S\), each has inverse in the semigroup by cyclically permuting that word, using also a return for the identity.
As \(S\) generates the group, this gives the second condition.
Otherwise omitting one element of fixed positive probability costs an exponential factor in every return, excluding equality of radii.

With the first two conditions, let \(\mu\) be the unsigned law of \(h^{-J}g^\sigma\).
All returns have positive sign, so \(\tau(D^n)=\mu^{*n}(1_G)\).
Each additive real character of \(G\) is a multiple of the height, since even one return gives the relation with counts \(lb,-mb\) for \(g,h\).
The law is centred on the height because \(\mathbb E\sigma=T\), \(\mathbb E J=1/U\) and \(TU=\xi\).
It has an exponential moment in word length by the geometric decay of the law of \(J\).
Hence [Dougall and Sharp, Corollary 1.2](../audits/literature/DS24/Yin_U001.md#ds24-u001) gives exactly the third condition.

For completeness one can see this last equivalence directly here.
If the return rate is one, the nearly invariant vectors above give a left invariant mean by taking any weak star limit point of the probabilities \(|v_i|^2\) in the regular representation.
Indeed both translations change those probabilities by \(o(1)\) in total variation by Cauchy–Schwarz.
Conversely take a right invariant mean, available by inversion in an amenable group.
If the rate is below one, choose \(c>1\) so
\[
              f(x)=\sum_{n\ge0} c^n\mu^{*n}(x^{-1})
\]
is finite at the identity.
It is positive and finite everywhere by semigroup generation and appending a fixed path from \(x^{-1}\) to the identity.
Then
\[
               \sum_s\mu(s)f(xs)/f(x)\le 1/c .
\]
For each fixed \(y\in G\), a path to \(y\) bounds \(f(xy)/f(x)\) above uniformly in \(x\), and a path to \(y^{-1}\) bounds it below.
Thus the mean of \(\log(f(xy)/f(x))\) exists and defines an additive real character \(\chi(y)\) by right invariance.
Taking means of finite subsums and using convexity gives
\(\sum_s\mu(s)e^{\chi(s)}\le1/c\).
Centring and \(e^t\ge1+t\) give the contradiction.

### Two different sources of returns

In the first family use the exponent of \(h\) as height.
The normal form \(b^i h^j\) gives torsion-freeness.
The nonzero powers of \(g\) have nonzero \(b\)-coordinate since \(m\) is even.
Parity of the \(b\)-coordinate gives the sign character.
Both generators preserve the boxes \(\{|i|,|j|\le n\}\) up to vanishing relative boundary under left translation, giving an invariant mean as a limit point of box averages.
The semigroup contains \(h^{-1}\) and \(h^{-(m-1)}g\), the latter with square \(h^2\).
It therefore contains \(h\) and also \(g,g^{-1}\).
This proves the first assertion by the criterion.

For the second family \(k^2=h^3=(6,1)\) is central.
The first coordinate gives the height, and \(g,h\) generate since \(k=g h^{-d}\).
A word of height zero has exponents of \(k,h\) divisible by two and three respectively.
Its projection to the free product therefore vanishes in the abelianization.
Any nonidentity torsion element in the free product is conjugate into a factor, by cyclic reduction, and has nonzero image in the abelianization.
This proves torsion-freeness of \(G\).
Also \(G\) projects onto the nonabelian free product, where \(g\) projects to \(\alpha\beta\) of infinite order and \(h\) to a torsion element.

Every return has even \(K_n\), hence positive sign.
For even \(n\), use only \(\sigma_i=1,\ j_i=d+3s_i\) where \(1-a\le s_i\le a\) are integers with \(\sum_i s_i=n/2\).
In the product of \(h^{-j_i}g\) each factor is \(h^{-3s_i}\) times the same conjugate \(h^{-d}k h^d\).
Thus the product is the identity.
There are at least
\[
                        \frac{(2a)^n}{(2a-1)n+1}
\]
such lists by reflecting each entry of the second half about \(1/2\) and applying Cauchy–Schwarz to the multiplicities of half-list sums.
Each \(j_i\ge d/2\).
The exponential weights cancel by height, so in \(\tau(B^n)\) the selected words contribute at least \((da)^n/((2a-1)n+1)\), with no negative terms to cancel them.
This proves the radius bound by taking \(n\)-th roots.

### Estimating the actual logarithm

For each of the constructions in the general assertion, all fixed matrix word lists have the [input estimates of C1751](Yin_C_A1751_v1.md#input-estimates).
Indeed fixed finite groups use fixed permutation matrices with normalized trace.
The singular counts themselves are lower semicontinuous semialgebraic functions there by continuity of singular values and the ordered roots of the characteristic polynomial of the Gram matrix.
The scalar free product step uses [C1751](Yin_C_A1751_v1.md#transfer) since the group traces are free by reduced words.
The central step uses [C1752](Yin_C_A1752_v1.md#statement).
At each finite stage one can keep just the nonempty parts of the finite partitions, with the supplied effective data on them.
This argument needs no uniform algorithm deciding which parts occur.

Apply the estimates to the list for \(P=Y+zX\) and restrict to the markings under consideration.
The trace restricted to the subgroup generated by the pair is its group trace.
On every remaining part the rank is one throughout the closed unit disk, by the top coefficient bound of [C2233](Yin_C_A2233_v1.md#extreme-terms-and-a-radial-parameter) for \(z\ne0\) and the circle law at zero.
By [C1750 on compact sets of constant rank](Yin_C_A1750_v1.md#statement), and finiteness of the partition, the singular mass of \(P\) up to \(t\le1\) is bounded by \(C t^\delta\) uniformly there.

Replace \(h\) by \((h,u)\) for an independent infinite cyclic generator \(u\), keeping \(g\) unchanged, to obtain \(P'\).
Every nonzero vector of signed counts in a relation of the original letters has \(\ell^1\)-norm at least \(m+l\).
The Gram moments hence agree through \(\lfloor m/2\rfloor\), and the height of \(u\) gives \(\ell(P')\ge0\) by [C513 (2)](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) using the unitary top coefficient.
Rescale both by \(1/8\) so their norms are at most one.
Use [C1755 (2)](Yin_C_A1755_v1.md#statement) with the power bound for the original pencil and both kernels zero.
The rescaling constants cancel and this gives (2).

The second family uses just the two central markings \(m,2\) with the fixed free product letters \(\alpha\beta,\beta\).
For the first, embed the group into \(\mathbb Z\times(C_2*C_2)\) with factor generators \(s,t\) by
\[
                        b\longmapsto(0,st),\qquad h\longmapsto(1,t).
\]
The relation holds and the normal form gives injectivity since \(st\) has infinite order.
Here \(g\) maps to \((m,st)\) by evenness of \(m\), giving fixed words with two central markings again.

The uniform power estimate in this last step is specific to the indicated families.
The return criterion alone leaves open a uniform bound for general pairs as \(l/m\) tends to zero and \(|z|\) lies between \(\gamma\) and one.

## Current assessment

[Selected decision](#decision-reviewed-critical-returns)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:05 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Critical series, sharp estimates, criterion and uniform logarithms in the specified families. |
| argument | [Argument](#argument) | Return probabilities, character test, examples and moment comparison. |
| dependency | [C2233](Yin_C_A2233_v1.md#decision-reviewed-unequal-heights) | Deformation, supporting line on the open disk and leading coefficient. |
| dependency | [DS24 U001](../audits/literature/DS24/Yin_U001.md#ds24-u001) | Centred walk criterion, also proved here at the use. |
| dependency | [C1751](Yin_C_A1751_v1.md#decision-reviewed-free-products) | Scalar free products of the families in (2). |
| dependency | [C1752](Yin_C_A1752_v1.md#decision-reviewed-central-transfer) | Adjoining independent central markings. |
| dependency | [C1750](Yin_C_A1750_v1.md#decision-reviewed-lower-counts) | Power bounds on compact sets of constant rank. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithm at a unitary top coefficient in an independent coordinate. |
| dependency | [C1755](Yin_C_A1755_v1.md#decision-reviewed-sharp-moments) | Equal kernel comparison from matching Gram moments. |

### Decision reviewed-critical-returns

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:09 |
| status | proved |
| reason | R2206 confirms summability at the boundary, sharp orders, both directions of the return criterion and the comparison on the larger disk. The last comparison depends on uniform power estimates for the stated families. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Critical series, sharp estimates, criterion and uniform logarithms in the specified families. |
| argument | [Argument](#argument) | Return probabilities, character test, examples and moment comparison. |
| dependency | [C2233](Yin_C_A2233_v1.md#decision-reviewed-unequal-heights) | Deformation, supporting line on the open disk and leading coefficient. |
| dependency | [DS24 U001](../audits/literature/DS24/Yin_U001.md#ds24-u001) | Centred walk criterion, also proved here at the use. |
| dependency | [C1751](Yin_C_A1751_v1.md#decision-reviewed-free-products) | Scalar free products of the families in (2). |
| dependency | [C1752](Yin_C_A1752_v1.md#decision-reviewed-central-transfer) | Adjoining independent central markings. |
| dependency | [C1750](Yin_C_A1750_v1.md#decision-reviewed-lower-counts) | Power bounds on compact sets of constant rank. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithm at a unitary top coefficient in an independent coordinate. |
| dependency | [C1755](Yin_C_A1755_v1.md#decision-reviewed-sharp-moments) | Equal kernel comparison from matching Gram moments. |
| review | [R2206](../audits/reviews/Yin_R_A2206_v1.md#finding) | Independent inspection of (1)–(2), the equality criterion, the direct centred walk proof and the family hypotheses. |
