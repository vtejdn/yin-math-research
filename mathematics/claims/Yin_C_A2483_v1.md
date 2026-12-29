---
author: Yin
---
# Finite column combinations with unrestricted later outputs on tensor powers

Choose a row in an order and use a finite combination of columns to make that entry one.
Charge the norm of the coefficients and allow an error on the earlier rows.
How cheaply can one do this on a prescribed fraction of the rows?
At the density given by the rank of the tensor power, even **subexponentially growing** earlier errors give a test for the logarithmic determinant with zero omitted.
The other rows after the chosen entry can have arbitrary outputs.

I developed this result on 29 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses the selection argument of [C2481](Yin_C_A2481_v1.md#decision-reviewed-prediction-powers).
Here the row types of the original matrix can have different spectral laws.

## Statement

### Orders and costs

Let \(T\ne0\) be a bounded matrix over the group von Neumann algebra of a countable group \(G\), with \(k\) rows and finitely many columns.
Use the regular trace summed over the diagonal, divided throughout by \(k\), and denote it by \(\mathrm t\).
Set
\[
  S=TT^*,\qquad r=\mathrm t(\pi_{\overline{\operatorname{im} T}}),\qquad
  L=\frac1r\int_{(0,\infty)}\log s\,d\nu_S(s)
     =\frac{2\mathcal P(T)}{kr},
\]
where \(\nu_S\) is the spectral probability and \(\mathcal P\) uses the **summed**, unnormalized trace with zero omitted.

For \(n\ge1\) order the row sites of \(Y=T^{\otimes n}\) over \(G^n\) by any random total order stationary under right translations.
A row \(i\) is successful with bounds \(M>0,\ b>0\) if there is a finitely supported column of coefficients \(v\) with
\[
             (Yv)_i=1,\qquad
             \|v\|_2^2\le M,\qquad
             \sum_{j\prec i}|(Yv)_j|^2\le b.                         \tag{1}
\]
The vector may depend on the order.
The density \(p\) of successes means the probability at the identity with a uniformly sampled row type out of \(k^n\).
Fix \(c,d\ge0\) and put \(R=c+d\).
Let \(A(c,d)\) be the supremum of real \(a\) realized along some unbounded sequence of \(n\) by orders and bounds with
\[
             p\ge e^{-cn-o(n)},\qquad M\le e^{-an+o(n)},\qquad
             b\le e^{dn+o(n)} .                                      \tag{2}
\]
Use empty supremum \(-\infty\).

### The rate

For a probability vector \(w\) on the \(k\) row types let
\(K(w)=\sum_i w_i\log(k w_i)\), with zero terms omitted.
For \(t\in\mathbb R^k\) let
\[
         T_t=\operatorname{diag}(e^{t_i/2})T,\qquad
         S_t=T_t T_t^*,\qquad M_\alpha(t)=\mathrm t(S_t^\alpha)
                  \quad(0<\alpha\le1).
\]
Then
\[
 \boxed{
 A(c,d)=\sup_{K(w)\le c}
 \left[K(w)+\inf_{\substack{x\ge1\\t\in\mathbb R^k}}
 \big\{x\log M_{1/x}(t)+(x-1)R-w\cdot t\big\}\right].}                \tag{3}
\]
For the lower bound one can use all sufficiently large \(n\), order one class of row words with the same letter counts first by independent uniform labels, and use vectors fixed before seeing the labels.
On that class one vector at a root and its translates and coordinate permutations suffice.
For integral group-ring inputs the coefficients may be rational.
There is no uniform bound on the sizes of their supports or denominators.

If every \(f(S)\) for bounded Borel \(f\) has constant diagonal in the site basis, then
\[
                  A(c,d)=\inf_{x\ge1}
                 \{ x\log M_{1/x}(0)+(x-1)R\}.                       \tag{4}
\]
Thus only the sum \(R\) matters in this case.
In general the restriction on \(w\) in (3) matters separately.

### The critical density

For \(R<-\log r\) one has \(A(c,d)=-\infty\).
At \(R=-\log r\) take first \(c=R,\ d=0\).
For \(L(t)\) defined like \(L\) using \(S_t\), the rank fraction is still \(r\) and
\[
 \boxed{
 \begin{split}
 A(-\log r,0)
    &=\log r+\sup_{t\in\mathbb R^k}
        \left\{ L(t)-\log\left(k^{-1}\sum_i e^{t_i}\right)\right\},\\
 L+\log r&\le A(-\log r,0)\le L .
 \end{split}}                                                       \tag{5}
\]
If \(L=-\infty\), both endpoints and the rate are \(-\infty\).
At \(r=1\) the rate is exactly \(L\).

For example let \(T=(1,0)^{\mathsf T}\) over the trivial group.
At \(R=\log2\), the pair \((\log 2,0)\) allows cost \(M=1\) at density \(2^{-n}\), which is best possible.
At \((0,\log 2)\) even infinite error allowance cannot increase the density beyond \(2^{-n}\).

For nonzero integral squares the two torsion-free questions in A0006 are equivalent respectively to the following tests.

* For each input, (1) is possible at density at least \(r^n e^{-o(n)}\), with \(b\le e^{o(n)}\) and \(M\le e^{Cn}\) for some finite \(C\) along an unbounded sequence.
* For every bounded size and coefficient sum, a common finite \(C\) works in the first test.
  The sequences, orders and sublinear errors may depend on the input.

These are equivalent tests, with no assertion of the required bound on \(C\).
The zero matrix has \(\mathcal P=0\) separately.

## Argument

### A single selection

For a matrix \(Y\) with \(l\) rows use trace normalized by \(l\) on both sides, taking expectation for stationary fields.
Let \(E\) be a stationary selection of rows satisfying (1) at normalized density \(p>0\), possibly depending on the order.
Existence in (1) is measurable.
For each fixed finite input support one minimizes on a compact ball with a closed coordinate constraint.
The earlier squared norm is a measurable function of the order, continuous in the vector, so its minimum there is measurable by a countable dense subset when the constraint set is nonempty.
Take the countable union over supports.
No simultaneous measurable choice of the vectors is needed.

For \(u>0\), the [stationary distance formula of C1630 (7)](Yin_C_A1630_v1.md#distances-without-a-propagation-bound) gives
\[
  p\log\left(1+\frac{u}{M+ub}\right)
              \le \mathrm t\log(I+uY^*E Y).                         \tag{6}
\]
Indeed use the square root of \(I+u EYY^*E\) and double its logarithmic formula.
On a selected row the squared distance equals
\[
        1+\inf_h\{\|h\|^2+u\|Y^*(\delta_i+h)\|^2\},
\]
where \(h\) is supported on earlier selected rows.
For any witness in (1), testing the second term against \(v\) gives
\(1\le\sqrt b\|h\|+\sqrt M\|Y^*(\delta_i+h)\|\).
Cauchy–Schwarz proves the required lower bound.
The unselected rows have squared distance one, and polar decomposition gives the trace on the right of (6).

Suppose all selected rows belong to a set of types occupying fraction \(f>0\), and every bounded spectral function of \(YY^*\) has constant diagonal within these types.
Then
\[
       \mathrm t\log(I+uY^*E Y)
              \le \mathrm t\log(I+u(p/f)Y^*Y).                     \tag{7}
\]
Use the trace tangent argument of [C2481 (7)](Yin_C_A2481_v1.md#selection-of-the-rows) for the logarithm about the matrix on the right inside the logarithm.
In the linear term \(E-(p/f)I\) is paired with
\(uYY^*(I+u(p/f)YY^*)^{-1}\).
On the indicated types the pairing is zero, elsewhere it is nonpositive.

For \(0<\alpha<1\) integrate (6)–(7) against \(u^{-1-\alpha}\,du\).
Indeed \(\log(1+u s)\) integrates to \(s^\alpha\) times a fixed finite positive constant by scaling.
The left logarithm is the difference of the terms for \((1+b)/M\) and \(b/M\).
This gives, also by continuity at \(\alpha=1\),
\[
 p^{1-\alpha}M^{-\alpha}\big((1+b)^\alpha-b^\alpha\big)
           \le f^{-\alpha}\,\mathrm t((YY^*)^\alpha).               \tag{8}
\]

### An upper bound from letter counts

A row word of length \(n\) and frequency vector \(w_n\) belongs to a class of fraction
\[
        f_n=k^{-n}n!\bigg/\prod_i(nw_{n,i})!
              =\exp\{-nK(w_n)+O_k(\log(n+1))\}.                     \tag{9}
\]
For the last equality bound \(\sum_{j=1}^m\log j\) by integrals of \(\log\) with error \(O(\log(m+1))\).
There are at most \((n+1)^k\) classes.
Along any sequence as in (2) choose one class with success density \(p_n\ge e^{-cn-o(n)}\), measured among all rows.
Pass to a subsequence with \(w_n\to w\).
Since \(p_n\le f_n\), we have \(K(w)\le c\).

Keep just this class of successes and move all other rows after the whole class, retaining relative order within the class.
The earlier sum in (1) only decreases.
For \(Y=T_t^{\otimes n}\) the same successes now have cost bound \(M e^{-n w_n\cdot t}\) by rescaling their vectors, with unchanged error bound.
Every spectral function of \(YY^*\) has constant diagonal within the class by simultaneous permutations of factors and right translations.
Its normalized power trace is \(M_\alpha(t)^n\).
Insert these data in (8) and use
\[
            (1+b)^\alpha-b^\alpha\ge\alpha(1+b)^{\alpha-1}.
\]
Taking logarithms, dividing by \(n\alpha\) and passing to the limit gives for each fixed \(t,\ x=1/\alpha\),
\[
             a\le K(w)+x\log M_{1/x}(t)+(x-1)R-w\cdot t.             \tag{10}
\]
This proves the upper bound in (3).
Under the extra assumption of (4), every spectral function of the tensor power \(S^{\otimes n}\) has constant diagonal, by checking moments first on the compact spectrum.
Use all successes with \(f=1\) and \(t=0\) in (8).
This removes \(K(w)\) and gives the upper bound of (4).

### The choice of parameters

For fixed \(x\ge1,\ t\in\mathbb R^k\) use \(\alpha=1/x\) and put
\[
 \begin{split}
 \pi_i&=\frac{(S_t^\alpha)_{(1,i),(1,i)}}{k M_\alpha(t)},\\
 \mu&=\frac{\mathrm t(S_t^\alpha\log S_t)}{M_\alpha(t)},\qquad
 B=\alpha\mu-\log M_\alpha(t),
 \end{split}                                                         \tag{11}
\]
where the product is zero at zero.
The derivatives of \(x\log M_{1/x}(t)\) in \(t\) and \(x\) are \(\pi\) and \(-B\), respectively.
The latter follows by bounded spectral integration locally at positive \(\alpha\).
For a direction \(h\) in \(t\), put \(H=\operatorname{diag}(h_i)\).
The derivative of \(S_t\) is \((HS_t+S_tH)/2\).
Consequently
\(\partial_h\mathrm t(S_t^\alpha)=\alpha\,\mathrm t(H S_t^\alpha)\).
To see this also at a kernel, first use the function \((s+\epsilon)^\alpha\).
Approximate it and its derivative uniformly by integrating polynomial approximations to the derivative on a common compact interval.
Cyclicity gives the trace derivative
\(\alpha\,\mathrm t(H S_t(S_t+\epsilon I)^{\alpha-1})\).
As \(\epsilon\downarrow0\) the functions \(s(s+\epsilon)^{\alpha-1}\) converge uniformly there to \(s^\alpha\), by splitting at a small positive \(s\).
The derivative formula follows by integration along line segments.

Fix \(w\) with \(K(w)\le c\) for which the infimum in (3) is finite.
Write
\[
                 F(x,t)=x\log M_{1/x}(t)+(x-1)R-w\cdot t .
\]
For \(\epsilon>0\) minimize \(F+\epsilon(x^2+\|t\|^2)\) on \(x\ge1\).
This continuous function attains a minimum since \(F\) is bounded below.
At any minimizer, as \(\epsilon\downarrow0\), \(\epsilon(x^2+\|t\|^2)\to0\) by comparison with fixed points approximating the infimum of \(F\).
By (11),
\[
 \pi=w-2\epsilon t,\qquad
 B=R+2\epsilon x\ \ (x>1),\qquad B\le R+2\epsilon\ \ (x=1).
\]
In particular \(\pi\to w\), \(B\le R+o(1)\), and
\[
 \begin{split}
           \mu-B-\pi\cdot t
            &= F(x,t)+(x-1)(B-R)+(w-\pi)\cdot t\\
            &\ge\inf F .                                           \tag{12}
 \end{split}
\]

### Vectors on one class of rows

Hold the parameters in (11) fixed for now.
Write \(\nu_i\) for the diagonal spectral probability of \(S_t\) in type \(i\).
Give the pair of a letter \(i\) and a positive value \(s\) the probability law
\[
                    \frac{s^\alpha}{k M_\alpha(t)}\,d\nu_i(s).
\]
Its letter law is \(\pi\) and \(\log s\) has mean \(\mu\) and finite variance.
For \(n\) independent pairs, the frequency vector is within \(o(1)\) of \(\pi\) and the product of the values belongs to
\(I_n=[e^{n\mu-n^{3/4}},e^{n\mu+n^{3/4}}]\) with joint probability tending to one.
Indeed use \(n^{-1/4}\) tolerance on each frequency and the variance estimates.
Choose a frequency vector \(w_n\to\pi\) such that this class and interval together have probability at least \(e^{-o(n)}\), by the polynomial bound on the number of classes.

Set \(Z=T_t^{\otimes n}\), \(P=\mathbf1_{I_n}(ZZ^*)\).
On the chosen class the diagonal of \(P\) is a constant \(\rho_n\).
The spectral law at a row word before tilting is the product law of its independent letter values, by taking moments.
Thus the joint probability just estimated is at most
\[
          f_n\rho_n\exp\{n(\alpha\mu-\log M_\alpha(t))+o(n)\}.
\]
By (9) we obtain
\[
           1\ge\rho_n\ge e^{-n(B-K(\pi))-o(n)}.                     \tag{13}
\]

At a row \(i\) in the class take
\[
                 v_0=\rho_n^{-1}Z^*(ZZ^*)^{-1}P\delta_i ,
\]
using just the bounded inverse on that interval.
The output \(Zv_0=P\delta_i/\rho_n\) has entry one at \(i\), squared norm \(1/\rho_n\), and \(\|v_0\|^2\le e^{-n\mu+o(n)}/\rho_n\).
Return to \(Y=T^{\otimes n}\) by using \(v=e^{n w_n\cdot t/2} v_0\).
On the chosen class \(Yv\) coincides with \(Zv_0\), which is the only part required.
The squared norm of \(v\) is at most
\[
             \exp\{-n(\mu-B+K(\pi)-\pi\cdot t)+o(n)\}.               \tag{14}
\]
Approximate in norm by a finite vector and divide by its new root output, which tends to one as the approximation improves at fixed \(n\).
This preserves the bounds on the vector and on the output in the class up to a factor two.
For integral inputs use real vectors, since the rescalings are real and spectral calculus commutes with complex conjugation, then approximate by rational vectors and normalize over the rationals.
One fixed choice at a root suffices by the symmetries.

Put this class first, ordered by independent uniform labels, and use independent labels also for the remaining rows.
For \(q=\exp\{-n(c-K(\pi))_+\}\), conditional on a label at most \(q\) the expected earlier squared error is at most \(2q/\rho_n\).
Indeed only the other rows in the class can precede this site, each with probability at most \(q\).
Thus at least half the conditional probability has error at most \(4q/\rho_n\).
The resulting success density is at least \(f_n q/2\).
Its negative logarithm divided by \(n\) is at most \(\max(c,K(\pi))+o(1)\), and the error bound has logarithm divided by \(n\) at most \(B-\max(c,K(\pi))+o(1)\).

Now take the parameters of (12) along a sequence \(\epsilon\downarrow0\).
The density and error exponents have the required limits as inequalities, since \(K(\pi)\to K(w)\le c\) and \(B\le R+o(1)\).
The cost exponent in (14) is at least \(\inf F+K(w)-o(1)\) by (12).
For each successive choice take \(n\) large enough for all the fixed-parameter errors to be below a tolerance tending to zero, increasing the cutoffs strictly.
Use that choice until the next cutoff.
This proves the lower bound in (3) for all sufficiently large \(n\), also allowing approximation to the outer supremum by the same diagonal choice.
For (4) minimize \(x\log M_{1/x}(0)+(x-1)R+\epsilon x^2\) in \(x\) alone when the infimum without penalty is finite.
Then \(\pi\) is uniform by the constant diagonals, and (12) holds with the unpenalized infimum in (4) and \(t=0\).
The same construction proves (4).

### Optimization at the rank

If \(R<-\log r\), take \(t=0,\ x\to\infty\) in (3), using \(M_{1/x}(0)\to r\).
Now let \(R=-\log r\).
For each \(t\) the rank stays the same since the left multiplier is boundedly invertible.
We have
\[
           \inf_{x\ge1}\{x\log M_{1/x}(t)+(x-1)R\}
                           =\log r+L(t).                            \tag{15}
\]
Indeed in the positive law normalized by \(r\), the logarithm of the power mean of order \(1/x\) is at least the mean logarithm and converges to it.
For convergence, rescale to values at most one, then use monotone convergence of the difference quotients at zero followed by \(\log(1+y)/y\to1\).

Write \(D(t)=k^{-1}\sum_i e^{t_i}\).
The elementary formula
\[
                 K(w)=\sup_u\{w\cdot u-\log D(u)\}                 \tag{16}
\]
follows by concavity of \(\log\) applied with probabilities \(w_i>0\) to \(e^{u_i}/(k w_i)\), with equality in the limit at \(e^{u_i}=w_i+\delta\), \(\delta\downarrow0\).
For \(c=R\), (3) and (15) give the rate as \(\log r\) plus the supremum over \(K(w)\le R\) of
\[
                     K(w)+\inf_t(L(t)-w\cdot t).                    \tag{17}
\]
Each value in (17) is at most \(\sup_u(L(u)-\log D(u))\) by (16) and using \(t=u\).
Also each is at most \(R+L\) by \(t=0\).
If \(L=-\infty\), all \(L(u)=-\infty\) by comparison of \(T_u^*T_u\) with \(T^*T\) up to scalar factors.
This comparison follows as well from the regularization below.

For finite \(L\) we show that at any \(u\) a subgradient \(w\) of \(L(t)\) is given by the diagonal of the range projection of \(T_u\), divided by \(kr\).
Indeed for \(\epsilon>0\) use the function
\[
         L_\epsilon(t)=r^{-1}\mathrm t\log(I+\epsilon^{-1}T_t^*T_t)
                            +\log\epsilon .
\]
It decreases to \(L(t)\), by integrating \(\log(s+\epsilon)\) just on the positive spectrum and dividing by \(r\).
Write \(Q=S_t(S_t+\epsilon I)^{-1}\).
In a direction \(h\) with \(H=\operatorname{diag}(h_i)\) its first two derivatives are
\[
       r^{-1}\mathrm t(H Q),\qquad
       r^{-1}\mathrm t(H^2 Q-H Q H Q)\ge0 .
\]
Use the trace derivative of the logarithm by polynomial approximation as before, then differentiate
\(Q=T_t(\epsilon I+T_t^*T_t)^{-1}T_t^*\).
The difference is the trace of \(Q^{1/2}H(I-Q)H Q^{1/2}\).
The first derivative has magnitude at most \(\|h\|_\infty\) because \(\mathrm t(Q)\le r\).
This gives the claimed comparison, including the case of infinite negative logarithms.
The tangent inequality at \(u\) passes to the limit by spectral calculus, giving the indicated subgradient.

This vector is a probability with entries at most \(1/(kr)\), so \(K(w)\le-\log r\).
The infimum in (17) is attained at \(u\) for this \(w\).
By (16) the value in (17) is then at least \(L(u)-\log D(u)\).
Taking all \(u\) proves equality in (5), and \(u=0\) gives the remaining lower bound.

Finally, a nonzero integral square with absolute coefficient sum \(m\) has norm at most \(m\) and summed trace of \(TT^*\) at least one.
Thus \(1/(km^2)\le r\le1\).
The factor \(kr/2\) converting \(L\) to \(\mathcal P\) and the loss \(-\log r\) in (5) are controlled at bounded size and coefficient sum, with \(kr/2\) bounded away from zero.
For an actual bound in (2) one may take any strictly smaller exponent than a finite lower bound on the rate, absorbing the sublinear error into a larger \(C\).
This proves the two equivalences.
For a general discrete group one can work on the countable subgroup generated by the coefficients since right cosets give copies of the same regular operator.

## Current assessment

[Selected decision](#decision-reviewed-earlier-errors)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:36 |
| status | open |
| reason | Independent verification is pending for the selection inequality, tensor optimization and the reduction at the rank. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All density and error rates, the constant diagonal formula, the critical rate and the two torsion-free equivalences. |
| argument | [Argument](#argument) | Selection and fractional powers, letter counts, penalized optimization, construction on a spectral interval and row scaling at the critical density. |
| dependency | [C1630](Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Stationary fields and distance formula (7) for positive invertibles with a jointly stationary order. |
| dependency | [C2481](Yin_C_A2481_v1.md#decision-reviewed-prediction-powers) | Trace tangent estimate in the proof of (7) and its use on a selected set of rows. |

### Decision reviewed-earlier-errors

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:39 |
| status | proved |
| reason | The selection bound matches the construction on one class of row words. The reviewed critical formula permits subexponential squared error on earlier rows and retains the actual rank in the density. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All density and error rates, the constant diagonal formula, the critical rate and the two torsion-free equivalences. |
| argument | [Argument](#argument) | Selection and fractional powers, letter counts, penalized optimization, construction on a spectral interval and row scaling at the critical density. |
| dependency | [C1630](Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Stationary fields and distance formula (7) for positive invertibles with a jointly stationary order. |
| dependency | [C2481](Yin_C_A2481_v1.md#decision-reviewed-prediction-powers) | Trace tangent estimate in the proof of (7) and its use on a selected set of rows. |
| review | [R2455](../audits/reviews/Yin_R_A2455_v1.md#finding) | All optimization and interpolation claims, endpoint cases, orders, vector choices and the two A0006 equivalences. |
