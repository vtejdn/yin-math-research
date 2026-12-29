---
author: Yin
---

# Cyclic difference equations and specialization of the scaling relation

## Finding

On 2026-12-29T05:06 UTC an isolated agent outside proof development independently checked the full [C2251 v1 argument](../../claims/Yin_C_A2251_v1.md#argument) for Yin.
The input through the initial decision at 2026-12-29T05:04 UTC had Git blob b292c8682b8dadad3575280159d2816d6a31e2e3.
I read the proposal and its specified inputs without development discussions, defenses or prior reviews.
I find both statements proved at the stated scope.

The near-kernel argument gives Følner sets even for twisted powers, since taking absolute values removes each phase after the power estimate.
The arc test transfers both the norm bound and the lower bound for \(H\) to every fiber.
In particular (6) supplies continuous numerator vectors by uniform approximation.
The projection meet costs \(O(\sqrt\delta)\) in the scaled norm of the selected term.
No commutation of projections is needed to restrict a competing truncated inverse from \(p\) to \(P\).
Orthogonality of centered cyclic functions gives the extra \(\epsilon^{1/2}\) even at equal order, so fixing \(\delta\) first justifies (7).

On infinite orbits square summability kills both polynomial tails.
On homogeneous finite orbits normality reduces a powered kernel to the first difference kernel.
Deleting the finitely many exceptional edges leaves constant modulus on each component.
Only finitely many components meet deleted edges, and on untouched components the fiber gap kills the entire restriction.
Thus each lift is finite and Laurent division decreases the chosen pole order without changing other directions.
The final equation on the group has only infinite orbits, which also handles initially polynomial data.
Scalar diagonal differences allow the same argument in every entry.

Refinement by a common power preserves detection of principal parts by Laurent recombination even in characteristics dividing the index.
For a fixed vector under \(l\), a common positive power stabilizes every occupied coset.
An intersection across directions would conjugate this power into both cyclic subgroups.
The resulting disjoint cosets isolate each nonzero rational function, which cannot be invariant under a nonconstant monomial.
This proves the injectivity used after specialization.
In the amenable case the two translate spaces each exceed half the ambient dimension, and right injectivity modulo each prime permits primitive normalization of their common multiple.

The permitted specializations follow by the primitive polynomial criterion or transcendence.
If all variables were nilpotent after reduction, a full spanning minor in sufficiently high degree would lift to a nonzero complex minor, contradicting the original solution.
In (9) injectivity forces the reduced \(Z\) to vanish, leaving a nonzero rank-one array as in (10).
Its factors retain the required support inclusions.
For rational data uniqueness gives rational coordinates.
If any denominator contained \(p\), clearing the least necessary power of \(p\) would give a nonzero vector in the kernel of \(a\) modulo \(p\).
Independent primitive rescaling therefore gives the asserted actual reductions.

In (5) one can refine using only denominators built from conjugates of powers of \(h\).
In a division ring embedding all those denominators would be units and the four nonzero factors could not have zero product.
The condition on \(d\) separates right directions across columns.
For \(w=1\) the alternative on \(b\) separates left directions across rows, so distinct cells cannot share an infinite refined coset.
Either test forces each cell fraction to be a Laurent polynomial when \(w b'\ne0\).
Splitting by the minimum order at one leaves two nonzero factors by distinct cosets, and \(w b'=0\) already suffices.
Switching at \(1/64\) correctly exchanges the support tests.
The Laurent denominator rewrite preserves nonzero numerators by injectivity along infinite cyclic cosets and applies the tests to the rewritten supports.

The specified source coverage suffices.
I used the residue field theorem at the recorded statement and checked its application to the finite type algebra with one inverse adjoined, without reauditing the source proof.
I checked the two project inputs only at the interfaces below.
This finding gives necessary conditions and does not resolve the [A0006 contract](../../tasks/Yin_T_A0006_v2.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2251_v1.md#statement) | Closure with the given phases and order bounds, matrix entries, residue fields, both support tests, reversal and Laurent denominators. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2251_v1.md#argument) | Full proof from the gap and fiber equations through finite support, both denominator cases, specialization and ordinary products. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#residue-fields-of-finite-type-algebras) | Finite residue extension for the localized finite type algebra over either base field. |
| [Finding](#finding) | [C2248](../../claims/Yin_C_A2248_v1.md#decision-reviewed-cyclic-comparison) | Laurent denominator rewrite and projection estimates with bounded coefficients and continuous fibers, without a height. |
| [Finding](#finding) | [C2186](../../claims/Yin_C_A2186_v1.md#decision-reviewed-prime-reduction) | Single intervening cyclic denominator and the splitting in (3) over the specialized field. |
