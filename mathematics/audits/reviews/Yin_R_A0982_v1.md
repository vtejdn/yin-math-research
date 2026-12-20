---
author: Yin
---

# Rank extension and the universal complete regular ring over an arbitrary field extension

## Finding

At 2026-12-20T20:30 UTC I completed an initial independent review for Yin of the entire [statement](../../claims/Yin_C_A1023_v1.md#statement) and [argument](../../claims/Yin_C_A1023_v1.md#argument) in the [revision registered at 2026-12-20T20:26 UTC](../../claims/Yin_C_A1023_v1.md#decision-initial).
I worked as a separate agent in isolation and took no part in proof development.
I read the claim, its mathematical inputs and the relevant [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) without development dialogue, author defenses or prior findings on this claim.
After forming my findings I compared the earlier reviews of C1020, C1021 and C982 at the uses below.
I checked the required argument in C1022 directly while its initial decision was open and confirmed that the later assessment retained that argument.

**Mathematical conclusion.**
The proof establishes (1)–(3), including uniqueness among all normalized Sylvester matrix ranks and the mapping and generation properties for arbitrary complete faithful regular targets.
I found no unresolved mathematical step in this revision.
The conclusion that the tensor product itself is dense in the resulting ring is asserted for non-discrete \(E\).
This review concerns the algebraic extension result alone and makes no decision about Task completion.

### One generator and the maps to complete rings

The minimal tensor length argument in C1021 works for any extension because normalizing the first coefficient by a finite sum of two-sided multiples leaves it nonzero, and commutators with \(E\) then have smaller length.
Thus every normalized rank on this simple ring is faithful, since its null ideal is proper.
C1021 covers all finite extensions, including inseparable ones, with the original rank on \(E\) by division by the field degree.
For \(K(t)\), [C1020](../../claims/Yin_C_A1020_v1.md#finite-matching-and-localization) gives uniqueness on the central localization since every nonzero scalar polynomial is a unit there.

For non-discrete \(E\), C1022 applies to that very rank and identifies the embedded \(K(t)\) as the center of the simple regular completion.
I checked in particular that the specialization bound uses greatestness on polynomials after clearing scalar denominators, and that arbitrary tests over \(K(\lambda)\) lift because \(\lambda\) is algebraic.
The filtered evaluation argument gives closed sublevels, so the scalar bound gives a closed set with singleton fibers away from the zeros of the chosen denominator.
The monic common divisor over the rational function field then has just one irreducible factor, whose separable part is linear by specialization.
Interpolation over infinite \(K\) or Frobenius equivariance over finite \(K\) descends the resulting \(q\)-th power to \(K(t)\).
After the central idempotent test gives a field center, a central difference of rank less than one vanishes.
The rank-preserving Jordan substitution detects the highest nonconstant coefficient over \(K(t^q)\) on its own superdiagonal.
Interpolation on \(K^q\) in the infinite case and perfection in the finite case give the required root in \(K(t)\).
This step needs no assumption that the ground field is perfect.

For discrete \(E=M_b(D)\), localizing \(M_b(D[t])\) at the nonzero central polynomials embeds \(A_{K(t)}\) in \(M_b(D(t))\) by clearing denominators in the series ring.
In the common multiple calculation the source dimension \(2(m+1)\) exceeds \(m+h+1\) for \(m\ge h\), and the domain property forces both multipliers of a nontrivial relation to be nonzero.
A nonzero left fraction \(f^{-1}a\) has inverse \(a^{-1}f\).
Taking a common left multiple of the entry denominators gives a single denominator for the matrix.
In the product calculation this gives \((uI_b)X=V(gI_b)\), so \(X(gI_b)^{-1}=(uI_b)^{-1}V\) in every image where the denominators are units.
Equality and addition use the same common left multiple without moving coefficients past one another.
For a central fraction, the functional applied to \(fz=a\) passes through each Laurent coefficient of \(z\) since it lies in \(K\).
The resulting denominator is nonzero even for \(D\) of infinite dimension over \(K\).
Thus the center is \(K(t)\), and normalized division ring rank has positive minimum \(1/b\) on nonzero elements, giving completeness.

Each \(fI_b\) for \(f\ne0\) has rank one as an element by restriction from this matrix ring.
In any faithful regular target an inner inverse \(y\) of a full rank \(x\) gives idempotents \(xy,yx\) of rank one, with zero complementary ranks.
Thus both are identities, so the fraction formulas define a forced extension agreeing on central fractions.
For every constructed simple complete regular ring, [uniqueness on its matrix sizes](../../claims/Yin_C_A1020_v1.md#subspaces-over-the-coefficient-ring) applies to the pullback by **any** unital map.
In particular even a competing extension to the target is isometric and continuous.
The resulting image is complete and hence closed, and a unit in the target lying in that image comes from a full rank element and hence a unit in the source.
Minimality follows from equality in the finite case, density in the completion case and the forced inverses in the fraction case.

### Successive fields

Tensoring \(A_F\hookrightarrow B=B_F(E)\) over \(F\) with \(L\) gives the claimed inclusion of \(A_L\) in \(C=B\otimes_F L\).
The ranks of \(B\) and an arbitrary competitor \(\sigma\) on \(A_L\) agree on all matrices over \(A_F\).
C982 applies to these two unital maps even when \(A_F\) lacks inner inverses.
Its projected equations give an extension on the ring coproduct without requiring a regular realization of \(\sigma\).
For this rank a change of matrix representatives in the quotient by the null ideal has rank at most the sum of the entry ranks, hence zero.
The induced rank is faithful and preserves both pullbacks.

In that quotient, fixing the image \(\ell\) of any element of \(L\), the rank of the change in the commutator with \(\ell\) is at most twice the rank of the change in \(B\).
Thus the simultaneous commutant pulled back to \(B\) is closed.
It contains \(A_F\) and is closed under inversion of its members invertible in \(B\).
Generation is invoked with target \(B\) itself, so the quotient needs neither regularity nor completeness.
The maps of \(B\) and \(L\) agree on \(F\) and commute, giving the tensor map.
On \(A_L\) it agrees with the coproduct map on both \(E\) and \(L\), hence pulls the rank back to \(\sigma\).
Uniqueness on \(C\) now forces \(\sigma\).

In a prescribed complete regular target the same commutant argument applies to the extension from \(A_F\) to \(B\).
It requires only commutation with the image of \(L\) inside the generated image.
Any two extensions agree first on \(B\), then on \(C\), then on \(B_L(B)\).
Any closed subring stable under available inverses containing the original image contains these successive images in the same order.
For non-discrete \(E\), its isometric inclusion preserves non-discreteness at the next step, and the rank of each tensor error \((b_i-a_i)\otimes u_i\) is at most the rank of \(b_i-a_i\).
This proves density for any finite list of successive generators.

### Directed union, center and towers

Every finite matrix and every instance of the rank axioms lie in one finitely generated stage.
The stage maps are isometric embeddings and compose because the two composites agree on the smaller tensor product and extension is unique.
Every matrix in the union admits an inner inverse at a stage.
The three-term defect bound in C1021 passes approximate inversion to the completion, and its corrections have summable ranks since each new defect has at most half the preceding rank.
This proves regularity, with faithfulness from the metric.

Each scalar commutes with every stage in a common larger stage and hence with the completion.
Take \(z\) central in the completion and \(0<\epsilon<1/40\).
If a stage element \(v\) has distance less than \(\epsilon\) from \(z\), every commutator of \(v\) there has rank less than \(2\epsilon\).
At a non-discrete stage, approximating that one element within \(\epsilon/10\) in a unital matrix algebra over its center costs at most \(2\epsilon/10\) in each commutator.
The scalar estimate of C1022 therefore costs at most \((0.1+4\cdot 2.2)\epsilon<10\epsilon\) in total.
In \(M_n(D)\), the projection onto the \(u_i\) along the \(vu_i\) and the complement has commutator sending \(u_i\) to \(vu_i\) up to sign, giving \(m/n<2\epsilon\).
When \(n=1\) any nonzero commutator would have rank one.
Otherwise the complement has dimension greater than \(n/2\), hence at least two.
A vector and its compressed image independent there would extend the family of pairs.
Preserving all right lines gives equal diagonal entries \(d\) and testing \(e_i+e_j a\) gives \(da=ad\) for every \(a\in D\).
After subtracting this central scalar the complement block is zero, so the other rows and columns cost at most \(4m/n<8\epsilon\).
These estimates are independent of the stage.
The distance from \(z\) to \(F\) is therefore at most \(11\epsilon\) for arbitrarily small \(\epsilon\), and distinct scalars have distance one.
This gives exactly \(F\) as center and the complete faithful regular ring is simple by BS24.

The extensions to the stages agree by uniqueness and give an isometry on the union, extending continuously into the complete target.
The completed source is now known to be simple, so every competing unital map is continuous by rank uniqueness.
Closedness and stability under inversion hold as above, and generation follows by containing each stage image and its limit points.
In the non-discrete case each stage is already approximated by its tensor product.
Applying the successive field argument to the resulting rings for arbitrary fields gives two universal extensions of \(A_L\).
Their comparison maps compose to the identity by uniqueness over \(A_L\), which also proves consistency along longer towers.

### Source coverage

I used the recorded source inspections and the unchanged coverage of [R979](Yin_R_A0979_v1.md#finding), [R980](Yin_R_A0980_v1.md#finding) and [R940](Yin_R_A0940_v1.md#finding) for the corresponding earlier claims.
The [rectangular rank axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) give the entry, product and orthogonal idempotent bounds.
In [BS24, arXiv v3](../literature/BS24/Yin_U001.md#bs24-u001), Remark 3.6, Theorem 4.4 and its following paragraph, and Remark 4.5 apply because the regular ring has a faithful complete element rank and field center.
Definition 8.2 and Theorem 9.5 provide the required matrix approximation of a single element in the non-discrete case.
I also checked the recorded uses of [JL20, Proposition 5.9](../literature/JL20/readme.md#the-extension-question) in C1020 and the [Noetherianity](../../claims/Yin_C_F0091_v1.md#reuse-and-accepted-source-inputs) and [Krull intersection](../../claims/Yin_C_A0541_v1.md#uniform-separation-of-two-ranks-by-equations) inputs of C1022.
JL21, arXiv v2, §9.2 supplies the comparison with an existing construction of ranks over field extensions.
The uniqueness argument here is independent of that comparison.
I found no outstanding source issue at these uses.
I did not re-audit the original external proofs or assess historical priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1023_v1.md#statement) | All fields, all normalized matrix ranks, complete faithful regular targets, center, generation, tower and non-discrete density assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1023_v1.md#argument) | Whole proof, including fractions, the arbitrary competitor, stage embeddings, regularity, uniform center estimates and universal maps. |
| [Finding](#finding) | [C1020](../../claims/Yin_C_A1020_v1.md#central-restriction) | Unique rank on the rational extension and greatestness for specialization. |
| [Finding](#finding) | [C1020 coefficient rings](../../claims/Yin_C_A1020_v1.md#subspaces-over-the-coefficient-ring) | Inner inverses for matrices and uniqueness for simple complete regular sources. |
| [Finding](#finding) | [C1021](../../claims/Yin_C_A1021_v1.md#statement) | Finite extensions and regularity for the non-discrete rational completion. |
| [Finding](#finding) | [C1021 tensor products](../../claims/Yin_C_A1021_v1.md#scalar-extension-and-completeness) | Simplicity over any field extension and finite rank normalization. |
| [Finding](#finding) | [C1021 corrections](../../claims/Yin_C_A1021_v1.md#correcting-small-defects) | Regularity of the completion of the directed union. |
| [Finding](#finding) | [C1022](../../claims/Yin_C_A1022_v1.md#center-of-the-completion) | Simplicity and the precise rational center for the non-discrete step, including imperfect fields. |
| [Finding](#finding) | [C1022 scalar estimate](../../claims/Yin_C_A1022_v1.md#small-commutators-give-a-scalar) | Single-element approximation and the uniform bound in non-discrete stages. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#the-extension) | Existence of a common rank on a coproduct over an arbitrary base with matching matrix ranks. |
| [Finding](#finding) | [BS24](../literature/BS24/Yin_U001.md#bs24-u001) | Discrete alternative, density, field center and simplicity criteria. |
| [Finding](#finding) | [C778](../../claims/Yin_C_A0778_v1.md#central-variables-and-common-denominators) | Common multiples and left fractions over a division ring with a central indeterminate. |
| [Finding](#finding) | [JL21](../literature/JL21/readme.md#comparison-for-field-extensions) | Construction of extensions as background only. |
