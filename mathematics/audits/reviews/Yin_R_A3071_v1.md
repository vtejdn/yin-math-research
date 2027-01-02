---
author: Yin
---

# Independent review of the two entropy estimates for a scalar unitary

## Finding

At 2027-01-02T11:04 UTC an isolated agent for Yin independently checked the full statement and argument of C3076 v1.
The reviewer had no part in developing the proof and received the fixed mathematics and the A0006 v2 contract without development discussions, defenses or prior findings on the proof.
The estimates, identities and equivalences hold as stated, subject to the supplied upstream results at the scopes below.
There is a minor ambiguity in how C3076 describes the difference formula from C2212.

### Conditional laws and logarithms

The spectral law of the positive affiliated operator gives full mass to finite \(x\), hence \(r=x/(1+x)<1\) almost surely even when \(\|R\|=1\).
In the product spectral representation the circle map has modulus one, so one may compute each Fourier coefficient by bounded integration without uniform convergence of the power series in \(x\).
The conditional distance from one is \((1-r)|1-u|/|1+ru|\).
The two logarithmic circle means in C3075 vanish for these parameters.
The distance is nonzero almost surely and its logarithm is bounded above by \(\log 2\), so conditioning gives the asserted omitted-zero logarithm even at infinite cost.
The inverse map has angle derivative \((1-r^2)/|1-r e^{i\phi}|^2\), giving the claimed density after averaging.

The constant term is \(r\) and the negative modes vanish.
The positive modes have modulus \((1-r^2)r^{n-1}\), maximized at \(r^2=(n-1)/(n+1)\) with value at most \(2/(n+1)\).
With \(t=r^2\), differentiating the geometric series and the generating function of the harmonic numbers inside the unit disc gives total mass one and expectation \(\mathbb E(h_N\mid x)=1-\log(1-t)\) under the weights \(n(1-t)^2t^{n-1}\).
At \(x=0\) the mass is entirely at \(n=1\).
Nonnegative summation and \(1-t=e^{-\ell}(1+r)\) give (3) without subtracting infinite quantities.

### The two entropy errors

The conditional point bound follows by comparing \(n t^{n-1}\) with \(\sum_{i=0}^{n-1}t^i\).
Counting integers below \(e^{\ell-b}\) and applying the mean bound above \(e^{\ell+b}\) give the same upper bound \(2e^{-b}\) on each tail.
For the angle, Haar mass \(e^{-\ell-b}\) and the density bound give the upper tail.
For \(0\le b<\ell\) the inverse half-angle formula gives the displayed complementary arctangent, bounded by \(4e^{-b}/\pi^2\) since \(1+2x\ge e^\ell\) and \(\tan y\ge y\) on this range.
The lower tail vanishes for \(b\ge\ell\).
Integrating and allowing a unit for rounding gives \(4+1\) for the frequency error and \(2+4/\pi^2+1<4\) for either angle error in (5).

The discrete reference weights have normalizers bounded by \(1+1/s\) on the nonnegative integers and \(1+2/(e-1)<3\) for the two-sided exponential.
The finite-set comparison passes to the limit by nonnegativity of the entropy and cross-entropy summands.
On the bin \(J=j\) the mean bound gives \(1+\log(2+2e^{j+1})\le j+4\), and the maximal atom gives \(j-\log 2\) from below.
Concavity thus gives \(H(N)\ge D-1-\log 2\) also for infinite \(D\).
For finite \(D\), \(H(J)\le1+\log(2+D)\) and the bin bound ensure finite joint entropy before factorization in the reverse order.
Translation by the observed \(W\) bounds \(H(J\mid N)\) by \(5+\log 3\).
Consequently \(H(N)-D-H(J)\) lies between \(-6-\log 6\) and \(4\).

Under Haar probability the normalizer of the truncated tilt is at most \((1-e^{-1})/(1-e^{-1/2})<2\).
The bounded-log comparison and monotone convergence give \(K\ge\mathbb E Z/2-\log 2\), hence \(K\ge D/2-3\) including infinity.
For finite \(D\), \(H(Z)\le H(J)+4+\log 3\) by encoding \(Z\) through \(J,Z-J\).
The bin comparison then gives \(K-D+H(J)\ge-8-\log 3-\log(1-e^{-1})>-10\).
Conversely, the conditional density bounds give an average entropy integral at most \(D+1+\log 2\).
Convexity and the bound \(1/e\) on the negative part ensure absolute integrability of the logarithms against the respective laws, including the mixture.
The posterior probabilities are defined almost everywhere for the output law.
Translation by \(Z\) bounds their average entropy by \(4+\log 3\).
Expanding them gives the upper error \(5+\log 6<10\), with the opposite sign of \(H(J)\) from the frequency estimate.
This proves the cancellation bound and both divergence assertions.

### Source applicability and the determinant questions

The comparison in C2212 uses \(b_n=\tau(R^{2n})\) and losses \(q_n=b_{n-1}-b_n\).
Precisely, \(p_n=n(q_n-q_{n+1})=n(b_{n-1}-2b_n+b_{n+1})\).
The phrase “second differences of the loss probabilities” should be read as second differences of the squared norms, or first differences of the losses.
The direct calculation already proves (1) for general \(X\), with \(b_\infty=0\) by bounded convergence.
Only the elementary reference-measure inequalities from C2212 and C2858 are used, both justified locally, so the group and Gaussian settings of those results impose no extra assumptions.
I found no missing substantive external input to the new argument.
I checked the cited mathematical interfaces without re-auditing the upstream constructions or their external sources.

The weighted logarithmic sum lies between \(D-\log 2\) and \(D+1\) by (3) and \(\log(n+1)\le h_n\le 1+\log(n+1)\).
Together with the entropy estimates this transfers each bound effectively in both directions.
C3075 (5) uses the summed matrix trace on the original input and a probability trace on the scalar extension, with \(2L_-(A)/k\le D\le2L_-(A)+k\log 2\).
The positive logarithmic part is bounded by \(k\log\max(1,\|A\|_{\ell^1})\), so the comparisons preserve each input and each size and coefficient budget, including evaluations of a fixed template.
The two central factors remain in the test even for a fixed input group.
The restriction to one universal finitely presented torsion-free group in C3075 concerns uniformity only.
For the unconditional scalar Gram element of C1114, the lower tail \(a t^{-1+\eta}\) forces \(L_-=\infty\), while (1) still has total mass one.
This verifies the unrestricted comparison and leaves the torsion-free questions unresolved.
This review covers the reduction only and supplies no completion finding for A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3076 v1 statement](../../claims/Yin_C_A3076_v1.md#statement) | All hypotheses, entropy estimates, identities, divergence and determinant tests. |
| [Finding](#finding) | [C3076 v1 argument](../../claims/Yin_C_A3076_v1.md#argument) | Whole proof, constants, limit passages, reference comparisons and applications. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted zero, group classes, input and uniform quantifiers for comparison. |
| [Finding](#finding) | [C3075 v1 statement](../../claims/Yin_C_A3075_v1.md#statement) | Scalar input, (3), (5), extensions, costs and restrictions. |
| [Finding](#finding) | [C3075 v1 circle calculation](../../claims/Yin_C_A3075_v1.md#the-circle-distribution) | Conditional angle and logarithm formulas for finite spectral values. |
| [Finding](#finding) | [C2212 v1 comparison](../../claims/Yin_C_A2212_v1.md#a-decreasing-distribution) | Difference identity and discrete reference probabilities. |
| [Finding](#finding) | [C2858 v1 density comparison](../../claims/Yin_C_A2858_v1.md#conditional-entropies-and-linear-prediction) | Nonnegativity of relative entropy and conditioning by concavity. |
| [Finding](#finding) | [C1114 v1 statement](../../claims/Yin_C_A1114_v1.md#statement) | Unconditional integral scalar Gram example and its divergent logarithmic moment. |
