---
author: Yin
---
# Independent review of the valuation ring of ordered actions

## Finding

At 2026-12-23T19:35 UTC I independently inspected the full statement and argument of [C1465 through its initial decision](../../claims/Yin_C_A1465_v1.md#decision-initial) for Yin.
I worked in an isolated agent context, with no role in developing the proof.
I received the fixed proposal and consulted its mathematical prerequisites at the uses below, with no proposer discussion, defense or earlier review of this proposal.
I find the proof complete, including (1)–(4) under the stated hypotheses.

### The finite lift

For (6) the proof uses \(S/\pi S\) in place of the analytic component of C1464.
Coefficient lifting induces a ring map from \(kG\) to \(S/\pi S\), since all discrepancies between polynomial lifts lie in \(\pi VG\).
Every class in \(S/\pi S\) with nonzero image in \(D\) has an invertible representative in \(S\).
Thus the polynomial inverses in C1463 and the inverses of lower depth in C1464 all evaluate in this component.
The equations on the upper restrictions involve only bounded series, and C1463 preserves those equations in the presented algebra.
The error identities for a product, inverse and widening in C1464 then hold in the extra component as well.
Consequently cancellation gives an expression for the actual class of \(s\) even if \(s_1=0\).
This argument never assumes injectivity of \(S/\pi S\to D\).

The lifted scalars belong to \(V\) because the finite tree inverts only unit scalars.
At a sum with zero residue scalar, the correction by \(-c x'^{-1}y'\) belongs to \(\pi VG\) and cancels exactly the boundary coefficient.
Products with a zero factor scalar and strict changes of levels already give zero.
At an inverse, both the strict and weak support restrictions map bijectively at precision one by the leading bijection.
Lifting on the same supports identifies every successive layer with that residue restriction, so the two inverse restrictions agree with the ambient inverse at every precision.
This proves the strict form of (6) even for an incomplete \(V\).

### Approximable actions

The pairing is finite and separates both spaces by monomials.
In particular (5) controls the entire opposite restriction, and a bound on the adjoint supplies an open input segment mapped below a given label.
This justifies both the product approximation and the choice of approximation after composing with \(F^{-1}\).
The bounds for the inverse at higher precisions are uniform on each initial segment because the lifted first solution has a common support bound and the forward operator bounds the image of that segment.

At precision one, vanishing on a monomial forces vanishing on its whole initial segment by testing every output label.
The cofinal and coinitial orbits in C1464 propagate this conclusion in both orders.
Otherwise a test at a leading pair \((x,y)\) preserves the leading term on all inputs with largest label \(x\) and gives the reverse pair on the adjoint.
Testing from both sides yields inverse increasing bijections, so the transfinite cancellation argument of C1421 applies.
For \(K=(s-F)F^{-1}\), the test at \(\max(a,y),y\) ensures both that \(1+K\) fixes the boundary quotient at \(y\) and that \(F^{-1}K\) sends the desired inputs below \(y\).
The first fact gives \(s_1\ne0\) and ensures that \((1+K)^{-1}\) preserves the strict segment by filtration.
The stated difference of inverses is therefore small in the required order of composition.

For \(F_1=0\), a change of input lift by \(\pi^N z\) contributes zero at precision \(N+1\).
The numerator \(F-s+L=F-\pi Q\) is globally divisible and small at that precision, which gives the approximation after division even when the two summands \(F-s\) and \(L\) separately have nonzero residue.
Iteration identifies every precision kernel.
Compatible classes determine the actions and their unique adjoints one precision at a time, proving completeness.
The first nonzero layer gives a unit after division, and evaluation at the identity detects every nonzero group polynomial at some precision.
Lifting an invertible residue minor over the resulting complete ring gives (1).

### Length and elimination

The lift \(L+F-s\) has the prescribed residue and boundary scalar through the chosen precision.
In row division the common left factor \(a_j^{-1}x\) sends \(a_j\) to \(x\) in the right action and preserves the annihilation relation.
The minimizing index gives a unit both in the row operation and on its scalar diagonal.
Dividing the combined row drops \(d\) and \(M\) by one together, so \(d<M\) persists and the singular case cannot occur at \(d=0\).
Multiplication by \(\pi\) on that target coordinate is injective with simple cokernel, giving the exact change in length.

Projection to a minor costs at most \(N\) per omitted row on restoring the target.
The scalar minimum counts each diagonal valuation truncated at \(N\), including \(N\) for each missing row, with the empty minor covering rank zero.
Centrality of \(\pi\) permits elimination on either side.
A pivot \(\pi^e\) with \(e<N\) contributes \(e\) to both the left kernel and right cokernel lengths.
The primitive row generates a free left copy of \(\mathcal O_N\), giving (3) from (2).

The order transport \(g\mapsto xg\) commutes with the right action and conjugates the order-preserving left translations.
It preserves the required cut and cofinality conditions.
For \(N_l>0\) the C1449 relation has unit second entry and the associated matrix satisfies \(\det[T]_1=l^{N_l}\Delta\).
Thus (3) gives \(v_l(\Delta)\ge0\) wherever the order hypotheses hold.
Exponent zero requires no congruence.
Amenability suffices over every residue field by the domain and finite-set argument in C1421.
The nonzero rational \(\Delta\) is then integral, and C1449 gives (4) and the separate rank-one conclusion with the same summed trace.

### Sources and limits

The cited inputs cover the uses checked here.
I checked the amenability criterion against the [recorded domain hypothesis in Linnell, Theorem 2.6](../literature/Lin06/Yin_U001.md#amenable-domain-localization) and the scalar determinant reduction against [C1448](../../claims/Yin_C_A1448_v1.md#the-determinant-estimate).
I found no missing source for the new deductions.
I relied on the accepted logarithmic estimate and did not re-audit its analytic foundations or original literature proofs.
C1453 serves only as a comparison.
Equality \(D'=D\), equality with regular rank, general termination and completion of a wider Task lie outside this conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1465_v1.md#statement) | Complete valuation ring, faithful actions, rank, length, primitive relations and the sign at termination. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1465_v1.md#argument) | Whole proof through (6), approximation, inversion, division, finite precision row operations and elimination. |
| [Finding](#finding) | [C1463](../../claims/Yin_C_A1463_v1.md#decision-reviewed-bounded-replacements) | Simultaneous bounded series equations and evaluation after polynomial inversion. |
| [Finding](#finding) | [C1464](../../claims/Yin_C_A1464_v1.md#decision-reviewed-division-at-cuts) | Both ordered actions, cofinality, leading maps and the finite identities with the additional quotient component. |
| [Finding](#finding) | [C1421](../../claims/Yin_C_A1421_v1.md#decision-reviewed-ore-cosets) | Bijectivity from leading labels and right Ore for amenable ordered subgroups. |
| [Finding](#finding) | [C1462](../../claims/Yin_C_A1462_v1.md#decision-reviewed-divided-row) | Lifting on the coefficient filtration and restricted supports. |
| [Finding](#finding) | [C1454](../../claims/Yin_C_A1454_v1.md#decision-reviewed-subgroup-lengths) | Row division, change of cokernel length and truncation by minors. |
| [Finding](#finding) | [C1449](../../claims/Yin_C_A1449_v1.md#decision-reviewed-prime-divisibility) | Translated order, primitive relation, last determinant and logarithmic bound. |
| [Finding](#finding) | [C1453](../../claims/Yin_C_A1453_v1.md#decision-reviewed-valuation-lift) | Comparison with the construction using first self-Tor. |
