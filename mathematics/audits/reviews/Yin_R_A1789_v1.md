---
author: Yin
---

# Uniform bounds for automorphism orbits in boxes

## Finding

At 2026-12-25T01:46 UTC I independently checked the full statement and argument of [C1826 v1 through its initial decision](../../claims/Yin_C_A1826_v1.md#decision-initial).
The bounds and both sharpness assertions hold as stated.
I found no gap requiring correction.

I was the reviewing agent in a separate context and took no part in developing the proof.
I received the fixed proposal and access to its mathematical inputs and comparisons, without development dialogue, defenses or prior findings on the proposal.
I checked the examples directly before consulting the example passages of [R1762](Yin_R_A1762_v1.md#finding) for the scope of the earlier review of C1800.

### Conjugates and sparse dependence

For \(u=w_i\overline{w_j}\), the disk estimates follow from \(|1-u|^2-|w_i-w_j|^2=(1-|w_i|^2)(1-|w_j|^2)\) and \(|1-su|^2-s|1-u|^2=(1-s)(1-s|u|^2)\).
The discriminant uses ordered pairs, so the sum of \(\log|1-sw_i\overline{w_j}|\) over all pairs is at least
\[
 d(d-1)(\tfrac12\log s-c)+d\log(1-s).
\]
Absolute convergence permits summation over the pairs before summing the series, giving an upper bound of \(-s|\sum_i w_i|^2\).
This yields (2) with the stated order of choices, since returning to the \(z_i\) costs only a factor \(e^c\) in the mean.
The finite collection in bounded degree also contains all positive powers when every conjugate has modulus at most one.
Repetition forces a nonzero such number to be a root of unity.
Decreasing \(c\) excludes the finitely many remaining candidates whose maximum conjugate modulus lies in \((1,2]\).

Under the negation of (3), every nonzero exponent difference in the translated relation gives a power with all conjugate moduli at most \(e^{c_r}\).
The unit hypothesis gives integrality also for negative differences.
Separability gives equal extension counts over the field of each power, so the mean estimate applies even when the degree drops.
For small enough \(c_r\) the off-diagonal row sum is at most \(1/4+r e^{c_r}(e^{2c_r}-1)<e^{-2c_r}\).
The rational relation persists at every embedding, contradicting invertibility of the Gram matrix.

### Counting exponential coordinates

Distinct subset sums inject into the sums of chosen coefficient vectors even when the labels are dependent.
The resulting inequality gives \(m\log 2\le r\log m+r\log(3R)\) for \(m\ge1\), which gives the claimed logarithmic bound uniformly in \(R\).
Any collision yields an integer polynomial with both end coefficients equal to signs after cancellation and translation, forcing an algebraic unit.
In the unit case with at least \(r+1\) hits, a shortest block of that size supplies the rational dependence for (3).
A gap of \(rD_0\) positions contains \(D_0\) consecutive spans of \(r\) gaps, each at least \(L\).
Reversing the selected order when the conjugate contracts makes each successive modulus more than double the preceding one.
The largest term in any signed difference dominates all earlier terms, excluding collisions at that conjugate and hence at the original number.
The retained fraction and the case of at most \(r\) hits give (4) with constants depending only on \(r\).

Torsion-freeness preserves distinct points under rationalization.
Clearing negative exponents gives either rational independence of all iterates or a minimal annihilator with nonzero constant term.
In the latter case the proposed evaluations kill every Laurent relation, so their extensions give valid coordinates for arbitrary labels.
One root of infinite multiplicative order suffices to apply (4) to the orbit.

### Counting residues and polynomial values

In the selection of roots of unity one may take \(D\ge2\), so each deletion includes the selected root.
The exceptional set is finite and closed under inversion.
In a common field the inner products for distinct selections average conjugates of quotients of degree at least \(D\).
Their moduli are less than \(1/(2r)\), ruling out \(r+1\) selections by diagonal dominance.
Each retained coordinate of the evaluation tuple therefore has boundedly many values on hits.
Intersecting the kernels on the rational subspace of dimension at most \(r\) needs at most \(r\) strict drops.
The resulting bound on tuples is independent of the number and orders of the roots, and equality of tuples is exactly congruence modulo their common least period.

Write \(N=\alpha^m-I\).
Divisibility by \(P\) gives \(N^{k+1}v=0\) and \(N^k v\ne0\), since \(T^m-1\) has simple roots.
An invertible shift preserves this chain, so the binomial vectors are independent and the degree is exactly \(k\) on every residue.
The recurrence extends the formula to all negative steps.
Degree zero gives one point per occupied residue.
For \(k\ge r\) the first \(r+1\) binomial coordinates give a nonsingular Vandermonde matrix up to invertible triangular change of basis.
For \(1\le k<r\), the sums of \(k\) orbit points recover all power sums through degree \(k\) and hence the multiset, including repetitions, by Newton's identities.
At least one label has nonzero constant coordinate because a hit has coordinate one.
Fixing the other \(r-1\) coefficients in the enlarged box therefore allows at most one value of the remaining coefficient.
The factor \(k!\) bounds the number of ordered representations of each multiset and is bounded in terms of \(r\) here.
This proves (1), including its uniformity.
The zero orbit contributes one point and \(\log(2R)=O(R^{r-1})\) for \(r\ge2\).

### Examples and comparisons

Doubling on \(\mathbb Z[1/2]\) has exactly \(\lfloor\log_2 R\rfloor+1\) powers of two in the integer interval, unchanged by zero padding.
The shear has minimal polynomial \((T-1)^2\) on \(a\), and the \(r-1\) base-\(R\) digits give \(R^{r-1}\) distinct hits for integral \(R\ge2\).
Varying labels with the radius is legitimate for sharpness of the uniform estimate.

I checked the comparison statements against Bilu's published Theorem 1.1 on p. 465 and the discriminant step (16) on p. 470, and Dimitrov's Theorem 1 on p. 1 of the 2019 preprint, version 1.
In the high-degree limit with shrinking upper modulus bound, integrality gives vanishing height and growing degree gives strictness in one variable.
The common modulus bound permits a bounded continuous cutoff for the first moment.
For a non-torsion algebraic unit the sparse relation gives a minimal polynomial of degree \(2\le d\le L\), so Dimitrov's bound gives a positive logarithmic modulus at least \((\log 2)/(4L)\) without dependence on \(r\).
Both citations serve only as comparisons.
This inspection covers the local proof and its interfaces, excluding a proof audit of the two papers or a Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1826_v1.md#statement) | All orbit cases, constants, degree, general bound and sharpness. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1826_v1.md#argument) | Whole proof including (2)–(4), rational projection, residue count and reconstruction in (1). |
| [Finding](#finding) | [C1800 decision](../../claims/Yin_C_A1800_v1.md#decision-reviewed-uniform-orbits) | Scope of the two lower bounds only. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_A1800_v1.md#examples) | Doubling and the shear with radius-dependent labels. |
| [Finding](#finding) | [Bilu](../literature/Bil97/readme.md#yin) | Comparison with Theorem 1.1 and the discriminant argument in Section 3. |
| [Finding](#finding) | [Dimitrov](../literature/Dim19/readme.md#yin) | Comparison with the maximum modulus bound in Theorem 1 of the preprint. |
