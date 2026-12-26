---
author: Yin
---

# Independent review of the cyclic quotient and the width of the three-row factorization

## Finding

At 2026-12-26T08:33 UTC I independently reviewed for Yin the entire [statement](../../claims/Yin_C_A1925_v2.md#statement) and [argument](../../claims/Yin_C_A1925_v2.md#argument) of [C1925 v2 proposed at 2026-12-26T08:31 UTC](../../claims/Yin_C_A1925_v2.md#decision-initial).
I worked in a separate agent context and took no part in development or repair.
I formed my mathematical judgment from the fixed text, the relevant Task contracts and the necessary mathematical inputs before checking the decisions and review coverage of the dependencies.
I received no prior verdict on this Claim, development discussion or author defense.

**The argument proves the statement, including the applications at their stated scopes.**
The last substitution gives a factor of degree \(g^{-1}J\) in the cyclic quotient.
The hyperbolic application retains its two external assumptions.
The result restricts possible constructions for [A0006 v2](../../tasks/Yin_T_A0006_v2.md#contract) and gives special cases concerning [A0001](../../tasks/Yin_T_A0001_v1.md#contract) and [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract).
It supplies no general resolution of these Tasks.

### The normalized equations and the trace

With the summed trace the rank of the target is \(s(3-\nu)\).
Since the image of \(UV\) has dimension at most \(r\), rank subadditivity proves (1) without any assumption on injectivity or on blocks of the factors.

Write \(B_{ij}=d_i C_{ij}c_j\) with \(c_1=e\).
On each tree edge the equation \(d_i h_{ij}c_j=e\) for the chosen label \(h_{ij}\) determines the next multiplier uniquely.
Assume now that \(u\) is injective.
The six entries are affiliated units by the automorphisms, the nonzero scalars and finiteness of the trace.
On the original right affiliated columns the three successive maps are \(F_i=\beta^{i-1}(X)/2\) for \(1\le i\le3\).
On the transformed columns they are \(c_{i+1}^{-1}F_i c_i\), with \(c_4=c_1\).
Their product in reverse index order is \(Z\), and the last map is
\[
 -B_{31}^{-1}B_{33}=-g^{-1}a^{-1}B_{33}.
\]
In particular \(Z=g^{-1}T\) with \(T=-a^{-1}B_{33}M_2M_1\).
All factors of \(T\) are units of \(D_K\) since the right coset decomposition reflects affiliated invertibility and preserves support traces.
The inclusion \(D_K\subseteq D_J\) follows by inverse closure, also for an enlarged \(K\).
Projection to the first coordinate and the two reconstruction maps identify the kernel modules, hence their traces by polar decomposition.
This gives \(\nu=\dim_L\ker(I-Z)\) without a factor of three.

For a character \(\chi\) inflated from \(L/J\), conjugating by \(\delta_h\mapsto\chi(h)\delta_h\) sends \(Z\) to \(\chi(g)^{-1}Z\).
It takes the kernel for eigenvalue one to that for \(\chi(g)\) and preserves its trace.
On a finite sum of these kernels the Lagrange polynomials in \(Z\) recover each component, so the addition map is injective on the external direct sum.
Its polar decomposition gives additivity even when the kernels are not orthogonal.
For infinite \(q\) this gives \(m\nu\le1\) for every \(m\).
For finite \(q\),
\[
 Z^q=g^{-q}\prod_{j=1}^q(g^{q-j}Tg^{j-q})\in D_J,
\]
where the factors are ordered from left to right by increasing \(j\), giving just \(T\) after \(g^{-1}\) for \(q=1\).
Indeed \(g^q\in J\) and conjugation by \(g\) preserves \(D_J\).
On \(\ker(I-Z^q)\) the interpolation polynomials for the \(q\)-th roots sum to the identity and have images in their respective kernels since the roots are simple.
The scalar kernel projection computed over \(J\) has the same trace in \(L\) by the right coset decomposition, giving (2).
For an exact product with positive deficit this gives \(0<3s-r\le s\nu\le s/q\).

### The projection and the logarithmic estimate

The right factor \(P\) in the average gives \((I-Z)S=(I-Z^q)P/q=0\).
Both \(P\) and \(S\) fix \(\ker(I-Z)\), so the reconstructed column gives the claimed idempotent without any commutation hypothesis on \(P\).
The image of \(E\) on right affiliated columns equals \(\ker(I-E)\), hence the supports of \(EE^*\) and \((I-E)^*(I-E)\) are complementary.
On those two supports \(A(A+B)^{-1}\) acts respectively as the identity and zero.
The division closure is closed under adjoints by taking adjoints of rational expressions.
For any square affiliated unit over it, each initial set of columns has zero kernel, so its Gram matrix is an affiliated unit.
The successive scalar Schur pivots of the full Gram matrix are therefore invertible in the division closure, giving the inverse there and then the original matrix inverse.
This use of C132 works without any countability or direct product assumption.

The polar unitary and \(\alpha(X)=X^{-1}\) give equal strict tails of \(\log|X|\).
Odd clipping gives zero trace logarithm and changes each factor on rank at most \(2f(T)\).
Multiplicativity for the \(3q\) bounded invertible factors gives \(\tau(\log|W|)=0\), and \(\|W^{-1}\|\le e^{3qT}\).
Replacing one factor at a time gives rank loss at most \(6q f(T)\).
Intersecting the kernel of \(W-8^q Z^q\) with that of \(I-Z^q\) leaves dimension at least \(q\nu-6q f(T)\).
On this intersection \(W\) acts by \(8^q\), so its vectors cannot lie in the strictly lower spectral space of \(|W|\) unless zero.
For the trace \(p\) of that space this gives
\[
 0=\tau(\log|W|)\ge 3q\bigl(b-(T+b)p\bigr),
 \qquad p\le1-q\nu+6q f(T).
\]
This proves (3), including possible atoms at the thresholds.
Cutting \(\alpha(u)^{-1}\) on the right at \(e^T/\|u\|\) leaves a product of norm at most \(e^T\).
The discarded product costs at most the trace of \(|u|\) in \((0,\|u\|e^{-T})\), by polar inversion.
For \(q\nu=1\) this trace dominates \(b/(6q(T+b))\), whose integral diverges even after shifting by \(\log\|u\|\).
When \(D_J\) is a division ring, \(I-Z^q\) is zero or an affiliated unit, so finite logarithm excludes the sole positive possibility.

### Support conditions and incidence groups

C513 applies over \(\mathbb C\) to locally indicable \(J\), including the trivial subgroup.
Thus \(B_{11}\) is injective with finite logarithm, as is \(u\) by unitary translation.
For infinite cyclic quotient any finitely generated subgroup of \(L\) outside \(J\) maps onto a nonzero subgroup of \(\mathbb Z\).
For finite quotient one only needs the finite-index determinant-class conclusion of C513 for \(L\).
Unitary row and column transformations preserve singular laws.
Under (4) take the original support-generated \(K\).
In \(H/N\) each cell has one label, so the tree cells normalize to the identity and the last cell does too after multiplication by \(g^{-1}\).
This gives \(J\le N\) by normality, without imposing equivariance on \(N\).

The based section of C754 takes an omitted boundary to a conjugate of a word with trivial polynomial label.
C755 retains the same projected line parameters and untruncated labeling.
For the based letters \(l,r,x\), the equality \(l^{-1}r=h x\) with \(h=l^{-1}r x^{-1}\) gives the displayed correction \((h-1)x\) on an omitted face and zero correction elsewhere.
The vanishing of the constant contribution for the modular weights is over the construction field, where the line polynomial has degree below the field size minus one.
An arbitrary characteristic-zero lift need not retain that vanishing.
When the marked part is the stated target, (1) applies to the whole remaining error, including any extra terms.
Splitting off \(a\) rows and the remaining portions of \(c\) columns bounds this rank by \(a+c\).
The strict inequality allowed in C1922 (6) would therefore contradict full rank after its complex lift.

In the infinite central extensions of C756 and C1091, the whole center is characteristic and torsion-free abelian, so all six supports satisfy (4) from one coset for \(u\) under automorphisms of the group itself.
For the punctured groups, reduction of the polynomial labels modulo powers of the variable separates the image.
The finite residual is therefore contained in the free kernel, is itself free and is characteristic.
In a common finite image of order \(d\) detecting the finitely many detectable indices, a permutation of order \(o_i\) by regular translation has \(d/o_i\) cycles.
The kernel dimension of its difference from the identity is the number of cycles even in characteristic dividing \(o_i\).
Each detected index thus costs at least \(d/2\) out of \(md\) available rank, proving the bound \(2m\) with multiplicities and the repeated-element consequence.

Finally the finite rows of \(C\) satisfy the exponential square summability in [BMM26 v1, Theorem B](../literature/BMM26/Yin_U001.md#bmm26-exponential-coefficients).
For the torsion-free hyperbolic group of C755, surjectivity of reduced assembly and the integral index pairing as specified in §8.1 would give integral image rank and hence integral nullity.
For a translate of a nonzero element of \(\mathbb ZN\), C513 gives injectivity and finite logarithm.
Positive integral nullity would force \(\nu=1\), hence \(Z=I\) by faithfulness, contrary to C1922 (5).

### Sources and limits

I checked the selected decisions and reused the independent coverage of [R1887](Yin_R_A1887_v1.md#finding), [R275](Yin_R_A0275_v1.md#exact-one-sided-criterion-over-the-actual-subgroup-division-ring), [R166](Yin_R_A0166_v1.md#maximal-rank-fibers), [R456](Yin_R_A0456_v1.md#finding), [R706](Yin_R_A0706_v1.md#finding), [R707](Yin_R_A0707_v1.md#finding), [R708](Yin_R_A0708_v1.md#finding) and [R1048](Yin_R_A1048_v1.md#finding) at the interfaces below.
The [finite tracial form of bounded multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) applies only to the clipped products here.
The [integer certificate](../literature/KPS01/readme.md#integer-certificate) used in C1922 permits composite moduli.
For local indicability I used the free action criterion checked in [R706](Yin_R_A0706_v1.md#sources-prior-coverage-and-limits) and the finitely generated abelian structure theorem checked in [R456](Yin_R_A0456_v1.md#source-coverage).
I found no missing substantive source for these uses.
I relied on the recorded source inspections without a new audit of the original proofs and did not verify the two conditional assembly and index inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1925 v2 proposal](../../claims/Yin_C_A1925_v2.md#decision-initial) | Fixed proposal dated 2026-12-26T08:31 UTC and the selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1925_v2.md#statement) | All hypotheses and conclusions, including (1)–(4), the projection implication and the applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1925_v2.md#argument) | Entire proof through the two incidence constructions, the finite residual and the conditional hyperbolic consequence. |
| [Finding](#finding) | [C1922](../../claims/Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Ordered substitutions, polar clipping, spectral cutoff for the input and the arithmetic lifting test with omissions. |
| [Finding](#finding) | [C373 v3](../../claims/Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual subgroup inclusions, inverse closure, support traces and reflection of units. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#decision-maximal-fiber) | Scalar Gram elimination for a matrix invertible over the affiliated algebra. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Division ring and logarithms over locally indicable groups and determinant class at finite index. |
| [Finding](#finding) | [C754](../../claims/Yin_C_A0754_v1.md#decision-reviewed-free-kernel) | Free kernel on the based group, omitted words, residual finiteness of the image, interpolation and rectangular product. |
| [Finding](#finding) | [C755](../../claims/Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Projected lines, modular factorization, torsion-freeness and hyperbolicity of the punctured group. |
| [Finding](#finding) | [C756](../../claims/Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Identification of the omitted words and infinite central subgroup in the torsion-free extension. |
| [Finding](#finding) | [C1091](../../claims/Yin_C_A1091_v1.md#decision-reviewed-line-precision) | Preservation of the infinite central generator in the torsion-free group for all moduli. |
| [Finding](#finding) | [BMM26 §8.1](../literature/BMM26/Yin_U001.md#bmm26-section-8) | Conditional integrality for the finite three-row operator under assembly surjectivity and the index pairing. |
