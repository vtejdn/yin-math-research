---
author: Yin
---
# Independent review of infinite square-zero current orbits

## Review context

Review performed at 2026-12-02T07:48 UTC for Yin by a separately assigned proof-review agent.
The fixed object is [C378 v2](../../claims/Yin_C_A0378_v2.md), with candidate decision dated 2026-12-02T07:43, inspected in the working copy based on commit 66e1693c2bf6a1a3950e578924dbc499d4a02118.
The review covers all four assertions, the complete argument, the new external-theorem adoption and the final scope discussion.
The reviewer did not participate in developing this consumer proof and received no development conversation, author explanation or previous conclusion about its new adoption.
No development draft or strategy summary was read.

The same reviewer previously checked the square-zero calculations and the finite-spectrum matrix-unit construction in [R305](Yin_R_A0305_v1.md#whole-finding).
Those local findings are reused at their actual scope and checked against the complete arguments now present in C378 v2.
R305's conditional source boundary does not review or establish this version's new torsion-free exclusion.
[R302 v1](Yin_R_A0302_v1.md#whole-finding) remains a review of C378 v1 only; neither its Serre input nor its earlier conclusions are needed to prove the present square-zero assertions.

The new source dependency is checked against the retained original and the complete [R308 support-theorem finding](Yin_R_A0308_v1.md#support-theorem).
That independent source-proof finding is reused, rather than claiming a new audit of all 33 source pages.
The source unit and R308's separately declared Section 10 recheck were also read as necessary source context.
The scalar augmentation deduction in C378 is independently checked below; the Section 10 recheck is not treated as an independent consumer finding.
The mathematical inspection has not changed either older review's relationship or scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Statement](../../claims/Yin_C_A0378_v2.md#statement) | All four assertions, including arbitrary groups in assertion 1, the torsion-free nonzero hypotheses in assertions 2--3, and both measure assertions. |
| [Whole finding](#whole-finding) | [Argument](../../claims/Yin_C_A0378_v2.md#argument) | Complete square-zero, spectral, matrix-unit, source-augmentation and coefficient-rank proof. |
| [Whole finding](#whole-finding) | [Accepted external theorem](../../claims/Yin_C_A0378_v2.md#accepted-external-support-theorem) | Exact Theorem 1.1 statement, Hattori--Stallings convention, fixed source edition and precise adopted source-proof evidence. |
| [Whole finding](#whole-finding) | [Source statement and convention](../literature/Ope26g/Yin_U001.md#ope26g-u001) | Exactly Theorem 1.1, p. 3, and equation (1.1), p. 2, in the 24 September 2026 33-page author PDF; not the entire rolling unit or later consequences. |
| [Whole finding](#whole-finding) | [Source proof finding](Yin_R_A0308_v1.md#support-theorem) | Reuse of the independent full necessary support-proof inspection of Sections 2--8 and the Section 9 assembly in that fixed edition. |
| [Whole finding](#whole-finding) | [Earlier construction finding](Yin_R_A0305_v1.md#whole-finding) | Reuse only of the square-zero current, finite-spectrum, actual matrix-unit and measure arguments; no inherited unconditional trace exclusion. |
| [Whole finding](#whole-finding) | [New-adoption scope](../../claims/Yin_C_A0378_v2.md#scope-of-the-new-adoption) | All limitations, distinction from matrices and completions, and reapplication to nonzero polynomial outputs. |
| [Whole finding](#whole-finding) | [Fixed-group comparison](../../claims/Yin_C_A0095_v1.md#from-a-single-element-back-to-a-domain) | Accepted same-group square-zero reduction used only for the final interpretation; no premise of assertions 1--4 and no new full C95 audit. |

## Whole finding

The complete statement and argument of C378 v2 are supported with the explicitly adopted Theorem 1.1 as an externally proved input.
The new adoption resolves the source premise that was left conditional in L86, at this exact consumer scope.
No gap was found in the passage from that theorem to scalar augmentation, the finite-orbit contradiction, or any of the subsequent orbit, spectrum and rank conclusions.
The source proof evidence is reused from R308 at its actual independent scope; the present independent finding checks the full local consumer and its applicability.
This review is not a second complete source-proof audit, a formal verification or a Task-completion finding.

### Exact source statement and review applicability

The retained [original PDF](../../literature/pdf/Ope26g.pdf) has 33 pages and identifies OpenAI, the title *The Bass trace conjecture and the characteristic-zero Kaplansky idempotent conjecture*, and the date 24 September 2026.
The [edition record](../literature/Ope26g/readme.md) identifies source revision adc7f1241b42e322a6451854ab7e4b4c146bf78a.
The original title page, complete printed pages 2--3 and the Theorem 1.1 assembly on p. 28 were read for this review.
The definitions and formulas on pp. 2--3 were also checked visually.
No new retrieval of the official source revision was performed; the inspection uses the retained edition identified by that record.

Page 2 defines \(K_0(A)\) using finitely generated projective right modules, with an idempotent matrix acting on columns by left multiplication.
For \(e\in M_q(A)\), the Hattori--Stallings trace is the class of \(\sum_i e_{ii}\) in \(A/[A,A]\).
Equation (1.1) sends a finite group-ring element to its sums of coefficients on the conjugacy classes.
For \(q=1\), the class of \(e\mathbb C[G]\) therefore has exactly the class sums of \(e\).
This matches the consumer's convention and introduces neither a normalized matrix trace nor the ordinary Hilbert-space operator trace.

Theorem 1.1 on p. 3 quantifies over every discrete group, every class in \(K_0(\mathbb C[G])\), and every infinite-order group element.
It imposes no torsion-free, countability, amenability or finite-generation restriction on the source group.
The p. 28 assembly expressly extends the finitely generated case to arbitrary groups through finite-support subgroup reduction and additivity.
Its exact conclusion agrees with equation (8) of C378.

R308's explicit independently reviewed row and binding select that theorem and its complete necessary Sections 2--8 proof with the Section 9 assembly.
The full support-theorem finding was read, including its finite-support subgroup extension and its stated absence of an unresolved gap.
This is sufficient applicable source-proof evidence for the exact theorem being adopted.
The separate self-reviewed relationship for R308's Section 10 consequences supplies no independent stamp for the present consumer and is not required for its local proof.
The excluded integral, fixed-point, Lean and inverse-closure questions are not implicit dependencies.

### Square-zero identities and compact spectral measures

The local hypotheses give \(BC=CB=0\), \(BD=DC=0\) and \(CD=DB\) directly from \(D^2=(D^*)^2=0\).
For \(n=0\), the computation of \(T(DB^n)\) uses \(DC=0\); for \(n>0\), \(B^nC=0\) gives the same result.
Thus \(E_n=DB^n=C^nD\) holds for every \(n\ge0\), including zero \(D\).
The formula \(p(B)D=p(0)D\) then proves square-zero preservation for every polynomial.
All these products have finite support in the original scalar group algebra.
They use no Serre presentation or conclusion from v1.

Because \(H=H^*\) is bounded, \(T=(L_H-R_H)/2\) is bounded self-adjoint on the tracial Hilbert space.
The inner-product calculation gives \(\langle T^nD,D\rangle_2=\tau(B^{n+1})\).
Both \(\mu_D\) and \(t\,\nu_B\) are finite positive measures supported on a common compact real interval, so equality of their moments gives their equality by polynomial density.
The zeroth moment checks the total mass \(\tau(B)=\|D\|_2^2\); no probability normalization of \(\mu_D\) is assumed.
Weighting by \(t\) kills its zero atom even if \(\nu_B\) itself has a zero atom.
This identity alone implies no positive spectral gap.

### Finite orbit and the actual algebraic projections

Any nonzero polynomial relation in the cyclic vector expresses a highest iterate in terms of earlier ones, and applying \(T\) then bounds the entire cyclic span.
A constant nonzero relation forces \(D=0\), which is the zero-dimensional boundary case.
This checks both directions of the finite-orbit criterion.

The norm identity
\[
 \|Dq(B)\|_2^2=\tau(B|q(B)|^2)
\]
has a positive operator on the right.
Faithfulness and continuous functional calculus imply \(t|q(t)|^2=0\) at every spectral point, so all positive spectral values are roots of the nonzero polynomial.
Conversely, vanishing on the finite positive spectral set leaves \(q(B)\) supported at zero, and \(D\) kills that spectral subspace because \(D^*D=B\).
The empty positive spectrum gives \(B=D=0\), so assertion 1 includes this case correctly.

For nonzero \(D\) and finite positive spectrum, the interpolation polynomial \(p_\lambda\) has real coefficients, vanishes at zero, and selects exactly the isolated positive value \(\lambda\).
The resulting \(P=p_\lambda(B)\) is a nonzero orthogonal projection in \(\mathbb C[G]\), rather than merely in its completion.
The equations \(PD=0\) and \(BP=\lambda P\) give \(W^*W=P\), \(WP=W\), \(PW=0\), and \(W^2=0\).
They imply all the stated matrix-unit products and the nonzero orthogonal projection \(Q=WW^*\).
Thus the construction uses only finite products and complex scalars, without a rational inverse, affiliated closure or an extension of augmentation.

Since \(\varepsilon(D)^2=0\), one has \(\varepsilon(D)=0\), then \(\varepsilon(B)=0\) and \(\varepsilon(P)=p_\lambda(0)=0\).
The same finite algebra homomorphism gives \(\varepsilon(W)=\varepsilon(Q)=0\).
The projection \(P+Q\) differs from the identity by its augmentation, and its nonzero projection complement has positive trace.
With \(\tau(P)=\tau(Q)>0\), this proves the strict upper bound \(1/2\).
The converse matrix-unit control has \(H=e_{11}-e_{22}\) and \([H,e_{12}]=2e_{12}\), as asserted.
These conclusions agree with the unchanged local construction previously checked in R305.

### New scalar augmentation deduction and finite-orbit exclusion

An idempotent \(e\in\mathbb C[G]\) defines a finitely generated projective right module because
\[
 \mathbb C[G]=e\mathbb C[G]\oplus(1-e)\mathbb C[G].
\]
The sum is direct by applying left multiplication by \(e\), so no centrality or self-adjointness is needed for this source interface.
The source's \(q=1\) convention identifies its Hattori--Stallings coefficients with the sums of \(e\)'s coefficients on each conjugacy class.

If \(G\) is torsion-free, every nonidentity conjugacy class consists of infinite-order elements.
The adopted support theorem makes every such class sum zero.
Only finitely many classes meet the finite support of \(e\), so summing the class sums is an exact finite operation.
The identity class is a singleton, and its coefficient is \(\tau(e)\).
The sum of all coefficients is \(\varepsilon(e)\), proving equation (13) directly.
This argument does not use a matrix-idempotent triviality theorem or any part of the source's positive-similarity proof.

For the explicitly constructed orthogonal projection \(P\), equation (13) and \(\varepsilon(P)=0\) give \(\tau(P)=0\).
The faithful trace on \(L(G)\) and \(P\ne0\) give \(\tau(P)>0\).
This contradiction excludes the finite-positive-spectrum possibility for every torsion-free \(G\) and every nonzero square-zero scalar \(D\).
No restriction to finitely generated groups, special coefficients or a predetermined support has been inserted.

The established equivalence consequently forces infinite-dimensional current span.
A dependence in any finite initial segment would contradict this by the same cyclic recurrence.
Hence every nonzero polynomial gives a nonzero output, which is square-zero by (1).
A normal bounded square-zero operator is zero, so these nonzero outputs are all nonnormal.
This proves the full quantifiers of assertion 2 after the exact source adoption.
It does not assert that any such \(D\) exists.

### Full commutator-column rank and exterior support

From the two expressions for \(E_n\), direct multiplication gives \(E_nD^*=C^{n+1}\) and \(D^*E_n=B^{n+1}\).
Thus the proposed \(H_{n+1}\) really is the coefficient element used in the matrices.
If a linear combination vanishes, \(Cp(C)=Bp(B)\).
Multiplication by \(B\) uses \(BC=0\) to give \(B^2p(B)=0\).
Functional calculus then forces \(p\) to vanish at every positive spectral value of \(B\).
There are infinitely many distinct such values, so the polynomial is identically zero.
This proves independence of all \(N+1\) commutator columns without calling upon v1's Serre argument.

Every current of degree at most \(N\) is supported in \(U_N\), so coefficients outside \(U_N\) impose no missing condition.
The rows of \(B_{N,R}\) enforce exactly the vanishing of every possible coefficient outside \(R\).
Independence of \(E_0,\ldots,E_N\) identifies a nonzero polynomial coefficient vector with a nonzero output.
Thus existence of a nonnormal output in \(R\) is precisely existence of a nonzero vector in \(\ker B_{N,R}\), equivalently its rank being less than \(N+1\).
This is the existential criterion stated in (6), not a claim that every polynomial has the target support.

The matrices use actual group elements after coefficient collection, and the rank is complex rank.
No group word-problem algorithm or numerical rank tolerance is presumed.
Empty rows are harmless: if \(R\) contains \(U_N\), the exterior matrix is zero; if \(R\) is empty, the matrix has full column rank by current independence.
For \(N=0\), the criterion says exactly that the support of nonzero \(D\) is contained in \(R\).
Full rank of \(C_N\) supplies no reason for the exterior matrix to lose rank.

### Infinite positive measure support and remaining scope

Faithfulness gives \(\operatorname{supp}\nu_B=\sigma(B)\): a nonzero nonnegative continuous function on the spectrum produces a nonzero positive operator with positive trace.
For a fixed positive spectral point, choose a neighborhood bounded away from zero.
Its positive \(\nu_B\)-mass remains positive after multiplication by \(t\).
Thus every positive spectral point also belongs to \(\operatorname{supp}\mu_D\), giving its infinite positive support in the torsion-free nonzero case.
This does not decide the location of accumulation points, and the absent zero atom is not confused with a gap.

Every nonzero polynomial current satisfies the same scalar square-zero hypotheses, so assertion 2 can be reapplied using that output's own self-commutator and current operator.
The final statement about its infinite orbit and spectrum is therefore justified, without identifying its new current operator with the original \(T\).
The accepted C95 same-group reduction supplies the final interpretation of a hypothetical zero-divisor pair; it is not a premise of assertions 1--4.

The proof excludes only the finite-current-orbit spectral type of a nonzero square-zero scalar element.
It neither constructs such elements nor rules out their infinite spectral type.
General cubic solutions, matrix-valued elements, completed-algebra projections, inverse-closure projective classes, and a universal support decrease remain outside the conclusion.
The older conditional L86 record and the earlier v1 review keep their actual historical scope.
