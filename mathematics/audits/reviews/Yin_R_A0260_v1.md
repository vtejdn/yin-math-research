---
author: Yin
---
# Actual and ambient degree-one chains: independent proof review

## Whole finding

At 2026-12-01T18:56 UTC, an agent outside the substantive development of C_A0110_v6 independently reviewed its complete [statement](../../claims/Yin_C_A0110_v6.md#statement) and [argument](../../claims/Yin_C_A0110_v6.md#argument) for Yin.
The reviewer read the fixed candidate and necessary dependencies, without D5, new development messages or author explanations.
Earlier independent inspections of the preceding versions were already in context, but the reviewer did not develop these new identities or examples.
The initial conclusions below were formed without reading the candidate's assessment.
The older C_A0109 review was consulted afterward solely for its already established support-exclusion input.

The complete argument proves the universal norm-one identity, the actual-word calibration and the rational noncommuting countermodel at the scopes stated.
No blocking mathematical error was found.
The rational example has trivial constant evaluation but violates the actual-word localization; it is not promoted to an actual image in the common character kernel.
The actual calibration has a shortest degree-one chain but is already excluded as a finite-annihilator support by its character values.

### Inverses, norms and the universal three-term identity

The relation \(Xc=\sigma(c)X\) extends from constants to \(L=E(s)\), since \(s\) is central and fixed by \(\sigma\).
Multiplying the proposed inverse numerator on the left by \(X+c\) gives cancellation of the two \(X^2\) terms and of the two \(X\) terms, leaving \(s+N(c)\).
The splitting matrix has determinant \(s+N(c)\), also for rational \(c\in L\).
This denominator is nonzero: \(X+c\ne0\) by the direct decomposition over \(L\), and it is invertible in the division algebra.
Thus the displayed inverse is valid, including its order of multiplication.
For \(N(d)=1\), the element \(e=\sigma(d)^{-1}\) has norm one, and norm multiplicativity proves the claims for \(U,V,U^{-1}V\).

Writing each of \(U,V^{-1},W=U^{-1}V\) as the unit plus the indicated correction puts all three corrections over \(s+1\).
Right multiplication by a coefficient twists the \(X^2\) and \(X\) coefficients by \(\sigma^2\) and \(\sigma\), respectively.
With these twists retained, the three \(X^2\) coefficients sum to zero.
In the \(X\) coefficient, the four identities
\[
 \sigma^2(e)\sigma(e)=\sigma(d),\quad
 \sigma^2(e)=d^{-1},\quad
 \sigma^2(d)\sigma(d)=d^{-1},\quad
 \sigma^2(d)\sigma(e)=1
\]
follow from \(e=\sigma(d)^{-1}\) and \(N(d)=1\), and cancel every term.
The constant coefficient is \(1+d+e^{-1}+e/d=1+\operatorname{tr}(d)\).
Adding the three leading scalar units gives exactly
\[
 U+V^{-1}+W=\frac{s+\operatorname{tr}(d)}{s+1}I.
\]
This checks the full ordered algebra identity, not only its trace.

The reduced trace of a normal-form element of \(D\) is the field trace of its constant coefficient; the \(X\) and \(X^2\) components have zero trace in the splitting matrix.
The three correction coefficients for the individual traces are \(1+d\), \(1+\sigma(d)\) and \(1+\sigma^2(d)\).
Their field traces agree, giving all three reduced traces equal to \(\tau\), since \(\operatorname{Trd}(I)=1\).

### The chain and the absence of a common kernel

For noncommuting \(U,V\), the vectors \(a=V^{-1}+\tau I\), \(b=U+\tau I\) and \(a+b=W+\tau I\) have zero trace by the individually checked trace identities.
They belong to the three respective centralizers.
None can vanish: a scalar \(V\), \(U\) or \(W=U^{-1}V\) would force \(U,V\) to commute.
For \(A=\operatorname{Ad}U-I\), \(B=\operatorname{Ad}V-I\), one has \(Ba=Ab=0\), and the ordered identity for \(A+B\) gives \((A+B)(a+b)=0\).
Hence \(Aa+Bb=0\), proving \((tA+B)(a+tb)=0\) with nonzero constant and top coefficients and nonzero value at one.
Here \(t\) is the independent central pencil variable.

A common nonzero vector in the trace-zero kernels would be noncentral, because a central scalar has reduced trace equal to itself.
Its minimal polynomial has degree three, which is separable in characteristic two.
The split eigenvalue and rank argument gives its centralizer as a three-dimensional commutative field.
Both \(U\) and \(V\) would lie in that field, a contradiction.
This part of the centralizer argument from [v4](../../claims/Yin_C_A0110_v4.md#excluding-the-common-centralizer-degeneracy-for-actual-word-pairs) depends only on noncommutation and the degree-three algebra, so it applies to the ambient example as well as actual words.
The chain is shortest because a degree-zero chain is exactly a nonzero common kernel vector.

### Actual letters and the ordered dual trace

For \(d=\theta\), the formula for \(e\) gives \(\theta^5\), and \((e+1)/(d+1)=\theta\).
The common left factor in \(U-1\) and \(V-1\) cancels in their ordered ratio, yielding \(Z=\theta\).
The letter parameters in [C_A0108](../../claims/Yin_C_A0108_v1.md#statement) are \(1,\theta,\theta^5\) for the positive letters \(c,f,d\), respectively.
The signed exponent sums of \(c^{-1}f\) and \(c^{-1}d\) are zero, so the two displayed fractions are exactly their normalized faithful lifts.
Their types are zero and their seven-character values are \(5,4\), distinct from each other and from zero.
Thus the words and the identity are distinct, and this example is outside the remaining common character kernel.

For both examples, write \(Y=(X+1)^{-1}(d+1)\ne0\), so \(U=1+Y\), \(V=1+Y\theta\).
If they commuted, cancellation of their products would give \(Y^2\theta=Y\theta Y\), hence \(Y\theta=\theta Y\).
The centralizer of \(\theta\) is \(L\), so \(Y\in L\), and then \(X+1=(d+1)Y^{-1}\in L\), contrary to the direct decomposition of \(D\).
This proves noncommutation for each displayed pair and validates the preceding chain construction.

The ordered inverse differences give
\[
 Z^\vee=(d+1)^{-1}(X+d)(X+e)^{-1}(e+1).
\]
Only after taking reduced trace may the outside factors be cycled and combined into \((e+1)/(d+1)=\theta\).
Expanding the middle product as \(1+(d+e)(X+e)^{-1}\), its constant coefficient from the inverse formula is \((d+e)/e\) divided by \(s+1\).
Since \(\operatorname{tr}(\theta)=0\), this proves exactly
\[
 \operatorname{Trd}(Z^\vee)=\frac{\operatorname{tr}(\theta d/e)}{s+1}.
\]
The calculation does not commute the outside factors with \(X\).
For the constant calibration, \(\theta d/e=\theta^4\) has trace zero, so this dual trace agrees with the natural trace zero.
The universal norm-one pencil comparison in [v2](../../claims/Yin_C_A0110_v2.md#one-scalar-comparison-of-the-two-cubic-pencils) has the same nonzero leading norm on both sides; its \(x^2y\) coefficient therefore gives \(\lambda=0\).

The support \(\{1,c^{-1}f,c^{-1}d\}\) has one type and injective seven-character values.
It satisfies condition 1, and also condition 2, of [C_A0109](../../claims/Yin_C_A0109_v1.md#statement).
The finite-annihilator exclusion on both sides in characteristics zero and two is reused at that exact scope from the independently inspected [R_A0146 finding](Yin_R_A0146_v1.md#whole-finding).
This review does not re-audit the analytic rank-approximation theorem used in that older proof.

### Exact rational countermodel calculations

For the rational \(d\) of the statement, applying \(\sigma\) and taking the inverse gives precisely the displayed \(e\).
The norms of the three conjugate linear factors are all \(F=s^3+s+1\), giving \(N(d)=N(e)=1\).
Direct subtraction in characteristic two gives \(C=d+1=\theta^3s/(s+\theta^2)\) and \(e+1=\theta C\).
Thus the same ordered cancellation yields \(Z=\theta\), while norm multiplicativity gives
\[
 q=N(C)/(s+1)=\frac{s^3}{(s+1)F}.
\]
This also fixes the normalization needed for the scalar obstruction.

For the trace of \(C\), its three conjugates give the displayed sum multiplied by \(s\).
After clearing denominators, the quadratic coefficient sums are \(\theta^3+\theta^6+\theta^5=1\), \(\theta^5+\theta^3+\theta^6=1\), and \(\theta+\theta^2+\theta^4=0\).
Hence \(\operatorname{tr}(C)=s^2(s+1)/F\).
Also
\[
 \theta d/e=\theta^4+\frac{\theta^6}{s+\theta^4},
\]
and the constant term has trace zero.
The three conjugate fractions again have cleared numerator coefficients \(1,1,0\), giving \(\operatorname{tr}(\theta d/e)=s(s+1)/F\).
These are exact identities over \(\mathbb F_2(s)\), not finite expansions.

Since \(d=1+C\), these identities yield
\[
 \tau=1+\frac{s^2}{F}=\frac{(s+1)^3}{F},
 \qquad \operatorname{Trd}(Z^\vee)=\frac{s}{F}.
\]
The natural reduced trace is zero.
The two norm pencils have common leading coefficient \(q\), since \(U\) has norm one.
Their \(x^2y\) coefficient difference is consequently
\[
 \lambda=q\frac{s}{F}=\frac{s^4}{(s+1)F^2}\ne0.
\]
Thus the degree-one chain and absence of a common kernel coexist with failure of dual compatibility in the same original rational algebra.

### Principal units, constant evaluation and the actual-image obstruction

The Laurent embedding of [C_A0108](../../claims/Yin_C_A0108_v1.md#explicit-separating-quotients) is injective, with \(T=X^{-1}\) and \(s=T^{-3}\).
The rational functions \(d,e\) are regular with nonzero finite limits at infinity, so their expansions belong to \(E[[T^3]]\).
The factor \((X+1)^{-1}\) has strictly positive \(T\)-valuation.
Therefore the displayed \(U,V\) lie in the multiplicative group of principal units \(1+TE[[T;\sigma^{-1}]]\), whose inverses are supplied by the formal geometric series.
For a nonidentity principal unit \(1+B\), the odd-power binomial expansion is valid for this single element even though the ambient ring is noncommutative.
Its linear term has the same nonzero leading coefficient as \(B\), and every higher power has larger valuation.
There is no nontrivial odd torsion.
There is also no nontrivial two-power torsion in a division ring of characteristic two, by the displayed nilpotence identity.
If a finite order had an odd and a two-power factor, raising to the odd factor first would give two-power torsion, and then the odd-order exclusion would force the original element to be the identity.
The generated subgroup is therefore torsion-free; no assertion of freeness or actual word realization is used.

Constant evaluation at \(X=0\) is legitimate for these expressions: their coefficient denominators are nonzero at \(s=0\), and \(X+1\) is invertible in that local ring.
Both \(d,e\) evaluate to one, so \(U,V\) do as well.
The actual letter factors and their inverses are also regular there, and the central normalization evaluates to one.
Their constant evaluations multiply to \(\prod c_p^{\pm1}=\theta^{3\psi(w)}\).
Thus evaluation one is indeed a necessary condition for an actual image in the common character kernel, but the candidate does not assume the converse.
No evaluation homomorphism on the entire division algebra is needed.

The [actual-word localization](../../claims/Yin_C_A0110_v4.md#the-localization-retained-by-every-actual-group-word) forces the reduced trace of every actual word and of its inverse into \(R=\mathbb F_2[s,(1+s)^{-1}]\).
The cubic \(F\) has no root in \(\mathbb F_2\), is irreducible, and is coprime to \(s+1\).
Hence \(\tau=(s+1)^3/F\) has an uncancelled pole at an excluded prime.
The trace of \(U\) therefore excludes \(U\) from the actual image.
The same obstruction applies to \(V^{-1}\); if \(V\) were actual then its inverse would be actual too, so \(V\) is excluded as well.
Using the inverse here is essential, since the argument establishes the displayed common trace for \(V^{-1}\), not for \(V\).

### Scope of the conclusion

Every assertion in the statement and complete argument was checked, including the distinction between the actual calibration and the rational countermodel.
The former shows that a degree-one chain with no common kernel can occur on the full type kernel, but its nonconstant seven-character support is already excluded for finite annihilators.
The latter satisfies the listed weaker algebraic and constant-evaluation conditions while violating actual-word localization.
It proves no failure of compatibility on actual common-character-kernel words and no zero product.
The higher-chain cases and A0002 remain open as stated.
The evidence consists of the exact derivations and the identified fixed inputs; no exploratory arithmetic or finite scan is used as proof, and no new formal verification is claimed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Target statement](../../claims/Yin_C_A0110_v6.md#statement) | Universal norm-one identities, actual word calibration, rational noncommuting countermodel, torsion and precise actual-image boundaries. |
| [Whole finding](#whole-finding) | [Target argument](../../claims/Yin_C_A0110_v6.md#argument) | Entire proof, equations (1)--(12), ordered inverse and trace calculations, character values, principal units and the extra-prime exclusion. |
| [Whole finding](#whole-finding) | [Faithful model and letters](../../claims/Yin_C_A0108_v1.md#statement) | The cyclic algebra, faithful lift, signed-exponent normalization, parameters of the positive letters and the type and seven-character maps. |
| [Whole finding](#whole-finding) | [Laurent embedding](../../claims/Yin_C_A0108_v1.md#explicit-separating-quotients) | The same injective skew Laurent embedding and principal-unit filtration used for the torsion-free subgroup argument. |
| [Whole finding](#whole-finding) | [Splitting norm and trace](../../claims/Yin_C_A0110_v1.md#the-splitting-matrices-and-the-norm-at-infinity) | Splitting determinant, diagonal field trace and vanishing trace of the other two cyclic diagonals, extended to coefficients in E(s). |
| [Whole finding](#whole-finding) | [Coupled norm pencils](../../claims/Yin_C_A0110_v2.md#one-scalar-comparison-of-the-two-cubic-pencils) | The universal norm-one scalar difference and common leading coefficient, used to compute lambda from the natural and dual traces. |
| [Whole finding](#whole-finding) | [Centralizer argument](../../claims/Yin_C_A0110_v4.md#excluding-the-common-centralizer-degeneracy-for-actual-word-pairs) | The degree-three separable centralizer implication that noncommuting pairs have no common nonzero trace-zero kernel; no actual-image conclusion is imported for the rational pair. |
| [Whole finding](#whole-finding) | [Actual-word localization](../../claims/Yin_C_A0110_v4.md#the-localization-retained-by-every-actual-group-word) | Characteristic coefficients of every actual word and inverse lie in the one-prime localization, excluding U through its trace and V through its inverse trace. |
| [Whole finding](#whole-finding) | [Support exclusion](../../claims/Yin_C_A0109_v1.md#statement) | The actual calibration meets the same-type, injective-seven-character condition; finite annihilators are excluded on both sides in characteristics zero and two. |
| [Whole finding](#whole-finding) | [Earlier independent support finding](Yin_R_A0146_v1.md#whole-finding) | Reused proof of that finite-annihilator support exclusion, with the older external rank-approximation proof kept at its recorded inspection scope. |
