---
author: Yin
---
# Ordered quotients and logarithms in a corner at finite rank denominator

## Finding

At 2026-12-23T20:11 UTC I independently inspected [C1471 v1 through its initial decision](../../claims/Yin_C_A1471_v1.md#decision-initial) for Yin.
I worked in a separate context, outside proof development, with the fixed proposal, its mathematical prerequisites and the applicable rules.
I saw no proposer discussion, defense or earlier review of this submission.
I checked the entire statement and argument, including the integral specialization and the local qualification of (3).

**The proof establishes (1), stable flatness and the rank and closure assertions under their respective hypotheses.**
It establishes (3) under the stated global integrability hypothesis.
One gap remains in the weaker local hypothesis at the end of [Finite calculations in a corner](../../claims/Yin_C_A1471_v1.md#finite-calculations-in-a-corner).
I withhold approval of that extension and hence of the whole submission as written.

### The local qualification

The logarithmic part of [C1425, (5)](../../claims/Yin_C_A1425_v1.md#levels-and-ordered-cosets) assumes that each coefficient \(a_e\) of each displacement term \(a_e g_e\) is logarithmic.
The local paragraph assumes that each entry of \(W\) is logarithmic.
An entry can sum terms of distinct degrees, even with empty \(P\), since [the realization of a sum](../../claims/Yin_C_A1452_v1.md#turning-the-arithmetic-rules-into-group-matrices) adds the two final entries.
The logarithmic ring property controls sums in the forward direction.
The argument gives no implication from integrability of a sum to that of its individual homogeneous terms.
In C1425 the row multiplier involves \(\sum_e a_e a_e^*\) and its logarithmic cost is controlled using the coefficients separately.
Knowing \(W_0^{-1}\) and \(P^{\pm1}\) are logarithmic does not furnish that estimate in the cited proof.
The weaker claim requires a justification of \(\Phi_W\ge\Phi_{W_0}\) at this scope or a local test that includes the homogeneous coefficients of \(W\).
This is a gap in the application of the comparison, with no counterexample asserted.

### Order and division

Taking the downward closure in \(Q\) preserves the action of the original stabilizer by right invariance.
An omitted point of \(H\) bounds the segment strictly from above, so the resulting stabilizer is amenable and so is its subgroup.
For recurrence, if every color failed some requirement, the union of the finitely many test sets and the least bound would contradict recurrence at \(1\).
The product argument tests the comparisons on \(hF\) and uses \(z\le b h^{-1}\) to obtain \(zh\le b\) without left invariance.
Taking powers gives the identity color in the finite quotient.
Testing \(xF\) at that color gives returns in \(H\) at \(x\), and the upper argument uses the greatest bound.
Weak bounds include the trivial group.

The [series construction of C1469](../../claims/Yin_C_A1469_v1.md#homogeneous-terms-and-the-opposite-action) accepts a division coefficient ring and the amenable cut stabilizers give both Ore conditions.
For a nonzero polynomial its largest translated term already gives the corner unit test with empty auxiliary block.
The simultaneous replacements use only those polynomial inverses and right linear equations.
The [upper-part identities](../../claims/Yin_C_A1464_v1.md#passing-an-upper-part-through-an-expression) propagate through a product by inserting one intermediate part and through an inverse by multiplying the reversed error by the signed inverse.
Thus the new evaluation respects the identities at each depth without assuming that series zeros evaluate to zero.

For \(r_i s\le h\) and \(h t\le t_j\), equality in \(r_i s t\le t_j\) forces both equalities.
The factors \(v_h^{-1}v_h=p\) then cancel in (4), including for twisted multiplication.
The diagonal auxiliary blocks for sums, triangular blocks for products and the old border as auxiliary block for inversion preserve the two Schur requirements in [C1469, (6)](../../claims/Yin_C_A1469_v1.md#passing-to-the-affiliated-algebra).
Consequently \(P_0\), the retained auxiliary block, and \(W_0\) for nonzero coefficient are invertible over \(R\).
The level tests use only the \(N\)-coset of a displacement and are invariant under simultaneous right translation.
The rank part of C1425 needs only affiliated coefficients.
For either square of size \(m\) its lower bound \(m\tau(p)\) exhausts the corner, giving an actual inverse there.
This proves the analytic induction by Schur elimination.

Elimination on a largest square submatrix invertible over \(D\) gives the rank inequality after division by \(\tau(p)>0\).
This normalized corner rank is a Sylvester rank, so [C1466](../../claims/Yin_C_A1466_v1.md#maximality-under-an-independence-condition) applies in its class by the coset independence of C1469.
Equal ranks of the common borders detect all zero differences of successful expressions by faithfulness, identifying the actual corner division closure.

### Logarithms and reassembly

Under the global hypothesis every term has a logarithmic coefficient after right multiplication by the inverse group lift.
The subgroup trace agrees by the right coset decomposition.
The inverses of \(P_0,W_0\) are over \(R\), hence logarithmic.
The full algebra adds zero to \(\Phi\) off the corner.
Subtracting \(m\tau(p)\log t\) leaves the integrand \(\log(s^2+t^{-1})\) on each positive singular spectrum.
It decreases to \(2\log s\) with integrable upper bound at \(t=1\), so the inequality persists for the ordinary corner logarithms.
Thus both squares have logarithmic inverses.
The finite trace [Schur rules](../../claims/Yin_C_A1437_v1.md#polynomial-pivots) give \(\ell_p(W)=\ell_p(P)+\ell_p(T)\).
The reciprocal singular laws give \(L_+(T^{-1})=L_+(T)-\ell_p(T)\), proving both signs in (3) without assigning determinant one to any \(v_s\).
The empty block contributes zero.

The [dimension calculation](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) applies to the unital star subring \(kN\).
It gives finite length and projection traces in \(d_k(N)^{-1}\mathbb Z\).
The [matrix units of C1436](../../claims/Yin_C_A1436_v1.md#matrix-units-on-an-orbit) therefore give finite-index stabilizers and homogeneous corner units with inverses of the opposite degrees.
Restriction to each preimage preserves spectral laws.
The class passes to these stabilizers and independence on all right cosets supplies the normal-subgroup hypothesis of [C1467](../../claims/Yin_C_A1467_v1.md#statement).
Hence each actual corner has the required self-tensor and positive self-Tor properties.
The [reassembly](../../claims/Yin_C_A1436_v1.md#reassembling-the-blocks) transports these through finite matrix rings and products.
The resulting ring is star closed since the generating corners are division closures of star subrings, and inversion in a corner uses \(a+1-p\).
Elimination in each orbit counts integer multiples of \(\tau(p)\), while restriction forces the reverse denominator divisibility.
The same corner inversion gives the conditional assertion on division closures.

Under \(\mathrm{DC}_k(N)\), [C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) gives logarithmic integrability on the entire regular closure of the kernel.
This supplies the global hypothesis in every corner, independently of the local gap.
The matrix units and all generated corner elements then lie in the logarithmic ring, giving the reverse use of C516 on \(G\).
Restriction preserves the omitted-zero integral and clearing a scalar denominator changes it only by rank times the logarithm of that scalar's absolute value.

**Source scope.**
I checked the cited project inputs at their invoked statements and proof steps, including the [C513 convention](../../claims/Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) and the [recorded Haagerup–Schultz inputs](../literature/HS07/Yin_U001.md#affiliated-logarithms).
I found no separate attribution defect.
I relied on the accepted prerequisites at those scopes and did not re-audit the original external proofs or assess completion of a Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1471_v1.md#statement) | All order, rank, closure, stable flatness and logarithmic assertions including the integral specialization and local qualification of (3). |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1471_v1.md#argument) | All three sections and invoked interfaces, with the local logarithmic comparison unresolved at the weaker entrywise hypothesis. |
