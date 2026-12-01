---
author: Yin
---
# Short adjoint-pencil kernel chains: independent proof review

## Whole finding

At 2026-12-01T18:34 UTC, an agent outside the substantive development of C_A0110_v5 independently checked its complete [statement](../../claims/Yin_C_A0110_v5.md#statement) and [argument](../../claims/Yin_C_A0110_v5.md#argument) for Yin.
Only the fixed candidate and necessary dependencies were supplied for this inspection; no draft, new development dialogue or author explanation was read.
The reviewer had independently checked earlier versions, including the actual-image input in v4, but did not develop the present polynomial-kernel proof.
The findings below were formed without consulting the candidate's assessment.

The self-contained argument proves the stated shortest-chain bounds, endpoint conditions, degree-one equivalence and exact finite-system criterion under the actual-word and cubic hypotheses.
No blocking mathematical error was found.
The rank-six conclusion controls the existence of a short vector, not the degrees of every basis vector.
The missing For75 original remains a source-comparison limitation; no theorem from that unread article is needed for the checked proof.

### Actual rank and both constant kernels

The faithful projective representation in [C_A0108](../../claims/Yin_C_A0108_v1.md#statement) makes the images of the nonidentity words \(u,v,u^{-1}v\) noncentral.
The division algebra has prime degree three, so each generates a degree-three field.
Its irreducible cubic is separable in characteristic two.
The splitting-centralizer argument retained in [v4](../../claims/Yin_C_A0110_v4.md#excluding-the-common-centralizer-degeneracy-for-actual-word-pairs) therefore gives centralizer dimension three.
Because \(\operatorname{Trd}(I)=1\), its trace-zero subspace has dimension two.
Thus \(A\) and \(B\) both have rank six on the eight-dimensional space \(D_0\).
The ordered identity
\[
 A+B=\operatorname{Ad}U\,(I+\operatorname{Ad}(U^{-1}V))
\]
gives rank six and the asserted centralizer kernel for \(A+B\) as well.

The original cubic hypothesis supplies the v4 exclusion \(\ker A\cap\ker B=0\).
Its exact input and argument were independently checked in [R_A0255](Yin_R_A0255_v1.md#whole-finding), and the required v4 sections were reread here.
This reuse concerns actual words; the ambient counterexamples do not satisfy that input.

The full reduced-trace pairing is nondegenerate by the split matrix calculation and descent of the rank of its Gram matrix.
Since the scalar line is nondegenerate and its orthogonal complement is \(D_0\), the restricted pairing is nondegenerate.
Cyclicity gives the adjoint \(\operatorname{Ad}(U^{-1})-I\), whose kernel is the same trace-zero centralizer as that of \(A\), and likewise for \(B\).
Identifying linear functionals with vectors by this nondegenerate pairing therefore excludes nonzero common left null vectors too.
A constant polynomial kernel vector is exactly such a common null vector on its respective side.
Every nonzero polynomial kernel vector on either side consequently has positive degree.

A nonzero six-by-six minor at a rank-six specialization is also nonzero over \(K(t)\).
Thus the generic rank is at least six, and a vanishing determinant makes it six or seven.
The independent central variable \(t\) is used over \(K=\mathbb F_2(s)\) throughout; it is not specialized to a rational function of \(s\).

### Polynomial bases, primitivity and complementary minors

For the polynomial matrix \(N\), the quotient of \(K[t]^n\) by its kernel is its polynomial image.
That image is a finitely generated submodule of a free module over the principal ideal domain \(K[t]\), hence is free.
The exact sequence splits, so the kernel is a direct summand, free of rank \(n-r\).
The identical argument applies to the left kernel.
No saturation or rational-versus-polynomial kernel assumption is missing.

For a dependence among the leading coefficient vectors of a polynomial basis, choose a participating vector of largest degree.
Multiplying the other participating vectors by the required nonnegative powers of \(t\) aligns their degrees with it.
An elementary column replacement cancels its leading coefficient, preserves the basis and strictly reduces the sum of degrees.
A basis vector cannot become zero under this unimodular operation.
The decreasing nonnegative integer sum proves termination with independent leading coefficient vectors.
The leading coefficient of their exterior product is then their nonzero exterior product, so its degree is exactly the sum of the vector degrees.
The same reasoning applies on the left.

A direct-summand inclusion matrix has a polynomial left inverse after its basis is identified with a free module.
Cauchy--Binet applied to their product equal to the identity expresses one as a polynomial linear combination of the maximal minors of the inclusion matrix.
These minors, the coordinates of the kernel exterior product, therefore have greatest common divisor one.
This proves the primitivity used in the next step on both sides.

Over \(K(t)\), the rank-\(r\) row and column spaces each have one-dimensional top exterior power.
Taking complementary coordinate indices identifies the row-space Pluecker vector with the annihilating right-kernel Pluecker vector, and the column-space one with the left-kernel vector, up to fixed complementary signs and scalar factors.
The rank-one matrix of maximal minors is consequently an outer product of the two kernel vectors times a single nonzero scalar \(c(t)\in K(t)\).
The scalar can be fixed by any nonzero maximal minor; the remaining minors have the same value of that scalar by the exterior-power identity.

Write \(c=a/b\) with coprime polynomials.
If an irreducible polynomial divided \(b\), primitivity supplies one coordinate of each kernel vector not divisible by it.
The corresponding product is a nonzero coordinate of the outer product, and multiplying it by \(a/b\) could not be a polynomial maximal minor.
This contradiction proves \(c\in K[t]\).
Choose a coordinate of highest degree in each kernel exterior product.
Their product corresponds to an actual maximal minor, and multiplication by the nonzero polynomial \(c\) has degree equal to the sum of their degrees and \(\deg c\).
Hence a degree bound \(d\) for all maximal minors proves exactly
\[
 \sum_i\varepsilon_i+\sum_i\eta_i\le d.
\]
This validates the candidate's degree inequality directly, without a matrix-pencil classification or an imported minimal-basis degree theorem.

### The two generic ranks

In rank six, the two right and two left basis degrees are all at least one.
The six-by-six minors of an affine pencil have degree at most six, so their four-degree sum is at most six.
Subtracting the two positive left degrees gives \(\varepsilon_1+\varepsilon_2\le4\), and therefore at least one right vector has degree at most two.
Taking a vector of least degree retains this upper bound.
The proof does not imply that both right basis degrees are at most two, and the statement does not make that stronger assertion.

In rank seven, a nonzero seven-by-seven minor makes the adjugate nonzero.
The single primitive generators on both sides give
\[
 \operatorname{adj}M=c(t)p(t)q(t)^{\mathsf T}
\]
with polynomial \(c\ne0\).
Every possible degree-seven leading coefficient is a seven-by-seven minor of \(A\), and vanishes because \(\operatorname{rank}A=6\).
Thus every adjugate entry has degree at most six.
At zero and one, the ranks of \(B\) and \(A+B\) make all seven-by-seven minors vanish.
A primitive vector cannot vanish at either point: otherwise every coordinate would have the corresponding common linear factor.
The two nonzero specialized vectors have nonzero outer product, so the adjugate identities force \(c(0)=c(1)=0\).
Since these are distinct points also in characteristic two, \(t(t+1)\mid c\).
The exact product-degree calculation then gives \(\varepsilon+\eta+2\le6\).
Using \(\eta\ge1\) yields \(\varepsilon\le3\).
All three rank-six positions and the absence of both constant kernels are used at their correct places.

### Endpoints and the degree-one characterization

If a least-degree polynomial kernel vector vanished at zero or one, all its coordinates would be divisible by \(t\) or \(t+1\).
Division would preserve the kernel equation, since multiplication by that nonzero scalar polynomial is injective on the free target module.
It would give a nonzero vector of smaller degree, a contradiction.
The top coefficient is nonzero by the definition of degree.
Coefficient comparison gives precisely the displayed recurrence, and evaluation at one identifies the third endpoint with \(\ker(A+B)=C_D(U^{-1}V)_0\).

For degree one, \(a=w_0\in\ker B\) and \(b=w_1\in\ker A\), so the middle equation \(Aa+Bb=0\) is equivalent to \((A+B)(a+b)=0\).
Each pair of the three centralizer planes has zero intersection.
For the two new pairings, a vector commuting with \(U\) and \(U^{-1}V\) commutes with \(V\), while one commuting with \(V\) and \(U^{-1}V\) also commutes with \(U=V(U^{-1}V)^{-1}\).
Both reduce to the established common-kernel exclusion.
Thus a nontrivial relation among the three planes has all three components nonzero and supplies a genuine degree-one vector \(a+tb\).
Conversely such a vector supplies that relation.
This proves the stated equivalence, rather than only a necessary condition.

For any of the three noncentral \(W\), a linear relation among \(I,W,W^{-1}\), multiplied by \(W\), would be a polynomial relation of degree at most two.
The cubic minimal polynomial excludes it.
These three elements are therefore a basis of its three-dimensional centralizer.
Projection along the scalar line is \(X\mapsto X+\operatorname{Trd}(X)I\), since \(\operatorname{Trd}(I)=1\) and the characteristic is two.
The two stated projected vectors give a basis of the centralizer plane.
Their combined six-vector dependence is exactly the failure of the three-plane sum to be direct.

### Finite systems and source limits

The recurrence has \(m+1\) vector unknowns and \(m+2\) vector equations in the eight-dimensional space \(D_0\).
The block systems consequently have sizes \(24\times16\), \(32\times24\) and \(40\times32\) for \(m=1,2,3\), respectively.
A nonzero solution is exactly a nonzero polynomial kernel vector of degree at most the selected \(m\).
Any such vector makes the determinant vanish over \(K(t)\).
Conversely the checked rank bounds supply such a vector by \(m=3\), or by \(m=2\) in generic rank six.
Since a degree-zero vector is excluded, the first noninjective system detects the least possible positive degree.
This verifies the finite exact test under the stated hypotheses without truncating series or passing to a finite group quotient.

The recurrence coefficients and endpoint vectors are elements of the rational algebra and its trace-zero space; they are not asserted to be actual group images.
The constant-field centralizer theorem therefore cannot be applied to an arbitrary endpoint without its own hypotheses.
Nothing here excludes chains of degrees one, two or three, proves that a degree-one relation implies \(\lambda=0\), or resolves the original zero-divisor problem.
These boundaries are maintained in both the statement and argument.

The [For75 source notes](../literature/For75/readme.md#yin-edition-and-inspection-limits) were read for their actual inspection limits.
They record metadata and abstract inspection, failed access to the publisher PDF and an outstanding original/passage comparison at the existing maintenance home.
This review does not certify inspection of the original or adopt any theorem from it, and does not close that follow-up.
The complete mathematical degree argument above is independently sufficient at the claimed scope.
The current inspection uses exact algebra, not a numerical experiment, and is not formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole finding](#whole-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole finding](#whole-finding) | [Target statement](../../claims/Yin_C_A0110_v5.md#statement) | Both generic ranks, existence of a least-degree chain with the stated bounds, nonzero endpoints, exact degree-one equivalence and scope limitations. |
| [Whole finding](#whole-finding) | [Target argument](../../claims/Yin_C_A0110_v5.md#argument) | Entire proof: actual rank and both kernels, PID bases, primitive exterior products, maximal-minor factorization, degree bounds, endpoint planes and finite systems. |
| [Whole finding](#whole-finding) | [Faithful model](../../claims/Yin_C_A0108_v1.md#statement) | The actual degree-three representation and projective faithfulness excluding central images of the three nonidentity words. |
| [Whole finding](#whole-finding) | [Original cubic hypothesis](../../claims/Yin_C_A0110_v1.md#statement) | The exact cubic condition used to invoke v4; the other old tests are not assumed as extra hypotheses for the rank calculation. |
| [Whole finding](#whole-finding) | [Actual-image statement](../../claims/Yin_C_A0110_v4.md#statement) | Noncommutativity and absence of a common trace-zero adjoint kernel for actual pairs satisfying the cubic condition. |
| [Whole finding](#whole-finding) | [Centralizer dimensions](../../claims/Yin_C_A0110_v4.md#actual-words-cannot-centralize-a-constant-cubic-field) | Splitting-centralizer dimension argument and its unchanged actual-image input; general separable cubic centralizers are handled in the following bound section. |
| [Whole finding](#whole-finding) | [Common-kernel exclusion](../../claims/Yin_C_A0110_v4.md#excluding-the-common-centralizer-degeneracy-for-actual-word-pairs) | The actual-word common-kernel exclusion, separability of noncentral cubic generators and their three-dimensional centralizers. |
| [Whole finding](#whole-finding) | [Earlier independent v4 finding](Yin_R_A0255_v1.md#whole-finding) | Reused complete v4 proof and its faithful-model foundations at the exact unchanged scope needed here. |
| [Whole finding](#whole-finding) | [For75 limits](../literature/For75/readme.md#yin-edition-and-inspection-limits) | Only the recorded background and access limits; no original theorem or proof is adopted, and the source follow-up remains open. |
