---
author: Yin
---

# Persistence of the binary obstruction in a direct product

## Finding

At 2026-12-27T11:23 UTC an isolated agent acting for Yin independently reviewed the entire [statement](../../claims/Yin_C_A2073_v1.md#statement) and [argument](../../claims/Yin_C_A2073_v1.md#argument) of [C2073 v1 dated 2026-12-27T11:21 UTC](../../claims/Yin_C_A2073_v1.md#decision-initial).
I had no role in the development.
I formed my mathematical findings from the fixed text, the [Task contract](../../tasks/Yin_T_A0003_v3.md#contract) and the necessary mathematical inputs before consulting the selected reviews of the direct dependencies.
I received no earlier verdict on C2073 or development discussion.

**The argument proves the stated obstruction and both assertions about the kernel projection, including the sufficient criterion for a general direct factor.**
The group still contains the binary lamp of order two, so this gives no decision on deletion for torsion-free groups.

### Compression and periodic ranks

The two lamp projections defining a start have denominator two each.
Thus \(16h\) has integral coefficients, and its selfadjointness gives positivity and equality of kernels upon squaring.
A marked endpoint is zero on a kernel vector, and a constant current \(v\) between endpoints must satisfy \((n-q)v=0\).
The resulting dimension is \(\mathbf 1_{\{n=q\}}\) even with a nonzero seam multiplier.
A cell of lengths \(n,n\) contributes one in the sum over positions of the origin, with probability \(2^{-2n-2}\) for its prescribed start and both runs through the next start.
This gives nullity \(1/12\) for \(h\) and rank \(11\) for the twelve copies.
The actual relative inverse gives \(1-h^\dagger h\) in the star-regular closure.

A rational expression for the projection would already be defined over \(J'\times\Lambda\) for a finitely generated subgroup \(J'\le J\), since the decomposition into right cosets of \(J'\times\Lambda\) repeats the same operators, including their supports and actual inverses.
The extra generators fix every tested projection by conjugation.
Hence C2071 applies with exactly the displayed boundary and the diagonal sum of twelve copies of the putative rational projection.
When the two properties are assumed for \(J\), one may retain \(D_J\) for elimination even when the labels are confined to \(J'\).

For the periodic cuts, the marker excludes every nonzero displacement between two of the required heights.
Only one new level enters the join under the shift, and the lamp fixes the projection.
Conjugating by the partial isometries from the initial cylinder leaves a matrix on the coefficient factor tensored with that cylinder.
Its trace rank is multiplied by \(\tau(c_0)\), with no division by the matrix size.
Wrapping changes only a bounded number of columns and therefore costs \(O(1/N)\) after normalization by \(N\tau(c_0)\).
The coefficient matrices are bounded Laurent matrices in one central unitary, so C12 v2 permits avoiding the exceptional fibers at every root of the seam multiplier.
The root decomposition sums \(N/a\) equal ranks.
Elimination over \(D\) preserves the affiliated rank, giving the integer in (2) with the positive jump \(12\).
A countable union of null sets permits fixing one scalar for every pair of lengths before varying \(q\).

### The endpoint calculation

The interior equations use exactly the windows centered at positions \(R,\ldots,q-R-1\) relative to the zero run.
Their overlaps recover the input string uniquely from the path.
For \(n,q\ge4R\) the two endpoint states are disjoint, and the remaining windows see fixed end strips and the same seam.
Thus the remaining equations for fixed \(n\) have no dependence on \(q\).

The descending domain and range chains and the ascending chain from zero each stabilize within \(\dim_D E\) steps, since equality is preserved under the next application of the relation or its inverse.
Projection of paths from zero back to zero onto the penultimate state is onto \(V_l\cap K_0\), with kernel of dimension \(c_l\).
This gives the affine term in (5).
In the quotient of the stable range, every class has a predecessor, and any pair with initial class zero has final class zero since \(T(V_*)=V_*\).
The induced graph is therefore a surjective map from a subspace to the entire finite-dimensional quotient.
It is an automorphism by dimension.
For each \(x\in D_*\) there is a path of every required length, and the differences of possible final states at fixed length \(l\ge l_0\) fill \(V_*\).
From time \(l_0\) onward the states lie in the stable range, so their successive classes are \(Ux,PUx,\ldots,P^{l-l_0}Ux\).
This verifies both directions of (3).
A right-linear section makes the endpoint variables independent coordinates of total dimension \(\dim_D D_*+\dim_D V_*+bn\).
Each solution of (4) has a fiber of dimension \(c_l\) in the full kernel, giving precisely (5).

For fixed \(n\ge q_0\) the bounded rank term must have zero slope off the diagonal by (2) and (5).
The exceptional index belongs to the same tail because \(q_0\) is independent of \(n\).
An invertible submatrix of order \(r+1\) there exists by row and column selection over the division ring.
Including its inverse and \(P^{-1}\) in the list preserves both inverses under one substitution.
On the eventual tail the specialized submatrix has rank at most \(dr<d(r+1)\).
Its determinant is a linear combination of entries of powers of a finite direct sum of tensor powers of the image of \(P\), including the constant summand.
The characteristic polynomial has nonzero constant term, so a zero tail forces a zero at the exceptional index.
This contradicts invertibility for every allowed \(d\).
A zero quotient already makes (4) constant.

### The simultaneous substitution

At each nontrivial free factor, C1125 gives the greatest extension and numerical approximants, including for words with inverses.
Each approximation extends the rank of the whole preceding affiliated algebra by diagonal amplification and division by the new matrix size.
The numerical letters commute with that algebra.
C1003 with identity transports therefore bounds each approximation by the reduced rank, which is the product group rank by vanishing of the expectation of nonidentity free words.
The reverse inequality follows by greatestness.
Order preservation permits comparison with every competing restriction, starting from the unique normalized rank on \(\mathbb C\).
Integrality passes through the same iteration.
Successive approximations of the finite expanded lists suffice since their errors can be chosen after earlier sizes are fixed.
The empty product uses the ordinary rank.
Schur bordering then makes every nonzero scalar in the division closure have integer rank in \((0,1]\), hence an actual inverse there.

For the finite set of invertible pivots, passage to independent generic matrices retains each nonvanishing minor of the chosen approximation after denominators are cleared.
The ordered Laurent monomials have distinct leading exponents under multiplication by a fixed monomial, and the leading coefficient of a product is a nonzero scalar multiple of the product of leading coefficients.
Central localization consequently gives a domain of dimension \(d^2\) over its central fraction field, hence a division algebra, also with the extra independent variables.
The shift and diagonal satisfy the specified commutation factor.
On each cyclic diagonal their monomials give a Fourier basis, including when a factor has size one.
The tensor basis splits the algebra, with the change to generic coordinates invertible separately for every letter over the extended coefficient field.
Elimination before splitting yields blocks of rank \(d\) per pivot after splitting.
The generic normalized ranks are therefore integral, forcing full rank from the error below \(1/2\).
Finitely many nonvanishing conditions can be imposed simultaneously over \(\mathbb C\).

Finally each inverse gate has an invertible polynomial border whenever the previous pivot and the value being inverted are units.
For all matrices of polynomials in the chosen list, sums and products require only repeated triangular combinations of those same pivots.
Greatestness bounds every such border rank after the single substitution.
Subtracting the common normalized pivot size gives the required bound even for matrices chosen later.
In particular zero relations evaluate to zero, giving a well-defined unital homomorphism without any involution assumption.
The finitely many labels of the rational expressions use only finitely many basis letters in each ambient factor.
The coset decomposition transfers ranks of the expressions and of all their polynomial matrices back to the subgroup.

### Inputs and source scope

I checked the selected decisions and the applicable independent findings for [C2071](Yin_R_A2038_v1.md#finding), [C173](Yin_R_A0176_v1.md#two-run-kernel), [C12 v2](Yin_R_A0038_v2.md#whole-proof-finding), [C1125](Yin_R_A1078_v1.md#finding), [C1003](Yin_R_A0961_v1.md#finding), [C1985](Yin_R_A1952_v1.md#finding) and [C833](Yin_R_A0787_v1.md#finding) at the interfaces below.
I used these results within their reviewed scopes without repeating their full upstream audits.
For the introductory comparisons, C1985 (4) applies because eleven copies of \(h\) realize the negative rank residue of \(h\), and [C177 v2](Yin_R_A0176_v2.md#decorated-lamps) applies to the order-two lamp projection.
I checked the attribution against [DM18, Theorem 2.5 and the proof of Theorem 1.7 on pp. 6–7](../../literature/pdf/DM18.pdf#page=7).
Derksen and Makam credit the division algebra theorem to Amitsur and use elimination for divisibility.
The several-factor argument is supplied locally.
I found no missing source input for the stated proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2073 v1 statement](../../claims/Yin_C_A2073_v1.md#statement) | All projections in the binary factor, absence of any complementary matrix, both closure conclusions and the two sufficient properties. |
| [Finding](#finding) | [C2073 v1 argument](../../claims/Yin_C_A2073_v1.md#argument) | Whole proof through (1)–(5), the rank jump, simultaneous substitutions and restriction to arbitrary subgroups. |
| [Finding](#finding) | [C2071 v1](../../claims/Yin_C_A2071_v1.md#decision-reviewed-complementary-ranks) | Necessity under rationality, summed trace, marker cuts and comparison with periodic ranks. |
| [Finding](#finding) | [C173 v1](../../claims/Yin_C_A0173_v1.md#decision-two-run-kernel) | Integral positive square and the signed current kernel on two runs with a seam multiplier. |
| [Finding](#finding) | [C12 v2](../../claims/Yin_C_A0012_v2.md#decision-reviewed-generic-rank) | Almost-everywhere maximum of the rank of a rectangular Laurent matrix with bounded coefficients. |
| [Finding](#finding) | [C1125 v1](../../claims/Yin_C_A1125_v1.md#decision-reviewed-finite-tests) | Greatest extension, integral ranks, order preservation and simultaneous numerical approximations for finite lists. |
| [Finding](#finding) | [C1003 v1](../../claims/Yin_C_A1003_v1.md#decision-reviewed-transports) | Ambient rank comparison for identity loops on the full vertex with normalized numerical substitutions. |
| [Finding](#finding) | [C1985 v1](../../claims/Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Schur rank shift on the finitely generated group containing the labels and the separate free product comparison by (4). |
| [Finding](#finding) | [C833 v1](../../claims/Yin_C_A0833_v1.md#decision-reviewed-free-pair) | Polynomial borders and preservation of the specified inverse gates, using the algebraic construction only. |
| [Finding](#finding) | [C177 v2](../../claims/Yin_C_A0177_v2.md#assertions) | Comparison only with the solvable direct factor in assertion 3. |
| [Finding](#finding) | [DM18](../literature/DM18/readme.md#yin) | Attribution only for the division algebra theorem and the elimination argument for divisibility. |
