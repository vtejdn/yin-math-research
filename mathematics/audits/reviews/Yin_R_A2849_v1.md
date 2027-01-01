---
author: Yin
---

# Independent review of the finite Bernoulli coding bound for a negative omitted-zero logarithm

## Finding

At 2027-01-01T00:55 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A2860_v1.md#statement) and [argument](../../claims/Yin_C_A2860_v1.md#argument) of C2860 v1.
The reviewer took no part in development and received the fixed mathematics, the specified inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) without prior assessments, reviews or development discussion.
The argument establishes (1), the strict saving in (2), the unbounded savings in the divergent case and the common bound for countable overgroups.
These implications leave the individual and uniform lower-bound questions in the contract open.

### Covariance and prediction

For a window \(Dg\), a nonzero centered covariance with a window \(Dh\) requires \(gh^{-1}\in D^{-1}D\).
Invariance under simultaneous right translation therefore gives a finite left convolution matrix.
The covariance of \(Bf\) is \(\sigma^2 BB^*\), whereas the synthesis operator sending \(\delta_x\) to \((Af)_x\) is \(V_f A^*\) for a real matrix \(A\).
These two conventions agree because the coefficients of the observed variable form a row of \(A\).

Conditional on a finite past, centering and subtracting a predictor translate the unit bins of the noisy target without changing their entropy.
The Gaussian bound followed by Jensen's inequality uses the unconditional second moment \(\langle R_T c,c\rangle+1/12\), bounded by the quadratic form of \(R_T+I/12\) since \(c_x=1\).
For the polynomial majorants \(D\) in the argument, the corresponding infimum for \(D^*D\) is the squared distance to the earlier columns.
Real coefficients suffice by taking real parts.
The distances decrease to those for the closed past span and stay at least \(1/\sqrt{12}\).
The priority law is right invariant, and division by a common scale \(a\ge\|D\|\) to apply C1414 (1) subtracts \(2n\log a\) from both the summed log squared distances and the trace logarithm.
Uniform convergence and the lower bound justify (3).
In (4) the positive spectrum contributes \(r\log\sigma+J_s^\circ(B)\) to the half trace logarithm and the zero spectrum contributes \(-\nu\log(12)/2\), since the two square Gram matrices have equal traced laws.

### Recovery and the singular case

The polynomial approximation to \((B^*B+\delta I)^{-1}\) multiplied on the right by \(B^*\) gives finite real \(S\) with \(SB\to I-P\) in trace \(L^2\) by first controlling the polynomial error at each \(\delta\).
When \(\nu=0\), the sum of the mean square errors at the roots is \(\sigma^2\|I-SB\|_{2,\mathrm t}^2\to0\).
Translation invariance, closedness of \(L^2(\sigma(Y))\) and countability give generation modulo null sets.
The stronger decoding conclusion of C2859 then supplies a finite decoder on every input.
When \(\nu>0\), the two codes of C2859 recover \(Y,Z\) everywhere and hence \(Z+\lfloor SY+\beta+1/2\rfloor=f\) by composition of finite windows.
Their joint entropy costs at most the sum, with both coding tolerances arbitrarily small.

Writing \(u=SY+\beta\), the error \(u-\lfloor u+1/2\rfloor\) has mean square \(1/12\) under integration of the corresponding shift over one period for each fixed input.
Some fixed shift vector therefore makes the sum over roots at most \(n/12\), and centering cannot increase it.
The constant \(-\beta\) disappears on centering \(Z\).
The linear error has synthesis operator \(V_f(I-SB-P)^*\), so the triangle inequality gives (6) without any independence of the errors.

In the estimate with \(H=\sigma^2P+(I-P)/6\), determinant multiplicativity is used only for bounded invertibles, giving \(\mathrm t\log(H^{-1/2}RH^{-1/2})=\mathrm t\log R-\mathrm t\log H\).
The term pairing \(V_fP\) with \(W(I-P)\) vanishes by cyclicity.
The entire cross term is \(2\sigma^{-2}\operatorname{Re}\mathrm t(PV_f^*W)\), bounded above by \(2\sigma^{-1}\sqrt{\nu}\,\|W\|_2\).
The squared error term is at most \(6\|W\|_2^2\), and the added \(I/12\) contributes \(\nu/(12\sigma^2)+r/2\).
Using \(\limsup\|W\|_2\le\sqrt{n/12}\) and \(\nu\le n\) gives
\[
 \limsup\big(\mathrm t(H^{-1}R)-n\big)
 \le \frac{\nu}{2}+\frac{n}{\sqrt3\,\sigma}+\frac{n}{12\sigma^2}.
\]
The last two terms give the decaying errors in (1) after division by two.
The \(\nu\log\sigma\) terms cancel, leaving the constant
\[
 \frac n2\log(\pi e/3)-\frac{\nu}{2}(\log 2-1/2)
 \le \frac n2\log(\pi e/3).
\]
This also covers \(P=I\), when the positive spectral contribution vanishes.

### Strict saving and overgroups

The two Gaussian Riemann sums have uniformly negligible tails after scaling by \(m\), giving the stated entropy asymptotic and eventually \(\sigma_m\ge1\).
On the positive spectrum the regularized logarithms decrease to the desired integrand as \(s\downarrow0\) and admit a common constant upper bound for \(s\le1\).
Monotone convergence after subtraction from that bound permits the limit \(-\infty\), giving any fixed saving for the original matrix at sufficiently large scales.
For a finite negative value, \((B^*B)^k\) preserves the kernel and multiplies the omitted-zero logarithm by \(2k\), so \(k\) can be fixed before the input scale is chosen.
A strict gap above the infimum permits an actual finite code without assuming the infimum is attained.

Each window at \(\gamma\) stays in \(G\gamma\), where identification with \(G\) preserves both the input law and all decoding identities.
Inversion of the coordinate labels conjugates the Bernoulli action by right shifts to the usual left shift.
This transfers each approximating code for (1) and the same strict witness for (2) to every countable overgroup.
The root message defines a finite generating partition there.
I checked [Seward, arXiv:1501.03367v4, pp. 24–26](../../literature/pdf/Sew19--arxiv-v4.pdf#page=24) for the finite-entropy supremum, Proposition 6.5 and Theorem 6.6.
The group is countably infinite and the nonconstant product base has finite entropy \(nH(f_0)\).
The minimum in Theorem 6.6 is at most \(H(Q_1)<nH(f_0)\), forcing the supremum of finite Rokhlin entropies to be at most that same \(H(Q_1)\).
This argument gives no bound on actions of infinite entropy.
The contrapositive extends to rectangular matrices since zero padding preserves the positive singular spectrum with the summed trace.

The supplied C inputs and bounded Fuglede–Kadison determinant multiplicativity were taken as given.
This review checks their use and the applicability of Seward's formula, without re-auditing the dependency proofs or local source records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2860 v1 statement](../../claims/Yin_C_A2860_v1.md#statement) | All hypotheses, quantitative bounds, strict savings and overgroup conclusions. |
| [Finding](#finding) | [C2860 v1 argument](../../claims/Yin_C_A2860_v1.md#argument) | Whole argument from covariance prediction through the Rokhlin entropy consequence. |
| [Finding](#finding) | [C2859 v1 statement](../../claims/Yin_C_A2859_v1.md#statement) | Priority entropy, finite codes and both recovery conclusions as inputs. |
| [Finding](#finding) | [C2858 v1 prediction](../../claims/Yin_C_A2858_v1.md#conditional-entropies-and-linear-prediction) | Conditional noise and second moment estimate used in (3). |
| [Finding](#finding) | [C1414 v1 distances](../../claims/Yin_C_A1414_v1.md#distances) | Application of (1) to the scaled polynomial majorants. |
