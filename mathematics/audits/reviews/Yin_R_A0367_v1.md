---
author: Yin
---

# First-order tests for square-zero matrices and scalar zero products

## First-order tests

At 2026-12-13T03:24 UTC a separate agent for Yin independently reviewed the full [statement](../../claims/Yin_C_A0425_v1.md#statement) and [argument](../../claims/Yin_C_A0425_v1.md#argument) in the working revision identified by the [decision of 2026-12-13T03:07](../../claims/Yin_C_A0425_v1.md#decision-first-order-tests).
The reviewer had no part in developing the proof and received the fixed work, its references and the review assignment.
I reconstructed the argument and checked its inputs before consulting the prior independent finding for C423.
I used no development discussions, drafts or defense of the argument.

The proof establishes (1)–(12) with the stated hypotheses and quantifiers.
The [zero-divisor question](../../tasks/Yin_T_A0002_v1.md#contract) concerns all nonzero pairs in the complex group algebra of every torsion-free discrete group.
The quotient tests require a domain quotient, and the length bound requires a nonzero class modulo the square of the kernel at every position.
The result leaves the general question open.

### The common retraction and mixed products

The [C423 retraction](../../claims/Yin_C_A0423_v1.md#decision-reviewed-free-flags) applies over the original complex group algebra even with torsion.
The finitely many labels generate a countable subgroup.
Their number controls the degree of the first graph, and the sum of the row and column bounds controls the incident term count in the layered graph independently of the matrix size.
The finite flag is fixed before the coefficient maps are chosen.
I checked these interfaces and the connecting-map argument, reusing the [independent review of C423](Yin_R_A0365_v1.md#free-flags) for the unchanged construction.
Its coverage includes the geometric input, the case where the labels generate a finite subgroup and the use of ordered tuples for torsion.
The scalar idempotent and exactness obstructions of that claim are unnecessary here.

For (2), differentiating \(Di=iX\) contributes \(\partial_j(i)\rho_j(X)=0\) at the right end.
In the other error term the factor \(D_{j-1}\) can move to the left across the preceding derivative by balancing over \(B_{j-1}\) and differentiating \(D^2=0\).
After \(j-1\) such moves the leading factor is \(p_0D_0=\rho_0(X)p_0=0\).
This also covers \(j=1\).
Removing the successive rightmost derivatives therefore gives \(p_0i_0Y_1\cdots Y_r=Y_1\cdots Y_r\).
The starting product vanishes since a nonzero summand would require \(r\) strict descents through \(r\) levels.
Additivity preserves zero entries and the argument uses no tensor injection or complex linearity.

### The conormal module

Write a free left \(B\)-module as \(V_0\oplus U\).
The preimage of \(V_0\) in the corresponding free \(A/I^2\)-module contains the whole kernel \((J\otimes_B V_0)\oplus(J\otimes_B U)\).
The second summand is an \(A\)-submodule since the action on the kernel factors through \(B\).
Quotienting by it gives (8), and multiplication of any lift by \(a\in I\) gives \([a]\otimes v\) because \(I\) kills the kernel.
This construction works for arbitrary free rank.
If \(J\) is left projective then the first summand is left projective, so each successive kernel is eligible as the next quotient.

Apply C423 to these left \(A\)-modules with the identity map on \(A\).
The end terms have zero differential since \(X\) has entries in \(I\).
On a column \(v\) the connecting map has coordinate \(\sum_k [X_{ik}]\otimes v_k\), prepending the new factor.
Thus the composite on the standard columns of \(B^m\) gives exactly \(Y^{[r]}\).
The vanishing follows because lifts in the free flag preserve the available levels, applying the differential lowers them, and the split maps commute with the connecting maps.
For right projectivity the inclusion and projection over \(A^{\mathrm{op}}\) are \(p^t\) and \(i^t\), and reversing the levels restores strict decrease for \(D^t\).
Reversing the tensors over the opposite quotient reverses the transposed index paths as well, giving (3) in the original order.

In the scalar applications a domain first forces the image of the scalar to vanish.
For a nonzero class \(u\), a nonzero coordinate in a right free basis makes \(b\mapsto ub\) injective.
The left projective tensor powers preserve that injection, so induction gives a nonzero \(r\)-fold tensor, contradicting (3).
Over a division ring both freeness conditions are automatic.

### A single flag on homology

Put \(Z=\partial(X)\).
By \(dZ+Zd=0\), the right \(L\)-linear map \(Z\) sends cycles to cycles and boundaries to boundaries, with target homology \(W\otimes_L M\) by exactness over \(L\).
In the differentiated inclusion identity the term \(\partial(i)d\) vanishes on cycles and \(\rho(D)\partial(i)\) gives a boundary.
Thus on homology the derivative intertwines with the split inclusion, and this remains true after tensoring with all earlier factors.
Strict descent for \(\partial(D)\) gives the length-\(r\) vanishing also when \(d\ne0\).

Using one copy of \(L\otimes_{\mathbb Z}L\) per generator in the free bimodule allows arbitrary additive derivations.
The relations ensure that sending each generator to its prescribed derivative defines a bimodule map from \(M_*\).
For this universal choice, \(\theta^{[j]}=(\theta^{[j-1]}\otimes\mathrm{id}_{M_*})\theta\).
Exactness identifies the kernel with the inverse image of \(W_{j-1}\otimes_L M_*\).
Starting at zero these kernels increase, and equality at consecutive steps persists under the same inverse-image operation.
Since the \(r\)-th kernel is all of \(W\), strict growth until the first such step gives both bounds in (4), including \(b=0\) when \(W=0\).
Every coefficient map carries this lowering property to its own derivation with the same subspaces, forcing zero in dimension one.

### Cosets and alternating tensors

Normality permits moving every augmentation ideal factor across \(A\), giving the asserted direct sum for each power of \(I\).
The maps \(n-1\mapsto\bar n\) and \(\bar n\mapsto n-1\bmod\mathfrak a^2\) are inverse after complex linear extension since the former kills \((n-1)(m-1)\) and the latter is additive on the abelianization.
Conjugation factors through \(Q\), and multiplying a first-order coefficient by a section factor in \(N\) changes it only by an element of \(\mathfrak a^2\).
This yields (9), with inverse \(v\otimes q\mapsto q\otimes(q^{-1}v)\) for the left free parametrization.
Consequently (3) in the scalar case gives both equations of (5).
For torsion-free abelian \(N\) the map to \(V\) is injective by rationalization and extension of scalars, so a nontrivial affine dependence requires at least three distinct points.

For (10) the truncated exponential is multiplicative even for nonabelian \(N\), since it factors through the abelianization.
Both coset constants vanish, leaving at degree two exactly the symmetric image of \(v\otimes(gw)\otimes gh\) summed over labels.
The section factor contributes only its constant term.
In characteristic zero the kernel of this symmetric quotient is the alternating subspace.

The balanced product of the nonzero classes in (6) survives because the tensor product of the remaining factors is free on the left and thus preserves each right-module injection \(b\mapsto u(x_i)b\).
For any adjacent pair, fix the preceding labels, their product \(k\), the product \(gh\) of the pair and the subsequent labels.
The pair of vector positions undergoes \(k\otimes k\) in the \(Q\)-action, while the subsequent positions depend on the pair only through \(gh\).
Thus (10) at each product label gives the sign under each adjacent transposition even after balancing the whole string.
Alternation moves the first-position restriction to every position, so the nonzero tensor lies in \(\bigwedge^l V_1\otimes_{\mathbb C} B\).
This proves the dimension bound, including \(l=1\), and each contributing coset requires at least two support points.
Reversal with adjoints preserves the zero products and nonzero classes since both ideals are invariant under the involution.
For (7), \(u(bc)=u(b)(c+I)\ne0\) by right freeness and the domain property.
If \(bca=0\), arbitrarily long repetitions of \(a,bc\) would satisfy (6) with fixed first support, an impossibility.

### Higher degrees and source scope

For torsion-free abelian \(N\) a functional separating each finite set of distinct exponents exists by avoiding finitely many proper hyperplanes on their finite-dimensional span.
The resulting Vandermonde determinant is a product of nonzero differences, so the exponential expansion detects every nonzero coset coefficient at some finite degree.
At the sum of the two least degrees the section factor again contributes only its constant term, and the second polynomial is acted on by the first label.
This proves (11)–(12) without assuming a splitting or that the product at that degree survives.
The two free module descriptions in (9) apply to each symmetric power, so a nonzero degree-zero factor on either side cannot annihilate the other leading term.
In a zero product of nonzero elements both factors therefore belong to \(I\), and affine independence in each fiber forces a nonzero first moment for each factor.
The argument leaves open whether the crossed product is a domain and whether a pair in \(I^2\) can give a zero product.

I checked the statement and proof of Milne's integral augmentation calculation in the cited edition, Chapter II, §2, Lemma 2.6, equation (21).
The finiteness assumption in §3 starts after this lemma.
The complex calculation above verifies the application directly.
The Bergman–Dicks source unit describes extension through universal localization, used here only for comparison.
The universal construction for a fixed arbitrary \(\rho\) requires no localization hypothesis.
I found no missing source identification or unresolved proof input at this scope.
This finding includes no fresh audit of the geometric source or the Bergman–Dicks article and makes no claim of priority or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [First-order tests](#first-order-tests) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [First-order tests](#first-order-tests) | [Statement](../../claims/Yin_C_A0425_v1.md#statement) | All quantifiers, both bounds, (1)–(7), the simultaneous flag, scalar and support restrictions and the leading product test. |
| [First-order tests](#first-order-tests) | [Argument](../../claims/Yin_C_A0425_v1.md#argument) | Whole proof through (8)–(12), including both module sides, homology, nonsplit extensions, alternation and higher degrees. |
| [First-order tests](#first-order-tests) | [Initial decision](../../claims/Yin_C_A0425_v1.md#decision-first-order-tests) | Exact statement, argument, dependency and supporting citations of the working version dated 2026-12-13T03:07. |
| [First-order tests](#first-order-tests) | [Free flags](../../claims/Yin_C_A0423_v1.md#decision-reviewed-free-flags) | Both uniform bounds for arbitrary discrete groups, the split retraction, base changes and length-\(r\) connecting composites. |
| [First-order tests](#first-order-tests) | [Prior review](Yin_R_A0365_v1.md#free-flags) | Independent coverage reused only for the unchanged C423 retraction, both bounds and connecting maps. |
| [First-order tests](#first-order-tests) | [Geometric input](../literature/Ope26g/Yin_U001.md#the-complete-support-proof-mechanism) | Graph hypotheses and finite support estimates underlying C423, checked against the prior review. |
| [First-order tests](#first-order-tests) | [Milne](../../literature/pdf/Mil96--v4.03.pdf#page=85) | Class Field Theory v4.03, Chapter II, Lemma 2.6, printed pp. 76–77, PDF pp. 85–86, integral identification and proof. |
| [First-order tests](#first-order-tests) | [Bergman–Dicks](../literature/BD78/Yin_U001.md#f0001-derivation-extension-20261012) | The unit's account of §2.1, equation (4), published pp. 298–299, for comparison with the universal derivation only. |
| [First-order tests](#first-order-tests) | [Zero-divisor contract](../../tasks/Yin_T_A0002_v1.md#contract) | Comparison with the unrestricted scalar target only. |
