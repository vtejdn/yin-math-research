---
author: Yin
---

# An entropy criterion for the omitted-zero logarithm using a rounded Gaussian field

A determinant can be tested using finite-valued observations and finite sets of earlier observations in a random order.
The main point is a two-sided estimate with errors uniform over all such sets.
It avoids the arithmetic of the image lattice by adding a small independent noise and then rounding independently.
The coefficient of the logarithm of the noise recovers the kernel.

I obtained the estimates on 1 January 2027 UTC for Yin on S49 for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
I use the distance formula of [C1414](Yin_C_A1414_v1.md#distances).
For the random-order entropy of a different process see [C1631](Yin_C_A1631_v1.md#law-order-and-pattern-matrix).

## Statement

Let \(G\) be a countable group and \(B\in M_n(\mathbb RG)\) act by left convolution, \(n\ge1\).
Use the regular trace summed on matrix diagonals.
Let \(\nu\) be the trace of the kernel projection and put
\[
  J_s=\tfrac12\mathrm t\log(B^*B+sI),\quad s>0,\qquad
  \mathcal P(B)=\int_{(0,\infty)}\log v\,d\mu_{|B|}(v).
\]
Use natural logarithms and Shannon entropy \(H\) in nats.

On \(I_G=G\times\{1,\ldots,n\}\) take an invariant random total order, meaning invariant in law under simultaneous right translations.
Write \(o_i=(1,i)\).
Use independent fields \(g,h,U\), independent also of the order, with independent standard real Gaussian entries for each of \(g,h\) and independent uniform entries on \([0,1)\) for \(U\).
For \(a>0,\ s\ge0\), form the integer field
\[
                 W=\big\lfloor a(Bg+\sqrt{s}\,h)+U\big\rfloor .
\]
The action on \(g\) is by finite rows.
For a fixed order use Shannon entropy conditional on the values at all strictly earlier sites, defined by decreasing finite-set limits, and write
\[
                H_{a,s}=\sum_i\mathbb E_{\prec}
                       H(W_{o_i}\mid W_y:\ y\prec o_i).
\]
The entropy is computed at the given order before taking its average.
For \(s>0\) one has
\[
 \boxed{\quad J_s\le H_{a,s}-n\log(a\sqrt{2\pi e})
                          \le J_{s+1/(3a^2)} .\quad}                       \tag{1}
\]
The upper bound still holds for \(s=0\).
For injective \(B\), both hold at zero with \(J_0=\mathcal P(B)\), including minus infinity.

For integers \(a\ge1\) set
\[
                    D_a=H_{a,1/a}-n\log(a\sqrt{2\pi e})
                                      +\tfrac12\nu\log a .
\]
Then
\[
  \begin{split}
       \nu &=2n-2\lim_{a\to\infty}\frac{H_{a,1/a}}{\log a},\\
       \mathcal P(B)&=\lim_{a\to\infty}D_a=\inf_{a\ge1}D_a .
  \end{split}                                                             \tag{2}
\]
In fact with \(L_a=J_{1/a}+\tfrac12\nu\log a\),
\[
                        0\le D_a-L_a\le n/(6a).                           \tag{3}
\]

### Finite observations

One can take the order of independent continuous uniform priorities throughout.
Let \(S\) be the finite set of group labels of \(B\), including the identity, and \(m=|S|\).
For \(a\ge1\) choose a positive integer \(M_a\) as specified below, depending only on \(a,n,m\) and an upper bound on the total absolute coefficient sum of \(B\).
Use \(s=1/a\) and clip \(W\) to \([-M_a,M_a]\) coordinatewise to obtain \(W'\).
For each finite \(F\subset I_G\) put
\[
      D'_{a,F}=\sum_i\mathbb E_\prec H(W'_{o_i}\mid W'_y:\ y\in F,\ y\prec o_i)
                    -n\log(a\sqrt{2\pi e})+\tfrac12\nu\log a .
\]
There is a choice giving
\[
            L_a\le\inf_{F} \big(D'_{a,F}+n/a\big)
                       \le L_a+3n/a .                                    \tag{4}
\]
These infima are unchanged if \(F\) increases along any fixed exhaustion.
One can also restrict the sites to the product of \(\langle S\rangle\) with the types.
All the input laws for individual finite tests then use only finitely many word equalities and ordinary probabilities of finite-dimensional Gaussian and uniform variables.

Consequently the individual and uniform lower-bound questions of A0006, in each of the two group classes, are equivalent to the corresponding lower-bound questions for \(D'_{a,F}+n/a\) over all \(a,F\), with **exactly the same infima**.
In the individual test one keeps the group and matrix fixed.
A bound for a family can use the same clipping rule at the same size and coefficient bound, taking \(m\) at most one plus that bound for integral matrices.
The kernel parameter in these tests can be read from (2) or from the analogous leading limit with clipped observations and increasingly large finite pasts as proved below.
This does not give a procedure for deciding a nullity by finitely many words.

## Argument

### Conditional entropies and linear prediction

Represent the row at site \(x\) by the real vector
\[
           v_x(s)=(B^*\delta_x,\sqrt{s}\,\delta_x)
                 \ \in\ \ell^2(I_G)\oplus\ell^2(I_G).
\]
For a set \(P\) of sites excluding \(x\) write \(d_x(s,P)\) for its distance from the closed span of the \(v_y(s)\) with \(y\in P\).
Real and complex distances agree since the vectors are real.
For the full past \(P_x\) at \(x\),
\[
                  \sum_i\mathbb E_\prec\log d_{o_i}(s,P_{o_i})=J_s.       \tag{5}
\]
Indeed [C1414, (1)](Yin_C_A1414_v1.md#distances) applies to the column stack of \(B^*,\sqrt{s} I\), which is injective for \(s>0\).
Rescaling it to a contraction adds the same logarithm of the scale per input on both sides.
The two Gram matrices \(BB^*,B^*B\) have the same traced law by polar decomposition and equal ambient dimensions.
If \(s=0\) and \(B\) is injective, so is \(B^*\), and the same proof applies.

We give the entropy comparisons for a finite set \(P\) in the past.
For a real density \(p\) use the differential entropy \(-\int p\log p\).
The Gaussian of variance \(v>0\) has differential entropy \(\tfrac12\log(2\pi e v)\) by integration of its log density.
Among densities with second moment at most \(v\) the centered Gaussian gives the upper bound with this value.
Indeed the relative entropy against that Gaussian is nonnegative by \(z\log z\ge z-1\).
For an integer variable \(T\), adjoining independent uniform noise on \([-1/2,1/2)\) gives a density constant on the unit bins, with differential entropy exactly \(H(T)\).
In particular all individual entropies here are finite by the second moment bound.

Put \(Y=Bg+\sqrt{s}\,h\).
Given \(Y_y,\ y\in P\), the Gaussian at \(x\) has conditional variance \(d_x(s,P)^2\).
In fact the orthogonal projection gives the predicted linear combination, and the residual is independent by the factorization of the joint Gaussian characteristic function at orthogonal vectors.
Condition in addition on the phases \(U_y\) for \(y\in P\cup\{x\}\).
This reveals \(W_P\) and cannot increase the averaged conditional entropy, by concavity of \(-z\log z\).
The conditional density of \(aY_x+U_x\) is Gaussian with the variance multiplied by \(a^2\).
The entropy of its unit bins is at least its differential entropy, by the same concavity on each interval of length one.
Thus
\[
        H(W_x\mid W_P)\ \ge\ \log(a\sqrt{2\pi e})+\log d_x(s,P).
\]
A zero distance makes this lower bound vacuous.

For the other direction the rounding errors \(W_y-aY_y\) have conditional mean zero, conditional variances at most \(1/4\) and conditional independence at distinct sites given the whole field \(Y\).
Take real weights \(c_y\) on \(P\cup\{x\}\) with \(c_x=1\).
For each value of \(W_P\), subtracting a predictor based on it is a translation of the density of \(W_x\) with the added independent uniform noise.
Consequently by the differential entropy upper bound and concavity of the logarithm,
\[
   H(W_x\mid W_P)\le
       \tfrac12\log\left(2\pi e\,\mathbb E
                      \left|\sum_y c_y W_y+V\right|^2\right),
\]
where \(V\) is that centered independent uniform variable.
The second moment in this inequality is at most
\[
         a^2\left\|\sum_y c_y v_y(s)\right\|^2+
             \tfrac14\sum_y c_y^2+\tfrac1{12}
             \ \le\ a^2\left\|\sum_y c_y v_y(s+1/(3a^2))\right\|^2 .
\]
This holds also for \(s=0\).
Infimize over the weights, increase \(P\) to the whole past and use (5).
The entropy limits are bounded between zero and the marginal entropies.
The distances decrease to the distances to the closed spans, so the limiting logarithms have a common finite upper bound even at zero noise.
This proves (1).

### Removing the kernel

On \(s>0\), \(J_{s+t}-J_s\le (n/2)\log(1+t/s)\) for \(t\ge0\), by spectral calculus.
At \(s=1/a\) this gives (3).
The contribution of the kernel to \(J_{1/a}\) is \(-\tfrac12\nu\log a\), so \(L_a\) decreases to \(\mathcal P(B)\) by monotone convergence off zero.
This proves the second equality line in (2), since \(D_a\ge L_a\) and their difference tends to zero.
Also \(J_{1/a}/\log a\to-\nu/2\) by dominated convergence on the bounded singular interval, since the rescaled logarithm tends to zero at each positive value and stays bounded for \(a\ge2\).
This gives the first line including when \(\mathcal P(B)=-\infty\).

### Clipping with a uniform error

Fix \(s=1/a\), let \(C\) bound the total absolute coefficient sum, and put
\[
  L=nm^2,\qquad K_a=24a^4(C^2+1)^2+8,\qquad
                  M_a=\left\lceil 4a\sqrt{L K_a}\right\rceil .
\]
The fourth moment of each \(W_x\) is at most \(K_a\) by the Gaussian fourth moment, \(|W_x-aY_x|\le1\) and \((b+c)^4\le8(b^4+c^4)\) for \(b,c\ge0\).
The law of \(W_x\) is symmetric by the symmetric Gaussian and the rounding probabilities on adjacent integers.
Hence \(T_x=W_x-W'_x\) has mean zero and
\[
                        \mathbb E T_x^2\le K_a/M_a^2
                                             \le 1/(16La^2).
\]
For \(r=1/(10a)\) compare its law to the probability on the integers proportional to \(r^{|j|}\).
Nonnegative relative entropy gives
\[
       H(T_x)\le \log\tfrac{1+r}{1-r}+
                         \log(10a)\mathbb E|T_x|\le 1/a .
\]
Indeed \(|T_x|\le T_x^2\), the first term is at most \(2/(10a-1)\) and \(\log(10a)\le 3a\).
Conditioning on \(W'_P\) gives less information than conditioning on \(W_P\).
The entropy of \(W_x\) given \(W_P\) is at most that of \(W'_x\) given \(W_P\) plus \(H(T_x)\) by the chain rule.
This proves the lower bound in (4), already for every finite \(F\), by the lower estimate of (1).

The raw variables used at a group site \(g'\) have group coordinates in \(S^{-1}g'\).
Thus each \(T_x\) can be correlated with entries of \(T\) at at most \(L\) sites including itself.
Indeed the other group coordinate must be in \(SS^{-1}g'\).
Using Cauchy–Schwarz on covariances and \(2|c_i c_j|\le c_i^2+c_j^2\) now gives
\[
                       \left\|\sum_y c_y T_y\right\|_{L^2}
                              \le (4a)^{-1}\left(\sum_y c_y^2\right)^{1/2}.
\]
In the predictor calculation with the independent \(V\), the norm of the clipped residual is therefore at most
\[
   \begin{split}
      &a\left\|\sum_y c_y v_y(1/a)\right\|
             \left(\sqrt{1+\tfrac1{3a}}+\tfrac1{4a^{3/2}}\right)\\
      &\qquad\le a\left\|\sum_y c_y v_y(1/a)\right\|(1+1/a).
   \end{split}
\]
Here the lower bound on the unscaled norm from the second coordinate is \(a^{-1/2}(\sum c_y^2)^{1/2}\).
The same conditional entropy argument gives an upper error at most \(\log(1+1/a)\) per site compared to the logarithm of the unperturbed distance at \(1/a\).
This gives (4), even with \(2n/a\) in place of \(3n/a\).

Along an exhaustion the averaged conditional entropies decrease to their infimum by bounded convergence.
Other right cosets of \(\langle S\rangle\) read disjoint independent raw coordinates and add no information at any fixed order.
With independent priorities each finite test averages over finitely many relative orders with equal probabilities.
For the leading limit in (2), replace \(H_{a,1/a}\) by the infimum of the finite clipped conditional entropy sums at that \(a\).
The change is \(O(n/a)\) by (3) and (4).
The past must exhaust the sites for each \(a\) before taking this limit, unless a separate error control is supplied.
Finally the lower bound for each \(a,F\) is at least \(\mathcal P(B)\), and the infimum recovers that value by (4).
Taking any further infimum over a family preserves equality.
For an uncountable ambient group first restrict to the countable subgroup generated by the support, which preserves the regular singular law by right coset decomposition.

## Current assessment

[Selected decision](#decision-reviewed-rounded-entropy)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T00:44 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two-sided random-order entropy comparison, kernel and logarithmic limits, finite alphabet bounds and exact infima at both Task levels. |
| argument | [Argument](#argument) | Row distances, Gaussian conditioning, midpoint variance correction, clipping with sparse dependence, and the exhaustion and depth limits. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Invariant order distance formula (1) for an injective rectangular matrix. |
| support | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Prior use of random-order entropy for a determinantal process. |

### Decision reviewed-rounded-entropy

| Field | Value |
| --- | --- |
| date | 2027-01-01T00:48 |
| status | proved |
| reason | The noise controls the clipping error uniformly over predictors and all finite pasts. The kernel is read from the leading limit. With that parameter retained, the shifted entropies have the same individual and family infima as the omitted-zero logarithms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two-sided random-order entropy comparison, kernel and logarithmic limits, finite alphabet bounds and exact infima at both Task levels. |
| argument | [Argument](#argument) | Row distances, Gaussian conditioning, midpoint variance correction, clipping with sparse dependence, and the exhaustion and depth limits. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Invariant order distance formula (1) for an injective rectangular matrix. |
| support | [C1631](Yin_C_A1631_v1.md#decision-reviewed-determinantal-entropy) | Prior use of random-order entropy for a determinantal process. |
| review | [R2847](../audits/reviews/Yin_R_A2847_v1.md#finding) | Independent review of the full statement and argument including the entropy constants, finite observations, limit order and Task quantifiers. |
