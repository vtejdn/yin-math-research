---
author: Yin
---

# Independent review of the coefficient determinant inequality with vanishing on units

## Finding

At 2026-12-14T15:29 UTC I independently reviewed for Yin the whole [C621 v2 candidate](../../claims/Yin_C_A0621_v2.md#decision-initial) of 2026-12-14T15:26 UTC.
The unfiltered Git blob was `c8b6aa6772b71ee08c66b31e8334792ee988cd4a`.
I worked in a separate agent context and participated in neither the original proof nor its repair.
I received the locator, hash and scope, including the request to check the counterexample in v2, without development dialogue or author defenses.
The candidate itself describes the earlier objection.
I checked v2 against the v1 statement and the mathematical inputs and formed my conclusions before reading [R571](Yin_R_A0571_v1.md#finding), the supporting project findings and a format example.

The proof establishes (2) in both stated cases under (1), and the descent in case 2 for every allowed choice of lifts under (U) alone with the remaining crossed product hypotheses.
The example refutes the unrestricted descent in v1.
The argument gives no bound on the size of the descended matrix and leaves arbitrary well-ordered supports in a dense real subgroup outside case 2.
This is a coefficient calculation, with no conclusion on completion of [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

### The change in hypotheses

In the untwisted rational example the original lifts give the ordinary leading coefficient and hence a well-defined homomorphism after taking the 2-adic order.
The single term of \(D\) has value \(-1\) and must survive any truncation preserving fullness.
For the allowed new lift \(u=t/2\), the nonzero entries permitted by (3) are \(u^{a+1+b}\) with \(a,b\in\mathbb Z\).
Degree zero forces this power to equal one.
In every size, invertibility of a zero-one matrix over \(\mathbb Q\) forces its ordinary determinant to be a nonzero integer, excluding a negative value.
Here \(1/2\) is a unit with nonzero value.

Under (1), applying the scalar inequality to each unit and its inverse gives (U).
Under (U), a change of lift by a unit leaves the leading value unchanged and every multiplication factor has value zero.
The bi-order makes the pair of least terms the unique contribution in least degree.
Invariance under conjugation now makes \(\widehat v\) additive on products, so it factors through the abelianization required by the determinant.
The same argument works on a subgroup \(H\).
In particular, for a unit of \(S((H))\) the first coefficient times the transformed first coefficient of its inverse times the multiplication factor is one.
This gives a right inverse in \(S\), necessarily the two-sided inverse in \(F\).
Thus (U) holds on all inner units, including those used in further changes of lifts.

### Series and the finite sections

For well-ordered positive \(T\), use the ordinary complex series inverse \(Y=(1-\sum_{t\in T}t)^{-1}\).
It has least term one, and for \(h>e\) the coefficient \(Y_h=\sum_{t\in T}Y_{t^{-1}h}\) uses finitely many nonzero terms at earlier degrees.
Induction on the support gives positive integers there.
Induction on the length cutoff then bounds the number of words of length at most that cutoff at \(h\) by \(Y_h\), including zero coefficients and the empty word.
Thus the monoid is well ordered as a subset of the support and only finitely many words occur at each degree.
Twisting preserves their degrees, so both products verifying the geometric inverse are legitimate.
For supports finite below, a nonempty positive support has a positive minimum, bounding the length of words below any fixed bound and leaving finitely many choices of letters.
Shifting by the least degree handles arbitrary nonzero inputs.
Elimination over this division subring gives the same pivots in the larger ring.
In (4), after removing \(U_0\) the constant matrix is the identity and stays so on the remaining coordinates after each pivot, proving invertibility and the value formula.

In the cyclic case normalization by \(u\) costs zero.
For a pivot \(p\) of minimum order, both \(a p^{-1}\) and \(p^{-1}a\) have nonnegative order for every remaining entry \(a\).
Clearing on the respective sides therefore preserves the power series ring in both directions.
Fullness permits all \(k\) pivots, and factoring out their orders leaves invertible power series factors whose reductions are invertible.
This proves (5) and gives (6) by (4).

For \(j\ge i\), the right-coordinate block from level \(i\) to \(j\) for coefficient matrices \(A_s\) is \(u^{-j}A_{j-i}u^j\).
Degrees cannot decrease after normalization, so discarding levels at least \(n\) respects composition.
The middle map in (5) sends \((i,h)\) in component \(i\) to \((i,h+m_i)\) for \(0\le h<n-m_i\), giving exactly the rank and the two restrictions in (7).
For \(n>b\), each restricted side has \(k(n-b)\) coordinates in complete levels and \(\sum_i(b-m_i)\) boundary coordinates.
Restricting the boundary columns on the left to the first \(b\) levels gives columns of an invertible section, so one can select a square invertible row restriction there.
Restricting the boundary rows on the right to the last \(b\) levels gives rows of an invertible section, so one can select a square invertible column restriction there.
Moving the final section by \(n-b\) applies \(\alpha^{-(n-b)}\) to the fixed section, preserving invertibility and the value of the same relative minor by invariance on the pivots.
Both square restrictions are block lower triangular with the stated complete diagonal blocks, including the cases of no boundary coordinates or \(b=0\).
The intervening permutation has value zero since \(v(-1)=0\).
These choices restrict the outer rows and columns of the original section itself, so their product with the permutation gives an actual full minor over \(S\).
Its value in (8) has slope \(\widehat\nu(D)\) and constant boundary contributions independent of \(n\).
A negative slope gives a negative minor for sufficiently large \(n\), contradicting (1) when imposed.

### Iteration, truncation and the chosen lifts

At a successor stage the occupied convex cosets and their fibers determine well-ordering in both directions by successive choice of minima.
Normality in the successor gives the quotient multiplication, and conjugation preserves the inner order and value with homogeneous unit factors.
Consequently the inner inequality supplies exactly (1) for the next cyclic step.
At a limit stage finitely many least degrees for \(D,D^{-1}\) lie in one earlier subgroup \(H\).
All other degrees outside \(H\) in these matrices exceed every element of \(H\).
Multiplication on either side by an element of \(H\) preserves that last property, as does multiplication by another degree above \(H\).
Restriction preserves both inverse identities without normality in the union.
The error \(D_H^{-1}(D-D_H)\) has strictly positive degrees, so (4) identifies the values and the earlier result applies.
The trivial group starts the induction.

In case 2 the stated cutoff makes every surviving product in \(D^{-1}(P-D)\) strictly positive in degree, giving the same fullness and value by (4).
For any such finite \(P\), the retained degrees generate a finitely generated torsion-free abelian group \(A\).
If \(A=0\), \(P\) already has the required entries with the identity words.
Otherwise the support bound by a translate of a finitely generated positive monoid survives multiplication and inversion by factoring the least terms.
For an addition with cancellation, start at the smaller minimum and include any positive difference of minima among the generators.
If the new minimum is higher by \(a>0\), the first partial sum reaching \(a\) lies in \([a,a+M]\) for the largest generator \(M\).
There are finitely many monoid elements in this interval, so adjoining their positive excesses over \(a\) gives the bound at the new origin.
Zero sums require no support bound, and zero gaps or singleton monoids require no new generators.

One rational approximation to the real character preserves the finitely many strict signs used in the entire elimination.
Primitive rescaling and a splitting give a first basis coordinate, with any primitive coordinate available for an empty list.
The kernel is finitely generated as a direct summand and torsion-free.
Completing the basis gives the lexicographic order with a finite chain of convex tails.
Each intermediate support remains well ordered with its original least degree, and both inverse identities and the other scalar operations use the same finite coefficient sums.
The pivots and their leading values thus survive the order change, proving (2) by case 1.

For descent, choose a lift of each basis element as a word in the prescribed lifts and their inverses, possible because their degrees generate \(A\).
Each cyclic step uses (8) with the inherited unit condition, without requiring an inequality on the inner ring.
The normalization and the two coordinate powers multiply a slice at one quotient degree on the left and right by words in those lifts.
Translation is injective on the remaining labels, so the slice stays finite and distinct terms never combine.
At the last step a nonzero entry retains exactly one term of \(P\), with both outside factors in the prescribed group.
This proves (3) for every allowed prior finite truncation as well.

### Source scope

I accept the ordinary complex Malcev–Neumann theorem at the [recorded inspection of Cohn, Theorem 4.1](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification).
The coefficient recursion above uses that theorem and avoids the separate proof issue identified in [C526](../../claims/Yin_C_A0526_v1.md#source-checks).
I checked and accept Cohn's division-ring determinant conventions and Hungerford's decomposition into cyclic groups at the pages below.
The exception for the abelianization of \(\mathrm{GL}_2(\mathbb F_2)\) has no effect on the determinant identities used here.
I checked Oki's statement for the comparison with (5), where the discrete valuation is the order in \(u\) and the additional leading value plays no role in the factorization.
I found no unresolved source or attribution issue for these uses.
I did not re-audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A0621_v2.md#decision-initial) | The open decision of 2026-12-14T15:26 UTC and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0621_v2.md#statement) | Both classes in (2) under (1), crossed series, truncations and descent (3) under (U) for arbitrary permitted lifts. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A0621_v2.md#argument) | Whole proof including the v1 counterexample, (4)–(8), the two boundary minors, transfinite iteration, recentering, change of order and descent. |
| [Finding](#finding) | [C517 v1](../../claims/Yin_C_A0517_v1.md#statement) | Ordered supports, finite coefficient sums and determinant conventions, also inspected in [R460](Yin_R_A0460_v1.md#finding). |
| [Finding](#finding) | [C526 v1](../../claims/Yin_C_A0526_v1.md#reduction-of-series-modulo-a-submodule) | Support of the positive monoid as in [R469](Yin_R_A0469_v1.md#finding), with word multiplicities checked above. |
| [Finding](#finding) | [DR97 U005](../literature/DR97/Yin_U005.md#malcev-neumann-foundation-and-optional-free-field-identification) | Coh06b, Section 4, Theorem 4.1, p. 9 for commutative coefficients and a two-sided order. |
| [Finding](#finding) | [Coh06](../../literature/pdf/Coh06.pdf#page=518) | Cambridge 2006, Section 7.10, p. 494 and pp. xvi–xvii for the determinant, elementary operations and signs over division rings. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=102) | Theorem II.2.1, p. 76 for the degree group and the split character kernel. |
| [Finding](#finding) | [Oki23](../../literature/pdf/Oki23.pdf#page=18) | Proposition 3.8, p. 18 of arXiv:1907.04512v2, comparison with the locally proved existence in (5). |
| [Finding](#finding) | [C514 v1](../../claims/Yin_C_A0514_v1.md#orders-of-the-degrees) | Preservation of finitely many strict signs by a primitive character as in [R457](Yin_R_A0457_v1.md#finding). |
| [Finding](#finding) | [C621 v1](../../claims/Yin_C_A0621_v1.md#statement) | The unrestricted descent in the statement of blob `43f42bb9d21ab0ece5fd555ae9c8c9cbab5c411b`, tested against the example in v2 and compared with [R571](Yin_R_A0571_v1.md#finding). |
