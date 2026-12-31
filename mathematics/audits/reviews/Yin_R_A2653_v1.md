---
author: Yin
---

# First failure of site rationality for a divergent Gram matrix

## Finding

At 2026-12-31T04:38 UTC a separate agent for Yin independently checked the entire statement and argument of C2671 v1, including the three choices of matrix and the consequence for finite sets of tests.
The reviewer had no part in developing the proof and received the fixed mathematical texts listed below and the applicable rules, without prior findings or development discussion.
The argument establishes all three assertions.

The unconditional scalar input of C1114 supplies one fixed \(\Gamma,x\) for all \(j\), with injective \(X=x^*x\) and lower tail constant \(a>0\).
The products with \(F\) and \(\mathbb Z^A\) and the free product over the finite set \(A\) preserve finite presentability.
Every finite subgroup of \(J=\Gamma\times F\) embeds in the product of its finite projections, and every finite subgroup of \(G\) embeds in \(J\) by C2669.
Thus every finite element order divides two and hence \(L\), giving all Taylor tests, including those with independent orbit and position variables.
For \(h\nmid m\), the subgroup orders entering \(d_m(J)\) are powers of two dividing \(L\).
For \(m=h\), the copy of \(F\) gives \(d_h(J)=h\), so C2669 guarantees rationality of the **square** of \(R_h\).

Since \(U/h\) is a projection, \(I+NU=(I+MU)^2\) is invertible and commutes with \(X\).
The integral Gram factor is \(\operatorname{diag}(x_i(I+MU_i))VE\).
C2670 applies with scalar blocks, and the invertible diagonal \(E\) preserves injectivity and invariance under the congruence.
Applying the same rank identity to \(U\) gives the separate positive example of summed rank \(L/h\).

Put \(C=(1+Nh)\|VE\|^2\).
For \(p=\mathbf1_{(0,s]}(D)\), polar decomposition bounds the rank of \((I-p)VE\) by \(L-\mathrm{Tr}_G p\).
On its kernel the form bound \(Cs\) makes projection to the spectral space of \(B\) up to \(Cs\) injective, including the endpoint.
Injectivity of \(B\) removes zero, and restriction to each copy of \(\Gamma\) gives the same scalar trace law.
At \(s=e^{-t}/C\) this yields \(La(t+\log C)^{-1+\eta}\) as a lower bound for large \(t\), with \(\eta=10^{-10}\).
Taking \(t\ge\log C\) as well gives \(a_0=2^{-1+\eta}a\) uniformly in \(j\).
Integration diverges while the positive logarithm is bounded.

For fixed \(j\), both scaled matrices have fixed finite support bounds.
Strict positivity on each two-site space bounds the absolute nonidentity coefficients of \(X,X^2\) strictly below their respective identity coefficients \(a_X,b_X\).
In \(W^2\) the terms from one factor give \(hX_i^2U_i\).
Cross terms contribute \(L(L-1)a_X^2\) at the identity, \(2(L-1)a_X X(g)\) at a nonidentity \((g,f)\) in one factor, and at most \(a_X^2\) in absolute value on words of length two.
Thus the maximum off-diagonal moduli for \(W,W^2\) are \(a_X,hb_X+2(L-1)a_X^2\), respectively.
Both maxima occur exactly on the nonidentity elements of the \(F_i\), always with positive sign.
The strict gaps outside these sets persist for a common sufficiently large \(M\).
Automorphisms of the individual \(F_i\) and the action of \(A\) preserve equality within the sets for the actual matrices.

Equality at \(d+(h-1)e\) forces all \(h\) eigenvector coordinates to have equal nonzero modulus and every row to saturate its bound.
The indices are therefore zero and, after right translation, the group coordinates fill a single \(F_i\) by free product normal form.
These \(L\) distinct classes have stabilizer order \(h\), are connected and have a simple top eigenvalue.
No proper subset contributes at its reciprocal in C2668 (1).
For \(B^2\) the shift reflects the spectrum of each section and preserves the graph.
The Euclidean norm of the entrywise coefficient sums in absolute value bounds \(\|B\|\) and is strictly below their total since injectivity requires at least \(L\ge2\) nonzero entries.
Thus the reflected eigenvalue is positive and has exactly the same contributions.
In each case \(R_h^2\) has order \(2L/h=1\), excluding rationality of \(R_h\) even over \(\mathbb C\).
Choosing \(h\) above any given finite list proves the stated limitation with growing matrix size and unrestricted norm.

The direct mathematical inputs are identified and match their uses.
I found no missing source for the additional deductions in C2671.
This review takes the earlier results at the indicated interfaces and does not audit their full chains or underlying literature.
The example has torsion and gives no conclusion on the torsion-free questions of A0006 v2.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2671 statement](../../claims/Yin_C_A2671_v1.md#statement) | All quantifiers, ring tests, uniform tail, three first failures, rank and finite-test consequence. |
| [Finding](#finding) | [C2671 argument](../../claims/Yin_C_A2671_v1.md#argument) | Complete construction, comparison, coefficient gaps, section classification and orders. |
| [Finding](#finding) | [C1114 statement](../../claims/Yin_C_A1114_v1.md#statement) | Unconditional integral scalar Gram, finite presentation, finite subgroups and all-scale tail. |
| [Finding](#finding) | [C2668 product](../../claims/Yin_C_A2668_v1.md#trace-polynomials-and-rationality) | Site convention, connected classes, subset signs and stabilizer weights in (1). |
| [Finding](#finding) | [C2668 shift](../../claims/Yin_C_A2668_v1.md#a-series-with-nonnegative-terms) | Choice of matrix and coefficient norm for the shifted test. |
| [Finding](#finding) | [C2669 tests](../../claims/Yin_C_A2669_v1.md#statement) | Regular action, Taylor integrality and sufficient rational powers with variables. |
| [Finding](#finding) | [C2669 finite subgroups](../../claims/Yin_C_A2669_v1.md#finite-subgroups-and-the-combined-action) | Embedding of finite subgroups of the constructed group into the input group. |
| [Finding](#finding) | [C2670 transfer](../../claims/Yin_C_A2670_v1.md#statement) | Scalar block congruence, invariance, positivity, injectivity and rank scaling. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Summed trace, omitted zero, coefficient norm and scope of the example with torsion. |
