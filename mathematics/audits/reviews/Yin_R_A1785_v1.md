---
author: Yin
---

# Brown measure along a stationary orbit

## Finding

At 2026-12-25T01:23 UTC I independently checked the full statement, proof and examples of [C1822 v1 through its initial decision](../../claims/Yin_C_A1822_v1.md#decision-initial) for Yin.
I worked in a separate agent context and took no part in developing the argument.
I received the fixed proposal and inspected its mathematical inputs, comparisons and applicable standards without proposer discussion, defenses or prior findings on the submission.

I found no mathematical gap.
I checked the estimates used from C1821 directly because the cited initial decision is open.
Acceptance should select proved support for those same estimates.
This review covers neither the sharpness assertions of C1821 nor completion of a broader task.

### Products, limits and potential

For each positive rational \(t\), the trace of \(|A(x)|^2(|A(x)|^2+tI)^{-1}\) is measurable by norm approximation.
Its strict upper level at \(p\) detects \(x_{A(x)}(p)>t\) when the inverse parameter is extended by zero off the positive branch.
This also handles the zero field.
Moving \(U\otimes v\) to the right in every factor gives exactly the forward translates, and the last right unitary preserves singular laws.
The bounded moment approximation identifies the integrated spectral measure for each \(n\), including its atom at zero.
Even for a periodic orbit, consecutive distinct conjugating indices give nonzero centered powers between the centered letters from \(N\).
Thus the free product calculation applies pointwise.

In C1821 the centered resolvent series has zero trace in each positive degree after the two end factors are expanded.
Analytic continuation along \(0<p<\min r_{X_j}\) gives multiplication there, and support inclusion gives the opposite rank bound.
The upper integral comparison with the logistic perturbation costs at most half the binary entropy.
Taking positive parts at \(nc\) and dividing by \(n\) gives the sign and constant in (2).
For the absolute error the common quantile minimizes the cost on the finite part.
Conditionally on the finite logarithm, the transformed tail quantile increases with the perturbation, so independent replacement only increases the cost.
Adding the nonnegative comparison cost on the kernel gives the full independent logistic difference with mean absolute value one.
Consequently exponentiation costs at most \(\max(1,\|A\|_\infty)/n\) in mean absolute error, with zero cost at paired infinities.

Expanding in the second coordinate identifies the fixed space even when the base \(L^2\) is nonseparable.
For \(Y_n=\exp(S_n f/n)\) and \(Y=\exp\bar f\), the truncation argument yields \(\limsup_n\mathbb E(Y_n-Y)_+\le\mathbb E(\exp\bar f_m-Y)\) for every \(m\).
Invariance gives \(\mathbb E(S_n f_m/n\mid\mathcal I\otimes\mathcal B(0,1))=\bar f_m\).
Conditional Jensen and bounded convergence of the exponentials therefore give \(\mathbb E Y_n\ge\mathbb E Y\), so the negative excess is bounded by the positive excess in mean.
This proves the claimed convergence even on components with \(\bar f=-\infty\).

The bounded operator \(D\) meets the positive logarithm hypothesis of C1505.
Its singular roots identify the radial probability, including mass at zero.
The action multiplying each Fourier degree \(k\) by \(e^{ik\theta}\) preserves the crossed product trace even for periodic actions.
The Brown potential thus has the required rotational symmetry.
For \(z\ne0\) the circular mean after scaling by \(|z|\) gives \(\max(\log|z|,\bar f)\), bounded below by \(\log|z|\).
A nonzero kernel projection would force an infinite negative logarithm by faithfulness.
At zero the potential formula applies directly with the extended integral.

### Edge and examples

Monotonicity in \(p\) makes the essential upper edge the limit at zero.
One integrable slice suffices for monotone convergence after subtraction, while absence of such a slice gives zero radius.
For \(R>0\), \(w>0\) almost everywhere and the lower bound \(q_A(p)^2/w^2\ge(1-K^2p)/(1-p)\) on \(0<p<K^{-2}\) supplies an integrable slice under the norm hypothesis.
For \(R=0\) the opposite bound \(q_A\le w\) suffices.
In the projection example \(\int\log w=-\log 2\), yet every fixed positive \(p\) exceeds the rank on an event of positive probability.

Taking adjoints in the joint invariance from C1819 gives a common right Haar factor, preserving all mixed moments and hence the singular laws of powers and shifts in (3).
Orthonormality and Cauchy–Schwarz give the stated norm control.
For circular letters each surviving pair in a moment of the sum contributes \(w^2\).
The one-letter equation of C1814 at \(w^2/x_A(p)\) gives \(q_A=w\sqrt{1-p}\), also valid by zero extension when \(w=0\).
The squared radius is therefore uniform on \([0,R^2]\) for \(R>0\), and vanishes when \(R=0\).

In the group example the cyclic quotient and torsion-free kernel exclude torsion.
Fourier characters give independent lamp coordinates, and cylinder correlations establish ergodicity for both product shifts.
Multiplication by \((1+b)^m\) adds the integrable function \(m\log|1+b|\) of mean zero to each finite logarithmic slice and preserves any slice equal to \(-\infty\).
On the one-point base the trace averages the extra scalar phase, which preserves the joint free Haar law.
Thus the full Brown law agrees with that of the unweighted sum.
On the lamp subspace the shift is unitary and simultaneous proximity of any finite list of coordinates to one has positive probability.
The multiplier thus has essential supremum \((d4^m)^n\), matching the upper bound for \(\|\eta^n\|_{2\to2}\).
The radius ratio is \(2^m\), consistent with C1819 since \(\eta(I)\) and \(\eta^*(I)\) depend on distinct coordinates.

### Sources and limits

I checked the cited project interfaces and the recorded Haagerup–Schultz Theorem 2.7 and (2.18) at statement and applicability depth.
For scalar weights the determinant agrees with C1789 on its integrable range since reversing the shift preserves the invariant field and translating the weight preserves its conditional mean.
For attribution of the locally proved Hilbert space averaging step I verified [Tao, Lecture 8, Theorem 2, (5)](../literature/Tao08b/readme.md) in the retained lecture.
The closed span of the two-sided orbit of each \(f_m\) is separable and reducing, so its fixed-space projection agrees on \(f_m\) with the full one.
This reference identifies the mean ergodic theorem and supplies no additional premise.
I did not re-audit the original source proofs or the entire proofs of the previously accepted project results.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1822_v1.md#statement) | All hypotheses, radial law, potentials, finite error, ergodic edge and free letters. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1822_v1.md#argument) | Whole proof, both shifts, rank example and torsion-free covariance example. |
| [Finding](#finding) | [Finite products](../../claims/Yin_C_A1821_v1.md#decision-initial) | Initial open input evaluated directly at the invoked scope. |
| [Finding](#finding) | [Quantiles](../../claims/Yin_C_A1821_v1.md#statement) | Definition, endpoint, rank and estimates (2) and (3) for the linear cost. |
| [Finding](#finding) | [Product argument](../../claims/Yin_C_A1821_v1.md#argument) | Multiplication, upper integrals and absolute error with paired kernels. |
| [Finding](#finding) | [Singular roots](../../claims/Yin_C_A1505_v1.md#decision-reviewed-inverse-gram) | Weak radial convergence for the bounded operator. |
| [Finding](#finding) | [Brown formula](../literature/HS07/Yin_U002.md#hs07-u002) | Theorem 2.7 and circular mean (2.18), including extended potentials. |
| [Finding](#finding) | [Free pencils](../../claims/Yin_C_A1819_v1.md#decision-reviewed-outer-radius) | Joint Haar multiplication, circular pairings and covariance hypotheses. |
| [Finding](#finding) | [Circular letter](../../claims/Yin_C_A1814_v1.md#decision-reviewed-haar-circular) | Scalar resolvent equation and normalization. |
| [Finding](#finding) | [Stationary determinant](../../claims/Yin_C_A1789_v1.md#statement) | Scalar comparison only. |
| [Finding](#finding) | [Mean ergodic theorem](../literature/Tao08b/readme.md) | Attribution and separable reduction for the truncated averages. |
