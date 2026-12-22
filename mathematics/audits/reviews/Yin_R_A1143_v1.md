---
author: Yin
---
# Independent review of logarithmic singular values on intervals of unit trace

## Finding

At 2026-12-22T01:18 UTC I found that the [argument of C1192 v1](../../claims/Yin_C_A1192_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1192_v1.md#statement) with the reduction performed by the [pivot algorithm of C1191](../../claims/Yin_C_A1191_v1.md#which-ranks-are-lost).
This covers all choices of minimal pivots and fixed regular representatives in that procedure.
I make no finding about other diagonalizations or Task completion.

I reviewed the mathematics for Yin in a separate agent context and took no part in developing or repairing the proof.
I received the objective, applicable rules and fixed inputs without development dialogue, defenses or prior verdicts.
I checked C1192 at Git blob `6d3069fe181426935c223b1d401ce279ac79bbed` and C1191 at `204d1882f8a8e93eed838360224ed35f67481d35`.
I formed my findings from the statements, proofs and mathematical inputs before reading assessments or prior reviews.
I then checked the [independent finding on C1191](Yin_R_A1142_v1.md#finding) and verified that its subsequent selection preserved the reviewed mathematics.

### Rearrangement and multiplication

Integrating the absolute difference of upper indicators uses only nonnegative integrands, even for infinite first moments.
Nested initial intervals realize equality in the lower bound by the absolute difference of the two tail masses.
This proves the sorting assertion for arbitrary couplings, including lists with ties.
On each unit interval a median minimizes the cost since moving farther to either side encounters at least half the mass on the opposite side.
The intervals are already ordered, so their medians can be ordered as well.

The kernel adds its trace to the logarithmic upper tail precisely below zero.
This contribution cancels at equal rank, also after both rectangular matrices are replaced by their adjoints.
Positive singular laws agree across adjunction by polar decomposition, even though the widths can change.

For bounded \(P\ge I\) the high space of \(M\) meets the low space of \(PM\) trivially, giving the required tail order.
For \(PH^{1/2}\) the same comparison orders the logarithmic tails of \((PHP)^{1/2}\) and \(H^{1/2}\).
Their difference has bounded support since both operators are bounded and bounded below by a positive constant.
The common spectral gap for \(H_s\) makes the differentiated logarithm series uniformly convergent.
Cyclicity reduces its traced derivative to \(2\mathrm t B\).
The square root contributes the factor \(1/2\), so the total cost is \(\mathrm t\log P\).
As \(\epsilon\) decreases to zero, convergence away from the countably many possible atoms suffices for Fatou's inequality.

In (5) the finite upper cutoff on the high space puts its intersection with the low space in both natural domains.
There the closed difference agrees with subtraction, so intersecting further with its kernel gives zero.
Letting the cutoff increase proves the bound at every threshold.
The changes in the truncated factors have vanishing rank, and the product change costs at most their sum.
Thus the order and (4) pass to affiliated inputs without subtracting infinite logarithmic moments.
Applying (4) backwards to the inverse expansion and summing the two parts of the polar logarithm gives (3), including right multiplication by adjunction.

### Pivot centers and the cost of a rank change

For a scalar, finite cost at a median gives integrability and deviation about the mean at most twice that cost.
Conversely C1191 (8) bounds the positive logarithmic moment by the entry moments plus \(h\log h\) for \(h>0\) entries.
The relative inverse exchanges positive and negative moments off the kernel, with the same summed trace convention for rectangles.
This proves pointwise finiteness and gives the zero list when all centers are bounded along \(\omega\).

In the other case C1191 (9) bounds centers of zero classes since their ranks tend to zero.
For a nonzero class of nonnegative value the sign convention \(v=[-m]\) bounds its center above.
Minimal pivots ensure that both elimination coefficients \(ba^{-1}\) and \(a^{-1}c\) have nonnegative value even when \(v(a)<0\).
The permutations and transvections lift with exact inverses regardless of a representative's kernel.
The entries of both multipliers and their inverses therefore have bounded positive logarithmic moments along \(\omega\).
Applying (8) and then (3) costs a bounded amount.

For each entry \(z\) of \(X_j-D_j\), the projection \(z^\dagger z\) has trace tending to zero.
C1191 (10) applies to it with every center defining \(L_j\), using a relative inverse for a center escaping to negative infinity.
There are only finitely many pairs of expressions, so summing the bounds gives \(L_j\operatorname{rk}(X_j-D_j)=O_\omega(1)\).
On the central interval the singular tail and the nullity each change by at most that rank, giving the factor \(4L_j\) in the area estimate.
Outside it the lower tail is controlled by the relative inverse.
In either direction the entry threshold \(L_j-\log h\) in (8) costs at most the scalar deviation plus \(\log h\), even if this threshold is negative, since omitting a zero singular value only decreases the excess.
Empty matrices have zero cost.

Each pivot supplies a scalar law of mass one and each unoccupied column adds one unit of mass at zero.
Sorting the scalar couplings proves the bound for (2).
The integral distance between sorted lists is the sum of their coordinate distances, which yields uniqueness modulo bounded errors.
For polynomial inputs uniform tightness of generators puts them in the valuation ring in the moving case.
C1191 (4) counts precisely the positive pivot values as lost rank, and these give exactly the centers escaping to negative infinity.
The bounded case has no loss.
A sequence of costs tending to infinity would contradict the bound along any nonprincipal ultrafilter on that sequence.

### Source coverage

The [bounded transforms](../../claims/Yin_C_A1077_v1.md#coordinates-on-the-generators) allow joint limits for tight generators, as required for the residue representation in C1191.
I used the recorded [affiliated operations](../literature/Miy26/Yin_U004.md#miy26-u004), [support traces](../literature/MSY23/Yin_U004.md#lemmas-51-55-finite-trace-invertibility-and-stable-finiteness) and [product ranks](../literature/MSY23/Yin_U004.md#lemma-59-a-local-domain-aware-proof) at their finite tracial scope.
I found no unresolved mathematical input.

For attribution I checked [Val73](https://www.mathnet.ru/eng/tvp4387), original Russian edition, theorem (2) on pp. 824–825 and the common quantile calculation following the lemma on p. 825.
Dividing equal positive masses by their common mass and reversing the quantile parameter gives the probability convention there, allowing infinite cost.
The bounded trace logarithm calculation is the positive invertible case of [FK52, pp. 522–524](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) after scaling the trace.
C1192 proves both steps directly.
I did not re-audit the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1192 statement](../../claims/Yin_C_A1192_v1.md#statement) | Uniform equivalence, centers for the pivot procedure of C1191, rank loss and the affiliated coordinate estimate. |
| [Finding](#finding) | [C1192 argument](../../claims/Yin_C_A1192_v1.md#argument) | Whole proof including both limiting steps, lifting the elementary operations, the rank error and sorting. |
| [Finding](#finding) | [C1191 statement](../../claims/Yin_C_A1191_v1.md#statement) | Hypotheses, both alternatives, valuation convention, pivot reduction and polynomial rank count (4). |
| [Finding](#finding) | [C1191 argument](../../claims/Yin_C_A1191_v1.md#argument) | Entry and projection estimates (8)–(10), relative inverses, reduction with signed values and residue ranks. |
