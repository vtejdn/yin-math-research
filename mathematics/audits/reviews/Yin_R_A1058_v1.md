---
author: Yin
---

# Independent review of simultaneous rotations, factor counts and mixed differences

## Finding

At 2026-12-21T14:50 UTC I found that the [argument of C1101 v1](../../claims/Yin_C_A1101_v1.md#argument) establishes its [entire statement](../../claims/Yin_C_A1101_v1.md#statement) for every indicated \(J\) and every sequence of positive weights.
I inspected the working file for Yin at Git blob `1cc3ab37c53a38882a9d28de7a002267529a1e7e` in an isolated agent context outside proof development and repair.
I received the fixed input and scope without development dialogue, defenses or prior verdicts.
I formed my initial findings from the mathematics and declared inputs before consulting assessment conclusions and the supporting reviews.
This review makes no Task completion assessment.

### Tensor twists and interpolation

The support \(y^{-1}H_i\) contains exactly one chosen representative, and left multiplication of \(y\) by an element of negative character reverses the selected coefficient.
The permutation action implements the group law since the row at \(h^{-1}y\) evaluates the component translated by \(h\) at the row \(y\).
Thus both signs of \(\ell_i\) occur with equal multiplicity.
The construction and moving eigenvalue test of C1084 give the hypotheses of C808, including finite generation of \(G\).
The map on the amalgam exists by agreement on \(A\).
The twists of C807 (5) restrict to translations on the diagonal summands by measurable functional calculus, valid also on the countable product torus.
Matrix regularity and rank continuity allow passage to each entry for a twist of \(J\), giving preservation of \(K\) in both directions.

For (4) the unnormalized sum over the tensor rows contributes at most \(N\|c\|_2\) for the absolute exponents of \(v\) or its inverse by the second moment.
Shifting the half interval costs at most twice the absolute exponent even with wraparound.
Conjugation by \(1-2\pi\) gives the same rank of the difference as the commutator, so C417 (8) costs a factor of three at each inverse.
One fixed expression on three copies therefore suffices for all \(I,c,q\).
Elimination over \(K\) preserves the affiliated rank because nonzero pivots are units.
Multiplication by \(\zeta^n\) exchanges the two off-diagonal blocks of the commutator up to sign, giving rank \(2d_q\) and cancelling the factor two in (4).

For fixed \(I,c\) every sign tuple has positive probability independent of \(q\), so the expectation bound gives a common finite \(B\).
When \(n>B\), a nonzero interpolating pair has both members nonzero since all samples are units.
The cross products vanish identically by degree.
Positive dimension forces \(t<n-d\), so the \(t\) exceptional samples impose independent conditions on the common multiplier and \(d_q=d+t\).
On successive dyadic grids \(q>4B\) suffices for agreement of the reduced fractions.
The exceptional sets for this fixed fraction are nested with bounded cardinality.
Continuity in measure extends the cross-multiplied identity from the dense good samples, and coprimality rules out any pole on the circle.

### Translates, specialization and widths

For each fixed rotation parameter the translated denominators are units almost everywhere.
Measurable representatives and the continuous group action give joint measurability for Fubini.
The scalar polynomial zero test makes the orbit average of the zero-set indicator another indicator with unchanged integral, hence unchanged squared norm.
Equality for this orthogonal projection gives invariance.
The common Fourier kernel of the \(\ell_i\) is trivial, proving the field assertion even for polynomials involving several translates.

In joint interpolation the \(2d+1\) samples force a zero cross product with the actual one-variable pair even if the trial pair vanishes at some samples.
Specializations where all coefficients of a nonzero pair or a cancelled factor vanish are avoidable by interpolation on products of arcs.
Continuity then gives the global identity.
Coefficient rotation and variable translation preserve reducedness, so unique factorization gives a common Laurent unit relating the pairs.
This propagates a putative torus zero to every point.

The substitution \(T_i\mapsto T_i z^{c_i}\) is invertible before localization.
Localization can discard prime factors but cannot introduce a common nonunit.
The cleared Bézout identity and the two extreme coefficients can be kept nonzero simultaneously at a torus point.
After the common shift at least one constant term survives.
Coefficient rotation preserves the ordinary reduced degree, so the resulting width is exact even when the original direction admits coincident exponents.
The zero direction and empty index set give width zero.
For \(m\) factors the number of distinct marked coordinates is at most \(m\).
Conditioning separately for each factor allows repetitions of a mark, giving \(m\le 2C\sqrt m\) by additivity of widths and (1).

### Mixed differences and descent

Omit the indices in the support of the fixed label \(a^\circ\) from the independent set.
For a remaining pair, equality of the label functions \(p_i,p_j\) would make the ratio for \(R_i(t)\) invariant under both pure rotations, since the nonzero integer power maps are onto.
At roots of unity the ratio has finite order in the field of translates and is therefore a scalar, since the polynomial splits over \(\mathbb C\).
The retained Fourier coefficient forces that scalar to be one.
Density contradicts activity, and the same coefficient excludes a nonconstant monomial response for a paired rotation.

The absence of edges gives the successive ratio identity (6).
Disjoint variables preclude cancellation of nonunit factors across pairs.
Each pair contributes at least one to the sum of the two polynomial widths in every sign direction.
The exact degree comparison applies to the \(B_r\) action on \(f\), giving the lower bound \(n/2\) on the original width.
The signs at opposite endpoints are correlated, but subadditivity uses (1) separately on each side, where the signs are independent.
Thus \(n\le16C^2\), with at most one unpaired index and the finite support of \(a^\circ\) to restore.

The infinite subsequence argument now forces a clique whenever infinitely many indices are active.
Otherwise the bounded transform and its measurable inverse give finite-coordinate support, and the same homomorphism fixes the finite-rank subgroup required by C808.
The cross-block identities pass to the limit in measure.
The example product has a nonzero uniform limit and every index active.
For the sum at unit weights the left side of (2) minus the right side is the negative product of the two increments, nonzero for nontrivial rotations.
Its rotation response has exponents among \(0,-2e_i\).
The zero-set argument still applies to the generated algebra, leaving membership of this sum in \(K\) undecided.

### Evidence and limits

I checked the cited project arguments at their uses with the independent findings linked below.
I read the statement of the Stacks Project lemma in the cited local HTML edition and accept it for the field \(K\) and finitely many variables.
I checked the Laurent localization in C1101 without re-auditing the source proof or the full proofs of the earlier project results.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1101_v1.md#statement) | All hypotheses and conclusions, including the field of translates, joint fractions, degrees, factor bound, graph equivalence and product exclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1101_v1.md#argument) | Whole proof through (1)–(6), including interpolation, specialization, the independent set estimate, descent and the scope example. |
| [Finding](#finding) | [C1084](../../claims/Yin_C_A1084_v1.md#decision-reviewed-character-congruences) | Group, subgroups, moving eigenvalues and rank-continuous twists with [R1041](Yin_R_A1041_v1.md#finding). |
| [Finding](#finding) | [C808](../../claims/Yin_C_A0808_v1.md#decision-reviewed-transcendental-eigenvalues) | Parts 1 and 2 on the field, expression on three copies and finite-rank descent with [R760](Yin_R_A0760_v1.md#finding). |
| [Finding](#finding) | [C807](../../claims/Yin_C_A0807_v1.md#decision-reviewed-character-arc) | Trace-preserving twists and (5) on reducing character summands with [R759](Yin_R_A0759_v1.md#finding). |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Matrix regularity, rank continuity and relative inverse bound (8) with [R359](Yin_R_A0359_v1.md#rank-filtrations). |
| [Finding](#finding) | [The26b](../../literature/pdf/The26b/0BC1--20261101.html#0BC1) | Lemma 10.120.10 on unique factorization of polynomial rings over a field, statement and applicability. |
