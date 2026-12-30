---
author: Yin
---
# Independent review of the tree estimates and scalar root cost

## Finding

At 2026-12-30T19:58 UTC an isolated agent who had no part in developing the proof independently checked the full statement and argument of [C2601 v1](../../claims/Yin_C_A2601_v1.md#statement).
The agent read the contract, the fixed proof and the relevant mathematical passages listed below without consulting prior findings on this proof or development discussions.
The argument establishes the stated conclusions, with one minor wording issue about an upper bound described below.
The checks of earlier results concern their uses here and do not extend to an independent audit of their underlying sources.

For each diagonal entry of \(V\), the height map splits by sending the generator of \(\mathbb Z\) to \(s_{j2}\).
Left translation by \(s_{j1}^{-1}\) gives constant coefficient one and a bounded coefficient at height one over the kernel.
Thus C513 gives injectivity and nonnegative logarithm, and the norm gives the upper bound \(\log 3\).
Multiplicativity applies to the bounded factors even when the logarithm of the injective \(X\) is \(-\infty\).
Right cosets preserve the regular laws, the padding contributes zero and scaling contributes \(K\log\sqrt K\).
The bound on the coefficient sum follows by counting three terms per original coefficient in each of \(K\) output columns.

Distinct powers of \(v\) annul the traces of the off-diagonal entries under conjugation by \(W\), and the flat squared entries of \(C/\sqrt K\) give the same diagonal law at every site, including the scalar case.
In a reduced path the free letters cannot cancel across an input or across a passage through a coset with trivial \(H\)-displacement.
This proves acyclicity and ensures that each nonroot input occurs in exactly one child list.
Removing the parent edge gives \(TT^*=3I-ee^*\), hence the copied unit vector in (4) has squared norm \(2+\mu\) and supremum norm at most one.
This also gives the dual estimate at \(p=1\).
In (5) the coefficient at \(\mu=0\) is \(2\sqrt2\sinh(w\log 2)\), so a loss of at most \(3w/4\) leaves at least \(w\).
In (6) the ratio of the output weight to the child input weight is \(e^{-\sigma}\), and the remaining coefficient for \(0<\sigma\le1/2\) and \(\mu\le\sigma/4\) is at least \((3\sqrt2/4-1/2)\sigma\).

The same forest works for every \(1\le p<2\), with the cutoff chosen separately.
Below one the padding only decreases the normalized small spectral mass.
For \(Z^*Z\) the estimate applies to \((X^*X)UV\), the inverse of \(U^*\) has coefficient-space norm at most \(K^w\) by finite-dimensional norm comparison and translations, and the inverse letters give the scalar estimate for \(V^*\).
The factor \(K\) covers this loss even for arbitrary padding.
With the least permitted \(K\), the Gram matrix has coefficient sum at most \((3K\|X\|_{\ell^1})^2\) and twice the logarithm in (1).
Together with C2541 this gives both tests over the entire torsion-free class, allowing a change of group and with no uniform lower bound in \(p\) assumed.

For (8) and (9) one can take \(c=1/9\) and \(C_0=32\).
When \(\lambda\le1/2\), the depth satisfies \(\lambda N>t/4-\log 4\ge t/8\), while at most \(3S\) occupied cosets give \(\lambda\log(3S)>t/4\) and \(3S\le(2+S)^2\).
For larger \(\lambda\) the upper bounds follow from the truncation at one.
Conversely (10) leaves only the low spectral part and propagates at most \(1-\mu\) of each nonroot generation's squared norm.
For \(0<\mu\le1\) the proposed depth gives squared relative error at most \(7e^{-4t}+5B^2e^{-8t}<e^{-2t}\) and \(1+N\le9t/\mu\).
The lower bound is automatic for \(\mu=0\), and the upper bound in (8) holds trivially for infinite \(R\).
Finite truncation, taking a real or imaginary part and rational approximation preserve the required strict inequality with suitable choices.
The monotonicity of \(R\) gives measurability, and integration of the two rescaled tails yields (11) with uniform comparisons at bounded size and coefficient sum.
There is no reverse support estimate from the depth construction.

The two parts of the pencil are bounded by \(\sqrt3 B\) each and have integral matrix coefficients after scaling.
Generation phases remove the argument of \(\zeta\) while fixing the root.
In (14) the rank-one correction has denominator \(1-d/(3u)=(2+h(u))/3>0\).
At each finite depth the disjoint descendant trees allow separate approximations on a finitely supported child list, and density gives the unrestricted one-output infimum.
The decreasing iteration stays above the unique positive fixed point since \(h\) increases strictly from zero to one and \(2\phi\) is nondecreasing with supremum \(c_0\).
All finite columns occur at finite depth, giving the factor \(3/2\) in (15).
The support of \(D\) has normalized trace one, so the real branch in C1694 (1) applies at \(1-s=3r^2/(2+r^2)\) without a freeness hypothesis for the definition.
Substitution yields (13).

The quantile in (12) is \(h^{-1}(s)=2\chi(r(s))/(9r(s)^2)\).
The independent log ratio has finite absolute mean and mean zero, so adding it preserves the extended logarithmic integral even at \(-\infty\).
Squaring the modulus and normalizing the trace account for \(2/K\).
In the final area comparison, the cost of using only the root is exactly \(3\int x\,d\mu_D(x)\), as already computed at \(r=0\).
The phrase giving \(3B^2\) as this cost should be read as an upper bound, which suffices for the positive logarithm.
The integrable logarithm of \(r(s)^2\) and the two bounds on the radial Jacobian then give the claimed uniform equivalence.
These tests leave the general torsion-free bounds in the contract unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2601 v1 statement](../../claims/Yin_C_A2601_v1.md#statement) | All hypotheses, quantifiers, conclusions and limitations. |
| [Finding](#finding) | [C2601 v1 argument](../../claims/Yin_C_A2601_v1.md#argument) | Entire proof, including (1) through (15), uniformity and area comparison. |
| [Finding](#finding) | [C513 v1 logarithmic ring](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Height polynomial (2), multiplicativity and the injective convention. |
| [Finding](#finding) | [C2541 v1 consequences](../../claims/Yin_C_A2541_v1.md#consequences-for-the-original-questions) | Both reductions to injective inputs over the whole torsion-free class. |
| [Finding](#finding) | [C1694 v1 statement](../../claims/Yin_C_A1694_v1.md#statement) | Formula (1) and its real domain only. |
| [Finding](#finding) | [C1401 v1 statement](../../claims/Yin_C_A1401_v1.md#statement) | Comparison with the construction for one prescribed exponent. |
| [Finding](#finding) | [C1401 v1 tree](../../claims/Yin_C_A1401_v1.md#a-tree-with-two-degrees) | Comparison only. The new forest and bounds were checked directly. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace normalization and scope of the two torsion-free reductions. No completion review. |
