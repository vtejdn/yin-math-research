---
author: Yin
---

# Review of the two-coordinate quantile and one-coordinate logarithmic bound

## Finding

At 2026-12-24T15:37 UTC I independently checked the full statement and proof of [C1702 v1 through its initial decision](../../claims/Yin_C_A1702_v1.md#decision-initial) for Yin.
I worked in a separate context and took no part in developing the proof.
I read the submission first and then its mathematical inputs at the uses below, without proposer discussions, defenses or prior findings on the submission.
Both equivalences, the assertion at failure and the effective transfer for the joint test pass.

The lower row bound makes every row nonzero and the upper bound controls each coefficient by \(q\).
Thus \(M=2^{\lceil h\delta\rceil}\) bounds the size and \(qM\) bounds the coefficient sum of the square part \(T\).
C1699 gives equality of nullities and the upper comparison at every \(0<v<1\).
At these bounds there are finitely many integral templates up to naming the support, and passing to the generated marked subgroup preserves the trace.
The continuous moments in C1398 decrease uniformly to continuous nullity on each compact marked space, giving uniform decay of the punctured mass and hence of \(N_T\) on the injective subfamily.

For the determinant implication, integrating the upper comparison costs at most \(m\log q-\mathcal P_U(T)\), since the integral for a singular value \(x>0\) is \(\log(q/x)\).
With an integer lower bound \(-C\le0\) at the preceding complexity, this cost is at most \(H=hM+C\).
Thus \(F_h=2H\) suffices because \(-\mathrm t\log D_1\) is twice the integral for the square root of the block.
Monotonicity bounds the two-coordinate mass at \(v\) by \(H/\log(1/v)\), so a dyadic cutoff with exponent greater than \(2H/\alpha_h\) works for any prescribed computable rational margins.

For the induction, square injectivity implies adjoint injectivity by polar decomposition and faithfulness of the finite trace.
Consequently \(J=T_0T_0^*\) is injective with coefficient sum at most \(l^2\).
Intersecting the low space of \(TT^*\) with the first \(k-1\) coordinates loses at most one unit of summed trace.
The intersection is disjoint from the spectral space of \(J\) strictly above \((w')^2/4\) by the quadratic form comparison.
This includes possible atoms at the cutoff and gives the asserted loss \(1+\beta'\), since \((w')^2/4<w'\).
At \(k=1\) the sole unpadded coordinate costs at most one and the padding has no mass below one.

In both uses \(A\) is an injective contraction and \(0<s<1\).
The strict margin yields \(b=s\eta/(3m)>0\) by rationalizing the square root in C1699, including when \(m=p=2\).
The union of the two finite presentations on disjoint generators presents the free product.
Both factors are torsion-free and positive powers of a cyclically reduced word of syllable length at least two stay reduced and nonempty.
Its embedding in \(U\) preserves the laws by right cosets, even if it moves the original copy of \(U\).
The integral matrix \(mlK_0\) has coefficient sum at most \(ml(1+m-k)+pm^2l\) and output Gram bound at least \(b^2I\).
C1700 therefore gives a common searchable \(h\) and preserves the kernel.
Comparison on the original \(K_0\) gives (5) with an injective block, independently of the size of the normalizing factor.
The search needs neither a computable embedding nor a rate for \(\sigma(h)/h\to0\).

For \(p=2\) the margin is \(1-\beta'\), and \(N_T(bv_h)\le N_A(bv_h)\) since \(l\ge1\).
For \(j\) copies the summed mass is multiplied by \(j\), while the output bound at \((jk,jl)\) remains strictly below one.
Taking the minimum cutoff over finitely many sizes gives C1398's vanishing normalized tail on its subfamily.
No uniform separation of the \(\alpha_h\) from one is required.
If every scale admitted some cutoff with supremum below one, lowering it to a positive rational and increasing the bound to a rational below one would give the varying test, including at empty scales.
This verifies the order of quantifiers at failure.

For \(p=1\) the new margin \(1-\beta(k,l)\) is positive at the same size.
Below \(b\), substitution \(v=bu\) in (5) bounds the integral by \(-\mathrm t\log D_1/2\), and above \(b\) the cost is at most \(m\log(1/b)\).
The padded identities contribute zero to the logarithm, so \(-m/b-F_h\) is a valid lower bound for \(\mathcal P_U(T)\) since \(k\log l\ge0\).
C1397 excludes failure of the finite-presentation rank assertion before its equality of infima is used.
The maximum of the resulting costs over the finitely many sizes is effective and covers singular integral matrices with the omitted-zero convention.
Coefficient sum zero gives integral zero directly.

I verified the cited mathematical interfaces at the selected decisions below and found no missing substantive input.
I accepted their established results without a new audit of their full proofs or original sources.
In the submitted introduction the link called “continuity problem” pointed to [A0004](../../tasks/Yin_T_A0004_v2.md#contract), whose contract asks for integer kernel dimensions on finitely presented torsion-free groups.
The proof uses that assertion in the correct sense through C1397 and uses C1398 for marked continuity.
This distinction affects the introductory description only.
The review establishes the reductions and does not decide either underlying question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1702_v1.md#statement) | Both tests, all scales, fixed and varying margins, the failure quantifiers and computable bounds. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1702_v1.md#argument) | Whole proof including both uses of the free columns, the size induction, amplification and logarithmic integration. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Existence of a finitely presented torsion-free group containing all such groups. |
| [Finding](#finding) | [C1397](../../claims/Yin_C_A1397_v1.md#decision-reviewed-injective-reduction) | Part 3, the injective divergent witness and the conditional equality of infima at unchanged bounds. |
| [Finding](#finding) | [C1398](../../claims/Yin_C_A1398_v1.md#decision-reviewed-quantile) | Uniform moment estimate for arbitrary integral templates and equivalence of conditions 1 and 2. |
| [Finding](#finding) | [C1699](../../claims/Yin_C_A1699_v1.md#decision-reviewed-free-columns) | Nullities, both distribution comparisons, the free column gap and the integral coefficient estimate. |
| [Finding](#finding) | [C1700](../../claims/Yin_C_A1700_v1.md#decision-reviewed-dyadic-rows) | Coefficient bound and common effective dyadic normalization preserving the kernel. |
