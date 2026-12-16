---
author: Yin
---

# Independent review of the cyclic central quotients in C756 v1

## Finding

At 2026-12-16T06:28 UTC I independently reviewed for Yin the [complete C756 v1 proposal](../../claims/Yin_C_A0756_v1.md#decision-initial) at Git blob `30ffa3d2764bc4293a09c0979cd9123bdcf8de45`.
I worked in a separate agent context and took no part in development or repair.
I formed my first findings from the fixed proposal, the relevant Task contracts, rules, necessary upstream proofs and source passages before consulting prior reviews of the inputs.
I received no proposer discussion, working drafts, author defenses or previous assessment of this proof.

The argument establishes all four parts, including the general scalar assertion for a central subgroup with diffuse quotient.
For each fixed choice of the prime and geometry the same \(H\) works for every stated specialization and quotient.
The equivalence (2) concerns fields of characteristic \(p\).
In a different positive characteristic \(r\) only the sufficient condition for powers of \(r\) is asserted.

### The two presentations and the order of the central generator

In [C755](../../claims/Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) the line increments project to \(c(1,t,t^2)\), and \(2d(s-1)<q-1\) and \(n/m\ge q/(8d)^d\ge32\) hold with \(d=200\).
At fixed \(p\) the last lower bound tends to infinity with \(a\).
The marked grid is nonempty and the first coordinate distinguishes points on each line.
The change from the punctured complex to the full one affects only the faces.
The full tip links have girth greater than \(100\) and the equal-color matchings still have disjoint endpoints for distinct rows.
Thus the metric and displacement estimates of [C755](../../claims/Yin_C_A0755_v1.md#the-metric-argument-for-the-new-links) apply to \(Q\), including the lower bound three needed for diffuseness.
The [C754 construction](../../claims/Yin_C_A0754_v1.md#lines-with-a-three-coordinate-projection) allows the empty omission list.
The based section and the section into the semidirect product embed \(Q\) into an extension of the polynomial label group by a free group.
The restricted labeling has free kernel as a subgroup of that free group.
Its image lies in \(\mathrm{GL}_4(k[T])\), where reduction of the untruncated labels modulo powers of \(T\) separates this image by finite \(p\)-groups because the labels are congruent to the identity modulo \(T\).

For the punctured version, the elimination in [C754](../../claims/Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group) orders all words before imposing the retained relations.
Each omitted position at every label contributes a separate basis generator.
Consequently their classes in \(K_{\rm ab}\) form a nonempty subset of an abelian basis, permuted by \(B\).
Quotienting their span by the kernel of the coefficient sum replaces it by a copy of \(\mathbb Z\) with trivial \(B\)-action and leaves the other basis classes free.
The quotient is a \(B\)-module even when a chosen complement is not invariant.
In \(M\rtimes B\) the common class commutes both with \(M\) and with \(B\).
Multiplying the three based words cancels the two interior tree paths and conjugates the unbased word by the remaining path to the apex.
The label of the unbased word is one, with first component the omitted basis word at index one, so conjugation preserves the common class after passage to \(M\).
The retained words are trivial and the image of \(z\) can be taken to be the negative of that class.
This proves infinite order without assuming injectivity of the map from the new presentation.

Since imposing \(z=1\) recovers the full presentation and \(z\) is central, the kernel is exactly \(\langle z\rangle\).
It becomes \(C_l\) of order \(l\) upon imposing \(z^l=1\).
All torsion maps trivially to the torsion-free \(Q\), so the kernel accounts for every finite subgroup and itself realizes the least common multiple \(l\).
Both presentations are finite.
With the projected generating set on \(Q\), lifting a shortest word bounds the difference of the two word distances by the maximum length in that finite kernel.
The map on vertices is onto, and the geometric Cayley graphs lie within distance one of their vertices.
I checked [Löh, Corollary 7.2.13(3), p. 215](../../literature/pdf/Loh17--author.pdf#page=227) and [Definition 7.3.1 and Proposition 7.3.2, p. 220](../../literature/pdf/Loh17--author.pdf#page=232) in the author's draft.
They give hyperbolicity of \(H_l\), including \(l=1\).
I also checked [Neumann and Reeves, arXiv v1, Theorem 3.1, pp. 6–7](../../literature/pdf/NR97--arxiv-v1.pdf#page=6).
The word-hyperbolic base \(Q\) acts trivially on the finitely generated abelian kernel \(\mathbb Z\).
Changing \(s(x)\) to \(z^{b(x)}s(x)\) adds \(b(x)+b(y)-b(xy)\) to the cocycle, so a bounded representative in integral cohomology gives a section as claimed.
I accept these external results at their statements and checked applicability without re-auditing their general proofs.

On the label image, finite quotients distinguish the finite support of a reverse matrix defect and act by regular matrices over \(R\).
The free kernel has separated augmentation powers by [C744 v2](../../claims/Yin_C_A0744_v2.md#separated-powers).
For \(H\to Q\) separation follows by expanding the infinite cyclic generator at one, with coefficients in the possibly noncommutative \(R\) and a central variable.
In either step decomposition over cosets separates the extended powers, and an idempotent defect vanishing in the quotient belongs to all those powers.
This proves stability for each group with every stably finite unital \(R\), so the preceding factors' group ring may serve as coefficients at each step of any finite mixed product.
The [fiber argument](../../claims/Yin_C_A0740_v1.md#the-extension-and-its-action) gives diffuseness of \(H\) from that of \(\mathbb Z\) and \(Q\), and also gives diffuseness of \(Q^j\).

### The common factor and the scalar tests

The line sums in [C754](../../claims/Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines) vanish by the stated degree bound.
Only the omitted mark with the same two grid indices and \(v=u+b_0\) survives after subtraction.
Writing \(L,X,R'\) for the corresponding based letters, one has
\[
 L^{-1}R'X^{-1}=L^{-1}(L X (R')^{-1})^{-1}L=z .
\]
The column permutation and right multiplication by \(-X^{-1}\) therefore give precisely \((1-z)I_n\) through \(m\) columns in \(kH\).
No distinction between the resulting diagonal entries is required.

For \(A\) central in \(J\) with \(J/A\) diffuse and \(R\) commutative, the section basis over \(S=R[A]\) survives extension of scalars along any unital map \(S\to F\) to a field.
Every multiplier from \(A\) stays a unit.
Two decompositions \(x=u_1v_1=u_2v_2\) with \(u_1\ne u_2\) put both translates by \(u_1u_2^{-1}\) and its inverse in the product of the supports.
Hence the coefficient of an extremal product point is a single nonzero term.
There are at least two such points in a nonsingleton product, and a singleton product forces both supports to be singletons by cancellation.
This proves the domain and unit statements even with the twist.
Evaluation of \(F[z,z^{-1}]\) at any \(\lambda\ne0\) has kernel \((z-\lambda)\), giving exactly the indicated nonzero quotient.

For a general commutative \(R\), every off-identity coefficient of an idempotent vanishes in all the fraction fields of prime quotients of \(S\).
If such a coefficient \(f\) were nonnilpotent, choose an ideal maximal among those disjoint from its powers.
Enlarging the ideal by either of two outside elements yields a power of \(f\) in each enlargement.
Multiplying the two powers shows the product of those elements cannot lie in the ideal, proving primality and giving a contradiction.
Finite support makes the ideal \(I\) of these coefficients nilpotent.
For \(e'=3e^2-2e^3\) one has \(e'-e=-(2e-1)(e^2-e)\) and
\[
 (e')^2-e'=(4e^2-4e-3)(e^2-e)^2 .
\]
Iteration thus lifts the identity coefficient modulo \(I\) to an idempotent \(e_0\) in \(S\) in all characteristics.
For attribution I checked the Stacks Project, *Commutative Algebra*, version ed88ff78, [Lemma 17.2(7),(12), pp. 34–35](../../literature/pdf/The26b--algebra-20261002.pdf#page=34) and [Lemma 32.6, second proof, p. 66](../../literature/pdf/The26b--algebra-20261002.pdf#page=66).
These identify the two commutative algebra facts proved locally.
Since \(e_0\) is central, the two complementary products with the original idempotent are idempotents in \(I R[J]\), hence zero.
This forces equality and also covers the zero ring trivially.
If \(xy=1\), centrality of \(yx\) gives \(y(yx)=(yx)y=y\), so multiplication on the left by \(x\) gives \(yx=1\).
Taking \(A=C_l^j\) in \(H_l^j\) proves the assertions over every commutative coefficient ring.

### The matrix criterion

The regular coefficient representation over \(\mathbb F_p\) multiplies both dimensions by \(a\) and leaves \(z\) as a scalar matrix of group elements.
Extension to any field of characteristic \(p\) requires no embedding of \(k\) in it.
At \(\lambda\in F^\times\setminus\{1\}\) the factor \(1-\lambda\) can be divided out, giving a split surjection from a free right module of rank \(am\) onto one of rank \(an>am\).
For \(UV=I_{an}\) of inner width \(am\), taking the first \(am\) rows of \(U\) and columns of \(V\) gives a right inverse pair of size \(am\).
The next column of \(V\) is nonzero because its image under \(U\) is the next standard vector, yet the selected rows annihilate it.
This excludes a reverse identity.

For a prime divisor \(d\ne p\) of \(l\), the element \(u=z^{l/d}\) has order \(d\).
The complementary average \(e=1-N/d\) is a nonzero central idempotent, including when \(p\mid l\).
Writing \(e=P(z)(1-z)\) by evaluation at one, the restricted factors \(eP(z)U'\) and \(eV'\) have product \(eI_{an}\), where \(U',V'\) denote the factors after restriction and projection to \(H_l\).
The right inverse pair in this corner gives one in the whole algebra by adjoining the complementary identity to both matrices.
The reverse defect survives since cross terms vanish, and the first-coordinate group inclusion preserves it in every power.
Conversely when \(l=r^b\) in characteristic \(r\), the central kernel generators \(1-z_i\) have vanishing \(l\)-th powers.
The kernel ideal has zero power \(j(l-1)+1\), so idempotent matrix defects vanish by the quotient result on \(Q^j\).
This includes \(l=1\) and proves the precise equivalence for \(r=p\).

### The regular rank and the logarithms

For a prime divisor \(d\ne p\) of \(l\), \(Y=1-cN\) reduces to \(e\) over the prime field, so integral lifts of the corner factors give \(S\equiv I_{an}\pmod p\).
The product through width \(am\) has regular rank at most \(am\).
The complementary term \(cNI_{an}\) has rank \(an/d\) since \(N/d\) is the cyclic averaging projection of trace \(1/d\).
Subadditivity gives a bound \(am+an/d\le a(m+n/2)<an\).
Thus the nonzero kernel projection rules out an affiliated inverse despite the modular identity.

In (4) the lower right block is integral by construction.
Eliminating the blocks off the diagonal with bounded unitriangular factors leaves \(pI_{am}\) and \(-YI_{an}/p\).
For \(H\) use the identical calculation with \(Y=1-z\).
The infinite cyclic shift has Haar spectral measure, so this latter \(Y\) is injective with dense range and has integrable logarithm of mean zero as in [C753](../../claims/Yin_C_A0753_v1.md#the-integral-logarithm).
For the finite quotients all cyclic values below are nonzero and hence give bounded inverses.
The product and triangular rules of [Lück, Theorem 14.18](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) apply throughout, since each factor is injective with dense range.
With left convolution and summed diagonal trace the shears contribute zero, giving
\[
 a(m-n)\log p+an\,\tau(\log |Y|).
\]
This proves (3) and counts each character of a cyclic subgroup of order \(d\) with weight \(1/d\).

For \(Y=1-cN\) the exceptional value is \(1-cd\ne0\), giving the correction \(an\log(cd-1)/d\).
For \(d=2\) one has \(2^8<3^6\le p^6\).
For \(d\ge3\) the inequality \(d^8<2^{7d-8}\) starts at \(6561<8192\) and propagates since \((4/3)^8<2^7\).
Consequently \(cd-1<pd<p^{7d/8}\), and the total is strictly below \(a(m-n/8)\log p<0\).
For \(l=p^b\), \(b\ge1\), the new \(Y=1-u+N\) is divisible by \(1-z\) modulo \(p\) and has cyclic values \(p\) and \(1-\omega\) for the nontrivial \(p\)-th roots.
The latter have product \(p\), so the correction is \(2an\log p/p\).
For \(p\ge3\), \(m/n+2/p\le1/32+2/3<1\), proving strict negativity.
This calculation yields no deficient modular pivot in the last case.

### Reused evidence, attribution and limits

I checked the relevant bindings and independent relationships of [R691](Yin_R_A0691_v1.md#finding), [R704](Yin_R_A0704_v1.md#finding), [R705](Yin_R_A0705_v1.md#finding), [R706](Yin_R_A0706_v1.md#finding) and [R707](Yin_R_A0707_v1.md#finding).
Restoring each initial selector and excluding later decisions in memory reproduced the recorded proposal blobs of C740, C753 for both reviews, C754 and C755 respectively.
I reuse the unchanged fiber and extremal arguments, separated powers and determinant rules, general elimination and based construction, and full and punctured geometry within those scopes.
The quotient identifying all omitted words, scalar specializations, finite cyclic corners and resulting estimates were checked here.
I compared the [JZ26 source unit](../literature/JZ26/Yin_U001.md#the-module-surjection-and-the-scalar-counterexample) with [p. 20 of the original](../../literature/pdf/JZ26.pdf#page=20).
The passage to scalar failure there uses a further finite direct factor and is only a comparison.
I found no unresolved mathematical reliance or substantive attribution issue at this scope.

For [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question), \(H\) has \(\mathrm{SF}_+^\infty\) and fails \(D\), while the deficient pivot tests the inverse clause on \(H_l\) when \(l\) is not a power of \(p\).
The proof does not decide \(\mathrm{EF}^\infty(H)\).
The bound on rank does not exclude membership in \(l^{-1}\mathbb Z\) in [A0005](../../tasks/Yin_T_A0005_v1.md#original-question).
Finite negative values settle neither individual divergence nor the complexity bounds of [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions).
This finding concerns the Claim only and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C756 v1 proposal](../../claims/Yin_C_A0756_v1.md#decision-initial) | Entire proposal and declared inputs at the specified blob. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0756_v1.md#statement) | All four parts with all ring, field, prime, group, power, size, sign and inverse quantifiers. |
| [Finding](#finding) | [Face words](../../claims/Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces) | Order, presentations, kernels, geometry, bounded cocycle, mixed products, factorization and (3). |
| [Finding](#finding) | [Scalar tests](../../claims/Yin_C_A0756_v1.md#scalar-tests-with-a-central-subgroup) | General statement and argument for any central subgroup with diffuse quotient, field base changes, idempotents, units and direct finiteness. |
| [Finding](#finding) | [Matrix tests](../../claims/Yin_C_A0756_v1.md#matrix-tests-in-positive-characteristic) | Rank condition, square pair, central corner and nilpotent kernel for all powers. |
| [Finding](#finding) | [Integral tests](../../claims/Yin_C_A0756_v1.md#integral-tests-in-the-finite-cyclic-quotients) | Deficient pivot, Schur complements, bounded inverses, both logarithms and numerical inequalities. |
| [Finding](#finding) | [Sources](../../claims/Yin_C_A0756_v1.md#source-checks-and-limits) | Applicability, comparison and limits. |
| [Finding](#finding) | [C755 incidence](../../claims/Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth) | Parameters, projection, grid and girth. |
| [Finding](#finding) | [C755 links](../../claims/Yin_C_A0755_v1.md#the-metric-argument-for-the-new-links) | Hyperbolicity, torsion-freeness and diffuseness with all faces retained. |
| [Finding](#finding) | [C754 basis](../../claims/Yin_C_A0754_v1.md#eliminating-the-relations-in-a-free-group) | Simultaneous basis for all omitted positions and translates. |
| [Finding](#finding) | [C754 section](../../claims/Yin_C_A0754_v1.md#a-section-and-the-kernel-of-the-labeling) | Embedding, translation and label kernel. |
| [Finding](#finding) | [C754 complex](../../claims/Yin_C_A0754_v1.md#the-finite-complex-and-the-based-words) | Both presentations, based conjugation, free kernel and stability over stably finite rings. |
| [Finding](#finding) | [C754 matrices](../../claims/Yin_C_A0754_v1.md#the-matrix-tests-for-any-such-system-of-lines) | Grid calculation, signs, width and order of multiplication. |
| [Finding](#finding) | [C740 action](../../claims/Yin_C_A0740_v1.md#the-extension-and-its-action) | Diffuse extensions and unique decompositions at extremal points. |
| [Finding](#finding) | [C753 stability](../../claims/Yin_C_A0753_v1.md#stable-finiteness-of-both-groups) | Infinite cyclic kernel, cosets and arbitrary stably finite coefficient rings. |
| [Finding](#finding) | [C753 logarithm](../../claims/Yin_C_A0753_v1.md#the-integral-logarithm) | Integral lifts, infinite cyclic spectrum, weak isomorphisms and trace. |
| [Finding](#finding) | [C744 v2](../../claims/Yin_C_A0744_v2.md#separated-powers) | Free kernel over unital coefficient rings. |
| [Finding](#finding) | [Löh](../../literature/pdf/Loh17--author.pdf#page=227) | Corollary 7.2.13(3) in the author's draft. |
| [Finding](#finding) | [Löh on groups](../../literature/pdf/Loh17--author.pdf#page=232) | Definition 7.3.1 and Proposition 7.3.2 for the finite-kernel projection. |
| [Finding](#finding) | [Neumann and Reeves](../../literature/pdf/NR97--arxiv-v1.pdf#page=6) | Theorem 3.1 for trivial integral action. |
| [Finding](#finding) | [Lück](../literature/Luc22/Yin_U001.md#luc22-kernel-removed-determinant) | Theorem 14.18(1)–(2) at the checked weak isomorphisms. |
| [Finding](#finding) | [Stacks Project](../../literature/pdf/The26b--algebra-20261002.pdf#page=34) | Lemma 17.2(7),(12) for the nilpotence test, attribution only. |
| [Finding](#finding) | [Stacks Project lifting](../../literature/pdf/The26b--algebra-20261002.pdf#page=66) | Lemma 32.6, second proof, for the cubic correction, attribution only. |
| [Finding](#finding) | [JZ26](../../literature/pdf/JZ26.pdf#page=20) | Finite direct factor in the comparison. |
| [Finding](#finding) | [A0008 v2](../../tasks/Yin_T_A0008_v2.md#original-question) | Trace convention, determinant, stable finiteness and inverse clause. |
| [Finding](#finding) | [A0005 v1](../../tasks/Yin_T_A0005_v1.md#original-question) | Rank lattice limitation. |
| [Finding](#finding) | [A0006 v2](../../tasks/Yin_T_A0006_v2.md#upgraded-lower-bound-questions) | Finite logarithms and complexity limitation. |
