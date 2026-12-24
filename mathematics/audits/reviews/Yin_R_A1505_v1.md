---
author: Yin
---
# Logarithmic profiles under the quadratic encoding

## Finding

On 2026-12-24T02:16 UTC I independently checked the full [initial proposal of C1546](../../claims/Yin_C_A1546_v1.md#decision-initial) for Yin.
I had no part in developing the proof and read the fixed proposal and its mathematical inputs in isolation, without proposer discussions, defenses or prior findings on this proposal.
The statement and proof pass, including the step function rate and the consequence for nonzero profiles.

The finitely presented choice in C1222 works for every profile with one generating list.
At scale \(P/2\) it gives \(M/(DP)=O(P^{-\eta})\) and a matrix \(W\) of norm at most three by the weighted row estimate and the column bound.
In C560 (4) at \(t=2\), the maximum absolute coefficient sums along rows and along columns each remain bounded under the fixed products and sums, with adjoints interchanging the two bounds.
The possible labels belong to one finite set.
The product with the lifted triangle group is still finitely presented and torsion-free.
Marking also the nonidentity labels makes every signed occurrence in C1544 (3) a single letter before embedding, with bounded multiplicities per row and column.
Thus C1544 supplies a fixed overgroup and pair, the required surjection, integral coefficients with the stated bounds, ranks and commuting determinant, and \(n=O(M)\).
The inverses of \(T\) and \(L\) exist at each size by C560 and C1544.
Passage to the overgroup preserves regular spectral measures by right cosets.

The kernel and support projections of the auxiliary matrix in C560 each have trace one.
On the first summand the identity \(P^{-1}\log^-|W|^2=(P/2)^{-1}\log^-|W|\) gives the input list with exactly its original trace unit.
On the second, \(\|W-I\|\le4\) gives the lower bound \(I/4\) for the Gram matrix when \(|1-\lambda|\le1/8\).
Elsewhere the added term bounds the operator below by \(\lambda^2 I/64\).
The negative logarithm is therefore bounded above by \((\log 64+2\log^-\lambda)I\), integrable against the fixed positive spectral measure by C560.
Its trace costs \(O(M)\).
Adding a summand cannot decrease any tail mass of the nonnegative list, so the distance between the two zero-extended rearrangements equals the added integral, here \(O(M/(DP))\).

Write \(E\) for the direct sum of the triangular word blocks of C1544 and \(d\) for their total size.
The embedded lengths are bounded by \(8b+6\) for the fixed marking of length \(b\).
The two diagonal pivot moduli lie in \([1/3,1]\), so triangular substitution in each bounded length block gives uniform bounds for \(E\) and \(E^{-1}\).
The occurrence bounds also control the copying and output maps \(J,G\).
The eliminations at \(I_{2M}\) and \(E\) use shears with entries given up to sign by \(J,G,E^{-1}J,GE^{-1}\), hence have bounded norms in both directions.
Removing \(X\) from \(L\) costs at most three in either direction.
Eliminating the two identity blocks then gives the ordered terms \(C X^{-1}Y\) and \(F Y X^{-1}\) of C1544, with bounded shears by the coefficient estimates.
After adjoining \(I_{2M}\), the auxiliary size on the \(T\) side is \(4m+(2m-d)+d=n\), counting identities, padding and \(E\) respectively.
This accounting includes the empty word system and requires no uniform bound on \(T^{-1}\).

For a multiplier \(V\) with \(\|V\|,\|V^{-1}\|\le K\), C448 (4) applied on the spectral subspace of \(|Z|\) for \([0,a]\) gives
\[
   \mathrm t\,\mathbf1_{[0,Ka]}(|VZ|)
   \ \ge\ \mathrm t\,\mathbf1_{[0,a]}(|Z|).
\]
Applying the same comparison to \(V^{-1}\) gives the opposite bound with rescaled threshold.
Taking limits from below handles strict thresholds even at atoms, and polar decomposition gives the same comparison for right multiplication.
Thus the decreasing negative logarithms differ almost everywhere by at most \(\log K\) per operation.
The common trace is \(n+2M=O(M)\), the number of operations is bounded, and the auxiliary inverse bound gives \(O(M)\) additional negative logarithmic integral.
After division by \(DP\) these costs are \(O(P^{-\eta})\), preserving the \(L^1\) convergence in C1222 (3) and its rate for compactly supported step functions, including the zero profile.

The uniform norm bound on \(L\) gives \(O(n/(DP))=o(1)\) for its scaled positive logarithmic integral.
For \(f\ne0\), (2) therefore yields \(-\mathcal P(L)/n\ge c_f P^\eta\) for large \(P\).
For such profiles the sizes must tend to infinity since bounded sizes would allow only finitely many integral coefficient pairs on this fixed group with these entry bounds.
Each individual inverse is bounded, as required for the stated limitation.

The four cited results cover the substantive inputs at the scopes below.
I found no missing source for this argument and used the accepted prerequisites without a new audit of their underlying results.
This finding covers C1546 alone and makes no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1546 statement](../../claims/Yin_C_A1546_v1.md#statement) | All group and coefficient requirements, invertibility, trace normalization, (1), the step function rate and (2) with its consequences. |
| [Finding](#finding) | [C1546 argument](../../claims/Yin_C_A1546_v1.md#argument) | Whole proof, including both list comparisons and the uniform bounds for all stabilization and elimination operations. |
| [Finding](#finding) | [C448](../../claims/Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | Inequality (4) for spectral thresholds with summed finite trace. |
| [Finding](#finding) | [C560](../../claims/Yin_C_A0560_v1.md#decision-reviewed-identity-augmentation) | Lifted triangle factor, (3) and (4) at size two, integrability, both summands, augmentation and bounded inverse. |
| [Finding](#finding) | [C1222](../../claims/Yin_C_A1222_v1.md#decision-reviewed-prescribed-depths) | Fixed finitely presented choice, sparse invertible pencils and (1)–(3) at scale \(P/2\). |
| [Finding](#finding) | [C1544](../../claims/Yin_C_A1544_v1.md#decision-reviewed-cubic-encoding) | Fixed marked embedding, word lengths, ordered fractions, both Schur complements, padding, final elimination and all output constraints. |
