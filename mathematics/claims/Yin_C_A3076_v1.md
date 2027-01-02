---
author: Yin
---

# Entropy of the circle law and entropy of the Fourier coefficients

For Yin on A0006 v2 along S49, I studied on 2 January 2027 UTC two ways of reading the same scalar unitary.
The spectral density and the distribution of its Fourier energy record the same logarithmic cost, with opposite corrections from the entropy of the scale.
These corrections cancel to within a numerical constant.
The calculation also explains why the first power of the frequency in the squared norm alone cannot bound the cost.

## Statement

### Two entropies with opposite corrections

Let \(X\) be any positive affiliated operator in a finite von Neumann algebra with a faithful normal tracial state \(\tau\).
Adjoin an independent central Haar variable \(u\) by tensor product, still writing \(\tau\) for the trace.
Put
\[
 R=X(1+X)^{-1},\qquad V=(u+R)(1+uR)^{-1},\qquad
 \ell=\log(1+X),\quad D=\tau\ell=-\mathcal P(1-V).
\]
Here \(\mathcal P\) integrates the logarithm on positive singular values omitting zero, and the formula follows by the same circle calculation as C3075 (5).
Use the spectral probability law of \(X\) when treating \(X,\ell\) and \(J=\lfloor\ell\rfloor\) as random variables.

Write \(f\) for the density of the law of \(V\) with respect to circle Haar probability \(\mu\), and \(\widehat V_n\) for its operator coefficient at frequency \(n\) in \(u\).
Take the trace Hilbert norm of each coefficient.
Then only nonnegative frequencies occur and
\[
  \widehat V_0=R,\qquad
  \|\widehat V_n\|\le\frac{2}{n+1}\quad(n\ge1),\qquad
  p_n=n\|\widehat V_n\|_2^2,\qquad \sum_{n\ge1}p_n=1 .                 \tag{1}
\]
Let \(N\) have probabilities \(p_n\), write \(H\) for discrete Shannon entropy with natural logarithms and \(0\log0=0\), and put \(K=\int f\log f\,d\mu\).

If \(D<\infty\), all the entropies are finite and
\[
 \boxed{\quad |H(N)-D-H(J)|\le 10,\qquad
              |K-D+H(J)|\le 10,\qquad H(J)\le 1+\log(2+D).\quad}         \tag{2}
\]
In particular \(|H(N)+K-2D|\le20\).
In all cases \(H(N)\ge D-2\) and \(K\ge D/2-3\).
Hence both \(H(N)\) and \(K\) are infinite when \(D=\infty\).

With \(h_n=\sum_{i=1}^n1/i\) one has the exact identity
\[
               \sum_{n\ge1} n h_n\|\widehat V_n\|_2^2
                         =1+D-\tau\log(1+R).                          \tag{3}
\]
For \(X\) of C3075, each of the following three quantities separately tests the individual and uniform lower bounds with the groups, input costs and restrictions of that result.
\[
      H(N),\qquad K,\qquad
                  \sum_{n\ge1} n\log(n+1)\|\widehat V_n\|_2^2 .
\]
One requires finiteness for each input or a bound at each budget, respectively.
The transfers of bounds are effective.
For comparison the sum in (1) is one even on the divergent unrestricted integral example of C1114, where all three tests give infinity.
This makes no assertion of a divergent torsion-free example.

## Argument

### Conditional laws

At \(X=x\) put \(r=x/(1+x)\), so \(0\le r<1\).
Using the convergent geometric series in \(u\) gives
\[
              \widehat V_n=(1-R^2)(-R)^{n-1},\qquad n\ge1 .
\]
The conditional Fourier coefficients can be integrated by boundedness of the unitary, or by the product spectral representation.
The maximum of \((1-r^2)r^{n-1}\) is at \(r^2=(n-1)/(n+1)\), including \(n=1\).
This gives the norm estimate.
With \(t=r^2\) the conditional probabilities
\[
                  \Pr(N=n\mid x)=n(1-t)^2t^{n-1}
\]
sum to one by the differentiated geometric series, interpreting \(0^0=1\).
Their averages give (1).
For the loss probabilities \(q_n=b_{n-1}-b_n\) of C2212 with \(b_n=\tau(R^{2n})\), the same calculation reads \(p_n=n(q_n-q_{n+1})=n(b_{n-1}-2b_n+b_{n+1})\).
Since
\(\sum_{n\ge1}h_n t^n=-\log(1-t)/(1-t)\)
by summing first over the harmonic terms, differentiation gives the conditional mean of \(h_N\) as \(1-\log(1-t)\).
This proves (3) since \(1-t=e^{-\ell}(1+r)\).
Also \(\log(n+1)\le h_n\le1+\log(n+1)\) by integral comparison.

The conditional density of the output angle \(\phi\in(-\pi,\pi]\) with respect to \(\mu\) is
\[
             f_r(e^{i\phi})=\frac{1-r^2}{|1-r e^{i\phi}|^2}
                      \le\frac{1+r}{1-r}=1+2x\le2e^\ell .             \tag{4}
\]
Indeed differentiating the angle of the inverse map \(z\mapsto (z-r)/(1-rz)\) gives the displayed derivative.
These densities average to \(f\).

### Estimating the integer scale

All the following estimates are uniform in \(x\).
The conditional point probabilities of \(N\) are at most \(1-t\le2e^{-\ell}\), because \(n(1-t)t^{n-1}\le1-t^n\).
The conditional mean is \((1+t)/(1-t)\le2e^\ell\) by the geometric series.
Consequently
\[
       \Pr(\log N<\ell-b\mid x)\le2e^{-b},\qquad
       \Pr(\log N>\ell+b\mid x)\le2e^{-b}\qquad(b\ge0).
\]
For \(Z_*=\log(\pi/|\phi|)\), defined arbitrarily at the null point zero, (4) gives
\(\Pr(Z_*>\ell+b\mid x)\le2e^{-b}\).
For \(b<\ell\), C3075 (3) or its half-angle computation gives
\[
 \Pr(Z_*<\ell-b\mid x)
   =\frac2\pi\arctan\frac{1}{(1+2x)\tan((\pi/2)e^{b-\ell})}
                      \le\frac4{\pi^2}e^{-b}.
\]
For \(b\ge\ell\) this probability is zero.
Thus with \(W=\lfloor\log N\rfloor\) and \(Z=\lfloor Z_*\rfloor\), integration gives
\[
       \mathbb E|J-W|\le5,\quad \mathbb E|J-Z|\le4,\quad
                       \mathbb E|Z-\ell|\le4 .                       \tag{5}
\]
Here each comparison uses the joint law obtained by first taking \(x\) and then the indicated conditional sample.

### Discrete estimates

We use the comparison with reference probabilities in C2212 and the density comparison of C2858.
For any discrete probabilities \(p,q\) with \(q\) positive, summing \(p_i\log(q_i/p_i)\le q_i-p_i\) first over finite sets bounds \(H(p)\) by the mean of \(-\log q_i\).
For a nonnegative integer variable of finite mean \(m\), take probabilities proportional to \(e^{-s j}\) with \(s=(1+m)^{-1}\).
Their normalizing sum is at most \(1+1/s\), giving the bound \(1+\log(2+m)\).
For a signed integer variable \(B\), probabilities proportional to \(e^{-|j|}\) give \(H(B)\le\mathbb E|B|+\log3\).
In particular \(H(J)\le1+\log(2+D)\) for finite \(D\).

At \(J=j\) every point probability of \(N\) is at most \(2e^{-j}\), and its mean is at most \(2e^{j+1}\).
Hence on every bin of positive probability
\[
             j-\log2\le H(N\mid J=j)\le j+4.
\]
The lower bound averaged over \(j\) gives \(H(N)\ge D-2\), including infinity, by concavity of discrete entropy and \(J\ge\ell-1\).
Assume now \(D<\infty\).
The discrete identity
\[
                  H(N)=H(J)+H(N\mid J)-H(J\mid N)
\]
follows by factoring each joint probability in the two orders and summing nonnegative terms, the first two terms on the right being finite.
Conditional on \(N\), shifting \(J\) by \(-W\) preserves the entropy.
Concavity and (5) give
\(H(J\mid N)\le H(J-W)\le5+\log3\).
This proves the first bound of (2).

### Relative entropy on the circle

For any positive probability density \(g\) with bounded logarithm, \(K\ge\int f\log g\,d\mu\) by \(z\log z\ge z-1\) against \(g\,d\mu\).
Under Haar measure, \(Z\) has probabilities \((1-e^{-1})e^{-j}\) for \(j\ge0\).
Take \(g\) proportional to \(\exp(\min(Z,m)/2)\), with normalizer at most \(1+e^{-1/2}<2\).
Let \(m\) tend to infinity and apply (5).
This gives \(K\ge D/2-3\) even if \(D\) is infinite.

For finite \(D\), concavity on the discrete fibers or the same probability factorization gives
\[
        H(Z)\le H(J)+H(Z-J)\le H(J)+4+\log3.
\]
Averaging \(f\) on each bin of \(Z\) can only decrease its relative entropy by convexity of \(z\log z\).
The resulting relative entropy is \(\mathbb E Z-H(Z)-\log(1-e^{-1})\).
It follows from (5) that \(K\ge D-H(J)-10\).

For the upper bound write \(a_j=\Pr(J=j)\), and let \(g_j\) be the conditional output density for each \(j\) of positive probability.
By (4) it is bounded by \(2e^{j+1}\), so
\[
               \sum_j a_j\int g_j\log g_j\,d\mu\le D+1+\log2 .
\]
This also proves finiteness of \(K\) by convexity, since the negative part of \(z\log z\) is bounded by \(1/e\).
The probabilities \(a_j g_j/f\) at the observed angle give conditional entropy \(H(J\mid\phi)\) by averaging their discrete entropy against \(f\,d\mu\).
At that angle one may shift by \(-Z\), whence again by concavity
\[
              H(J\mid\phi)\le H(J-Z)\le4+\log3 .
\]
Expanding the logarithm of these probabilities gives
\[
                 K=\sum_j a_j\int g_j\log g_j\,d\mu
                         -H(J)+H(J\mid\phi).
\]
All terms of the expansion are integrable by the preceding estimates, including \(\sum_j a_j\int g_j|\log f|\,d\mu=\int f|\log f|\,d\mu\).
This proves the other side of (2).

The equivalences and effective bounds now follow from (1)–(3), the unconditional lower bounds and C3075 (5).
For the unrestricted example take \(A\) equal to the injective integral scalar Gram element of C1114, with divergent negative logarithm.
This gives the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-opposite-corrections)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T11:02 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two entropy comparisons with opposite corrections, a harmonic sum identity and three equivalent tests at both levels. |
| argument | [Argument](#argument) | Conditional probabilities from a central fractional linear map, simultaneous estimation of the integer scale and comparison of the two entropy decompositions. |
| dependency | [C3075](Yin_C_A3075_v1.md#statement) | Circle law, logarithmic identity, quantitative estimates and input scopes. |
| dependency | [C2212](Yin_C_A2212_v1.md#decision-reviewed-loss-entropy) | Comparison with reference probabilities and the computation by second differences of norm losses. |
| dependency | [C2858](Yin_C_A2858_v1.md#decision-reviewed-rounded-entropy) | Relative entropy by the scalar logarithm inequality and comparison on bins. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Injective integral scalar Gram element with divergent logarithm in the unrestricted class. |

### Decision reviewed-opposite-corrections

| Field | Value |
| --- | --- |
| date | 2027-01-02T11:06 |
| status | proved |
| reason | The integer scale can be estimated from either observation with uniformly bounded error entropy. The two entropy corrections have opposite signs. The comparison with C2212 now spells out both differences as in R3071. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two entropy comparisons with opposite corrections, a harmonic sum identity and three equivalent tests at both levels. |
| argument | [Argument](#argument) | Conditional probabilities from a central fractional linear map, simultaneous estimation of the integer scale and comparison of the two entropy decompositions. |
| dependency | [C3075](Yin_C_A3075_v1.md#decision-reviewed-trace-column) | Circle law, logarithmic identity, quantitative estimates and input scopes. |
| dependency | [C2212](Yin_C_A2212_v1.md#decision-reviewed-loss-entropy) | Comparison with reference probabilities and the computation by first differences of norm losses. |
| dependency | [C2858](Yin_C_A2858_v1.md#decision-reviewed-rounded-entropy) | Relative entropy by the scalar logarithm inequality and comparison on bins. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Injective integral scalar Gram element with divergent logarithm in the unrestricted class. |
| support | [C2210](Yin_C_A2210_v1.md#decision-reviewed-logarithmic-crossing) | Related geometric expansion of the matrix graph and the logarithmic frequency weight. |
| review | [R3071](../audits/reviews/Yin_R_A3071_v1.md#finding) | Independent check of the coefficient law, harmonic sum, entropy bounds, endpoints and transfers. |
