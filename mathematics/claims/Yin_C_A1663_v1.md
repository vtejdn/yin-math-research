---
author: Yin
---
# From moments of inverse diagonals to inverse trace moments by further independent erasure

Taking a power of an inverse diagonal need not measure the corresponding power of the inverse operator.
Under independent sampling the two moment tests have exactly the same retention threshold.
A differential inequality for the trace moment gives explicit bounds at any strictly smaller retention probability.

I obtained the estimates for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The comparison uses only stationarity and positivity.
In particular it allows the underlying operator to be random.

## Statement

Let \(K\) be a uniformly bounded positive operator on \(G\times\{1,\ldots,n\}\) for a countable group \(G\), possibly random with stationary law under simultaneous right translations.
Let \(Y_x\) use independent Bernoulli bits of probability \(x>0\), independent also of \(K\).
Write
\[
      A_x=Y_x K Y_x|_{Y_x},\qquad
      H_x(s)=Y_x(A_x+sI_{Y_x})^{-1}Y_x \qquad(s>0),
\]
with zero extension and the [stationary trace](Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) \(\mathrm t\) given by the expected sum over the \(n\) root sites.
For \(p>0\), let
\[
       F_p(x)=\lim_{s\downarrow0}\mathrm t(H_x(s)^p),\qquad
       M_p(x)=\lim_{s\downarrow0}\mathrm t((\operatorname{diag} H_x(s))^p).
\]
These increasing limits count the kernel in taking negative powers on the selected domain.
The estimates also hold at each common positive shift with the same notation for the two shifted moments.

For \(0<x<y\le1\) we have
\[
 \begin{array}{ll}
  p>1:&
    \displaystyle M_p(x)\ \le\ F_p(x)\ \le\
       \frac{x}{y}\left(1-(x/y)^{1/(p-1)}\right)^{1-p} M_p(y),\\[5pt]
  p=1:& M_p(x)=F_p(x),\\[3pt]
  0<p<1:&
    \displaystyle F_p(x)\ \le\ M_p(x)\ \le\
                   \frac{x}{y-x}\big(F_p(y)-F_p(x)\big).
 \end{array}                                                       \tag{1}
\]
In the last line use just \(F_p(y)\) in place of the difference if \(F_p(y)=\infty\).
In particular the suprema of probabilities with finite \(F_p\) and finite \(M_p\) agree for each order, with zero used for an empty set.

## Argument

### Coupling and deleting a thin set

Work first at a fixed shift \(s>0\), suppressing it in the notation.
On their supports all the inverses are between the same scalar bounds \(0<c\le C<\infty\).
Let \(0<t\le1\), and first sample \(Y_t\), writing \(H=H_t\) and \(D=\operatorname{diag} H\).
Delete from it an independent fraction \(z\in(0,1)\) of the sites.
Write \(E\) for the diagonal of the deleted sites, \(J=Y_t-E\), and \(H'=H_{(1-z)t}\) for the inverse on \(J\).
Then
\[
                  H'=H-H E(E H E|_E)^{-1} E H.                      \tag{2}
\]
Indeed the right side is supported on \(J\) and applying the \(J\)-compression of \(K+sI\) to it gives \(J\), by multiplication in \(Y_t\).
This also proves \(H'\le H\).
Hence \(M_p(t)/t\) is nondecreasing since, conditional on \(H,Y_t\), each retained coordinate of \(H'\) has diagonal at most that of \(H\) and has survival probability \(1-z\).

The rank of \(H-H'\) is at most \(\mathrm t(E)=ntz\), by factorization.
Thus \(F_p\) is nondecreasing and Lipschitz with constant \(n C^p\).
Indeed the upper spectral counts of \(H,H'\) at each positive threshold are ordered by positivity and differ by at most \(\mathrm t(E)\), by intersecting the larger high spectral subspace with the kernel of the difference and comparing to the smaller high spectral subspace.
Integrating the counts for the \(p\)-th powers gives the estimate.

Independent thinning also gives
\[
           \|E(H-D)E\|_2^2=z^2\|H-D\|_2^2,\qquad
           \|E\|_2=\sqrt{ntz},                                     \tag{3}
\]
where \(\|U\|_2^2=\mathrm t(U^*U)\).
The off-diagonal entries before thinning are supported on \(Y_t\) and each survives with probability \(z^2\).
Consequently replacing \(EHE|_E\) by \(EDE|_E\) in its inverse incurs a trace norm error \(O(z^{3/2})\).
Use the inverse difference formula with the common lower bound, then Cauchy–Schwarz with \(E\).
The same error bound holds for replacing it in the trace of a fixed positive power.
Indeed for positive operators \(B_0,B_1\) on this corner with spectra in \([c,C]\), the derivative of \(\mathrm t(B_\lambda^p)\) along their affine segment is \(p\mathrm t(B_\lambda^{p-1}(B_1-B_0))\).
This follows first by cyclicity for polynomials and then by uniform approximation of the scalar derivative followed by integration.
The derivative is bounded by a fixed multiple of the trace norm difference.

### Powers above one

Let \(p>1\).
We have
\[
          \mathrm t((H')^p)\le\mathrm t(H^{p-1}H').
\]
For \(1<p<2\) use monotonicity of the power \(p-1\), the [Löwner–Heinz inequality](../audits/literature/Fur10/readme.md#unaudited-discovery-overview).
This follows by integrating the monotone functions \(u/(a+u)\) against \(a^{p-2}da\) on \((0,\infty)\) and dividing by the value at \(u=1\), using the order reversal of inversion.
For \(p\ge2\) take a spectral slice \(B\) of \(H'\) in \([l,l+\eta]\) of positive trace.
The state \(\mathrm t(B\,\cdot\,)/\mathrm t(B)\) gives \(H\) mean at least \(l\) and thus \(H^{p-1}\) mean at least \(l^{p-1}\) by scalar Jensen.
Since \(H'B\ge lB\), this slice contributes at least \(l^p\mathrm t(B)\) to the right side.
Partitioning and sending the mesh to zero gives the inequality.

Consequently (2) and (3) give
\[
 \begin{split}
      F_p(t)-F_p((1-z)t)
         &\ge\mathrm t\!\left(EH^{p+1}E(EHE|_E)^{-1}\right)\\
         &= z\,\mathrm t\!\left((\operatorname{diag} H^{p+1})D^{-1}\right)
                                                   +O(z^{3/2}).
 \end{split}
\]
Here \(D^{-1}\) is zero off \(Y_t\).
For the second line we replaced the inverse by that of \(EDE|_E\), then averaged the independent deletion variable.
At almost every \(t\), division by \(z\) and passage to the limit give
\[
             t F_p'(t)\ge \mathrm t((\operatorname{diag}H^{p+1})D^{-1})
                        \ge F_p(t)^{p/(p-1)} M_p(t)^{-1/(p-1)}.     \tag{4}
\]
Indeed scalar Hölder interpolation at each selected coordinate gives
\[
          (H^p)_{ii}\le H_{ii}^{1/p} (H^{p+1})_{ii}^{(p-1)/p}
                      = H_{ii}\big((H^{p+1})_{ii}/H_{ii}\big)^{(p-1)/p}.
\]
Apply Hölder once more to the expected sums.

Put \(a=1/(p-1)\) and on \([x,y]\) use \(M_p(t)\le t M_p(y)/y\).
Integrating the inequality for the derivative of \(-F_p^{-a}\) in (4) yields
\[
          F_p(x)^{-a}\ge F_p(y)^{-a}
                        +(y/M_p(y))^a(x^{-a}-y^{-a}).
\]
Dropping the first term on the right gives the desired bound.

### Powers below one

For \(0<p<1\) use the positive multiple of
\[
                       \int_0^\infty \log(1+u/a)a^{p-1}\,da
\]
that equals \(u^p\), by scaling and integrability at both ends.
On \(Y_t\) the trace logarithm of \(I+H/a\) is at least the sum of those for \(I_E+EHE|_E/a\) and \(I_J+H'|_J/a\).
Indeed the Schur complement after eliminating \(E\) is at least the latter operator by (2), since \(EHE|_E+aI_E\) has smaller inverse than \(EHE|_E\).
Use [the triangular formula](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization), [multiplicativity](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) and monotonicity of the trace logarithm, the latter by upper spectral counts.
Integrating the logarithmic inequality gives
\[
          F_p(t)-F_p((1-z)t)\ge\mathrm t((EHE)^p)
                                     =z M_p(t)+O(z^{3/2})
\]
by (3).
Thus \(t F_p'(t)\ge M_p(t)\) almost everywhere.
Integrating from \(x\) to \(y\) with \(M_p(t)/t\ge M_p(x)/x\) proves the last upper bound in (1).

The remaining comparisons are scalar Jensen on each coordinate spectral measure, with equality at \(p=1\).
Sending \(s\downarrow0\) gives the assertions by monotone convergence, using the weaker upper bound without subtraction in the infinite case.
The equality of thresholds follows by decreasing the retention probability arbitrarily little in the comparison that needs two distinct probabilities.

## Current assessment

[Selected decision](#decision-reviewed-inverse-transfer)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:01 |
| status | open |
| reason | The derivative inequalities, corner estimates and constants await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided comparison of inverse trace and inverse diagonal moments across retention probabilities at every positive order, with or without a spectral shift. |
| argument | [Argument](#argument) | Thin a mask by an independent small amount, use the inverse compression formula, estimate off-diagonal error in trace norm and integrate differential inequalities on the two ranges of powers. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Traces on stationary fields. |
| dependency | [HS07 U1](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Trace logarithm of the triangular shears in Schur elimination. |
| dependency | [FK52 U1](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity on each invertible bounded factor in the corner. |

### Decision reviewed-inverse-transfer

| Field | Value |
| --- | --- |
| date | 2026-12-24T13:06 |
| status | proved |
| reason | I accept the proof after independent inspection of the deletion formula, the trace errors and both differential inequalities. I clarified the state used on a spectral slice and named the order comparison proved in the argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Two-sided comparison of inverse trace and inverse diagonal moments across retention probabilities at every positive order, with or without a spectral shift. |
| argument | [Argument](#argument) | Thin a mask by an independent small amount, use the inverse compression formula, estimate off-diagonal error in trace norm and integrate differential inequalities on the two ranges of powers. |
| dependency | [C1414](Yin_C_A1414_v1.md#decision-reviewed-random-past) | Traces on stationary fields. |
| dependency | [HS07 U1](../audits/literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Trace logarithm of the triangular shears in Schur elimination. |
| dependency | [FK52 U1](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplicativity on each invertible bounded factor in the corner. |
| review | [R1623](../audits/reviews/Yin_R_A1623_v1.md#finding) | Full independent check including boundary cases, the stationary trace, powers on both sides of one and attribution. |
