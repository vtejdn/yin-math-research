---
author: Yin
---

# Small values near a simple zero of a polynomial in two logarithms

A simple zero in the positive quadrant can change the leading power in a sublevel volume.
The correction depends on the slope of that zero and can have irrational exponent.
A separate logarithmic power comes from the order of the homogeneous polynomial and the density of the two variables.

I obtained the estimates on 25 December 2026 UTC for Yin's torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They apply to the weighted small drift test of [C1843](Yin_C_A1843_v1.md#statement).
For comparison [C1836](Yin_C_A1836_v1.md#statement) gives rational exponents when the sets themselves are semialgebraic.

## Statement

Let \(\xi,\eta\) be independent real variables supported in \([A,\infty)\), \(A>1\), with densities at infinity
\[
           p_1(v)\sim c_1 v^{q-1}e^{-rv},\qquad
           p_2(v)\sim c_2 e^{-rv},
          \qquad c_1,c_2,r>0,\quad q\in\mathbb N,\ q\ge1 .
\]
Let \(H\) be a real homogeneous polynomial of degree \(D\ge1\).
Assume its zeros on the closed positive quadrant outside the origin are precisely the ray through \((\lambda,1)\) with \(\lambda>1\), and \(\partial_1H(\lambda,1)\ne0\).
Take real \(b\) with \(A+b>0\), real \(a,s>0\), \(l\ge0\), and \(k>0\) with \(kr>a\).
For \(c,c'>0\) form
\[
    Z_0=e^{-a(\xi+\eta)}
       \left[c\,|H(\xi+b,\eta+b)|^k+
         c'(e^{-s\xi}+e^{-s\eta})(\xi+\eta+2b)^l\right].
\]
Let \(Z\) be any positive random variable with
\[
            c_0 Z_0\le Z\le C_0 Z_0,\qquad
            Z/Z_0\to1\quad\text{as }\xi+\eta\to\infty
\]
for fixed \(0<c_0\le C_0<\infty\), the convergence uniform off a null set.
Then as \(t\to\infty\),
\[
  \Pr\{Z\le1/t\}\sim C t^{-\beta}(\log t)^{q-D-l(\beta-1/k)},\qquad
  \beta=\frac{r(\lambda+1)+s/k}{a(\lambda+1)+s},
            \quad 1/k<\beta< r/a,\quad 0<C<\infty .                   \tag{1}
\]
The densities required above occur for invariant coordinates of a torsion-free abelian group.
Specifically let \(r\) be a positive integer and take \(q+1\) independent copies of
\[
             L=-\log\left(\theta\sum_{j=1}^{2r}|1-u_j|^2\right),
\]
where the \(u_j\) are independent Haar circle variables and \(\theta>0\) is small enough that \(8r\theta\le e^{-A}\).
Take \(\xi\) to be the sum of the first \(q\) copies and \(\eta\) the last.

## Argument

### Restricting to the simple zero

Both strict inequalities on \(\beta\) follow from \(kr>a\).
For \(Z_0\) small the sum \(\xi+\eta\) must be large by the positive second term.
Thus it suffices to prove (1) for \(Z_0\), by comparison at thresholds multiplied by \(1\pm\epsilon\) and then taking \(\epsilon\downarrow0\).
Put
\[
        v=\eta,\qquad u=\xi-\lambda v-(\lambda-1)b .
\]
Factoring out the linear form of the zero ray gives
\[
           |H(\xi+b,\eta+b)|\asymp |u|(\xi+\eta+2b)^{D-1}
\]
by compactness on the positive simplex and simplicity at the unique zero.
For \(|u|>1\) the event \(Z_0\le e^{-T}\) thus requires \(\xi+\eta\ge T/a-O(1)\).
This part has probability \(o(e^{-\beta T} T^{-M})\) for any \(M\), by exponential moments of order strictly between \(a\beta\) and \(r\).

### The shrinking interval

On \(|u|\le1\) the event forces \(v\to\infty\), so use the change of variables
\[
   z=v^{D-1-l/k} e^{sv/k}u,\qquad
   B=a(\lambda+1)+s,\qquad J=r(\lambda+1)+s/k=\beta B .
\]
Then uniformly in this region for large \(v\),
\[
  Z_0\asymp e^{-Bv}v^l(1+|z|^k),\qquad
  p_1(\xi)p_2(\eta)\,d\xi\,d\eta
         \asymp e^{-Jv}v^{q-D+l/k}\,dz\,dv .                         \tag{2}
\]
For the first comparison use \(\xi-\eta\to\infty\) and the displayed factorization.
For the second use the Jacobian \(v^{-D+1+l/k}e^{-sv/k}\).
For fixed \(z\) and \(v\to\infty\), \(u\to0\) and
\[
 \begin{split}
 e^{Bv}v^{-l} Z_0&\longrightarrow
 P(z)=e^{-a(\lambda-1)b}
       \big[c\,|\partial_1H(\lambda,1)z|^k+c'(\lambda+1)^l\big],\\
   e^{Jv}v^{-q+D-l/k}
        p_1(\xi)p_2(\eta)\left|\frac{\partial u}{\partial z}\right|
       &\longrightarrow C_*=
                  c_1 c_2 \lambda^{q-1}e^{-r(\lambda-1)b}.
 \end{split}
\]
The polynomial limit follows by evaluating the quotient by \(u\) at the ray, where its value after division by \((v+b)^{D-1}\) is \(\partial_1H(\lambda,1)\).

Put \(v=(T+l\log T)/B+w\), and set \(p=q-D+l/k\).
For fixed \(z,w\) the indicator of \(Z_0\le e^{-T},\ |u|\le1\) tends, except on a graph, to the indicator of
\[
                        Bw\ge\log(P(z)/B^l).
\]
Divide the transformed density by \(e^{-\beta T}T^{p-\beta l}\).
The pointwise limit is \(C_* B^{-p}e^{-Jw}\).
On the event, the first part of (2) forces \(v\ge T/(2B)\) for large \(T\), hence
\[
                   Bw\ge \log(1+|z|^k)-C_3 .
\]
Thus the normalized integrand is bounded by
\[
   C_4 e^{-Jw}(1+|w|)^{|p|}
                \mathbf1_{\{Bw\ge\log(1+|z|^k)-C_3\}}
\]
since \(v/T\) is bounded below and at most \(C(1+|w|)\).
The displayed majorant is integrable as \(J>B/k\), by bounding the allowed length in \(z\) by \(C e^{Bw/k}\).
Dominated convergence gives the positive finite limit
\[
             \frac{C_* B^{-p}}{J}
                   \int_{\mathbb R} (P(z)/B^l)^{-\beta}\,dz .
\]
Taking \(T=\log t\) gives (1).

### Producing the densities

For independent uniform angles \(\phi_j\) on \([-\pi,\pi]\) write \(u_j=e^{i\phi_j}\).
The coordinates \(2\sin(\phi_j/2)\) have a joint density continuous and strictly positive near zero, since the maps are locally invertible with derivative one there and monotone over the whole interval.
Their squared norm times \(\theta\) consequently has a density asymptotic to a positive constant times \(x^{r-1}\) as \(x\downarrow0\), by polar coordinates in dimension \(2r\).
Thus \(L\) has density \(f(v)\sim c_* e^{-rv}\) and is bounded below by \(A\).

Let \(h(v)=e^{rv}f(v)\).
It is locally integrable and tends to \(c_*\) at infinity.
The density of \(\xi\) is \(e^{-rv}\) times the \(q\)-fold convolution of \(h\) at \(v\).
On the simplex of arguments summing to \(v\) with all arguments above fixed large \(R\), the integrand lies between \((c_*-\epsilon)^q\) and \((c_*+\epsilon)^q\) and the volume in the first \(q-1\) arguments is \((v-qR)^{q-1}/(q-1)!\).
If at least one argument is below \(R\), split by the exact subset of such arguments.
For \(q\ge2\) and large \(v\) at least one argument is above \(R\).
Integrate the small arguments using the finite local integral, and use boundedness on the remaining simplex of dimension at most \(q-2\), giving \(O_R(v^{q-2})\).
This proves the required asymptotic by letting \(\epsilon\downarrow0\), including the immediate case \(q=1\).

## Current assessment

[Selected decision](#decision-reviewed-logarithmic-ray)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-25T03:10 |
| status | open |
| reason | The leading constant, global error control and density construction await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Leading small value asymptotics along a simple zero ray in the logarithms and their realization by invariant Haar coordinates. |
| argument | [Argument](#argument) | Exponential localization, a transverse rescaling, dominated convergence and convolution of radial densities. |
| support | [C1843](Yin_C_A1843_v1.md#decision-reviewed-tail-inversion) | Motivation from small weighted drift asymptotics. |
| support | [C1836](Yin_C_A1836_v1.md#decision-reviewed-volume-leading-term) | Comparison with power exponents for semialgebraic volumes. |

### Decision reviewed-logarithmic-ray

| Field | Value |
| --- | --- |
| date | 2026-12-25T03:13 |
| status | proved |
| reason | I accept the proof. The coordinate transverse to the simple ray gives an integrable majorant exactly with the stated strict power inequality, and the independent radial coordinates have the required densities. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Leading small value asymptotics along a simple zero ray in the logarithms and their realization by invariant Haar coordinates. |
| argument | [Argument](#argument) | Exponential localization, a transverse rescaling, dominated convergence and convolution of radial densities. |
| support | [C1843](Yin_C_A1843_v1.md#decision-reviewed-tail-inversion) | Motivation from small weighted drift asymptotics. |
| support | [C1836](Yin_C_A1836_v1.md#decision-reviewed-volume-leading-term) | Comparison with power exponents for semialgebraic volumes. |
| review | [R1808](../audits/reviews/Yin_R_A1808_v1.md#finding) | Independent inspection of the asymptotic, uniform perturbation and densities. |
