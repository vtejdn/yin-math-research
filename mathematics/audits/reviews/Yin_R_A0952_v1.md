---
author: Yin
---

# Signed central ranks under scalar extension by tensor powers

## Finding

At 2026-12-20T17:20 UTC I independently reviewed for Yin the full statement and argument of [C994 v1 as registered at 2026-12-20T17:17 UTC](../../claims/Yin_C_A0994_v1.md#decision-initial).
I was the isolated reviewing agent and took no part in proof development.
For this initial review I received the fixed claim, its mathematical inputs, the applicable rules and human requirements and [A0009](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed my initial findings from the mathematics before consulting the reviews of the inputs.
I received no previous finding on C994, proposer discussion or author defense.

The proof establishes (1)–(6), including the iteration, the complex span consequence and the real Hilbert space assertion.
The ring containing \(K\) in (4) is the rank closure of the star-regular closure of \(A^{[2]}\), as in the definition of \(E\) and the [argument on tensor embeddings](../../claims/Yin_C_A0994_v1.md#passing-to-the-rank-closure).
The abbreviated description after (4) needs this interpretation.
A stronger reading with only the rank closure of \(A^{[2]}\) would be false.
For example take \(M=M_2(\mathbb C)\) with normalized trace, \(A=M_2(\mathbb Z)\), \(L=I\) and \(T=e_{12}\).
The kernel on the tensor square is spanned by \(e_1\otimes e_1\) and \(e_1\otimes e_2+e_2\otimes e_1\).
Its orthogonal projection has entries \(1/2\), whereas \(A^{[2]}=M_4(\mathbb Z)\) is rank closed since nonzero differences have rank at least \(1/4\).
The proved implication uses the two closures in the specified order throughout.
This review makes no completion judgment for A0009.

### Ranks on affiliated columns

Write \(r_g(X)={\rm t}(g\operatorname{lp}X)\) for a selfadjoint central weight \(g\) at the current tensor level.
Polar decomposition after each central cut gives equal traces of the initial and final supports.
Thus for a matrix of width \(b\) the weighted kernel dimension is \(b\tau(g)-r_g(X)\), with \(\tau\) here the current product trace.
The identity as a rank test and the zero matrix as a kernel test both recover the mass in size one.

I checked the algebraic part of [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) separately from its bounded complex algebra hypotheses for analytic statements.
The equations \(y=X^*w\) and \(X^*(Xy-v)=0\) put \(y\) on the initial support and prescribe \(Xy=XX^\dagger v\).
Conversely \(X^\dagger v\) admits a witness since the image of \(X^*\) on affiliated columns is the entire initial summand.
Together with the adjoint equations this uses only entries in the original star subring, signs, zero and the unit after recursive substitution.
Orthogonal column remainders give \(XB=XX^\dagger\) over the star-regular ring and the adjoint construction gives \(X^\dagger X\) there, hence also \(X^\dagger=(X^\dagger X)B\).

For equations \(Su+Vw=0\) with \(b\) retained coordinates \(u\), projection to \(u\) has kernel given by \(Vw=0\).
The image therefore has weighted dimension
\[
 b\tau(g)-r_g([S\ V])+r_g(V).
\]
This follows on each central cut and then by linearity and approximation.
Only this combined expression needs to vanish.
Individual central cuts need not annihilate the original ranks.

For bounded \(g\), subadditivity on the disjoint pieces of a step approximation gives
\[
 |r_g(X)-r_g(Y)|\le \|g\|_\infty\operatorname{rk}(X-Y).
\]
The three terms of [C417, (8)](../../claims/Yin_C_A0417_v1.md#operations-and-limits) each have rank at most \(\operatorname{rk}(X-Y)\), using only the relative inverse equations and product bounds.
This gives continuity of relative inverses and both supports for any such subring, since fixed-size matrix convergence agrees with entrywise rank convergence.
Normal trace-preserving tensor inclusions preserve the inverse equations, supports and ranks by spectral truncation.
The two commuting images therefore give \(D=T\otimes L-L\otimes T\) over the indicated closure, and \(K=L\otimes L-D^\dagger D\) lies there as well.

### Product cuts and the scalar pencil

Set \(F_{\lambda j}=K_j(\lambda)-K_{j-1}(\lambda)\).
These are projections by nesting.
For central cuts \(e,f\), put \(a={\rm t}(eL)\), \(b={\rm t}(fL)\).
When \(ab>0\), [C992](../../claims/Yin_C_A0992_v1.md#decision-reviewed-tensor-eigenmodules) on the normalized corners gives
\[
 \frac{{\rm t}((e\otimes f)K)}{ab}
 =\sum_{\lambda,j}
 \frac{{\rm t}(e F_{\lambda j})}{a}
 \frac{{\rm t}(f F_{\lambda j})}{b}.
\]
Restriction commutes with the kernel equations and the corner units become \(eL,fL\).
The factors cancel, including for overlapping cuts in the two independent copies.
A zero corner gives zero on both sides before normalization.
The product formula uses the full tensor kernel in C992, including the zero contribution of its quotient without scalar eigenmodules.
The free Haar case of [C976](../../claims/Yin_C_A0976_v1.md#a-pencil-with-coefficients-on-the-left) used there allows arbitrary affiliated coefficients on the left in a normalized finite corner.
The bound \(\sum_{\lambda,j}{\rm t}(F_{\lambda j})\le{\rm t}(L)\) gives countable support by faithfulness.
Expanding a real step function in both factors now gives real squares, even for signed coefficients.

For \(B_1+zA_1\) the ring \(E\) meets the rank-closed star-regular hypothesis of [C993](../../claims/Yin_C_A0993_v1.md#decision-reviewed-corner-pencil).
Its first summand maps onto \(Q\) from \(P\), accounting for the difference of the two dimensions.
The quotient equation has \(T_0=-(A')^\dagger B'\) and restricts to \(T-zL\) on \(L\), giving the sign and the internal kernel in (6).
The constructions commute with central cuts, including those outside \(E\).
Level one annihilates both constant projections and level two annihilates \(K\).
Hence every square vanishes, in particular the one for \(F_{z1}=K_1(z)\).
This uses no adjoint of the adjoined parameter.

For a polynomial the inverse to projection onto \(x_0\) is the column with entries \(z^j x_0\), \(0\le j\le l\).
It commutes with every central restriction, including for \(z=0\) and constant polynomials.
Regrouping finite sums of elementary tensors gives \((B^{[m]})^{[2]}=B^{[2m]}\).
Expansion of products and placement of a scalar in the first factor give both inclusions in \(B^{[m]}[z]=(B[z])^{[m]}\).
After \(k\) adjunctions the available levels are \(2^j\) for \(0\le j\le r-k\), with the same tensor weights.
Only the rings used as inputs to a further step need adjoints.
Adjoining finitely many real coefficients and then \(i=\sqrt{-1}\) covers every fixed matrix over \(\mathbb C A\).

### Integrable weights and sections

For a matrix with \(n\) columns the cut rank bound \(n\tau(e)\) gives \(|r_g(X)-r_d(X)|\le n\|g-d\|_1\).
Thus the finite dimension identities extend to integrable weights.
For rank limits the two truncation errors are bounded uniformly by \(2n\|g-g_N\|_1\), while the difference with \(g_N\) fixed tends to zero.
No vanishing hypothesis on the truncations is needed.

For \(L\) of size \(n\), C992 on each cut bounds the sum of the cut increments by \({\rm t}(eL)\le n\tau(e)\).
Applying this first to positive step weights and then by monotone approximation to \(|g-d|\) gives
\[
 \sum_{\lambda,j}|{\rm t}((g-d)F_{\lambda j})|\le n\|g-d\|_1.
\]
Convergence in \(\ell^1\) implies convergence in \(\ell^2\), hence convergence of the sum of squares.
On the left of (4), the product trace gives \(\|g\otimes g-d\otimes d\|_1\le(\|g\|_1+\|d\|_1)\|g-d\|_1\).
This verifies the limit on both sides and applies at each iteration since \(\|h^{\otimes m}\|_1=\|h\|_1^m\).

A selfadjoint \(h\) in the real Hilbert space is integrable by finiteness of the trace.
Its normal functional \(\phi_h\) is the norm limit of the functionals of its bounded truncations.
The tensor functional \(\phi_h^{\otimes(m-1)}\) is selfadjoint and normal, represented by the corresponding product density.
By [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) the trace pairing with the conditional expectation agrees with the original pairing for bounded central weights.
The width bound extends this equality to product densities.
Consequently the inner product of \(h\) with the selected section equals \(\ell_m(Y)\), with direct pairing for \(m=1\).
Orthogonality gives every test in (2), and (3) then gives orthogonality to each enlarged rank.
The real double orthogonal complement gives the stated closed span.
If the original ranks are scalar, all the sections lie in the closed real line of scalar selfadjoint elements.

### Source coverage

I checked [R950](Yin_R_A0950_v1.md#finding) and [R951](Yin_R_A0951_v1.md#finding) for the tensor and pencil formulas and [R934](Yin_R_A0934_v1.md#finding) for the free Haar rank input to C992.
I compared the graph, rank continuity and expectation arguments with [R791](Yin_R_A0791_v1.md#finding), [R359](Yin_R_A0359_v1.md#rank-filtrations) and [R793](Yin_R_A0793_v1.md#finding) at those uses.
I accept [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses and star-regular generation with the inherited proper involution, and [FK86, Sections 1.2 and 1.4–1.5](../literature/FK86/Yin_U001.md#measure-topology-interface) for affiliated operations and their continuity in measure in finite trace.
I used the recorded source inspections without a new audit of the external proofs.
I found no unresolved source dependency at these uses.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0994_v1.md#statement) | All matrix sizes, star subrings, tensor weights, scalar lists, (4) with the two successive closures, complex span and real closed span. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0994_v1.md#argument) | Whole argument through (1)–(6), including all cut identities, rank and trace norm limits, iteration and orthogonality. |
| [Finding](#finding) | [C992](../../claims/Yin_C_A0992_v1.md#decision-reviewed-tensor-eigenmodules) | Independent corner products, full kernel identity and summability on every cut. |
| [Finding](#finding) | [C993](../../claims/Yin_C_A0993_v1.md#decision-reviewed-corner-pencil) | Scalar rectangular pencil, exact constant terms, original ring and central restrictions. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular expression graphs, supports and projected dimensions extended to affiliated star subrings. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Formula (8) and matrix operations in the actual rank closure. |
| [Finding](#finding) | [C839](../../claims/Yin_C_A0839_v1.md#gluing-the-tracial-data) | Trace-preserving expectations onto central tensor factors and their defining pairing. |
| [Finding](#finding) | [C976](../../claims/Yin_C_A0976_v1.md#a-pencil-with-coefficients-on-the-left) | Free Haar rank formula for the auxiliary pencil of C992. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Generation of the star-regular closure and relative inverse identities. |
| [Finding](#finding) | [FK86](../literature/FK86/Yin_U001.md#measure-topology-interface) | Preservation of affiliated operations under tensor inclusions by truncation. |
