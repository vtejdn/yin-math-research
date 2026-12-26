---
author: Yin
---

# Rationality in a free product and the intersection with one factor

## Finding

At 2026-12-26T18:03 UTC I independently checked the complete statement and argument of [Yin_C_A1985_v1](../../claims/Yin_C_A1985_v1.md#decision-initial) for Yin.
I found no gap in the four equivalent conditions, (3)–(6), the dimension and projective module assertions or the transfer arguments.
The finite-rank criterion assumes (6) on the group in question.
The universal deletion problem in [A0003](../../tasks/Yin_T_A0003_v3.md#contract) remains open in this argument.

I worked as an isolated agent outside proof development.
I formed my mathematical judgment from the fixed text, the Task contract and the mathematical inputs before checking the selected dependency decisions and their review coverage.
I received no development discussion, defense or previous finding on this Claim.
I checked each direct application below, taking the established upstream results at their indicated scopes without repeating their full source audits.
The selected reviews of C131 v1 and v2 are self-reviews.
The other six selected Claim reviews are independent, and [the separate L73 finding](Yin_R_A0165_v5.md#finite-index-bordered-pencils-and-rank-cutoffs) covers the coset calculation and both directions of transfer.

### Rank comparison

Every finite rational expression lies over a finitely generated subgroup, since subgroup inclusion preserves supports and reflects invertibility.
The Schur border of a rational realization adds the full size of its denominator to the rank.
For an injective affiliated matrix every initial set of columns has zero kernel, so each leading Gram block is a unit.
The scalar Schur pivots therefore give a rational left inverse for a rational injection.
This also justifies transporting a rational projection through an invertible rational change of coordinates by the displayed compression in the proof.
The two-factor linearization adds one identity coordinate per product split and one per row in the final sum.
The nullity maximum of C1330 gives (7) with the summed matrix trace, so taking residues and then block sums gives precisely \(\mathcal S_J+\mathcal S_H\).

For (8), branching in the factor of size greater than two supplies four incomparable prefixes, even if the other factor has order two.
At the first divergence the two different syllables either remain separate or multiply after inversion to a nonidentity syllable.
Hence the reduced junction still starts and ends in the types opposite the respective enclosed elements.
The four conjugate groups generate their free product, and the product of one nonidentity element from each of the last two generates an infinite cyclic factor free from the first two.
In this subgroup C1980 (2) applies to the adjoint of the conjugated block sum with \(C=0\) on \(k\) coordinates.
Taking adjoints gives the required row map, and undoing the two block changes preserves its attainable rank.

For the stack, \(\operatorname{im}T\subseteq\operatorname{im}(FB)\) and (7) give equality throughout
\[
 \operatorname{rk}T\le\operatorname{rk}(FB)\le\operatorname{rk}B=\operatorname{rk}T.
\]
Faithfulness gives equality of the two images and \(\ker(FB)=\ker B\) on affiliated columns.
Thus \((FB)^*\) maps the image of \(T\) onto the initial support module of \(B\), and multiplication by \(B\) maps that module onto \(\operatorname{im} B\).
This proves that the rational map \(BB^*F^*\) transfers the row construction without requiring rational support projections.

For the interpolation step, put \(S=(I+A_0A_0^*+A_1A_1^*)^{-1/2}\).
It is an affiliated unit and \((SA_i)(SA_i)^*\le I\), so C22 applies without changing either rank function.
The line contains a point with maximal product rank and a possibly different point with invertible square block.
Outside the union of the two countable exceptional sets both hold.
Eliminating \(Z\) removes exactly \(d\) from \(\min(k+d,\operatorname{rk}X+d)\), with no elimination needed for \(d=0\).
For \(C^*\oplus A^*\), the same argument makes the square multiplier \(U\) invertible while preserving rank, so left multiplication by \(U^{-1}\) and taking adjoints give \(\binom{C}{AV}\) of rank \(\min(l,\operatorname{rk}C+\operatorname{rk}A)\).
The kernel of projection of its image to the first block is \(0\oplus AV\ker C\), proving (5).
Successive interpolation of stacks preserves all the earlier maxima for a finite list.
This construction permits rational entries in \(V\).

### Residues and dimensions

When the kernel projection of \(A\) is rational, its rank realizes \([-\operatorname{rk} A]\).
The positive Gram formula applied to \(A\) and to \(A^*\) gives the equivalence with the other two rationality tests.
Conversely, adjoining a witness of the negative residue gives \(T\) of integral nullity \(c\).
Equality of both support dimensions in (5) makes \(V\) an isomorphism from \(\ker T\) onto \(U_G^c\).
For \(y=Tx\), subtracting the kernel column with the same \(V\)-image leaves a solution of the Gram equation with right side \(T^*y\).
On \(\ker T^*\) the formula is zero, proving the claimed range projection also when \(c=0\).
For two factors of order two, the index two infinite cyclic subgroup and L73 give regularity directly.
Thus (4) holds in both cases, with the subgroup criterion following by closure under relative inverses.
Each rational numerical rank has a residue of finite order, so its negative is a nonnegative multiple.

Under the size hypothesis of (5), an injective choice of \(j\) columns in a rational image gives a rational Gram projection and lowers the rank by exactly \(j\) upon compression to its complement.
Together with adding identities this realizes all nonnegative ranks of the stated residues.
For the kernel list, removing \(d\) dimensions by rows surjective on a kernel of size \(h+d\) gives size \(h\).
The next injection into \(\operatorname{im}A\) gives exactly the kernel defined by \((I-FL)(0,y)^{\mathsf T}=0\) for the injective stack \(F\) and its rational left inverse \(L\).
The reverse bound follows from containment and the residue of the defining matrix.
If the endpoint is missing, its rank is irrational and nonnegative multiples of its residue are dense on the circle, giving the stated supremum.
An idempotent and its complement supply opposite residues, and (4) makes the range projection rational with the same image on rational columns.
Between equal-rank rational projections \(p,q\), (5) gives \(qVp\) with supports \(p,q\), whose relative inverse is rational by (4).
Conversely inverse module maps retain their identities over the affiliated ring and force equal ranks.
Taking differences of the resulting nonnegative rank monoid yields the asserted ordered group, since adding a large integer makes any permitted difference nonnegative.

### Graph and transfer

All new variables in the linearization are solved uniquely in order, so the common kernel projects bijectively to the input and has trace \(m\).
Its image on the two distinguished coordinates is the graph with projection in \(M_{m+l}(M_J)\), as follows by taking the left support of \(\binom{I}{Y}\).
C158 v2 applies to the two bounded rows with scalar amalgamation.
For the actual \(Q=s(E_{\mathbb C}(p))\), (7) there gives \(e_1=s(E_J(p))\), and the two-row identity gives \(m=\mathrm t(e_1)-\operatorname{rk}_H(T_2Q)\).
By (4) there, the image of \(\binom{B}{O} e_1\) on affiliated columns over \(J\) is the same graph, since the least dominating projection over \(J\) is already the graph projection.
Thus \(B\) on \(e_1\) is onto and \(O\) vanishes on its kernel there.
This proves feasibility, unique output and \(\nu_J L=\operatorname{rk}_H(T_2Q)\) with constant \(d,e\), including deficient \(Q\).

Using \(L^\dagger d\) as a lift gives part 3, inclusion gives part 4, and (4) returns part 1.
Part 2 gives monotonicity.
Part 3 places the intersection in \(R_J\), while the finite graph of every regular element gives the reverse inclusion under the first residue test of (3).
Conversely, equality of the intersection with \(R_J\) makes the relative inverse of each group-ring matrix over \(J\) rational over \(G\), so (4) gives the required negative residue.
For the cyclic factor the residue monoid is zero by Laurent minors, so part 3 gives both implications of the second test.
Combining these equalities gives exactly the two requirements for \(D_J=R_J\).

On any \(B\), adjoining a witness for the negative residue and then bordering reduces (6) to the integer-rank kernel condition, since projection rationality survives both stabilization and invertible rational coordinate changes.
Conversely, (6) at residue zero gives the kernel condition.
For index \(s\), the coset representation multiplies rank by \(s\) because the trace vector in each diagonal block is a right translate of the original one.
L73 recovers rationality from the represented projection, while the natural subgroup inclusion preserves rank and the intersection formula gives descent.
C132 identifies the product rank with the maximum fiber rank and lifts a rational kernel at such a fiber.
Constant matrices give descent, and passing to a finite-index free abelian subgroup includes finite factors by taking rank zero.
A finite group-ring input in a directed union is already in one stage with unchanged supports.

Finally C1980 (11) applies after outer division by the two denominators of the same solution.
Writing \(V\) for the normalized prescribed space and \(E=\sum_{j=0}^d VX_j\), projecting the first tensor factor onto \(U_B/E\) leaves only \((u+E)\otimes 1=0\), since \(1\in E\).
Thus \(u\) belongs to the domain \(E\) of the reconstruction map.
For its relation matrix \(K_0\) including the first column, \(vK_0=e_1^*\) implies \(e_1^*K_0^\dagger K_0=e_1^*\).
Under (6) the row \(e_1^*K_0^\dagger\) is rational whenever the negative residue occurs.
It preserves the defining relations and the first vector, so the induced linear map fixes the unit and respects the marked right multiplications on the prescribed space.
Applying it to the first tensor factor and multiplying cancels every boundary term and returns \(u\) as a rational element.
C131 v4 supplies one full-row-rank solution for each rational \(u\) on each marking.
This verifies the existential equivalence and the individual sufficiency assertions.
C131 v1 identifies unrestricted deletion with equality of the closures, giving precisely the subgroup condition under (6).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1985 v1 statement](../../claims/Yin_C_A1985_v1.md#statement) | All four characterizations, (3)–(6), dimensions, projectives, transfer and the conditional finite-rank test. |
| [Finding](#finding) | [C1985 v1 argument](../../claims/Yin_C_A1985_v1.md#argument) | Whole proof including (7)–(10), the size exception, simultaneous comparison, both graph directions and the final applications. |
| [Finding](#finding) | [C1980 v1](../../claims/Yin_C_A1980_v1.md#decision-reviewed-free-cyclic-ranks) | Placement in the subgroup with a free cyclic factor, Gram recovery, dimension and projective arguments, and reconstruction from one solution. |
| [Finding](#finding) | [C131 v2](../../claims/Yin_C_A0131_v2.md#decision-division-closure-criterion) | Scalar realizations, block borders and Gram pivots for injective matrices. |
| [Finding](#finding) | [C1330 v1](../../claims/Yin_C_A1330_v1.md#decision-reviewed-faithful-algebras) | Stack linearization with unique auxiliary coordinates and the minimum over scalar projections. |
| [Finding](#finding) | [C22 v1](../../claims/Yin_C_A0022_v1.md#decision-exposed-coefficients) | Generic rank on a complex line for the bounded pencils after clearing. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | Finite graph systems, coordinate images, exact expected supports and the two-row identity on the scalar support. |
| [Finding](#finding) | [C132 v1](../../claims/Yin_C_A0132_v1.md#decision-maximal-fiber) | Maximal fiber rank, ascent at such a fiber and descent for constant matrices. |
| [Finding](#finding) | [C131 v4](../../claims/Yin_C_A0131_v4.md#decision-prescribed-space) | Relation matrix and existence of a full-row-rank witness on each marking. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Finite-rank tensor identity and identification of unrestricted solutions with the regular closure. |
| [Finding](#finding) | [L73 v1](../../ledger/Yin_L_A0073_v1.md#the-finite-index-coefficient-matrices) | Coset embedding, reconstruction, intersection and use of kernel projections in both directions. |
| [Finding](#finding) | [L73 transfer](../../ledger/Yin_L_A0073_v1.md#ascent-and-descent-of-kernel-projections) | Regularity of the group with two factors of order two via its cyclic subgroup. |
