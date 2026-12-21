---
author: Yin
---

# Independent review of products of two linear forms in dimension five

## Finding

At 2026-12-21T15:05 UTC I independently reviewed the full [statement](../../claims/Yin_C_A1104_v1.md#statement) and [argument](../../claims/Yin_C_A1104_v1.md#argument) for Yin at Git blob `60f5f1e0c096e99e6ca6e24715095c874569abff`.
I was a separate reviewing agent with no role in developing or repairing the proof.
I received the fixed input, scope and human objective without development discussions or author defenses.
I formed my initial findings from the mathematics and declared inputs before consulting assessment conclusions or earlier project reviews.

I find both (1) and (2) proved, including the stated filtered cases.
The closest comparison gives a strict gap of \(1/24\) when the symmetric kernel has right dimension one.
The conclusion concerns two degree-one factors and gives no Task completion verdict.

### The two eigenspaces

I checked the [twists and support estimates](../../claims/Yin_C_A1102_v1.md#twists-and-the-two-supports-of-a-column) and their use in the [chain comparison](../../claims/Yin_C_A1102_v1.md#iterating-the-comparison).
Twisting preserves inverses over \(D\) by elimination, and the conjugate column has a left inverse, giving \(u_H(q)\ge\tau(q)/5\) for each nonzero column.
For a pair the comparison at \(c_G\ge1/5\) gives \(c_F\ge(1+7/5)/(5-1/5)=1/2\).
In dimensions two through four the required inequality \(1+4/(r-1)\le r-2\) fails.
Alternation excludes dimension one and dimension zero has no nonzero linear forms.

Elimination of the exterior map over \(D\) gives invertible changes of coordinates that persist over each affiliated algebra.
Thus its entire kernel there is generated freely by the same basis matrix.
The initial projection of the twice twisted column \(\Phi(\Phi(a)F)\) is \(\Phi(q)\), since \(a\) is invertible in its corner.
Composition with \(H\) therefore gives rank \(u_H(q)\).
The tensor twist commutes with the exchange, and \(\Phi(f)^*\) is isometric on the resulting range under \(\Phi(P)\).
This transfers the symmetric and alternating ranges to the \(+1\) and \(-1\) eigenspaces, respectively.
For \(p=1\), \(\Phi(q)=1\) preserves the joint rank of the whole kernel basis and the rank one of \(G\).

The [exchange identities](../../claims/Yin_C_A1102_v1.md#the-exchange-of-the-two-positions) use the summed trace, giving total mass \(5w\) and first moment \(w\).
Removing scalar masses \(xw,yw\) at \(-1,+1\) leaves first moment \((1+x-y)w\) and mass \((5-x-y)w\).
Cauchy–Schwarz on the remaining scalar measure gives (4) even for atomic traces.
For a nonzero symmetric kernel the lower bound \(2/5+5/23\) survives passage to \(w/h\to c_F\) because \(1-c_Fh/w\to0\) even on shrinking corners.
Thus \(c_F>1/2\).
Two independent symmetric columns would force a full second moment at least three, contradicting the infimum bound \(1+4(1-c_F)<3\).

### Exterior ranks and the full second moment

Twisting \(F(1-q)=\Phi(1-p)F(1-q)\) and projecting to alternating tensors gives the range bound \(10(1-h)\), since \(\dim\bigwedge^2V=10\).
For zero kernel the rank on \(E\) equals \(5(1-w)\), giving \(w\ge2h-1\).
For a one-dimensional kernel the projection onto \(1-E=\Phi(q)\) restricted to the range of its generator \(H\) has rank \(u_H(q)\).
Its nullity \(1-u_H(q)\) is exactly the dimension of the kernel of \(B\) within \(E\).
Subtracting this from \(5(1-w)\) and using \(u_H(q)\ge w/5\) gives the second inequality of (5), hence \(w\ge(25h-15)/12\).
Together with \(w\ge h/2\) and the complementary support bound \(w\ge5h-4\), these imply (6) in every finite iteration.

I checked the [variation argument](../../claims/Yin_C_A1102_v1.md#varying-the-left-multiplier) with both new functions.
Failure of a uniform cut for fixed \(\eta\) would give a projection \(e\) in one further ultrapower for which the support of \(f_0^*\Phi(e)f_0\) has trace at most \(l(\tau e)-\eta\), by continuous tests vanishing near zero and continuity of \(l\).
The rank bounds there exclude this.
Integrating the shifted spectral tails gives the quantile pairing because \(l(0)=0\), \(l(1)=1\) and the decreasing quantile has the same closed tails as \(H_a\), including at atoms.
Its lower bound is \(-\|l'\|_2\|H_a\|_2\).
The trace variation in direction \(-T(P)\) has first derivative \(-\tau(T(P)^2)\) and second derivative bounded by \(50\).
The length estimate in C1102 (12) gives \(\|H_{a_n}\|_2\le n\lambda\sqrt{X_n}\).
Thus the error after division by \(n\lambda\) is at most \(10\eta+25\lambda+C_\eta/(n\lambda)\).
Taking \(n\) to infinity first removes the cut constant.
Sending \(\eta,\lambda\) to zero then gives a limit point \(X\le\|l'\|_2\sqrt X\), and each average dominates the infimum, proving (7).

The first envelope changes slope at \(2/3\), giving squared slope integral \(3/2<2\).
The second changes slope at \(15/19\) and \(33/35\), with slopes \(1/2,25/12,5\).
The integral is \(55/24\), whereas (4) at \(x=y=1\) gives \(7/3=56/24\).
This excludes both remaining cases.

### Filtrations, group extensions and source scope

In the [block argument](../../claims/Yin_C_A1102_v1.md#filtered-actions-and-group-ring-coefficients) distinct highest blocks admit only one order, since the twist can only lower the second index.
A nonzero top coefficient has invertible diagonal twist over \(D\).
For equal blocks the scalar twist on the first column preserves nonvanishing, so (1) applies to the unitary part.
On group coefficients the character automorphism acts already on \(\mathbb C Q\), and the unitary calculation can then be made over \(D\).

I checked [C425 (9)](../../claims/Yin_C_A0425_v1.md#the-first-moment-on-the-kernel-of-a-group-quotient) and [(10)](../../claims/Yin_C_A0425_v1.md#alternation-along-an-actual-zero-product) directly.
The augmentation quotient identifies each first-order coefficient with its abelianized moment, and conjugation by a lift gives precisely the action on the second letter.
The truncated exponential is multiplicative through degree two.
With two vanishing constants the section factor contributes only one at degree zero, and with three vanishing constants every term through degree two vanishes.
Thus \(xy\in I^3\) would contradict the surviving product of the two nonzero classes, without a splitting or any stronger identification of \(I^2/I^3\).

I found the source evidence adequate.
I reused [R1060](Yin_R_A1060_v1.md#sources-and-limits) and the Anantharaman–Popa draft inspections for [tracial ultrapowers](../literature/AP18/readme.md#tracial-ultraproducts) and [affiliated operations](../literature/AP18/readme.md#central-spectral-variables).
Proposition 5.4.1 allows nonfactors, and Proposition 7.2.3 and Theorem 7.2.8 supply the polar data and closed operations.
The proof needs neither lifting projections of prescribed trace nor the disputed [commutation remark](../literature/AP18/Yin_U003.md#polar-commutation).
For the augmentation identification I reused [R367](Yin_R_A0367_v1.md#higher-degrees-and-source-scope) on Milne, version 4.03, Chapter II, Lemma 2.6, alongside the direct complex calculation.
I made no fresh inspection of the original external proofs.
I checked [C430](../../claims/Yin_C_A0430_v1.md#statement) and [R372](Yin_R_A0372_v1.md#graded-rank-tests) only for the distinction between ordinary graded examples and the unresolved general twisted rank question.
The proof assumes the division ring directly and uses no sofic approximation or general polynomial domain assertion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1104_v1.md#statement) | Both conclusions with all dimension, coefficient, action, filtration and group extension hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1104_v1.md#argument) | Whole proof through (7), the extremal masses, exterior restrictions, uniform spectral cuts, variation, filtered actions and nonsplit application. |
| [Finding](#finding) | [C1102](../../claims/Yin_C_A1102_v1.md#decision-reviewed-alternating-chains) | Twists, support comparisons, lower dimensions, the pair bound, exchange identities, corner and full variation estimates and highest blocks. |
| [Finding](#finding) | [C425](../../claims/Yin_C_A0425_v1.md#decision-reviewed-first-order-tests) | First-order quotient and degree-two expansion in (9)–(10) with conjugation and the section factor. |
| [Finding](#finding) | [C430](../../claims/Yin_C_A0430_v1.md#decision-reviewed-graded-rank-tests) | Scope of the remaining graded rank problem only. |
