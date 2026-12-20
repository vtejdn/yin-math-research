---
author: Yin
---

# Uniform affine comparison and compactness of rational solution projections

## Finding

At 2026-12-20T14:38 UTC an isolated agent for Yin independently checked the full [statement](../../claims/Yin_C_A0965_v1.md#statement) and [argument](../../claims/Yin_C_A0965_v1.md#argument) of C965 v1 as [registered at 2026-12-20T14:34 UTC](../../claims/Yin_C_A0965_v1.md#decision-initial).
The reviewer took no part in development and received the fixed claim, its mathematical inputs, the applicable rules and the [Task scope](../../tasks/Yin_T_A0009_v1.md#contract).
The reviewer formed initial findings from the argument and its inputs before consulting the reviews of the dependencies.
No proposer discussion, defense or earlier review of this claim was supplied or consulted.

The proof establishes all stated conclusions for fixed system shapes and templates, using the same varying coefficients in the two evaluations.
Fullness at the limiting tuple is a hypothesis of this comparison theorem.
Checking that hypothesis at a particular tuple and assessing Task completion lie outside this review.

### The two evaluations and scalar normalization

For either product the restriction map \([a_j]\mapsto [a_{j_\ell}]\) is a ring homomorphism into the corresponding subsequence quotient because rank tending to zero persists under restriction.
All prior identities and inverses survive even if more classes become zero.
The [quotient calculation](../../claims/Yin_C_F0477_v1.md#relations) extends to affiliated rings since products have rank bounded by either factor and the initial and final supports have equal summed traces.
For a square matrix of size \(d\), both relative inverse defects have trace \(d-\operatorname{rk}D_j\).
Conversely an inverse modulo the ideal forces rank \(d-o(1)\) by the product bound.
The relative inverse of a zero class represents zero by equality of ranks.

A finite invertible substitution for a full limiting affine pencil remains invertible at all sufficiently late indices, as used in [C963](../../claims/Yin_C_A0963_v1.md#testing-a-scalar-expression).
For the two tracial evaluations, (1) and [C964, (2)](../../claims/Yin_C_A0964_v1.md#pointwise-tests-and-graphs) give vanishing kernel traces.
This uses pointwise tests only, since truncating the letters costs rank controlled by their scalar tails and coefficient changes on the truncations tend to zero in norm.
A free scalar zero forces the polynomial border to factor through \(d\) columns by [C833](../../claims/Yin_C_A0833_v1.md#free-ranks-and-substitutions).
The factorization survives arbitrary affiliated substitution.
After the quotient shears its rank is \(\operatorname{rk}D_j+\operatorname{rk}(a_jD_j^\dagger b_j)+o(1)\), since lifting the inverse shears gives the reverse rank inequality.
The bound \(d\) forces the second term to vanish in the limit.
For nonzero limiting free output the border itself has full limit, so its Schur complement is a unit in each quotient.

The triangular product has upper right inverse block \(D_1^{-1}b_1a_2D_2^{-1}\), and the border for a nonzero output \(h\) has lower right inverse block \(-h^{-1}\).
After dividing a sum by the larger scale, the two ratios have convergent subsequences and the block denominator still has full limit.
Even after cancellation, on the branch of nonzero free outputs [C963](../../claims/Yin_C_A0963_v1.md#returning-to-the-original-letters) gives a positive additional factor and a nonzero limiting free output.
Its repeated pencil and constant transformations satisfy exact matrix identities before inversion.
The transformations and positive scalar sequences have pointwise inverses in the unrestricted products, so the identities apply to the inverse classes even if some actual evaluated pencils are singular.
In particular, convergence of a positive scale to zero never justifies dropping that term in rank.
The two branches, zero and unit, therefore persist through scalar relative inversion.
There are only finitely many expressions and pivot steps, allowing successive extractions for both evaluations together.

### Elimination and limits

For \(A=[B\ C]\) and retained coordinate map \(E\), the actual solution module is the image of \(E(I-A^\dagger A)\).
The same formula computes the projected kernel in the quotient since \(I-A^\dagger A\) fixes every column killed there by \(A\).
For any image matrix \(F\), \(FF^\dagger\) and \(F\) have identical images there.
Two selfadjoint idempotents with this image absorb one another on the left, hence coincide by taking adjoints.

If \(UAV\) is the diagonal reduction, the free coordinate columns of \(V\) generate the kernel of \(A\) in each quotient because all chosen pivots are units there.
This argument needs no division property of the ambient quotients.
For an image column \(c\) with pivot \(p=c_r\), the normalization is \(cp^{-1}\), and a later column \(b\) becomes \(b-cp^{-1}b_r\).
The entries in the normalized column have convergent scale ratios after extraction by maximality, and the regular pivot factor has invertible limiting output.
Later columns retain zeros in earlier pivot rows.
Thus the selected row block is lower unit triangular, and right multiplication by its finite polynomial inverse preserves the image and gives the claimed graph.
Zero and full images yield the constant limiting projections, with possible rank errors tending to zero.

For the combined affine denominator, [C964, (4)](../../claims/Yin_C_A0964_v1.md#an-affine-denominator) applies to both sequences.
Invertibility at \(X\) makes the limiting witness map injective and the full equation surjective.
The approximating relative inverse gives an actual witness on \(\ker((I-D_jD_j^\dagger)V_j)\), of codimension bounded by the final deficiency of the denominator, which tends to zero.
This checks the two rank conditions and the graph replacement used for joint moments.
For projections differing by rank \(o(1)\), \(\|P-Q\|_2^2\le4\operatorname{rk}(P-Q)\), so telescoping products of contractions preserves all fixed joint entry moments.
On the constant sequence, adjoining the limiting graphs controls the cross term \({\rm t}(P_jP)\) as well as both individual traces, giving convergence in trace Hilbert space.
Every sequence of projections at \(X\) thus has a convergent subsequence with the prescribed rational limit.
This proves compactness of the closure in the Hilbert space and identifies every point of that closure.

### Uniformity and source scope

After undoing each fixed permutation, the two original graph projections have the same limits of their input diagonal traces along the extraction, even if the limiting submodule requires different graph coordinates.
The [graph isometry](../../claims/Yin_C_A0837_v1.md#graph-coordinates) identifies these traces with \(r\).
A positive lower bound along a sequence of witnesses to failure of (3) is therefore impossible.
The [C958 comparisons](../../claims/Yin_C_A0958_v1.md#a-uniform-test) now apply at each fixed shape, degree and word length.
Selfadjoint letters can be reused, and for unitary letters the equation \(x_i y=z\) gives the unique \(y=x_i^*z\) with one additional coordinate per application.
This supplies the enlarged affine tests needed for the full adjoint and relative inverse templates.
For general letters (4) uses only scalar relative inverses and the listed operations.
On a common norm ball, polynomial approximation of the regularized inverse for each fixed pencil gives (2) from joint star moments.

I checked the existing source evidence and the matching dependency findings at their actual uses.
[MSY23, Theorem 4.1](../literature/MSY23/Yin_U003.md#conventions-and-dependency-boundary) and [GGOW20, Theorems 1.4 and 1.17](../literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) supply polynomial inner rank and finite witnesses as used in the [review of C833](Yin_R_A0787_v1.md#finding).
The [normalization review](Yin_R_A0921_v1.md#finding) covers finite generation over the finite type polynomial ring and the finite matrix center calculation.
The [pointwise](Yin_R_A0922_v1.md#finding) and [uniform](Yin_R_A0916_v1.md#finding) reviews cover the support, metric and matrix cycle calculations, including [finite trace measure continuity](../literature/FK86/Yin_U001.md#measure-topology-interface).
I accepted these established source inputs at the recorded statement and applicability scope without a fresh audit of the original proofs.
I found no unresolved mathematical or source issue in the inspected uses.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0965_v1.md#statement) | All hypotheses and conclusions, including the alphabet restrictions, bounded moment criterion, simultaneous subsequences, rational limits and compact closure. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0965_v1.md#argument) | Whole proof from the two rank quotients through normalization, elimination, graph convergence and coefficient uniformity. |
| [Finding](#finding) | [C963](../../claims/Yin_C_A0963_v1.md#decision-reviewed-free-normalization) | Eventual fullness, rescaling after cancellation and exact repeated pencil transformations. |
| [Finding](#finding) | [C964](../../claims/Yin_C_A0964_v1.md#pointwise-tests-and-graphs) | Kernel bound for varying pencils, joint graph convergence and the bounded moment criterion. |
| [Finding](#finding) | [C833](../../claims/Yin_C_A0833_v1.md#free-ranks-and-substitutions) | Inner rank of polynomial borders, arbitrary substitutions and finite witnesses. |
| [Finding](#finding) | [C958](../../claims/Yin_C_A0958_v1.md#decision-reviewed-uniform-slopes) | Uniform system comparisons, graph tests and relative inverses at the indicated alphabet scope. |
| [Finding](#finding) | [C_F0477](../../claims/Yin_C_F0477_v1.md#relations) | Quotient operations and rank invariance under invertible classes, with the affiliated extension checked here. |
