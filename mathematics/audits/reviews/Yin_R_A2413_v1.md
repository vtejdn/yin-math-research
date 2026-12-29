---
author: Yin
---

# Recovering a unital operator space and its possible product from a marked Banach space

## Finding

At 2026-12-29T20:22 UTC I independently reviewed for Yin the entire [statement](../../claims/Yin_C_A2442_v1.md#statement) and [argument](../../claims/Yin_C_A2442_v1.md#argument) of C2442 v1.
The working file had Git blob `d243c36c8804ea435f0edb11bdadb993fd769201` with the contract and earlier Claims at `d568f9822245215e5c9b61afba5a01ea537ecc58`.
I worked as an isolated agent outside proof development with the fixed Claim, contract and necessary mathematical inputs, without earlier findings on this Claim, development discussion or author defenses.
After forming my findings I compared the relevant coverage of [R2314](Yin_R_A2314_v1.md#finding), [R2326](Yin_R_A2326_v1.md#finding), [R2331](Yin_R_A2331_v1.md#finding) and [R2339](Yin_R_A2339_v1.md#finding) on the earlier Claims.

**The proof establishes the characterization, the marked contraction correspondence, the obstruction with one unitary mark and the product criterion.**
The generated cover uses the recovered space as its generating subspace and can be larger.
The recognition of a \(C^*\)-algebra by the scalar test presupposes that the product criterion holds, as in C2357.
This finding covers the operator space and operator algebra comparison in [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract), leaving the full reconstruction and Task completion outside its scope.

### Fixing the prefix matrices

For each fixed prefix length, every admissible tail gives a full copy of the matrix representation.
The embeddings are therefore isometric, including on matrices over a concretely represented \(D\).
The bounds for \(h,k\) are respectively \((q-1)/(2q-1)\) and \(q/(2q-1)\), so the exponential is injective on the relevant imaginary intervals.
The Jordan star algebra contains the continuous functions of each unitary since its powers and adjoints commute.
The tail in \(h\) after digit \(n\) is bounded by \((2q)^{-n}(q-1)/(2q-1)\).
Eventually constant strings ending in the first symbol are dense in the full string space, so the closure of the diagonal values is the entire compact set of sums.
The separated digits thus give continuous spectral projections for each individual site.
The two orthogonal projections at that site kill every other site in \(akb+bka\).
For \(i<j\) the surviving term is \(\mathrm i(2q)^{-n}(E_{ij}^{(n)}-E_{ji}^{(n)})\).
For distinct \(i,j,l\) the Jordan product of \(E_{ij}-E_{ji}\) and \(E_{jl}-E_{lj}\) is \((E_{il}+E_{li})/2\).
This uses \(q\ge3\) and supplies both orientations at each site, hence every finite tensor by commutation across sites.

On a finite stage a unit vector functional composed with \(F\) has trace density \(B\) of trace and trace norm one.
Writing \(B=V|B|\), equality forces the partial isometry \(V\) to fix each eigenvector of \(|B|\) with positive eigenvalue.
Approximation of \(b^*b\) by finite stage squares gives positivity on \(U\).
For the spectral decomposition in the Claim, the column isometry \(S\) and real diagonal \(T\) give the square defect \(S^*T(I-SS^*)TS\ge0\), which persists under norm limits.
The two defects for the real and imaginary parts of each marked unitary sum to zero.
At a selfadjoint element with zero defect, testing both signs of the perturbation makes the Jordan identity hold against every selfadjoint element.
This identity is linear in the first entry and implies preservation of its powers, so the fixed selfadjoint elements of zero defect form a closed real space closed under squaring.
Its complexification is a closed Jordan star algebra containing the generators.
This proves that \(F\) fixes \(U\) without presuming complete positivity.

### Recovering all levels and arrows

For \(z\) in the unit ball of a projection corner and a unit vector \(\xi\) in the complementary range, the two squared output norms average to \(1+\|\phi(z)\xi\|^2\le1\).
The same estimate on the output adjoints removes the other off-diagonal block without taking adjoints in \(D\).
Applying this to both corners of \(1\otimes x\) gives the projection identity of the Claim, which extends by linear span and continuity to \(U\).
Diagonal prefix projections separate any two strings, and a prefix matrix unit connects any two once their tails agree.
This proves the commutant formula for any second Hilbert space.
For an element of \(U\otimes D\) in that commutant, one diagonal entry lies in \(D\) by norm closure and determines the element.

Zero padding into arbitrarily large prefix matrices tests complete contractivity in (2), and the compatible stage contractions extend to the completion.
Every finite probe repeats on \(K\) with the chosen copy first.
Conversely compression is completely contractive and unital.
For an \(m\)-square matrix, the input and output components of a single norm test span at most \(2m\) dimensions.
Compression to that span retains the test even in a nonseparable realization.
Taking suprema proves isometry of \(J\) and recovery of every matrix norm, including rectangular sizes by padding.
The bounds on all coefficients, sesquilinearity, linearity in the input and mark equations are closed conditions in the product of compact disks, and the contractions form a convex set.

In the converse, \(J(e)\) is the constant identity and \(D\) is closed.
Representing its second entries on the indicated direct sum gives the supremum of the coordinate norms at every level.
Thus the multiplication map from each prefix matrix space into \(J(E)\) is isometric, and (1) gives surjectivity after completion.
Pullback along precomposition fixes constants and respects both \(U\)-actions, so restriction to \(D\) determines the whole arrow.
Each coordinate of precomposition is evaluation at a fixed input, giving continuity and the contravariant composition law.
Conjugation in the one-mark example fixes the marks and moves an element by noncentrality, whereas a unital complex-linear scalar endomorphism is the identity.
The separate zero object has empty test space, a unique incoming map from each object and no outgoing marked map to a nonzero object.
The fixed target is independent of \(D\), and the unbounded prefix sizes explain why C2370's finite-level obstruction on the original space does not apply.

### Multiplication and the two probe levels

By the inequality in (3), a finite sum representing zero maps to zero, so the rule is well defined and extends continuously from the dense span.
The ranks \(q^{n-1}\) and \((q-1)q^{n-1}\) eventually accommodate any two blocks of \(m\) rows with the same \(m\) columns.
Row permutation and zero padding then test exactly the \(m\)-th amplification of (4).

The dilation construction of C2357 needs only a unital complete isometry at the start.
Bounded coefficients on increasing unions keep all finite matrix estimates, and the successive tolerances tend to zero on every earlier vector for both operators and adjoints.
Hence every further dilation has zero perpendicular components on a dense union.
In C2363 the regularized scalar diagonal blocks normalize the off-diagonal subspace at every size and the closed positive cone permits removing the regularization.
For the resulting unital system the extension step of C2357 uses the norm-one functional of C2353 (7), whose normalized trace restriction survives extension.
Testing its positive extension on scalar compressions gives complete positivity, and limits of finite compressions retain all coefficients on the system.
In the dilation the complementary projections preserve the two embedded summands, so the matrix units give exactly the isometries of C2363 (4) with height two, domain \(G\) and range space \(G^2\).
None of these steps uses a product on \(D\).

At the bottom unit \(V^*J_2R=J_2\), so projection onto the range of \(V\) loses no norm on \(J_2RG\).
This gives \(VJ_2=J_2R\), hence \(R^*\pi(y)R=y\) for all \(y\in D\).
The restriction of \(\pi\) is a unital complete contraction dilating the maximal realization, which gives \(\pi(y)R=Ry\).
Consequently the top row is \(L(1)x\) in this one realization for every admissible \(L\).
This proves uniqueness even for a single \(a\).
Existence throughout the ball gives closure under multiplication by scaling, so bilinearity and associativity follow in the realization.
Conversely the two orthogonal blocks with entries \(a\) and \(1\) give (3) in any compatible unital algebra realization.
Pointwise multiplication of arbitrary probe values is unnecessary.

The same maximality and extension argument gives the quotient from any generated \(C^*\)-cover by reducing its dilated generators.
In the recovered operator algebra, vector states and polarization detect selfadjoint elements, and a unital contractive functional is real on them.
The span test thus detects closure under adjoints.
At sizes one and two the probes are the states and the unital completely positive maps into \(M_2\), the latter paired with density matrices by the ordinary trace.
For (2), positivity of every unital contractive amplification and the converse positive block test give exactly unital completely positive arrows between \(C^*\)-algebras.
Preservation of just the first two probe levels on \(D\) detects \(2\)-positivity by compression to the span of two vector components, padded if necessary.
This test is on the recovered spaces and drops the requirement of a marked contraction on the full presentation.
For multiplicativity the inclusion in C2346 sends the simultaneous orbit of the pulled back pair into the image of the closed orbit.
Testing \(x,L_{f(u)}x\) gives \(x(f(ua))=x(f(u)f(a))\) for every additive character \(x\).
These characters separate points, so \(f(ua)=f(u)f(a)\).
Conversely multiplicativity intertwines the translations, and compactness gives the inclusion after closure.
On the selfadjoint specialization positivity already preserves adjoints, giving the stated homomorphism scope.

### Source scope

I used the recorded Conway and Munkres results for the functional calculus, positive operators, representations and product topology at the locators below.
I also checked the indicated passages of Paulsen and of Blecher, Effros and Zarikian.
Paulsen's positive-map theorem on a commutative domain applies on \(C^*(1,a)\) for selfadjoint \(a\), so his Schwarz inequality there agrees with the direct square calculation.
The column theorem concerns some completely isometric embedding, while the proof here identifies the multiplier in one fixed maximal unital realization.
I found no unresolved source issue for these uses and made no general audit of the original proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2442 v1 statement](../../claims/Yin_C_A2442_v1.md#statement) | All definitions and conclusions, including the converse, minimal number of additional unitary marks, zero convention, product and arrow scopes. |
| [Finding](#finding) | [C2442 v1 argument](../../claims/Yin_C_A2442_v1.md#argument) | Entire proof including Jordan generation, square equality, corners, all amplifications, compact tests, (1)–(5) and the cover and probe comparisons. |
| [Finding](#finding) | [A0009 v6](../../tasks/Yin_T_A0009_v6.md#contract) | Criterion 3 at the unital operator space, operator algebra and selfadjoint comparison only. |
| [Finding](#finding) | [C2346](../../claims/Yin_C_A2346_v1.md#decision-reviewed-pair-reconstruction) | Additive character separation, orientation of pair inclusion and equivalence to multiplicativity. |
| [Finding](#finding) | [C2357](../../claims/Yin_C_A2357_v1.md#decision-reviewed-bloch-and-generated-cover) | Product-free maximal dilation and extension, minimal generated cover, scalar span test, state and Bloch tests and both arrow classes. |
| [Finding](#finding) | [C2363](../../claims/Yin_C_A2363_v1.md#decision-reviewed-multiplier-orders) | Rectangular extension through (4) for a column subspace with no given multiplication. |
| [Finding](#finding) | [C2370](../../claims/Yin_C_A2370_v1.md#statement) | Scope of fixed finite levels on the original algebra, as a comparison. |
| [Finding](#finding) | [C2353](../../claims/Yin_C_A2353_v1.md#the-normalized-subset-reads-exactly-the-matrix-maps) | Normalized functional, extension and finite-dimensional compression in C2357. |
| [Finding](#finding) | [C1281 v2](../../claims/Yin_C_A1281_v2.md#forward-noncommutative-gelfand-theorem-and-intrinsic-converse-duality) | Trace pairing, recovery of the quadratic envelope and the two arrow tests used in C2357. |
| [Finding](#finding) | [BEZ02](../literature/BEZ02/readme.md#yin) | ArXiv v2, Theorem 4.6 and (9), pp. 14–15, comparison with the column test. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | V.8.1–2 and VIII.1–3 on approximation, spectra and positivity, VIII.4.8 and VIII.5.17 on representations. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#yin) | Theorems 26.6 and 37.3 and §46 on compact products, continuous injections and pointwise topology. |
| [Finding](#finding) | [Pau02](../literature/Pau02/readme.md#yin) | Proposition 2.11, p. 16, Proposition 3.3, p. 27, and Theorem 3.11, pp. 33–34, for comparison with the direct positivity and square estimates. |
