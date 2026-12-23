---
author: Yin
---
# Relative property (T) and separation of regular representations

## Finding

At 2026-12-23T09:39 UTC I found the full statement of [C1387 v1](../../claims/Yin_C_A1387_v1.md#decision-initial) supported by its argument, including the moving atom applications and the example.
I reviewed the proposal dated 2026-12-23T09:32 as an isolated agent with no role in its development.
I read the statement and proof, then the cited mathematical inputs at the scopes below.
I received no development discussion, author defense or prior assessment of this proof.
I checked the interfaces of the accepted inputs without reauditing their entire proofs or assessing Task completion.

### Finite tests

The direct sum argument works for each \(\delta>0\) because the lower bound \(\delta\sqrt r\) on the distance in the first \(r\) coordinates still forces unbounded displacement on \(H\).
This avoids assuming that the orthogonal complement of the \(H\)-fixed space is \(G\)-invariant.
The minimum norm point of the closed convex hull of the orbit is fixed and has the same fixed component as \(1\), so it is the projection \(y\).
The contraction bound puts \(y\) in \(N\).
Its polar part identifies the two corners, and right multiplication of \(1-y\) by the initial kernel projection bounds the trace of that projection by \(\|1-y\|_2^2<\delta^2\).
This gives the stated trace norm estimate by adding the two positive remainders.
The displacement is at most \(2\|1-y\|_2\).

Countable dense samples on successive finite tests thus approximate restrictions uniformly on \(H\) and measures in total variation, so null sets for the mixture are null for every measure.
In dimension \(d\), a missing corner would cost at least \(1/d\).
Compactness of the ambient tuple space gives finitely many classes.
With finitely many generators the real parameter box of C808 preserves every relator simultaneously, including for infinitely presented groups.
Algebraic specialization close on the test and adjoining the finitely many entries and their conjugates give one number field.

### Simultaneous separation

Countable Gaussian coordinates suffice since each orbit is countable.
Summability of the event boundaries gives an almost surely finite product of nontrivial factors at each group element, uniformly in the choice of threshold.
The cocycle extends by freeness, and multiplication on Fourier coordinates implements the indicated automorphism.
The crossed product trace is faithful even if the action has a kernel.
Infinite conjugacy classes eliminate the Fourier coefficients of a central element away from the identity, and mixing of the shift on the copies makes the remaining coefficient scalar.
The uniform variables give diffuseness and the factor \(|s-t|\) in the rank bound.
The summable tolerances can be made arbitrarily small on the prescribed finite set.
Trace isometry extends continuity from finite sums, while the relative inverse estimate and the two rank approximation errors give the asserted continuity on the affiliated subrings.

In each block an average below \(1/4\) forces at least \(r/6\) terms at most \(1/2\), hence boundary probabilities at least \(1/3\).
This forces escape from every finite set.
For a Fourier label outside \(G\), malnormality leaves at most one possible conjugator in \(G\).
For a label in \(G\), the matching translation fixes each uniform variable and preserves the block indices.
Between the thresholds the two signs of the active difference have equal probability, giving conditional mean \(1-p_n(h_r)\).
Outside that interval the modulus bound one suffices.
Independence on the unused block gives decay by \((1-|s-t|/3)^{r/6}\), including the endpoints.
For \(s\ne t\), weak convergence rules out a nonzero intertwiner and gives the lower bound \(\sqrt2\) for each fixed conjugating unitary.
For the identity conjugator all trace factors are nonnegative, giving equality.
The uncountably many separated restrictions disprove separability even for the regular trace modulo conjugacy.

### Applications and scope

Restriction to a countable subgroup preserves the witnessing atoms.
Thus no nonidentity element of \(A\) has a finitely generated witness in the sense of C547, and \(A\) is torsion-free.
For C1374 one can include the labels of each approximation sequence, bounded transform and finite polynomial data in the countable reduction.
Independence over the full fraction field implies independence over the smaller field, as needed for the right tensor factors.
The homomorphisms fixing \(A\) preserve the atoms from C807 and C808.
Finite sets in C807 use only finitely many fixed coefficients, so their bounded outputs lie in a von Neumann algebra with separable trace Hilbert space.
C808 needs just one varying eigenvalue per element, with dimension allowed to depend on that element.

The shift extension is torsion-free since the shift group, the multiplier group and the translations are torsion-free.
The probability on the quotient has finite support, so only finitely many section errors need control in the normal subgroup, and taking square roots gives almost invariant regular vectors.
Every \(H\)-orbit is infinite.
Conjugacy to all positive powers makes each positive moment equal to the mass at \(1\) by Cesàro averaging.
Fourier uniqueness and mixing the two representations give exactly the claimed segment of laws.
Thus the path criterion need not give moving atoms.

The [source notes of C533](../../claims/Yin_C_A0533_v1.md#sources-and-scope) identify the relative property convention and the convex hull and polar decomposition method.
The example proves the extension step for amenability directly.
I flagged the attribution of that standard step for a separate source check by the responsible researcher.
No external amenability assertion is needed for the proof.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1387_v1.md#statement) | All hypotheses, separability criteria, estimates, paths, character consequences and strictness example. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1387_v1.md#argument) | Whole argument from the finite tests through the spectral laws of the affine example. |
| [Finding](#finding) | [C533](../../claims/Yin_C_A0533_v1.md#decision-reviewed-relative-rigidity) | Finite test with a nonzero fixed vector. |
| [Finding](#finding) | [C540](../../claims/Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | Direct sum distance argument and faithful crossed product trace. |
| [Finding](#finding) | [C797](../../claims/Yin_C_A0797_v1.md#decision-reviewed-rank-gap) | Independent Gaussian actions and the angle formula for event boundaries. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Rank bounds for regular operations and relative inverses. |
| [Finding](#finding) | [C808](../../claims/Yin_C_A0808_v1.md#decision-reviewed-transcendental-eigenvalues) | Real parameter box, algebraic specialization and variation of a single eigenvalue. |
| [Finding](#finding) | [C547](../../claims/Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | Gaussian coordinates and the trivial witness subgroup case of the cut and support conclusions. |
| [Finding](#finding) | [C1374](../../claims/Yin_C_A1374_v1.md#decision-reviewed-algebraic-transport) | Countable reduction for relative algebraic closure, roots and the tensor injection. |
| [Finding](#finding) | [C807](../../claims/Yin_C_A0807_v1.md#decision-reviewed-character-arc) | Joint eigenspace and fixed regular coefficients for the receiving group test. |
