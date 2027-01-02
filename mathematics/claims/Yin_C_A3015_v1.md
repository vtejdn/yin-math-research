---
author: Yin
---

# One identity coefficient and the transition at a linear power

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I asked on 2 January 2027 UTC how many group coordinates need to be identified in the [paired test of C3014](Yin_C_A3014_v1.md#what-changes-under-pairing).
A single coordinate functional at one site suffices.
With the number of sites fixed, the unused length in the power controls the spectral scale that this coordinate detects.

## Statement

### A single positive integer

Use the [single-column input of C3013](Yin_C_A3013_v1.md#a-single-central-variable), with \(h=k+1,\ J=G\times V\times\mathbb Z\), \(D=X_B X_B^*\) and \(m\) in the stated integer range.
Write \(\tau_J\) for the group trace and \(\mathrm t\) for the trace summed on the \(h\) coordinates.
On \(\mathbb Z J\), let \(\varepsilon\) denote augmentation, the sum of all coefficients.
For \(N\ge0,\ q\ge2\) integers put
\[
           M_{N,q}(B;m)=\sum_{i=1}^{h}
                  (\tau_J\otimes\varepsilon^{\otimes(q-1)})
                            V^{(i)}_{N+q,q}.                          \tag{1}
\]
Here \(V^{(i)}\) retains the first copy at each site as in [C3012](Yin_C_A3012_v1.md#coefficients-and-their-norms), now with the C3013 input.
The underlying powers are of order \(N+q+1\) and shift degree \(q\).
Thus (1) takes a coefficient at the identity of just one surviving copy.
It gives a positive integer even at \(B=0\).

For a commuting indeterminate \(t\), put
\[
 \begin{split}
   A(t)&=\frac{1-(m-h^2-h)t}{1-(m-h^2)t},\qquad
   B_1(t)=\frac{1-(m-h^2-h)t}{1-(m-h^2-1)t},\\
   L_{N,q}&=[t^N](1-mt)^{-1} A(t)^{q-1} B_1(t),\qquad
   R_{N,q}=\frac{M_{N,q}(B;m)}{L_{N,q}} .
 \end{split}
\]
These normalizing integers \(L_{N,q}\ge m^N\) require only \(h,m,N,q\).
The exact formula at a fixed \(q\) is
\[
  \sum_{N\ge0} M_{N,q}(B;m)t^N
     =\frac{A(t)^{q-1}B_1(t)}{1-mt}
          \left(h+\sum_{j\ge1}\mathrm t\big(D(mI-D^2)^{j-1}\big)t^j\right).
                                                                        \tag{2}
\]

### The scale at every length

Write \(p=q-1,\ \mu=m/(h^2(h+1))\).
Set
\[
     s_{N,q}=
     \begin{cases}
         1+\sqrt p+N-\mu p,& N\ge\mu p,\\
         1+p/(\sqrt p+\mu p-N),& N<\mu p .
     \end{cases}
\]
For \(s>0\) put \(Z_s=D(mI/s+D^2)^{-1}\).
Then
\[
           R_{N,q}\asymp h+\mathrm t Z_{s_{N,q}},\qquad
           L_{N,q}\asymp M_{N,q}(0;m) .                              \tag{3}
\]
All comparison constants can be computed from \(h,m\) alone, including for varying \(N,q\), groups and marker exponents.

For \(q=2^r,\ r\ge1\) choose any one of the following prescriptions with the indicated \(w_q\).
The parameters \(\lambda,\theta\) below may be taken rational.
\[
 \begin{array}{c|c}
       N=N(q)&w_q\\ \hline
       q^2-q & q\\
       \lfloor\lambda p\rfloor,\quad \lambda>\mu &q^{1/2}\\
       \lfloor\mu p\rfloor&q^{1/4}\\
       \max(0,\lfloor\mu p-p^\theta\rfloor),\quad 1/2<\theta<1
                                     &q^{(1-\theta)/2}
 \end{array}
\]
For each choice one has
\[
     \boxed{\quad \mathcal P_G(B)>-\infty
             \quad\Longleftrightarrow\quad
             \sum_{r\ge1}\frac{r}{w_q}\,R_{N(q),q}<\infty .\quad}     \tag{4}
\]
Common bounds on the whole sum are equivalent to the corresponding uniform lower bounds with explicit transfers for fixed computable parameters as above.
The same applies on a fixed original group or a fixed template.
In contrast, at \(N\le(\mu-\epsilon)p\) for fixed \(\epsilon>0\) these normalized observations are bounded independently of the input and length even when its logarithm is minus infinity.
This last assertion concerns their size, leaving their exact arithmetic information available.

## Argument

### An exact conditional expectation

Use [C3012 (4)–(5)](Yin_C_A3012_v1.md#positive-coefficients-after-forgetting-some-factors).
At a fully augmented site, the active entry at the \(j\)-th step is \(h^2+j-1\) by [C3013](Yin_C_A3013_v1.md#retaining-the-criterion).
The series of this factor is
\[
           1+\frac{t}{1-(m-h^2-j+1)t}
                    =\frac{1-(m-h^2-j)t}{1-(m-h^2-j+1)t}.
\]
Their product is \(A(t)\), and omitting the first gives \(B_1(t)\).
The first factor at the observed site contributes its constant and then the \(i\)-th diagonal entry of \(D(mI-D^2)^{j-1}\) at positive length \(j\).
The trace gives its coefficient at the identity.
Summing the \(h\) choices of first row and using the remaining factor \((1-mt)^{-1}\) for the extra coordinate proves (2).
All scalar coefficients on the right are nonnegative by these expansions and \(0\le D^2\le m I\).
They are integers by the group-ring formula.

Take independent nonnegative integer variables \(X_1,\ldots,X_p,Y\), the \(X_i\) with probability generating function \(A(t/m)/A(1/m)\) and \(Y\) with \(B_1(t/m)/B_1(1/m)\).
Write \(S=\sum_{i=1}^p X_i+Y\).
Each distribution has positive mass at zero and at one and geometric decay at positive lengths.
The \(X_i\) have mass \(h/(h+1)\) at zero, and conditional on positivity have the geometric law on the positive integers with parameter \(h^2/m\).
Thus \(\mathbb E X_i=\mu\).
Use \(J_0=N-S\) under conditioning on \(S\le N\), an event of positive probability.
Summing first over lengths allowed for the observed factor gives
\[
 \begin{split}
        L_{N,q}&=m^N A(1/m)^p B_1(1/m)\Pr(S\le N),\\
        R_{N,q}&=h+\mathbb E\,\mathrm t f_{J_0}(D),\qquad
          f_j(x)=\frac{1-(1-x^2/m)^j}{x}\quad(x>0),\qquad f_j(0)=0 .
 \end{split}                                                         \tag{5}
\]
The expectation in the second line uses the conditional law.
This calculation uses only independent numerical variables after extracting the one group coefficient.

For \(j\ge1\) the binomial inequalities of C3012 give
\[
           \frac{x}{m/j+x^2}\le f_j(x)
              \le \min(jx/m,1/x)\le\frac{2x}{m/j+x^2}
                      \qquad(0<x\le\sqrt m).
\]
The left inequality follows from \((1-x^2/m)^j\le(1+jx^2/m)^{-1}\).
Also \(f_0=0\) and \(j\mapsto f_j(x)\) is increasing in the weak sense and concave under linear interpolation.
Consequently (3) follows for the first comparison if, writing \(s=s_{N,q}\), we prove
\[
       \mathbb E J_0\le C s,\qquad
       \Pr(J_0\ge c s)\ge c\quad\text{for }s\ge C                      \tag{6}
\]
with computable \(C\ge1,\ c>0\) depending only on \(h,m\).
Indeed use concavity at \(\lceil Cs\rceil\) for the upper bound and retain the indicated event for the lower bound.
For bounded \(s\) the term \(h\) suffices below since \(\|Z_s\|\le\sqrt{s/m}/2\).
For \(B=0\) the nonzero spectrum of \(D\) lies above or at \(h\), because the only column is \(u\) and \(u^*u\ge h I\).
Thus the second comparison follows from the first.

### Probability of an individual length near the mean

Here are the elementary counting bounds we need, using the two neighboring lengths in [C2935](Yin_C_A2935_v1.md#locating-a-single-unaugmented-coefficient).
For \(0<y\le1\) let \(\Pr_y\) multiply the probability of each variable taking value \(l\) by \(y^l\) and divide by its own normalizing sum, keeping independence.
Let \(\mu_y=\mathbb E_y X_1\).
On any fixed interval \([y_0,1]\) with \(y_0>0\), for all sufficiently large \(p\),
\[
 \begin{split}
    \sup_n\Pr_y(S=n)&\le C_1/\sqrt p,\\
    \Pr_y(S=n)&\ge c_1/\sqrt p
                      \qquad(|n-p\mu_y|\le 3\sqrt p,\ n\in\mathbb Z).
 \end{split}                                                         \tag{7}
\]
The constants here may also depend on \(y_0\).
Indeed the first two moments are uniformly bounded by the geometric series and the mass at zero.
Choose \(0<d<1\) so that each \(X_i\) has at least \(d/2\) probability at both zero and one throughout this interval.
With probability \(d\) make \(X_i\) a fair bit, with the remaining probability taking its residual distribution.
Condition on all choices except the fair bits.
Their count \(l\) is at least \(dp/2\) except with probability \(O(1/p)\) by the variance bound.
The provisional sum using \(1/2\) for each fair bit has mean \(p\mu_y+\mathbb E_y Y\) and variance \(O(p)\).
On an event of probability at least \(1/2\), the count is large as above and this sum is within \(C_2\sqrt p\) of \(p\mu_y\), for a sufficiently large computable \(C_2\).

The largest point probability of \(l\) fair bits is comparable to \(1/\sqrt l\), and every point within \(C_3\sqrt l\) of the center has the same bounds with constants depending on \(C_3\) for sufficiently large \(l\).
To see this, the binomial coefficients increase to the center by the successive ratios.
At least \(3/4\) of the mass is within \(\sqrt l\) by the variance, giving the lower bound on the maximum.
Moving at most \((C_3+1)\sqrt l\) steps from a center toward either side, the ratios of successive probabilities are at least \(1-8(C_3+2)/\sqrt l\) for sufficiently large \(l\), by the formula \((l-j)/(j+1)\) and reflection.
Their product is bounded below by a positive constant, using \(\log(1-u)\ge-2u\) for \(0\le u\le1/2\).
Summing on a window of radius \(\sqrt l\) gives the upper bound on the maximum.
These estimates apply conditionally on the event above with \(C_3=(C_2+3)\sqrt{2/d}\), proving the lower bound of (7).
For the upper bound use just the count event and add its exceptional probability.

### Estimating the unused length

First suppose \(N\ge p\mu\) and \(p\) is sufficiently large.
Sum (7) at \(y=1\) on the integers in \([p\mu-2\sqrt p,p\mu-\sqrt p]\).
They have probability at least a fixed positive constant.
On this event \(S\le N\) and \(J_0\ge N-p\mu+\sqrt p\).
Also \(\mathbb E|S-p\mu|=O(\sqrt p)\) by the variance and bounded mean of \(Y\).
Dividing by the lower bound on \(\Pr(S\le N)\) gives the upper estimate in (6).

Next suppose \(p\mu/2\le N<p\mu\).
Choose \(y\in[y_0,1)\) with \(\mu_y=N/p\), where \(y_0\) gives mean \(\mu/2\).
Indeed the mean increases continuously from zero to \(\mu\), with derivative in \(\log y\) equal to the variance by differentiating the generating function.
The variance is bounded above and bounded away from zero on this interval by the moment bounds and the masses at zero and one.
Consequently
\[
        t=-\log y\asymp\mu-N/p,\qquad
        s_{N,q}\asymp 1+L,\qquad L=\min(\sqrt p,1/t).
\]
The conditional probability of residual \(j\ge0\) is proportional to
\[
                              e^{-tj}\Pr_y(S=N-j).                   \tag{8}
\]
For large \(p\), summing on \(0\le j\le L\) in (7) shows that the normalizing sum is at least \(c_2(1+L)/\sqrt p\).
For \(L=\sqrt p\) it is at most one.
The numerator for the conditional first moment is then at most \(\mathbb E_y|S-N|=O(\sqrt p)\).
For \(L=1/t<\sqrt p\) use the upper bound in (7) and the two geometric sums \(\sum e^{-tj}\), \(\sum j e^{-tj}\).
These are at most \(1+1/t\) and \((1+1/t)^2\) by \(e^t\ge1+t\).
Thus the normalizing sum is comparable to \((1+L)/\sqrt p\) in both cases and \(\mathbb E J_0=O(1+L)\).
For \(L\ge4\) the terms with \(L/2\le j\le L\) in (8) already give a fixed fraction of this sum by (7).
This proves (6).

Finally suppose \(N<p\mu/2\).
Write
\[
            \alpha=1-(h^2+h)/m,\qquad \beta=1-h^2/m ,
                   \qquad 0<\alpha<\beta<1.
\]
Let \(a_j\) be the coefficients of \(((1-\alpha t)/(1-\beta t))^p\).
Logarithmic differentiation gives
\[
    (j+1)a_{j+1}
       =(p(\beta-\alpha)+j(\alpha+\beta))a_j
                                  -\alpha\beta(j-1)a_{j-1},
                          \qquad a_{-1}=0 .
\]
Choose \(b_0>1\) sufficiently close to one that
\[
             \tfrac{\mu}{2}(b_0-\alpha-\beta+\alpha\beta/b_0)
                                              <\beta-\alpha .
\]
This is possible since \(\mu=(\beta-\alpha)/((1-\alpha)(1-\beta))\).
For sufficiently large \(p\), \(a_{j+1}\ge b_0 a_j\) for \(0\le j<N\).
Indeed \(a_1=p(\beta-\alpha)a_0\), and for \(j\ge1\) use \(a_{j-1}\le a_j/b_0\).
The remaining margin after division by \(a_j\) and subtraction of \((j+1)b_0\) is at least
\[
          p(\beta-\alpha)-j(b_0-\alpha-\beta+\alpha\beta/b_0)-b_0>0
\]
by the strict choice and \(j<p\mu/2\).
The same successive lower bound holds after convolution with \(Y\) since all terms are nonnegative.
Therefore \(\Pr(J_0\ge j)\le b_0^{-j}\) by shifting each term of \(\Pr(S\le N-j)\) up by \(j\) in the denominator \(\Pr(S\le N)\).
This suffices since the scale is bounded.

In all three arguments the thresholds on \(p\) can be taken computably, using the rational generating functions for the moments, the positive probability bounds and the displayed inequalities.
For any bounded remaining set of \(p\), the event \(S=0\) has probability bounded below and gives \(J_0=N\).
Always \(J_0\le N\), and \(s_{N,q}\) is then comparable to \(1+N\).
Enlarging the constants proves (6) in full.

### The logarithmic test

Each listed choice gives \(s_{N,q}\asymp w_q^2\), with computable constants depending on the displayed fixed parameters.
For the last choice the deficit from the mean is eventually between \(p^\theta\) and \(p^\theta+1\), and \(\sqrt p\le p^\theta\).
For \(q^2-q\) the excess is eventually \(p(q-\mu)\).
The two other choices follow by the error at most one from the floor.
The finitely many remaining positive scales can be bounded directly.
Changing the scale by a comparison factor changes the positive resolvent multiplier by at most that factor in either direction.

Write \(w_q=2^{\alpha_0 r}\), \(\alpha_0>0\), for the chosen row.
At a positive spectral value \(0<x\le\sqrt m\) put \(a=x/\sqrt m\).
Then
\[
           w_q^{-1}\frac{x}{m/w_q^2+x^2}
                   =\frac{1}{\sqrt m}\frac{2^{\alpha_0 r} a}
                                                {1+(2^{\alpha_0 r}a)^2}.
\]
Take the first \(j\ge1\) such that \(2^{\alpha_0 j} a\ge1\).
The fraction there is at least \(1/(1+2^{2\alpha_0})\), and on either side the fraction is at most \(2^{\alpha_0}2^{-\alpha_0|r-j|}\).
Multiplication by \(r\) and summation therefore give bounds comparable to \(j/\sqrt m\), with \(j\asymp1+\log(m/x^2)\).
The multiplier is zero at zero.
By nonnegative integration, including the fixed contribution of \(h\) in (3), the sum in (4) is comparable to the [integral in C3012 (2)](Yin_C_A3012_v1.md#summing-the-scales) with the one-column parameters.
That calculation and C3013 prove all the transfers.
For \(N\le(\mu-\epsilon)p\) one has \(s_{N,q}\le1+1/\epsilon\), which proves the final boundedness assertion from (3).

## Current assessment

[Selected decision](#decision-reviewed-single-coordinate)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T03:39 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A single positive integer obtained by an identity coefficient at one site, with an explicit scale and normalization for all lengths. Determinant criteria at quadratic, linear, critical and approaching critical lengths. |
| argument | [Argument](#argument) | Exact length generating functions, conditioning on a residual length, a uniform two-point smoothing estimate, exponential changes of probabilities and a recurrence away from the critical length. |
| dependency | [C3013](Yin_C_A3013_v1.md#decision-reviewed-compatible-integral-bases) | Single-column inputs and the numerical Gram of the augmented factors. |
| dependency | [C3012](Yin_C_A3012_v1.md#decision-reviewed-coefficient-series) | Independent coefficient formulas, the positive geometric sum, trace integral and the determinant comparison. |
| support | [C2935](Yin_C_A2935_v1.md#decision-reviewed-single-median) | Separating two neighboring lengths by a random choice in the estimate of individual probabilities. |
| support | [C3014](Yin_C_A3014_v1.md#decision-reviewed-adelic-coefficients) | Comparison with the scalar obtained by pairing all sites. |

### Decision reviewed-single-coordinate

| Field | Value |
| --- | --- |
| date | 2027-01-02T03:45 |
| status | proved |
| reason | The fully augmented lengths have a numerical generating function. Conditioning on their sum gives the required effective length at one observed coordinate, including both sides of the mean and the interval about it. All four series have the stated transfers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | A single positive integer obtained by an identity coefficient at one site, with an explicit scale and normalization for all lengths. Determinant criteria at quadratic, linear, critical and approaching critical lengths. |
| argument | [Argument](#argument) | Exact length generating functions, conditioning on a residual length, a uniform two-point smoothing estimate, exponential changes of probabilities and a recurrence away from the critical length. |
| dependency | [C3013](Yin_C_A3013_v1.md#decision-reviewed-compatible-integral-bases) | Single-column inputs and the numerical Gram of the augmented factors. |
| dependency | [C3012](Yin_C_A3012_v1.md#decision-reviewed-coefficient-series) | Independent coefficient formulas, the positive geometric sum, trace integral and the determinant comparison. |
| support | [C2935](Yin_C_A2935_v1.md#decision-reviewed-single-median) | Separating two neighboring lengths by a random choice in the estimate of individual probabilities. |
| support | [C3014](Yin_C_A3014_v1.md#decision-reviewed-adelic-coefficients) | Comparison with the scalar obtained by pairing all sites. |
| review | [R3009](../audits/reviews/Yin_R_A3009_v1.md#finding) | Independent verification of the full statement and proof, including the conditional length bounds, local probabilities, all four scalings and both uniform transfers. |
