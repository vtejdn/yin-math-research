---
author: Yin
---
# Independent review of the common cyclic coefficient field in C1410

## Finding

At 2026-12-23T12:27 UTC I found the full statement and argument of [C1410 v1 at its initial decision](../../claims/Yin_C_A1410_v1.md#decision-initial) correct.
I reviewed the proposal in isolation as an agent outside its development, with the fixed text, its mathematical prerequisites and applicable rules.
I received no development discussion, defense or prior verdict on this proposal.
I checked the cited results at their uses, relying on the recorded inspection of Bridson and Haefliger and the established prerequisite Claims without reauditing their proofs.
This finding covers C1410, with no Task completion assessment.

The bound on jumps between exponents along the translated geodesic is independent of the commensurating element \(g\).
The threshold for avoiding the short sides may depend on \(g\).
Thus the ball used to bound the index is uniform for each cyclic subgroup.
At an ordinary vertex, distinct lifts of the same incidence have finite common stabilizer by almost malnormality, and different incidences use nonconjugate maximal groups.
This checks the length-three condition on every [finite subtree required by C1409](../../claims/Yin_C_A1356_v1.md#two-trees-and-a-sufficient-condition), including after the attachments.
The auxiliary edge images have finite index and all edge torsion orders divide \(h\).
The argument includes both a single finite vertex and the case of an infinite virtually cyclic vertex with \(E=A\).

I checked the two inductions with the summed matrix trace.
The copied input equations leave an integral rank shift and isolate all selected occurrences in columns over \(U_W\).
The amalgam embeds after further attachments, so both restrictions test the same concave function.
The scale \(qNM\mid b\) makes the embedding injective on \(C_i\) even for negative \(b\), with \(M\mid b/q\).
Together with the powers \(NM\) at other incidences this realizes every earlier insertion at its required level.
The additional finite factor contributes only roots of unity on its spectral summands.

The first quotient detects exactly the nonidentity cosets modulo \(C_i^q\), even with a finite kernel of the line action or an element reversing the translation.
The character projections of \(V_1\) commute with the coefficient functions of \(t^b\), including unbounded ones.
The second quotient gives cycles of length \(u\) and the successive eigenvalue ratio is \(\omega\).
Orbit sums have scalar expectation and miss the trivial pair even for \(u=|b|=1\).
In (10) the regular \(H\)-summand survives deletion of a trivial line, so the chosen eigenvector has orthogonal translates off the cyclic subgroup.
The projection \(p_0\) reduces \(t^b\alpha(c_i^q)\), so compression evaluates the surviving coefficient at \(\omega t^b\).
The standard representation occurs with multiplicity \(a_0\) in the regular representation of \(J\), giving exactly the increment \(a_0/(v|J|)\) on the trivial character of \(V\).
The two enlarged denominators divide \(L_Pv\) and \(L_Pv|J|\) respectively.

For either choice of \(a_0\) the increment is at most \(1/v\).
The bounded orbit sizes and vanishing bad fraction thus give shrinking secants from the left at every \(0<x\le1\).
Their slopes multiplied by \(L_Pa_0\) are integers by (9) and (11).
Taking limits and using consecutive dimensions gives \(L_Pr'_-(x)\in\mathbb Z\).
The bounded left derivatives are nonincreasing and take finitely many values, giving a final affine interval.
On this interval (9) and \(vs\in\mathbb Z\) give \(L_Pv r(1)\in\mathbb Z\).
The character estimate works in every prime characteristic, allowing two coprime values of \(v\).
The final leaves have finite kernels of order \(K!\), which preserves (1).

Evaluation at \(x^N\) preserves Haar measure, and extraction with \(q=1\) gives the claimed equality defining the field.
The rank gap bounds the number of disjoint nonzero indicators.
Divisibility of the rotations and Fourier uniqueness then force every nonzero function to have full support.
For (2), only cosets represented by \(x^{Nj}\) occur in the expansion of \(f(x^N)\) over \(\langle x^{Na}\rangle\).
Right translation extracts each coefficient at \(q=a\) and likewise recovers every coefficient over \(C_i\) at \(q=1\).
Refining both cyclic subgroups to their intersection by (2) gives (3) even for a nonnormal choice of \(C\).
Directness for right cosets follows by taking adjoints in the finite-index column expansion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1410 statement](../../claims/Yin_C_A1410_v1.md#statement) | All group and dimension hypotheses, common denominator, field operations and (1)–(3) for every finite-index cyclic choice. |
| [Finding](#finding) | [C1410 argument](../../claims/Yin_C_A1410_v1.md#argument) | Whole proof through the field and intersection conclusions, including the auxiliary extensions, endpoint and special cases. |
| [Finding](#finding) | [BH99](../literature/BH99/readme.md#yin) | III.Γ.3.6(2) and III.Γ.3.10(1) for the powers and quasiconvexity of the infinite cyclic subgroup. |
| [Finding](#finding) | [C1409 v1](../../claims/Yin_C_A1409_v1.md#decision-reviewed-even-cell-bound) | Factor in (1), part 3 on all auxiliary trees and the normal cyclic subgroup in (4). |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Affiliated coset expansion, matrix supports, subgroup inclusions and (8) for the regular closure. |
| [Finding](#finding) | [C1367 v1](../../claims/Yin_C_A1367_v1.md#decision-reviewed-cyclic-rotations) | Free restriction (4) for arbitrary affiliated matrices and the comparison for a single torsion-free vertex. |
