---
author: Yin
---

# Independent review of central specialization in completed group algebras

## Finding

At 2026-12-21T13:46 UTC I found that the [argument of C1094 v1](../../claims/Yin_C_A1094_v1.md#argument) establishes all four parts of its [statement](../../claims/Yin_C_A1094_v1.md#statement).
I checked the working file with Git blob ID `22c888a52b0389dc4826c4344a3002c059b7b43e`.
I worked for Yin in a separate agent context and took no part in development or repair.
I formed my initial findings from the statement, proof, applicable rules, human objective and necessary mathematical inputs before consulting assessment decisions and earlier reviews.
I received no development dialogue or author defense.
This review covers the Claim only.

### Stable finiteness before specialization

Finite support at each precision gives the integral coefficient families, and the bound on a family in \(c_0(J,\mathbb Q_p)\) supplies a common power of \(p\) clearing its denominators.
The ultrametric product bound on finite sums extends convolution and the coset sums to the completions.
For a finite index subgroup, the entries of any one column of the regular matrix recover the coefficients after a translation and a partition into cosets.
This gives an injective unital map, so stable finiteness passes to the overgroup as well as to subgroups by inclusion.
In a directed union the supports of both finite approximations fit into one member at each stage.
Once the product error has norm less than one, its geometric correction lies in that member's completion and tends to the identity as the error tends to zero.
This justifies taking the limit of the reverse identities.

Every nonzero family has a coefficient of maximum norm.
After scaling to norm one, all but finitely many coefficients have norm at most \(1/2\).
Thus the coefficients of norm strictly below one admit a uniform bound below one.
The finite nonzero reduction therefore survives in some finite quotient of a residually finite group, even for a nondiscrete valuation.
The finite regular representations separate the completed algebra.

In the kernel argument, each fixed monomial coefficient in C744 is a sum with integral weights and hence extends continuously on a coset.
For a finite reduction, independence in each free or free abelian factor in turn gives independence in their direct product, since a monomial specifies one monomial per factor.
On a coset containing a coefficient of norm one, the nonzero reduction thus detects a nonzero expansion coefficient.
For density in the kernel, a finite approximation has coset sums bounded by the error and supported on finitely many cosets.
Subtracting those sums at the representatives stays within that error.
In multiplying \(h\) such kernel elements of finite support, conjugation preserves the augmentation ideal and the discrepancy in the product of representatives multiplies its \(h\)-th power by a group element.
The degree bound below \(h\) survives both that multiplication and passage to limits.
This proves separation for nonsplit extensions, so an idempotent matrix defect in the kernel vanishes.

The punctured groups in C755 and the full groups \(Q\) in C1091 map onto residually finite label groups with free kernels.
The quotient of a nonempty finite product of the central kernels by tuples of exponent sum zero is infinite cyclic, and each finite central product embeds in the larger ones by the same sum test.
This gives the second application to free abelian kernels and justifies the union over finite sets of coordinates, including in mixed products and powers.
The prime of the label construction imposes no restriction on the coefficient prime.
The argument makes no assertion of stable finiteness for \(D_p(P)\).

### The twisted product and the matrix obstruction

The normalized section gives the cocycle identity by associativity in \(J\).
Its scalar factors have absolute value one, and changing the section rescales each coordinate by such a factor.
The specialization formula respects products on the dense finite sums and has norm at most one.
For the restricted product of the \(Q\)'s the finite supports lie in a diffuse finite product.
The common infinite cyclic extension is diffuse by the fiber argument, and C1091 supplies diffuseness of \(P\) and its quotient.
For norm one factors the product of the reductions is the reduction of the product.
An extremal point of the product of the supports has a unique decomposition, so its coefficient stays nonzero under the unit twist by C756.
This proves the asserted multiplicativity and domain properties after rescaling.
At \(\lambda=1\) the twist disappears, so the \(H,L_0\) quotients have the stable finiteness just proved.
Summing coefficients is a unital contraction on every untwisted algebra here and pulls field rank back to a normalized rank.

In the lifted congruence, the maximum entry norm is submultiplicative and the error after division by \(1-\lambda\) has valuation at least \(r-v(1-\lambda)>0\).
The image of \(t^{-1}\) gives the scalar inverse, and all partial sums of the inverse series lie in the localized image.
The limit therefore gives the rectangular identity already in its norm closure.
For \(L_0,P\), C1091 permits \(M<N\) at arbitrarily large \(r\) for the same group and central element.
For \(H\) the argument requires the stated strict inequality at the available precision.
The [Sylvester rank axioms, JZLA20, §2.4](../literature/JZLA20/Yin_U001.md#rank-and-closures) give \(N\leq M\) by inserting \(I_M\) into the product.
These are ring axioms, so this use of the exact point convention of C1078 requires no complex scalar structure.
Column \(M+1\) of the second factor maps to the corresponding coordinate vector under the first factor and to zero under its first \(M\) rows.
This excludes a reverse identity for the square pair.
The limit argument leaves the algebraic localization itself undecided.

### Faithfulness and exceptional units

Let \(i_0,j_0\) be the least indices attaining the weighted minima in the two factors.
Every other pair with sum \(i_0+j_0\) has either \(i<i_0\) or \(j<j_0\), hence gives strictly greater weighted valuation.
This verifies multiplicativity for all real weights, including ties and weight zero.
At weight zero the residue of \(T\) is transcendental, so \(1+T\) has norm one and a nonzero finite Laurent reduction on a coset survives.
For positive weight the binomial coefficients for all integral exponents are integral.
Truncation in the Laurent index therefore bounds the coefficient errors uniformly in the Taylor index.
The reduced Taylor expansion is nonzero by clearing the monomial denominator before translation.
Since the weight is positive, a finite initial segment achieves the minimum valuation and the remaining tail has strictly larger valuation.
This proves injectivity even when the map need not preserve the norm.

For a zero \(\mu\) of absolute value one, each divided difference of a monomial has norm at most one, also for negative powers by clearing the powers of \(X\) and \(\mu\).
Consequently their weighted sum converges in the restricted Laurent algebra and divides the series by \(X-\mu\).
Multiplicativity preserves norm one, and both endpoint coefficients of the divisor survive reduction.
The largest exponent minus the smallest in the reduction decreases by exactly one, while each distinct remaining root is still a root.
One nonzero coset series suffices to bound the exceptional set for the whole family.

For attribution I checked William Cherry's [Che09b, arXiv:0909.4509v1, §§1.2 and 2.2, pp. 5 and 13–15](https://arxiv.org/pdf/0909.4509v1#page=13), including Proposition 2.2.3 at radius \(p^{-w}\).
[Proposition 2.3.2, p. 17](https://arxiv.org/pdf/0909.4509v1#page=17) gives additivity of the extremal indices, and [Theorem 2.4.4 and Corollary 2.4.5, p. 25](https://arxiv.org/pdf/0909.4509v1#page=25) give the zero count and finiteness on the annulus of inner and outer radius one.
The notes introduce analytic functions over a complete algebraically closed field.
C1094 proves the necessary multiplicativity and upper bound directly over its stated fields, without requiring algebraic closure or using the general zero count as a premise.

### Finite central quotients

The extension in C686 contains the required roots of unity even when \(p\mid l\).
At each quotient site the Fourier transform on the kernel of order \(l^j\) is invertible over that field of characteristic zero.
Every character component is a twisted domain by diffuseness of the quotient power.
Hence a scalar right inverse is two-sided in every component and an idempotent has no coefficient away from the identity quotient site.
Joint injectivity and the original coefficients in \(\mathbb Q_p\) give the two scalar conclusions, including \(l=1\).

For \(l>1\) the complement of the trivial character is a nonzero rational central idempotent.
C1091 supplies its factorization for \(P_l\) at \(b=p\), and the same precision \(p^2\) and width bound are available inside \(L_0\).
The original grid has \(N\ge32M\) at precision four for \(p=2\).
At odd construction primes all nontrivial orders satisfy C1090 (6), and the equivalence of conditions 1 and 2 there puts the factorization in the localized ring of inverse entries.
This ring equals \(R_p[1/p]\) by the [block operations in C587](../../claims/Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime), since coordinate rows and columns extract every inverse entry and each scalar evaluation is a sum of products with such entries.
Adding the complementary identities preserves the nonzero reverse defect, and the inclusion in one coordinate preserves both the defect and the admissible pivots in every positive power.
At \(p=l=2\) C756 gives stable finiteness on each residue power, so an integral defect is idempotent and divisible by every power of two.
At \(l=1\) the original \(H_l\) is \(Q\), already covered before specialization.

### Evidence and limits

I checked the relevant argument sections, relationships and bindings of [R695 v2](Yin_R_A0695_v2.md#finding), [R707](Yin_R_A0707_v1.md#finding), [R708](Yin_R_A0708_v1.md#finding), [R637](Yin_R_A0637_v1.md#finding), [R1047](Yin_R_A1047_v1.md#finding), [R1048](Yin_R_A1048_v1.md#finding), [R713](Yin_R_A0713_v1.md#finding) and [R1035](Yin_R_A1035_v1.md#finding).
Restoring each initial selector and excluding the later decision in memory reproduced the reviewed proposal blob IDs for all eight inputs.
I reused those independent findings for the unchanged inputs at the scopes below and checked the applications to the completed rings directly.
I did not re-audit the underlying general source proofs or make a priority assessment.
I found no unresolved mathematical reliance within this scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1094_v1.md#statement) | All four parts, including the prime and group ranges, all weights and units, the closure and every positive finite power. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1094_v1.md#argument) | All four sections, including nonsplit kernels, the norm and rank tests, (1), the valuation and zero arguments, and the finite character tests. |
| [Finding](#finding) | [C744 v2](../../claims/Yin_C_A0744_v2.md#decision-reviewed-power-tests) | Integral expansion coefficients, free and free abelian factors, injectivity on finite reductions and degree bounds. |
| [Finding](#finding) | [C755](../../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Free kernel and residual quotient of the unextended punctured groups and the original grid bounds. |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Twisted products on diffuse quotients, finite powers, square defects and the residue criterion at order two. |
| [Finding](#finding) | [C686](../../claims/Yin_C_A0686_v1.md#decision-reviewed-character-selection) | Complete finite splitting extension for the prime-to-\(p\) and \(p\)-power parts of the kernel order. |
| [Finding](#finding) | [C1090](../../claims/Yin_C_A1090_v1.md#decision-reviewed-prescribed-kernels) | Nontrivial orders in (6) at odd construction primes and passage from condition 1 to condition 2. |
| [Finding](#finding) | [C1091](../../claims/Yin_C_A1091_v1.md#decision-reviewed-line-precision) | Central groups, powers, full quotients, common center in the finite presentation, precisions, widths and rational factorizations on finite quotients. |
| [Finding](#finding) | [C761](../../claims/Yin_C_A0761_v1.md#decision-reviewed-congruences-and-cuts) | Completion and localization notation and scope of the earlier split free abelian kernel calculation. |
| [Finding](#finding) | [C1078](../../claims/Yin_C_A1078_v1.md#decision-reviewed-intrinsic-spectrum) | Exact point convention, limited here to the algebraic normalized rank axioms. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Definition of the completion and rational evaluation subring only. |
