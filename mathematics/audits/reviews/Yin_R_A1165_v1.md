---
author: Yin
---

# Independent review of logarithmic scales on a real curve

## Finding

At 2026-12-22T03:37 UTC I found that the [argument of C1214 v1](../../claims/Yin_C_A1214_v1.md#argument) establishes its full [statement](../../claims/Yin_C_A1214_v1.md#statement) at Git blob `2038624a855e9674cc442ba5a17da1c8e827e5df`.
I reviewed the fixed claim for Yin as an isolated agent with no role in its development or repair.
I received the review scope, human requirements, applicable rules and access to the mathematical inputs, without proposer discussion or defenses.
I formed my initial findings from the statement, argument and necessary mathematics before reading assessments and prior project reviews.
This finding concerns the claim alone and gives no Task completion verdict.

### Coefficients and real support

The trace of the support gives a faithful normalized matrix rank with the summed trace convention.
Relative inversion supplies regularity, and the polar part and spectral projections of a central element are central in the factor.
Comparison of projections in a factor places a copy of the nonzero projection in each remainder of sufficient trace and embeds the final remainder back into it.
This proves simplicity, including for a matrix factor.
In the completeness argument the trace lost at \(Q_k\) is at most \(2\sum_{j\ge k}2^{-j}\).
The cuts ensure equality of the actual operators there, and pairing the two increasing unions at a common index gives a dense domain for the adjoint.
The closure retains every such restriction, which gives the claimed rank estimate.

I read the residue fields in this argument as those at maximal ideals, as specified for the points and required by C1050.
The countable span argument applies to these quotients.
The generic residue field is \(\operatorname{Frac}(A)\), and no step identifies it with \(\mathbb C\).
Thus the separability condition holds at every required point.

The real and imaginary parts of the defining relations for selfadjoint generators still generate the ideal.
With both ordered fields equal to \(\mathbb R\) and both inequality lists empty, LPR20 gives monoid term \(1\) and a sum of squares modulo those relations.
In the absence of real points this would give \(1\preceq_{\rm c}0\).
At a nonreal point the lower Gram bound for \(a-\lambda\) forces rank one, whereas its local image lies in the maximal ideal and loses at least \(1/n\) at level \(n\).
Positivity of the C1050 weights excludes every such label.

### The two powers and the measures

At a real point the selfadjoint uniformizer makes conjugation coefficientwise in the completed ring.
After removing the common power of the parameter from the generating row, a unit entry remains and the squared norm of the reduced row has strictly positive residue.
This gives orders \(2l,3l\) for the single nonzero elementary divisors in the two tests and rank one generically.
Polar decomposition raises the positive singular values to the same powers, with any extra zeros contributing nothing to \(B_{tL}\).
This verifies the scale identities for arbitrary generating rows.

For \(m,n\in D\), the two values at indices \(m,n\) of \(b_{nt}\) differ by at most \(|m-n|/\min(m,n)\) by (6).
Density of \(D/D\) on both sides of one and monotonicity therefore force continuity of \(f\) at every positive argument.
The same estimate at \(m,nk\) gives the identification at every integer \(k\), and the concave grid interpolants converge pointwise to \(f\).
Boundedness forces the decreasing right derivative to tend to zero.
Its open tail representation integrates to \(f(s)-f(0+)\), with finite first moment \(f(\infty)-f(0+)\).
Conversely the right derivative of (4), viewed as a function of \(s=k/t\), integrates \(v\) over \(0<v<1/s\).
This recovers the finite part uniquely, and \(f(0+)\) recovers the atom at infinity.
The large \(k\) limit gives exactly the point weight, so the mass bound and countability follow from any one scale.

### Realization, order laws and necessity

The centered selfadjoint generators have real linear terms in the parameter and generate the maximal ideal.
Their remainders belong to its square, giving the stated expressions of degree at least two.
The degree recursion for the common majorant dominates each coefficient and has positive radius of convergence.
The completed identities therefore hold on the chosen real intervals, including at the center.
On the countable union of components, each scalar function is bounded uniformly in \(L\) on each component separately.
One may discard components of arbitrarily small total mass to obtain a common bound.
Intersecting the coefficient cuts with the scalar cuts then gives tightness for finite sums of products by commutation across the tensor factors.
For each fixed \(t>0\) the upper-tail test of C1212 simply replaces \(\epsilon\) by \(t\epsilon\).

The logarithmic order of the row is \(kv\) on its own component, including infinity, and zero on every other component and on the generic component.
Bounded convergence gives the required row limits.
Every cluster rank satisfies both Gram comparisons by C1212 and has the unique C1050 weights recovered from these rows.
This gives convergence for every fixed scale using the same representations.
For a single scale the atoms \(1/n\) yield precisely the losses \(\min(1,k/n)\), so sufficiency uses no prior comparison assumption on the proposed mixture.

In (5) the sum of multiplicities at each point is at most \(r_0(X)\).
The total mass bound thus makes the coefficient at zero nonnegative, and the full measure has mass \(d\).
Integrating \((1-x/t)_+\) gives the C1050 expansion with losses (4).
The right derivative after multiplication by \(t\) includes the atom at \(t\) and recovers every finite distribution value, while the prescribed total recovers the mass at infinity.
Compactness gives weak convergence for nets without a moment assumption.

In the one-power examples the derivative of \(w\) is positive by the strict bound on \(\epsilon\).
At \(m^j\) for large \(j\) both losses tested at the other power are unsaturated and the sine at the shifted phase is nonzero.
The final example preserves both identities because multiplication by either power preserves membership in \(D/D\).
The first row has rank \(1/2\) at one and smaller values immediately to its right off that group.
These examples apply whenever there is a real point.

### Source and review scope

I checked the statements and arguments of C1050 and C1212 against [R1009](Yin_R_A1009_v1.md#finding) and [R1163](Yin_R_A1163_v1.md#finding), reusing their coverage of the underlying inputs.
Restoring the initial selector of C1212 and omitting its subsequent decision in memory reproduced the blob inspected in R1163.
I checked the [LPR20 arXiv v3](../literature/LPR20/readme.md#sign-certificates) definitions and Theorem 1.2.9 on pp. 3–5 and accept the implication from infeasibility to incompatibility.

For the background I checked [Stacks Tag 00FO](../../literature/pdf/The26b/00FM--20261101.html#00FO) for finite type algebras over fields and [Tag 00FW](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) for the closed point calculation.
I checked the [AP18 draft](../literature/AP18/readme.md#yin-edition), Corollary 2.4.9 and §7.2, for factor comparison, polar data and the operations on affiliated operators.
The [BKS20 account](../literature/BKS20/readme.md#yin) immediately before Proposition 2.4 identifies the rank completeness result proved directly in C1214.
I found no unresolved source dependency at these uses and did not re-audit the full external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1214_v1.md#statement) | One scale, all simultaneous equivalences, uniqueness, alternative row tests, independence and the entire order law. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1214_v1.md#argument) | Whole proof including the coefficient ring, real points, continuity and measure recovery, the common realizations, all matrix laws and both kinds of examples. |
| [Finding](#finding) | [C1050](../../claims/Yin_C_A1050_v1.md#decision-reviewed-curve-orders) | Hypotheses, local expansions, scalar restriction, unique weights from all ideal powers, nonnegative multiplicities and formula (2). |
| [Finding](#finding) | [C1212](../../claims/Yin_C_A1212_v1.md#decision-reviewed-zero-cost-comparison) | Identification of both spectra by the two Gram comparisons and the logarithmic limit theorem under (3) for rescaled nets. |
| [Finding](#finding) | [LPR20](../literature/LPR20/readme.md#sign-certificates) | Theorem 1.2.9 over the reals with equations only, including the empty monoid product and the cone of sums of squares. |
