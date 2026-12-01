---
author: Yin
---
# Ambient counterexamples to dual compatibility: independent proof review

## Whole finding

At 2026-12-01T18:06 UTC, an agent outside the substantive development of C_A0110_v3 independently reviewed its complete [statement](../../claims/Yin_C_A0110_v3.md#statement) and [argument](../../claims/Yin_C_A0110_v3.md#argument) for Yin.
The reviewer received the fixed candidate and its necessary mathematical dependencies, without drafts, proof-development dialogue or author explanations concerning the new proof.
The reviewer had previously independently checked v2, which supplies the definition of the coupled scalar, but did not develop v3.
Initial findings were formed from the statement and proof before the open candidate assessment was read.

The complete argument establishes the two stated ambient counterexamples and their exact limitations.
No blocking mathematical error was found.
The constant example lies in the original division algebra, whereas the principal-unit example is established in the specified completion only.
Neither example establishes a pair in the actual Gardam type-kernel image or an algebraic zero product.

### The adjoint factor and common kernels

For an element \(W\) in a degree-three central division algebra, its minimal polynomial over the center is irreducible, and its reduced characteristic polynomial is a power of that polynomial.
Thus its minimal-polynomial degree divides three; a noncentral \(W\) generates a degree-three subfield.
In characteristic two, the reduced trace of the unit is \(3=1\), so the trace-zero part of that subfield has dimension two.
For a central \(W\), all eight dimensions of \(D_0\) commute with it.
These observations verify the nullity bound without imposing an unmentioned noncentrality assumption on \(U,V\) or \(U^{-1}V\).

At \((1,1)\), left multiplication by \(\operatorname{Ad}(U)^{-1}\) gives \(I+\operatorname{Ad}(U^{-1}V)\), in the stated group order.
The constant basis changes at the three projective points give two columns divisible by each corresponding linear form.
Their pairwise coprimality yields \(x^2y^2(x+y)^2\mid P\), and the degree-eight determinant leaves a homogeneous quadratic quotient, including the zero polynomial.
This agrees with the exact factorization already used in [v1](../../claims/Yin_C_A0110_v1.md#the-adjoint-representation).

If \(U,V\) commute and one is noncentral, its generated subfield commutes with both, so its trace-zero subspace is a common kernel for every member of the pencil.
If both are central, the whole pencil is zero.
Hence \(P=Q=0\) in all commuting cases used here.
The proof does not infer a common kernel from the converse condition \(P=0\).

### Exact finite-field algebra in the original division algebra

The checked model in [C_A0108](../../claims/Yin_C_A0108_v1.md#statement) has constant subfield \(E=\mathbb F_8\), and the splitting matrices in [v1](../../claims/Yin_C_A0110_v1.md#argument) identify its reduced norm with the product of its three Frobenius conjugates.
Thus every nonzero constant has norm one.
In this review, \(F(W)\) for an ambient algebra element means \(\operatorname{Nrd}(W-1)\), the extension of the earlier group-word notation used in the candidate.

From \(\theta^3=\theta+1\) one obtains \(\theta^4=\theta^2+\theta\), \(\theta^5=\theta^2+\theta+1\), \(\theta^6=\theta^2+1\) and \(\theta^7=1\).
The given \(U=\theta^3\), \(V=\theta^6\) are distinct and neither is one.
Their differences from one are \(\theta\) and \(\theta^2\), giving \(Z=\theta\).
Also \(U^{-1}V=\theta^3\), so all three common norms equal one.
The elements commute, giving \(P=0\) by the already checked common-kernel argument.

In the commutative field \(E\), inversion gives \(Z^\vee=(U/V)\theta=\theta^5\).
The Frobenius orbits of exponents are \(\{1,2,4\}\) and \(\{3,5,6\}\), respectively.
Equivalently, \(\operatorname{Tr}(\theta^5)=1\), \(\operatorname{Tr}((\theta^5)^{-1})=\operatorname{Tr}(\theta^2)=0\), and its norm is one.
These give exactly the two different cubics and the two norm pencils displayed in the candidate, so \(\lambda=1\).
Since \(E^\times\) has prime order seven, both nonidentity constants have order seven.
The torsion-free deduction for the faithful type-kernel image in [v1](../../claims/Yin_C_A0110_v1.md#finite-annihilators-and-reduction-of-coefficients) therefore excludes these constants from that image.

### One completion and its norm

The substitution \(T=X^{-1}\), with \(Tc=c^4T\) and \(z=T^3=s^{-1}\), is exactly the Laurent embedding in [C_A0108](../../claims/Yin_C_A0108_v1.md#explicit-separating-quotients).
Grouping powers of \(T\) modulo three makes \(\widehat D\) three-dimensional over the commutative subfield \(E((z))\), and nine-dimensional over \(\widehat K=\mathbb F_2((z))\).
Commuting with \(E\) eliminates the two noncentral powers of \(T\); commuting with \(T\) then forces the remaining coefficients to lie in \(\mathbb F_2\).
This identifies the stated center.
The leading-term inverse construction makes this algebra a division algebra of degree three.

On \(E((z))\), its splitting representation gives the diagonal conjugates under the coefficient Frobenius, which fixes \(z\).
Therefore its reduced norm is exactly \(N(w)=w w^{(2)}w^{(4)}\), and its reduced trace is the corresponding coefficientwise field trace.
The norm equations, trace calculations and adjoint pencil in the formal example consequently all belong to this same completion.
They do not require replacing coefficient Frobenius by the ordinary squaring map on the variable \(z\).

### Formal existence, uniqueness and the leading obstruction

The trace identities in the candidate follow from the displayed powers of \(\theta\): the traces of \(\theta\) and \(\theta^2\) vanish, while those of \(1\) and \(\theta^3\) equal one.
For \(A=z\theta+a+c\theta^2\), the linear terms in the two norm equations are therefore exactly \(a\) and \(c\).
The degree-one terms arising from \(z\theta\) vanish in both equations.
The remaining terms in each norm are homogeneous of degree two or three in the conjugates of \(A\).
Since every factor has positive order, a new coefficient at order \(n\) can contribute to those nonlinear terms only at orders greater than \(n\).
At order \(n\ge2\), the two equations thus have the form \(a_n+r_n=0\) and \(c_n+s_n=0\), with \(r_n,s_n\in\mathbb F_2\) determined by the lower coefficients.
This proves existence and uniqueness at every formal order for the specified ansatz.
The resulting equalities are identities of formal series; analytic convergence is neither asserted nor needed.

The resulting \(U=1+A\), \(V=1+\theta A\) are distinct nonidentity principal units of norm one, and commute.
Their natural ratio is exactly \(\theta\).
Writing \(q=N(A)\), multiplicativity gives
\[
 F(U)=q,\qquad F(V)=N(\theta)q=q,\qquad
 F(U^{-1}V)=N((1+\theta)A/U)=q.
\]
The trace-zero subspace of \(E((z))\) has dimension two over \(\widehat K\) and is fixed by both conjugations, so the adjoint determinant vanishes identically.
Thus all the old conditions hold exactly, rather than only to a computed finite order.

Since \(A=z\theta+O(z^2)\), its norm has leading term \(z^3N(\theta)=z^3\).
Expansion at the unit denominator gives
\[
 Z^\vee=\theta+z(\theta^2+\theta^3)+O(z^2),
 \qquad \alpha=\operatorname{Tr}(Z^\vee)=z+O(z^2).
\]
Moreover \(N(Z^\vee)=N(\theta)N(U)/N(V)=1\), and the exact identity \(1+Z^\vee=(1+\theta)/V\) gives \(N(1+Z^\vee)=1\).
If its characteristic polynomial is \(t^3+\alpha t^2+\beta t+1\), evaluation at one therefore forces \(\alpha+\beta=1\).
The inverse pencil has the same leading coefficient \(q\), because \(N(U^{-1}-1)=N(A/U)=q\).
Subtracting, or equivalently adding, the two homogeneous cubics now gives exactly \(q\alpha xy(x+y)\).
Consequently \(\lambda=q\alpha=z^4+O(z^5)\ne0\), with the coefficient and order claimed in the statement.

### Torsion and the original group-image boundary

Products and inverses of principal units in \(E[[z]]\) remain principal units.
For a nonzero \(B\in zE[[z]]\) and odd positive \(m\), the first nonzero term of \((1+B)^m-1\) is the first nonzero term of \(B\), since \(m=1\) in the coefficient field and every term involving \(B^2\) has higher order.
For the remaining two-power factor, \((1+C)^{2^k}-1=C^{2^k}\ne0\) in the field.
Every nonidentity principal unit therefore has infinite order, and the subgroup generated by the constructed \(U,V\) is torsion-free.
This statement does not require the two generators to be multiplicatively independent.

The first example disproves the ambient implication inside the original rational division algebra.
The second shows that the norm, leading-unit and torsion conditions alone do not repair that implication in the specified completion.
It does not prove that the formal series are rational or that the pair belongs to \(\rho(H)\).
The common-centralizer case and the case of an identically singular pencil without a common kernel remain distinct, exactly as stated.
No actual pair of Gardam words or unrestricted resolution of A0002 is supplied.
These limitations are consistent throughout the statement and complete argument.

### Reused evidence and inspection limits

The underlying model and residual-two input are reused at their fixed scope, including the unchanged independent [R_A0145 finding](Yin_R_A0145_v1.md#whole-finding) read in the previous review.
The present review checks their interfaces, the completion structure and every new mathematical step; it does not report a new run of the earlier rewriting or finite-state computations.
All finite-field calculations and formal leading terms above were checked algebraically.
No finite-order numerical experiment is used as proof of the formal identities.
The new argument requires no additional unverified literature assertion; this finding is neither a historical attribution survey nor formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Target statement](../../claims/Yin_C_A0110_v3.md#statement) | Both ambient counterexamples, all claimed conditions, coefficientwise uniqueness, torsion-freeness and original group-image limitations. |
| [Whole finding](#whole-finding) | [Target argument](../../claims/Yin_C_A0110_v3.md#argument) | Complete argument, including equations (1)--(4), common-centralizer reasoning, all-order formal construction and stated remaining cases. |
| [Whole finding](#whole-finding) | [Division-algebra model](../../claims/Yin_C_A0108_v1.md#statement) | The exact constant subfield, center, faithful type-kernel lift and residual-two input used in the examples and their scope boundary. |
| [Whole finding](#whole-finding) | [Laurent embedding](../../claims/Yin_C_A0108_v1.md#explicit-separating-quotients) | The same skew Laurent division ring, relation for T, central parameter and injective embedding of the original rational algebra. |
| [Whole finding](#whole-finding) | [Earlier independent model finding](Yin_R_A0145_v1.md#whole-finding) | Reused representation and residual-two foundations, including their checked normal-form inputs; no new execution of the recorded computations. |
| [Whole finding](#whole-finding) | [Old conditions](../../claims/Yin_C_A0110_v1.md#statement) | Exact cubic, common-norm and zero adjoint-determinant conditions being tested on ambient norm-one pairs. |
| [Whole finding](#whole-finding) | [Splitting and norms](../../claims/Yin_C_A0110_v1.md#argument) | Splitting-matrix norm and trace conventions, including their restriction to the constant field. |
| [Whole finding](#whole-finding) | [Torsion-free input](../../claims/Yin_C_A0110_v1.md#finite-annihilators-and-reduction-of-coefficients) | Only the torsion-free deduction from residual-two separation and the faithful division-ring lift. |
| [Whole finding](#whole-finding) | [Adjoint factorization](../../claims/Yin_C_A0110_v1.md#the-adjoint-representation) | Minimal-polynomial degree and the three double projective factors; the new proof also handles central elements explicitly. |
| [Whole finding](#whole-finding) | [Coupled scalar](../../claims/Yin_C_A0110_v2.md#one-scalar-comparison-of-the-two-cubic-pencils) | Definitions of the two norm pencils and their scalar difference, with the norm-one coefficient normalization used in both examples. |
