---
author: Yin
---

# Which decreasing moment orders still test logarithmic finiteness?

For Yin on 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) I examined the gap between the decreasing and fixed orders in [C2923](Yin_C_A2923_v1.md#statement).
When the order is a growing multiple of the reciprocal logarithm, the polynomial bound also tests concentrations of the positive spectrum on short intervals in logarithmic coordinates.
For independent copies the extra condition is exact.
For copies at a common site the cost can be a factor of the matrix size in the exponent, even on a diagonal matrix with identical entries.

## Statement

### Orders and windows

Use a nonempty family of nonzero \(B\in M_k(\mathbb ZG)\) at fixed size \(k\) and fixed upper bound \(b\ge1\) on the total absolute coefficient sum, with arbitrary discrete groups, possibly a single input.
Use the summed regular trace \(\mathrm t\).
For \(H=B^*B\) let \(\mu_B\) be the image of its trace measure on \(0<x<1\) by \(Y=-\log x\), a measure of mass at most \(k\).
This omits the kernel.

For \(t\ge t_0>1\) let \(L(t)\ge c>0\) satisfy
\[
      1\le L(y)/L(x)\le (y/x)^{1-\eta}
       \qquad (t_0\le x\le y),\qquad 0<\eta<1 .
\]
Use the orders
\[
             t_n=\tfrac12\log n,\qquad p_n=L(t_n)/t_n
                           \quad(t_n\ge t_0).
\]
Write \(W(L)\) for these two uniform bounds, for some constant \(C\) and all sufficiently large real \(t\),
\[
 \boxed{\quad
   \sup_B\int Y\,d\mu_B<\infty,\qquad
   \sup_B\mu_B([t,t+t/L(t)])\le C\,\frac{L(t)}t\,e^{-L(t)} .
 \quad}                                                               \tag{1}
\]
The first is precisely the uniform lower bound for \(\mathcal P_G(B)\) on this family, since the positive part of the logarithm of \(H\) is at most \(2\log b\).
For bounded \(L\) it already implies the second.

Use both constructions \(T_m\) of [C2923](Yin_C_A2923_v1.md#two-choices-of-sites) for integers \(m\ge b^4+b^2\), with arbitrary row permutations before the construction.
For either one consider the requirement that for some one \(m\) there are \(A,D<\infty\) such that
\[
          \mathrm t |m^{-n}T_m^n|^{p_n}\le A(n+2)^D                    \tag{2}
\]
uniformly over the family, all row orders and all \(n\) with \(t_n\ge t_0\).

* For independent copies, (2) is equivalent to \(W(L)\).
* For the original choice of sites, \(W(L)\) is necessary and \(W(kL)\) is sufficient.
  For \(B=B_0 I_k\) with \(B_0\) scalar, \(W(kL)\) is necessary as well.
  For \(B=\operatorname{diag}(B_0,0,\ldots,0)\), \(W(L)\) suffices also for the original choice.

In each sufficiency assertion all sufficiently large integers \(m\) work, allowing the polynomial to depend on \(m\).

### Consequences

There exists such an \(L\) tending to infinity with (2) for independent copies if and only if
\[
 \sup_B\int Y\,d\mu_B<\infty,\qquad
                t\sup_B\mu_B([t,\infty))\longrightarrow0 .             \tag{3}
\]
The same is true for the original choice, and the same \(L\) can be used for both.
Every single input with finite omitted logarithm admits such a choice.
No uniform integrability of \(Y\) is required in the argument for families.

For
\[
                   L(t)=a\log t+d\log\log t,\qquad a>0,\quad d\in\mathbb R,
\]
taking \(t_0\) sufficiently large, \(W(L)\) is equivalent to
\[
      \sup_B\mu_B([t,t+t/L(t)])=O\big(t^{-1-a}(\log t)^{1-d}\big).       \tag{4}
\]
For each fixed \(d\), the supremum of the admissible \(a>0\) in the independent construction, taken as zero if none works, is
\[
          \max\left(0,\ \sup\{q\ge0:\sup_B\int Y^q\,d\mu_B<\infty\}
                           -1\right).
\]
For \(B_0=1-(1-x_0)U\) on \(\mathbb Z\wr\mathbb Z\) with lamp \(x_0\) and shift \(U\), the input \(B=B_0 I_k\) satisfies (2) for independent copies exactly when
\[
                      a<1\quad\text{or}\quad a=1,\ d\le2 .
\]
For the original choice replace \(a,d\) here by \(ka,kd\).
In both cases the group is torsion-free and the input has logarithm zero.

## Argument

### Recovering a single shift degree

In the chosen order let \(b_i=B^*e_i,\ C_i=H^2+\sum_{j\le i} b_jb_j^*\).
For \(w>0\) set
\[
   g_i(w)=1+b_i^*(w+C_{i-1})^{-1}b_i,\qquad
   F(w)=I+B(w+H^2)^{-1}B^*,\qquad a(w)=g_k(w)\cdots g_1(w).
\]
The factors in \(a\) are put in the prescribed sites of C2923, and \(F\) is formed in the original group.
Use \(\|X\|_p=(\mathrm t|X|^p)^{1/p}\) also below one.
The scalar factors have probability trace.

Suppose (2) holds.
The orders decrease to zero, \(p_n\ge c/t_n\), and \(\log n/(np_n)\to0\).
By C2923 (3), the outer Brown radius is at most \(m\) for each input.
Thus [C2922 (4)](Yin_C_A2922_v1.md#statement) and the equality of the exterior radius tests in C2923 give
\[
             \mathrm t\log(I+H)-2\mathcal P_G(B)\le\log m,
\]
which implies the first part of (1).

We need an estimate at the actual order \(p=p_n\).
For large \(n\) put
\[
   q=\lceil(\log n)^3\rceil,\quad w=(\log n)^5/n,\quad
                       r=m+w,\quad r'=m+w/2 .
\]
For \(0\le j\le n\), the moments \(\mathrm t|m^{-j}T_m^j|^p\) are bounded by one polynomial in \(n\).
Indeed for \(t_j\ge t_0\) the normalized moment is at most the normalized \(p_j\)-moment to the power \(p/p_j\le1\).
Use the norm bound from the fixed construction for \(j=0\) and the finitely many earlier powers.

Take the degree \(q\) series \(D_q(r)\) of C2923 (9).
Up through power \(n\) its \(p\)-moment is bounded by another polynomial in \(n\).
For each \(j\) extracting the degree by the \(j+1\) twists in C2923 costs at most \(j+1\) in the moment, \(m^j r^{-j-1}\le1\), and adding these terms costs a factor at most \((n+1)^p\) on the sum by C2923 (6).
The remaining series is small even in operator norm.
With the constants \(A_0,h\) of C2923 (12), Cauchy's estimate on the circle at \(r'\) gives the bound
\[
   \left(A_0(1+2/w)^h\right)^{q+1}\,
                    \frac{(r'/r)^{n+1}}{1-r'/r}.
\]
Its logarithm is at most \(O((\log n)^4)-c_m(\log n)^5\) for some \(c_m>0\).
Apply (6) there once more and compress to the last scalar entry.
By the exact identity C2923 (10) this gives
\[
         r^{-p}\big(\|a(w)\|_p/r\big)^{pq}\le A'(n+2)^{D'},
      \qquad
         \log\|a(w)\|_p\le \log m+o(1)                               \tag{5}
\]
uniformly, since \(p q\) is bounded below by a positive multiple of \((\log n)^2\).

### Necessity on the moving windows

Each \(g_i\ge1\).
Removing factors from either end of \(a(w)\) costs at most one by the bounded factor estimate in C2923, since their inverses are contractions.
This works for both choices.
In particular (5) bounds \(\log\|g_1(w)\|_p\).
Every diagonal \(F(w)_{ii}\) is the first factor for some row order, so
\[
  \mathrm t(F(w)^p-I)
      \le k^p\sum_{i=1}^k \mathrm t(F(w)_{ii}^p)-k
      \le k^{1+p}\exp\big(p(\log m+o(1))\big)-k=O(p).                 \tag{6}
\]
Here we used \(F\le k\operatorname{diag}(F_{ii})\) and spectral comparison as in C2923.
For the original choice with \(B=B_0 I_k\), all the factors are the same \(g=1+H_0/(w+H_0^2)\), \(H_0=B_0B_0^*\).
Thus \(\|a(w)\|_p=\|g\|_{kp}^k\) and \(F(w)=g I_k\).
We obtain (6) also with \(kp\) in place of \(p\).

By polar decomposition the logarithm in the spectral formula for \(F\) is
\[
                       h_w(x)=\log(1+x/(w+x^2))
\]
on the measure of \(H\), including value zero at \(x=0\).
Given a large real \(t\), take \(n\) nearest \(e^{2t}\).
Then \(t_n=t+O(e^{-2t})\), and the ratio bounds on \(L\) give \(p_n t=L(t)+o(1)\).
Also \(p_n\log t=O(t^{-\eta}\log t)=o(1)\).
For \(Y\) in the window of (1), \(w+e^{-2Y}\le C_1 t^5 e^{-2t}\), whence
\[
                   h_w(e^{-Y})\ge t-t/L(t)-O(\log t).
\]
Thus \(p_n h_w\ge L(t)-1-o(1)\).
For \(L(t)\ge3\), (6) gives the second part of (1) by integrating \(e^{p_n h_w}-1\) on this window alone.
For smaller values apply the first moment bound, using \(c\le L(t)<3\).
Applying the argument to \(kL\) with the strengthened (6) proves the necessity asserted for repeated scalar entries.

### Sufficiency by summing the windows

Assume \(W(L)\), fix \(t=t_n\) large, write \(p=L(t)/t\), and now take \(w=1/n\).
We show
\[
                        \mathrm t(F(w)^p-I)\le C_2p .                   \tag{7}
\]
For \(x\ge1\), \(h_w(x)\le\log 2\).
For \(0<x<1\), \(x/(w+x^2)=1/(e^{Y-2t}+e^{-Y})\), so
\[
            |h_w(e^{-Y})-\phi_t(Y)|\le\log2,\qquad
                   \phi_t(Y)=(t-|Y-t|)_+ .
\]
It suffices to bound the integral of \(e^{p\phi_t}-1\) by \(O(p)\).
On \(Y\le1/p\) use \(e^{p\phi_t}-1\le e pY\).
If \(L(t)\le2\) the same argument with \(e^2\) works everywhere.
Otherwise \(1/p<t/2\) and \(1/p\to\infty\).

Write \(P(v)=L(v)/v\).
It decreases and \(1/P(v)\) increases.
For \(t/2\le v\le2t\), \(p/2\le P(v)\le2p\), and
\[
          L(v)-p\phi_t(v)\ge c_\eta p |v-t|
\]
for some \(c_\eta>0\).
For \(v\ge t\) this follows by monotonicity of \(L\).
For \(v\le t\), use \(L(v)\ge L(t)(v/t)^{1-\eta}\) and the positive lower bound of \((s^{1-\eta}-s)/(1-s)\) on \([1/2,1)\), with limit \(\eta\) at one.
Divide each side of \(t\) in this range into intervals of length \(1/p\), shortening the last one if needed.
Split each into at most two subintervals of length at most \(1/(2p)\).
Starting at the left endpoint \(v\) of each subinterval use the window of length \(1/P(v)\) from (1).
The value of \(p\phi_t\) varies by at most one on the subinterval.
Its integral cost for \(e^{p\phi_t}\) is therefore at most \(C_3p\exp(-c_\eta p|v-t|)\).
The geometric sum is \(O(p)\).

For \(1/p\le Y\le t/2\) take dyadic ranges starting at \(v=2^j/p\), ending at \(\min(2v,t/2)\).
Divide each into at most \(1+L(v)\) intervals of length at most \(1/P(v)\).
At a left endpoint \(y\) the prescribed window covers the interval, \(P(y)\le P(v)\), and \(pY\) varies by at most one on the interval.
Also
\[
              L(y)-py\ge(1-2^{-\eta})L(y)\ge(1-2^{-\eta})L(v).
\]
Thus after division by \(p\) the cost per range is bounded by
\[
                  C_4\,\frac{(1+L(v))^2 e^{-(1-2^{-\eta})L(v)}}{pv}.
\]
This sums to a constant by \(pv=2^j\).
There is no cost beyond \(2t\).
This proves (7), with the bounded error \(\log2\) absorbed by \(2^p=1+O(p)\) and mass at most \(k\).

By C2923, \(1\le g_i(w)\le F(w)_{ii}\).
The spectral tails of the compression above one are bounded by those of \(F(w)\), so (7) gives \(\mathrm t(g_i(w)^p-1)\le C_2p\).
Hence \(\log\|g_i(w)\|_p\le C_2\).
For the independent choice C2923 (8) bounds \(\|a(z-m)\|_p\) by \(\exp(kC_2)\) on \(|z|=m+1/n\), with the complex factors as in that proof.
Choose \(m\ge\max(b^4+b^2,\exp(kC_2))\).
Now C2923 (14)–(15) give (2).
Indeed \(p\le1\) eventually, the norm bound in (12) there grows only polynomially at \(1/n\), and \((1+1/(mn))^{np}\) is bounded.
All earlier powers are bounded uniformly by the formula for \(T_m\).

For the original choice use (7) at \(kp\) under \(W(kL)\) and the other bound in C2923 (8).
For only one nonzero scalar entry on the diagonal all other factors are one, so the estimate at \(p\) itself suffices for either choice.

### Tail criteria and endpoints

Covering \([v,2v]\) by at most \(1+L(v)\) intervals of length at most \(1/P(v)\) as above gives
\[
           \sup_B\mu_B([v,2v])
                  \le C_5 (1+L(v))^2 e^{-L(v)}/v .                   \tag{8}
\]
If \(L\to\infty\), the numerator apart from the constant tends to zero.
Sum (8) at \(v=2^j t\) to obtain the tail condition in (3).

Conversely, assuming (3), set
\[
 M(t)=\max\left(e^{-t},\ \sup_{s\ge t}s\sup_B\mu_B([s,\infty))\right),
 \quad R(t)=\tfrac12\log(1/M(t)).
\]
For \(t\ge T\) sufficiently large \(R\ge1\) increases weakly to infinity.
Use
\[
                L_0(t)=\inf_{T\le v\le t} R(v)(t/v)^{1/2}.
\]
It is nondecreasing because terms newly included after \(x\) are at least \(R(x)\ge L_0(x)\), and old terms increase.
The old terms also give the required power upper bound with \(\eta=1/2\).
It tends to infinity by first restricting \(v\) to a bounded initial interval and then using \(R(v)\to\infty\) on the rest.
As \(L_0(t)\le R(t)\), the whole tail from \(t\) has mass at most \(e^{-2L_0(t)}/t\).
Thus \(W(L_0)\) holds, and choosing \(L=L_0/k\) gives both \(W(L)\) and \(W(kL)\).
For a single measure with finite first moment, (3) follows by bounding \(t\mu_B([t,\infty))\) by the tail integral of \(Y\).

For the logarithmic choices, \(tL'(t)/L(t)\to0\) from above, giving the ratio bounds eventually.
The right side in (1) has the order in (4).
Using the window bound alone in (8) gives every uniform moment of order \(0\le q<1+a\), by summing \(O(v^{q-1-a}(\log v)^{2-d})\) dyadically, in particular the first moment.
A uniform moment of order \(q>1+a\) conversely gives (4) by Markov's inequality.
This proves the formula for the supremum, including infinity.

By [C1849 (1)](Yin_C_A1849_v1.md#statement) at drift zero the specified scalar is injective with logarithm zero, and for its squared modulus
\[
       \mu_{B_0}([t,\infty))=\frac{\pi^2}{6t^2}
                             +O(\sqrt{\log t}\,t^{-5/2}).
\]
Here the singular cutoff is \(e^{-t/2}\).
The same estimate holds for the open tail by taking right limits.
Subtracting the open tail at \(t+t/L(t)\) gives
\[
             \mu_{B_0}([t,t+t/L(t)])
                       \sim\frac{\pi^2}{3a\,t^2\log t}.
\]
The error is smaller than the difference of the main terms.
For \(B=B_0 I_k\) multiply the mass by \(k\).
Comparison with (4) gives the two asserted thresholds by using \(L\) and \(kL\), respectively.

## Current assessment

[Selected decision](#decision-reviewed-windows)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T15:07 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Window criterion for independent sites, optimal size dependence with shared coefficients, existence of faster tests and exact logarithmic endpoints. |
| argument | [Argument](#argument) | Moving shift degree, positive diagonal comparisons, uniform covering estimates, construction of an admissible order and the tail calculation. |
| dependency | [C2923](Yin_C_A2923_v1.md#decision-reviewed-shrinking-moments) | The two integral constructions, radius comparison, moment bounds and degree extraction, including (3), (6), (8)–(12), (14) and (15). |
| dependency | [C2922](Yin_C_A2922_v1.md#decision-reviewed-radius-thresholds) | Omitted logarithm and the exterior radius cutoff in (4). |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | At zero drift, the scalar logarithm and the singular tail with its power error in (1). |

### Decision reviewed-windows

| Field | Value |
| --- | --- |
| date | 2027-01-01T15:14 |
| status | proved |
| reason | I accept (1)–(8) after R2914. I corrected the local order of the adjoint in the name of the common pivot after (6) to \(H_0=B_0B_0^*\), as checked in that review. The pivots, row permutations and spectral comparison use their original definitions throughout. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Window criterion for independent sites, optimal size dependence with shared coefficients, existence of faster tests and exact logarithmic endpoints. |
| argument | [Argument](#argument) | Moving shift degree, positive diagonal comparisons, uniform covering estimates, construction of an admissible order and the tail calculation. |
| dependency | [C2923](Yin_C_A2923_v1.md#decision-reviewed-shrinking-moments) | The two integral constructions, radius comparison, moment bounds and degree extraction, including (3), (6), (8)–(12), (14) and (15). |
| dependency | [C2922](Yin_C_A2922_v1.md#decision-reviewed-radius-thresholds) | Omitted logarithm and the exterior radius cutoff in (4). |
| dependency | [C1849](Yin_C_A1849_v1.md#decision-reviewed-uniform-lamp) | At zero drift, the scalar logarithm and the singular tail with its power error in (1). |
| review | [R2914](../audits/reviews/Yin_R_A2914_v1.md#finding) | Independent review of the entire argument, including the exact common factor, spectral windows, quantifiers and logarithmic endpoints. |
