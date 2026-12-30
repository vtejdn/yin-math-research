---
author: Yin
---
# Absolute values under subgroup expectation and recovery by a filter

## Finding

At 2026-12-30T19:37 UTC I found the full statement and argument of C2597 v1 valid at the stated quantifiers.
I performed an initial isolated agent review outside proof development, with the fixed mathematical text, the A0006 v2 contract and the mathematical inputs from C1114, C2591 and C2592 listed below.
I received no prior assessment of this proof, development discussion or author defense.
I checked the direct uses of these inputs, taking their underlying results as given.

For the equivalences, \(|Q|=f(|Y|)\) for \(f(x)=x/(1+x^2)\), so \(f(x)^2\) vanishes exactly at zero and is bounded above by \(x\) on the positive half-line.
Testing the two positive expectations on projections over \(G\) by trace faithfulness gives equal kernels, including when \(Y=0\).
Order on this common support gives the claimed direction of the negative logarithm comparison.
Either original lower bound implies individual finiteness on every torsion-free group, so the torsion-free implication of C1114 rules out failure of integer ranks there.
In particular this applies to the amalgam in C2591 (4) with auxiliary group \(L\), intersection \(G\) and \(k+1\) copies, since a cyclically reduced word of length at least two has powers of unbounded reduced length.
At infinite cutoff the additive cost is at most \(k\log((k+1)d^2)\).
The coefficient sum bounds the norm of the resulting Gram matrix and hence controls its positive logarithmic integral at bounded size.
Conversely \(G=L\) and \(Y=T^*T\) double the loss while omitting the same null space.
Finitely many integral patterns at bounded size and coefficient sum give exactly the uniform existence statement, with no particular growth rate or effective bound deduced from mere existence.

The basis formula for \(e_0\) applies to the right kernel over \(\mathcal D_\Delta\), including the zero subspace.
It gives \(We_0=0\), hence \(WB=A\) and injectivity of \(B\).
For (6), the right factor in \(V'=V(I+V^*V)^{-1}\) is an affiliated unit.
The normalized expression is bounded at the marked limit too, using relative inverses to evaluate regular expressions everywhere.
The common marked copy of \(\Delta\) and local indicability persist by the finite word tests of C2592.
Joint moments with \(W\) force \(WV'=0\) there, whereas rank convergence preserves rank at least one for \((I-e_0)V'\) along any sequence of violations.
In C2592 (3) the independent basis elements occur on the right, so every coefficient column in the smaller division ring must itself be killed by \(W\).
This contradicts the surviving rank and proves eventual exact vanishing.

Collecting right cosets uses at most \(m+n\) blocks even with repetitions, missing observations on target cosets or no outside terms.
The nonzero entries of \(M\) give \(M^*M\) diagonal in blocks with multiplicities at most \(n\).
The finite elimination choices of C2591 apply over locally indicable \(K\), and its support formula over \(H\) makes \(M\Pi\) a member of a fixed finite list on each collecting pattern.
Faithfulness gives \(Q\Pi=0\), hence \(R\Pi=0\).
The error row has coefficients over \(H\) because \(E_G\) restricts to \(E_H\) on \(M_K\) and kills terms outside \(KG\).
Left normalization by \(L'\) keeps the distinct Fourier supports \(Hv_i\) orthogonal.
The normalized sum has norm at most \(\sqrt a\) and input width \(k\), so convergence in measure forces its trace square norm to vanish even with varying output height.
The same holds for the normalized row, whose squared singular values are \(x^2/(1+x^2)\) in terms of the original ones.
This recovers the row in measure without a norm bound on either filter.

Multiplying by \(\Pi\) kills the observed term by bimodularity.
The truncated left inverse of \(C_0\) has norm at most \(1/\nu\) and recovers the identity on the input except for \(\mathbf1_{[0,\nu)}(|C_0|)\), of trace at most \(\epsilon\) including the kernel.
Along putative violations with \(\epsilon\downarrow0\), this gives \(WM\Pi\to0\) in measure and then in trace square norm by the bound \(\sqrt n\|W\|\).
Applying (6) on a fixed subsequence of patterns proves the uniform tolerance in (7).
The identity weight works with \(\nu=1\).

Now \(B^*B\le n(F')^*UF'\) gives injectivity of \(UF'\) and costs at most \((k/2)\log n\) in the comparison.
C2591 (1) transfers injectivity to \(Z\) and adds at most \(J(E_H(Q^*Q))/2\).
The mixed products disappear under \(E_G\) since \(v_i^{-1}Kq\) misses \(G\) for every outside representative \(q\).
The full stack has squared norm \(b\), giving \(D_0\ge I+YY^*/b\).
Inverting and using \(2\sqrt b\,x\le b+x^2\) gives \(Z^2\le(\sqrt b/2)E_G|Y|\).
Thus (4) follows with
\[
 C=k\log n+\max_Q C_Q+k\log\max(1,\sqrt{m+n}/2),
\]
where \(C_Q\) bounds \(J(E_H(Q^*Q))\) for each of the finitely many formulas.
This comparison preserves injectivity even if \(J(B)=\infty\).
In that case \(Y=B\) uses the blocks of \(I-e_0\) with marks \(p_j\), giving zero error for \(B_0=W\).
Actual inverses persist on \(G_0\) by right cosets, so the graph comparison in C2591 preserves zero nullity and forces infinite loss for the integral Gram matrix without a rank hypothesis on \(G_0\).

For finite \(J(B)\), the state in (5) assigns any spectral projection \(S\) mass \(\mathrm t(SPS)/\beta\le\mathrm t(S)/\beta\).
This justifies logarithmic integrability and scalar Jensen even for noncommuting \(P\).
The infinite bound gives the trivial lower bound zero.
For positive approximants the identity filter gives eventual injectivity.
On the intersection used at threshold \(x-\eta\) the approximating mean has norm at most \(x-\eta/2\), so projection below \(x\) loses no further dimension.
Taking \(\eta\downarrow0\) and applying Fatou to the resulting lower tails proves the claimed obstruction with zero omitted.

The direct mathematical sources match their uses.
The discovery comparison is background and I did not audit it or the upstream proofs of the cited inputs.
No new substantive external premise was needed.
This finding leaves the value of \(J(B)\) for a given presentation open and supplies no completion verdict for A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2597 statement](../../claims/Yin_C_A2597_v1.md#statement) | Both equivalences, all fixed-target hypotheses, weighted and unweighted estimates and consequences. |
| [Finding](#finding) | [C2597 argument](../../claims/Yin_C_A2597_v1.md#argument) | Whole proof including (6), (7), the uniform constants, the converse and the limiting argument. |
| [Finding](#finding) | [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Torsion-free individual and template-uniform questions, summed trace and omitted zeros. |
| [Finding](#finding) | [C1114 statement](../../claims/Yin_C_A1114_v1.md#statement) | Contrapositive of the torsion-free divergence implication. |
| [Finding](#finding) | [C2591 statement](../../claims/Yin_C_A2591_v1.md#statement) | Comparisons (1) and (4), support over the intersection and uniform locally indicable bound. |
| [Finding](#finding) | [C2591 argument](../../claims/Yin_C_A2591_v1.md#argument) | Actual inverse choices, rectangular linearization, graph estimate and nullity on the original group. |
| [Finding](#finding) | [C2592 statement](../../claims/Yin_C_A2592_v1.md#statement) | Division closure, regular expressions, rank and joint moment convergence. |
| [Finding](#finding) | [C2592 argument](../../claims/Yin_C_A2592_v1.md#argument) | Marked compactness, projection formula and tensor injection (3) applied to the rational kernel. |
