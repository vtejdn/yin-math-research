---
author: Yin
---
# Ordering columns by their entry times and comparing their distances with the whole spectrum

Assign a time to each selected column by increasing the parameter of determinantal sampling.
Orthogonalizing in this order gives an orthonormal basis for the closed range.
In expectation, restricting this basis by time gives an explicit function of the output Gram operator.
At every threshold the entropy of the selected columns splits into three nonnegative terms.
In particular the integrated tails for the negative logarithms of the squared column distances and of the positive squared singular values differ by at most \(n\log 2\), even for a divergent logarithm.
There is a corresponding additive comparison for every power of the tail with exponent at least one.

I developed this construction for Yin on 24 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It combines the [distance formula of C1630](Yin_C_A1630_v1.md#distances-without-a-propagation-bound) with [increasing selections](Yin_C_A1642_v1.md#statement) and [inverse moments](Yin_C_A1643_v1.md#stationary-equality-and-the-small-singular-values).

## Statement

### A basis indexed by time

Take a uniformly bounded stationary operator \(T\) over any countable group with \(n\) input and \(m\) output types, given in the original background.
Use the expected summed root trace \(\mathrm t\).
Write
\[
  A=T^*T,\qquad K_x=e^x A(1+e^x A)^{-1},\qquad
  \Psi(x)=\mathrm t\log(1+e^x A),\qquad d(x)=\mathrm t K_x,\qquad
  r=\mathrm t\mathbf1_{(0,\infty)}(A).
\]
Use any jointly stationary increasing column selections \(E(x)\), \(x\in\mathbb R\), with conditional determinantal kernels \(K_x\), for instance those of [C1642](Yin_C_A1642_v1.md#statement) at dimensions \(d(x)\).
Take right limits from rational times.
Let \(E(\infty)\) denote the union over finite times, \(Z_i\) the entry time of site \(i\), equal to \(+\infty\) for omitted sites.
Write \(h(x)\) for the entropy of \(E(x)\) with the original background and independent uniform priorities, including \(h(\infty)\) at the endpoint.

Order the sites of \(E(\infty)\) by increasing time, breaking ties by independent continuous uniform labels.
Let \(w_i\) be the residual of \(T\delta_i\) after orthogonal projection away from the closed span of its predecessors' columns.
Then almost surely all these residuals are nonzero and \(v_i=w_i/\|w_i\|\) are an orthonormal basis of \(\overline{\operatorname{ran}T}\).
For every finite \(x\),
\[
 \mathbb E\left[\left.\sum_{Z_i\le x}v_i v_i^*\ \right|\,
                      \text{original background}\right]
                      =e^x TT^*(1+e^xTT^*)^{-1}.                    \tag{1}
\]
The expectation of projections is weak.
In particular a fixed time almost surely has no entry.

Put \(C_i=-\log\|w_i\|^2\) for \(Z_i<\infty\) and denote by \(\nu\) the measure of mass \(r\) on pairs \((Z,C)\) obtained by taking the sum of the root laws restricted to finite entries.
Let \(\rho\) be the measure of mass \(r\) obtained from the positive spectrum of \(A\) in trace by \(s=-\log t\).
The \(Z\)-marginal equals \(\rho\) convolved with the logistic probability of distribution function \(y\mapsto(1+e^{-y})^{-1}\).
Also
\[
      \int_{Z\le x} e^{C-x}\,d\nu\le n-d(x),\qquad
      \int_{Z>x} e^{x-C}\,d\nu\le d(x).                              \tag{2}
\]

### Entropy and logarithmic tails

For real \(x\) put \(a(x)=\rho((x,\infty))\), \(b(x)=\nu(C>x)\) and
\[
  D(x)=\int_{-\infty}^x(b(t)-a(t))\,dt,\qquad
  W(x)=\int |C-x|\,\mathbf1_{\{\min(C,Z)\le x<\max(C,Z)\}}\,d\nu .
\]
Then all terms in the following identities are finite.
\[
 \begin{split}
      \int_{Z\le x}(C-Z)\,d\nu &= h(x),\\
      \boxed{\quad h(x)=
        \int\log(1+e^{-|x-s|})\,d\rho(s)+D(x)+W(x).\quad}           \tag{3}
 \end{split}
\]
All three terms of the splitting are nonnegative.
Furthermore
\[
              \lim_{x\to\infty}D(x)=h(\infty).
\]
In particular for injective \(T\) this limit is zero.

For every \(\alpha\ge1\) and every \(x\),
\[
  0\le \int_{-\infty}^x \big(b(t)^\alpha-a(t)^\alpha\big)\,dt
                    \le \alpha r^{\alpha-1}n\log2 .                 \tag{4}
\]
The signed integrals have limits as \(x\to\infty\), without an assertion of absolute integrability of the difference.
Thus for each such power, finiteness of the integral over the positive half line is equivalent for the two tails.
So are uniform bounds at fixed dimensions and a common norm bound.
For \(r=0\) read all assertions with empty samples and zero integrals.

## Argument

### Entry times and residual vectors

For \(r>0\), continuity of the one-site probabilities gives the required laws after taking right limits.
Monotone convergence and the strong limits of \(K_x\) at the ends give no entries at \(-\infty\) and the law of \(E(\infty)\) with kernel the support of \(A\), by the finite inclusion probabilities.
The trace of the finite-time selection is \(d(x)\), giving the asserted logistic convolution by spectral calculus.
Continuity also excludes entries at each fixed time by stationarity and countability.

At every rational \(x\) the inverse form of \(E(x) A E(x)\) on \(E(x)\) has finite values on all its coordinate vectors by [C1643](Yin_C_A1643_v1.md#inverse-forms) applied to \(e^{x/2}T\).
For a selected site the reciprocal of its diagonal inverse form equals the squared distance to the closed span of **all** other selected columns.
Indeed minimize \(\|Tz\|^2\) at fixed value one of that coordinate and then optimize over the common scalar multiplier in the supremum for the inverse form.
The resulting distance is positive.
Every site with finite time and all its predecessors occur together by some rational time, proving positivity of \(\|w_i\|\).
These distances and vectors are measurable by exhaustion of countable sets and finite-dimensional projection.

The normalized residuals are orthogonal by the order.
The map sending selected coordinates to these vectors and the remaining coordinates to zero is a covariant partial isometry.
For each fixed cut \(x\) the vectors through \(x\) have closed span of trace dimension \(d(x)\) inside the closed image of \(T E(x)\).
This is also the dimension of that closed image by injectivity on \(E(x)\) from [C1643 (4)](Yin_C_A1643_v1.md#stationary-equality-and-the-small-singular-values).
Equality follows by faithfulness, and (1) follows from C1643 (3) for the scaled operator.
At the final selection the vectors have dimension \(r\), proving completeness.

For the first part of (2) compare each distance through time \(x\) to the distance with all other selected columns at that cut.
The inverse trace bound of C1643 (4) gives the result, with \(e^{-x}\) from scaling.
For later sites the past contains \(E(x)\).
Their squared distances are at most the squared residual norms after projecting away from \(\overline{\operatorname{ran} T E(x)}\).
The trace of these squared norms, including all sites, is \(e^{-x}d(x)\) by C1643 (5).
This gives the second part.

### The three terms

The [injective distance formula C1630 (7)](Yin_C_A1630_v1.md#distances-without-a-propagation-bound) permits the order to depend on the operator.
Use it on the operator with blocks \(T E(x)\) and \(1-E(x)\) stacked vertically.
Give all sites the time order, using labels also on the omissions.
The added orthonormal columns have distance one and are orthogonal to the others.
Every retained column keeps its original past.
Thus by [C1642 (4)](Yin_C_A1642_v1.md#the-entropy-error-and-the-dimension-integral) on columns alone,
\[
           \int_{Z\le x} C\,d\nu
                = -2\mathcal P(T E(x))=x d(x)-\Psi(x)+h(x).
\]
On the other hand \(\int(x-Z)_+\,d\nu=\Psi(x)\), since the integral of the logistic distribution function from \(-\infty\) to \(x-s\) is \(\log(1+e^{x-s})\).
This gives the first identity in (3).

Both \(s\) and \(C\) are bounded below by the negative logarithm of the squared common positive norm bound.
Consequently
\[
           D(x)=\int(x-s)_+\,d\rho(s)-\int(x-C)_+\,d\nu .
\]
This is nonnegative by the [upper spectral comparison in C1630](Yin_C_A1630_v1.md#taking-the-ratio-before-integration), applied as follows.
Restrict to the selected sites with \(C_i<x\) and multiply the corresponding columns by \(e^{x/2}\).
Add orthonormal columns on all other sites in a separate output space.
This stack is injective by [C1632 (2)](Yin_C_A1632_v1.md#a-submatrix-on-the-support-dimension) for the final column selection.
The retained distances have only increased relative to \(e^{x/2}\|w_i\|\), because some predecessors have been removed.
Hence (7) of C1630 gives a logarithm at least \(\tfrac12\int(x-C)_+\,d\nu\).
The positive log contribution is at most \(\tfrac12\int(x-s)_+\,d\rho(s)\), since the restricted output Gram operator is at most \(e^x TT^*\) on the original output and the extra columns contribute zero logarithm.

Now
\[
   \int (x-C)_+\,d\nu
      =\int_{Z\le x}(x-C)\,d\nu+W(x)
      =\Psi(x)-h(x)+W(x).
\]
Since \(\Psi(x)-\int(x-s)_+\,d\rho(s)\) is precisely the first term in the box, this proves the second identity of (3).
By (2) the \(\nu\)-mass on the crossing event in \(W(x)\) with \(|C-x|>t\) is at most \(n e^{-t}\) for \(t\ge0\).
For each \(t\) it tends to zero as \(x\to\infty\), since both coordinates are finite on \(\nu\).
Integration proves \(W(x)\to0\).
The first term also tends to zero by bounded convergence.
The convergence \(h(x)\to h(\infty)\) follows from [C1642 (2)](Yin_C_A1642_v1.md#statement) for the column marginals.
This proves the assertion about \(D\).

### Powers of the two tail functions

At \(\alpha=1\) use \(0\le D(x)\le h(x)\le n\log2\).
For \(\alpha>1\) write
\[
 b^\alpha-a^\alpha=(b-a)q,\qquad
 q(t)=\alpha\int_0^1\big((1-y)a(t)+yb(t)\big)^{\alpha-1}\,dy .
\]
Then \(q\) is nonnegative, nonincreasing and right continuous, with upper bound \(\alpha r^{\alpha-1}\) and limit zero at infinity.
Integration by parts gives the signed integral in (4) as
\[
                q(x)D(x)+\int_{(-\infty,x]}D(t)\,d(-q)(t).
\]
The bounds and convergence follow.
Subtracting the integral through zero gives the stated comparisons on the positive half line.

## Current assessment

[Selected decision](#decision-reviewed-entry-times)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:06 |
| status | open |
| reason | The entry order, inverse comparison, entropy splitting and uniform tail estimates await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Time-indexed basis, weighted crossings, splitting of the entropy and additive estimates for powers of the logarithmic tails. |
| argument | [Argument](#argument) | Inverse forms for early sites, residuals for late sites, two injective stacks and integration by parts. |
| dependency | [C1630](Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Distance formula (7) with dependent order and comparison under restriction. |
| dependency | [C1632](Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | Injectivity on the full selected input. |
| dependency | [C1642](Yin_C_A1642_v1.md#decision-reviewed-increasing-minors) | Increasing law, entropy identity for selected columns and continuity. |
| dependency | [C1643](Yin_C_A1643_v1.md#decision-reviewed-inverse-moments) | Inverse forms, mean selected range projection and residual trace. |

### Decision reviewed-entry-times

| Field | Value |
| --- | --- |
| date | 2026-12-24T12:09 |
| status | proved |
| reason | I accept the proof after independent inspection of the time cuts, the normalized basis, the two injective stacks and both endpoint comparisons including divergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Time-indexed basis, weighted crossings, splitting of the entropy and additive estimates for powers of the logarithmic tails. |
| argument | [Argument](#argument) | Inverse forms for early sites, residuals for late sites, two injective stacks and integration by parts. |
| dependency | [C1630](Yin_C_A1630_v1.md#decision-reviewed-support-ratio) | Distance formula (7) with dependent order and comparison under restriction. |
| dependency | [C1632](Yin_C_A1632_v1.md#decision-reviewed-exact-rank-sampling) | Injectivity on the full selected input. |
| dependency | [C1642](Yin_C_A1642_v1.md#decision-reviewed-increasing-minors) | Increasing law, entropy identity for selected columns and continuity. |
| dependency | [C1643](Yin_C_A1643_v1.md#decision-reviewed-inverse-moments) | Inverse forms, mean selected range projection and residual trace. |
| review | [R1609](../audits/reviews/Yin_R_A1609_v1.md#finding) | Independent inspection of the entire statement and argument, all direct interfaces and the signed tail integrals. |
