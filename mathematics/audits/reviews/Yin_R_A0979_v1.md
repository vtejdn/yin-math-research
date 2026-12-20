---
author: Yin
---

# Independent review of the extension of central polynomial ranks

## Finding

At 2026-12-20T20:22 UTC a separate agent acting for Yin completed an initial independent review of the entire [statement](../../claims/Yin_C_A1020_v1.md#statement) and [argument](../../claims/Yin_C_A1020_v1.md#argument) in the revision registered at 2026-12-20T20:17 UTC.
I took no part in proof development.
I read the claim first, then checked the specified dependencies, the cited primary texts and the scope of the two questions.
I received no development discussion, author defense or earlier review conclusion on this claim.
I checked the subsequent clarification in the introduction about regular realizations against the same argument.

**Mathematical finding.**
The argument establishes (1)–(3) with the stated quantifiers.
In particular, it answers [JL20, Question 1](../../literature/pdf/JL20--arxiv-v1.pdf#page=2) for every Sylvester rank on the polynomial ring over the center, including ranks that lose rank on nonzero polynomials.
It also answers [JZ19b, Question 8.7](../../literature/pdf/JZ19b--author.pdf#page=29) for all ranks on the indicated tensor product.
Simplicity forces faithfulness of the coefficient rank because its null ideal is proper.
The homeomorphisms, finite matching on central matrices and greatestness give additional conclusions.
Only the pencil identity extends here to the stated non-simple setting with a prescribed faithful coefficient rank.
I found no unresolved proof step in this scope.
This review makes no decision about completion of the broader spectral theory task.

### Finite factorizations and limits

The [Sylvester axioms](../../literature/pdf/JZLA20--arxiv-v4.pdf#page=8) apply to rectangular blocks.
Reversing the order of the block rows and columns also gives the lower triangular bound.
The regularity argument splits finite right ideals, then uses the first-coordinate section and its graph to split finitely generated column submodules.
The images are projective, so the surjections onto them split and the sections extend by zero to give inner inverses.
The idempotents of isomorphic summands factor through each other.
In particular a proper inclusion of summands has positive dimension difference by faithfulness on the complementary summand.

The entry bounds give completeness in every fixed size.
For nested ranges a new summand can be split inside the old kernel in the increasing case, or the smaller range inside the old range in the decreasing case.
The resulting idempotents commute pairwise with product the smaller one, so the distance is the absolute dimension difference.
The limits preserve these identities, and inclusion against every common bound passes to the limit by continuity of multiplication.
Thus both limiting dimensions are justified over the coefficient ring alone.

The inclusions for \(AP\) and \(BP\) pass to the join, and the split image \(BP\) contains each \(Q_i\).
The map \(A^{-1}(Q)\to Q/Q_i\) induced by \(A\) has kernel \(P_{i+1}\), and its finitely generated image splits in the quotient.
Hence the dimension excess over \(P\) is bounded by \(r(Q)-r(Q_i)\), proving \(A^{-1}(Q)=P\).
In (4) the correction has input range in \(P_{i-1}\) for \(i>1\), vanishes for \(i=1\), and retains the right support \(Q_i\) from \(V_i\).
Multiplication by \(F\) cancels \(tAV_i\) against \(tQ_{i-1}AV_i\).
The triangular product then bounds \(\sigma(F)\) below by \(r(Q_i)+\sigma(D)\), while \(WFP=0\) gives the upper bound with \(Q\).
No limit of the polynomial sections is needed.

The kernel calculation makes \(A'\) injective on \(H\), and its split image in \(W\) gives \(J=HJW\).
The equations \(JA'=H\) and \((W-A'J)A'=0\) verify both products relating \(D\) and \(G\), including the sign of \(T_0\).
The image of \(T_0L\) lies in every \(L_i\), hence in \(L\), and \(CL=0\).
For (5), \(CT_0^a-t^aC\) is a left multiple of \(T_0-tH\) by telescoping in the corner for \(a>0\).
The stack restricts to an isomorphism from \(H-L_i\) onto its split image because it kills \(I-H\) and has kernel \(L_i\) on \(H\).
Its inverse extended by zero therefore yields precisely \(H-L_i\) after composition.
The zero block in the second triangular bound follows from \((H-L_i)L=0\).
The limiting lower bound equals the upper bound since \(r(H-L)=b-r(P)-r(L)\).
All polynomial rank comparisons here use finite matrices and apply without assuming regular realizations of the polynomial ranks.

### Restriction and normalization

Each new variable in the linearization contributes an identity pivot, so elimination adds the same constant rank for both candidates.
For \(b>0\), the rank divided by \(b\) on \(M_b(E)\) is a faithful element rank by simplicity and orthogonal additivity.
The ring is simple, regular and complete, with center \(K I_b\).
The characterization following [BS24, Theorem 4.4](../../literature/pdf/BS24--arxiv-v3.pdf#page=13) gives continuity, and the theorem gives uniqueness for every amplification, hence for rectangles by padding.
Remark 4.5 identifies the discrete case, to which [JL20, Proposition 5.9](../../literature/pdf/JL20--arxiv-v1.pdf#page=26) applies directly even for a division ring of infinite dimension over its center.
Empty rectangles have rank zero.

In the other case a single entry witnesses non-discreteness in the amplification.
[BS24, Definition 8.2](../../literature/pdf/BS24--arxiv-v3.pdf#page=32) and [Theorem 9.5](../../literature/pdf/BS24--arxiv-v3.pdf#page=45) supply one approximant in a unital copy of \(M_d(K)\) with error measured by \(r/b\).
At fixed \(b\) this makes the error in each original rank arbitrarily small, also after multiplication by \(t\).
The matrix units give \(e_{1i}Ve_{j1}=e_{11}x_{ij}\) and recover \(V\) by the reverse row and column.
The \(d\) equal corner ranks add to the rank of \((I_bx_{ij})\), whose flattening is permutation equivalent to \(b\) copies of \(X\).
Thus the normalized rank of \(V\) is \(\sigma(X)/d\).
The complementary supports \(L\) and \(I_b-L\) split \(T-tI_b\) into \(T-tL\) and \(-t(I_b-L)\).
This justifies applying (6) separately to \(T\) and \(I_b-L\), with no simultaneous approximation and no characteristic restriction.

### Finite matching, localization and order

Diagonal reduction over \(K[t]\) and the coprime two-entry identity make the total loss at exponent \(m\) at most one.
The triangular comparison gives \(2b_{f,k}\ge b_{f,k-1}+b_{f,k+1}\).
Setting only the artificial next increment to zero gives nonnegative weights of total \(b_{f,m}\) for each \(f\).
Multiplication by \(f^k\) modulo \(f^j\) loses \(\deg(f)\min(j,k)\) dimensions out of \(j\deg(f)\), and the weighted sum of the losses is \(\sum_{h=1}^k u_{f,h}\) for \(k\le m\).
The extra polynomial has constant term one and residue one modulo each listed factor, even over a finite field.
For Laurent data clearing powers of \(t\) preserves the ranks, and \(\eta(t)=1\) forces every increment at \(t\) to vanish.
This gives simultaneous exact matching on the selected central matrices.

Compactness gives an extension by the finite intersection property, and continuous affine bijectivity between compact Hausdorff rank spaces gives the first homeomorphism.
The block elimination yields \(\sigma(AB)\ge\sigma(A)+\sigma(B)-n\) for middle size \(n\), so full central denominators preserve rank on both sides.
They are non-zero-divisors by their invertible leading coefficients.
Cross multiplication identifies the ranks of any two numerators representing the same fraction matrix.
Common denominators for blocks and products of denominators for products give all axioms, with each resulting coordinate affine and continuous.
The two denominator sets therefore give the Laurent assertion and the unique rank over \(K(t)\).

After permutation the shifted Jordan substitution gives \(m\) diagonal copies of \(D\) in a triangular matrix.
For monic \(f\) of degree \(h<m\), the coefficient of \(J_m^h\) is one even in positive characteristic, so the normalized lower bound is \(1-h/m\).
Every cluster point in the compact rank space thus gives full rank to the denominators and equals the unique generic restriction.
This implies convergence, since any subnet outside a neighborhood would have a cluster point in its closed complement.
The lower bound on \(D\) gives greatestness, and evaluation at zero gives (2).
The monomial basis modulo \(t^m\) represents multiplication by \(t\) by a single Jordan block, with either orientation related by reversal of that basis.

### Source coverage

I accept the stated BS24 and JL20 inputs at the indicated editions and uses.
I checked the density argument in BS24 v3, including the passage from algebraic elements to matrix units and the rational cuts in (30), and the polynomial specialization and matrix reduction in JL20 v1, pp. 24–26.
Two printed index slips in BS24 do not change the invocation.
On [p. 37](../../literature/pdf/BS24--arxiv-v3.pdf#page=37) the free \(k\) in the last two sums of Lemma 8.7 is the summation index \(i\) by (19) and (20).
On [p. 38](../../literature/pdf/BS24--arxiv-v3.pdf#page=38) the displayed recurrence repeats level \(j\) before the conclusion at level \(j-1\).
Equation (21) applies directly on \(\operatorname{Ann}_r(p(a)^{j-1})\), which \(p(a)\) maps into \(\operatorname{Ann}_r(p(a)^{j-2})\), and both ideals are invariant under \(a\) by Lemma 8.4(A), as required by Lemma 7.5(B).
I did not re-audit all external continuous geometry, algebraic density or module theory results underlying those papers.

For the locally proved rank identities and weights I also checked [JL20, Lemmas 1.1–1.2](../../literature/pdf/JL20--arxiv-v1.pdf#page=3), [Proposition 1.4](../../literature/pdf/JL20--arxiv-v1.pdf#page=6), [Theorem 3.5 and its coefficient formula](../../literature/pdf/JL20--arxiv-v1.pdf#page=15) and [JZ19b, Propositions 5.1–5.2](../../literature/pdf/JZ19b--author.pdf#page=15).
C1015 supplies precedent for the two sequences and the weights.
The present proof reconstructs the relevant steps algebraically.
The convention in [JZ19b, §8.2](../../literature/pdf/JZ19b--author.pdf#page=28) agrees with (2) and with [JL21, Lemma 9.3 and Proposition 9.4](../../literature/pdf/JL21--arxiv-v2.pdf#page=35), since \(E\) itself realizes the regular coefficient rank.
These comparisons impose no further mathematical premise.
I found no outstanding source issue at the uses checked and made no priority assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1020_v1.md#statement) | All ranks in (1), central finite matching, the unique rational extension, greatestness, (2) and the full scope of (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1020_v1.md#argument) | Whole argument including both limits, (4)–(6), normalization, interpolation, localization and the Jordan limit. |
| [Finding](#finding) | [BS24](../literature/BS24/Yin_U001.md#bs24-u001) | Irreducibility, continuity, rank uniqueness, discreteness and one-element density in the amplified ring. |
| [Finding](#finding) | [JL20](../literature/JL20/readme.md#the-extension-question) | Question 1 and Proposition 5.9 for ordinary polynomials over all simple Artinian rings. |
| [Finding](#finding) | [JZLA20](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Rectangular matrix rank axioms and faithfulness. |
| [Finding](#finding) | [C1015 pencil](../../claims/Yin_C_A1015_v1.md#a-pencil-on-arbitrary-left-modules) | Precedent for the two subspace sequences only. |
| [Finding](#finding) | [C1015 finite data](../../claims/Yin_C_A1015_v1.md#matching-finite-data-on-the-center) | Precedent for the finite weights and companion substitutions. |
| [Finding](#finding) | [JZ19b](../literature/JZ19b/readme.md#two-questions-on-scalar-extension) | Question 8.7 and the normalized truncated polynomial construction. |
| [Finding](#finding) | [JL21](../literature/JL21/readme.md#comparison-for-field-extensions) | Comparison with the natural transcendental extension in §9.2. |
