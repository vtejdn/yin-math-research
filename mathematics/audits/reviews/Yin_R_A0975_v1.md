---
author: Yin
---

# Rank discrepancies at prescribed and unrestricted degrees

## Finding

At 2026-12-20T19:52 UTC I independently reviewed for Yin the full [statement](../../claims/Yin_C_A1017_v1.md#statement) and [argument](../../claims/Yin_C_A1017_v1.md#argument) in the [revision registered at 2026-12-20T19:49 UTC](../../claims/Yin_C_A1017_v1.md#decision-initial).
I worked in a separate initial review context and took no part in proof development.
I received the fixed claim, its mathematical inputs, the applicable rules and the [Task contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I saw no development dialogue, defense or earlier review of this claim.
After forming my findings I compared the relevant input coverage in [R940](Yin_R_A0940_v1.md#finding), [R972](Yin_R_A0972_v1.md#finding), [R973](Yin_R_A0973_v1.md#finding) and [R974](Yin_R_A0974_v1.md#finding).

The proof establishes (1) and (2), finite attainment as stated and both sharpness assertions for the polynomial and Laurent conventions.
I found no unresolved mathematical step.
This finding concerns the one-variable rank problem only and gives no Task completion assessment.

### Bounds for an arbitrary matrix

For \(b\le b'\) the last block equation uses \(t\) on the last of exactly \(L\) input blocks, including when \(L=1\).
Projection of the graph onto the first block preserves nullity by C982.
Since the coefficients sum to zero, the width and the common constant nullity in C1015 (4) cancel, leaving the negative signed sum of the chain nullities.
The endomorphism acts on a subprojection of the \(Lb\) inputs by the [quotient construction](../../claims/Yin_C_A0993_v1.md#the-endomorphism-on-the-quotient).
The transcendental part has zero kernel dimension by [C1013 (6)](../../claims/Yin_C_A1013_v1.md#testing-an-abstract-extension) for every degree bound.

The [partition calculation](../../claims/Yin_C_A0991_v1.md#identifying-the-density) applies to \(H=p E^h\) since \(\dim_e H\le h\tau(e)\).
Testing on projections and then on uniform limits of step functions gives \({\rm t}(wp)=\tau(wz(H))\) for \(w\in C\).
In C1014 each matched length-\(j\) chain uses \(j\) copies of \(H\), whereas the companion kernel of C1015 counts \(d_i\) copies of the chain.
This gives the factors \(j\) and \(1/d_i\) in (3) respectively, using C1016 (6).
The finite collection of ranks admits a common countable list by iterated refinement.
Each chain contributes on disjoint equality cuts, and (4) of C1016 gives zero loss on the unmatched remainder.
Testing finite sums on all cuts bounds the total length density by \(LbI\), even for nonorthogonal splittings.

For \(e\le c_i\), the two auxiliary ranks in (4) coincide off \(e\).
On \(e\) the companion of \(e f_i\) at length one has loss one at every matching positive power and zero at coprime powers.
The independent Haar component has zero such losses by [C1007](../../claims/Yin_C_A1007_v1.md#the-largest-loss-of-rank), since its conditional dyadic masses tend to zero.
Thus the increase in nullity is \(\tau(e\sum_jm_{ij})/d_i\).
Each nullity on the original cut domain lies between zero and \(b\tau(e)\), proving the separate bound (4).
In the Laurent case the list has unit constant terms and the companion is invertible.
Translation of the entire exponent interval multiplies by a unit.

Dividing by \(bd_i\) gives both trial constraints.
On a finite truncation, rounding down keeps feasibility and changes the objective in norm by at most \(n^{-1}\sum_{i,j} \|\Delta_{ij}\|\) over those entries.
Exhaustion is valid in trace even with mixed signs since \(\sum_{i,j}j m_{ij}\le LbI\) and \(\|\Delta_{ij}\|\le\sum_a|\lambda_a|\).
For \(b>b'\) transposition with coefficient adjoints reverses products, preserves the base trace rank and takes triangular blocks to triangular blocks after reversing the groups.
Pulling back each rank and adjointing each label preserves the cut tests by C1016 (1).
The variable stays fixed, and the denominator is now the new width \(b'\).

### Realization over the center

Distinct positions for all powers of one irreducible ensure that the factors sharing a position are pairwise coprime.
Bézout and monicity give the successive-power bases, with total length \(h\).
In a balancing step the corrections before the last new vector involve exponents at most \(a-2\) of the long list.
Modulo the retained vectors, the last vector therefore has coefficient \(r+u\) at the omitted vector.
Its inverse there is \(r^\dagger+e-\operatorname{supp}r\) by [central regularity](../../claims/Yin_C_A1013_v1.md#subspaces-and-the-center).
If \(b=0\), then \(w=0\) and \(u=e\), so the omitted vector itself starts the new list.
The sum of squares drops by \(2(a-b-1)>0\), whence the final maximum length is at most \(\lceil h/n\rceil\).

Eliminating the pivots \(-e\) in \(tI-A\) sends each row coordinate \(e_{a,r}\) in the surviving columns to \(t^r e_{a,0}\).
This gives exactly the displayed entries of \(P\), of degree at most \(L\).
The remaining empty lists have zero generators and give isolated identity entries, including the all-empty case.
The original companion equations project bijectively to the last coordinates satisfying the scalar power equations.
All identifications hold on every cut module, so C982 gives equal nullities even when the widths differ.

The projections choosing the first maximizer and the active supports lie in \(Z\) by C1016.
Deleting inactive entries leaves the objective unchanged and preserves both inequalities.
A common denominator \(n\) thus gives a single size on all cuts.
Each scalar block contributes \(\tau(e\Delta_{ij})\), since the width term again cancels.
Additivity over central pieces and division by \(n\) give the asserted finite maximum, even for a family omitting the zero trial.

### Suprema and examples

Including zero in an exhaustion gives increasing nonnegative finite maxima.
The bound \(\sum_i\sup_j|\Delta_{ij}|\le\sum_a|\lambda_a|I\) follows from the sum bound on each rank's terminal densities.
Normality therefore permits passage to the integral of the supremum.
At \(L=1\) the single entries \(1/(d_i j)\) and zero realize all candidates for the largest nonnegative reward per unit degree.
The same bound times \(L\) applies at degree \(L\).
Every finite trial subject only to the per-label bounds eventually fits a finite degree, and every unrestricted matrix has finite exponent span.
Independent choices of one positive maximum or zero per label on finite lists then increase in value to the sum in (1).
The product on each piece has the direct sum of the chosen kernels by Bézout.
Pasting these products gives a single central polynomial, with the unit covering an empty selection.
This also covers the empty common list.
For two ranks the absolute discrepancy is the larger of the two directed suprema.

At the \(L\) distinct nonzero scalars every positive power has reward \(1/L\) at its own label, and the product of the linear factors gives value one.
For the Jordan example the only nonzero rewards are \(1/2\) at lengths \(j\ge2\) at the root one.
A scalar linear test sees only the zero reward at length one.
The pencil with diagonal \(t-1,t-1\), upper entry one and lower entry zero has a unit pivot leaving \(-(t-1)^2\), giving the normalized \(1/4\).

### Source scope

I checked [DDV15](../literature/DDV15/readme.md#yin) against the 27-page author copy.
[Theorems 3.1 and 3.3, pp. 8–10](../../literature/pdf/DDV15--author.pdf#page=8) give the index sum and the inverse problem at exact positive degree, with the latter requiring an infinite field and first partial multiplicity zero at infinity.
[Theorem 3.12, pp. 19–20](../../literature/pdf/DDV15--author.pdf#page=19) uses elementary divisors and both lists of minimal indices.
This supports the comparison.
The construction over \(eZ\) with an upper bound on the degree is proved locally.
I found no missing source input and did not audit the external proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1017_v1.md#statement) | Both rings, all finite real combinations with coefficient sum zero, all degrees, finite attainment and sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1017_v1.md#argument) | Whole proof including both constraints, rectangular normalization, the balanced basis, unit pivots, finite maxima, all limits and examples. |
| [Finding](#finding) | [C1015](../../claims/Yin_C_A1015_v1.md#calculating-the-extension) | Common constant, chain kernel formula, linearization and rank addition on cuts. |
| [Finding](#finding) | [C1015 companion](../../claims/Yin_C_A1015_v1.md#the-value-for-one-chain) | Last-coordinate projection and degree normalization. |
| [Finding](#finding) | [C1016](../../claims/Yin_C_A1016_v1.md#parameters-and-representation) | Losses, terminal masses, generic and companion ranks with fixed tracial base. |
| [Finding](#finding) | [C1016 densities](../../claims/Yin_C_A1016_v1.md#densities-on-the-center) | Projection identity, partition argument and weighted trace in (6). |
| [Finding](#finding) | [C1016 common list](../../claims/Yin_C_A1016_v1.md#convex-structure) | Merging finite collections by first occurrences with zero weights allowed. |
| [Finding](#finding) | [C1014](../../claims/Yin_C_A1014_v1.md#the-summands) | Completed sums, length and multiplicity, equality cuts and companion amplification. |
| [Finding](#finding) | [C1014 factors](../../claims/Yin_C_A1014_v1.md#factoring-on-central-cuts) | Coprimality on common cuts and Bézout identities. |
| [Finding](#finding) | [C982](../../claims/Yin_C_A0982_v1.md#dimension-calculus-on-all-modules) | Additivity and invariance under the finite kernel identifications. |
| [Finding](#finding) | [Sylvester axioms](../literature/JZLA20/Yin_U001.md#rank-and-closures) | Rectangular ranks, products and triangularity in Section 2.4. |
| [Finding](#finding) | [DDV15](../literature/DDV15/readme.md#yin) | Comparison only with the field statements of Theorems 3.1, 3.3 and 3.12. |
