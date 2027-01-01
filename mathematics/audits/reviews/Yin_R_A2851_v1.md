---
author: Yin
---

# Independent review of entropy savings for integral orbit kernels

## Finding

At 2027-01-01T01:05 UTC I independently reviewed the full statement and argument of [C2862 v1](../../claims/Yin_C_A2862_v1.md#statement) for Yin.
I had no role in developing the proof and received the fixed mathematics, the specified inputs below and the [Task contract](../../tasks/Yin_T_A0006_v2.md#contract) without prior findings or development discussion.
The argument establishes the stated implications, including the unconditional one-site bound.
The determinant conclusion is conditional on the specified group hypotheses and does not resolve the general lower-bound questions.

### Action and prediction

With the [orbit coordinates](../../claims/Yin_C_A2535_v1.md#action-rings-and-moments) and \(R_g f(h)=f(hg)\), one has \(B(gx)R_g=R_g B(x)\), since the input to the \(a\)-term at \(h\) on either side is \(f(a^{-1}hg)\).
The same conjugation law holds for the covariance centered at each environment, by invariance of the independent field.
Zero padding preserves the positive singular law.
One continuous majorant with negative trace suffices for both kernel truncation and the [Bernoulli table approximation](../../claims/Yin_C_A2535_v1.md#the-enumerable-tests), by uniform norm bounds and moment convergence, even for logarithm \(-\infty\).

For each fixed finite prediction test, the minimum mass of a pattern in its joint input window bounds every realized conditional probability from below uniformly in \(x\).
In the [mark construction](../../claims/Yin_C_A2859_v1.md#finite-priorities-and-rare-marks) the coordinates reserved for marks avoid that window, so the required local independence survives fixing \(x\).
The earlier symbols and environment determine each codebook.
The decoder works in increasing stage order, and its dependencies run through strictly earlier stages with finite branching and bounded depth.
Full support covers every input simultaneously on the conull set of valid environments.
The cost sent from \(1\) to \(a\) has the same expectation as that received from \(a^{-1}\) at \(1\) under the joint law.
Thus conditional prediction costs bound the unconditional mean string lengths up to rounding.
With the stages fixed, the [length overhead](../../claims/Yin_C_A2859_v1.md#entropy-of-the-finite-output) is \(O(p\log(1/p))\) for mark probability \(p\), and the exception cost tends to zero.
Counting strings at fixed lengths bounds their entropy without conditioning on the environment or transmitting the codebooks.

### Covariance and kernel

Disjoint input windows give zero conditional covariance, hence the bounded symbols give a uniform operator bound.
For the [linear predictor](../../claims/Yin_C_A2860_v1.md#a-covariance-estimate), the infimum of the regularized quadratic form is the squared past distance for \(D=(R_T+I/12)^{1/2}\).
The coefficients may be taken real since \(D\) is real.
Its lower bound \(1/\sqrt{12}\) gives full support, and independent priorities satisfy the [random operator hypotheses](../../claims/Yin_C_A1630_v1.md#distances-and-exact-relations).
The [logarithmic identity (2)](../../claims/Yin_C_A1630_v1.md#logarithmic-identity-and-comparison) therefore contributes \(\mathrm t\log D=\tfrac12\mathrm t\log(R_T+I/12)\) with no projection correction.

In the [summed root trace](../../claims/Yin_C_A1414_v1.md#diagonal-traces-of-closed-paths), the regularized covariance of \(Y\) contributes the kernel correction \(-\nu\log\sigma-(\nu/2)\log12\) after factoring out \(\sigma^2\).
The [local residual](../../claims/Yin_C_A2860_v1.md#an-integer-residual-with-a-local-decoder) uses \(V_f(I-SB)^*\) on columns, so only the observation operator needs to be multiplied by \(P\).
Polynomial approximation at fixed scale and centering the rounding error give \(\|W\|_2\le\sqrt n\).
With \(H=\sigma^2P+I-P\), traciality gives
\[
 \mathrm t(H^{-1}R_Z)=\|V_ZH^{-1/2}\|_2^2
 \le(\sqrt\nu+\sqrt n)^2\le4n.
\]
The [logarithm estimate](../../claims/Yin_C_A2860_v1.md#bounding-the-price-of-the-residual) applies to bounded positive invertibles, and the term \(n/12\) is absorbed by subtracting \(n\).
This cancels the scale-dependent kernel cost also when \(\nu=0\).
The exact decoder adds back the same rounded finite sum.
Powering first multiplies the omitted-zero logarithm by twice the exponent.
In the [Gaussian limit](../../claims/Yin_C_A2860_v1.md#strict-entropy-saving) the upper bound in (3) minus the input entropy tends to a value below \(-n+2\epsilon\), possibly \(-\infty\), so a fixed sufficiently small \(\epsilon\) suffices.

### Source applicability and the two entropy conclusions

I checked Seward, arXiv:1501.03367v4, at the [relative definition](../../literature/pdf/Sew19--arxiv-v4.pdf#page=8), the [finite-entropy supremum](../../literature/pdf/Sew19--arxiv-v4.pdf#page=24) and [Theorem 6.6](../../literature/pdf/Sew19--arxiv-v4.pdf#page=26).
For ergodic \(X\), mixing of centered independent cylinders makes the product ergodic, and decoding gives a relative generator of conditional entropy at most \(H(Q_1)\).
For the Bernoulli environment, relabeling its coordinates by inversion sends a bit at offset \(d\) of \(gx\) to site \(d^{-1}g\).
Appending the used bit positions at each site adds their entropy to the independent base and at most that amount to the output.
Any local decoding failure would contain a positive-measure cylinder.
The code thus works everywhere on each right coset, giving the same strict saving on every countable overgroup.
The combined base has finite entropy, so Seward's minimum formula bounds each supremum by the common output cost.
Constant coefficients then give the regular determinant conclusion by the [measured determinant convention](../../claims/Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition).
I found no missing source input in this use and accepted the cited theorem and supplied mathematical inputs at their stated scopes without a separate audit of their underlying proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2862_v1.md#statement) | All hypotheses, decoding quantifiers, entropy inequalities and sufficient conditions for the determinant bound. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2862_v1.md#argument) | Entire proof from finite approximation through conditional coding, covariance, residual recovery and the Bernoulli and overgroup implications. |
