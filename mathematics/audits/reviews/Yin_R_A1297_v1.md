---
author: Yin
---

# Independent review of the filtration by logarithmic volumes

## Finding

At 2026-12-23T01:56 UTC I independently reviewed for Yin the [C1344 v1 candidate](../../claims/Yin_C_A1344_v1.md#decision-initial) registered at 2026-12-23T01:52 UTC.
I worked in an isolated agent context and took no part in proof development or repair.
I received the fixed claim, the applicable rules and scope, and access to the named mathematical inputs and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract).
I formed my findings from the claim and its mathematical inputs before consulting the reviews of the dependencies.
I received no proposer discussion, defense or earlier review of this claim.

The argument proves (1)–(3), the symmetry and direct sum assertions, and the fixed group specialization with the stated leading order interpretation.
I found no unresolved mathematical step.
The group application assumes determinant class over \(kJ\) and a common rank denominator.
This review makes no determination of Task completion.

### Order and metric estimates

Convexity puts \(x/m\) in \(L\) for \(x\in L\) and positive integral \(m\), by comparison with \(0\) and \(x\).
Thus the ordered quotient has well-defined rational scalars, and multiplication by a positive rational preserves strict inequalities.
Each comparison uses only finitely many sets in the ultrafilter.
On their intersection the specified dimensions are exact, so a proper inclusion has strictly positive dimension difference by faithfulness.
The polar decomposition of addition identifies the complement of the signed diagonal kernel with the closed join, giving modularity for the sum trace.

On \(V\ominus W\) the inverse Schur complement is the compression of the inverse of the metric on \(V\).
The shear in the pivot has determinant one by conjugacy to its inverse.
Thus at each relevant site the negative logarithmic increment lies between \(-\log M_j\) and \(-\log s_j\) times the dimension difference.
The first bound has zero class, giving (4).

Write \(D=C^{1/2}\oplus C^{1/2}\) on the source of addition, \(B=C^{1/2}\) on the join, and \(N,N'\) for the original and transformed kernels.
The map \(D\) carries \(N\) onto \(N'\), and \(B\) carries the closed join onto the transformed closed join.
On the source complements the induced map \(Q=P_{(N')^\perp}D|_{N^\perp}\) has inverse \(P_{N^\perp}D^{-1}|_{(N')^\perp}\), with complements taken in the respective sources.
Indeed \(D^{-1}\) takes the discarded part in \(N'\) into \(N\), and \(D\) takes the discarded part in \(N\) into \(N'\).
The normalized signed diagonal makes twice the logarithm on \(N\) exactly \(\ell_{W\wedge V}(C)\).
Triangular additivity therefore gives
\[
 2\mathcal P(Q)=\ell_W(C)+\ell_V(C)-\ell_{W\wedge V}(C).
\]
On \(N^\perp\) the identity \(A_C Q=BA\) compares injective maps with dense range in their targets.
Polar isometries identify the corners with their original trace masses, so ordinary bounded multiplicativity applies there even for nonclosed range.
The logarithm of \(BA\) is finite by the hypothesis on \(A\) and bounded invertibility of \(B\) between its spaces.
The same follows for \(A_C\) since \(Q\) is invertible.
This recovers the claimed difference with the target term positive and the quotient term negative.
The norm bound \(\sqrt 2\) and source mass at most \(2n\) give \(\mathcal P(A_C)\le n\log 2\).
Consequently its class is nonpositive, and negating the compressed logarithms gives (5).
Zero corners contribute zero throughout.

### Attainment and finite sums

Subtracting \(t d\) preserves supermodularity.
If all dimensions failed cofinality, the greatest of their finitely many attained strict upper bounds would exceed its own value.
Under nonattainment the threshold can likewise be taken to be the greatest witness for noncofinal dimensions, or any attained value if there are none.
Some trial beats it, hence so does a trial \(V\) of largest cofinal dimension.
This dimension cannot be the top dimension because the top is unique.
For a trial of smallest cofinal dimension beating the threshold, failure of containment in \(V\) puts the meet strictly below and the join strictly above the cofinal dimension range.
Their two values would then sum to less than the original pair, contradicting (5).
These trials of smallest cofinal dimension above the threshold remain cofinal, by comparing with both the given value and a value above the threshold.
Induction below \(V\) therefore suffices, including when both cofinal dimensions coincide.
The singleton base follows by taking meets.

The join of any maximizer with one of largest dimension must again maximize and cannot enlarge the latter.
For \(u<t\) the change in the two objectives under join at \(u\) and meet at \(t\) is at least \((t-u)(d(W)-d(V\wedge W))\) by modularity.
Maximality forces this difference of dimensions to vanish, whence \(W\le V\).

At each dimension ever attaining the maximum, the attained intercept dominates every intercept at that dimension for every parameter.
The difference of two lines of distinct dimensions changes sign only at the quotient of their intercept difference by a nonzero rational.
Thus an interior winning line still attains the envelope at both endpoints of its interval.
A tie of distinct subspaces of the same dimension forces a winning join of greater dimension, hence a crossing.
This verifies constancy and the telescoping sum between \(v(I)\) and zero without a completeness assumption.
For \(b=0\), including the trivial quotient, (4) makes every volume zero.
On the lattice below \(V\) the endpoints are \(v(V)\) and zero.
The restricted optimizer's meet with \(W_t\) remains admissible there, so supermodularity forces their join to maximize globally.
Containment in the largest \(W_t\) gives the second part of (2) on the common finite subdivision.

Symmetries preserve the unique maximizer of greatest dimension, even at crossings.
Invariance under every block sign kills the off-diagonal projection blocks.
The assumed product of block trials permits independent variation of each summand, so each block must maximize and contain every maximizing trial for that block.

### Measurement and fixed coefficients

On \(K^\perp\) the pivot leaves the sum of the positive Schur complement of \(C_j\) and the restriction of \(T_j^*T_j\).
Scalar regularization and monotonicity bound its logarithm below by \(2\mathcal P_j(T_j)\), since this restriction removes exactly the kernel and the regularized logarithms decrease from an integrable upper bound at each site.
Taking classes gives \(v(I)-v(K)\) as a lower bound.
Subtracting the upper estimate for \(v(K)\) from the equality for \(v(I)\) gives (3) by rank-nullity on each trial, also for the zero measurement.

Conjugation stability makes \(kJ\) a unital star subring.
The finite systems in C399 v4 encode a relative inverse by prescribing the input support of the solution and the final support component of its image.
At \(p=I\) in (8) the projection trace is the nullity of the system minus the nullity on the auxiliary coordinates.
Both have the given denominator, leaving finitely many traces in \([0,n]\).
Matrix regularity gives the support of the two-projection row and the kernel of \(T\), and complements give meets.
For C516 (1) the output coordinate Gram operator of the system kernel is bounded above by the output block of the graph projection and has the same support.
The comparison of the positive spectral counts survives passage to the stacked system because the restriction to the system kernel retains the whole stacked kernel.
Integration gives the required finite negative logarithmic tails from determinant class over \(kJ\).
The positive tails here are finite by boundedness.
Extending addition by zero gives precisely the two-projection row, so both fixed logarithms disappear in the quotient.

For \(P_WpP_W\) on \(W\), the integrand \(-j^{-1}\log(1-x+e^{-j}x)\) is bounded by one and tends to the indicator of \(x=1\).
That eigenspace is \(W\wedge p\), by the vanishing of the complementary projection on its vectors.
Dominated convergence applies separately to each fixed trial, including the selected \(W_t\).
A strict gain in the ordinary objective gives a positive difference growing linearly in \(j\), hence a strict gain modulo bounded elements.
This proves the stated comparison without uniform convergence over the lattice or a claim about resolving ordinary ties.

### Source coverage

I found the source evidence adequate for the uses above.
I checked the retained source units for the finite tracial adaptation of FK52, the bounded case of HS07 Proposition 2.24 and the actual regular closure in JZ19 Sections 3–4.
I did not re-audit the original articles.
The change of metric uses C730's quotient calculation with sitewise bounded inverses, independently of its height hypotheses.
The real filtration in C399 v4 is a comparison only.
I checked the corresponding parts of [R681](Yin_R_A0681_v1.md#finding), [R626](Yin_R_A0626_v1.md#finding), [R458](Yin_R_A0458_v1.md#finding), [R341 v4](Yin_R_A0341_v4.md#regular-graph-filtrations), [R172 v2](Yin_R_A0172_v2.md#whole-finding) and [R459](Yin_R_A0459_v1.md#finding) at their original inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Candidate](../../claims/Yin_C_A1344_v1.md#decision-initial) | Dated open revision and its selected inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1344_v1.md#statement) | All assumptions, (1)–(3), symmetries, direct sums and fixed group cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1344_v1.md#argument) | Whole argument including (4)–(5), order, attainment, finite envelope, measurement and leading order. |
| [Finding](#finding) | [C730](../../claims/Yin_C_A0730_v1.md#changing-the-inner-product) | Kernel and quotient calculation adapted to the general site metrics. |
| [Finding](#finding) | [C675](../../claims/Yin_C_A0675_v1.md#maps-between-subspaces) | Polar identifications and original corner trace masses. |
| [Finding](#finding) | [C515](../../claims/Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) | Pivot additivity and monotonicity with scalar regularization. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products on finite corners, including bounded injective maps with dense range. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#bounded-triangular-factorization) | Bounded triangular map with the normalized trace weights converted to sum traces. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Equation (8) at the identity for the initial ring \(kJ\). |
| [Finding](#finding) | [C399 v4 comparison](../../claims/Yin_C_A0399_v4.md#filtrations-with-finitely-many-possible-traces) | Ordinary real intersection objective and filtration as a model. |
| [Finding](#finding) | [C158 v2](../../claims/Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Relative inverse equations and coordinate images on affiliated columns. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definite involution, finite matrix regularity and actual relative inverses. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) | Estimate (1) for the bounded row of projections and the fixed bounded measurement. |
| [Finding](#finding) | [C516 graph](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite systems, support and kernel comparisons and integration for the negative tail. |
