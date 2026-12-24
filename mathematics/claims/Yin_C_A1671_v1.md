---
author: Yin
---
# Simultaneous interpolation on a Bernoulli set in a frequency interval

For an interval of length \(p\) and a Bernoulli set of density \(p-\delta\) on the integers, the logarithm of the cost of interpolating one coefficient has an exponential upper tail on scale \(1/\delta\).
The estimate holds for the maximum over a whole interval of sites of length of order \(1/\delta^2\) without a further logarithmic factor.
The proof uses finite sine products, an estimate of their increments and a deterministic trigonometric polynomial using only part of the unused bandwidth.

I obtained the construction for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).

## Statement

Let \(0\le x<p<1\), \(\delta=p-x\), and let \(Y_x\) be independent sites of probability \(x\) on \(\mathbb Z\).
For \(m\in\mathbb Z\) set
\[
 Z(m)=\log\inf\{\|f\|_{L^2(S_p)}:
          \widehat f(m)=1,\quad \widehat f(k)=0
                   \ \text{for all } k\in Y_x\setminus\{m\}\},
 \qquad S_p=[-p/2,p/2],
\]
where \(\widehat f(k)=\int_{S_p} f(u)e^{-2\pi i k u}\,du\) and the empty infimum is infinite.
There are absolute \(c,C>0\) such that, for every integer \(b\) and every \(t\ge1/\delta\),
\[
       \mathbb P\left(\max_{|m-b|\le t/\delta} Z(m)>C t\right)
                                \le C e^{-c\delta t}.               \tag{1}
\]
In particular \(\mathbb P(Z(0)>v)\le C' e^{-c'\delta v}\) for all \(v\ge0\).

## Argument

By translation of the bits and modulation in \(u\) we may take \(b=0\).
Let \(R=t/\delta\), and first assume \(\delta t\) exceeds a sufficiently large absolute constant.
Use an odd \(L=2M+1\) tending to infinity with \(p,x,t\) fixed.
Use the actual bits \(B_k\) at \(-M\le k\le M\).

### A uniform bound for increments

For integer \(k\) put \(d_L(k)=|\sin(\pi k/L)|\), replacing its zeros by \(\sin(\pi/L)\), and let
\[
 X_n=\sum_{k=-M}^M(B_k-x)
                    \log\frac{d_L(n-k)}{d_L(-k)}
                     \qquad(n\in\mathbb Z).
\]
Thus \(X_0=0\), and the sequence has period \(L\).
For \(n\ne m\) and \(u>0\),
\[
               \mathbb P(|X_n-X_m|>u)
                    \le 2\exp(-c u^2/|n-m|).                        \tag{2}
\]
To see this put \(h=|n-m|\).
The function \(d_L\) changes by at most \(\pi h/L\) across such a step.
It is bounded below by \(2j/L\) at a site whose distance from \(L\mathbb Z\), increased to one if zero, is \(j\).
Use the smaller of the two values in each logarithmic ratio as denominator.
Summing separately according to which endpoint is smaller, and using the bounded multiplicity of each \(j\) in a period, gives
\[
       \sum_{k=-M}^M\log^2\frac{d_L(n-k)}{d_L(m-k)}
        \le C\sum_{j\ge1}\log^2(1+C h/j)\le C' h.
\]
The last comparison uses the integral on \((0,\infty)\) after scaling by \(h\), finite both at zero and infinity.
For a bit \(B\) of mean \(x\) and independent copy \(B'\),
\(\mathbb E e^{u(B-x)}\le \mathbb E e^{u(B-B')}\le e^{u^2/2}\)
by convexity, symmetry and the power series for the hyperbolic cosine.
Multiply the bounds and optimize the exponential Markov estimate in both signs to get (2).

For \(D\ge1\) and \(z\ge1\), this implies
\[
       \mathbb P\left(\max_{|n|\le D}|X_n|> C z\sqrt D\right)
                         \le C e^{-c z^2}.                          \tag{3}
\]
Take \(N=2^l\) with \(D\le N<2D\).
Join each of \(-N,N\) to zero and at level \(j=1,\ldots,l\) join each new point of the grid of step \(N2^{-j}\) in \([-N,N]\) to a neighbor on the previous grid.
At level \(j\) including level zero there are at most \(2^{j+1}\) steps, each of length \(N2^{-j}\).
Bound the increments by \(A z\sqrt N\sqrt{j+1}\,2^{-j/2}\).
By (2) the sum of the failure probabilities is at most \(C e^{-c z^2}\) for a sufficiently large absolute \(A\).
The bounds sum along each path to at most \(C z\sqrt D\), proving (3).

Fix \(\beta=3/4\).
For any sufficiently small fixed \(\kappa>0\), with probability at least \(1-C e^{-c\delta t}\) we have
\[
         \max_{|n|\le 2^{j+1}R}|X_n|
                  \le\kappa t 2^{\beta j}\qquad (j=0,1,\ldots).      \tag{4}
\]
Apply (3) and sum the failure bounds
\(C\exp(-c\kappa^2\delta t 2^{(2\beta-1)j})\).
Here and below the absolute constants and the starting lower bound for \(\delta t\) may incorporate the fixed choices of parameters.

### Interpolation on the finite grid

For every \(|m|\le R\) form
\[
 G_m(z)=\prod_{\substack{-M\le k\le M\\k\ne m,\ B_k=1}}
          \frac{\sin(\pi(z-k)/L)}{\sin(\pi(m-k)/L)} .
\]
We take \(M>2R\).
This gives value one at \(m\) and vanishes at the other selected sites in the period.
For every integer \(n\),
\[
                       |G_m(n)|\le e^{X_n-X_m}.
\]
It suffices to check points where the product is nonzero.
The centering terms in the difference cancel by periodic permutation.
The term with \(k=m\) in the uncentered sum is nonnegative since \(d_L(0)\) is minimal, and the remaining terms give the logarithm of the product modulus.

To damp the product outside the central range use
\[
 D_N(z)=\frac1N\sum_{a=0}^{N-1}
         \exp\big(2\pi i(a-(N-1)/2)z/L\big).
\]
Its modulus on the real axis is at most one.
For the positive integers \(j\) with \(2^{j-1}R<M\), set
\[
 N_j=\lceil 8L/(2^j R)\rceil,\qquad
 r_j=\lfloor\lambda t 2^{\beta j}\rfloor,\qquad
 H(z)=\prod_j D_{N_j}(z)^{r_j}.
\]
Choose \(\lambda>0\) small enough that the width of the frequency interval of \(H\) is at most
\[
             \sum_j r_j (N_j-1)/L
              \le 8\lambda\delta\sum_{j\ge1}2^{(\beta-1)j}
              \le\delta/4.
\]
At integer \(h\) with \(2^{j-1}R<|h|\le \min(2^jR,M)\),
\[
           |D_{N_j}(h)|\le 1/(N_j|\sin(\pi h/L)|)\le1/8
\]
by the geometric sum.
Choose \(\kappa<\lambda\log(8)/8\), and take \(\delta t\) large enough for \(r_j\ge\lambda t 2^{\beta j}/2\).

Let \(F_m(z)=G_m(z)H(z-m)\), multiplying also by \(e^{\pi i(z-m)/L}\) if necessary to put all frequencies in \(L^{-1}\mathbb Z\).
Indeed each sine and each centered sum has a single frequency class modulo \(L^{-1}\mathbb Z\), either zero or \(1/(2L)\).
The extra factor leaves the value at \(m\) unchanged.
For each \(n\) take the representative \(h\) of \(n-m\) with \(|h|\le M\).
On (4), for \(|h|\le R\) one has \(|F_m(n)|\le\exp(2\kappa t)\).
In the \(j\)-th outer range, use \(X_n=X_{m+h}\), \(|m+h|\le 2^{j+1}R\) and the decay of \(H\) to obtain
\[
                           |F_m(n)|\le e^{-c t 2^{\beta j}}.
\]
These estimates give simultaneously for all the indicated \(m\)
\[
       \sum_{n=-M}^M |F_m(n)|^2
               \le C R\left(e^{4\kappa t}
                      +\sum_{j\ge1}2^j e^{-c t 2^{\beta j}}\right)
               \le e^{C't},                                        \tag{5}
\]
since \(R\le t^2\).

### Passing to the infinite set

With probability tending to one the sum of the bits divided by \(L\) is at most \(x+\delta/4\), by the variance bound \(1/(4L)\) for their average.
On this event before the possible final modulation the frequencies of \(F_m\) lie in a centered interval of width at most \(x+\delta/2=p-\delta/2\).
Consequently for large \(L\), writing
\[
                        F_m(z)=\sum_l c_l e^{-2\pi i l z/L},
\]
the cells of length \(1/L\) centered at \(l/L\) with \(c_l\ne0\) lie inside \(S_p\), allowing for the modulation and the cell radii.
The indices are distinct modulo \(L\).

On each such cell put
\(f_{m,L}(u)=L c_l e^{2\pi i m(u-l/L)}\), setting the function zero elsewhere.
Direct integration and finite Fourier orthogonality give
\[
 \widehat f_{m,L}(n)=
   \frac{\sin(\pi(n-m)/L)}{\pi(n-m)/L}\,F_m(n),\qquad
 \|f_{m,L}\|_2^2=L\sum_l|c_l|^2=\sum_{n=-M}^M|F_m(n)|^2
\]
with value one for the ratio at \(n=m\).
This interpolates all constraints on \([-M,M]\).

The event that both (4) and the frequency count hold for arbitrarily large odd \(L\) has probability at least \(1-C e^{-c\delta t}\) by the bound on the probability of a limsup.
On this event, for each of the finitely many \(m\) take a weakly convergent subsequence in the ball given by (5).
Each fixed Fourier coefficient is weakly continuous, so the limit satisfies all the constraints with norm at most \(e^{Ct}\).
This proves (1).
Increasing the prefactor covers bounded \(\delta t\), and rescaling \(t\) then gives the single site assertion, again using the trivial probability bound at small arguments.

## Current assessment

[Selected decision](#decision-reviewed-simultaneous-interpolation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:34 |
| status | open |
| reason | The simultaneous estimate, bandwidth and infinite interpolation step await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exponential upper tail at the reciprocal density gap scale uniformly over all interpolation sites in a growing window. |
| argument | [Argument](#argument) | Control a centered logarithmic sine product by its increments, localize each interpolant within the remaining bandwidth and pass by finite Fourier orthogonality and weak convergence. |

### Decision reviewed-simultaneous-interpolation

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:37 |
| status | proved |
| reason | I accept the proof after independent inspection of the uniform increments, the bandwidth budget, the simultaneous product estimate and the weak limit on the full integer set. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exponential upper tail at the reciprocal density gap scale uniformly over all interpolation sites in a growing window. |
| argument | [Argument](#argument) | Control a centered logarithmic sine product by its increments, localize each interpolant within the remaining bandwidth and pass by finite Fourier orthogonality and weak convergence. |
| review | [R1631](../audits/reviews/Yin_R_A1631_v1.md#finding) | Whole argument including absolute constants, clipping at zero, common events at all centers and the modulated cells. |
