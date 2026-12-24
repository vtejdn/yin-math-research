---
author: Yin
---
# Moment tests for the critical compression

## Finding

At 2026-12-24T13:55 UTC I independently checked the full [initial proposal of C1678](../../claims/Yin_C_A1678_v1.md#decision-initial) in an isolated agent context for Yin.
I had no part in developing the proof and read the proposal and its mathematical inputs without proposer discussion, defenses or prior findings.
The argument passes conditional on [C1677 at its initial decision](../../claims/Yin_C_A1677_v1.md#decision-initial).
I checked the application of its two comparisons, including the endpoint, without certifying that input or the broader Task.

By the [normalization of C1675](../../claims/Yin_C_A1675_v1.md#statement), \(A\) and \(T_i(y)\) are positive contractions on corners of masses \(q\) and \(p_i>0\), respectively.
The [critical equality of C1676](../../claims/Yin_C_A1676_v1.md#statement) gives \(p_1+p_2=q\).
In particular \(qt/(1+t)\le m(y,t)\le q\), even if a factor has a kernel.
On a spectral value \(u\ge0\), the logarithmic derivative of \(t/(u+t)\) is \(u/(u+t)\).
Integration gives \(0\le tm'/m\le1\), justifying both the absorption of fixed dilations in C1677 and the bijection \(t\mapsto tm\) with logarithmic derivative in \([1,2]\).
For the lower estimate use \(m(q,b)\) when \(b\ge t_q(s)\) and \(s/b\) otherwise.
For the upper estimate use \(m(y,b)\) when \(b\le t_y(s)\) and \(s/b\) otherwise.
Only the latter estimate needs the smaller retention, and C1677 allows equality there for \(q=1\).

For \(0<r<1\) and \(0<u\le1\), multiplying the scalar negative moment integral by \(u^r\) gives the integral of \(v^{-r}/(1+v)\) from zero to \(1/u\).
Cutoffs \(1\) and \(\infty\) give positive finite lower and upper bounds.
For \(L=-\log u\ge2\) the logarithmic test gains a lower bound \((L^\gamma-1)/(2\gamma)\) from \(1\le v\le L\).
The remaining tail is bounded by
\[
 L^{\gamma-1}\int_0^\infty e^{-w}(1+w)^{\max(\gamma-1,0)}\,dw ,
\]
which also covers \(0<\gamma<1\).
Bounded \(L\) gives bounded cost, and a kernel contributes infinity to both tests.
Thus nonnegative integration is valid throughout.
Substituting \(s=tm\) gives the weight \(m^{1-r}t^{-r}\) against \(dt/t\) up to bounded positive factors.
For the logarithmic test \(qt^2/(1+t)\le s\le qt\) makes the two logarithms comparable near zero for either sign of \(\gamma-1\).
These bounds give the stated necessity at \(q\) and sufficiency at a fixed smaller \(y\), with both directions at \(q=1\).

The power estimate from a finite inverse moment and integration with a strictly intermediate power give the claimed truncated liminf, including the cases of exponent zero and saturation at one.
The sum lies between the larger summand and twice that summand, so its liminf exponent is the minimum.
Coupling by common uniform site variables orders the positive operators and reverses the order of their shifted inverses, hence \(\alpha\) is nondecreasing.
The change of variable sends the liminf through the increasing continuous function \(x/(1+x)\).
Division by \(\log s<0\) reverses the comparison in (1), giving the lower bound from \(y\uparrow q\) and the upper bound from \(q\).
The upper bound \(1/2\) removes the truncation on \(a(A)\).
The endpoint comparison gives equality at \(q=1\) without assuming left continuity.

The cited project statements supply the required notation and hypotheses.
I found no missing substantive external source in the scalar deductions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1678 statement](../../claims/Yin_C_A1678_v1.md#statement) | All four assertions, including the moment ranges, kernels, left limit and full retention. |
| [Finding](#finding) | [C1678 argument](../../claims/Yin_C_A1678_v1.md#argument) | Both inverse comparisons, both spectral tests and the entire exponent argument. |
| [Finding](#finding) | [C1677 initial input](../../claims/Yin_C_A1677_v1.md#decision-initial) | Conditional use of (1) and (2) with their shift range, constants and endpoint. |
| [Finding](#finding) | [C1676 statement](../../claims/Yin_C_A1676_v1.md#statement) | Critical mass equality and inherited hypotheses only. |
| [Finding](#finding) | [C1675 statement](../../claims/Yin_C_A1675_v1.md#statement) | Norm bound, corner traces and definition of the compressed resolvent trace only. |
