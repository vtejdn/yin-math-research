---
author: Yin
---

# Independent review of the double coset exponent test in C2389

## Finding

At 2026-12-29T17:01 UTC I found the full statement of [C2389 v1](../../claims/Yin_C_A2389_v1.md#decision-initial) proved by its proposed argument.
I reviewed it for Yin as an isolated agent with no role in its development.
I read the fixed proposal and the necessary passages of its declared inputs without prior findings, development discussion or author defenses.

### Restriction of the coefficients

Both common multipliers are affiliated units and keep the bounded summands supported on the indicated double cosets.
Inside one coset the Gram entries of the bounded columns are in \(\mathcal N(x^{-1}Kx)\), so compression of their Fourier supports to \(H\) gives the matrix \(B\) over the claimed intersection.
Bimodularity gives \(B^{1/2}Y'=0\), while trace preservation gives \(\|F'Q\|_2^2=\operatorname{Tr}(QBQ)=0\).
Canceling the common left multiplier of \(F\) and right multiplier of \(Y\) gives (7).
For column \(t\) of \(FQ\) the new right coefficient is \(Q_{jt}\) and the endpoint is \(x_jh_j^{-1}\).
Conjugating by \(h_j\) takes the tested intersection to \(M\), preserves the left direction after the endpoint change and places every return in \(M\).
All constants needed for this substitution belong to \(H\).
Thus \(QY=Y\) suffices to reverse the reduction in the destination even if double cosets merge there.
The same reasoning permits each finite split, with the subgroup recomputed after splitting or expanding.

### Finite support and removal of the poles

The distinction between finite position orbits and directions with a power in \(J(y)\) is essential.
Two-tail summation removes the infinite-orbit factors, and the commuting finite-orbit directions have finite joint orbits.
On the joint orbits missing the recovered data, the joint spectral projections split the homogeneous part into invariant vectors.
An invariant vector can contribute at a position only if the corresponding direction has a nonzero power in \(J(y)\).
This active set is constant along the list, so a unique active direction transports the value along its entire orbit.
Outside the finite exceptions the disjoint signed supports force equality of norms along the other edges.
Infinite components therefore vanish.
Only finitely many components touch deleted edges, and each other finite component retains whole signed supports and whole orbits of the unique active directions wherever the values are nonzero.
The restriction solves the homogeneous system and vanishes by the represented gap.
This includes an empty signed basis and positions with several active directions in one unused list.

At a finite right stage the coordinate stabilizers are conjugates of \(J_s\) before restriction to \(L\).
On the transverse left fibers they are the corresponding intersections with \(L\), with trivial stabilizer sign.
At either limit a return and finitely many prefixes fit in one normalizer stage, as do all powers of that return.
Stabilization preserves the norms of its averages there.
In the absence of a cyclic power the coordinate orbits are infinite, so these averages tend to zero on a dense set and then strongly.
This verifies the invariant-vector condition in all four cases.

The right circle estimate needs the exponent condition only on the chosen right class, and the left estimate approximates coefficients in \(C_r^*(L)\) because the gap puts \(B_D,P\) there.
The finite rows preserve the cutoff estimates and the order of choices in both tests.
The resulting limit solution has finite support by the preceding argument.
Including canceled terms among the target positions captures every transition at a single stage.
The finite restriction and its adjoint preserve the chosen prefix spaces, so the inverse Gram preserves them by the gap.
The embedded solution thus solves the actual stage equation, where finite support applies again.
Signed translations give bounded fiber coefficients.
The factor \(s^{d-1/2}\) accounts for \(s^{d-1}\) per residue and the normalized sum over \(s\) residues.
The leading numerator vanishes at one, and subtracting the lift changes (5) by \(RW-RW=0\).
The lower orders preserve the chosen side's test.
The final commuting fractions and all finite identifications therefore give positive word tests.

### Uniformity, divisibility and scope

An offending conjugator in the intersection has both a named value in \(H\) and a finite word witness in the conjugate subgroup.
Violations of block disjointness and of the position tests likewise have finite witnesses, since discarding indices keeps precisely the signed supports surviving in full.
Together with the regular gap test this gives compact families for the finite choices allowed.
The basis certificates preserve the joint kernel locally.
Strict entry moments on its perpendicular unit sphere give the reverse inclusion and the uniform count, also for stacked systems.
The certificates of C2387 apply to the several-row identities with trivial coefficients, where the right exponent test is automatic.
Rational coordinates on the rational span of the quotient images give the required nonzero divisible value even for a complex kernel.

For two singleton lists, failure of the gap would give asymptotically opposite components with norms tending to \(1/\sqrt2\) and hence common almost invariant unit vectors.
At amenable centers C2340 supplies a single clearing column for the entire entry kernel with arbitrarily small rank loss.
This suffices for its small-rank cover, effective tests and divisibility at positive target rank, without inferring exact transfer from approximate clearing.
The geometric expansions require the stated tests on the resulting terms.
In the example the exponent of \(g\) separates \(H\) from \(K\), whereas \(h,g\) both double the translation and \(h,w\) freely generate.

The cited project inputs cover the substantive uses inspected here.
I found no missing source at those interfaces and did not re-audit their underlying proofs or assess completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2389 initial decision](../../claims/Yin_C_A2389_v1.md#decision-initial) | Fixed proposal and declared inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2389_v1.md#statement) | All exact, uniform, effective, arithmetic and small-rank assertions with their respective hypotheses. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2389_v1.md#argument) | Whole proof, including both optional reductions, all four representations and the strict example. |
| [Finding](#finding) | [C158 v3](../../claims/Yin_C_A0158_v3.md#decision-reviewed-locally-indicable-quotients) | Bounded multipliers and subgroup coordinates. |
| [Finding](#finding) | [C764](../../claims/Yin_C_A0764_v1.md#decision-reviewed-cyclic-functions) | Affiliated inclusions, traces and spectral comparisons. |
| [Finding](#finding) | [C2387](../../claims/Yin_C_A2387_v1.md#decision-reviewed-orbit-intersections) | Signed supports, two-tail summation and rational certificates. |
| [Finding](#finding) | [C2338](../../claims/Yin_C_A2338_v1.md#decision-reviewed-two-directions) | Normalization, cyclic coordinates, lifting and gap tests. |
| [Finding](#finding) | [C2343](../../claims/Yin_C_A2343_v1.md#decision-reviewed-varying-powers) | Right circle estimates, stabilization, return averages and stage realization. |
| [Finding](#finding) | [C2345](../../claims/Yin_C_A2345_v1.md#decision-reviewed-two-sides) | Class selection, left estimates, representations and lifting. |
| [Finding](#finding) | [C2333](../../claims/Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Positive tests for the final commuting fractions. |
| [Finding](#finding) | [C2334](../../claims/Yin_C_A2334_v1.md#decision-reviewed-uniform-fractions) | Strict moments, finite covers, effectivity and rational quotient coordinates. |
| [Finding](#finding) | [C2340](../../claims/Yin_C_A2340_v1.md#decision-reviewed-small-rank-divisibility) | Arbitrary fixed subgroups, two first directions, small-rank covers and divisibility. |
