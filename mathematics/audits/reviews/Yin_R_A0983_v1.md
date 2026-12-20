---
author: Yin
---

# Coefficient fields and singleton rank sublevels in a tracial representation

## Finding

At 2026-12-20T20:38 UTC I completed an initial independent review for Yin of the full [statement](../../claims/Yin_C_A1024_v1.md#statement) and [argument](../../claims/Yin_C_A1024_v1.md#argument) of C1024 v1 as [registered at 2026-12-20T20:35 UTC](../../claims/Yin_C_A1024_v1.md#decision-initial).
I worked in a separate agent context and took no part in proof development.
I received the fixed claim, the applicable rules and human scope, with access to the named mathematical inputs and relevant Task contracts.
I examined the claim and its dependencies before comparing the independent findings [R982](Yin_R_A0982_v1.md#finding) and [R981](Yin_R_A0981_v1.md#finding) on the extension and closedness results.
I received no development dialogue, author defense or earlier finding on C1024.

**Mathematical conclusion.**
The proof establishes all the assertions under (1), including the factor and ICC applications.
I found no unresolved mathematical step.
The result concerns the tracial rank part of [A0009](../../tasks/Yin_T_A0009_v1.md#contract).
It assumes no rank denominator and transfers a prescribed lattice only under the stated assumptions on the smaller field and its ranks.
It gives no general integrality, division closure or determinant conclusion, and I make no Task completion assessment.

### The affiliated ring and the image of the extension

On affiliated columns polar decomposition and relative inversion identify each matrix image with the entire summand of its range projection.
The summed trace gives a faithful normalized Sylvester rank, with the triangular lower bound obtained by projecting the image onto the last rows and retaining the first diagonal image in the kernel.
In C714 the graph intersection has input \(\ker(X-Y)\), so the projection distance is \(2r(X-Y)\).
For a subsequence with summable successive distances, the trace gap between tail join and tail meet is bounded by twice the sum of the remaining projection distances.
Normality and faithfulness give the same limiting projection.
Its dimension is the input dimension and its intersection with the vertical coordinate is zero by continuity of intersection dimension with a fixed projection.
Its input map is therefore injective with full image, since that image is a summand.
The inverse on this image gives the affiliated graph, and the original Cauchy sequence has the same limit.
This reasoning needs no hypothesis on the group or on countability.

The three terms of C417 (8) each cost at most \(r(X-Y)\), since adjoints preserve rank.
Thus the closures \(E_k\) for conjugation-stable fields are complete and closed under relative inversion and adjoints.
Under (1), nonzero scalars in \(E\) have their ordinary inverses there and adjoints give complex conjugates.
For a generating subring in a factor, centrality of \(z,z^*\) gives commutation of both bounded transforms in the proof with \(A\), hence with \(M\).
The first is an injective scalar and dividing the second by it recovers \(z\).
For an ICC group the square-summable coefficient vector of a central operator is supported at the identity and determines the operator by faithfulness of the group trace.
Conjugation in the group basis preserves the trace of supports and fixes each rational group element, hence fixes the successive relative inverses and their rank limits pointwise.
This gives \(F\subseteq\mathbb R\) in that case.

The element rank is additive on algebraically orthogonal idempotents because their sum and block diagonal factor through one another.
The field center and completeness therefore give simplicity by BS24.
In C1023 the starting ring is \(E\), the base is \(F\), the extension is \(kF\) and the target is \(U\).
Multiplication is unital and balanced over the actual scalar copy of \(F\).
Faithfulness of the unique pullback rank gives injectivity, and the extended image \(B\) has exactly the generation property used here.
When \(k\) is conjugation-stable, taking adjoints carries the generating set to itself and preserves closedness and inversion, so minimality in both directions gives \(B^*=B\).
For \(X Y X=X\) in \(B\), C830 uses the idempotents \(XY,(YX)^*\) with the ranges of \(X,X^*\).
The required inverses of \(I+(j-j^*)^*(j-j^*)\) exist in \(U\) and hence belong to \(B\).
Compressing \(Y\) by the initial and final projections gives \(X^\dagger\).
Consequently \(B\) contains \(E_k\), while \(E_k\) contains \(E\) and \(kF\) and is closed under actual unit inverses.
The equality identifies the center with the embedded field \(kF\), which exhausts the scalar intersection since scalars are central.
C1023 gives density of the tensor image for non-discrete \(E\).

### Descent, eigenvalues and the reverse test

Both multiplication maps on \(E\otimes_F\mathbb C\), with and without twisting the second factor by an automorphism over \(F\), pull back the same matrix rank by C1023.
This compares all finite presentations of sums, even if a coefficient can also be represented inside \(A\).
No adjoint is transported.
For polynomial matrices over \(kA\), fixing \(kF\) leaves only the parameters to move.
C1022 applies over \(\mathbb C\) to \(U\) itself, also for unbounded coefficients.
Its filtered evaluation gives \(h_n r(D(z))\le h_{n+l}a\) at closure points of the sublevel at \(a\ge0\), forbidding a larger rank by polynomial growth.
For each degree bound the reduced echelon basis of the vanishing space is unique, so invariance fixes its entries.
The fixed field equals \(kF\) by separability in characteristic zero and translation of a transcendence basis element, extending the resulting embeddings to the algebraic closure as in C7.
All degrees together recover the closed set.

For \(T\) over \(E_k\), (2) and C1023 supply a simple complete regular starting ring with center \(kF\).
The same two maps and closedness apply directly to \(T-zI\).
Scalar interpolation polynomials in \(T\) separate each finite collection of eigenspaces on affiliated columns, making their sum direct without requiring orthogonality.
For size \(n\), a rank sublevel at \(n-\delta\) with \(\delta>0\) thus contains at most \(n/\delta\) points.
Its invariance precludes a transcendental eigenvalue, which would have infinitely many translates.

For \(\lambda=P(a)/Q(a)\), the sum of the two approximation errors bounds the rank distance from \(P(V)-zQ(V)\) to \((\lambda-z)Q(a)\) uniformly in \(z\).
Telescoping only costs one rank error per occurrence in a monomial, even when the approximants fail to commute.
The comparison scalar has rank zero at \(\lambda\) and one elsewhere, so strict error below \(1/2\) gives the claimed singleton without inverting \(Q(V)\).
Taking just \(V-zI\) suffices for \(\lambda\in F\).

C837 uses only finite ring operations, adjoints and relative inverses to build each \(V_i\) from the star subring \(A\).
The two inverse equations restrict the output to the initial summand and prescribe its image on the final summand, with witnesses for every input.
The coefficients in \(k\) enter after these equations, so no closure of \(k\) under complex conjugation is needed.
On \(\ker S\) the selected difference therefore has exactly the prescribed image, independently of witness multiplicity.
Subtracting the nullities gives the constant rank offset \(r(S)\), so the stacked pencil has singleton sublevel at \(r(S)+1/2\).
All complex automorphisms fixing a simultaneous field of definition must fix these points, so that field contains \(kF\).
Those over \(A\) force every rank-preserving automorphism to fix \(F\).
For algebraically closed \(k\), invariance over \(k\) is thus equivalent to \(F\subseteq k\).
In this case every proper one-variable sublevel over \(A\) lies in \(k\), and otherwise a singleton outside \(k\) witnesses failure of maximality.

### Simultaneous specialization

When \(k\) is algebraically closed and contains \(F\), the upper sublevel at each target value contains \(V_x\).
For positive targets, one defining polynomial of each strictly lower sublevel is nonzero at \(x\).
Inverting their product permits a single specialization of the finitely generated coefficient algebra to \(k\), preserving every relation at \(x\) and avoiding every lower sublevel at once.
Zero targets already stay zero, including when the product is empty.
This gives (3) and simultaneous approximation from below.
Using one tuple for all complex coefficients gives the closed lattice assertion by passage to the limit.
For a discrete lattice the targets then lie on the lattice and errors smaller than its spacing give equality.

### Source coverage

I checked [BS24, arXiv v3](../literature/BS24/Yin_U001.md#bs24-u001), pp. 9, 11 and 13, including Remark 3.6, the converse following Theorem 4.4 and simplicity in Remark 4.5(B).
I checked [JZ19, Propositions 3.2 and 3.4](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses and the construction of each element by finitely many operations, and [Proposition 5.1(5)](../../literature/pdf/JZ19.pdf#page=19) and [Proposition 5.8](../../literature/pdf/JZ19.pdf#page=23) for the corresponding eigenvalue bound and ICC center comparison.
The argument here works directly in the given affiliated representation.
I checked the finite residue field extension in [The Stacks Project, Tag 00FV (1)](../../literature/pdf/The26b/00FV--20261125.html#00FW) as used by C783.
A finite type quotient has the same residue field at the lifted maximal ideal, which is \(k\) by algebraic closedness.
I accept these inputs at the stated uses and rely on the unchanged independent coverage of C1023 and C1022 for their internal dependencies.
I found no outstanding source issue here and did not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1024_v1.md#statement) | All assertions under (1), the factor and ICC cases, arbitrary coefficient fields where indicated, (2), eigenvalues and (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1024_v1.md#argument) | Whole proof, including the actual extension in \(U\), both automorphism implications, singleton pencils and simultaneous specialization. |
| [Finding](#finding) | [C1023](../../claims/Yin_C_A1023_v1.md#statement) | Rank uniqueness, embedding, generation, center and non-discrete density over the indicated fields. |
| [Finding](#finding) | [C1022](../../claims/Yin_C_A1022_v1.md#polynomial-sublevels) | Closedness over the complex field for the tracial rank on affiliated matrices. |
| [Finding](#finding) | [BS24](../literature/BS24/Yin_U001.md#bs24-u001) | Simplicity from regularity, complete faithful rank and field center. |
| [Finding](#finding) | [C714](../../claims/Yin_C_A0714_v1.md#convergence-and-independence-of-the-equations) | Graph projection proof of completeness in the given trace. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#operations-and-limits) | Rank continuity by the relative inverse identity (8). |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Matrix supports and finite graph equations over the original star subring. |
| [Finding](#finding) | [C830](../../claims/Yin_C_A0830_v1.md#inverses-in-the-rank-closure) | Idempotent ranges and relative inversion in the represented image. |
| [Finding](#finding) | [C7 v10](../../claims/Yin_C_A0007_v10.md#scalars-in-the-division-closure-on-a-sofic-group) | Fixed-field argument alone for arbitrary complex subfields. |
| [Finding](#finding) | [C783](../../claims/Yin_C_A0783_v1.md#traces-and-scalar-specializations) | Elementary specialization retaining finitely many nonvanishings. |
| [Finding](#finding) | [C496](../../claims/Yin_C_A0496_v1.md#statement) | Comparison with the single-group result assuming integral complex ranks. |
| [Finding](#finding) | [C497](../../claims/Yin_C_A0497_v1.md#from-one-variable-to-simultaneous-fields-of-definition) | Descent by reduced echelon bases of vanishing spaces. |
