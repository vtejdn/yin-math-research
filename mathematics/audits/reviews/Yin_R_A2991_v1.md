---
author: Yin
---

# Independent review of moment recovery from scalar tensor mixtures

## Finding

At 2027-01-02T01:44 UTC an isolated agent for Yin independently checked the entire statement and argument of [C2998 v1](../../claims/Yin_C_A2998_v1.md#statement) and found no gap in either estimate or its consequences.
The reviewer had no role in developing the proof.
The initial inputs were the fixed claim, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for scope and the applicable rules.
The reviewer then inspected the cited mathematics in C1192, C2973 and C832 and the binary gain convention and formula in C2972.
No prior findings on this claim, development discussions or author defenses were supplied or used.

### Normalization and coefficient extraction

Each of the given finite tuples has a strictly positive common lower bound for its letters, so the mixtures are boundedly invertible even on the boundary of the probability simplex.
For \(P=(A^{1/2})^{\otimes N}\) and the normalized mixture \(H\), [C1192](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) gives \(\frac{d}{ds}\tau^{\otimes N}\log(P^s H P^s)=2\tau^{\otimes N}\log P=2Nv(A)\).
The path stays in a compact positive spectral interval even when \(P\) has spectrum below one.
This proves (3) with the stated factor of two.
The identity \(\sum_i X_i=lI\) bounds all letters by \(lI\) and makes every independent uniform position contribute the identity.
For \(N=qj+s\) with \(0\le s<j\le N\), the repeated block law thus has gain \(qjF_j/N\) and \(qj/N>1/2\).

Independent uniforms at the stars in each row give exactly \(T_i\).
In a product of rows, tensor multiplication uses the same permutation in all columns, and the product trace multiplies their ordered moments.
All \(d!\) permutations enter the coefficient of \(\prod_i t_i\), with factor \((-1)^{d-1}/d\) from the logarithm.
This gives (4) with the stated multiplier, even for repeated rows.
The scalar normalization term cancels between tuples.
For errors at most \(\delta\) in the lifted tests, each difference of trace logarithms at level \(j\) is at most \(4j\delta\).
With \(h=Dul^{D-1}\le1/2\), the alternating sum after division by \(u^d\) has error at most
\[
  2^d u^{-d}\bigl(4j\delta+4h^{d+1}\bigr)
\]
before division by \((d-1)!\).
Indeed a surviving monomial must contain every variable, and the two norm tails contribute at most \(4h^{d+1}\) at each vertex.
For the rational step in the claim, \(\delta u^{-d}=O_{l,D}(\varepsilon^{D+1-d})\) and \(u=O_{l,D}(\varepsilon)\).
Taking all arrays and vertices uses at most \(\sum_{d=1}^D\sum_{j=1}^{D-1}2^d(l+1)^{dj}\) tests, omitting \(j>N\).
The uniform summand gives full support, and repetition and padding preserve rationality and full support.
Thus neither the count nor the required precision of the gains per factor deteriorates with \(N\).

### Order and orientation

For two letters, cyclicity makes \(a,b\) real and expansion gives \(\|UV-VU\|_2^2=2(a-b)\).
Two of the six placements of the two \(U\)'s alternate.
The first two permutation moments therefore determine the mean \(a-g/3\) and variance \(2g^2/9\), including the case \(g=0\).
The nonnegative square root gives (6) from errors of order \(\varepsilon\) in those moments.
Both columns needed here are available already at \(D=4,\ N=2\).
When the maximal \(g\) is small, (6) bounds every commutator in both tuples by \(O_{l,D}(\varepsilon^{1/(4D)})\) in trace \(L^2\).
The other factors in each adjacent swap have product norm at most \(l^{d-2}\), so comparison with the permutation average works also for complex moments.

Otherwise each factor in (7) selects precisely one alternation condition and contributes \(g\) on it.
Starting at \(1\), consecutive intermediate indices must be on the same arc to \(d\), in increasing order when that arc is traversed from \(1\).
The overlap of successive pairs forces the same arc throughout.
For \(d\ge3\) there are \(2d\) permissible permutations, counting all starts, with equally many in each orientation.
At \(d=3\) this counts every permutation, and at \(d=1,2\) the moments are already real.
Padding by identities preserves cyclic order and reversal for each word.
In particular reversal conjugates both factors together, giving \(\Re(\mu(w)\mu(v))\) in (8).

At \(d=D\) the expansion of (7) uses at most \(D-2\) columns with one word and \(D-1\) with two.
All factors in these finite sums are bounded in terms of \(l,D\).
The changes in \(a\), in the averages (4) and in replacing \((g')^{D-3}\) by \(g^{D-3}\) therefore cost \(O_{l,D}(\sqrt{\varepsilon})\) in total.
Only the first tuple needs the lower bound on \(g\).
Division by \(p_Dg^{D-3}\) gives order \(\varepsilon^{3/(2D)}\), sufficient for (9).

Subtracting the real part of each product from the product of real parts yields the entries \(x_wx_v\) with the correct sign.
If \(R>\sqrt H\), the diagonal estimate at a largest coordinate gives a nonzero corresponding entry and a difference of moduli at most \(\sqrt H\).
After aligning this entry, the mixed estimates give \(R|x_w-x'_w|\le H+R\sqrt H\) for every \(w\).
For \(R\le\sqrt H\) either sign gives the same \(2\sqrt H\) bound on the differences.
Together with the real estimates this yields the two stated powers of \(\delta\).

### Consequences and source scope

The zero error case follows by decreasing the positive tolerance, and \(|\mu(w)|\le l^{|w|}\) handles errors above one.
The fixed-degree estimates are uniform along any sequence of orders tending to infinity.
For equality in all degrees, one sign recurs at unbounded degrees and hence works for all words.
Conversely the moments of each positive mixture are unchanged by simultaneous conjugation since its power traces are real.
Its compact spectral support away from zero suffices to determine its trace logarithm separately at each order.
The uniform law has zero centered gain, so subtracting its value from any comparison with distribution-independent offsets costs at most twice the error.

The first-letter comparison uses exactly the gain in [C2972](../../claims/Yin_C_A2972_v1.md#all-binary-tensor-mixtures).
Its [tensor formula](../../claims/Yin_C_A2972_v1.md#tensor-mixtures-with-arbitrary-correlations) follows by the same congruence with the first letter in place of \(A\).
Conditioning on other positions gives nonnegative coefficients with positive sum, so [C2973 (1)](../../claims/Yin_C_A2973_v1.md#conditional-weights) applies to arbitrary binary laws, with product laws attaining the single-weight comparison.
The cyclic matrix construction in [C832](../../claims/Yin_C_A0832_v1.md#finite-coefficients-at-the-zero-pencil) is a comparison only.
These locators cover the cited uses, and the remaining deductions are direct calculations with no further substantive external theorem required.
This review covers the upstream interfaces used here and does not certify the other results of those claims or resolve the determinant lower bounds in the Task contract.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2998 v1 statement](../../claims/Yin_C_A2998_v1.md#statement) | All hypotheses, estimates, order thresholds, finite tests and consequences. |
| [Finding](#finding) | [C2998 v1 argument](../../claims/Yin_C_A2998_v1.md#argument) | Entire proof including the common permutation, alternation tests, small commutators, common conjugation and uniform errors. |
| [Finding](#finding) | [C1192 v1 congruence](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) | Trace differentiation on bounded positive invertible paths. |
| [Finding](#finding) | [C2973 v1 conditional weights](../../claims/Yin_C_A2973_v1.md#conditional-weights) | Binary comparison (1) with first-letter subtraction. |
| [Finding](#finding) | [C2973 v1 argument](../../claims/Yin_C_A2973_v1.md#replacing-a-single-position) | Conditioning and product laws for (1). |
| [Finding](#finding) | [C2972 v1 gain](../../claims/Yin_C_A2972_v1.md#all-binary-tensor-mixtures) | First-letter convention and product trace. |
| [Finding](#finding) | [C2972 v1 formula](../../claims/Yin_C_A2972_v1.md#tensor-mixtures-with-arbitrary-correlations) | Relative spectral representation in (4). |
| [Finding](#finding) | [C832 v1 cyclic coefficients](../../claims/Yin_C_A0832_v1.md#finite-coefficients-at-the-zero-pencil) | Comparison with matrix pencils only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Scope of this intermediate result only. |
