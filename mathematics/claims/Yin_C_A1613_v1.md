---
author: Yin
---
# Small singular values of free equations at every threshold

Consider several measurements on the same inputs, free over a common algebra.
Restrict them all to a single subspace over that algebra and count how many dimensions each measurement detects at a given resolution.
The largest deficit controls the whole distribution near zero for a finite-dimensional base, with just a fixed power change of threshold and an additive error of power order.
This permits moving data, arbitrary real kernel dimensions and arbitrarily small angles.
There is also a comparison over a diffuse base with a term for the mass between two adjacent thresholds.

I developed this result on 24 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It uses [the common inverse expectation in C1287](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs).
Compare [the limiting metric in C1282](Yin_C_A1282_v1.md#reading-the-metric-at-exponential-thresholds) and [the distribution estimate in C1274](Yin_C_A1274_v1.md#statement), which makes rank stability assumptions along a sequence.

## Statement

Let \(\mathcal M\) be a finite von Neumann algebra with faithful normal finite trace \(\mathrm t\) of mass \(n>0\), and \(\mathcal B\) a unital von Neumann subalgebra.
Write \(E\) for the trace preserving conditional expectation onto \(\mathcal B\).
Let \(A_i=X_i^*X_i\) in \(\mathcal M\), \(1\le i\le m,\ m\ge2\), be free over \(\mathcal B\) for \(E\).
Use bounded measurements \(X_i\), their vertical stack \(Z\) and
\[
           T=Z^*Z=\sum_i A_i,\qquad M=\max_i\|X_i\|.
\]
Only the Grams matter and one can always use their positive square roots.
For rectangular matrices use summed traces and the amplified input algebra.
Write \(r_q(B)=\mathrm t\mathbf1_{(q,\infty)}(|B|)\) and \(p_B(q)=\mathrm t\mathbf1_{[0,q]}(|B|)\), including \(q=0\).

For \(q\ge0\) define
\[
     d_q(W)=\mathrm t(W)-\sum_i r_q(X_i W),\qquad
     f(q)=\sup_{W\in\mathcal B\text{ projection}}d_q(W),
     \qquad \nu=p_Z(0).
\]
The trial \(W=0\) is allowed.
For \(0<q<1\) and any integer \(k\ge0\) one has
\[
  \boxed{\quad
     f(q)\le p_Z(\sqrt m\,q),\qquad
     p_Z(q^{2k+2})\le f(q)+B q+\frac{(m+1)n}{k+1},
     \qquad B=2n(1+m(1+M)).\quad}                                   \tag{1}
\]
In particular \(\nu=\lim_{q\downarrow0} f(q)\) for any base.

### A base of finite dimension

Suppose every selfadjoint element of \(\mathcal B\) has at most \(d\) spectral values, as for a direct sum of full complex matrix algebras with sum of sizes \(d\).
Then
\[
  \boxed{\qquad
     p_Z(q^{2d+2})\ \le\ f(q)+B q,\qquad
     \nu=f(0)=\max_{W\in\mathcal B\text{ projection}}d_0(W).
     \qquad}                                                        \tag{2}
\]
In particular \(d=N\) works on \(N\) input coordinates with scalar matrix base \(M_N(\mathbb C)\).

For \(a>0\) put
\[
       I_a=\int_0^\infty a v^{a-1}(f(e^{-v})-\nu)\,dv,\qquad
       J_a=\int_{(0,1]}|\log t|^a\,d\mu_{|Z|}(t).
\]
With \(D=2d+2,\ c=(\log m)/2\), one has
\[
       I_a\le n(2c)^a+2^a J_a,\qquad
       J_a\le D^a\big(I_a+B\Gamma(a+1)\big).                         \tag{3}
\]
For families with bounded \(n,m,d,M\) this also gives equivalence of uniform vanishing of the tails of these two integrals, and of the existence of some uniform positive power bound at zero for \(p_Z(q)-\nu\) and for \(f(q)-\nu\).
No discrete gap on any rank difference is needed.
The projection in \(f(q)\) may change with the threshold.

## Argument

### The easy direction and the common metric

Inside \(W\) keep the vectors on which every \(X_i W\) is restricted to its singular subspace up to \(q\).
The dimension of their intersection is at least \(d_q(W)\).
On it the norm of \(Z\) is at most \(\sqrt m\,q\).
Intersection with the complementary spectral space proves the first inequality in (1), also at zero.

For \(s>0\) put \(C=E((T+sI)^{-1})^{-1}\).
Group every \(A_i\) with the sum of the others, as in [C1282](Yin_C_A1282_v1.md#several-summands-and-the-logarithmic-identity).
By freeness the two are free over the base, so [C1287 (3)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) gives \(sI\le H_i\le C\) in the base with
\[
                E((A_i+H_i)^{-1})=C^{-1},\qquad
                \sum_i H_i=(m-1)C+sI .                              \tag{4}
\]
Indeed \(E(A_i(T+sI)^{-1})=I-H_i C^{-1}\) by that formula applied with \(A_i\) the second summand.
Summing gives the identity.
Normalization of the trace does not change \(E\).
In particular \(C\ge sI\).

### A projection at a gap of the metric

Fix \(0<\alpha<\beta\le1\) and take
\[
  W=\mathbf1_{(0,\alpha]}(C),\qquad U=\mathbf1_{(\alpha,\beta)}(C),
  \qquad V=\mathbf1_{[\beta,\infty)}(C).
\]
For each \(i\) we claim
\[
 r_q(X_i W)\le
       \mathrm t(W)-\mathrm t(W C^{-1/2}H_i C^{-1/2})+\mathrm t(U)
         +2n q^{-1}\sqrt{\alpha}\,(1+M/\sqrt\beta).                 \tag{5}
\]
For this proof omit the index \(i\).
Let \(J\) be the complement on the output of the range projection of \(XU\).
Then
\[
             r_q(XW)\le r_q(J XW)+\mathrm t(U)
\]
by intersecting the high singular space of \(XW\) with the kernel of \((1-J)XW\), whose codimension is at most \(\mathrm t(U)\).
Write \(R=\mathbf1_{(q,\infty)}(|J X W|)\le W\), and put
\[
       D_0=(X^*X+H)^{-1/2},\qquad K=D_0 C^{1/2},\qquad
       L=C^{-1/2} H C^{-1/2}.
\]
Then \(E(K^*K)=I,\ 0\le L\le I,\ K L K^*\le I\).
Using the norm of order two for the summed trace, we have
\[
 \begin{split}
 q\|R D_0\|_2
     &\le\|J X W D_0\|_2\\
     &\le\|X D_0\|_2+M\|V D_0\|_2\\
     &\le \sqrt n(1+M/\sqrt\beta).
 \end{split}
\]
For the middle line \(J X U=0\), and for the last line \(X D_0\) is a contraction and
\(\|V D_0\|_2^2=\mathrm t(V C^{-1})\le n/\beta\).

Let \(P\) be the range projection of \(D_0(W-R)\) and \(F=E(K^*P K)\).
This is a positive contraction since \(E(K^*K)=I\).
Commutation of \(W\) with \(C\) gives
\[
       \mathrm t(W(I-F))^{1/2}
            =\|(1-P)K W\|_2
            =\|(1-P) D_0 R C^{1/2}W\|_2
            \le \sqrt\alpha\,\|R D_0\|_2=:\eta .
\]
At the same time,
\[
           \mathrm t(F L)=\mathrm t(P K L K^*)\le\mathrm t(P)
                         \le\mathrm t(W)-\mathrm t(R).
\]
This comparison uses that \(L\) belongs to the base even though \(P\) may not.
To replace \(F\) by \(W\), use
\[
 \mathrm t(W L)^{1/2}=\|W L^{1/2}\|_2
        \le\|W F L^{1/2}\|_2+\|W(1-F)L^{1/2}\|_2
        \le\mathrm t(F L)^{1/2}+\eta .
\]
Indeed \(F W F\le F\) and \((1-F)^2\le1-F\).
Both square roots of traces are at most \(\sqrt n\), so
\(\mathrm t(WL)\le\mathrm t(F L)+2\sqrt n\,\eta\).
Substituting the estimate on \(R D_0\) proves (5).

### Choosing the two thresholds

Take \(s=q^{4k+2}\) and the \(k+1\) disjoint open intervals
\[
              (\alpha,\beta)=(q^{4j+4},q^{4j}),\qquad 0\le j\le k .
\]
For at least one, \(\mathrm t(U)\le n/(k+1)\).
With \(k=d\) under the finite spectrum hypothesis one can choose an interval with \(U=0\).
In all cases \(\sqrt{\alpha/\beta}=q^2,\ s/\beta\le q^2\).

Sum (5) and use (4) to get
\[
          d_q(W)\ge s\,\mathrm t(W C^{-1})
                        -m\,\mathrm t(U)-2mn(1+M)q.
\]
Further,
\[
 \begin{split}
        s\,\mathrm t(W C^{-1})
           &\ge s\,\mathrm t((T+sI)^{-1})-\mathrm t(U)-n q^2\\
           &\ge p_Z(q^{2k+2})- \mathrm t(U)-2n q^2 .
 \end{split}
\]
The first line uses \(s C^{-1}\le I\) and the lower bound \(\beta\) on \(V\).
The second uses \(s/(s+q^{4k+4})=1/(1+q^2)\).
These inequalities prove the second bound in (1) and the first in (2).
Since \(f\) is nondecreasing and \(p_Z\) right continuous, taking \(q\downarrow0\) in (1) for each \(k\), then increasing \(k\), proves the general limit assertion.

### The exact kernel and the tails

The finite spectrum hypothesis ensures compactness of the projection set in norm.
Indeed any family of nonzero orthogonal projections in the base has size at most \(d\) by taking a combination with distinct positive coefficients.
Splitting projections therefore gives a finite decomposition into minimal projections.
Each off-diagonal corner between two of them has dimension at most one by polar decomposition and minimality, so the base is finite-dimensional.

Choose trials within \(o(1)\) of \(f(q)\) along a sequence \(q\downarrow0\).
Pass to a norm limit \(W_*\).
For any fixed \(\epsilon>0\), on the high singular space of \(X_i W_*\) above \(\epsilon\) the approximating operators are eventually bounded below by \(\epsilon/2\).
Thus the lower limit of the counts \(r_q(X_i W)\) is at least \(r_0(X_i W_*)\) by taking \(\epsilon\downarrow0\).
The general limit gives \(\nu\le d_0(W_*)\), and the easy direction proves equality.

By layer integration \(J_a\) equals the integral defining \(I_a\) with \(f\) replaced by \(p_Z\).
For \(v\ge2c\), (1) gives \(f(e^{-v})\le p_Z(e^{-v/2})\), while (2) gives
\[
             p_Z(e^{-Dv})-\nu\le f(e^{-v})-\nu+B e^{-v}
                     \qquad(v>0).
\]
Integrate and change variables to obtain (3).
The same two inequalities on tails with moving lower endpoints give the uniform assertions, since the exponential error has uniformly vanishing integral there.
If the tail is expressed directly as a spectral integral over \((0,e^{-v}]\), the additional term \(v^a(p_Z(e^{-v})-\nu)\) is at most the layer integral from \(v/2\) to \(v\) divided by \(1-2^{-a}\).
Finally each comparison carries power decay to power decay, allowing the exponent to decrease in the fixed change of threshold.

## Current assessment

[Selected decision](#decision-reviewed-free-thresholds)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T08:39 |
| status | open |
| reason | The two different projected spaces, the interval selection and the uniform consequences need independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive-threshold and exact kernel tests over any tracial base, a power comparison for finite-dimensional bases and all positive logarithmic moments. |
| argument | [Argument](#argument) | Cut the common inverse metric, discard at most the trace between thresholds, and place a projected inverse under the expected contraction to compare the individual dimensions. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Formula (3) for bounded positive free summands over an arbitrary von Neumann base. |
| dependency | [C1282](Yin_C_A1282_v1.md#decision-reviewed-moving-scales) | Grouping the other summands and summing the inverse identities, also given here. |
| support | [C1274](Yin_C_A1274_v1.md#statement) | Comparison with the rank stability assumptions in its limiting estimates. |

### Decision reviewed-free-thresholds

| Field | Value |
| --- | --- |
| date | 2026-12-24T08:44 |
| status | proved |
| reason | I accept the two projection comparisons, the choice of an interval for the common inverse and the integrated estimates after checking the independent review. The finite-dimensional hypothesis supplies both the empty interval and compactness at zero. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Positive-threshold and exact kernel tests over any tracial base, a power comparison for finite-dimensional bases and all positive logarithmic moments. |
| argument | [Argument](#argument) | Cut the common inverse metric, discard at most the trace between thresholds, and place a projected inverse under the expected contraction to compare the individual dimensions. |
| dependency | [C1287](Yin_C_A1287_v1.md#decision-reviewed-path-bound) | Formula (3) for bounded positive free summands over an arbitrary von Neumann base. |
| dependency | [C1282](Yin_C_A1282_v1.md#decision-reviewed-moving-scales) | Grouping the other summands and summing the inverse identities, also given here. |
| support | [C1274](Yin_C_A1274_v1.md#statement) | Comparison with the rank stability assumptions in its limiting estimates. |
| review | [R1573](../audits/reviews/Yin_R_A1573_v1.md#finding) | Independent inspection of the whole statement and proof, including the inverse identity, kernel and uniform tail conclusions. |
