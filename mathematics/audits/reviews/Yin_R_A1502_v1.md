---
author: Yin
---
# The logarithmic bound for a quadratic expression with a square-zero end coefficient

## Finding

At 2026-12-24T02:09 UTC an isolated agent for Yin independently checked [C1543 v1 through its initial decision](../../claims/Yin_C_A1543_v1.md#decision-initial).
The reviewer had no role in proof development and received the fixed proposal and its mathematical prerequisites without proposer discussion, defenses or prior findings on the submission.
The entire argument passes, including injectivity, equality when both squares vanish and sharpness in each integral matrix size.

Let \(K\) be the height kernel and put \(z=x^{-1}y\).
The regular trace vanishes on every nonzero power of \(z\), so its spectral law in \(K\) and in \(\Gamma\) is Haar probability.
On the circle \(|1+2z|\ge1\), so \(U=(1+2z)^{-1}x^{-1}\) is bounded and the circle mean gives \(\ell(U)=-\log 2\).
Right multiplication by \(U\) removes the last \(X\) from \(BYX\).
The two products \((I-AU)H\) and \(H(I-BV)\) respectively leave \(D+BV\) and \(D+AU\) under their stated square conditions, with \(D=I-ABUV\) in both cases.
The order matters because only \(UV=(1+2z)^{-1}(1+z)\) is used.
With both conditions, \((D+BV)(I-BV)=D\) since \(AB^2=B^2=0\).
Splitting off the kernel of each square-zero matrix puts its multiplier in block shear form, so both permitted multiplications preserve the full logarithm.

The determinant of \(D\) in the circle variable \(w\) follows from the characteristic polynomial of \(AB\), with algebraic multiplicities even when \(AB\) is defective.
Each numerator factor takes value \(-1\) at \(w=-1\).
The [scalar circle calculation](../../claims/Yin_C_A1519_v1.md#circular-means) applies even at equal moduli, where the logarithmic singularity is integrable, and a constant or monomial factor gives the same formula directly.
Thus the log modulus has finite integral equal to the sum in (1) minus \(n\log 2\).
The bound on the positive singular logarithms then makes their total negative part integrable as well.
This proves the required logarithmic invertibility of \(D\) over \(K\), even when a bounded inverse fails to exist.

For \(BV\) choose the height generator \(x\), with coefficient \(B(1+xzx^{-1})\) over \(K\).
For \(AU\) choose \(x^{-1}\) for the reversed character, with coefficient \(A(1+2z)^{-1}\).
Either generator splits the character, so the [height comparison in C513](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) applies without any further group hypothesis.
In particular the [regularized submean argument](../../claims/Yin_C_A0509_v1.md#the-leading-coefficient-and-its-cost) uses bounded coefficients here, and adding \(n\log\epsilon\) to both regularized traces before decreasing \(\epsilon\) to zero recovers twice each full logarithm.
The finite lower bound excludes a kernel by faithfulness.
Returning from \(H\) to \(L\) adds \(n\log 2\) with the summed trace, exactly cancelling the denominator.

For integral coefficients let \(q\) be the monic characteristic polynomial after removing all factors at zero, and set \(m=\deg q\).
The remaining numerator is \((1+w)^m q((1+2w)/(1+w))\), an integer polynomial taking value \((-1)^m\) at \(-1\) after expansion.
Its actual leading coefficient has modulus at least one even if the degree drops or \(m=0\), so the circle mean of its log modulus is nonnegative.
Zero eigenvalues contribute \(\log 2\) each and their multiplicity dominates nullity.
The rank of \(AB\) is bounded by the rank of the square-zero factor, at most \(\lfloor n/2\rfloor\).
Each displayed pair of matrix units gives \(AB=e_{11}\) and contributes exactly \(\log 2\).
The odd extra coordinate contributes another \(\log 2\), covering \(n=1\) as well.

The cited inputs suffice at the scopes used.
For full determinant multiplicativity and the unit criterion I checked the retained [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) source accounts without repeating the original source audits.
The [cyclic endpoint restriction in C1542](../../claims/Yin_C_A1542_v1.md#statement) explains the comparison only.
This finding covers C1543 and its invoked interfaces, without a new review of the broader prerequisite theorems or either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1543 statement](../../claims/Yin_C_A1543_v1.md#statement) | All group and matrix hypotheses, injectivity, both bounds, equality and sharpness. |
| [Finding](#finding) | [C1543 argument](../../claims/Yin_C_A1543_v1.md#argument) | Both shear directions, the full logarithm of the constant coefficient, the height comparison, integer factors and all block examples. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic units, shear determinants and (2) for the two choices of character. |
| [Finding](#finding) | [C1519](../../claims/Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Scalar affine circle means, including roots on the circle. |
| [Finding](#finding) | [C1542](../../claims/Yin_C_A1542_v1.md#decision-reviewed-cycle-sign) | The endpoint condition in (2) for comparison only. |
