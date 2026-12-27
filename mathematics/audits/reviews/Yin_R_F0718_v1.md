---
author: Yin
---

# Independent review of the two observation failures at small covariance

## Finding

On 2026-12-27T07:40 UTC an isolated agent working for Yin checked the complete statement and proof of [Yin_C_F0714_v1](../../claims/Yin_C_F0714_v1.md#statement) as submitted at 2026-12-27T07:38.
The reviewer had no part in development and received the fixed candidate and its specified inputs, with no prior findings or proposer discussion.
The review used the linked definitions to check the tests and their quantifiers.
It did not require the proofs of the estimates under the original covariance hypothesis.

**Verdict.** Both failures, including the additional norm obstruction for linear recovery, hold at the stated rates.
I found no gap requiring repair.

For each pair the real variables have variance \(1/n\), and \(r^2+\epsilon^2=1\) preserves the second marginal variance.
The off-diagonal entry of the normalized complex covariance is \(-{\rm i}r\), so its eigenvalues are \(1\pm r\).
Pair independence, the two conjugation signs and both marginal truncation conditions hold, including at \(\epsilon=0\).
The upper and lower entries of the combined noise at \(i<l\) are respectively \(-\epsilon V_{il}/r\) and \(2U_{il}+\epsilon V_{il}/r\).
Thus the triangular part and the skew perturbation are independent.

In the rectangle, the only nonzero kernel tuple has input dimensions \((0,1)\) and image dimensions \((1,1)\), giving gain \(1/2\).
The first noise alone gives joint injectivity at each input.
The deterministic coefficient choice stays in one compact family, the proportions differ from the weights by at most \(1/(2n)\), and a single translation direction satisfies every fixed positive size tolerance eventually.
The test is prescribed before sampling, while its inequality must hold for every input.

For the triangular column the conditional variance recursion multiplies the expected squared norm of the prefix by \(1+4/n\) at each step after \(k\).
Given the earlier rows and the other entries in row \(l\), the interval for \(x_l\) has length \(4\sqrt{3/n}\) because \(x_k=1\).
Hence the probability of missing the threshold is at most \(q=1/(2\sqrt3)\).
Iterating conditional expectations bounds the chance that at least \((n-k)/2\) later rows miss the threshold by \(\big((1+(e-1)q)e^{-1/2}\big)^{n-k}\), with base strictly below one.
The remaining count exceeds \(n/5\) eventually on the complementary event.
Independence gives \(\mathbb E\|Sx\|^2=(1-1/n)\mathbb E\|x\|^2\le e^4\).
Thus the residual at the scaled input divided by \(\sqrt n\) tends to zero in probability for every \(\epsilon_n\to0\).
For \(n^2\epsilon_n\to0\) the unscaled residual times \(n^2\) also tends to zero in probability, whereas the squared norm retained after deleting any set of at most \(n/10\) sites is at least \(1/10\) on the count event.
This excludes even sample-dependent choices of the common inverse and exceptional set.

For the positive product, the zero auxiliary substitution gives \(F=1\) and \(FN_1=1\).
This positive word supplies the idempotent and tested product, and appending \(F\) gives the terminal list element.
All further words of fixed length have uniformly bounded scalar expansions since \(1/r\le 2/\sqrt3\).
The switching threshold eventually allows a singleton.
For every permitted omission and reservation, a late ordinary site outside the reservation and at least \(n/4\) early ordinary sites remain for all sufficiently large sizes.
Restriction in the original order preserves triangularity, so the early observation vanishes while the late coordinate is one.
The sparse space absorbs the unit force regardless of the translation space.
The compressed skew matrix has squared Hilbert–Schmidt norm at most \(3(n-1)\) throughout the support.
Consequently \(\Delta/\|x\|\le 2\sqrt{3n}\,\epsilon_n\) for the stated lists.
Both extra dimensions vanish, forcing \(V'=0\), so (3) would require this ratio times \(e^{C(\log n)^2}\) to be at least one.
It tends to zero for each fixed \(C\) under the stronger logarithmic hypothesis, also allowing zero terms.
This argument is pointwise and uses no independence after adaptive site selection.

Strictly positive sequences satisfying the strongest decay condition give positive definite covariance at every size.
The example obstructs these uniform auxiliary estimates only.
It yields neither a failure of the Task's Brown convergence targets nor a necessary condition for a physical realization.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0714_v1.md#statement) | Both failures, the additional inverse bound, rates and scope. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0714_v1.md#argument) | Whole proof, including signed covariance and triangular decomposition. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0714_v1.md#rectangle) | Prescribed test, probability bounds and uniformity over exceptional sets. |
| [Finding](#finding) | [Sparse force](../../claims/Yin_C_F0714_v1.md#sparse) | Pointwise contradiction for every sublinear omission and reservation. |
| [Finding](#finding) | [Entry vectors](../../claims/Yin_C_F0710_v1.md#statement) | Which covariance hypothesis is relaxed and which array hypotheses remain. |
| [Finding](#finding) | [Rectangular estimates](../../claims/Yin_C_F0700_v1.md#statement) | Conditions (1)–(3) and conclusions (4)–(5). |
| [Finding](#finding) | [Positive observation](../../claims/Yin_C_F0706_v1.md#statement) | Scalar products, error (2) and residual dimension and estimate (3). |
| [Finding](#finding) | [Preparation](../../claims/Yin_C_F0706_v1.md#preparation) | Ordinary sites and reserved interval for one class. |
| [Finding](#finding) | [Marginal model](../../tasks/Yin_T_F0013_v2.md#input-model) | Single-letter normalization and truncation conditions. |
| [Finding](#finding) | [Drift equations](../../claims/Yin_C_F0702_v1.md#statement) | Force convention and bounded auxiliary substitutions. |
| [Finding](#finding) | [Expressions](../../claims/Yin_C_F0695_v1.md#statement) | Bounded words and permissible solution columns. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0680_v1.md#statement) | Translation space and diverging switching threshold. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Distinction between the auxiliary estimates and Task conclusions. |
