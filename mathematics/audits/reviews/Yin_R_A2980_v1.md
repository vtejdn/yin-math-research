---
author: Yin
---

# Independent review of the finite-orbit comparison for singular Gram matrices

## Finding

At 2027-01-02T00:06 UTC, an isolated agent for Yin reviewed the complete statement and argument of C2987 v1 against the logarithm convention and scope of A0006 v2.
The reviewer had no part in development and received the fixed mathematics and its necessary inputs without prior findings, assessments, development discussion or author defenses.
I found no mathematical gap in the comparison or the restricted uniform bound.
I checked the cited results as inputs at the uses below, with no claim of an independent review of their full proofs or of Task completion.

### Kernel and normalization

For either generator \(s\), (1) gives \(sQ\le Q\) by positivity.
Equality follows by faithfulness and trace invariance.
The Fourier coefficients of each entry of \(Q\) are square summable and constant on orbits, so they vanish outside \(K\) and \(E_KQ=Q\).
Bimodularity gives \(YQ=0\), while for \(H=\mathbf1_{\{0\}}(Y)\) one has \(\tau(HXH)=\tau(HYH)=0\), giving the converse inclusion.
For form values \(u,v\) of the two translates and \(q\) of \(Q\), the bound \(e^d\sqrt{uv}+q\le e^d\sqrt{(u+q)(v+q)}\) verifies (1) after filling.
The new columns contribute exactly \(Qg_1g_1^*Q=Q\).
Off-diagonal products disappear under \(E_K\) by bimodularity and distinctness of the cosets, without normality of \(K\).
Cauchy–Schwarz on the \(m\) adjoint summands gives both comparisons with the corresponding diagonal sums.

The shortest inverse words in the finite quotient have length at most \(b_0-1\).
Left multiplication permutes the \(b_0\) summands defining \(R^2/m\), and the identity term ensures injectivity.
For \(F=\widetilde A_i\) or \(\widetilde A\), the map \(R\xi\mapsto F^*\xi\) is contractive since \(FF^*\le R^2\).
Its unique continuous extension intertwines right translations, on the regular space of \(K\) for the individual coefficients and of \(G\) for the sum.
Taking adjoints and using injectivity identifies the sum of the coefficient factors times \(g_i\) with the global contraction.
Uniqueness also preserves \(\Gamma_0\)-invariance.
This checks the Douglas step directly in the rectangular sizes.
The copy reviewed linked this step to a decision anchor in C2980 v2.
The mathematical justification is in [C2980 v2, applying the estimate to (7)](../../claims/Yin_C_A2980_v2.md#applying-the-estimate-to-7) and [C2977, factoring out an invariant form](../../claims/Yin_C_A2977_v1.md#factoring-out-an-invariant-form).
I used that local argument and did not verify the original publication separately.

Dense range transfers (1) to \(P\) and permits cancellation in \(R^2=mR(\sum_h hY_0)R\).
Compression to right cosets and Cauchy–Schwarz transfer (1) to \(Y_0\).
For a fixed unit vector put \(f(g)=\langle(gY_0)\xi,\xi\rangle\).
Since \(Y_0\le I\), the [inverse step of C2983](../../claims/Yin_C_A2983_v1.md#passing-the-spectral-cuts) gives \(f(gs^{-1})\le e^d\sqrt{f(g)}\) without any displacement assumption.
The average in (5) gives one \(h\) per vector with \(f(h)\ge 1/(mb_0)\).
Iteration costs at most \(e^{2d}\), proving (6) uniformly, including the empty word case.
Only \(Y_0\) needs this gap.

### Loss and range of uniformity

The normalized coefficients have finite tuple orbit, the ratios are unchanged, and (5) supplies exactly \(\beta=1/(mb_0)\).
Thus [C2980 v2 (5)–(6)](../../claims/Yin_C_A2980_v2.md#the-spectral-estimate) applies under its two tests.
In the lamp case [C2985 (2)–(3)](../../claims/Yin_C_A2985_v1.md#the-bound) permits operator invariance and passes width \(m(w+k)\) to the [C2984 recursion](../../claims/Yin_C_A2984_v1.md#uniform-bound-from-one-orbit).
Increasing the length to \(b_0-1\) only increases or preserves \(C_0\) and its successors.
Both tail bounds give every positive logarithmic moment by integration, and the lamp bound integrates to \(eCL!\), including \(L=1\).

The common kernel, \(X\le mY\), invariant subalgebra factor \(R\), contraction \(P\) and (6) meet [C2986 (1)–(2)](../../claims/Yin_C_A2986_v1.md#a-relative-formula-before-omitting-zero) and [its (3)–(4)](../../claims/Yin_C_A2986_v1.md#changing-the-normalizing-form).
Hence the regularized difference gives the stated integral and vanishes precisely at \(X=Y\).
It equals \(\tau\log Y_0-\tau\log P\le B\), even when both omitted-zero logarithms are \(-\infty\).
Taking equal tail parameters in the first cut inequality and shifting by \(\log m\) in the reverse one gives the claimed equivalence for every positive moment order.

For integral square input set \(c_j=\sum_{g,i}|(A_g)_{ij}|\).
Summing the convolution bounds gives \(\|AA^*\|_{\ell^1}\le\sum_j c_j^2\le c^2\).
Restriction preserves integrality and the subgroup trace.
Polar decomposition off zero gives \(k\ell_0(X)=2\mathcal P_G(A)\), while positivity gives \(k\ell_0(Y)=\mathcal P_K(Y)\).
This verifies the sign and both factors in (3)–(4), including the zero matrix.
Each occupied coset costs at least one unit of \(c\), and the finite set of coefficient labels in \(K\) has finite orbit.
With only infinite site orbits, \(K=J\) and one may take \(b_0=1\), giving \(Y_0=I/m\) and \(D=-\log m-\tau\log P\).
For trivial \(J\) the lowest nonzero characteristic coefficient of \(Y\) has modulus at least one, also for singular \(Y\).
The one-position unitary example allows arbitrarily many occupied sites at \(c=1\) and has zero loss.
The uniform conclusion retains (1), the site bound and a common subgroup bound, so it does not settle the unrestricted questions in [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2987 v1 statement](../../claims/Yin_C_A2987_v1.md#statement) | Both hypotheses, comparison, moments, square integral specialization and uniformity limits. |
| [Finding](#finding) | [C2987 v1 argument](../../claims/Yin_C_A2987_v1.md#argument) | Entire argument including the cited input interfaces, constants, singular cases and Task normalization. |
