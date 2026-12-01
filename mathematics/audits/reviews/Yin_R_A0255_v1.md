---
author: Yin
---
# Actual word localization and rational ambient pairs: independent proof review

## Whole finding

At 2026-12-01T18:12 UTC, an agent outside the substantive development of C_A0110_v4 independently checked its complete [statement](../../claims/Yin_C_A0110_v4.md#statement) and [argument](../../claims/Yin_C_A0110_v4.md#argument) for Yin.
The reviewer received the fixed candidate and its necessary dependencies without drafts, proof-development dialogue or author explanations for v4.
Earlier independent inspections of v2 and v3 were already in the reviewer's context, but the reviewer did not develop the present proof.
The findings below were formed from the fixed statement and argument without consulting its assessment.

The full argument establishes the stated centralizer obstruction for actual words, the resulting absence of a common trace-zero kernel, and the explicit rational counterexample to the weaker ambient conditions.
No blocking mathematical error was found.
The conclusion retains the actual one-prime localization, which is essential to the centralizer argument.
It does not establish nonsingularity of every remaining adjoint pencil or an unrestricted zero-divisor conclusion.

### Exact algebra of the rational pair

All calculations take place in the commutative subfield \(E(t)=E(s)\subset D\), with \(t=s^{-1}\), so the displayed fractions are legitimate elements of the original rational division algebra.
From \(\theta^3=1+\theta\), the numerator of \(U-1\) is \((\theta+1)t=\theta^3t\).
Also \(\theta^5=1+\theta^4\), and \(\theta^5\theta^4=\theta^2\), giving exactly \(V=1+\theta A\).
Thus the natural ratio is \(\theta\), not only an element with the same characteristic polynomial.

The three conjugate linear factors \(t+\theta\), \(t+\theta^2\) and \(t+\theta^4\) have product \(F(t)=t^3+t+1\).
The coefficient-field norm of every nonzero constant is one.
Consequently both displayed fractions have reduced norm one, and \(q=N(A)=t^3/F(t)\).
The three common norms can also be checked directly:
\[
 N(U-1)=q,\qquad N(V-1)=N(\theta A)=q,\qquad
 N(U^{-1}V-1)=N((1+\theta)A/U)=q.
\]
The natural reduced characteristic polynomial is \(x^3+x+1\).
The common trace-zero subspace of the maximal subfield \(E(t)\) gives a nonzero common kernel for the adjoint pencil, hence its determinant vanishes identically.

The constant factor in the dual ratio is \(\theta\cdot\theta/\theta^5=\theta^4\).
Since \(\theta+\theta^4=\theta^2\), this yields exactly
\[
 Z^\vee=\theta^4+\frac{\theta^6}{t+\theta^4}.
\]
The trace of \(\theta^4\) is zero.
Its other three conjugate terms are the three fractions displayed in the candidate.
After multiplication by \(F(t)\), their degree-two coefficients sum to \(\theta^6+\theta^5+\theta^3=1\).
Their degree-one coefficients sum to \(\theta^3+\theta^6+\theta^5=1\), and their constant coefficients sum to \(\theta^2+\theta^4+\theta=0\).
Therefore \(\alpha=(t^2+t)/F(t)\) exactly.

Norm multiplicativity gives \(N(Z^\vee)=1\), and the identity \(1+Z^\vee=(1+\theta)/V\) gives \(N(1+Z^\vee)=1\).
If the reduced characteristic polynomial is \(x^3+\alpha x^2+\beta x+1\), its value at one forces \(\beta=\alpha+1\).
The two norm pencils have the same leading coefficient \(q\), since \(N(U^{-1}-1)=N(A/U)=q\).
Their difference in characteristic two is consequently \(q\alpha xy(x+y)\), with
\[
 \lambda=q\alpha=\frac{t^4(t+1)}{(t^3+t+1)^2}\ne0.
\]
This checks the scalar normalization as well as the rational function.

At \(t=0\), both fractions have value one and \(A=\theta t+O(t^2)\), while \(\lambda=t^4+O(t^5)\).
The zeros and poles used for multiplicative independence are distinct: at \(t=\theta\), the valuations of \(U,V\) are \((1,0)\), and at \(t=\theta^4\), they are \((0,1)\).
These valuation statements apply to all integer exponents, including negative ones.
Hence \(U^mV^n=1\) forces \(m=n=0\), proving that the generated subgroup is exactly isomorphic to \(\mathbb Z^2\).
The argument does not infer actual group-word realization from these ambient properties.

### Localization for every actual word and its inverse

The reviewed word formula in [C_A0108](../../claims/Yin_C_A0108_v1.md#the-skew-division-ring-and-the-triangular-products) uses ordered factors \(X+c_p\), their inverses, and the central normalization \((1+s)^{-e/3}\), with \(e\) divisible by three on \(H\).
The splitting matrices in [v1](../../claims/Yin_C_A0110_v1.md#the-splitting-matrices-and-the-norm-at-infinity) have polynomial entries in \(E[s]\), and \(\det M(X+c_p)=1+s\).
Their adjugates therefore put each inverse factor in \(M_3(E[s,(1+s)^{-1}])\).
Multiplication and any integral power of the central normalization remain in that ring, for every signed word and for its inverse.
No assumption about word length or positive exponents is introduced.

The reduced characteristic polynomials of \(W=\rho(w)\) and \(W^{-1}\) are consequently monic with coefficients in \(R_E\).
Their coefficients also lie in the center \(K\), by the same splitting construction.
The identity \(R_E\cap K=R\) follows by clearing a power of \(1+s\) and comparing the constant-field basis coefficients.
This establishes integrality of both elements over \(R=\mathbb F_2[s,(1+s)^{-1}]\), as well as \(\operatorname{Nrd}W=1\), uniformly for all actual words.

### Any constant cubic subfield has trivial intersection with the actual image

Each of the two irreducible constant cubics remains irreducible over the pure transcendental field \(K\).
Thus for every allowed \(Z\), the field \(L=K[Z]\) has degree three and is \(K\)-isomorphic to \(E(s)\), without assuming that it is the distinguished copy of that subfield in \(D\).
Its reduced characteristic polynomial is the given cubic.
After the existing splitting over \(E(s)\), the three distinct roots give three distinct eigenvalues, so the matrix centralizer has dimension three.
The defining commutator equations have unchanged rank after scalar extension.
It follows that \(C_D(Z)\) has dimension three over \(K\), and hence equals its contained subfield \(L\).

Let \(W=\rho(w)\in L\) and let \(v\in E(s)^\times\) be its image under a \(K\)-isomorphism.
Because this isomorphism fixes \(R\), both \(v\) and \(v^{-1}\) satisfy the same monic integral equations just established.
For every irreducible polynomial \(p\in E[s]\), other than the allowed factor \(s+1\), all coefficients have nonnegative \(p\)-valuation.
If a root had negative valuation, the highest-degree term of its monic equation would have strictly smaller valuation than every other term, which is incompatible with a zero sum.
Applying this separately to \(v\) and \(v^{-1}\) forces the valuation of \(v\) to be zero at every such \(p\).
This quantifies over the irreducibles of \(E[s]\), not merely those of the smaller coefficient ring.

Unique factorization of numerator and denominator in \(E[s]\) then gives \(v=\zeta(s+1)^m\), with \(\zeta\in E^\times\) and \(m\in\mathbb Z\).
There is no omitted factor at infinity: every nonconstant rational factor is accounted for by that numerator-denominator factorization, and the remaining possible degree is represented by \(m\).
The candidate's eigenvalue argument correctly identifies the reduced norm on this arbitrary copy of \(L\) with its field norm.
Thus
\[
 1=\operatorname{Nrd}W=N_{E(s)/K}(v)
   =N_{E/\mathbb F_2}(\zeta)(s+1)^{3m}=(s+1)^{3m}.
\]
Since \(s+1\) is transcendental over the constants, \(m=0\).
The image \(v\) then has seventh power one, and hence so does \(W\).
Faithfulness and the established torsion-freeness of \(H\) imply \(w=e\).
This verifies the claimed intersection for every \(Z\) in the statement, not only \(Z=\theta\).
It also excludes each element of the explicit rational pair from the actual image, since both centralize \(\theta\) and neither is one.

### No common trace-zero kernel for an actual pair passing the cubic test

If actual \(U,V\) commute, then \(U\) commutes with \((U-1)^{-1}(V-1)\).
Under the cubic condition, the preceding intersection theorem would force \(U=1\), contradicting the hypotheses.
Such a pair is therefore noncommuting.

A common nonzero vector \(Q\in D_0\) for the two adjoint kernels commutes with both \(U\) and \(V\).
It cannot be central, since the reduced trace of a central scalar is that scalar in characteristic two and degree three.
Its irreducible minimal polynomial has degree three by the retained degree-divisibility argument.
That polynomial is separable, because an inseparable irreducible polynomial in characteristic two has even degree.
One can extend a splitting field of \(D\) further to split this polynomial; the same three-eigenvalue centralizer and rank argument gives \(C_D(Q)=K[Q]\).
Both \(U\) and \(V\) would then lie in this commutative field, contradicting noncommutativity.
This establishes absence of a common nonzero trace-zero kernel, including when the cubic field generated by \(Q\) is not a constant extension.

### Reused foundations and remaining scope

The faithful model and residual-two input are reused at their previously inspected fixed scope, including the independent [R_A0145 finding](Yin_R_A0145_v1.md#whole-finding).
The torsion-free deduction in [v1](../../claims/Yin_C_A0110_v1.md#finite-annihilators-and-reduction-of-coefficients) follows from those inputs and the absence of nontrivial two-power torsion in a division ring of characteristic two.
The present review checks the localization, all new algebra and their exact interfaces; it does not report a new execution of earlier rewriting computations.
The reference to v3 supplies comparison context and is not a premise that a previously constructed formal pair is rational.

The full statement and argument consistently distinguish a common kernel from an identically singular matrix pencil.
The absence of the first does not prove absence of the second, and the candidate leaves polynomial kernel chains unproved.
No actual pair violating the coupled test, zero product, or completion of A0002 is inferred.
The mathematical checks above use exact algebra and the identified local inputs, with no numerical approximation or additional unverified literature assertion.
This finding is not formal verification or a historical attribution survey.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Target statement](../../claims/Yin_C_A0110_v4.md#statement) | Universal constant-cubic centralizer intersection, actual-pair consequences, exact rational example and stated limitations. |
| [Whole finding](#whole-finding) | [Target argument](../../claims/Yin_C_A0110_v4.md#argument) | Complete argument: rational arithmetic, all-word localization, every relevant valuation, norm and centralizer steps, and the common-kernel conclusion. |
| [Whole finding](#whole-finding) | [Representation input](../../claims/Yin_C_A0108_v1.md#statement) | Exact cyclic division algebra, center, constant subfield, faithful lift and residual-two type kernel. |
| [Whole finding](#whole-finding) | [Actual word formula](../../claims/Yin_C_A0108_v1.md#the-skew-division-ring-and-the-triangular-products) | Ordered letter factors, inverses, central relator factor and signed-exponent normalization used to prove localization. |
| [Whole finding](#whole-finding) | [Earlier independent foundation](Yin_R_A0145_v1.md#whole-finding) | Reused faithful representation and residual-two theorem with its normal-form foundations, without a new computation run. |
| [Whole finding](#whole-finding) | [Old tests](../../claims/Yin_C_A0110_v1.md#statement) | The exact cubic, common-norm and adjoint-determinant conditions compared for actual and ambient pairs. |
| [Whole finding](#whole-finding) | [Splitting matrices](../../claims/Yin_C_A0110_v1.md#the-splitting-matrices-and-the-norm-at-infinity) | Polynomial entries, determinant of each positive factor, central characteristic coefficients and norm-one word normalization. |
| [Whole finding](#whole-finding) | [Torsion-free deduction](../../claims/Yin_C_A0110_v1.md#finite-annihilators-and-reduction-of-coefficients) | Only torsion-freeness of H from residual-two separation and its faithful division-ring lift. |
| [Whole finding](#whole-finding) | [Minimal-polynomial degree](../../claims/Yin_C_A0110_v1.md#the-constant-eigenvalue) | The degree-three division-algebra minimal-polynomial argument and the common-norm interface; no coefficient-field conclusion is reused here. |
| [Whole finding](#whole-finding) | [Coupled norm pencils](../../claims/Yin_C_A0110_v2.md#one-scalar-comparison-of-the-two-cubic-pencils) | Definitions and common leading coefficient of the two norm pencils, and their scalar difference used for the explicit rational pair. |
