---
author: Yin
---

# Independent review of the two conjugacy tests for successive differences

## Finding

At 2026-12-29T14:17 UTC I independently reviewed the full statement and argument in the [initial decision of C2345 v1](../../claims/Yin_C_A2345_v1.md#decision-initial) for Yin.
I had no role in developing the proof.
I received the fixed proposal and checked the five inputs below at their points of use, without development discussions, author defenses or prior reviews of this proposal.
I find the proof valid under the stated hypotheses.

### Choosing and testing a class

Raising a common power relation to further powers preserves the ratio of the two exponents.
Hence each test is constant within its own conjugacy and commensurability class.
After absorbing returns and bounding the coefficients as in C2338, the right test of C2343 needs the full commensurator only for the chosen class.
In every other class the error estimate uses transversality to \(H\), and a finite Fourier label in \(H\) cannot align that class with the tested one.
Thus other terms may be left unchanged.
When no top term passes the right test, each passes the left test.
Conjugating by \(L\) transports both the direction and the endpoint, and the geometric numerator shifts the endpoint by commuting powers.
This preserves the trivial intersection in (4).

The gap gives \(B,P\) in matrices over \(C_r^*(L)\) by restriction to regular copies and polynomial approximation.
The signed action at stage \(m\) is contractive there because its point stabilizers are conjugates of \(R_m\cap J_m\), cyclic or trivial with positive sign.
In (5) any collision would give a power of \(k\) in \(yHy^{-1}\), forcing equal residues and equal \(H\)-labels.
The coefficient of each residue in \(S_m(k)^d\) is \(m^{d-1}\), giving the stated normalization.

For a fixed prefix, operator norm approximation changes the tested component by \(O(\kappa)\) uniformly by contractivity.
For each fixed approximation all commensurating labels eventually belong to \(R_m\).
Reversal contributes \((-1)^e k^{me}\) on moving the inverse to the left.
The transverse support of \(y\eta\) supplies a constant circle vector in suitable coordinates, and each aligned monomial permutes coordinates with continuous phases and possible inversion of the circle variable.
Thus continuity at one for each fixed \(m\) suffices.
The scaled lower bound uses \((\epsilon/m)^{d-1/2}\epsilon^{-d}\sqrt{\epsilon}\,m^{d-1/2}=1\).

The norm bounds on the sign parts are independent of the number of approximating monomials by compression to a subgroup and translation.
Consequently discarding ranges of total rank \(O(\delta\epsilon/m)\) costs \(O(\sqrt\delta)\) in the scaled aligned norm.
The retained approximation errors cost \(O(\kappa\delta^{1/2-e}(\epsilon/m)^{d-e})\) per term.
After fixing these approximations and \(m\), the second cutoff can have arbitrarily small scaled loss.
Trivial cyclic intersection gives the remaining finite terms the extra factor \(\sqrt{\tau(p)}\) by trace orthogonality.
This verifies the order of choices in (6).
A single finite approximation to \(P\) confines its output on all \(b_m\) to a fixed finite list of prefix representatives up to arbitrarily small uniform error, so component convergence suffices.

### Exact realization and lifting

The normalized sum over the \(J_m\)-cosets inside a \(J_s\)-coset intertwines \(R_s\) since inversion permutes the residues.
This gives exact stabilization even for all powers of a fixed return \(w\in R_s\) acting on vectors whose prefixes are in \(R_s\).
If \(w\) has no nonzero power in \(J_1\), every coordinate orbit there is infinite, so averages tend to zero on finite vectors and then by density.
Together with polynomial tails on infinite prefix orbits this leaves only homogeneous contributions requiring powers of \(u_i\) in \(lJ_1l^{-1}\) outside finitely many cosets.
Separation permits at most one such index at each coset, and the sum row kills it.

Including every original target term, even those canceling in the limit, makes the embedded target exactly \(b_s\).
The finitely many transition words and their inverses preserve the chosen smaller spaces in the forward and adjoint maps.
The restricted Gram operator retains the lower bound, so its inverse preserves the smaller source space.
This justifies (8) at one stage without assuming convergence of solutions implies exact solvability.
The transverse right \(H\)-orbits reduce the action there.
The same tail argument on these orbits and disjointness of finite coordinate orbits give finite fiber support.
The blocks of \(\Pi_s(B)\) are norm limits of signed translation sums over \(H\), so the lifted coefficients are bounded.
At each common prefix and endpoint the numerator evaluates at one with exactly the sign in (8).
Laurent division therefore lowers the order, preserving the left test for every new power and conjugate.

### Scope of the conclusions

Each subtraction of \(DW\) cancels identically in the original relation.
The final terms have only repeated first directions within each fraction, as required by C2333.
Reversal uses finite word equalities and fixed coefficient identities, with no transfer of the gap or either conjugacy test.
For uniformity both alternatives are intersections of closed word conditions and their union is closed.
Passing to smaller coefficient groups preserves the disjunction, and trivial \(H\) already gives the effective case of C2338.
In C2340 only the separated nonamenable pair needs this exact transfer.
The other cases retain their clearing argument, including zero or one first direction.
Expansion replaces the left direction by its conjugate under \(u_i^a\), and multiplication by the fixed matrix mixes terms only within a row.
The small-rank divisibility conclusion retains its target rank hypothesis.
In the example the doubling action violates the right test without a return, while reduced words give a free pair and abelianization distinguishes the powers of \(v\).

I found no missing substantive input in the cited interfaces.
I did not re-audit the underlying Claims, external sources or the full Task.
The result leaves the general logarithmic integral question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2345 statement](../../claims/Yin_C_A2345_v1.md#statement) | Both alternatives, exact and uniform hypotheses, small ranks and divided residuals. |
| [Finding](#finding) | [C2345 argument](../../claims/Yin_C_A2345_v1.md#argument) | Whole proof through finite realization, transfer, applications and example. |
| [Finding](#finding) | [C2343](../../claims/Yin_C_A2343_v1.md#decision-reviewed-varying-powers) | Right removal for one class, varying powers, stabilization and finite realization. |
| [Finding](#finding) | [C2338](../../claims/Yin_C_A2338_v1.md#decision-reviewed-two-directions) | Normalization, column and gap, compactness, effectivity and residual hypotheses. |
| [Finding](#finding) | [C2251](../../claims/Yin_C_A2251_v1.md#decision-reviewed-cyclic-gap) | Contractivity on cyclic cosets and the projection estimate. |
| [Finding](#finding) | [C2333](../../claims/Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Positive word transfer for the remaining first differences. |
| [Finding](#finding) | [C2340](../../claims/Yin_C_A2340_v1.md#decision-reviewed-small-rank-divisibility) | Small-rank transfer, divisibility and geometric sums with at most two arbitrary first directions. |
