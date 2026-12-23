---
author: Yin
---
# Commutator ranks on central summands and two infinite-rank examples

## Finding

On 2026-12-23T07:07 UTC I independently checked the full statement, argument and scope of [C1372 v1 as submitted](../../claims/Yin_C_A1372_v1.md#decision-initial) for Yin.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed input and the review scope, then inspected its mathematical dependencies and source evidence without proposer discussions, defenses or prior findings on C1372.
The argument establishes (1)–(3) and both exclusions.
It leaves open whether two nonzero finite group sums can have zero product in a torsion-free amenable group.

### The two rank identities

Conjugation on the coordinate at \(h\) gives the multiplier \(\rho(gh)\rho(h)^*=\rho(g)\) at the output.
The resulting normal amplification preserves supports by bounded spectral approximation.
The map is faithful for a nonzero auxiliary space.
An empty permutation set would give trivial zero defects.
The central projection used to cut every operator is \(e\otimes1\), which commutes with the entire product algebra even when the twist moves \(e\).
Thus polar decomposition equates the two support traces on that cut, including infinite values.
Projecting a second closed range off a first one adds at most the trace of the second, so no subtraction of infinite traces is needed.
The output support of each letter defect is amplified from the auxiliary algebra and its input support is the output support for the inverse letter.
Taking joins before tracing proves the minimum in \(j\), with factor \(\tau(e)\).
For a permutation the output is exactly the coordinate space on \(D\triangle sD\).

Write \(P=\Phi(\pi)\), \(L=1\otimes Q\) and \(C=(1-P)LP\).
The blocks \(C,-C^*\) of \([L,P]\) have mutually orthogonal input spaces and mutually orthogonal output spaces.
The range of \(C\Phi(x)=(1-P)\partial x\) is dense in the closure of the range of \(C\), since the range of \(\Phi(x)\) is dense in the range of \(P\).
This proves the factor two on each summand.
Likewise \((\partial v)\Phi(a)\) retains the range closure of \(\partial v\).
Here \(b\ne0\) by density and \(v\ne0\).
Both terms of \(\partial b-\Phi(v)\partial a\) vanish on the complement of the joint input support for the two sets of letters, while separate rank bounds give the alternative sum in \(J\).
Right translation preserves both range closures and the denominator equation.
Neither argument applies an unbounded inverse to a vector or assumes a spectral gap.

The identity column of \(\partial T\) has entries \(T_g[Q,\rho(g)]\).
The group trace slice of \((\partial T)^*\partial T\) is the increasing sum of the positive terms \(|T_g|^2[Q,\rho(g)]^*[Q,\rho(g)]\).
Normality allows the auxiliary trace to pass through the sum, with a zero entry contributing zero even for an infinite defect trace.
The squared \(L^2\) norm is bounded by the squared operator norm times the trace of the initial support when that trace is finite.
The off-diagonal blocks relative to \(L\) give the bound \(\|T\|\) on the commutator norm and hence \(1/2\) for \(\pi\) by using \(2\pi-1\).
At \(e=1\) these give exactly the moment constants in (1) and (2).
Infinite right sides cause no extra integrability requirement.

### Gaussian widths

The closed span of the countably many cocycle values is separable, and \(c(1)=0\).
The Gaussian series converge in \(L^2\), including for degenerate covariance.
The increments \(Z_{hg}-Z_h\) have the original joint law by orthogonality.
Conditionally on the Gaussian variables, the translated circle coordinate is still uniform, so the resulting coordinate law is invariant and the common shift cancels in the width.
The shift on sample points by inverse left translation gives the stated conjugation on coordinate functions in the tracial crossed product.
The event projections commute, making their joint defect the union of the disagreements with the identity coordinate.

For a finite family the range \(R\) is integrable since it is at most twice the sum of the absolute values.
When \(\epsilon R<1/2\), a disagreement occurs exactly when an endpoint crosses the interval between the extremal offsets, apart from null shifts.
There are two disjoint intervals of shifts of length \(\epsilon R\).
For larger \(R\) the bound \(1\le 2\epsilon R\) suffices.
Dominated convergence after division gives the normalized expected range, including zero for coincident offsets.
For the pair \(1,g\) this gives \(\mathbb E|Z_g|/\mathbb E|Z|=\|c(g)\|\).
Fatou's lemma applies to the nonnegative countable series, with no bound on \(c\) over the group.
Right translation by \(s^{-1}\) for \(s\) in the relevant support or union changes the inverse set \(E^{-1}\) to \(sE^{-1}\), which contains \(1\) and has unchanged width.
The original output estimate remains available separately.
This yields (3), including the scalar homomorphism case by factoring out \(|Z|\).

### The induced cut and the examples

The middle coset representative cancels under composition in (4), and each of finitely many integer shifts crosses the origin at finitely many sites.
Restriction to a subgroup preserves the product rank by the right coset decomposition and the sum over auxiliary diagonal entries.
In the ambient Fourier representation the regular trace averages over \(|I|\) indices, while the auxiliary trace sums over all its indices.
For nonidentity group elements each diagonal matrix entry in the regular factor is zero or a nontrivial character, so the normalized integral indeed gives the group trace.
Translation of Haar measure in \(\omega\) makes the substitution in (5) well defined on equivalence classes.
For the commutator \(Y\), bounded increasing approximation of the support of \(YY^*\) works fiberwise over \(\omega\).
Summing its diagonal entries and integrating gives \(1/|I|\) times the integral of the ordinary fiber ranks.
Finite trace rank therefore forces finite ordinary rank almost everywhere, simultaneously for all finitely many row and column compressions.
Each compression is the Hardy commutator of a bounded scalar multiplier.
For the circle shift \(Z\) and projection \(D\) onto nonnegative Fourier powers, the bounded dual \(DZ^*\) satisfies \([DZ^*,Z]=P_{\delta_0}\) and \([DZ^*,f]=[D,f]Z^*\).
Thus [the bounded-dual case of (D4)](../../claims/Yin_C_F0068_v1.md#dual-specializations) applies as in C120, since \(Z\) is a normal generator and nonzero Laurent polynomials vanish only on null sets.
Rationality is required separately for each such fiber, with no uniform degree assertion.

For C1135 the [translation coordinates](../../claims/Yin_C_A0776_v1.md#the-fourteen-labels) give the three independent generators of \(N\) and index four.
The [subgroup compression](../../claims/Yin_C_A0935_v1.md#coordinate-blocks) retains \(u\) because its Fourier support lies in \(H\).
The squared difference estimate \(O(h^2(1+|\log h|))\) integrates against \(h^{-1-\alpha}\) at zero for \(0<\alpha<2\), and the exponential factors preserve the weighted sums by their absolutely summable weighted coefficients.
Unitarity covers \(\alpha=0\).
Finite rank for \(\pi_0\) would give finite rank for \(u\) and rational entries for \(F_u\).
In the ambient group the identity \(F_{v_0}=F_{c^{-1}}F_{V^*}F_uF_V\) would then give meromorphic entries on \(\mathbb C^\times\), since the opposite matrix exponentials are holomorphic inverses there.
The distinguished entry squares to (7) almost everywhere on the circle, hence meromorphically by the identity theorem.
Outside the four exceptional \(w\)'s, \(A B\ne0\) and \(|A|^2-|B|^2=4\operatorname{Re}w\ne0\).
At \(-A/(Bz)\) the numerator has order one and the denominator is nonzero, impossible for a meromorphic square.

For C771 the eight sign actions preserve the translation lattice and every nonidentity one reverses a coordinate.
The two arcs of nonvanishing lie in the upper half-circle for every \(r\ge2\), so the crossed terms in \(D_\infty D_\infty^*\) vanish and the seven diagonal terms give \(7FF^*\).
The left support is consequently the indicator of \(E^7\).
The last six coordinates lie in \(E\) with probability \(4^{-6}\).
There the distinguished entry vanishes on a set of positive circle measure and equals one on another, which excludes rationality.
In both cases the individual label defects have finite rank, so (1) excludes finite group sums with these range projections and (2) excludes the asserted denominators.

### Application and source scope

In the exceptional sign case of C1092, the parity parts have smaller supports and full rank, and \(up=q\) is a bounded identity.
Restriction of \(p\) to the even subgroup retains dense range and \(t^{-1}u\) is a unitary there.
Replacing \(t\) by \(th\) with \(\varphi(h)=\delta\) from C1098 writes \(tk=(th)(h^{-1}k)\) and shifts the height of every odd label by \(-\delta\).
The two minima agree, and equality of the widths gives width \(w\) for the inverse union, recovering precisely (8) of C1098.
I checked the comparisons with C540, C674, the finite blocks of C403 and the two crossing tests for the finite free basis of C406.
In the finite-sum model of C771 the diagonal norm identity at \(D^2\ne0\) obstructs descent to the image algebra with \(d^2=0\).
For property FW the difference from an invariant cut has finite trace rank, so the rank of the commutator is at most twice that rank.
This explains why the qualitative permutation test may give no obstruction.

I found no missing source input at these scopes.
I used the recorded source checks in [R625](Yin_R_A0625_v1.md#finding) for the product trace, the induction convention and Fell absorption, [R490](Yin_R_A0490_v1.md#finding) for the Gaussian realization and [R474](Yin_R_A0474_v1.md#finding) for Cornulier's Definition 1.A.1.
The absorption locator in C807 agrees with [R759](Yin_R_A0759_v1.md#finding) for Proposition E.2.5 and Corollary E.2.6(ii) of Bekka, de la Harpe and Valette.
I checked the cited applications and local calculations without reauditing the source books or unrelated conclusions of the earlier claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1372_v1.md#statement) | All central rank identities and bounds, moments, widths and the two model exclusions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1372_v1.md#argument) | Full proof of (1)–(7), including the semifinite trace, Gaussian limit, induced action, fiber criterion and both contradictions. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_A1372_v1.md#scope-for-the-zero-divisor-question) | Exceptional sign application, height comparison, earlier tests, image obstruction and property FW limitation. |
| [Finding](#finding) | [C674](../../claims/Yin_C_A0674_v1.md#decision-full-reviewed-scope) | Normal amplification, finite cut comparison and independent uniform coordinate. |
| [Finding](#finding) | [C406](../../claims/Yin_C_A0406_v1.md#decision-reviewed-hankel-crossings) | Polar decomposition on central cuts, range projection blocks and scope of the crossing tests. |
| [Finding](#finding) | [C540](../../claims/Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | Probability crossed product, implementing unitaries, disagreements and comparison with (4). |
| [Finding](#finding) | [C547](../../claims/Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | Gaussian series and invariance under translation of indices. |
| [Finding](#finding) | [C120](../../claims/Yin_C_A0120_v1.md#decision-hardy-test-on-edge-kernel) | Bounded scalar Hardy commutator criterion in the cyclic proof. |
| [Finding](#finding) | [C1135](../../claims/Yin_C_A1135_v1.md#decision-reviewed-sign-model) | Translation subgroup, sign unitary, support, moments and phase factorization. |
| [Finding](#finding) | [C771](../../claims/Yin_C_A0771_v1.md#decision-reviewed-two-models) | Affine lattice, arc supports, left range of the infinite series and failure of diagonal descent for the finite sum. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Least support, full rank of the parity parts and the bounded sign identity. |
| [Finding](#finding) | [C1098](../../claims/Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Equal parity widths, height normalization and shifted moment in (8). |
| [Finding](#finding) | [C807](../../claims/Yin_C_A0807_v1.md#the-field-on-the-subgroup) | Attribution and orientation of the absorption identity. |
| [Finding](#finding) | [C403](../../claims/Yin_C_A0403_v1.md#passing-from-a-cyclic-height-to-a-central-variable) | Prior finite block bound (7) across the origin. |
| [Finding](#finding) | [C531](../../claims/Yin_C_A0531_v1.md#property-fw-and-torsion) | Definition of property FW for commensurated subsets. |
