---
author: Yin
---

# Review of simultaneous realizations of rank and trace spaces

## Finding

At 2026-12-29T21:07 UTC I found the full statement and argument of [C2455 v1](../../claims/Yin_C_A2455_v1.md#statement) correct, including the arbitrary-weight probability case.
I performed the initial independent review in a separate agent context outside proof development.
I received the fixed Claim, the Task scope and access to the mathematical inputs, without development dialogue, author defenses or prior findings on the Claim.
I checked the working file with Git blob ID `4a221520efbb8e8426f796fa77b832463045e71e` at the initial assessment.
The conclusion concerns the rank and trace comparison in A0009 v6.
The review covers the stalk data of these realizations only and supplies no completion verdict on the Task.

### Strict order and cardinality

The affine functions in the construction are continuous and real valued.
With the strict cone a nonzero positive function has positive minimum and is an order unit.
Unless a lower and upper bound coincide, the least gap \(d\) between the two lists is positive.
After moving both lists inward by \(d/3\), the negative of the lower maximum and the upper minimum are continuous concave functions.
Edwards therefore gives an affine interpolant with room for an approximation of error less than \(d/3\) in the rational subspace.
Rational constants bound every normalized additive state by the uniform norm.
Strict separation on a finite list survives rational perturbation of the coefficients and constant, so a state outside the image on that list would be negative on a strictly positive element.
Compactness gives simultaneous evaluation and density separates points.
This identifies the pointwise topology by compactness and Hausdorffness.
For \(\kappa:=\max(\aleph_0,w(K))\) there are at most \(\kappa\) finite descriptions by basic opens and rational values.
Their representatives give the asserted density, and the evaluation embedding into a product of lines gives the reverse cardinal bound, with countably many constants already forced even for a singleton.

### One diagram for all fields

Splitting by interpolation gives the stated finite refinements.
For insertion the two weights under block \(i\) sum to \(g_i\), and the coefficients \(Nn_i\) on the first parts recover \(x\).
For a relation the contribution of the part \(h_{ij}\) to \(g_i\) is \(h_{ij}/a_i\), and to \(g_j\) it is \(h_{ij}/b_j\).
The two integer coefficients in that new coordinate agree at \(a_i b_j\).
Omitting zero parts loses no old block.
Every relation, including one created during a kernel elimination, reaches a subsequent stage whose kernel generators are all killed.
This gives injectivity on the limit group, while insertion and directedness give the full ordered image.
Idempotents, their equivalences and the identities for direct sums require only finitely many entries, so the ordered \(K_0\) computation survives each directed union.

Each old basis vector has nonzero positive image in the source limit, hence also under the subgroup inclusion.
At a common target stage one can enforce both the size vector equation and agreement on the preceding finite set of generators.
Equal multiplicities permit a permutation matching copies and their internal coordinates in each target block.
Conjugating the new map thus gives exact agreement on matrices over every field and preserves complex adjoints.
At a countable limit any two earlier finite stages map into a common later finite stage by the specified lifts.
Enumerating the stages and taking successive upper bounds gives a cofinal sequence with the same commutations.
The final union uses at most \(\aleph_1\) stages.
Sequentiality holds for a countable prescribed group, available for metrizable \(K\).

### Simplicity, ranks and traces

Multiplication by matrix units and scalars extracts a primitive idempotent from a nonzero element of an ideal in a finite stage.
For its weight \(g\), the inequality \(Ng\ge 1\) in the limit is witnessed coordinatewise at a later stage.
The idempotent then has nonzero image in every block there, so the ideal contains the unit.
Divisibility of the order unit rules out stabilization at a finite product.
Regularity passes to the union by choosing inner inverses at a finite stage.
Over \(\mathbb C\) the embeddings retain the maximum block norm, so the \(C^*\) identity passes to the completion.
The quotient by a proper closed ideal is injective on the simple union and isometric on each finite stage, hence on the completion.

For a rectangular matrix the rank is the sum of ordinary block ranks multiplied by the primitive weights.
The finite range projections give exactly these coefficients for the amplified trace with unnormalized matrix trace.
Taking minors preserves the ordinary ranks under field inclusions, even when the smaller field is not closed under conjugation.
Every nonzero matrix has positive rank because some block contributes a strictly positive weight.
The primitive idempotents recover the weights from either spectrum.
These tests give continuity in both directions for all finite matrices, and the norm-one bounds on traces give pointwise continuity on the completion by uniform approximation from the union.
Only the restriction of trace rank to the algebraic stages is needed.

### Regular quotients and supports

I checked the splitting and quotient argument of C2413 and the direction of comparison in C2409.
Split images of rectangular matrices give the product inequalities by inclusion and surjection onto a projective image.
Projection onto the lower image of a triangular matrix splits, and its kernel contains the upper diagonal image as a summand.
Conversely isomorphic images give factorizations both ways, so block additivity defines a state on \(K_0\).
Finite idempotent representatives give continuity of the inverse correspondence.
For a full square matrix both products with an inner inverse have complements of rank zero, hence the matrix becomes invertible modulo the ideal of scalars of rank zero.
This gives the rational stalk without any tightness or metric completeness assumption.
In the simple examples faithfulness makes every such ideal zero and each existing comparison the identity.

For the pointwise order on \(C(X,\mathbb R)\), rational bounds imply continuity and real linearity of the states.
Complexification and Riesz representation identify these with tracial states and Radon probabilities in the weak\(^*\) topology.
Inner regularity on open sets makes the complement of the support null even without a countable base.
Thus integrating the nonnegative continuous rank function gives zero precisely when it vanishes on the support.
If a support point lies outside closed \(F\), a nonnegative function separating it from \(F\) represents a positive projective class.
The representing matrix idempotent has every entry in \(I_F\) but positive integrated rank, ruling out descent.
Conversely vanishing on \(I_F\) gives descent entry by entry.
Pushforward from \(F\) identifies the resulting face homeomorphically, including the empty case where the quotient is zero.
Finite atomic probabilities approximate any finite list of integrals by partitioning a finite open cover into Borel pieces of small oscillation.
Hence evaluation on point masses determines every continuous affine function and \(\mu\succeq\nu\) holds exactly when \(\operatorname{supp}\nu\subseteq\operatorname{supp}\mu\).
The forced map is the quotient in this direction.

### Source verification

I found the attributions adequate.
I checked Edwards's separation hypotheses and Goodearl and Handelman's definitions, countable subgroup argument, ordinal construction and Theorem 5.2 in the cited editions.
Theorem 1.5 treats a given field.
The common permutations and the full matrix comparison are justified locally.
Theorem 5.2 supplies the ordered group with unit over the prescribed field.
The separate argument with idempotents verifies the full matrix topology independently of the scalar pseudo-rank convention on p. 654.
I accept the external theorems below at statement and applicability depth without a full review of their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2455 statement](../../claims/Yin_C_A2455_v1.md#statement) | All hypotheses and conclusions, including prescribed groups, stage bounds and both identifications in (2). |
| [Finding](#finding) | [C2455 argument](../../claims/Yin_C_A2455_v1.md#argument) | Entire proof from strict interpolation through simultaneous lifts, ranks, traces, simplicity and support quotients. |
| [Finding](#finding) | [A0009 v6 contract](../../tasks/Yin_T_A0009_v6.md#contract) | Comparison of field realizations, normalized matrix ranks and traces only. |
| [Finding](#finding) | [C2413](../../claims/Yin_C_A2413_v1.md#decision-reviewed-uniform-equations) | Finitely generated summands, inner inverses and the rational stalk on a regular ring. |
| [Finding](#finding) | [C2409](../../claims/Yin_C_A2409_v1.md#decision-reviewed-stalk-criterion) | Vanishing order and comparison maps induced by the original ring. |
| [Finding](#finding) | [GH86](../../literature/pdf/GH86.pdf#page=23) | Theorem 5.2, p. 655, for any field and nonempty compact Hausdorff space, with the unit convention on p. 634. |
| [Finding](#finding) | [Edw67](../../literature/pdf/Edw67.pdf#page=5) | Property (S) and Theorem 4, pp. 125–126, for the continuous concave wedge on any Choquet simplex. |
| [Finding](#finding) | [GH86 construction](../literature/GH86/readme.md#yin) | Lemma 1.4 and Theorem 1.5, pp. 636–637, compared with the field-independent lifts. |
| [Finding](#finding) | [Con90](../literature/Con90/readme.md#yin) | Theorems IV.3.9, VIII.4.6 and VIII.4.8, pp. 111 and 246–247, for real separation, quotients and isometry. |
| [Finding](#finding) | [Mun00](../literature/Mun00/readme.md#yin) | Theorems 26.6, 32.3, 33.1 and 37.3 and §46 for compactness, closed set separation and pointwise topology. |
| [Finding](#finding) | [BHV08](../../literature/pdf/BHV08--draft-2007.pdf#page=322) | Appendix A.3, p. 316 of the 2007 draft, for positive linear functionals on compact Hausdorff spaces. |
