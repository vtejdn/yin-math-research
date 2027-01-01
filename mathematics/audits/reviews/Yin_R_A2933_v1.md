---
author: Yin
---

# Independent review of the quotient support and normalization argument in C2943

## Finding

At 2027-01-01T19:05 UTC a separate agent for Yin, uninvolved in developing the proof, independently checked the full statement and argument of C2943 v1.
The initial inputs were the fixed mathematics, the A0006 v2 contract and the applicable rules.
The reviewer saw no prior verdicts on C2943, development discussions or author defenses.

**Mathematical conclusion.**
Both the small spectral tail under (1) and the obstruction to (4) under (3) follow with the stated quantifiers.
The proof permits infinite support inside each occupied coset and requires torsion-freeness only of the quotient.
Neither assertion resolves the individual or uniform determinant bounds in A0006 v2.
In particular, a tail of order \(o(1/t)\) need not be integrable.

### The two ends of a word

For the quotient map \(\pi:G\to\Gamma\), the subgroup used in \(E^J\) is \(\pi^{-1}J\).
The [compression in C2075](../../claims/Yin_C_A2075_v1.md#restricting-positive-matrices) applies to bounded convolutions there, and successive compressions intersect the retained label sets.
Removing the rightmost letter gives \(J_r=J_{r'}\cap rH\), with the last restriction redundant on \(rP\).
Compression of the square and the generator bound therefore give \(T_r^2\le C T_{r'}\).
The [positive square root argument](../../claims/Yin_C_A2075_v1.md#the-estimate-at-a-single-signed-square) yields the constant \(C^{1-2^{-|r|}}\le C\), including the empty word.

Adding a letter on the left instead gives \(T_{sr}=E^H(sT_r)\).
The automorphism permutes entire quotient cosets and the expectation deletes whole cosets.
Thus each summand in the finite support count can only decrease.
At a minimizing \(v\), a loss for any \(u\) along any continuation \(w\) would lower the sum for \(wv\).
This proves equality of the transported operators, including every coefficient in each retained coset.
Their supports lie in \(D\), which is forward invariant since \(ws\) is positive whenever \(w\) is.
The identity coset survives throughout, so averaging retains \(v(\sum_u uY)/|I|\).
The longest \(u\) gives the smallest exponent in (6) and hence a common upper bound for a contraction.
This verifies the adaptation of [C2771](../../claims/Yin_C_A2771_v1.md#keeping-an-explicit-exponent) without imposing its finite group-ring support assumption.

### Operator coefficients and the common projection

Normality of \(K\) makes the product of two parts \(gD_1,hD_2\), with \(D_i\) over \(K\), equal to \(gh(h^{-1}D_1h)D_2\) on the predicted coset.
Compression bounds each part of \(B\) by one in norm, and right multiplication by \((wE_KB)^{-1}\) preserves its transported coset with norm cost at most \(L\).
This order cancels the identity part in \(Z_w\) and puts the inverse on the left in \(Z_w^*Q-Q\).
For \(|w|\le n\), the inequality \((wB)^2\le wB\) and (6) give \(\|(wB)Q\|_2^2\le C e^{-\alpha T}\mathrm tQ\).
The same fixed \(T\) works for both lengths.

If only the identity coset occurs, the approximation by \(Z_w^*Q=0\) already contradicts \(\mathrm tQ>0\).
Otherwise [C2942 (3)](../../claims/Yin_C_A2942_v1.md#large-sets-of-words) applies in \(\Gamma\) to the fixed finite nonidentity support in \(D\), along a subsequence of the offending lengths.
For fixed \(x,y\), let \(m_z\) count ordered pairs with \(w(x)u'(y)^{-1}=z\).
The part of the averaged product on \(z\) has Hilbert norm at most \(\sqrt{k}L^2m_z/|U_n|^2\).
Orthogonality between different cosets gives exactly the scalar squared-norm majorant in C2943, even when the operator coefficients depend on both words.
The two errors of relative size \(1/8\) cost at most \((2/8+1/64)\mathrm tQ\) in the inner product.
Consequently \(2^n\mathrm tQ\to0\) on that subsequence, contradicting \(2^n>t/(2T)\) and the positive lower bound on \(t\,\mathrm tQ\).
This checks the [common projection argument](../../claims/Yin_C_A2942_v1.md#the-common-projection) also at a possible kernel.

### Normalization without a bounded inverse

Equal support traces for a square operator give injectivity of \(A^*\), and compression of the strictly positive quadratic form of \(X\) gives injectivity of \(Y\) on every right coset.
Including the empty word gives \(Y\le Z\).
The convex hull in (3) is uniformly bounded in operator norm.
Convergence of the identity columns in Hilbert norm gives convergence on all their right translates, hence strong convergence by density and the uniform bound.
The closed hull thus retains both order bounds.
Its unique minimum norm element \(M\) is fixed by each letter since each acts isometrically into the hull, hence also by the inverses.
Conversely, comparability with an invariant form gives (3) by composing the two comparison bounds.

For each occupied coset \(x\) of \(X\), the only block pairs it contributes are \(y,xy\).
The two diagonal forms in the positivity estimate are those of \(Y\), and \(y\mapsto xy\) permutes the cosets.
Summing Cauchy–Schwarz first over \(y\) and then over \(x\) gives \(X\le sY\le scM\), regardless of the support of \(A\).
Writing \(R=M^{1/2}\), this bounds the map \(R\xi\mapsto A^*\xi\) by \(\sqrt{sc}\).
The extension from the dense range still intertwines right translations, so its adjoint \(V\) is a bounded group matrix and \(A=RV\).
Injectivity passes to \(V\) and then to \(V^*\) by finiteness of the trace.

On each coset \(R\) is injective with dense range.
Thus the block \(R_z P_{zy}R_y\) vanishes exactly when \(P_{zy}\) does, preserving quotient support and the original \(H,D\).
Bimodularity and invariance give \(R^2\le cZ=sc^2 R(\sum_u u(E_KP))R\).
Testing on the dense range gives the claimed gap, with division by the maximal multiplicity sufficient if repetitions are removed.
The same injectivity and density cancel \(R\) on both sides of (4).
Both products with the adjoint of the resulting identity for \(P=WW^*\) give the generator bounds after applying \(a,b\), since \(W=V/\sqrt{sc}\) is contractive.

### Spectral contradiction and scope of the inputs

In [C1327 (4)–(5)](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) the two products are \(P/q\) and \(P\), with \(d=\log q\) and normalized trace \(\mathrm t/k\).
The phase \(\lambda/q\) leaves singular laws unchanged.
Polar decomposition and trace preservation give all four injective factors the law of \(P^{1/2}\) in singular values.
At \(t/2\) the sum of the two strict tails times \(t/2\) is \(t\,\mathrm t\mathbf1_{[0,e^{-t})}(P)/k\).
Closing the upper endpoint can only increase the mass, so the lower limit is at least \(k\log q\) for the summed expression in C2943.
This contradicts (2) without any assumption of determinant class.

A finite orbit is permuted by the two letters, so positive representatives with the empty word for \(Y\) give an invariant sum.
Finite support of \(X\) in \(G\) and finite orbits of its labels in \(K\) suffice for that orbit condition.
For \(K=G\) the point test is vacuous and every allowed list must fail (3) in a realization.
For \(K=\{1\}\) the identity coefficient is positive definite and invariant, leaving just the quotient hypotheses and the support restriction on \(X\).

**Sources and limits.**
The cited fixed inputs cover the uses checked above.
The [Gram argument of C2771](../../claims/Yin_C_A2771_v1.md#the-gram-equation) supplies a comparison for the normalization of the tail, while C1327 applies directly to the bounded factors.
No missing source or mathematical dependency was found in the new argument.
This review takes the upstream results at their stated scopes and does not independently certify their full proof chains or the original external literature.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2943 v1 statement](../../claims/Yin_C_A2943_v1.md#statement) | Both conditional conclusions, all support and orbit assumptions, and the two extreme subgroups. |
| [Finding](#finding) | [C2943 v1 argument](../../claims/Yin_C_A2943_v1.md#argument) | Whole proof, including both word operations, operator coefficients, invariant form, normalization and spectral limits. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope and trace conventions only. |
| [Finding](#finding) | [C2942 v1 word estimate](../../claims/Yin_C_A2942_v1.md#large-sets-of-words) | Point hypothesis and subsequence conclusion (3) in the quotient. |
| [Finding](#finding) | [C2942 v1 projection](../../claims/Yin_C_A2942_v1.md#the-common-projection) | Adaptation to the two averages with varying coefficients. |
| [Finding](#finding) | [C2075 v1 compression](../../claims/Yin_C_A2075_v1.md#restricting-positive-matrices) | Subgroup restriction and the scope of the prior coset estimate. |
| [Finding](#finding) | [C2075 v1 square root](../../claims/Yin_C_A2075_v1.md#the-estimate-at-a-single-signed-square) | Compression square inequality and monotonicity on positive operators. |
| [Finding](#finding) | [C2771 v1 restrictions](../../claims/Yin_C_A2771_v1.md#keeping-an-explicit-exponent) | Order of letters and successive subgroup restrictions. |
| [Finding](#finding) | [C2771 v1 Gram equation](../../claims/Yin_C_A2771_v1.md#the-gram-equation) | Comparison of the generator bounds and the trace conversion. |
| [Finding](#finding) | [C1327 v1 products](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) | Applicability of (4)–(5) to bounded injective contractions with matching singular laws. |
