---
author: Yin
---

# Independent review of division with commuting differences in C2355

## Finding

At 2026-12-29T15:07 UTC I found the full argument of [C2355 v1](../../claims/Yin_C_A2355_v1.md#decision-initial) valid, including the additive coefficient group and the bound \(d+1\).
I reviewed it for Yin as an isolated agent with no role in its development.
I read the fixed proposal and then its cited mathematical inputs, without development discussions, author defenses or prior reviews of this proposal.

The identities (2) follow by expansion using commutativity in \(N\).
Left translation preserves the allowed sums, so \(X_{b^{-1}}=-b^{-1}X_b\) and finite products suffice for any generating set.
If the index were finite, say \(m\), the map \(n\mapsto n^m\) would embed \(N\) into \(\langle a\rangle\) by torsion-freeness, confirming the noncyclic case.

In the adjoint application of C2333 the absorbed directions and those remaining after conjugation lie in the same abelian group.
Taking adjoints back restores the original scalar up to integer operations, even when \(\Lambda\) is not closed under conjugation.
For C2332 the endpoint is \(x^{-1}\), the coefficient group is \(N\), and (3) gives \(B\cap x^{-1}Nx=\{1\}\).
The lower rank span in C2330 is stable under adjoint, and the inclusion \(R_C\subset U_N\) stays injective after tensoring over \(\mathbb C\).
This gives separation in the stated coefficient space.

For each fixed \(b\), multiplication by \(1-a\) is injective there, so separation eliminates the higher ranks of \(X_b\) by C2333.
At rank \(p\), distinct normalized positions of \(X_a\) cannot merge on refinement.
Equal refined groups require commensurable original groups, already equal, and each refined double coset lies in its original double coset.
Transversality distinguishes the pieces within one position.
The group \(C(x,B)\) stays the same on each piece by intersection of finite-index subgroups and commutativity in \(N\) and \(B\).
Thus multiplying the right functions by the coset representatives and adding respects the lower rank span and the common left factor \(1-a\), giving (4) for the original \(F\).

If \(a^m\in C\) for some \(m>0\), finite splitting makes the one added denominator commute with all the required directions.
Otherwise \(C\) embeds in \(\overline N\).
Each inverted difference acts injectively on \(\mathbb C[\overline N]\) because its translation orbits are infinite, even with torsion elsewhere in \(\overline N\).
Clearing a common denominator of \(\bar F\) therefore gives an invariant finitely supported vector on an infinite group, necessarily zero.
This only uses separate instances of (4), with no uniform bound on the other differences.

Clearing denominators in the remaining coefficients preserves the cosets \(rC\), which project injectively with disjoint images.
Hence (5) kills their tensor before projection as well.
The signed geometric quotients work for both signs of \(j\).
C2333 reduces the sum with zero tensor so each output term uses an integer multiple of a single input's left coefficient and at most that input's number of right factors.
Thus the total length bound \(d\) survives for the remainder.
Subtracting each quotient preserves the other difference hypotheses as the maximal rank decreases.
Rank zero permits direct division, and invertibility of \(1-a\) settles a zero difference.

The cited inputs cover the substantive uses I found.
I checked their applicability here and identified no missing source for this proof.
I did not re-audit their proofs or assess completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2355 statement](../../claims/Yin_C_A2355_v1.md#statement) | All hypotheses, generator test, noncyclic case, additive coefficients and length bound. |
| [Finding](#finding) | [C2355 argument](../../claims/Yin_C_A2355_v1.md#argument) | Whole proof through (2)–(5), both division cases and rank descent. |
| [Finding](#finding) | [C2332](../../claims/Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Affiliated calculus, normalization and maximal rank separation on the adjoint equality. |
| [Finding](#finding) | [C2330](../../claims/Yin_C_A2330_v1.md#statement) | Laurent function spaces, lower rank span and its behavior under adjoint and recombination. |
| [Finding](#finding) | [C2333](../../claims/Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Fraction convention, intersection removal and lower rank reduction with integer multiples and individual length control. |
