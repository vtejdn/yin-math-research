---
author: Yin
---
# Integral matrix tests for the quotient lamp actions in C3038

## Finding

At 2027-01-02T06:37 UTC I independently reviewed the full [statement](../../claims/Yin_C_A3038_v1.md#statement) and [argument](../../claims/Yin_C_A3038_v1.md#argument) of C3038 v1 for Yin.
I had no part in developing the proof.
I received the fixed claim, the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) and the mathematical inputs cited below in isolation from development discussions, assessments and earlier reviews.
I find the argument valid, including the case of an infinite denominator in (1), at the stated scope of the quotient actions.

### The two kernels and the embeddings

In the initial projection the prefix of a word in the position letters indexes a conjugate of \(D_j\).
Distinct successive prefixes leave a nonidentity free syllable between the data syllables, and the retained \(z\) coordinate contributes nothing to the kernel.
In each [list of C3033](../../claims/Yin_C_A3033_v1.md#a-list-and-its-cost) the edge images of \((h,c)\) have coordinates \((h,c)\) and \((h\rho_e(c),c)\).
After projecting the data, either image can be the identity only if \(c=1\) and then \(h=1\), since the cyclic address subgroup survives and the other fixed subgroups are trivial.
Thus the kernel between lists has trivial edge stabilizers and vertex stabilizers conjugate to \(\ker\varphi\).
The [tree presentation in C399 v3](../../claims/Yin_C_A0399_v3.md#classes-and-tree-actions) applies without inversions, even with infinitely many orbits.
It gives these stabilizers as free factors together with the free group from edges outside a spanning tree.
The [different projection in C2792](../../claims/Yin_C_A2792_v1.md#the-kernel-of-a-list) gives local indicability of the quotient list by the [free kernel of the retraction](../../claims/Yin_C_A2792_v1.md#local-indicability-for-the-terminal-tests) and two extensions.

Retaining a direct factor leaves the kernel unchanged.
At free products the tree calculation applies with trivial edges.
The map from the free product of the quotients to their direct product has free kernel and locally indicable image, as in [C3033](../../claims/Yin_C_A3033_v1.md#operations-on-the-lengths).
The selected quotient actions in the [finite system of C3034](../../claims/Yin_C_A3034_v1.md#the-two-actions-on-the-address-lamps) and [both systems on all scales of C3035](../../claims/Yin_C_A3035_v1.md#the-choice-of-action) factor on the whole lamp group.
This includes the free permutations and the commuting dilation in the smooth case.
Consequently \((a,g)\mapsto(a,\bar g)\) is a homomorphism, with kernel exactly the acting kernel and locally indicable quotient by the torsion-free abelian lamp extension.

There are only countably many scales, letters and tree orbits.
Two distinct [free position letters](../../claims/Yin_C_A3033_v1.md#starting-with-arbitrary-data) exist even at \(R_j=2\) by the separate padded entries, and all vertex inclusions preserve their free product with the data.
This gives \(W\hookrightarrow\Gamma\).
For \(N\hookrightarrow W\), assign each data copy and each free generator its own positive integer \(n\).
In a reduced word in the assigned conjugates the intervening powers \(u^{n'-n}\) are nontrivial, establishing injectivity without requiring compatibility of the two embeddings.

### Ranks, coefficients and logarithms

Right cosets preserve the regular spectral law with the sum trace.
Thus every finite denominator for \(\Gamma\) works on \(W\) and then on \(N\).
Conversely a finite denominator on \(N\) passes to \(\Gamma\) by [C1436 (1)](../../claims/Yin_C_A1436_v1.md#statement).
The two cyclic factors ensure the nontriviality condition in [C1026 (2) and (4)](../../claims/Yin_C_A1026_v1.md#free-products) even for trivial data.
Their Laurent matrices have integral generic ranks and integrable logarithms off zero, and their fields are rational.
The sum of the vertex rank groups therefore has exactly the common denominators of the \(kF\)-ranks on the data, including the possibility of no finite common denominator.

By [C1025](../../claims/Yin_C_A1025_v1.md#groups-and-fields), \(F(N)\subseteq F(W)=F\subseteq F(\Gamma)\).
The field \(F\) is real, so \(kF\) is conjugation-stable.
Reapplying the free product rank formula gives \(d_{kF}(W)=d_k(W)\) since \((kF)F=kF\).
In the finite case this bounds \(d_{kF(N)}(N)\) by restriction of both group and scalars, verifying the stronger premise of [C3037 (3)](../../claims/Yin_C_A3037_v1.md#the-field-in-free-product-tests) before the field equality is used.
[C1437 (2)](../../claims/Yin_C_A1437_v1.md#group-extensions) and the two embeddings give the determinant-class equivalence between \(\Gamma\) and \(W\).
The equivalence between \(W\) and the simultaneous vertex tests over \(kF\) uses C1026 (4) alone and survives an infinite denominator.

Clearing a positive integer denominator \(q\) changes the logarithm by \(r(X)\log q\) and leaves the kernel unchanged.
Zero padding preserves the positive singular values when a square matrix is required.
A witness on \(W\) uses finitely many factors by finite support.
For the separate direct product assertion, take the collection \(D_j\) in [C2478 (3)](../../claims/Yin_C_A2478_v1.md#determinant-class), allowing all finite repetitions.
If all these products had integral determinant class, every \(D_j\) would have determinant class over the common algebraically closed field there.
That field contains \(F\) by [C2478 (2)](../../claims/Yin_C_A2478_v1.md#rank-over-the-common-field) and [minimality in C1025](../../claims/Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group), contradicting failure on \(W\).
No embedding of those products is needed.
If \(d_{\mathbb Q}(W)=\infty\), integrality of all complex ranks on all \(D_j\) would instead give denominator one by (1).
Each \(D_j\) is torsion-free, and nonintegral range rank gives nonintegral nullity by subtraction from the column number.
This meets the conditional hypothesis of [C1114](../../claims/Yin_C_A1114_v1.md#statement), which can give a witness on a different group.

### Uniformity and scope

The common divisibility assumption gives \(d_{\mathbb Q}(N)\mid d\) in every instance.
The embedding in \(W\) preserves the dimensions and coefficient sum of every kernel test, so [C1440 (2)](../../claims/Yin_C_A1440_v1.md#integral-consequence) gives exactly \(-L(1+C+L\log L)\) with \(L=L(n,m,d)\).
The reverse bound follows by restriction.
At bounded dimensions and coefficient sum, placing signed individual labels gives finitely many templates with arbitrary, possibly coincident, evaluations.
Taking their maximum loss requires no algorithm for the individual bounds.
This proves the stated family equivalence without a length condition and without asserting uniform estimates from the separate factors.

I found the cited fixed mathematical inputs sufficient for these uses.
I checked their hypotheses and application here, taking the upstream results as given without a fresh audit of their proof chains or original literature.
The comparison and smooth coefficients have infinite support, so their logarithmic losses alone supply no integral witness.
This review covers the reduction in C3038 and leaves the general questions of A0006 v2 outside its verdict.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C3038 v1 statement](../../claims/Yin_C_A3038_v1.md#statement) | All three quotient-action systems, embeddings, (1)–(3), individual consequences and family quantifiers. |
| [Finding](#finding) | [C3038 v1 argument](../../claims/Yin_C_A3038_v1.md#argument) | Entire proof and applicability of the fixed inputs cited in the finding. |
