---
author: Yin
---
# The top eigenspace obstruction and the conditional determinant conclusion in C2532

## Finding

On 2026-12-30T10:26 UTC an isolated agent independent of proof development reviewed the entire statement and argument of C2532 v1 for Yin.
The initial inputs were the mathematical text, the specified project dependencies and comparisons below, the A0006 v2 contract and the applicable rules.
The reviewer used no prior review as evidence and received no development discussion or author defense.
The check covers the applications of the project results, without a new audit of their full underlying chains.

The construction, the obstruction for coincident eigenspaces and both conclusions about noninteger nullity pass.
The last deduction of an **injective** divergent Gram matrix on a **finitely presented** torsion-free group has an unresolved support issue.
I cannot endorse the entire statement on the supplied inputs.

### The last implication

C1108 gives an injective positive integral Gram example on a finitely generated torsion-free group under failure of complex strong Atiyah on torsion-free groups.
Its separate implication under finitely presented failure gives failure of individual determinant class on the finitely presented torsion-free universal group.
The latter conclusion allows a kernel under the omitted-zero definition in the contract.
For a divergent matrix \(X\), passing to \(X^*X\) doubles the logarithm but preserves \(\ker X\).
Nor does finite generation of the group in the first conclusion imply recursive presentability for an application of C413.
The final paragraph of C1108 invokes C1099 (1) by contradiction under individual determinant class, without specifying injectivity of the divergent witness there.
The stronger conclusion needs verification that the contradiction follows already from finiteness for injective integral matrices on the finitely presented group, or another argument supplying that witness.
C1099 was outside the assigned inputs.
The stronger conclusion may still hold.

### The fixed matrix

The input from C2013 is the matrix before congruence.
Its kernel column gives \(S_{12}=-P_1\alpha\beta^{-1}\), hence the claimed row factorization by selfadjointness and the kernel equation.
Both tensor rows include the identity, so their products with their adjoints dominate the identity.
The positive invertible pivot then gives the gap in each compression.
Positivity at \(v\delta_e\) and identity augmentation exclude a nonzero vector in the kernel of \(R_e\).

The tree estimate gives \(c=4-2\sqrt3>0\).
On the complement of the kernel of \(R\), the loss from \(p\) lies between the gap times \(2^\ell\) and \(\|R\|(10-c)^\ell=o(p)\).
The finitely presented choice in C1222 with \(f=\mathbf1_{(0,1)}\) gives a fixed bounded invertible negative factor since \(-\mathcal P/(DL)\to1\).
Setting every commuting variable to one gives unimodular augmentation.
Its inverse as a constant matrix costs zero logarithm in the summed trace.
Thus \(O(\ell)\) copies suffice even at the upper bound \(15\log p\), and padding by at most seven identities costs nothing.
The shear has zero logarithm by C513 and changes \(B_0\) in norm by \(O(\ell)=o(2^\ell)\) since its changed column factor \(B_0e_s\) has fixed norm.
The shear and its adjoint fix the specified kernel pointwise, giving exactly (2).

In the expansion of \(E^*B_0^*B_0E\), a term involving a negative free letter cannot reduce to \(g_i\), already by total free exponent.
The two old group labels flanking a lone positive letter must be trivial.
Since \(\xi_s>0\) and the coefficient rows span all rows off \(s\), products of adjoints with the coefficients give the matrix units off \(s\).
Projecting the coefficients onto the remaining row gives all units from that row, and adjoints and products give the rest.
Finite products and the finite free product preserve torsion-freeness and finite presentation here.
C561 applies to this finitely marked group, preserving these properties and giving the asserted representation restriction.
Embeddings preserve the coefficient computation and all regular spectral data by right cosets.

### Arbitrary embeddings

Commutation with \(H_1\) suffices for both the square of \(T_1\) and \(U^*A_1U=D(H_1)\), including \(z=e\).
The trace and determinant of \(D(t)^*D(t)\) are \(t^2-2t+4\) and \(t^2\).
Its larger eigenvalue has its unique maximum on \([0,a]\) at \(a>4\), by the trace bound on \([0,2]\) and the increasing formula thereafter.
Equality in the two operator bounds requires first the simple maximizing direction with \(H_1h=ah\), then both other eigenvector equations because the off-diagonal entry of \(D(a)D(a)^*\) is nonzero.
This proves (3) in both directions without joint spectral calculus for the embeddings.

The two stacked integral matrices have the same respective kernels as \(L\) and \([L,w]\).
The increase in closed range dimension is \(r(Qw)\) by orthogonal projection off the first closed range.
Above the block diagonal the products omit at least one factor, and on it they are the full product.
Successive projections of the triangular kernel onto the first remaining input bound its dimension by \(4(1-\delta)\), using polar decomposition for the closures of images.
Factorization through three coordinates gives \(4\delta\le3\).
Thus either an integral stack already has noninteger nullity or the ranks agree and \(15-2r_7\) is odd.
In the latter case the two distinct roots of \(1-\Lambda\) split the entire eigenspace in (3) by bounded polynomial idempotents.
Dimension adds even without orthogonality since the addition map has a bounded inverse on this sum.
Real coefficients give conjugate kernel projections of equal trace, so each nullity is half the odd dimension.

For torsion-free \(G\), the finite label relations preserve both identities with their real coefficients.
The map from the universal torsion-free quotient to \(G\) witnesses injectivity on each named copy of \(J\).
The rank argument can therefore be repeated there without transferring a nullity through a quotient.
C413 embeds that recursively presented group into a finitely presented torsion-free group, preserving the resulting complex nullity.

### Coincident eigenspaces

For the kernel in one factor, \(2\alpha-\beta=x-1\).
Every infinite \(x\)-orbit with zero difference contributes zero by square summability, and on each of the finitely many remaining orbits both constant tails vanish.
Hence the kernel on finitely supported columns is exactly \(d\mathcal A\), freely generated since \(\beta\) is injective.
The real tensor splittings in the proof separate each summand by its set of kernel positions.
If there are several such positions, the relations among the copies of that summand are generated by pair differences.
Each difference has augmentation zero in every generator coefficient because both entries of \(d\) have augmentation zero.
Right exactness after tensoring the presentation with the trivial left module gives dimension twelve.

Positivity identifies the compressed kernel with the zero-last-coordinate part.
The same splitting with \(\beta\mathcal A\) gives the pair relations for the last coordinates because the two corresponding factors commute and each multiplication by \(\beta\) is injective.
Expanding the double \(d\) overlap in either order expresses each such pair difference using only generators with a first basis vector in a remaining position.
The resulting nine generators inherit the zero augmentation of all relations by extension by zero.
Induction along the subgroup preserves these coinvariants by associativity, and (3) identifies the finitely supported real columns by an invertible module map onto its image.
Only when the spaces coincide is this calculation used for all of \(K\).
The induced square on the resulting \(21\)-dimensional real space has negative determinant, impossible for a square.
This includes \(H_0=H_1\) by commutation with \(zI\).

### Source and contract limits

C2074 and C2530 identify the endpoint and its ordinary augmentation, with no assumption that a rational augmented solution lifts.
The other project inputs match their uses except for the last support issue described above.
No theorem from the reported search is needed, and the search itself was outside the review.
The distinct-embedding existence question and the full A0006 v2 contract remain outside the conclusions verified here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2532 statement](../../claims/Yin_C_A2532_v1.md#statement) | All quantifiers and conclusions, including the unresolved conjunction of injectivity and finite presentation. |
| [Finding](#finding) | [C2532 argument](../../claims/Yin_C_A2532_v1.md#argument) | Whole proof and direct uses with the limitation above. |
| [Finding](#finding) | [C2013 group](../../claims/Yin_C_A2013_v1.md#a-perfect-direct-product-on-two-generators) | Group, generators and spectral gap. |
| [Finding](#finding) | [C2013 rows](../../claims/Yin_C_A2013_v1.md#integral-rows-with-a-gap-on-the-complement-of-the-kernel) | Kernel and pivot of the matrix before congruence. |
| [Finding](#finding) | [C1222 statement](../../claims/Yin_C_A1222_v1.md#statement) | Fixed negative invertible factor and unimodular augmentation from (2)–(4). |
| [Finding](#finding) | [C513 logarithms](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Multiplicativity and unit shear on bounded invertibles. |
| [Finding](#finding) | [C561 statement](../../claims/Yin_C_A0561_v1.md#statement) | Embedding, torsion, finite presentation and linear representations. |
| [Finding](#finding) | [C413 quotient and embedding](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Recursive torsion-free quotient and universal finitely presented group. |
| [Finding](#finding) | [C1108 statement](../../claims/Yin_C_A1108_v1.md#statement) | Distinct hypotheses and conclusions about divergent witnesses. |
| [Finding](#finding) | [C1108 consequences](../../claims/Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) | Last implication and remaining need to justify injectivity. |
| [Finding](#finding) | [C2074 endpoint](../../claims/Yin_C_A2074_v1.md#local-realizations-and-failures) | Background for the last square only. |
| [Finding](#finding) | [C2530 augmentation](../../claims/Yin_C_A2530_v1.md#the-exact-augmentation-of-the-last-link) | Background for the size and augmentation only. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero convention, group classes and scope comparison only. |
