---
author: Yin
---

# Central projections on direct powers with finite torsion in the finite conjugacy subgroup

## Finding

At 2026-12-20T08:16 UTC I independently reviewed for Yin the entire [statement](../../claims/Yin_C_A0902_v1.md#statement) and [argument](../../claims/Yin_C_A0902_v1.md#argument) of C902 v1 as [registered](../../claims/Yin_C_A0902_v1.md#decision-initial) at 2026-12-20T08:12 UTC.
I was an isolated Codex reviewer with no part in proof development.
I received the fixed candidate, the applicable requirements, its necessary inputs and the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed my findings from the argument and its inputs without proposer discussion, defenses or prior findings on C902.
I then compared the relevant dependency checks in [R751](Yin_R_A0751_v1.md#finding), [R804](Yin_R_A0804_v1.md#finding) and [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations).

The argument proves the full statement, including the factor \(|T|^n\) in the denominator bound, for arbitrary discrete \(G\) under the stated finiteness hypothesis.
A lower quadratic coefficient below one suffices to force support in \(T^m\) at every power.
It leaves the integrality of ranks and completion of A0009 open.

### The subgroup and the normalized cut

In C412 the center of a finitely generated \(J\le\Delta\) has finite index \(s\) by intersection of the generators' centralizers.
The determinant of left multiplication over the center's group algebra kills commutators and takes a central group element \(z\) to \(z^s\).
Thus \(u^s\) is central for \(u\in[J,J]\) and \(u^{s^2}=1\).
For torsion generators the determinant image is finite, so the finitely generated center is torsion and finite.
This verifies local finiteness of the torsion subgroup and hence finiteness under bounded subgroup orders.
Conjugation preserves this subgroup, and a power in \(T\) implies finite order.
Consequently \(H/T\) is torsion-free abelian even for nonabelian \(H\).

An affiliated projection is bounded by the spectral calculus.
Commutation with the group forces constant coefficients on conjugacy classes, and square summability gives countable support in \(\Delta^m\) because product conjugacy classes are products of classes.
Thus one can use the indicated countable \(H\), including when \(m=1\).
The subgroup expectation fixes \(P\), which therefore lies in the center of \(M\), and each coset projection of its Fourier series is the bounded translate of the smaller expectation in the proof.
Conjugation preserves the coset and the coefficients, giving \(Z_a\in Z(M)\) without assuming the representatives commute.
A coefficient with first coordinate outside \(T\) survives in a nonidentity coset piece.

Each diagonal map is injective by the retained coordinates.
The [right coset representation](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) preserves supports and relative inverses for any number of cosets, so these maps preserve the required actual regular closures.
Normality of \(T\) makes its average central, and the coefficient \(1/|T|\) belongs to \(k\).
Only after embedding does the argument identify the extra cut factors with the quotient algebra.
In the normalized trace the inner product of \(h e_T\) and \(h' e_T\) is the indicator of \(hT=h'T\).
Their span is dense in the cut \(L^2\) space and multiplication implements the quotient's left regular representation.
There is no quotient operation on a regular expression for \(P\).

### The sections and the count

The countably many commuting \(Z_a\) generate an algebra whose own tracial Hilbert space is separable by density of polynomials in the generators and their adjoints.
Thus the joint trace model uses no separability of \(M\).
The product trace on this algebra and the normalized extra factors gives the product probability in (2).
For each nonempty \(I\) the character product is Haar, so the image of a tail indexed by \(B\subseteq A\) has squared norm \(\sum_{a\in B}\|Z_a\|_2^2\).
A group polynomial supported in a single first-coordinate coset has precisely the corresponding character multiplier, since its old coordinates stay intact.
Passing to \(L^2\) limits gives (2) simultaneously for the finitely many \(I\).
The bounded projections lie in that abelian algebra because its trace expectation fixes their \(L^2\) vectors.

The singleton projection gives a binary representative of \(f\).
Taking the Fourier coefficient in the character variable is continuous into \(L^2(\Omega)\), so a nonzero \(Z_a\) with \(a\ne 1_A\) forces a positive measure set of nonconstant sections.
For each fixed \(n\), deleting all exceptional sections for the finitely many globally null patterns still leaves a nonconstant binary section.
Changing it on a Haar null set preserves each pattern probability.
The connected dual argument in C799 applies since every finite list of frequencies generates a free abelian group and the evaluation on a basis has full torus image by character integration.
Compactness would allow finitely many coordinates to separate two complementary nonempty clopen sets, contradicting connectedness of this image.

I checked C799 (1) at the nonempty subset forms.
After removal of parallel forms every remaining restricted row is nonzero, giving a Haar marginal and continuity of each conditional probability by the translation bound.
A positive value at the common support point gives both extensions, including the single-form case with empty restriction.
This yields the chamber recurrence.
For (2), fixing an invertible first block leaves independent columns, with the two-bit and antichain bounds giving the two vanishing error terms there.
The successful spans determine their rows up to permutation, so the factorial loss leaves the stated quadratic coefficient.
No sharper conditional estimate enters.

Positive total probabilities give nonzero products in the original scalar ring, and two different patterns have complementary factors in the same position.
For \(S=k[G^{m+n}]\) the [finite systems](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) of C399 v4 give each projection trace as the difference of the full and auxiliary nullities by (8) at the identity.
Both lie in the rank group of C900 because nullity is the number of columns minus rank.
For finite \(d=d_k(G^{m+n})\) faithfulness therefore gives \(R_n^{\rm arr}/d\le\tau(e)=|T|^{-n}\).
The inequality for infinite \(d\) is automatic.
The count holds for every \(j=m+n>m\), so \(n^2/j^2\to1\) gives the claimed lower limit, allowing infinite counts.
Its contrapositive leaves only the finite Fourier support \(T^m\) for each \(m\).

### Source coverage

I found the source evidence adequate at the uses checked.
I checked the statement and orthogonal projection construction of [AP18, Theorem 9.1.2 and Remark 9.1.3](../../literature/pdf/AP18.pdf#page=146) in the undated draft, p. 140.
It applies to the tracial subalgebra inclusions here without a countability restriction.
[Corollary 3.2.2, p. 53](../../literature/pdf/AP18.pdf#page=59) also verifies the probability representation in the separable tracial space above.
In the [Den09 Fourier convention](../literature/Den09/Yin_U001.md#group-algebra-and-the-exact-mahler-interface), left translation sends the trace vector to \(\delta_a\), giving \(\chi(a)\) as in C455, whereas Den09 uses inverse right translations for its group-ring map.
I used [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) for relative inverses and the [KLS17 distinction](../literature/KLS17/Yin_U001.md#finite-conjugacy-center-and-finite-normal-subgroup) for comparison.
I checked [Hungerford, Theorem II.2.1](../../literature/pdf/Hun74.pdf#page=102) for finitely generated torsion-free frequencies and [Tao, Theorem 21](../../literature/pdf/Tao09/fourier-transform-20090406.html#planch) for completeness of characters on the compact abelian quotient in C799.
I accept these external inputs at their stated uses without a full review of their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0902_v1.md#statement) | All hypotheses, scalar count, denominator, growth and support assertions for all stated powers. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0902_v1.md#argument) | Whole proof including nonabelian cosets, embeddings, cut trace, simultaneous Fourier limits, sections and both estimates. |
| [Finding](#finding) | [C900](../../claims/Yin_C_A0900_v1.md#central-zero-sets-and-the-larger-ring) | Summed matrix rank group and denominator definition only. |
| [Finding](#finding) | [C412](../../claims/Yin_C_A0412_v1.md#the-fourier-support-of-a-central-projection) | Finite conjugacy subgroup, commutators and local finiteness of torsion. |
| [Finding](#finding) | [C799](../../claims/Yin_C_A0799_v1.md#decision-reviewed-resonance) | Connectedness argument, measurable pattern inequality (1) and unconditional estimate (2). |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Actual subgroup inclusion and (8) at the identity over the conjugation-stable field. |
| [Finding](#finding) | [C455](../../claims/Yin_C_A0455_v1.md#projections-on-direct-powers) | Left translation symbols and Haar measure on the dual. |
| [Finding](#finding) | [C849](../../claims/Yin_C_A0849_v1.md#central-coordinates) | Joint trace measure on countably many commuting coordinates. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=146) | Theorem 9.1.2 and Remark 9.1.3 for subgroup expectations and bounded elements in the abelian algebra. |
