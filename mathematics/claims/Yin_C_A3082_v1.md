---
author: Yin
---

# Comparing every scale parameter at once by one polynomial column

For Yin on A0006 v2 along S49, I sought on 2 January 2027 UTC a norm estimate for the actual zero-input comparison in C3080 when all choices of the integer parameter must be respected.
The optimum grows exponentially with a universal base.
The factor left after dividing by this exponential still detects the logarithmic moments.
A single explicit polynomial gives the correct size of the optimum up to constants.

## Statement

Let \(0\ne B\in M_k(\mathbb ZG)\) on any discrete group have total absolute coefficient sum at most \(b\), with \(k,b\ge1\) integers.
Use the preparation of C3080 with the following fixed choices.
Pad \(B\) by a zero square block to size \(h-1\), where \(h=k+1+16b^2\), and take \(d_i=2i-1\) for \(1\le i\le h\).
Use \(X_B,D_B=X_B X_B^*\) for the resulting matrices, \(X_0,D_0\) for the same preparation of zero.
Write \(\mathrm t\) for the summed regular trace, \(\|\cdot\|_2\) for its Hilbert norm and \(\mu_{|B|}\) for the summed singular law, as for C3080.

For an integer \(n\ge1\) let \(M_n(B)\) be the least operator norm of a single real linear map of the coefficient Hilbert space taking
\[
           D_0^j X_0\longmapsto D_B^j X_B \qquad(0\le j<n).               \tag{1}
\]
Only the indicated action is required, with neither integrality nor an inverse constraint.
For dyadic \(n=2^l\) this is exactly the constraint of sending \(Z_l(0;m)\) to \(Z_l(B;m)\) of C3080 for every admissible \(m\), or for **any** \(n\) distinct admissible \(m\)'s.
It then also handles all earlier columns and all the corresponding tensor tests through this column.

Let \(\rho=(3+\sqrt5)/2\).
Use the Chebyshev polynomial \(T_j(\cos\theta)=\cos(j\theta)\) and put
\[
        Q_n(x)=T_{n-1}((3h-x)/(2h)),\qquad
        F_a(B)=\int_{(0,\infty)}\min(a^3 s^2,1/s)\,d\mu_{|B|}(s).
\]
There are effective comparison constants depending only on \(k,b\) such that
\[
   \boxed{\quad M_n(B)^2
     \asymp \frac{\|Q_n(D_B) X_B\|_2^2}{\|Q_n(D_0) X_0\|_2^2}
     \asymp \rho^{2n} n^{-3/2} F_{\sqrt n}(B).\quad}                     \tag{2}
\]
In particular \(M_n(B)^{1/n}\to\rho\) uniformly over all admissible \(G,B\) for each fixed \(k,b\).
The rate alone is the same at finite and infinite omitted logarithmic loss when both occur.

With \(n=4^r\) in the series, the following comparisons hold with constants also depending on \(q>0\).
\[
 \begin{split}
      \sup_{n\ge1} n^{3/2}\rho^{-2n}M_n(B)^2
        &\asymp\int_{(0,\infty)} s^{-1}\,d\mu_{|B|}(s),\\
      \sum_{r\ge0}(1+r)^q\,n\rho^{-2n} M_n(B)^2
        &\asymp 1+J_q(B).                                               \tag{3}
 \end{split}
\]
Here the supremum can use all integers \(n\) or only the specified powers of four.
In the series one may likewise sum over all powers of two with the weight \((1+\log_2 n)^q\) in place of \((1+r)^q\).
Thus the second line at \(q=1\) tests both A0006 assertions with effective transfers, on any given group or class, at the original budgets.
The zero input needs no test.
No bound on the resulting series for arbitrary torsion-free groups is asserted.

## Argument

### Polynomial action and the reference law

C3080 gives independence of the columns in (1) by their separate highest coordinates.
The minimum is the norm on their span, attained by extension by zero.
Its square is the supremum for nonzero real polynomials \(P\) of degree below \(n\) of the ratio
\[
          \frac{\mathrm t\,D_B |P(D_B)|^2}
               {\mathrm t\,D_0 |P(D_0)|^2}.                            \tag{4}
\]
This follows by cyclicity.
In the recursion of C3080, \(P_n(t)\) at dyadic sizes has the form
\(\sum_{j=0}^{n-1}(-1)^j c_j m^{n-1-j}t^j\) with all \(c_j>0\).
Indeed the two terms in \(4m^n P_n-tP_n^2\) have agreeing signs wherever they overlap and together cover the next range.
Interpolation in \(m\) at any \(n\) distinct values proves the equivalent constraints.
All earlier polynomials also have degree below \(n\), proving the simultaneous assertion.

The only positive spectral value of \(D_0\) in each central fiber has multiplicity one and is
\[
           S(\theta)=h+4\sum_{i=1}^h\sin^2(d_i\theta).
\]
The odd integers \(d_i\) give \(S(0)=h,\ S(\pi/2)=5h\).
By Cauchy–Schwarz
\[
             |S'(\theta)|\le 2d_h\sqrt{(S(\theta)-h)(5h-S(\theta))}.
\]
It follows that \(\arccos((3h-S(\theta))/(2h))\) is \(2d_h\)-Lipschitz on the quarter circle.
Indeed its derivative has this bound away from the endpoints of its range, and the exceptional points are finite by the nonconstant trigonometric polynomial.
It covers \([0,\pi]\).
The length of the preimage of a measurable interval is therefore at least its length divided by \(2d_h\), by the Lipschitz bound.
This gives the same lower measure comparison for all nonnegative continuous tests by interval approximation.
Expand
\[
                P(x)=\sum_{j<n}a_j T_j((3h-x)/(2h)).
\]
Orthogonality of the cosines on \([0,\pi]\) now yields
\[
        \mathrm t D_0|P(D_0)|^2\ge c\sum_{j<n}|a_j|^2
\]
with \(c>0\) depending only on \(h\).
For \(P=Q_n\) the denominator is also at most \(5h\).

### Control outside the reference interval

All eigenvalue parameters \(x\) of \(D_B\) lie in \([0,5h+4b^2]\subset[0,21h/4]\).
Indeed the added positive term in the upper block of \(D_0\) is \(|1-v|^2 BB^*\) with the fixed padding.
For \(0\le x\le h/2\) put \(a(x)=\operatorname{arcosh}((3h-x)/(2h))\).
Then \(a(0)=\log\rho\), \(a(h/2)>0\) and \(a(0)-a(x)\) is bounded above and below by positive multiples of \(x\) by differentiation.
Use \(T_j(\cosh u)=\cosh(ju)\) as in C1755.
With the denominator of (4) normalized to one, Cauchy–Schwarz and the preceding coefficient bound give
\[
  |P(x)|^2\le C\sum_{j<n}\exp(2j a(x))\le C'\rho^{2n}e^{-c' n x}.
\]
In the opposite direction
\[
                     |Q_n(x)|^2\ge c''\rho^{2n}e^{-C'' n x}
\]
by just the last term and the lower bound \(\cosh u\ge e^u/2\).
On \(h/2\le x\le21h/4\) the absolute value of the affine argument is at most \(5/4\).
The cosine formula on \([-1,1]\), parity and the hyperbolic formula outside that interval bound all terms by \(\exp(j a(h/2))\).
The resulting geometric sum still gives the stated upper estimate on this whole interval after decreasing \(c'>0\), since \(a(h/2)<\log\rho\).

### The mass left after removing the exponential

For every fixed \(c>0\) we claim
\[
 \mathrm t D_B e^{-cnD_B}\mathbf1_{[0,h/2]}(D_B)
      \asymp \mathrm t D_B e^{-cnD_B}
      \asymp n^{-3/2} F_{\sqrt n}(B),                                 \tag{5}
\]
where the constants may also depend on \(c\).
Condition on both auxiliary circle variables as in C3080.
Write \(t=|1-v|\).
The singular values of \(X_B\) in decreasing order compare within the factor \(C_0=1+3\sqrt h\) to \(ts\) for the singular law of \(B\) with padding and to the one extra singular value one, all sorted together.
This follows in each fiber by the multiplier and inverse bounds of C3013 and the singular count comparison of C2206.
The decreasing quantiles give paired values, so the squares \(x\) compare within \(C_0^2\) to the corresponding squares \(y\).
In particular
\[
      C_0^{-2} y e^{-cn C_0^2 y}
               \le x e^{-cnx}\le C_0^2 y e^{-cn y/C_0^2}.
\]
Zero values contribute zero.

For \(s>0\) and \(y=t^2s^2\), the lower estimate integrated over
\[
                 0<t\le c_0\min(1,1/(\sqrt n\,s)),
                \qquad 0<c_0\le\min(1,\sqrt{h/2}/C_0)
\]
is at least a constant times \(\min(s^2,n^{-3/2}/s)\), with \(x\le h/2\) throughout.
Indeed \(ny\le c_0^2\) there and the density of \(t\) is \(1/(\pi\sqrt{1-t^2/4})\).
For the upper estimate the same order suffices on the full \(t\) interval.
When \(\sqrt n\,s\le1\) use \(t\le2\).
Otherwise on \((0,1)\) use the bounded density and integrate after substitution \(u=\sqrt n\,s t\), bounding by a constant times \(n^{-3/2}/s\) using \(\int_0^\infty u^2 e^{-c u^2/C_0^2}\,du<\infty\).
On \([1,2)\) use the unit mass bound and \(s^2 e^{-cn s^2/C_0^2}\le C n^{-3/2}/s\).
The extra value \(y=1\) costs at most \(C e^{-cn/C_0^2}\), absorbed in the right side of (5) since \(F_{\sqrt n}(B)\ge b^{-3}\mathrm t B^*B\ge b^{-3}\).
This proves (5).

Substitute the upper polynomial bound and the lower bound for \(Q_n\) into (4) using (5).
This gives (2) with effective constants, since all the integrals and extrema used above have elementary numerical bounds.
The root limit follows from
\(b^{-3}\le F_{\sqrt n}(B)\le k\sqrt n\).

### The series

Monotone convergence in \(F_{\sqrt n}\) gives the supremum comparison.
For the second line of (3) the summands compare with
\(2^{-r}(1+r)^q F_{2^r}(B)\).
For \(s\le1\) split at the first \(r\) with \(2^r s\ge1\).
Through the lower range the terms with the minimum taken inside the integral increase at least geometrically.
At this first index they are comparable to \((1+\log(1/s))^q\), and the rest costs a factor at most \(\sum_{j\ge0}2^{-j}(1+j)^q\) times this first upper-range term.
For \(1<s\le b\) the sum is comparable to one with constants depending on \(b,q\).
Nonnegative integration gives the result since the total positive mass lies between \(b^{-2}\) and \(k\).
The extra terms at \(n=2\cdot4^r\) are bounded by a fixed multiple of those at \(4^r\), since \(F_{\sqrt2 a}\le2^{3/2} F_a\).
The weights at \(4^r\) change by at most \(2^q\) on replacing \(r\) by \(\log_2 n\).
At order one all these bounds are effective and the positive log integral of \(B\) is at most \(k\log b\), giving the two determinant comparisons.

## Current assessment

[Selected decision](#decision-reviewed-exterior-comparison)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T11:40 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform exponential base and sharp factor for all parameter changes at once, one polynomial column and the inverse and logarithmic tests. |
| argument | [Argument](#argument) | Interpolation in the scale, the angle law on the zero input, exterior Chebyshev estimates, product with an independent circle and summation. |
| dependency | [C3080](Yin_C_A3080_v1.md#decision-reviewed-two-points) | Columns, integer parameters, leading heights, admissible scales and tensors. |
| dependency | [C3013](Yin_C_A3013_v1.md#decision-reviewed-compatible-integral-bases) | Single column preparation and uniform invertible multiplier. |
| dependency | [C2206](Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Comparison in decreasing singular order through a boundedly invertible multiplier. |
| dependency | [C1755](Yin_C_A1755_v1.md#decision-reviewed-sharp-moments) | Chebyshev polynomials on and outside the reference interval. |
| support | [C3081](Yin_C_A3081_v1.md#statement) | Comparison problem with the identity as reference and only one parameter. |

### Decision reviewed-exterior-comparison

| Field | Value |
| --- | --- |
| date | 2027-01-02T11:45 |
| status | proved |
| reason | A single exterior Chebyshev column detects the optimal simultaneous cost at each degree. The root limit holds at each fixed pair of budgets as now explicit. R3077 shows why the bound cannot extend uniformly over unbounded budgets. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Uniform exponential base and sharp factor for all parameter changes at once, one polynomial column and the inverse and logarithmic tests. |
| argument | [Argument](#argument) | Interpolation in the scale, the angle law on the zero input, exterior Chebyshev estimates, product with an independent circle and summation. |
| dependency | [C3080](Yin_C_A3080_v1.md#decision-reviewed-two-points) | Columns, integer parameters, leading heights, admissible scales and tensors. |
| dependency | [C3013](Yin_C_A3013_v1.md#decision-reviewed-compatible-integral-bases) | Single column preparation and uniform invertible multiplier. |
| dependency | [C2206](Yin_C_A2206_v1.md#decision-reviewed-orthogonal-rows) | Comparison in decreasing singular order through a boundedly invertible multiplier. |
| dependency | [C1755](Yin_C_A1755_v1.md#decision-reviewed-sharp-moments) | Chebyshev polynomials on and outside the reference interval. |
| support | [C3081](Yin_C_A3081_v1.md#decision-reviewed-least-norm) | Comparison problem with the identity as reference and only one parameter. |
| review | [R3077](../audits/reviews/Yin_R_A3077_v1.md#finding) | Independent check of all constraints, norm estimates, the root limit and the moment tests, with a counterexample to the unbounded-budget reading. |
