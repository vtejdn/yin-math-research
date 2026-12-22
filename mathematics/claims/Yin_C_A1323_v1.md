---
author: Yin
---

# Products of integral binomials and an exact bound on the size of the multiplier

Fix one column \(b\) and a matrix \(B\) of other columns.
We test the distance of a right multiple of \(b\) from the range of \(B\).
The multiplier is the squared modulus of a product of integral binomials divided by a power of one integer \(M\).
The range correction needs only denominator \(M\).
For a prescribed cap on the squared coefficient norm of the multiplier we compute the exact infimum by a scalar maximization.
In particular when the projected column is injective, a fixed trial cannot save a fixed power of the size of the multiplier as that size tends to infinity, even if the determinant vanishes.

I developed this arithmetic form of the [one-column test](Yin_C_A1322_v1.md#statement) on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S25](../strategies/Yin_S_A0025.md#route).
It separates the size of the scalar product in the actual group ring from the number of its factors.
Compare the two norms and prefix bounds for matrices over a free extension in [C1320](Yin_C_A1320_v1.md#statement).

## Statement

### Arithmetic trials

Let \(G\ne\{e\}\) be any torsion-free discrete group.
Take \(b\in(\mathbb ZG)^k\) and \(B\in M_{k,r}(\mathbb ZG)\), allowing \(r=0\).
Let \(p\) project onto the closure of the range of \(B\) in the left regular representation, and let
\[
             y=(I-p)b,\qquad T=y^* y,\qquad
             D(t)=\exp(\tau\log(T+t))\quad(t\ge0),
\]
with the group trace \(\tau\), counting the kernel at zero.
Use \(\|\cdot\|_2^2\) for the sum of squares of the absolute values of all coefficients, or the corresponding trace norm squared in \(L^2\).

Take integers \(M\ge2,\ L\ge1\) and set
\[
     u=\prod_{i=1}^L (M+\sigma_i g_i),\qquad
       v=M^{-2L}u^*u,\qquad
       x=b\,u^*u+M^{2L-1}B c,                                     \tag{1}
\]
where \(\sigma_i=\pm1,\ g_i\in G\setminus\{e\},\ c\in(\mathbb ZG)^r\).
Thus \(x\equiv b\bmod M\), and \(x\equiv b\,u^*u\bmod M^{2L-1}\).
We normalize \(x\) by \(M^{2L}\).

For \(H>1\) the following formulas hold, including their limiting interpretation at \(H=\infty\) with no cap:
\[
 \begin{split}
    \inf_{(1)}\left\{M^{-4L}\|x\|_2^2+t\|v\|_2^2\right\}
             &=D(t) \qquad(t\ge0),\\
    \inf_{(1),\ \|v\|_2^2\le H} M^{-4L}\|x\|_2^2
             &=\sup_{t\ge0}\big(D(t)-Ht\big)\qquad(1<H<\infty),\\
    \inf_{(1)} M^{-4L}\|x\|_2^2&=D(0).                              \tag{2}
 \end{split}
\]
All infima are approached with arbitrarily large \(M\), even within **any** prescribed unbounded set of integers.
More precisely, for each fixed test, cap or penalty, and positive accuracy, every sufficiently large \(M\) permits that accuracy with a fixed ordered nonempty list of signed group elements repeated \(\lfloor M/d\rfloor\) times, for some fixed positive integer \(d\).
The list and \(d\) can depend on the accuracy.
The corrections \(c/M\) may use a fixed finite set of labels for that accuracy.

### The two determinant questions

Use \(b=b_j,\ B=B_j\) from [C1322](Yin_C_A1322_v1.md#initial-data-and-one-move) at a rectangular integral matrix \(A\) of width \(n\), with either choice there when \(A\) is injective.
Then \(T\) is injective for every \(j\), without an integrality hypothesis on ranks.
The product of the \(n\) uncapped infima in (2) is \(\exp(2\mathcal P_G(A))\).
Thus the two failures asked about in A0006 are equivalent, respectively, to
\[
                        \frac{\|x\|_2}{M^{2L}}\longrightarrow 0       \tag{3}
\]
for a fixed column trial of one matrix or of one fixed template across a family, with \(M\) tending to infinity in any given unbounded set.
In the family statement the ambient groups may vary, with fixed word labels for \(A\), and (1) is chosen in each group.
The trivial group can be discarded in these failure tests since integral matrices there have nonnegative omitted-zero logarithm by the sum of squares of minors of maximal rank, taking the empty minor in rank zero.

For general \(b,B\) with injective \(T\), any sequence satisfying (3) at that fixed input necessarily has
\[
     \|v\|_2\to\infty,\qquad
     \log\left(\frac{M^{2L}}{\|x\|_2}\right)
               =o(\log\|v\|_2)=o(L/M).                             \tag{4}
\]
The two little-oh assertions refer to the logarithm on the left.
They hold also over a family with bounded \(\|b\|\) when
\[
                     \sup \tau\mathbf1_{[0,s]}(T)\to0
                                      \qquad(s\downarrow0).         \tag{5}
\]
Conversely, if a sequence as in (3) has savings at least \(\eta\log\|v\|_2\) in (4) for a fixed \(\eta>0\), then over that sequence
\[
        \lim_{s\downarrow0}\sup \tau\mathbf1_{[0,s]}(T)
                                   \ \ge\ \frac{\eta}{1+\eta}        \tag{6}
\]
under the same norm bound.
Here the savings mean the logarithm on the left, taken to be \(+\infty\) if \(x=0\).
No assertion of (5) for arbitrary torsion-free markings is made.

## Argument

### The penalized formula

The congruences follow since \(u\bmod M\) is a signed group element.
Each \(1+\sigma_i g_i/M\) has determinant one by [C1321](Yin_C_A1321_v1.md#each-individual-step), using the convergent logarithm series for the whole interval \(|1/M|<1\).
Thus the positive invertible \(v\) also has determinant one.
Write \(a=c/M\).
Projection away from \(p\) and Jensen give
\[
 \begin{split}
       M^{-4L}\|x\|_2^2+t\|v\|_2^2
             &=\|b v+B a\|_2^2+t\|v\|_2^2\\
             &\ge\tau(v(T+t)v)\ge D(t).                            \tag{7}
 \end{split}
\]
Use [bounded determinant multiplication](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) at \(t>0\) and let \(t\downarrow0\) for the endpoint.
We use [tracial spectral calculus](../audits/literature/AP18/readme.md#central-spectral-variables) throughout.

At \(t>0\) the last inequality in (7) is equality for the bounded positive invertible multiplier
\[
                       v_t=\sqrt{D(t)}(T+t)^{-1/2}.                 \tag{8}
\]
It is real in the group basis, and \(\tau\log v_t=0\).
The operator \(p\) acts on coefficient vectors as projection onto the closure of the span of the right translates of the columns of \(B\).
Thus \(-p b v_t\) can be approximated in trace \(L^2\) by \(B a_0\) with finitely supported real coefficients in \(a_0\).
Real coefficients suffice by taking real parts.
Rounding \(M a_0\) to integers on that support gives \(B c/M\to B a_0\).
It remains to approximate \(v_t\) in trace \(L^2\) by the multipliers in (1), which suffices since \(b\) is bounded.

In fact let \(v_0'\) be any bounded positive invertible real multiplier with \(\tau\log v_0'=0\).
Approximate \(\tfrac12\log v_0'\) in trace \(L^2\) by uniformly bounded selfadjoints \(a'\in\mathbb QG\) of trace zero.
As in [C1321 (8)](Yin_C_A1321_v1.md#comparison-in-the-trace-hilbert-space), take a real selfadjoint Fourier sum, clip it to a fixed interval containing the spectrum of the target and approximate the clip by a polynomial.
Subtract the trace, and approximate the remaining finitely many coefficients by rationals keeping the adjoint pairs equal.
This works for any group since only finite sets of coefficients are needed.
Uniform operator bounds give \(e^{2a'}\to v_0'\) in trace \(L^2\) by telescoping powers and the exponential series.

For a fixed such \(a'\) write
\[
                      d a'=\sum_{i=1}^{k'}\sigma_i g_i
\]
with a positive integer denominator \(d\), repetitions allowed, and all \(g_i\ne e\).
Use two cancelling signs at any nonidentity element for zero.
The normalized product for this list is \(I+d a'/M+O(M^{-2})\) in operator norm.
Repeating it \(\lfloor M/d\rfloor\) times yields \(M^{-L}u\to e^{a'}\) in norm, by comparison at each step with \(e^{d a'/M}\) and telescoping over \(O(M)\) steps.
Hence \(v\to e^{2a'}\).
This gives the first equality in (2) with the stated approximations for \(t>0\).
For \(t=0\) first take \(t>0\) small using \(D(t)\downarrow D(0)\), and omit the nonnegative penalty.

### The exact cap

For \(t>0\) direct differentiation gives
\[
           D'(t)=D(t)\tau((T+t)^{-1})=\|v_t\|_2^2,\qquad
           D''(t)=D(t)\left(\tau((T+t)^{-1})^2
                                    -\tau((T+t)^{-2})\right)\le0 .
\]
We have \(D'(t)\to1\) at infinity by dividing (8) through by the scalar scale.
Unless \(T\) is scalar, Cauchy–Schwarz is strict by faithfulness, so \(D'\) decreases strictly.

Given \(H>1\), the lower bound in the cap formula follows from (7).
If \(D'(0+)>H\), there is a unique \(t_*>0\) with \(D'(t_*)=H\), giving the maximum.
Use \(t>t_*\) tending to \(t_*\), so the strict cap permits the approximations to \(v_t\) and to the range correction.
The first term alone in (7) on these approximations can be made arbitrarily close to \(D(t)-tD'(t)\), which tends to the required maximum.
If \(D'(0+)\le H\), the maximum is \(D(0)\).
This time take \(t\downarrow0\).
The cap remains strict at each positive \(t\), also for scalar \(T\) since \(H>1\).
Thus the same approximation works.
The infinite-cap limit follows by increasing the cap to include each finite trial.

### Columns and rates

For the data of C1322, [its projections and triangular product](Yin_C_A1322_v1.md#projection-away-from-fixed-columns) give the injectivity and the product formula directly.
The individual \(D(0)\) are bounded above in fixed templates by \(\|b_j\|_2^2\).
A product of a fixed number of bounded nonnegative terms can approach zero only if one term does along a subsequence, and conversely.
This proves the two equivalences with (3), including the assertion on \(M\).

For (6) put \(\alpha=\lim_{s\downarrow0}\sup\tau\mathbf1_{[0,s]}(T)\).
If \(\alpha<\eta/(1+\eta)\), choose \(\alpha<\beta<\eta/(1+\eta)\).
Fix \(s_0\in(0,1)\) with mass through \(s_0\) at most \(\beta\) throughout.
Then
\[
                       D(t)\ge s_0 t^\beta\qquad (0<t<1)
\]
by integrating \(\log(T+t)\) on that cut and its complement.

Use \(t=(s_0/(2\|v\|_2^2))^{1/(1-\beta)}\), which is less than one by Jensen and the determinant of \(v\).
Equation (7) now gives
\[
           M^{-2L}\|x\|_2\ \ge\
                (s_0/2)^{1/(2(1-\beta))}
                        \|v\|_2^{-\beta/(1-\beta)} .                 \tag{9}
\]
Hence (3) forces \(\|v\|_2\to\infty\), and the ratio of logarithms has upper limit strictly less than \(\eta\).
This contradiction proves (6).
When \(\alpha=0\) the argument works for every \(\eta>0\), and \(\log\|v\|_2\le2 L\log(1+1/M)\le2L/M\).
This proves (4), also for a single injective \(T\) since the spectral measure is finite.
In particular (3) in that case requires \(L/M\to\infty\), even though at each **fixed** accuracy only bounded \(L/M\) is needed.

## Current assessment

[Selected decision](#decision-reviewed-binomial-products)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T22:39 |
| status | open |
| reason | The integral product test, cap and rates await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(6), congruences, repeated lists, fixed and varying groups and the injective interpretation. |
| argument | [Argument](#argument) | Equations (7)–(9), rational approximation, cap endpoints and logarithmic rates. |
| dependency | [C1321 update](Yin_C_A1321_v1.md#each-individual-step) | Determinant of a binomial from the real part of the logarithm series. |
| dependency | [C1321 approximation](Yin_C_A1321_v1.md#comparison-in-the-trace-hilbert-space) | The clipping argument of (8) for one scalar, using finite sets here. |
| dependency | [C1322](Yin_C_A1322_v1.md#projection-away-from-fixed-columns) | Corrected and injective data, injectivity on a column, product (6). |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplication for bounded invertibles in positive regularization. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Functional calculus, spectral measures and projection on a closed range. |

### Decision reviewed-binomial-products

| Field | Value |
| --- | --- |
| date | 2026-12-22T22:43 |
| status | proved |
| reason | The multiplier has determinant one at every finite stage. The squared coefficient bound is reached by approximating the positive multiplier from the strict side of the cap. R1276 confirms the approximations, rates and precise scope of projected injectivity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Equations (1)–(6), congruences, repeated lists, fixed and varying groups and the injective interpretation. |
| argument | [Argument](#argument) | Equations (7)–(9), rational approximation, cap endpoints and logarithmic rates. |
| dependency | [C1321 update](Yin_C_A1321_v1.md#each-individual-step) | Determinant of a binomial from the real part of the logarithm series. |
| dependency | [C1321 approximation](Yin_C_A1321_v1.md#comparison-in-the-trace-hilbert-space) | The clipping argument of (8) for one scalar, using finite sets here. |
| dependency | [C1322](Yin_C_A1322_v1.md#projection-away-from-fixed-columns) | Corrected and injective data, injectivity on a column, product (6). |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Multiplication for bounded invertibles in positive regularization. |
| dependency | [AP18](../audits/literature/AP18/readme.md#central-spectral-variables) | Functional calculus, spectral measures and projection on a closed range. |
| review | [R1276](../audits/reviews/Yin_R_A1276_v1.md#finding) | Independent check of every formula, including the introductory clarification of the projected-column hypothesis. |
