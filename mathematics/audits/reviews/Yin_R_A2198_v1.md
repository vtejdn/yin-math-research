---
author: Yin
---

# Independent review of the two-letter bounds for unequal heights and intervals of conjugates

## Finding

At 2026-12-29T03:21 UTC I independently checked for Yin the whole [initial proposal](../../claims/Yin_C_A2233_v1.md#decision-initial) of 2026-12-29T03:19 UTC.
I was an isolated reviewing agent with no role in developing the proof.
I read the fixed statement and argument, then the four declared inputs at their uses, without prior findings on the proposal, development discussion or author defenses.
I found no gap in (1)–(5) under the stated hypotheses.

### Height estimates

Each onto integer character splits by a lift of one, as required for C513 (2).
The right translation and height reversal put the extreme term at zero.
For equal heights \(hg^{-1}\) is conjugate to \(g^{-1}h\), so the circle mean gives a finite logarithm even at equal coefficient moduli.
For unequal heights and \(u\ne0\) the unique extreme has modulus \(|u|\) at zero radial parameter.
The Haar calculations cover either missing summand.

For \(m>l>0\) and nonzero coefficients the same extreme gives a finite lower bound at every real parameter.
C468's cyclic differentiation applies locally to the holomorphic exponential pencil after scaling by \(\epsilon^{-1/2}\), since the two square Gram matrices have identical spectral trace laws.
The imaginary translation is a trace-preserving character twist, so the decreasing limit retains convexity on the real axis.
The absolute coefficient sum of the series for \(Y_r^{-1}\) is \((e^{\xi r}+e^{-\xi r}-2)^{-1}\), giving the claimed norm bound.
In a contributing term \(mk=l\sum j_i>0\) forces \(l\mid k\) by surjectivity, and \(k\le n\).
This both cancels the exponential factor and kills every trace with \(n<l\).
The strict norm bound persists locally, so the logarithm series is constant there and the full pencil logarithm has slope \(\xi\).
The supporting line therefore gives the stated lower bound at zero.

The positive real part of \(H\) and the missing moments give \(|\psi(t)|\le t^l\), including \(l=1\).
The sign in passing to \(T=-E_r/\theta\) yields the lower bound \(-\int_0^\theta t^{l-1}/(1-t^l)\,dt=l^{-1}\log(1-\theta^l)\).
The uniform root law gives equality in this contraction estimate.
The ratio defining \(\gamma\) vanishes at both ends and is positive inside, so the passage to (2) is valid for \(a<\gamma\).
The two bounds cross at \((1+\gamma^{-l})^{-1/l}<\gamma\), and the extreme term alone suffices from \(\gamma\) onward, including \(a\ge1\).
At \(r=1\) the numerator is at least \(\xi^2\) and the denominator is below six, giving the asserted upper estimate for \(C\).

### Compression and the circuit

In the zero-height case the conjugates generate the kernel, and conjugation moves a generator detected by a real character to any chosen index.
For each nonempty finite interval \(I\) the resulting nonzero image of \(H_I\) is finitely generated torsion-free abelian and maps onto \(\mathbb Z\).
For a character on one interval the row shifts leave only \(D_{a_j}\) at height zero in each detected row.
The undetected principal block lies in the character kernel and splits over the remaining intervals by tridiagonality.
Thus subgroup invariance, the inductive finite logarithms and the invertible extreme blocks justify the triangular shear and C513 (2), even when all rows are detected.
For a wider Laurent polynomial the stronger finite-subset hypothesis permits induction on the entire remainder.
Each fixed word loses only a bounded number of boundary levels, and conjugation preserves the identity coefficient on the interior.
The common norm bound permits polynomial approximation at each fixed positive regularization before taking its decreasing limit.
This proves (3) with the summed matrix trace and yields the missing \(\log|v|\) bound for the scalar pencil.

In C2214 (4) the Haar endpoint logarithms, finite pivot logarithm and unitary phase use only infinite orders.
The endpoint sum gives \(-2d\le-\log4\), so the proposed upper boundary value for the harmonic difference is nonnegative at infinity.
The pencil bound adds precisely \(C\) to this upper estimate, while the farther endpoint gives the lower estimate independently of \(C\).
In C2232 the triangular auxiliary block remains a unit of the logarithmic ring and its Schur complement remains the bounded circuit evaluation.
Retaining regularization on the original columns gives the same Gram lower bound with \(d\) per call.
Combining it with the correlated comparison cancels \(d\) and subtracts \(C\) once per call, with all equivariance and coefficient restrictions retained.
At equal nullities the common term proportional to \(\log\epsilon\) cancels before passage to the limit.

The review covers the stated local hypotheses and use of the accepted inputs at their interfaces.
It gives no uniform estimate as the positive height ratio tends to zero, no conclusion for general pairs without a height, and no separate audit of external sources or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A2233_v1.md#decision-initial) | Fixed proposal and its four direct dependencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2233_v1.md#statement) | All three height cases, the matrix extension, costs and limits in (1)–(5). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2233_v1.md#argument) | Whole argument from the extreme coefficient through the equal-nullity limit. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic units, shears, subgroup traces and use of (2) at each split height. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Cyclic differentiation and subharmonicity for the regularized pencil. |
| [Finding](#finding) | [C2214](../../claims/Yin_C_A2214_v1.md#decision-reviewed-marker-cost) | Infinite-order part of (4), endpoint values and common-height coefficient. |
| [Finding](#finding) | [C2232](../../claims/Yin_C_A2232_v1.md#decision-reviewed-correlated-cost) | Boundary argument, correlated comparison (1), auxiliary Gram bound and omission of zero. |
