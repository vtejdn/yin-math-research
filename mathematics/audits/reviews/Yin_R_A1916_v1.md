---
author: Yin
---

# Independent review of parity interchange at infinity

## Finding

At 2026-12-26T11:50 UTC I independently verified the full statement and argument of [C1949 v1, initial decision of 2026-12-26T11:48 UTC](../../claims/Yin_C_A1949_v1.md#decision-initial) for Yin.
I was the isolated reviewing agent and took no part in developing the proof.
I formed my mathematical judgment from the fixed text, the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the cited mathematical inputs before checking the selected decisions and review coverage of the dependencies.
I received no development discussion, defense or prior verdict on this candidate.
I find both equivalences, both obstructions and the applications correct at their stated scopes.

### The two compactness arguments

Right multiplication of both input coordinates preserves \(xy^{-1}\) and the left displacements.
For a fixed pair of left translations the displacements change by independent conjugations, giving (4) after summing the squared errors on a fiber basis.
The commutator identity for inverses and the product rule use only finitely many relative positions \(u r v^{-1}\), each escaping with \(r\).
A common finite truncation from (2) leaves arbitrarily small error and has bounded entries since \(J\) is bounded.
This proves norm precompactness even for \(p=1\).

For \(B_i=W_i^*JW_i\), the input at \((u,v)\) samples relative position \(u r_i v^{-1}\).
The commutator estimate therefore identifies its limiting column with the left translate of \(k\) by \((u,v)\), as in (5).
For any finitely supported vector \(\eta\), the second estimate of (1) gives \((B_i^*B_i-I)\eta\to0\) by finite summation.
Taking the inner product with \(\eta\) proves isometry of the limit without an assumption about strong convergence of adjoints.

For \(p=1\), the double sum of norms in the correlation identity is bounded, using operator norms, by \((\sum_c\|k(c)\|)^2\).
Thus summing first over \(h\) gives the product of the adjoint augmentation and the augmentation, equal to \(I_K\).
For each fixed pair of translations, any subsequence of the differences in (4) along escaping positions has a further subsequence converging in \(\ell^1\), necessarily to zero by coordinatewise convergence.
Hence augmentation preserves the required slow variation.
For \(p=2\) in an ICC group, every independent conjugate of a limiting column is another limit by (4).
A nonzero entry away from \((e,e)\) would violate the common tail bound on the closure by moving just one nonidentity coordinate.
Compactness then forces the whole off-identity square sum to vanish at infinity.

In both cases every limit of \(A_r\) at infinity is unitary.
The polar formula \(A_r(A_r^*A_r)^{-1/2}\) respects the sign and flip, and its error tends to zero.
There are no nonidentity inversion fixed points, so the finite completion is valid.
In the ICC case this error and the off-identity estimate give the claimed column approximation.
Conversely the diagonal multiplier has isometric columns off \(r=e\) and its commutator on a column gives precisely a difference in (3) at the translated site.

For a finite nonidentity conjugacy class the center of the subgroup it generates has finite index \(k\) by intersection of centralizers.
The determinant in [R354](Yin_R_A0354_v1.md#fourier-coefficients-and-the-finite-index-conclusion) kills commutators and raises central elements to power \(k\).
Every element of the derived subgroup has central \(k\)-th power and hence trivial \(k^2\)-th power.
Torsion-freeness suffices here without any rank denominator hypothesis.
On the resulting free abelian subgroup the symmetric class sum has a nonzero nonconstant Fourier coefficient.
For each scalar level, the exceptional parameters where all coefficients in one variable vanish form a null set by induction using any nonzero coefficient polynomial.
The remaining one-variable zero sets are finite.
Right cosets preserve this atomless distribution, so the product measure gives the diagonal mass zero.
The sign of the central difference is consequently a unitary, odd under interchange, commuting with both translation actions.
Separate right invariance makes its square-summable displacement column independent of the input site.

### Inversion and antipodal labeling

Common square \(z\) makes inversion the fixed left shift by \(z^{-1}\) on the roots.
An escaping subsequence thus gives a unitary conjugating \(f\) to \(-f\), impossible since \(\operatorname{Tr}f=n\).
For the lattice obstruction \(2\dim K_+-\dim K=n>0\), so the compression has a unit singular value.
Its Hilbert–Schmidt norm is at least one, and compression changes sign under the prescribed inversion.
For odd \(n\) the determinant has the same sign rule and modulus one.
Both functions are uniformly continuous on the unitary group.

The lattice inclusion takes escaping sequences to escaping sequences.
The finite set of edge steps therefore gives the strict error bound \(2/\sqrt d\) for large cube boundaries, excluding opposite labels on an edge.
Negation reverses the ordered chains and preserves the subdivision, including the coordinate equators needed for the hemisphere boundaries.
Over \(\mathbb F_2\) collapsed simplices contribute either zero or two equal faces to the image boundary.
Thus \(\partial y_j=N y_{j-1}\).
Since the target has dimension \(d-1\), \(N y_{d-1}=0\).
Each target simplex has a distinct antipode, giving \(\ker N=\operatorname{im} N\) pairwise.
If \(y_{j+1}=\partial z_{j+2}+N z_{j+1}\), then \(N(y_j+\partial z_{j+1})=0\).
Descending gives the claimed impossible even augmentation of one vertex.
The conditional formulation in the Munkres exercise supplies attribution only.

### Examples, centers and matrix sizes

In the Klein bottle group inversion of \(b\) by \(c\) gives distinct roots \(b^i c\) of the nontrivial central \(c^2\).
In the Laurent polynomial example the two generators give every monomial by shifting.
Distinct shifts of a nonzero polynomial are distinct, and for \(k\ne0\) the differences \((1-t^k)m\) are distinct as \(m\) varies.
The power multiplier is nonzero even for \(k=0\), so injectivity of each positive power follows from the integral domain property.
This includes torsion-freeness, and independent monomials supply every required lattice rank.

In both test groups an element with finite conjugacy class is central by the permutation action.
For \(V(Q)\), [R506](Yin_R_A0506_v1.md#the-group-and-the-two-free-lists) checks injectivity on the edge group after killing \(Q\).
Injectivity survives conjugation in \(A\), so \(q\ne e\) in \(Q\) fixes no edge at the vertex \(A\).
The [tree and normal forms](Yin_R_A0304_v5.md#all-finite-graph-interfaces-at-the-new-prime) apply to arbitrary vertex groups.
A central element preserves the unique fixed vertex of \(q\), hence lies in \(A\).
Free product reduction gives \(Q\cap gQg^{-1}=\{e\}\) for \(g\in A\setminus Q\), forcing that element into \(Q\), where commuting with \(a\) forces identity.

For \(P(Q)\) I used the [revised development](Yin_R_A1315_v1.md#local-injections-and-the-metric-complex) with \(L=V(Q)\).
Each incident subgroup is proper by the nontriviality and trivial intersection of the two factors in (6).
Neither transitive coset set has a fixed vertex, and the type-preserving regular action on link edges excludes a fixed interior direction.
Finite shapes permit conical neighborhoods even at infinite valence.
A second fixed point would give a fixed initial direction by uniqueness of the segment.
Centrality therefore fixes every original vertex.
At edge midpoints the two edge directions are distance \(\pi\) in the link of joined semicircles, so the original edges are geodesics.
Their midpoints are fixed, and each straight median is locally geodesic in the chamber interior.
Uniqueness and local-to-global give fixed chamber centers, whose stabilizers are trivial.
I used the recorded BH99 theorems at their stated hypotheses without reauditing the book.

The fixed finitely presented example contains the Klein bottle group by universality for finitely presented torsion-free groups.
For an arbitrary putative least-size failure, the varying input \(Q_0\times H\) suffices.
Right cosets preserve the unnormalized kernel trace in A0001 and each embedding preserves torsion-freeness.
A failing matrix has a nonzero entry, so translation can supply the nonzero identity coefficient.
Each desired coefficient after multiplication has a nonzero linear term in its own parameter.
A finite union of proper affine hyperplanes cannot fill the open unit ball in the sum norm.
There the multiplier is invertible, preserving the embedded kernel and both sizes.
This proves neither minimality of the occurrence count nor transport after compression, and A0001 remains unresolved by this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial decision](../../claims/Yin_C_A1949_v1.md#decision-initial) | Fixed candidate and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1949_v1.md#statement) | Both tail equivalences, ICC approximation, both obstructions, examples and test groups at every stated size. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1949_v1.md#argument) | Whole proof from the column limit through the finite support perturbation. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#decision-reviewed-comparison-of-block-ranks) | Finite-index center determinant on the subgroup generated by one finite class. |
| [Finding](#finding) | [C561](../../claims/Yin_C_A0561_v1.md#decision-reviewed-linear-representations) | Embedding, torsion control, finite images, amalgam and projected free list. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#decision-reviewed-general-prime-finite-graphs) | Bass–Serre coset tree and stabilizers, free product normal form. |
| [Finding](#finding) | [C1359 v2](../../claims/Yin_C_A1359_v2.md#decision-reviewed-local-development) | Embeddings, finite actions, torsion, vertex links, CAT(0) development, chamber stabilizers and universal finitely presented example. |
| [Finding](#finding) | [BH99](../literature/BH99/readme.md#yin) | Small conical neighborhoods and uniqueness and local-to-global for geodesics at curvature bound zero. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#antipodal-maps) | Attribution of the antipodal obstruction in Exercise 4 only. |
| [Finding](#finding) | [A0001](../../tasks/Yin_T_A0001_v1.md#contract) | Matrix and trace conventions and scope of the conditional transfer only. |
