---
author: Yin
---

# Interpolation in an order and inverse moments after independent deletion

One can control the cost of predicting columns after independent deletion by solving deterministic equations with small errors allowed only on later sites.
The order need not be invariant.
Even the choice of order on one finite set need not agree with the choices on its subsets.
The cost of undoing errors is estimated by revealing the bits in that order and using a correction of conditional mean zero.

I derived the following test for Yin on 26 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It gives control of the inverse diagonal for use in [C1663](Yin_C_A1663_v1.md#statement), using all other retained columns in place of just the predecessors of the root in [C1414](Yin_C_A1414_v1.md#distances).

## Statement

Let \(I\) be countable, \(\mathcal H\) a Hilbert space and \(T:\ell^2(I)\rightarrow\mathcal H\) bounded.
For each finite nonempty \(F\subset I\) suppose we can order \(F\) and choose \(u_i\in\mathcal H\) for \(i\in F\) with
\[
  \|u_i\|\le M,\qquad
  \mathbf1_F T^*u_i=\delta_i+g_i,\qquad
  \operatorname{supp}g_i\subseteq\{j\in F:j>i\},\qquad \|g_i\|\le\epsilon. \tag{1}
\]
The bounds are common to all these sets.
No estimate on the omitted part of \(T^*u_i\) is imposed.
In fact (1) is equivalent to requiring just **one** \(i\in F\) for each nonempty finite \(F\), with a vector \(u_i\) of norm at most \(M\), \((T^*u_i)_i=1\) and
\[
                       \|\mathbf1_{I\setminus F}T^*u_i\|\le\epsilon,
             \qquad   (T^*u_i)_j=0 \quad (j\in F\setminus\{i\}).            \tag{2}
\]

Let \(D\) retain sites independently with probability \(p\in(0,1)\) and put \(q=1-p\).
We identify \(D\) with its diagonal projection.
On its range set \(A_p=DT^*TD|_D\).
For \(i\in D\) write
\[
              V_i=\lim_{s\downarrow0}\langle(A_p+s I_D)^{-1}
                                              \delta_i,\delta_i\rangle ,
\]
using \(V_i=0\) on omitted sites and allowing infinity.
Then
\[
 \begin{split}
  \frac{p}{q}\epsilon^2<1
      &\quad\Longrightarrow\quad
      \mathbb E[V_i\mid i\in D]\le\frac{M^2}{1-p\epsilon^2/q},\\
  r\ge1,\quad \epsilon\le \frac{q}{128\sqrt r}
      &\quad\Longrightarrow\quad
      \mathbb E[V_i^r\mid i\in D]^{1/r}\le 4M^2 .                         \tag{3}
 \end{split}
\]
In either case \(A_p\) is almost surely injective.
For \(I=G\times\{1,\ldots,n\}\) with \(G\) a countable group, suppose \(T^*T\) commutes with the simultaneous right translations.
Let \(\mathrm t\) be the stationary trace, the expected sum over the \(n\) root diagonals, restricted to the retained domain when appropriate.
For \(r>1\), \(0<x<p\) and the second hypothesis in (3),
\[
             \mathrm t(A_x^{-r})\le
             n x (4 M^2)^r\big(1-(x/p)^{1/(r-1)}\big)^{1-r} .              \tag{4}
\]
Thus if (1) holds for arbitrarily small \(\epsilon>0\), with \(M\) allowed to depend on \(\epsilon\), the inverse trace moments of all positive orders are finite at every retention probability less than one.
No conclusion at full retention is part of this test.

## Argument

### Choosing just the last site

If (2) holds, choose that site last, remove it and repeat.
For each chosen site the equations on the sites still present are exact and the already removed sites pay at most the allowed error.
This proves (1).

Conversely fix a nonempty finite \(F\) and exhaust \(I\) by finite sets containing \(F\).
In each chosen order take the last site **among the members of** \(F\).
Pass to a subsequence where it is a fixed site \(i\).
The corresponding vectors of norm at most \(M\) have a weakly convergent subsequence, for instance by restricting to their separable closed span.
On \(F\) the displayed output equals \(\delta_i\).
On any finite subset of \(I\setminus F\) the bound \(\epsilon\) holds eventually.
Pass to the weak limit on these finite sets and take their supremum.
This gives (2).
It suffices in (1) to test a single finite exhaustion.

### A finite interpolation problem

On the event \(i\in D\), spectral calculus gives
\[
 V_i=\sup_{w\in c_{00}(D)}
      \{2\operatorname{Re}\langle\delta_i,w\rangle-\|Tw\|^2\}.
\]
Indeed adding \(-s\|w\|^2\) gives the resolvent form by completing the square and using density.
Letting \(s\) decrease to zero takes the supremum jointly over \(s,w\).
The expression with \(w\) supported on \(D\cap F\) increases along an exhaustion containing \(i\).
It is bounded by \(\|u\|^2\) for any \(u\) satisfying \(\mathbf1_{D\cap F} T^*u=\delta_i\), again by completing the square.
This is the deterministic inverse form calculation, also used with a different sampling law in [C1643](Yin_C_A1643_v1.md#inverse-forms).

Fix \(F\) and \(i\) as above.
Use the vectors in (1) and condition on retaining \(i\).
Start with \(u_i\) and error vector \(g_i\).
For each later site \(j\in F\) in order, let \(z_j\) be the current error at \(j\) before reading its bit.
Set
\[
             \eta_j=\begin{cases}
                    -1& j\in D,\\
                    p/q& j\notin D .
                    \end{cases}
\]
Add \(\eta_j z_j u_j\) to the interpolating vector.
At a retained \(j\) this cancels the error.
At an omitted site the value may be arbitrary.
All earlier values are unchanged.
The variables \(\eta_j\) have conditional mean zero, conditional second moment \(p/q\) and modulus at most \(1/q\).

Let \(U\) denote the successive partial sums starting with \(u_i\), and \(Z\) those starting with \(g_i\) and adding \(\eta_j z_j g_j\).
Both are Hilbert space martingales.
We keep the leading correction at \(j\) out of \(Z\), so its coordinate at \(j\) in the final vector is exactly the error before the correction.
Consequently
\[
                         \sum_{j>i}|z_j|^2=\|Z_{\rm end}\|^2.             \tag{5}
\]
The final \(U_{\rm end}\) solves the interpolation problem.
Write expectations in this construction conditionally on retaining \(i\).
Orthogonality of the increments and (5) give
\[
 \mathbb E\|Z_{\rm end}\|^2
       \le\epsilon^2+(p/q)\epsilon^2\mathbb E\|Z_{\rm end}\|^2,\qquad
 \mathbb E\|U_{\rm end}\|^2
       \le M^2+(p/q)M^2\mathbb E\|Z_{\rm end}\|^2.
\]
Substitution and monotone convergence of the finite inverse forms give the first part of (3).

### Higher powers

We give a maximal estimate to specify the constants.
Let \(S\) start at zero and have finitely many increments \(\eta_j w_j\) with \(w_j\) a Hilbert space vector determined before the \(j\)-th bit.
Set \(a_j=\|w_j\|/q\), \(B^2=\sum_j a_j^2\), \(S^*=\max_j\|S_j\|\).
Then for \(l\ge2\),
\[
                     \|S^*\|_{L^l}\le 32\sqrt l\,\|B\|_{L^l}.             \tag{6}
\]
Here only finite probability spaces are needed.

For \(\lambda>0\), the process
\[
       \cosh(\lambda\|S_k\|)\exp\left(-\tfrac12\lambda^2
                                  \sum_{j\le k}a_j^2\right)
\]
is a nonnegative supermartingale.
For one step, convexity bounds the conditional expectation of the cosh factor by the equal average with increments \(\pm w_j/q\).
For vectors \(x,v\),
\[
       \tfrac12\big(\cosh\|x+v\|+\cosh\|x-v\|\big)
                             \le\cosh\|x\|\cosh\|v\| .
\]
In each even power the average is nondecreasing in \(|\operatorname{Re}\langle x,v\rangle|\), so the collinear case gives the upper bound.
Use \(\cosh t\le e^{t^2/2}\) by the power series.
Stopping at the first norm at least \(u\) gives
\[
              \mathbb P(S^*\ge u,\ B\le b)
                            \le 2\exp(-u^2/(2b^2))\quad(u,b>0)
\]
by taking \(\lambda=u/b^2\).
Indeed the stopped expectation is at most the initial value by summing the conditional increments, while on this event the stopped value is at least \(\tfrac12\exp(\lambda u-\lambda^2 b^2/2)\).
This argument also holds for a new sum starting after any stopping time, conditional on its past.

Put \(a=1/(8\sqrt l)\).
On \(B\le at\), at the first crossing of \(t\) the norm is at most \((1+a)t\).
To exceed \(2t\) a further displacement of at least \((1-a)t\) is then necessary.
Applying the conditional bound after the crossing gives
\[
 \mathbb P(S^*>2t)
       \le\mathbb P(B>at)+2 e^{-(1-a)^2/(2a^2)}\mathbb P(S^*>t).
\]
Here take a crossing to mean strict excess.
The last coefficient is at most \(2^{-l-1}\).
Integrating against \(l t^{l-1}dt\) and absorbing this term proves (6).

Apply (6) to \(Z-g_i\) and \(U-u_i\) with \(l=2r\).
By (5) their respective \(B\)'s are at most \((\epsilon/q)\|Z_{\rm end}\|\) and \((M/q)\|Z_{\rm end}\|\).
With the second hypothesis in (3) we have \(32\sqrt{2r}\epsilon/q\le1/2\).
Writing the norms of the vectors inside the random \(L^{2r}\) norm, this gives
\[
   \|Z_{\rm end}\|_{L^{2r}}\le 2\epsilon,\qquad
   \|U_{\rm end}\|_{L^{2r}}\le M+64\sqrt{2r}\,M\epsilon/q\le2M.
\]
The finite inverse form bound and monotone convergence prove (3).
If a kernel were nonzero, its projection would have a positive diagonal at some retained coordinate, forcing the corresponding \(V_i\) to be infinite.
Countability excludes this almost surely.

### Trace moments and loss at the endpoint

In the stationary case the \(M_r(p)\) of [C1663 (1)](Yin_C_A1663_v1.md#decision-reviewed-inverse-transfer) is at most \(n p (4M^2)^r\).
The underlying operator \(T^*T\) is fixed, positive and bounded, and the mask has the required independent law.
Applying that inequality at \(x<p\) gives (4).
First moments follow from the first line of (3) at sufficiently small \(\epsilon\), and smaller positive powers follow from the first moment by the scalar inequality \(t^a\le1+t\) for \(0<a<1\).
For a contraction the logarithmic loss on any such retained mask is bounded by its first inverse trace moment.

The first line of (3) gives a direct quantitative test for the loss as \(p\uparrow1\).
For instance if (1) holds at each \(\epsilon\in(0,1)\) with \(M=M(\epsilon)\), take \(\epsilon=\sqrt{q/2}\).
For an injective contraction with the stationary hypotheses above,
\[
           -\mathrm t\log A_p\le n p\log\big(2M(\sqrt{q/2})^2\big) .       \tag{7}
\]
Use scalar Jensen for the normalized spectral measure of the inverse on the retained domain of trace \(np\).
In particular controlling the inverse at each fixed \(p<1\) by itself leaves open the [terminal loss of C1414](Yin_C_A1414_v1.md#distances).
The family of constants in (7) can diverge.

## Current assessment

[Selected decision](#decision-reviewed-ordered-interpolation)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T03:59 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two deterministic criteria, conditional first and higher moment bounds, injectivity and the spectral conclusion at smaller retention. |
| argument | [Argument](#argument) | Finite exhaustion, interpolation, martingale calculations, (1)–(7) and the loss at full retention. |
| dependency | [C1643](Yin_C_A1643_v1.md#decision-reviewed-inverse-moments) | Inverse quadratic form as a supremum over finite inputs, proved here independently of the sampling law. |
| dependency | [C1663](Yin_C_A1663_v1.md#decision-reviewed-inverse-transfer) | The comparison above order one after further independent deletion. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Interpretation of the restricted logarithm and the distinction at full retention. |

### Decision reviewed-ordered-interpolation

| Field | Value |
| --- | --- |
| date | 2026-12-26T04:03 |
| status | proved |
| reason | I accept the proof with R1866 after checking the role of the order on finite sets, the predictable increments and the two retention probabilities. The cost in (7) can still increase without bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The two deterministic criteria, conditional first and higher moment bounds, injectivity and the spectral conclusion at smaller retention. |
| argument | [Argument](#argument) | Finite exhaustion, interpolation, martingale calculations, (1)–(7) and the loss at full retention. |
| dependency | [C1643](Yin_C_A1643_v1.md#decision-reviewed-inverse-moments) | Inverse quadratic form as a supremum over finite inputs, proved here independently of the sampling law. |
| dependency | [C1663](Yin_C_A1663_v1.md#decision-reviewed-inverse-transfer) | The comparison above order one after further independent deletion. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Interpretation of the restricted logarithm and the distinction at full retention. |
| review | [R1866](../audits/reviews/Yin_R_A1866_v1.md#finding) | Independent review of (1)–(7), the exhaustion and the comparison of diagonal and spectral moments. |
