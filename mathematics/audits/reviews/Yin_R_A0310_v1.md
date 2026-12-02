---
author: Yin
---
# Independent review of prime augmented algebras and their unitary-group quotient

## Review context

Review performed at 2026-12-02T08:25 UTC for Yin by a separately assigned proof-review agent.
The fixed object is [L87 v1](../../ledger/Yin_L_A0087_v1.md), dated 2 December 2026 in its scope section and inspected in the working copy based on commit fa61e3d4a7294782a1fc0eda73785a3de9d8236b.
The review covers the complete construction and comparison: both generated algebras, every displayed identity, all-size idempotent traces, localization, primeness, unitaries, the actual group and its explicit group-algebra kernel.
The reviewer did not participate in developing either control and received no proof-development conversation, author explanation or previous conclusion about L87.
No development draft or strategy summary was read.

The necessary mathematical input is the fixed text and its explicit matrix definitions.
The [L63 calibration](../../ledger/Yin_L_A0063_v1.md#concrete-calibrations) was checked for the reused spectral measure.
The [C378 v2 statement](../../claims/Yin_C_A0378_v2.md#statement) and its accepted scope were read to check the comparison with the remaining infinite-orbit branch.
The [A0002 contract](../../tasks/Yin_T_A0002_v1.md#contract) fixes the distinction between an actual scalar group algebra and its represented quotient.
Neither the source support theorem adopted by C378 nor a zero-divisor assertion for the constructed group is used in L87's proof.
The numerical trace formula is proved directly for these algebras.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Scope](../../ledger/Yin_L_A0087_v1.md#scope) | Actual model question, represented quotient and original-task boundary. |
| [Whole finding](#whole-finding) | [Generated algebra](../../ledger/Yin_L_A0087_v1.md#generated-algebra) | Exact element description, free module basis, faithful embedding and augmentation character. |
| [Whole finding](#whole-finding) | [Current orbit](../../ledger/Yin_L_A0087_v1.md#current-orbit) | Square-zero element, independent currents and exact spectral measure. |
| [Whole finding](#whole-finding) | [Matrix-idempotent traces](../../ledger/Yin_L_A0087_v1.md#matrix-idempotent-trace) | Every matrix size, non-self-adjoint idempotents, trace normalization and scalar-idempotent conclusion. |
| [Whole finding](#whole-finding) | [Central localization](../../ledger/Yin_L_A0087_v1.md#central-localization) | Center, faithful localization, actual image, ordinary matrix units, algebra isomorphism, star discrepancy and primeness. |
| [Whole finding](#whole-finding) | [Inverse layer](../../ledger/Yin_L_A0087_v1.md#inverse-layer) | Affiliated inverse, new trace value and impossibility of extending augmentation. |
| [Whole finding](#whole-finding) | [Scalar unitaries](../../ledger/Yin_L_A0087_v1.md#scalar-unitaries) | Polynomial identities, growth argument and exclusion of a complex group-algebra star isomorphism. |
| [Whole finding](#whole-finding) | [Unitary enlargement](../../ledger/Yin_L_A0087_v1.md#unitary-enlargement) | Four unitary loops, exact recovery of D, generated span, character and all-size trace formula. |
| [Whole finding](#whole-finding) | [Torsion-free group](../../ledger/Yin_L_A0087_v1.md#torsion-free-group) | Actual finite-order argument for every represented group element. |
| [Whole finding](#whole-finding) | [Prime enlargement](../../ledger/Yin_L_A0087_v1.md#prime-enlargement) | Faithful central localization and entrywise primeness test without an unsupported equality of rings. |
| [Whole finding](#whole-finding) | [Group-algebra gap](../../ledger/Yin_L_A0087_v1.md#group-algebra-gap) | Exact surjection, distinct generators, nonzero linear kernel, both trace comparisons and the nonzero coefficient in the lifted square. |
| [Whole finding](#whole-finding) | [Route consequence](../../ledger/Yin_L_A0087_v1.md#route-consequence) | Failure mechanism and all retained scalar-group, trace and inverse-layer limits. |
| [Whole finding](#whole-finding) | [Original calibration](../../ledger/Yin_L_A0063_v1.md#concrete-calibrations) | Only the matching square-zero matrix example and its normalized spectral measure. |
| [Whole finding](#whole-finding) | [C378 v2 statement](../../claims/Yin_C_A0378_v2.md#statement) | Comparison with its scalar, torsion-free infinite-current-orbit conclusion; not a new proof of C378. |
| [Whole finding](#whole-finding) | [A0002 contract](../../tasks/Yin_T_A0002_v1.md#contract) | Full scalar group-algebra scope and exact zero-product requirement; no completion finding. |

## Whole finding

The complete construction and all its stated conclusions are supported.
No mathematical gap was found in the generated-ring description, idempotent traces, central localization, either primeness proof, the unitary enlargement or its explicit failure to be the scalar group algebra.
The models show that the listed algebraic and numerical trace properties do not jointly exclude a nonzero square-zero element with infinite current orbit.
They do not construct such an element in the complex group algebra of the torsion-free group they generate.

### Generated algebra and augmentation

The Laurent coefficient of \(z^n\) in \(p^n=(2+z+z^{-1})^n\) is one, and lower powers have no term at that degree.
This proves the injectivity of the polynomial substitution, including nonzero constant polynomials.
The domain property of \(\mathbb C[z,z^{-1}]\) also guarantees \(p,d,d^*\ne0\).

Every surviving word in \(D,D^*\) alternates because \(D^2=(D^*)^2=0\).
Even words give exactly \(p^ne_{11}\) or \(p^ne_{22}\), and odd words give \(p^nD\) or \(p^nD^*\).
The scalar unit supplies the common constant diagonal coefficient.
Conversely, \(f(0)=g(0)\) makes \(f-g\) divisible by \(p\) after substitution, and
\[
 \operatorname{diag}(f(p),g(p))
 =g(p)I_2+\frac{f(p)-g(p)}p\,pe_{11}.
\]
This explicitly verifies both the element description and spanning by the four proposed module basis vectors.
A relation in those vectors has lower-right entry equal to the coefficient of \(I_2\), then upper-left entry equal to \(p\) times the coefficient of \(pe_{11}\), and off-diagonal entries equal to \(d,d^*\) times their coefficients.
The domain and substitution injectivity force all four coefficients to vanish.
The asserted free rank is therefore exactly four.

Evaluation at \(-1\) sends \(d,d^*,p\) to zero and the diagonal pair to the common constant.
Because \(-1\) lies on the unit circle, evaluation respects the stated involution as well as products and the unit.
Its restriction is thus the claimed scalar-valued star character.
The Laurent matrices embed faithfully in the measurable matrix algebra: a Laurent polynomial vanishing almost everywhere on the circle vanishes identically.
The ambient normalized integral trace is faithful and normal, so its restriction is faithful; the point evaluation is a separate character, not an identification with that trace on arbitrary elements.

### Current orbit and exact spectral measure

The displayed diagonal self-commutator gives \([H,D]=2pD\), and the central Laurent coefficient \(p\) commutes with \(H\).
Induction proves \(T^nD=p^nD\).
A finite linear relation reduces to \(d\,q(p)=0\), so the domain and substitution arguments prove current independence.
Multiplication by any nonzero polynomial in \(p\) keeps the upper-right matrix direction nonzero and square-zero.

In the tracial Hilbert space, this upper-right direction has scalar weight \(|d|^2/2=p/2\), and \(T\) acts there by multiplication by \(p\).
This gives exactly (5), with the fixed \(M_2\) factor \(1/2\) and normalized Haar measure.
Its total mass is one.
The range of \(p\) on the circle is \([0,4]\); every relative neighborhood in that interval has positive weighted mass.
The zero occurs only at \(-1\), a Haar-null point, while arbitrarily small positive values occur on sets of positive measure.
Thus the spectral support and zero-atom statements match the cited L63 calibration.

### Every matrix-idempotent trace

For any \(q\ge1\), an algebraic idempotent evaluates to a continuous family of complex \(2q\times2q\) idempotents.
Its minimal polynomial divides \(x(x-1)\), so it is diagonalizable with trace equal to its rank even without self-adjointness.
This integer-valued continuous trace is constant on the connected circle.
At \(-1\), the block matrix is the augmented \(q\times q\) idempotent tensored with \(I_2\).
Its rank is twice the augmented rank.

Summing the \(q\) diagonal traces and integrating divides only by the fixed factor two.
It yields \(\tau_q(e)=\operatorname{rank}\varepsilon_{\mathcal R,q}(e)\) at every size, with no division by \(q\).
No idempotent lifting or coefficientwise positivity assertion is required.
For \(q=1\), rank zero forces every fiber to be zero, and rank two forces every fiber idempotent to be \(I_2\).
Uniqueness of Laurent entries then proves that the only scalar idempotents of \(\mathcal R\) are zero and the unit.
This does not contradict its nonzero square-zero element.

### Center, localization and primeness

For a matrix in (1), commutation with \(D\) forces \(pc=0\) and \(d(f-g)=0\), hence \(c=0\) and \(f=g\).
Commutation with \(D^*\) then forces \(b=0\).
The remaining scalar polynomial matrices are central, proving the exact center.
Multiplication by the central \(P\) is injective entrywise in the Laurent domain, so the central localization is faithful.

The four elements in (9) have \(F_{12}F_{21}=e_{11}\), \(F_{21}F_{12}=e_{22}\) and all the remaining ordinary matrix-unit products.
The formula \(d^{-1}=d^*/p\) is legitimate in \(A[p^{-1}]\).
The localized diagonal coefficients are arbitrary Laurent polynomials in \(p\); the upper coefficient is \(d\) times such a polynomial, and the lower coefficient is \(d^{-1}\) times such a polynomial because \(d^*=pd^{-1}\).
These are exactly the four images in (10), proving surjectivity.
Reading the four matrix entries proves injectivity.

The automorphism \(z\mapsto z^{-1}\) extends to the localization and fixes \(\mathbb C[p,p^{-1}]\).
It sends \(d^{-1}\) to \((d^*)^{-1}=zd^{-1}\), which differs from \(d^{-1}\).
Hence \(d^{-1}\) cannot belong to that coefficient ring, and standard \(e_{12}\) is not in the original localized image.
Conjugation by \(\operatorname{diag}(d,1)\) gives precisely that image.
Taking adjoints gives \(F_{12}^*=pF_{21}\) and \(F_{21}^*=p^{-1}F_{12}\), so the distinction between an algebra isomorphism and the standard matrix star structure is correct.

For nonzero \(X,Y\) over the Laurent coefficient domain, the single matrix-unit insertion has
\[
 (Xe_{jk}Y)_{i\ell}=X_{ij}Y_{k\ell}\ne0
\]
when those two entries are nonzero.
This proves primeness of the matrix ring.
If \(X\mathcal RY=0\), centrality of denominators gives \(X\mathcal R[P^{-1}]Y=0\); faithful localization and primeness then force one factor to be zero.
This is the standard elementwise criterion for two-sided primeness and proves the assertion for \(\mathcal R\).

The positive function \(p\) vanishes only on a Haar-null singleton.
Its reciprocal defines an affiliated inverse, so \(P^{-1}\) belongs to the actual division closure and the displayed central localization embeds there.
The bounded new projection \(e_{11}=P^{-1}DD^*\) has trace \(1/2\).
A unital extension of augmentation would have to send \(PP^{-1}=I_2\) to \(0\cdot\varepsilon(P^{-1})=1\), which is impossible.
Thus the original trace formula supplies no trace formula for these new localized projective classes.

### Only scalar unitaries in the first algebra

The diagonal entries of \(X^*X=I_2\) give exactly (12), with polynomial conjugation on the coefficients and the factor \(t\) from \(dd^*=p\).
Substitution injectivity makes these polynomial identities, not merely pointwise equalities on the spectral interval \([0,4]\).
They therefore hold for every real \(t\ge0\), where all terms are nonnegative.
A nonzero \(b\) or \(c\) would make its term unbounded as \(t\) tends to infinity; after their vanishing, the same argument forces \(f,g\) to be constants of modulus one.
The shared value at zero makes those constants equal.
Thus every unitary in \(\mathcal R\) is scalar.

A unital complex star isomorphism from a group algebra would send every group element, hence every group unitary, to one of these scalar unitaries.
The complex linear span of all such images is scalar and cannot contain \(D\).
This proves the asserted exclusion of such a star isomorphism without asserting an unrelated abstract-ring classification.

### Four unitary loops and the actual torsion-free group

The Laurent identity \(aa^*+bb^*=1\) and commutativity of coefficients give both unitary products and determinant one for every specified \(\zeta\).
At \(-1\), \(a=a^*=1\) and \(b=b^*=0\), so all four loops have basepoint \(I_2\).
The signs in the two differences are correct:
\[
 A_0=2be_{12}-2b^*e_{21},\qquad
 A_1=2ibe_{12}+2ib^*e_{21}.
\]
Thus \((A_0-iA_1)/2=2be_{12}=D\), proving \(\mathcal R\subseteq\mathcal S\).
Since inverses of the generators are their adjoints, the generated star algebra is exactly the complex span of the actual generated subgroup.
Every group word evaluates to \(I_2\), so every element of this span has scalar evaluation and the second character is well-defined.
The connected-circle idempotent-rank argument consequently applies unchanged to every \(M_q(\mathcal S)\).

If a group element \(V\) has finite order \(m\), every pointwise eigenvalue is an \(m\)-th root of unity.
There are finitely many possible characteristic polynomials for a \(2\times2\) matrix with such eigenvalues.
Continuity on the connected circle makes that polynomial constant, and the basepoint fixes it as \((x-1)^2\).
Each pointwise matrix is unitary and hence diagonalizable, so all these matrices are \(I_2\).
Their Laurent entries then agree identically with \(I_2\).
This proves torsion-freeness of the actual group, not just of the individual generators.
The group is finitely generated by construction.

For \(\mathcal S\), the same central element \(P\) remains a non-zero-divisor in the larger Laurent matrix ring.
After localization, conjugation by \(\operatorname{diag}(d,1)^{-1}\) puts the four contained matrix units into standard form inside \(M_2(\mathbb C(z))\).
The same single-entry product test proves that this conjugated subalgebra is prime, without needing it to equal all of that ambient matrix ring.
Clearing central denominators proves primeness of \(\mathcal S\).
Thus both models have the stated faithful tracial representation, character, primeness and all-size idempotent trace formula.

### Explicit linear kernel, trace difference and lifted square

The four actual group elements are distinct because their upper-right entries are \(\zeta b\) with \(b\ne0\).
None is the identity for the same reason.
The induced star homomorphism from \(\mathbb C[\Gamma]\) is surjective onto the represented span.
Its kernel contains the displayed linear combination \(L\), since the paired matrix sums have identical diagonal entries and zero off-diagonal entries.
The four distinct abstract group basis vectors prove \(L\ne0\).
Evaluation after this map agrees with ordinary group augmentation.

Normalized Haar integration gives \(\int a\,dm=\int a^*\,dm=1/2\), so the represented trace of each generator is \(1/2\).
Its canonical group trace is zero because the abstract element is not the identity.
The identity coefficient of \(L^*L\) is the sum of the four squared coefficient moduli, equal to four: distinctness prevents off-diagonal products from contributing at the identity.
Its represented image is zero.
This checks both explicit failures of trace identification and linear injectivity.

For the proposed lift \(X\), equation (14) gives \(\rho(X)=D\).
The two displayed entries of \(U_\zeta U_\eta\) follow by ordinary matrix multiplication.
Equality with \(U_1^2\) in the upper-left entry forces \((\zeta\overline\eta-1)bb^*=0\).
The Laurent domain and \(bb^*\ne0\) imply \(\zeta=\eta\).
The upper-right entry then forces \((\zeta-1)b(a+a^*)=0\); this last Laurent factor is nonzero, so \(\zeta=\eta=1\).
This exhausts all sixteen ordered pairs occurring in \(X^2\) in the actual group.
Only the pair \((u_1,u_1)\) contributes to \(u_1^2\), with coefficient \((1/2)^2=1/4\).
Thus \(X^2\ne0\) even though its represented image is \(D^2=0\).
No zero-divisor conjecture or unproved presentation claim is used in this verification.

### Scope of the control

The construction genuinely combines the listed numerical and ring-theoretic properties with a nonzero square-zero element and infinite current orbit.
Its second model also has an actual finitely generated torsion-free unitary group whose span generates the algebra.
The group embedding is faithful, but the explicit linear kernel prevents identifying its span with the complex group algebra having that group as a basis.
The represented faithful trace is likewise not the canonical group trace.

The original task asks for an exact zero product in that original scalar group algebra.
The proposed lift has been shown not to be square-zero, so these controls supply no such counterexample.
They also assert no Hattori--Stallings conjugacy-class support theorem for either model and contradict no adopted source result.
The central localization and trace-\(1/2\) projection concern new inverse-layer classes whose augmentation is unavailable.
All these boundaries are explicit and mathematically supported.
