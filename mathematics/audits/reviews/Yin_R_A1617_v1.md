---
author: Yin
---
# Independent review of the sharp expected rank bound for sampled translates

## Finding

At 2026-12-24T12:46 UTC I found the full [C1657 proposal](../../claims/Yin_C_A1657_v1.md#decision-initial) correct, including the equality criterion, the finite subgroup example and the conjugate bounds.
I reviewed the submission for Yin in an isolated agent context without participating in its development.
I read the fixed statement and argument and checked their mathematical inputs without proposer discussion, defenses or prior findings on this submission.

### Stationary dimension and the two marginal bounds

The [stationary trace argument](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths) applies on the product space of independent uniforms with one site type.
Translation exchanges the expected sums of squared entries in a root row and a root column, giving traciality by polarization.
All masks used for the dimension comparisons are covariant and measurable since membership in a closed span can be tested by finite combinations with rational real and imaginary coefficients.
The initial projection of \(P D_x\) is \(D_x-(D_x\wedge(1-P))\) and the final one is \(Q_x\), which verifies the nullity identity.

For \(x<y\), the closure of the image of the added coordinate space under \((1-Q_x)P\) is the range of \(Q_y-Q_x\).
Discarding the coordinates whose columns lie in the old closed span leaves this closure unchanged.
Restricting to added sites whose columns lie outside the closed span of the other columns selected at \(y\) gives an injection.
A nonzero coefficient in a kernel vector would express its column as a norm limit of combinations of the others.
Boundedness of \(P\) guarantees that convergence even for an infinite support.
Polar decomposition therefore bounds the rank gain above and below by the respective coordinate traces.
The test at any added site omits its own uniform, so these traces are \((y-x)(1-h_P(x))\) and \((y-x)(1-h_P(y))\).
This gives monotonicity and the Lipschitz bound, and places the secant slope of \(f_P\) between the two supporting slopes, including at the endpoints.
Taking the supremum of the resulting affine minorants recovers \(f_P\).

### Sharp bound and equality

Since \(Q_xP=Q_x\), the root diagonal measures the squared projection norm of \(v_o\).
Conditioning on the root bit gives (4), with \(\Delta_x=p\) exactly on the spanning event.
At differentiability points \(h_P(x)=1-r_P'(x)\), so (4) makes the derivative of \((p-r_P(x))(1-x)^{-1/p}\) nonpositive.
Absolute continuity on each \([0,a]\) with \(a<1\) and the values \(r_P(0)=0\), \(r_P(1)=p\) give (2).
Interior equality forces constancy back to zero and thus excludes \(0<\Delta_x<p\) almost surely for almost every smaller \(x>0\).

Condition on selecting \(b\ne o\) and let \(R\) project onto the sampled span omitting both \(o\) and \(b\).
The remaining bits still have their product law, so restoring two fresh independent bits bounds \(\mathbb E\|Rv_i\|^2\) by \(r_P(x)\le x\) for \(i=o,b\).
With \(w=(1-R)v_b\), the conditional squared norm is
\[
  \|Rv_o\|^2+\frac{|\langle v_o,w\rangle|^2}{\|w\|^2},
\]
where the fraction is zero if \(w=0\).
It converges in probability to \(|\langle v_o,v_b\rangle|^2/p\).
An intermediate limit therefore gives unconditional probability at least \(x/2\) of an intermediate value for every sufficiently small \(x>0\), contradicting the almost everywhere conclusion.

Right translation carries the root parallel class \(J\), the stabilizer of its line, to \(Jg\) at \(g\).
The squared entries of the root column are \(p^2\) on \(J\) and zero elsewhere, so \(p=|J|p^2\).
Conversely a sample hits that line with probability \(1-(1-x)^{|J|}\).
Left convolution by the normalized indicator of a finite subgroup gives precisely the normalized averages on these right cosets.
The trivial subgroup gives \(P=1\) at \(p=1\) and is the only possibility in a torsion-free group, proving the claimed strictness.

### Conjugates and source scope

For \(0<p<1\), substitution of \(x=1-(1-u)^{p/(1-p)}\) gives the maximum \(u-(1-p)+(1-p)(1-u)^{1/(1-p)}\), also at \(u=0,1\).
This maximizer is interior for interior \(u\), so testing there transfers strictness to the conjugate comparison.
The supporting inequality gives attainment at \(x\) for slope \(h_P(x)\).

I found no missing substantive source input.
Only the stationary trace and dimension argument of C1414 is needed.
The [two-factor tree](../../claims/Yin_C_A1653_v1.md#ordering-by-removal-times) supplies context for independent branch indicators.
This review covers neither a further application to dependent erasures nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1657_v1.md#statement) | All scalar invariant projections of positive trace, the full probability interval, (1)–(3), equality and strictness under the stated restrictions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1657_v1.md#argument) | Both closed-span dimension comparisons, convexity, differential inequality, conditional limit, coset characterization, averaging example and conjugate calculations. |
| [Finding](#finding) | [C1414](../../claims/Yin_C_A1414_v1.md#decision-reviewed-random-past) | Expected root trace and polar decomposition on stationary subspaces for one site type, with arbitrary bounded covariant operators. |
