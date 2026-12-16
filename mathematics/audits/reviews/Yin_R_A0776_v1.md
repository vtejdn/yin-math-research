---
author: Yin
---

# Central projections and nilpotence across a locally indicable quotient

## Finding

At 2026-12-16T19:07 UTC I independently reviewed for Yin the entire [initial claim](../../claims/Yin_C_A0822_v1.md#decision-initial) at Git blob `e9059da5331b1419d75e7da108831a51ce7f03e4`.
I worked in isolation outside proof development, with the fixed mathematics, necessary inputs and review requirements.
I reported my first findings before consulting assessments or prior reviews and received no development discussion or defenses.
The proof establishes (1)–(5), the same-size equivalence and the exact angular threshold under the stated hypotheses.
The bound on scalar nilpotence remains a hypothesis in the reduction to finite abelianization.
This finding covers neither completion of [A0003](../../tasks/Yin_T_A0003_v3.md#contract) nor completion of [A0005](../../tasks/Yin_T_A0005_v1.md#contract).

### Truncation and central ranks

In [C409](../../claims/Yin_C_A0409_v1.md#decision-reviewed-nilpotence-index), normality makes the subgroup expectation of a central element invariant under \(G\).
Trace pairing gives the claimed agreement on \(M_N\), including unnormalized matrix sums.
On a common central cut, successive nonzero products \(p_{i+1}g_i p_i\) can be chosen to keep the entire chain nonzero by weak density.
Orthogonality leaves precisely this chain in the highest nonzero power of the sum.
This proves the lower bound, including unbounded lengths, and the zero element covers length one.
For finite \(b\), the projection gap of C409 applies to the restriction of any full-center character to \(Z\).

The common left multiplier makes \(A_k\) bounded since the product of the new coefficient with its adjoint is at most the identity.
It is a unit in the affiliated ring and acts diagonally on each truncation.
With all \(n+d\) possible output cosets retained, the restricted kernel lies in the global kernel and the restricted range lies in the global closed range.
As in [C775, (8)](../../claims/Yin_C_A0775_v1.md#lifting-compressed-kernels-from-a-coamenable-subgroup), compression multiplies the trace of each global projection by the number of corresponding cosets.
Deleting \(d\) output rows of blocks and undoing the powers of \(t\) therefore proves the scalar limit for rectangular matrices.

For a central cut, polynomial translation on the full input and output spaces gives the lower bound on the limiting normalized rank by [C814, (4)–(5)](../../claims/Yin_C_A0814_v1.md#a-laurent-series-realization).
The weighted sum for the cut and its complement has the scalar limit, so neither bound can be strict.
Superadditivity now bounds every normalized truncation by that limit.
Testing all cuts gives the order inequality in (6).
Evaluating this finite inequality and applying the translation bound again proves (7) without interchanging a character with a limit.
Finite common partitions give the same argument for point ranks and their averages.

### The quotient and its corners

Rank-zero entries give a rank-zero matrix by coordinate embeddings and subadditivity.
The equality of the ranks of \(Y\) and \(Y^*Y\) gives properness in the quotient at every size.
Relative inverses descend by their defining equations, and a full square matrix has both support defects zero.
Each splitting of a nonzero projection in \(A\) increases the number of orthogonal pieces, bounded by \(1/\delta\).
Regularity supplies a projection for every principal subideal, so the final summands generate minimal right ideals.
Grouping isomorphic summands gives the matrix blocks by left multiplication on the right regular module.
Their identities are sums of the chosen orthogonal projections.

In (8) replacing \(a_i,b_i\) by \(g a_i,b_i g^{-1}\) preserves \(b_i a_j\) within the translated block and conjugates \(a_i b_i\) by \(g\).
Orthogonal block identities kill all mixed products.
The orbit identity commutes with \(T\) and remains central under relative inversion by taking the two complementary corners.
An adjusted stabilizer lift commutes with \(e\), and the product of two such lifts times the inverse lift of the product belongs to \(A^\times\).
Compression gives the twisting unit in \(E\).
Terms moving the block vanish after compression, proving surjectivity in (9).

Every term \(C_k u_h^k\) lifts separately in its prescribed degree since the adjustments and \(e\) lift from \(R_N\).
Relations among their images do not affect this calculation.
The block change \(u_h^i C_{j-i}u_h^{j-i}u_h^{-j}\) gives the required conjugation with the sign in [C814, (3)](../../claims/Yin_C_A0814_v1.md#decision-reviewed-rank-comparison).
The normalized rank on the abstract crossed product thus satisfies the cyclic hypothesis.
Taking both ranks equal in C814 gives integrality since every finitely generated subgroup of \(F\) with finite abelianization is trivial.
Bordered elimination subtracts an integral denominator size at every successful inversion.
Faithfulness and the full-rank criterion in the corner therefore make the division closure a division ring.

The two outer factors in each adjoint coordinate lie in \(eTe\), so the resulting matrix subring is closed under adjoints even when the chosen equivalences are not unitary.
For an inner inverse \(y\) of \(x^*x\), properness gives \(x=xyx^*x\).
Hence \(p=xyx^*\) satisfies \(pp^*=p^*\), forcing \(p=p^*=p^2\) and \(pV=xV\).
The initial projection and an inner inverse of \(x\) then give its relative inverse in the subring.
Generation proves that the product exhausts \(V\).
Consequently its central projections are sums of orbit identities, and matching the dimensions of images and kernels in each division ring block gives the asserted equivalence within the original matrix size.
For one character each block size is at most \(b\), so the kernel chain kills every nilpotent by power \(b\).
Characters separate positive central ranks, proving (1).

### Descent and the witness

For finitely generated \(G\), [C420](../../claims/Yin_C_A0420_v1.md#decision-reviewed-central-rank-tests) and [C788](../../claims/Yin_C_A0788_v1.md#decision-reviewed-maximal-ideals) give clopen rank levels and simultaneous local equality for finitely many entries.
The zero ideal of the average of two point ranks is their intersection, with positive ranks at least \(1/(2b)\).
Thus the lift from \(R_N\) of a central projection separates the two prescribed values even after taking its range projection.
For each point where the projection equals one, a finite meet retains this value there and vanishes on the entire zero set by compactness.
A finite join then gives one throughout the one set and zero elsewhere.
These operations descend by supports and complements, yielding the original projection.
Conversely an invariant subgroup projection commutes with every group unitary.
The clopen partition for the two product equations now has all its projections in \(R_N\), so summing the cut representatives preserves both equations.

Finite expressions put any given projection over \(R_{G_0}\) for a finitely generated \(G_0\) with \(\iota(R_{G_0})\le b\), and \(G_0/(N\cap G_0)\) embeds in \(Q\).
The dimension assertions follow by mutual factorization on each central cut and [C409, (7)](../../claims/Yin_C_A0409_v1.md#central-supports-and-dimension-differences), with the reverse inclusions supplied by subgroup matrices.
For (3) the central rank levels of \(G_0\) already lie in \(D_G\) under the hypothesis on \(N\).
At level \(k/l>0\), the multiplier of C420 gives initial projection \(pI_k\) and the same range as the \(l\) copies.
The complementary identity makes the Gram matrix a unit in \(U_{G_0}\), hence in \(U_G\).
[C132](../../claims/Yin_C_A0132_v1.md#argument) applies to its inverse over \(D_G\).
Only centrality in \(M_{G_0}\) is needed.
Summing the diagonal supports and using the scalar inverse formula closes \(R_{G_0}\cap D_G\) under relative inversion.

The join of two finitely generated subgroups with finite abelianization still has finite abelianization because its abelianization is the sum of their finite images.
For a finitely generated subgroup of the quotient with finite abelianization, the spanning relators of [C815](../../claims/Yin_C_A0815_v1.md#finitely-many-comparisons-on-words) have lifted values in a single member of the family.
Adjoining the lifts of the generators kills the rationalized abelianization, so the lifts themselves belong to the union.
This proves local indicability of the quotient and gives (4) by directedness.
The central projection supplied by C420 belongs to one actual \(R_P\), and \(D_J\subseteq D_G\) excludes that very projection for all intermediate \(J\).
For finitely generated \(J\), [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) gives a fraction pair and finite-rank tuple for this element.
Clearing the two outer tensor factors simultaneously and negating the finite-rank operators from the generator relations gives the sign \(sP_e b-aP_e t\) of A0003.
In [C174](../../claims/Yin_C_A0174_v1.md#decision-angular-contractivity) a constant lift would imply membership in \(D_J\).
The first varying coefficient bounds the limiting directions by a preimage of a semicircle, and the right half-plane lift attains the limit \(1/2\).

### Source scope

I found no unresolved source dependency.
I checked [Hungerford, II.2.1, p. 76](../../literature/pdf/Hun74.pdf#page=102) in the local 528-page printing.
An infinite finitely generated abelian group has an infinite cyclic summand.
For the direct endomorphism calculation above I also verified the attribution to [Schur's lemma, IX.1.10](../../literature/pdf/Hun74.pdf#page=445) on simple right modules via the opposite ring and the [Wedderburn–Artin decomposition, IX.3.3](../../literature/pdf/Hun74.pdf#page=461) with the [right ideal criterion, IX.3.7 and remarks](../../literature/pdf/Hun74.pdf#page=465).
I accepted these results at statement and applicability depth.
I reused [R350](Yin_R_A0350_v1.md#source-completeness-and-limits) and [R351](Yin_R_A0351_v1.md#nilpotence-index) for general tracial affiliated operations, expectations, matrix dimensions and character spectra, and [R767](Yin_R_A0767_v1.md#finding) for the localization and rational complexity inputs of C814.
I checked the cyclic convention against [JZLA20](../literature/JZLA20/Yin_U001.md#natural-extensions) and the tensor implication of C131 against [JZ19, Proposition 6.1](../literature/JZ19/Yin_U001.md#epic-rank-linearization).
These uses do not include a new audit of the foundational proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0822_v1.md#statement) | All hypotheses and conclusions for arbitrary discrete groups, including unbounded nilpotence indices, same-size equivalence, central projections, dimensions, closure implication and witness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0822_v1.md#argument) | Entire proof from the central estimates through the orbit and stabilizer calculation, patching, removal of finite generation, directed union, unrestricted equation and sharp angular limit, with dependencies at their uses. |
