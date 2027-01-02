---
author: Yin
---

# Exact nonpositive logarithms with the same conjugate in two entries

For Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions), I asked on 2 January 2027 UTC whether the absolute precision of [C3030](Yin_C_A3030_v1.md#a-whole-sequence-with-one-error-bound) suffices for exact values at fixed size.
The [scalar interval of C3027](Yin_C_A3027_v1.md#one-moving-term) corrects the residual error with one more occurrence of the same letter.
This also gives density in a finite presentation without having to compute the residuals there.

## Statement

### Prescribed values on an orbit

Use the regular trace summed on matrix diagonals, \(\mathcal P\) for the integral of the log on strictly positive singular values, and \(b_Z(u)\) for the trace of the singular spectrum in \((0,u]\).
Take either of the following settings.

1. Allow torsion of order dividing two.
2. Require torsion-free groups and assume failure of complex strong Atiyah on torsion-free groups.

There is one integral square template with the following property.
For **any** sequence \(t_e\in[-\infty,0]\), \(e=0,1,\ldots\), there is a finitely generated group in the chosen setting with \(s,x\) freely generating and injective matrices
\[
           Z_e=Z_*-e_a y_e e_b^*-e_c y_e e_d^*,\qquad
           y_e=s^e x s^{-e},\qquad
           \mathcal P(Z_e)=t_e .                                     \tag{1}
\]
Here \(a\ne c,\ b\ne d\), the coordinate vectors use the indicated subscripts, and both changing entries of \(Z_*\) are zero.
There are at most three signed terms per row and per column counting multiplicity.
The size and coefficient sum bounds are independent of the sequence.
The matrices are boundedly invertible whenever \(t_e\) is finite.
For the remaining indices, with common \(a_0>0\) and for all sufficiently large \(t\),
\[
                b_{Z_e}(e^{-t})\ge a_0 t^{-1+10^{-10}}.              \tag{2}
\]
There is a fixed element reversing every \(y_e\) by conjugation and a homomorphism to a group of order two killing it and the fixed coefficient labels while sending every \(y_e\) to the nonidentity.

In setting 1 the same prescriptions, including the inverse and tail assertions, also hold separately with a **single** moving entry \(-y_e\) as in C3030, or for a **scalar** \(D y_e-A\) with fixed positive integer \(D\) and fixed integral \(A\) having none of the \(y_e\) in its support.
No effectiveness is claimed for arbitrary prescribed sequences.

### Density in a finite presentation

In setting 1, or in setting 2 assuming failure already on a finitely presented torsion-free group, there is also a single finitely presented group in the indicated torsion class with an orbit of the form (1) on which every value in \((-\infty,0]\) is a limit of finite logarithms.
The list includes \(-\infty\), all finite logarithms come from boundedly invertible matrices, and (2) holds at each infinite loss.
This assertion uses a list independent of the requested limit and makes no demand on the order or signs of its finite values.
The two single-term versions also admit such lists in setting 1.

## Argument

### Correcting each logarithm

Use the computable interval \([A_0,B_0]\) in C3027, with midpoint \(c_0\).
Choose once
\[
                    0<\varepsilon<(B_0-A_0)/4 .
\]
Apply C3030 with targets \(t_e-c_0\), interpreting this as \(-\infty\) at the infinite indices.
Write \(M_e\) for its matrices on a group \(G_1\) and \(s_1,x_1\) for its pair.
At every finite target
\[
              \lambda_e=t_e-\mathcal P(M_e)\in
                         (c_0-\varepsilon,c_0+\varepsilon)
                           \subset (A_0,B_0) .
\]
For \(t_e=-\infty\) set \(\lambda_e=c_0\).
Use the [free pair version of C3027](Yin_C_A3027_v1.md#one-recursive-presentation-and-the-free-pair-option), with pair \(s_2,x_2\) on a second group \(G_2\).
Its scalar \(U_e\) has logarithm \(\lambda_e\) and the form \(U_* -s_2^e x_2 s_2^{-e}\).

In the direct product take
\[
                 s=(s_1,s_2),\quad x=(x_1,1),\quad x'=(1,x_2).
\]
The two pairs \(s,x\) and \(s,x'\) freely generate by projection.
Adjoin a stable letter \(v\) fixing \(s\) and conjugating \(x\) to \(x'\), using the isomorphism of these two free subgroups.
The [HNN normal form and tree argument of C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) preserve the base and the torsion restriction.
Thus \(s_2^e x_2 s_2^{-e}\), in its product coordinate, is \(v y_e v^{-1}\).
Inclusions preserve all regular spectral laws by right cosets.

On this group use the direct sum \(M_e\oplus U_e\).
Additivity gives its logarithm \(t_e\), and the inverse assertion follows by taking the sum of the inverses.
Write the scalar equation in the form \(U_* z-v w=0\) with \(w-y_e q=0\) and \(q-v^{-1}z=0\).
The auxiliary pivots are identities.
The [copy and sum equations of C3017](Yin_C_A3017_v1.md#a-single-entry) make the fixed operations sparse, keeping a separate variable and an isolated occurrence \(-y_e\) in the moving row.
These operations preserve the full logarithm, injectivity and bounded invertibility by bounded triangular elimination.
Keep \(M_e\) as a disjoint block, so (2) follows immediately from C3030.

### The two characters and a reversing letter

Use the actual groups in the construction of C3030 before any final embedding.
On \(G_1\), the [retraction in C3020](Yin_C_A3020_v1.md#putting-the-table-on-conjugates) followed by counting \(x_1\) modulo two kills \(s_1\), the fixed second pair label and the stable letter reversing \(x_1\).
Extend it trivially to the independent factor in [C3030 (5)](Yin_C_A3030_v1.md#the-error-from-mixed-terms).
The fixed coefficient labels all map to zero, since the assigned markings were expressed in the pair, with the first letter used only at the moving multiplication.
The reversing stable letter gives the required inversion on the \(G_1\) coordinate.

On \(G_2\), count the second array increments modulo two by projection to the solvable factor of C3027.
The shifts permute the coordinates and the sign changes disappear modulo two.
This character sends \(x_2\) to one, and kills \(s_2\) and all the fixed labels in \(U_*\).
Thus the sum character on the product agrees on the two associated free groups under the indicated isomorphism.
It extends with \(v\) killed.
This proves the character assertion and preserves the reversing element on \(y_e\).

### Single-term versions in the first setting

The formal template just constructed is independent of the targets.
Apply [C3017 (1) or (2)](Yin_C_A3017_v1.md#two-forms-of-a-single-term), whose logarithm is \(c+D^{-1}\mathcal P(Z_e)\) with \(c\ge0\), for the constants of that construction.
Use (1) here with targets \(D(t_e-c)\), still nonpositive.
The resulting values are exactly the original \(t_e\).
C3017 puts the only variation in the stated entry or scalar term, the latter disjoint from the fixed support by the character.
Its auxiliary factor only introduces torsion of order two.
The norm comparisons in C3017 (3) preserve (2) by shifting \(t\) by a constant and multiplying the trace bound by \(D^{-1}\).
For finite targets the output has a bounded inverse, since its lower singular count vanishes at some positive threshold by the upper comparison and it is an injective square matrix in a finite von Neumann algebra.

### Repetition with unchanged spectral law

For the finitely presented assertion, first work with the [recursive list of C3030](Yin_C_A3030_v1.md#the-finite-presentation-assertion) before its final embedding.
Repeat each marking infinitely many times in a computable order.
The logarithm at any given marking is unchanged on repetition.
Here it is important to check this also after using the stable letter that implements inversion in the first pair construction.

Indeed before adjoining that letter, let \(P_e\) be the group on the pair \(s_1^e x_1s_1^{-e}\) and the fixed second pair generator.
It is exactly the prescribed pair group by C3020.
Its intersection with \(\langle s_1,x_1\rangle\) is the cyclic group of the first pair generator, since the retraction onto this free group kills the second label.
The stable letter normalizes this cyclic subgroup by inversion.
Thus a reduced word in the HNN extension of \(P_e\) on this cyclic subgroup is reduced also in the whole extension.
It follows that the subgroup on \(P_e\) and the stable letter is the same marked HNN extension at every repetition.
All the coefficients of the first matrix family at that index belong to this subgroup times the fixed independent factor.
This proves the required equality of laws.

At the \(j\)-th repetition prescribe for the second family the \(j\)-th term of a uniformly computable dense sequence in \([A_0,B_0]\), for instance the affine image of the rational points of \([0,1]\) in a computable enumeration.
The second group can have decidable word problem by C3027.
For any finite target \(t\le0\), some finite value of the first family is within \(\varepsilon\) of \(t-c_0\) by C3030.
At its repetitions the second family thus fills a dense subset of an interval containing the required correction in its interior.
An infinite loss in the first family persists at every repetition.

The product and the HNN extension adjoining \(v\) have a recursive presentation, using the fixed words for the two pairs.
In the first setting apply C3017 as desired before embedding, using density at \(D(t-c)\) for each finite target.
Now embed by [Chiodo, Theorem 2.2, p. 3](../literature/pdf/Chi14--arxiv-v4.pdf#page=3) as in C3030.
The torsion orders are preserved, as are the spectral laws and the distinctness of the moving and fixed terms.
If the character on the entire final group is desired, embed the recursive group diagonally by its embedding and the character into the product with the order two group in setting 1.
For the torsion-free setting use instead the following finitely presented auxiliary group.

Take two copies of \(\langle U,R\mid R U R^{-1}=U^{-1}\rangle=\mathbb Z\rtimes\mathbb Z\).
In their direct product adjoin one stable letter identifying the two infinite cyclic subgroups generated by the respective \(U\)'s.
This is finitely presented and torsion-free by the same normal form.
It has the character counting both \(U\)'s modulo two with the \(R\)'s and the stable letter killed.
Map \(G_1\) to the first copy by the same retraction before adjoining its reversing letter, sending \(s_1\) to the identity and \(x_1\) to \(U\), then the reversing letter to \(R\).
Map \(G_2\) to the second copy by the signed second-array sum together with the exponent of the letter acting by sign.
These maps kill both \(s_i\) and take the \(x_i\) to the corresponding \(U\)'s.
Hence they give a homomorphism of the recursive group into this auxiliary group, with \(v\) sent to its stable letter.
The character pulls back to the required character.
Take the diagonal embedding using the given finitely presented overgroup and this auxiliary factor.
This finishes the assertions without any decision of the torsion-free rank hypothesis.

## Current assessment

[Selected decision](#decision-reviewed-two-entries)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-02T05:48 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact nonpositive logarithms at fixed complexity with the same conjugate in two entries, controlled infinite losses, the separate single-term versions allowing torsion, and the density results in finite presentations. |
| argument | [Argument](#argument) | Exact interval correction on the same pair by a cyclic shift and an HNN extension, compatibility of the two characters, the laws on repeated markings and the passage to finite presentations. |
| dependency | [C3030](Yin_C_A3030_v1.md#statement) | One-entry approximation, injective infinite loss, pair construction and recursive list before final embedding. |
| dependency | [C3027](Yin_C_A3027_v1.md#decision-reviewed-interval) | The scalar interval, solvable sign character and free pair version. |
| dependency | [C3017](Yin_C_A3017_v1.md#decision-reviewed-moving-term) | Single-term encodings with their trace and logarithm formulas and sparse elimination. |
| dependency | [C3020](Yin_C_A3020_v1.md#decision-reviewed-value-range) | The free-pair retraction and the HNN extension giving the reversing letter. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | The HNN normal form and the tree argument controlling torsion. |
| dependency | [Chi14](../audits/literature/Chi14/readme.md#yin) | Theorem 2.2 at the same scope as in C3030. |

### Decision reviewed-two-entries

| Field | Value |
| --- | --- |
| date | 2027-01-02T05:54 |
| status | proved |
| reason | R3025 checks the correction on a common conjugate, both characters, repetition of the marked laws and the ambient groups. I have clarified the description of the last auxiliary group as finitely presented. Its HNN base has infinite index, and the argument uses no finite-index assertion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact nonpositive logarithms at fixed complexity with the same conjugate in two entries, controlled infinite losses, the separate single-term versions allowing torsion, and the density results in finite presentations. |
| argument | [Argument](#argument) | Exact interval correction on the same pair by a cyclic shift and an HNN extension, compatibility of the two characters, the laws on repeated markings and the passage to finite presentations. |
| dependency | [C3030](Yin_C_A3030_v1.md#decision-reviewed-one-entry-precision) | One-entry approximation, injective infinite loss, pair construction and recursive list before final embedding. |
| dependency | [C3027](Yin_C_A3027_v1.md#decision-reviewed-interval) | The scalar interval, solvable sign character and free pair version. |
| dependency | [C3017](Yin_C_A3017_v1.md#decision-reviewed-moving-term) | Single-term encodings with their trace and logarithm formulas and sparse elimination. |
| dependency | [C3020](Yin_C_A3020_v1.md#decision-reviewed-value-range) | The free-pair retraction and the HNN extension giving the reversing letter. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | The HNN normal form and the tree argument controlling torsion. |
| dependency | [Chi14](../audits/literature/Chi14/readme.md#yin) | Theorem 2.2 at the same scope as in C3030. |
| review | [R3025](../audits/reviews/Yin_R_A3025_v1.md#finding) | Independent review of the complete statement and argument including the inverse and tail guarantees, the two additional outputs and the finite presentation scope. |
