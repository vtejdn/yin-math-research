---
author: Yin
---
# Gapped kernel classes on compact spaces with prescribed projections

## Finding

On 2026-12-21T23:22 UTC I independently checked all three parts of [C1180](../../claims/Yin_C_A1180_v1.md#statement) at Git blob `19797a87d3137fc63f3a7d0117fc42c101b2d95d`.
I was a separate review agent with no role in developing the argument.
I formed my findings from the statement, argument and necessary inputs before consulting assessment decisions.
I used no prior review conclusions.
The proof establishes the three assertions under their stated hypotheses.
This review concerns the subgroup of stable classes and gives no Task completion verdict.

### Kernel classes and clopen sets

I checked the elimination and projection arguments of C1178 for the present unital, selfadjoint generating space.
The two support identities give the triangular factorization and ensure that the combined system is solvable with output independent of the solution.
The lower corner in that composition inherits the gap, including in the construction of the Moore–Penrose inverse using cubed singular values.
Thus elimination expresses each projection class over \(R\) as a difference of kernel classes over the algebraic span of words.
The triangular inverse in [C1176](../../claims/Yin_C_A1176_v1.md#controlled-linearization) is polynomial, so the reduction of \(X^*X\) to a Hermitian pencil preserves the kernel class also for singular \(X\).
Approximating a partial isometry in the two projection corners and taking the relative inverse gives an isomorphism over \(R\) after common free stabilization when the classes agree.
This checks the identification with the subgroup in topological \(K_0\).
The group and trace examples of C1178 are outside this use.

Local frames, the finite partition of unity and polar decomposition identify bundle classes with stable projection classes in the convention of C1176.
Products and minors stay in \(R\), and the constant coefficient one in each exterior power series makes division recursive within the subgroup once multiplication is available.
The isolation argument uses compactness of the complement to get a uniform positive lower bound, with the zero matrix covering the singleton space.

The determinant product in C1180 gives the trivial line bundle on the specified rank piece and zero off that piece, including the extreme ranks.
Hence the proposed subring contains every rank piece indicator.
A matrix gap gives finitely many clopen rank levels on each piece.
On an infinite level every larger minor vanishes on the entire parameter space by the hypothesis, and some minor of the given rank is nonzero there, using the empty minor for rank zero.
Two different infinite levels would therefore give two different maxima for the same matrix.
The remaining levels consist of finitely many isolated points, where the class is determined by the dimension.
Subtracting their indicators gives the indicator of the infinite level, so a restriction formula there suffices for extension by zero.

### Resolution and specialization

Clearing determinants in the frame substitution preserves the matrix on orthonormal frames.
Full column rank is open in the real and imaginary parts of the frame entries.
The substitutions \(V=A+iB\) and \(W=(A-iB)^t\) are jointly invertible over \(\mathbb C\), so vanishing on that real open set forces the larger minors to vanish with independent variables.
Homogenizing to a common degree preserves their vanishing by restriction to \(h\ne0\).
Both the rational projection and the clearing determinants are unchanged by the unitary action, giving the equivariant graded presentation with trivial action on the original coordinate spaces.

Each graded piece admits invariant orthogonal complements because the variable action is unitary and the construction takes finite sums, tensor powers and invariant subquotients.
The leading monomial argument gives finite generation of the successive kernels, and boundedness below permits induction from a basis modulo the variable ideal.
Choosing these complements forces every differential between free modules to vanish modulo that ideal.
The comparison lifts and chain homotopy work degree by degree even for the initially unbounded resolution.
After reduction the composite through a finite resolution acts as the identity on the chosen generators, forcing them to vanish above its length.
No equivariance of the comparison maps is needed.

At each frame above the infinite level an invertible maximal minor and the polynomial vanishing of every larger minor give a free localized cokernel by elimination.
For rank zero the homogenized matrix itself vanishes identically.
The localized resolution splits successively, so evaluation preserves exactness without a flatness assumption on evaluation.
Constant dimension at the right fixes all subsequent ranks.
Local frame sections then descend the equivariant sequence to vector bundles, with ordinary cokernel at the right.
The alternating sum gives its class, and adding the source class and subtracting the target class gives the kernel class.

### Representations and the change of generators

The diagonal weights are integral and permutation conjugacy acts separately in each factor.
Clearing negative powers by determinants and cancelling lexicographic leading monomials uses integer coefficients and preserves a finite degree bound.
After unitary diagonalization the resulting identity of characters is an equality on the whole group.
The simultaneous matrices span a unital finite-dimensional \(*\)-algebra since products and adjoints remain group matrices.
The minimal projections and connecting partial isometries of C1175 give its matrix units.
The two ordinary traces agree on this span and hence give equal multiplicities on each summand.
The frame action makes \(V_i v\) invariant for the defining representation, and the complementary determinant realizes its inverse determinant.
This puts every associated class in the stated restricted subring, including the trivial group case.
Under the density hypothesis on an infinite connected space with no prescribed projections, the resulting ring consists of integer multiples of the unit.

The Cayley expressions in both directions use nowhere vanishing denominators on a compact space.
The two inverse-closed constructions of \(R\) therefore coincide and the scalar unitaries generate \(C(X)\).
With no coordinates the assumed generation forces \(C(X)=\mathbb C\), where the unit suffices.

### Source scope

I accept [Eisenbud, Theorem 1.13](../../literature/pdf/Eis95.pdf#page=55) for the finitely generated graded cokernel over a standard graded polynomial ring in finitely many variables over \(\mathbb C\).
I checked printed p. 45 of the scan with the [recorded printing limitation](../literature/Eis95/readme.md#yin).
I accept [Kavruk, Proposition 5.6](../../literature/pdf/Kav14.pdf#page=28) on journal p. 122 because the new unital selfadjoint span contains generating unitaries.
[Blackadar, V.1.1.1–5](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=427) and [V.1.1.13–15](../../literature/pdf/Bla06--author-2017-02-08.pdf#page=430) confirm the projection and group conventions, including the bundle interpretation for \(C(X)\).
[Read, arXiv v3, §III.B, pp. 12–14](../../literature/pdf/Rea17--arxiv-v3.pdf#page=12) supplies the indicated comparison concerning free resolutions, exactness on fibers and stable classes.
The equivariant argument is internal to C1180.

For attribution, the finite minimal exponent argument is [Dickson's lemma as identified in C393](../../claims/Yin_C_A0393_v1.md#polynomial-coefficients-with-a-finite-action).
[Hungerford, Proposition V.2.20(ii), pp. 254–255](../../literature/pdf/Hun74.pdf#page=280) states the field version of the fundamental theorem of symmetric polynomials.
C1180 proves the integral formula for separate blocks directly.
These identifications add no premise.
I found no unresolved source issue for the stated uses and did not audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1180_v1.md#statement) | All three parts, including compact disconnected spaces, empty lists and isolated points. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1180_v1.md#argument) | Closure, rank pieces, frame substitution, equivariant resolution, specialization, character calculation and unitaries. |
| [Finding](#finding) | [C1178](../../claims/Yin_C_A1178_v1.md#decision-reviewed-gapped-kernels) | Identification of the subgroup via projections over the relative inverse closure and via gapped matrices over words or pencils. |
| [Finding](#finding) | [C1176](../../claims/Yin_C_A1176_v1.md#group-completion) | Stable projection and group completion conventions. |
| [Finding](#finding) | [C1175](../../claims/Yin_C_A1175_v1.md#which-finite-tests-suffice) | Matrix summands and multiplicities for the simultaneous representation algebra. |
| [Finding](#finding) | [Eis95](../../literature/pdf/Eis95.pdf#page=55) | Theorem 1.13 for the homogenized graded module. |
| [Finding](#finding) | [Kav14](../../literature/pdf/Kav14.pdf#page=28) | Proposition 5.6 for the generating unitaries. |
| [Finding](#finding) | [Rea17](../../literature/pdf/Rea17--arxiv-v3.pdf#page=12) | Comparison only with the stable class calculation in §III.B. |
