---
author: Yin
---

# Independent review of the center of the relative commutant of an abelian subgroup

## Finding

At 2026-12-16T00:32 UTC I independently reviewed for Yin the [initial C713 v1](../../claims/Yin_C_A0713_v1.md#decision-initial) of 2026-12-16T00:16 UTC, Git blob `4642ee9f04b7e370300c9a29596cefa4d7876ad4`.
I worked in a separate agent context and took no part in development or repair.
I received the fixed input and scope without the proposers' discussion, working drafts, defenses or prior verdicts.
I formed and reported my first findings from the Claim, the three relevant contracts, the necessary mathematical inputs and the corner formula before reading earlier review findings.
I then compared the unchanged uses with those findings and checked the additional source passages below.

**The complete argument establishes (3), (4), the field conclusion, the product assertions, (9) and the conditional comparison (5).**
The model and the comparison require no determinant bound.
The trace proof uses the omitted-zero bound on the single group with the canonical trace summed on matrix diagonals.
I found no unresolved mathematical dependency.

### The two torsion assumptions and the center at one level

An element has finite orbit under conjugation by \(A\) exactly when its stabilizer in \(A\) has finite index.
The intersection of any finite list of such stabilizers contains a level from the cofinal collection.
This gives the subgroup \(H\) and allows every finite list of acting elements in \(H\) to be used at one level.

For [C412 with R354](Yin_R_A0354_v1.md#fourier-coefficients-and-the-finite-index-conclusion) only the calculation inside the finite conjugacy subgroup is needed.
In a finitely generated subgroup \(V\le\Delta(H_D)\), intersecting the centralizers of its generators gives \(k=[V:Z(V)]<\infty\).
The determinant character on the coset module over \(\mathbb C Z(V)\) sends \(z\) in the center to \(z^k\).
Hence every commutator product has trivial \(k^2\)-th power, since its \(k\)-th power is central.
The derived subgroup is finite as well, since its intersection with the finitely generated abelian center lies in the finite subgroup killed by \(k\).
When the generators are torsion the determinant image is finite, making the center and then \(V\) finite.
Thus the conjugates of a torsion element of \(\Delta(H_D)\) generate a finite normal subgroup of \(H_D\), normalized in particular by \(C_G(A)\).
For a torsion element of \(A Z(H_D)\), its cyclic subgroup is centralized by \(C_G(A)\).
These two tests justify the sufficient hypothesis before part 1 without a bound on orders of finite subgroups.

Under (2) the derived groups just considered vanish, so \(C_D\) is abelian.
If a positive power of an element of \(C_D\) is central in \(H_D\), uniqueness of that root within \(C_D\) and normality give centrality of the element.
This applies first to \(A_D\) since \(D\) is central and then to any \(c\) with \(qc\in A_D\) for \(q>0\).
Consequently \(q(c+a)=0\) in \(B_D\) makes \(ca\) a torsion element of \(A Z(H_D)\), where the second condition forces \(ca=1\).
The pair \((c,a)\) then lies in the defining relation subgroup.
The same relation accounts for all coincidences of labels and is fixed by the action.

For an orbit of \(c+a\), the label sum is \(K_c a\) with \(K_c\) the conjugacy sum of \(c\) under \(H_D\).
Centrality gives \((K_c a)(K_{c'}a')=K_c K_{c'}aa'\) and \((K_c a)^*=K_{c^{-1}}a^{-1}\).
These are the products with multiplicities and adjoints from \(B_D\).
The identity label is unique, so the trace and the individual coefficients are preserved.
The inversion example in the scope section has \(b^mab^{-m}=b^{2m}a\) even though \(a^2\) is central, confirming the need to distinguish the label action from conjugation.

Dividing the finitely many representatives by central roots changes no commutation relation with an element of \(M_{H_D}\).
The resulting joint eigenprojections are in \(M_A\vee Z(M_{H_D})\), and commuting with the representatives is equivalent to being block diagonal on those projections.
For a central projection \(q\) in \(eMe\), \((e-q)Mq=0\) makes the join of all unitary translates of \(q\) orthogonal to \(e-q\).
Its compression is \(q\), giving the corner formula and hence (7).
The reverse inclusion uses \(M_A\subset J_D\) and the defining commutation with \(M_A\).

In the trace Hilbert space, a central vector is constant on conjugacy classes and vanishes on infinite classes by square summability.
Thus the finite conjugacy sums span a dense subspace for the ordinary center.
Their products with elements of \(A\) have closed span containing the trace vector and reducing the generators in (7).
This identifies \(L^2(Z_D)\) exactly with the vectors supported on the labels and constant on the indicated orbits.
Trace-preserving expectation recovers the bounded elements.
For \(z\in Z\), bimodularity of \(\mathbb E_{H_D}\) over both \(M_A\) and \(J_D\subset J\) puts \(\mathbb E_{H_D}z\) in \(Z_D\).

### Compatibility and stabilization

For \(E\le D\) the overlap is \((C_E\cap H_D)A\).
Every element of \(C_E\cap H_D\) has finite orbit on restricting to \(H_D\), so lies in \(C_D\).
Decomposing both labels on the finer level gives representatives on the coarser one with identical expressions \(cc'aa'\), \(c^{-1}a^{-1}\) and \((hch^{-1})a\) for the sum, inverse and action of \(h\in H_D\).
These expressions stay in the overlap.
Centrality of \(A_D\) makes any other decomposition on the coarser level give the same answer.
This proves the injective identification on the overlap without requiring \(C_D\subset C_E\).

For a finite list in \(B_*\), choose a common level after which every label persists.
The preceding identities show that every resulting finite sum or translate persists with the same label, using a level also containing the acting elements.
Common refinement gives independence of all choices, the group and action laws and torsion-freeness.
Sums and inverses of elements with finite orbits again have finite orbits.
On the subgroup generated by finitely many finite orbits, the action is determined by the permutation of their finite union.
Representatives for these permutations and all generating labels fit at one persistent level.
Repeated addition there agrees with every refinement, so the whole generated subgroup embeds there with the full action image.

If \(z\in Z\) has a nonzero coefficient at \(g\), then \(g\) has finite \(A\)-conjugacy orbit.
After \(g\) enters \(H_D\), the expectation retains that coefficient at every refinement.
The description of \(Z_D\) forces persistence and the same coefficient on the increasing level orbits.
Every element of \(H\) acts at some refinement, so the union is the full orbit.
It is finite by square summability and is attained by choosing a common refinement containing one acting element for each point of the orbit.
Conversely an orbit sum on \(B\) lies in every sufficiently fine \(Z_D\), hence in \(J\).
Each member of \(\mathbb CG\cap J\) lies in some common \(J_D\) with this sum by its finite support and finite \(A\)-orbits.
Such members generate \(J\) since finite \(A\)-orbit sums span a dense subspace of \(L^2(J)\).
The orbit sum therefore lies in \(Z\).

This proves the finite invariant polynomial bijection, also over the integers and the indicated subfields.
Products and adjoints may be checked simultaneously at a single level.
The unitary of the two trace Hilbert spaces intertwines left multiplication on these dense algebras and carries the trace vector to the trace vector.
Conjugation by it gives the normal isomorphism of their von Neumann closures, fixing \(M_A\) since each \(A\)-label is unchanged.
Every finite set of words in the labels of \(B\) involves finitely many letters in a common \(C_D A\).
Here \(C_D\) is abelian and normal of index \([A:A_D]\le[A:D]\), proving local virtual abelianness of \(L\).
All these arguments use only finite lists and directed refinements.
For a finite-rank free abelian factor \(T\), intersecting a finite-index subgroup of \(A\times T\) with the two factors gives the asserted cofinal product levels.
Both groups in (2) acquire a direct factor \(T\), as do the label groups and \(L\), with trivial action on the new coordinate.

### The orbit product and the logarithmic estimate

Fix a nonidentity orbit of size \(l\).
Each \(v_b\) in that orbit has Haar law since every nonzero power has trace zero in \(M_B\).
The finite product (10) is invariant, and each factor vanishes only on a null set at every embedding.
Thus the product is injective after transport to \(Z\), by trace preservation and faithfulness.
The coefficient of each label is a sum of products in the chosen order, and embedding the coefficients commutes with the relabeling.
No independence of the characters or multiplicativity on individual labels is required.

I checked [C711 with R662](Yin_R_A0662_v1.md#weighted-polynomials-and-the-determinant-estimate) at \(j=1\), with the prescribed pair \(a,\bar a\) and zero at all remaining embeddings.
One may take the power order of a primitive integral element as in [C710 with R661](Yin_R_A0661_v1.md#the-restricted-determinant).
For the closed coordinate image of the given kernel use C710 (3) with one copy and \(T=F_t I_n\).
The integral multiplication matrices act on the rationalized coordinates of that fixed system, and the evaluation change of basis is independent of \(t\).
The logarithms at conjugate embeddings agree by conjugation in the group basis, including the corresponding coordinate images.
Thus the lower bound over one embedding per pair gives twice this bound over all embeddings.
Only the determinant hypothesis on \(G\) enters this use of C710.

For \(P=P_W\), approximation of \(e_v\) by algebraic linear combinations of orbit sums in trace \(2\)-norm gives
\[
  \operatorname{rk}((1-P)e_vP)\le\eta(W).
\]
Indeed a spectral cut above \(c>0\) of the absolute value with larger trace would meet every approximating kernel in at least the excess dimension, contradicting convergence.
The trace of \(Pe_vP\) is at most the dimension of the closed image of \(e_vP\).
On projecting that image to \(W^\perp\) its kernel is precisely \(W\cap e_v\ell^2(G)^n\), giving the required intersection bound.

On the initial space \(W\), the singular logarithm divided by \(t\) and shifted by \(-\delta_t\) has mass \(d(W)\) and upper endpoint at most \(l\).
The spectral space strictly above \(v\) has zero intersection with the indicated low-norm subspace by the bound on \(|F_t|\).
Consequently the cumulative mass through \(v\) is at least \(\operatorname{tr}(Pe_v)-\eta(W)\).
For \(y\le l\),
\[
  l-\int_{-l}^{l}1_{\{y\le v\}}\,dv=\max(-l,y).
\]
This truncation can only increase the logarithmic integral and leaves \(b_0\) unchanged.
The resulting error is \(2l\eta(W)\) with the sign stated in the proof.
All other embeddings beyond the chosen pair contribute at most \(nt\delta_t\) each.
After division by \(2t\) the fixed lower bound and all vanishing errors give \(0\le\operatorname{Re}(a\operatorname{tr}(z_OP))+2l\eta(W)\).
For \(w=\operatorname{tr}(z_OP)\ne0\) choose \(a=-\bar w/|w|\) to prove (9), which also holds for \(w=0\).

### Specialization and the field

In [C711 (11)–(12) with R662](Yin_R_A0662_v1.md#simultaneous-specialization-and-the-two-limits), the simultaneous estimate covers every indicated block matrix since the last row \((s,bs)\) has fixed algebraic group-ring coefficients.
The scalar variables in \(T\) appear without conjugation.
For the approximants \(T_j\) with coordinate images \(W_j\), nullity of each block matrix can only increase.
Since that nullity is subtracted in (12),
\[
 \eta(W_j)\le\eta(W)+2\big(\nu(T_j)-\nu(T)\big)+d(W)-d(W_j).
\]
The two nullities for \(T_j\) and the system augmented by \(s\) converge separately, making the error independent of \(b\) and tending to zero.
For trace \(2\)-norm convergence of the kernel projections one first takes \(j\to\infty\) at fixed exponent in the power approximation, using the nullity limit, and then lets the exponent grow.
Their compressions are contractions, so fixed powers still converge in that norm, and convergence of \(d(W_j)\) then gives convergence of the image projections.
Hence (9) passes to all projections over the actual regular closure without uniform height bounds across number fields.

By [C417 with R359](Yin_R_A0359_v1.md#rank-limits-and-extrema), taking left supports provides projection approximants in rank.
At rank distance \(r\), changing the two outer projections costs at most \(2r\) in the supremum, regardless of \(\|b\|\).
The trace pairing changes by at most \(lr\) since \(\|z_O\|\le l\) and a difference of projections has norm at most one.
This gives (9) on the rank closure.
Commutation with diagonal \(A\) puts all entries in \(J\), hence makes \(\eta=0\).
The identity orbit supplies the constant term, and trace \(2\)-norm density handles every \(z\in Z\), even if there are no other orbits.
A scalar projection in the intersection with \(U_Z\) therefore has trace equal to its square.
Faithfulness and the common support and relative inverse operations give a commutative field.
For the product, [C559 with R504](Yin_R_A0504_v1.md#effective-trace-and-rank-conditions) applies since reductions of \(T\) modulo growing integers give permutation models with the exact identity tests on each fixed finite list eventually.

### Maximization and scope

The largest maximizing projection exists even at ties by C417.
For \(b\in\mathbb CG\cap J\) and \(c>\|b\|\), both \(c+b\) and its inverse are bounded and over the actual regular closure.
Taking left supports of images makes their diagonal actions mutually inverse order maps on the trial lattice.
These maps preserve the input range and transport each intersection onto the new intersection since they commute with \(p\).
Polar decomposition preserves the two dimensions, so the largest maximizer is fixed.
Subtracting the scalar and using \(b^*\) gives reduction, hence commutation of every entry with \(J\) by generation.
Since \(M_A\subset J\), the entries also lie in \(J\), as claimed.

Under the inclusion in (5), the largest maximizer over \(G\) is itself a trial over \(L\).
The opposite trial inclusion follows by identical copies on right cosets, preserving supports, meets, relative inverses and ranks.
The largest maximizers over \(G\) and \(L\) therefore coincide at every \(0<t<1\).
Inside each finitely generated virtually abelian subgroup, the abelian subgroup of finite index is finitely generated by coset rewriting.
Taking the core of a free abelian subgroup of finite index gives a normal free abelian subgroup of finite rank, possibly zero.
For finitely many left translations, each coset contributes one of finitely many translations of the same box, so the relative boundary tends to zero.
Thus \(L\) acts amenably on itself with trivial stabilizers, and [C417 part 3 with R359](Yin_R_A0359_v1.md#amenable-actions-and-the-quotient-hierarchy) gives equality for \(A\le L\).
This proves (5) with the almost-everywhere convention of C417 for every input.

The field conclusion leaves the containment in (5) unproved.
I read the qualification following (5) as a limit of the argument, with no assertion of a counterexample to that containment.
General product permanence and the modular characterization in A0008 remain outside this result, as does the rank lattice for every bounded-torsion group in A0005.
It does not decide deletion of the local test in A0003 for every finitely generated torsion-free group.
This review makes no Task completion assessment.

### Sources and limits of reuse

I checked the following passages in the Anantharaman and Popa author draft.
[Section 1.3, p. 5, footnote 3](../../literature/pdf/AP18.pdf#page=11) specifies discrete groups, and [Example 1.3.8 and the proof of Proposition 1.3.9, p. 9](../../literature/pdf/AP18.pdf#page=15) give the Fourier model for abelian groups and the class-function calculation.
[Proposition 4.2.1, p. 61](../../literature/pdf/AP18.pdf#page=67) identifies the center of a corner of any von Neumann algebra, as also verified directly in C713.
I accept [Definition 9.1.1, Theorem 9.1.2 and Remark 9.1.3, pp. 139–140](../../literature/pdf/AP18.pdf#page=145) for bimodularity and the orthogonal projection description of the trace-preserving expectation.
The relevant subalgebras are unital in tracial von Neumann algebras and require no separability.

For attribution I checked Schur's theorem in [Donadze and García-Martínez, arXiv v2, §1, p. 1](../../literature/pdf/DG21--arxiv-v2.pdf#page=1) with central subgroup \(Z(V)\).
The local determinant argument above suffices here.
I reused [R597's source checks](Yin_R_A0597_v1.md#sources-and-limits) of Hungerford II.2.1 and Bekka, de la Harpe and Valette G.2.1–2.2 and G.5.1 for the finitely generated abelian decomposition and the discrete Følner condition.
[C646](../../claims/Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier) and [C418](../../claims/Yin_C_A0418_v1.md#central-traces-on-the-finite-conjugacy-subgroup) supply comparisons on finite conjugacy subgroups only.

I reproduced the C711 candidate hash in R662 by restoring the initial selector and the former C399 link in the separate tree argument and omitting the later decision.
For C710 I used the exact height passage checked in R661 and [R662's comparison of the earlier text](Yin_R_A0662_v1.md#source-coverage).
The C559 product paragraph agrees with the R504 blob at commit b981a48b.
For C412 and C417 I checked the actual arguments against the dated version and section bindings in R354 and R359.
I found no remaining source identification gap at these uses.
I did not re-audit the complete external proofs or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0713_v1.md#decision-initial) | Fixed input, selected arguments and dependencies at the stated blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0713_v1.md#statement) | All assumptions, sufficient conditions for (2), group and coefficient quantifiers, (3)–(5), field and product assertions. |
| [Finding](#finding) | [Centralizers](../../claims/Yin_C_A0713_v1.md#centralizers-at-finite-index) | Full proof of the level construction, torsion arguments, (6), (7) and expectations. |
| [Finding](#finding) | [Frequencies](../../claims/Yin_C_A0713_v1.md#a-group-of-frequencies-for-all-the-levels) | Entire overlap, action, stabilization, local virtual abelianness, normal isomorphism and product proof. |
| [Finding](#finding) | [Trace](../../claims/Yin_C_A0713_v1.md#trace-on-the-invariant-polynomials) | Entire proof of (9), (10), (4), field and product, including uniformity, specialization and rank limits. |
| [Finding](#finding) | [Maximum](../../claims/Yin_C_A0713_v1.md#the-optimizing-projection) | Largest maximizer, reduction, comparison under (5) and amenability. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_A0713_v1.md#scope) | Inversion example, mathematical comparisons and source roles. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Finite conjugacy subgroup, commutators and torsion generators without a denominator bound. |
| [Finding](#finding) | [C710](../../claims/Yin_C_A0710_v1.md#a-lower-bound-independent-of-the-coefficient-frequencies) | Equation (3) on one copy with an integral matrix on the whole orbit. |
| [Finding](#finding) | [C711 weights](../../claims/Yin_C_A0711_v1.md#weighted-polynomials-at-the-embeddings) | Equation (3) at all embeddings for exponent one. |
| [Finding](#finding) | [C711 cuts](../../claims/Yin_C_A0711_v1.md#a-subspace-given-over-a-number-field) | Restriction of scalars and spectral comparison in (7)–(10) with the new interval and test algebra. |
| [Finding](#finding) | [C711 specialization](../../claims/Yin_C_A0711_v1.md#passing-to-complex-coefficients-and-to-rank-limits) | Finite systems, simultaneous (11), (12), both support limits and projection approximation. |
| [Finding](#finding) | [C417 operations](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Relative inverses, subgroup embeddings, rank continuity and support projections. |
| [Finding](#finding) | [C417 optimization](../../claims/Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) | Existence of largest maximizers at every interior parameter. |
| [Finding](#finding) | [C417 conclusions](../../claims/Yin_C_A0417_v1.md#conclusions) | Part 3 for the regular action of an amenable group. |
| [Finding](#finding) | [C559](../../claims/Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions) | Product bound with a finite-rank free abelian factor. |
| [Finding](#finding) | [C646](../../claims/Yin_C_A0646_v1.md#removing-the-elementary-amenable-multiplier) | Comparison with the torsion-free finite conjugacy argument only. |
| [Finding](#finding) | [C418](../../claims/Yin_C_A0418_v1.md#central-traces-on-the-finite-conjugacy-subgroup) | Comparison with central supports only. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=67) | Proposition 4.2.1 and the local proof of the corner identity. |
| [Finding](#finding) | [DG21](../../literature/pdf/DG21--arxiv-v2.pdf#page=1) | Schur's theorem in §1 for attribution of derived subgroup finiteness. |
| [Finding](#finding) | [AP18 Fourier model](../../literature/pdf/AP18.pdf#page=15) | Example 1.3.8 and the proof of Proposition 1.3.9 for characters and ordinary conjugacy classes. |
| [Finding](#finding) | [AP18 expectations](../../literature/pdf/AP18.pdf#page=145) | Definition 9.1.1, Theorem 9.1.2 and Remark 9.1.3 for unital tracial inclusions. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#contract) | Determinant conventions and limits of the product assertion. |
| [Finding](#finding) | [A0005 v1](../../tasks/Yin_T_A0005_v1.md#contract) | Trace normalization and distinction from the full rank lattice. |
| [Finding](#finding) | [A0003 v3](../../tasks/Yin_T_A0003_v3.md#contract) | Distinction from the deletion problem for the division closure. |
