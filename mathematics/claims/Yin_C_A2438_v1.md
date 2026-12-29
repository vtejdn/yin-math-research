---
author: Yin
---

# Determinant signs by making the subgroups in a support cover finite

On 29 December 2026 UTC I continued [S49](../strategies/Yin_S_A0049.md#route) for Yin on [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The sign on the stable image in [C2038](Yin_C_A2038_v1.md#nonnegativity-on-the-stable-image-for-groups-with-torsion) is useful even for a torsion-free question.
One can first make selected subgroups finite, retaining an arbitrary ambient quotient.
The nilpotent restriction in that quotient requires care for powers of a nonnormal input.
For polynomial preimages of intervals the coordinate formula of [C2434](Yin_C_A2434_v1.md#statement) supplies the required subgroups.

## Statement

Let \(G\) be any discrete group.
Use left convolution, regular trace \(\mathrm t\) summed on matrix diagonals, and
\[
             \mathcal P_G(A)=\int_{(0,\infty)}\log t\,d\mu_{|A|}(t)
\]
for the spectral measure in this trace.
The support of a matrix collects all group labels with nonzero coefficient in at least one entry.

For a finite family \(H_1,\ldots,H_l\le G\) suppose that for each finite subset of \(G\) there is a homomorphism to a group that is injective on the subset and has finite image on each \(H_i\).
The target need not be finite.
For instance this holds if the subgroups all lie in a finitely generated residually finite normal subgroup of \(G\).

1. Let \(A\) be a rectangular integral group-ring matrix and \(T=A^*A\).
   Suppose that for infinitely many positive \(n\), \(\operatorname{supp} T^n\) lies in at most \(m\) cosets of the \(H_i\) for a fixed \(m\).
   The cosets can move and one may use both left and right cosets.
   Then
   \[
                                \mathcal P_G(A)\ge0.                     \tag{1}
   \]
   In particular the finite test of [C2042 (1)](Yin_C_A2042_v1.md#statement) on the Gram matrix suffices in its torsion-free setting when the subgroups can be made finite as above.

2. Here is a different finite test using one \(H\) with the same separation property.
   Suppose \(H\) has an abelian subgroup of index \(a<\infty\), and \(X\in M_k(\mathbb ZG)\).
   For \(m\ge1\) set \(d=amk\).
   Suppose
   \[
             \bigcup_{n=0}^{d}\operatorname{supp} X^n
                                  \subseteq\bigcup_{j=1}^m H x_j.      \tag{2}
   \]
   Then \(\mathcal P_G(X^u)\ge0\) for every \(u\ge d\).
   If \(\ker X=\ker X^2\), in particular if \(X\) is injective or normal, already \(\mathcal P_G(X)\ge0\).
   Thus (2) also suffices on a Gram matrix for (1).

3. Let \(A_1,\ldots,A_s\in M_k(\mathbb ZG)\) be selfadjoint and commuting.
   Suppose there are nonconstant real polynomials \(P_i\) such that
   \[
                    X_i=P_i(A_i)\in M_k(\mathbb ZG),\qquad
                                  \|X_i\|\le2.                         \tag{3}
   \]
   For any sofic group \(J\), every rectangular matrix polynomial over \(\mathbb ZJ\) in the \(A_i\) satisfies (1) on \(G\times J\).
   Variables are whole \(k\)-by-\(k\) matrices and the independent coefficients act by multiples of \(I_k\).
   There is no separation assumption on \(G\) in this assertion.

   More generally, suppose all words in some fixed square integral matrices and their adjoints, including the empty word, have supports contained in **one fixed finite union** of cosets of the \(H_i\) with the indicated separation property.
   All rectangular matrix polynomials in these matrices and their adjoints with the same independent coefficients satisfy (1), without a commutation hypothesis on the matrices.

## Argument

### Passing the sign back

If the specified subgroups lie in a finitely generated residually finite normal subgroup \(N\), take the intersection of all subgroups of \(N\) of index at most \(b\).
It is characteristic and of finite index, since a finite generating set has only finitely many images in each fixed symmetric group and a subgroup is a point stabilizer in its coset action.
As \(b\) increases these intersections shrink to the identity.
Factoring \(G\) by them gives the desired homomorphisms.

We use the decreasing polynomial majorants of [C466 (2)–(3)](Yin_C_A0466_v1.md#a-rational-logarithm-approximation) for the function on the Gram spectrum equal to \(\log t\) at \(t>0\) and to zero at zero.
The integral of this function is twice the desired logarithm.
Use a common bound for the spectrum from the original absolute coefficient sum, unchanged as an upper bound after any quotient, and pad rectangular matrices by zeros if needed.
For each fixed polynomial the trace is preserved by a homomorphism separating the identity from the other finitely many labels of the polynomial evaluation.
Thus nonnegativity in all the separating images implies it in the original group.

Under the first assumption, the image of \(T\) has powers with uniformly bounded support size on the given subsequence in each such group.
The bound may depend on the homomorphism.
The image is positive and its first and second kernels agree.
Thus [C2038 (15) and the stabilized logarithm formula](Yin_C_A2038_v1.md#nonnegativity-on-the-stable-image-for-groups-with-torsion) give its sign there.
Applying the preceding argument to \(T\) gives \(\mathcal P_G(T)\ge0\), which is (1) since \(|A|^2=T\).
The C2042 case follows from its propagation of the support cover.

### The nilpotent part after taking a quotient

Work in any of the separating images, retaining the notation \(X\), and let \(B\) be the image of the abelian subgroup of index \(a\).
It is finite abelian.
The first \(d+1\) powers in (2) now use at most \(am\) fixed right cosets of \(B\).
Use right multiplication by \(X\) on rows over the complex group ring.
This commutes with left multiplication by \(B\).
Fix a character projection \(e\in\mathbb CB\) and one standard basis row \(v\).
Then
\[
                            ev,\ evX,\ldots,evX^d
\]
all lie in a complex vector space of dimension at most \(amk=d\).
Indeed \(e\mathbb CB\) has dimension one on each coset before taking \(k\) coordinates.
A linear dependence expresses some member in terms of earlier ones, so the cyclic space of \(ev\) is invariant, is supported on those cosets and has dimension at most \(d\).
Summing over the character projections proves that every power is supported there.

On each of these cyclic spaces a polynomial of the form \(t^j q(t)\), with \(j\le d\) and \(q(0)\ne0\), annihilates right multiplication by \(X\).
Take the product of the finitely many \(q\)'s over all characters and rows to obtain \(Q\).
Thus \(X^d Q(X)=0\), since every standard row is killed.
For \(u\ge d\), the polynomials \(t^{2u}\) and \(t^d Q(t)\) have greatest common divisor \(t^d\), so \(\ker X^{2u}=\ker X^u\) by Bézout's identity.
C2038 now gives the sign for \(X^u\) in this image.
Pass back for each fixed \(u\).

Suppose in the original group that \(\ker X=\ker X^2\).
Then all positive powers have this kernel, so also the same range closure by the decreasing range closures and equality of their traces.
Write \(p\) for the initial and \(q\) for the final support of \(X\).
From \(p\) to \(q\), \(X^u\) is the alternating product of \(u\) copies of \(X:p\to q\) and \(u-1\) copies of \(p|_q:q\to p\).
Identify the two supports by the polar partial isometry.
For nonzero support [bounded multiplicativity in the finite corner](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) applies to ordinary determinants, including zero, with the normalization undone.
The intervening map is contractive, so \(\mathcal P_G(X^u)\le u\mathcal P_G(X)\).
This proves the claim, with the zero matrix immediate.
A general singular \(X\) cannot be tested at the first power by (2) alone, since a square-zero block matrix can have any integral matrix as its upper right block.
For instance take a [negative example from C1108 (1)](Yin_C_A1108_v1.md#statement), use zero for the other blocks and take \(H=\{1\}\) with enough cosets to cover the identity and the input support.

### Words and independent coefficients

For a fixed finite union supporting all words, every power of the Gram matrix of an integral matrix polynomial still has this support inclusion, by expanding the products in the original matrix size.
Thus part 1 gives the assertion for integral scalar coefficients.
For coefficients from \(\mathbb ZJ\), repeat the [sofic factor argument of C559](Yin_C_A0559_v1.md#polynomial-tests-for-the-two-assertions).
Replace finitely many \(J\)-labels by permutation matrices from a sofic approximation, taking adjoints in forming the Gram matrix.
The result, after a coordinate permutation, is an integral matrix polynomial in the same whole variables.
Thus each polynomial majorant has nonnegative trace divided by the model size, using a common norm bound from the fixed expression expanded into group terms.
For each fixed majorant the divided traces tend to the trace on \(G\times J\) by the permutation word tests.
This proves (1).

Finally apply [C2434 (3)](Yin_C_A2434_v1.md#statement) to (3) with the commuting \(A_i\) included in the family.
Conjugation on coordinates by group labels preserves all singular measures and commutes with the independent coefficients.
On each resulting block the \(A_i\) are over the integral group ring of a group \(K\) with finitely generated abelian normal subgroup \(H\), and
\[
                        (C_p\circ P_i)(A_i)=(h_i+h_i^{-1})I
                             \qquad(h_i\in H)
\]
is central there.
The polynomial on the left has positive degree \(d_i\) and nonzero scalar leading coefficient.
By reducing powers, every word is a linear combination over \(\mathbb CH\) on the left of the finitely many products \(\prod_i A_i^{b_i}\) with \(0\le b_i<d_i\).
Here one only needs the support conclusion of this reduction, so division by a nonzero leading coefficient is harmless.
The original words have integral coefficients.
The group \(H\) is residually finite, by separating coordinates in the torsion subgroup and by reduction modulo integers on the free abelian part.
Apply the word conclusion to \(K\), pass to \(G\) by the right coset decomposition and sum the logarithms over blocks.

## Current assessment

[Selected decision](#decision-reviewed-finite-images)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:06 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Moving covers, the fixed test for nonnormal powers, polynomial preimages, and word support with independent sofic coefficients. |
| argument | [Argument](#argument) | Quotient image signs, bounded nilpotence index, determinant comparison, sofic moments and the coordinate change. |
| dependency | [C2038](Yin_C_A2038_v1.md#decision-reviewed-stable-spectrum) | Sign with bounded support on a subsequence and equal kernels, allowing torsion. |
| dependency | [C2042](Yin_C_A2042_v1.md#decision-reviewed-finite-coset-test) | Propagation of the finite cover for the stated Gram application only. |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Polynomial majorants for the logarithm with zero omitted. |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary determinants under bounded multiplication on a finite corner, including determinant zero. |
| dependency | [C559](Yin_C_A0559_v1.md#decision-reviewed-simultaneous-bounds) | Word test transfer to a sofic direct factor. |
| dependency | [C2434](Yin_C_A2434_v1.md#decision-reviewed-cosine-coordinates) | Simultaneous central form of Chebyshev values. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Equation (1) only, to illustrate the obstruction at a first power with strictly growing kernel. |

### Decision reviewed-finite-images

| Field | Value |
| --- | --- |
| date | 2026-12-29T20:09 |
| status | proved |
| reason | The Gram tests and the uniform bound on the nilpotent index allow transfer from the separating images. I accept all three parts after R2410. The clarified range closure wording refers to the same final support used in that review, as confirmed by the reviewer. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Moving covers, the fixed test for nonnormal powers, polynomial preimages, and word support with independent sofic coefficients. |
| argument | [Argument](#argument) | Quotient image signs, bounded nilpotence index, determinant comparison, sofic moments and the coordinate change. |
| dependency | [C2038](Yin_C_A2038_v1.md#decision-reviewed-stable-spectrum) | Sign with bounded support on a subsequence and equal kernels, allowing torsion. |
| dependency | [C2042](Yin_C_A2042_v1.md#decision-reviewed-finite-coset-test) | Propagation of the finite cover for the stated Gram application only. |
| dependency | [C466](Yin_C_A0466_v1.md#decision-reviewed-finite-tests) | Polynomial majorants for the logarithm with zero omitted. |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Ordinary determinants under bounded multiplication on a finite corner, including determinant zero. |
| dependency | [C559](Yin_C_A0559_v1.md#decision-reviewed-simultaneous-bounds) | Word test transfer to a sofic direct factor. |
| dependency | [C2434](Yin_C_A2434_v1.md#decision-reviewed-cosine-coordinates) | Simultaneous central form of Chebyshev values. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Equation (1) only, to illustrate the obstruction at a first power with strictly growing kernel. |
| review | [R2410](../audits/reviews/Yin_R_A2410_v1.md#finding) | Independent review of the entire statement and proof, including the stable kernel condition and all seven input interfaces. |
