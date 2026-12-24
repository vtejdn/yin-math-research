---
author: Yin
---
# Independent review of the single moving power test

## Finding

At 2026-12-24T07:23 UTC I found the full [C1603 proposal](../../claims/Yin_C_A1603_v1.md#decision-initial) correct in both scopes.
I reviewed the fixed statement and proof in isolation as an agent outside their development, then checked the cited mathematical interfaces.
I received no development discussion, defense or earlier review of this proposal.
The finding covers the conditional construction and the equivalences, leaving the underlying integrality question open.

### The scalar kernel

Equality for the contraction \(1-f\) forces any \(D_0\)-kernel vector to be fixed by the bilateral shift, hence zero.
Finiteness gives the affiliated inverse.
Writing \(u=Vy\), expansion gives
\[
  \|y\|^2=\langle f\xi,\xi\rangle+\langle(1-f)u,u\rangle
                -\|[f(1-f)]^{1/2}(\xi-u)\|^2.
\]
Substituting \(\|u\|=\|y\|\) gives all three terms of (5), so the densely defined output extends contractively.
Affiliated elimination in (6) gives the scalar kernel dimension.
The restricted coordinate map from the Hilbert block kernel is injective with image in that scalar kernel.
Polar decomposition and faithfulness of the trace therefore give equality after closure, even for an unbounded auxiliary inverse.

For \(|\lambda|>1\) contractivity excludes nonzero input.
At modulus one, (5) forces \(\xi\) onto the one-eigenspace and \(u\) onto the sum of the endpoint spaces, giving (7).
The countably many commuting level operators admit the asserted common spectral representation on the separable base space.
On each relevant fiber a nonzero marked coordinate must have a next mark, since a constant nonzero tail violates square summability.
The next-mark map followed by subtraction of \(n\) is strictly increasing on the nonzero coordinates and preserves their moduli by (8).
Any nonfixed point would yield infinitely many distinct coordinates of the same positive modulus.
Thus the spacing is \(n>0\), the phase is one, and the nonzero transported value forces every intervening lamp value to vanish.
Conversely the finite sum for \(y\) solves both equations on the entire indicated closed subspace.
Left convolution sends level \(a\) to \(a+1\), giving \(V^{-i}fV^i\) for the lamp tested after \(i\) steps.
Distinct sites give the product trace in (4), including the empty interior for \(n=1\).
In particular \(f=0\) gives no coincidences and \(f=1\) gives precisely \(F=V\) with full kernel at \((n,\lambda)=(1,1)\).

### Fixed data and equivalences

For the trivial central subgroup, [C1394, (2)](../../claims/Yin_C_A1394_v1.md#common-dimensions-and-group-operations) and its [first scalar calculation](../../claims/Yin_C_A1394_v1.md#an-actual-half-projection) give an injective stacked column and a rational contraction of nullity \(\delta\in(0,1)\).
In C1396 the finite products and sums give \(0<m\delta^l=\theta<1/2\).
The [free row estimate](../../claims/Yin_C_A0780_v1.md#comparing-two-subspaces-with-free-letters) applies with \(N(1-\theta)>1\), and the [free conjugate construction](../../claims/Yin_C_A0429_v1.md#halving-an-unknown-nullity) gives equal endpoint masses with actual inverses.
These finite choices preserve recursive presentability for finitely presented input without computing the dimension.
The origin generators and shift generate the restricted wreath product, whose torsion-free base and infinite cyclic quotient exclude torsion.
In the recursive case the lamp relations and commutations with all nonzero translates can be enumerated.
I checked and accept [Chiodo, arXiv v4, Theorem 3.9, p. 6](../../literature/pdf/Chi14--arxiv-v4.pdf#page=6) at precisely this scope, without reauditing its proof.
Right cosets preserve the regular trace calculation for both the finite support reduction and the single embedding into \(U\).

The auxiliary system construction uses only algebraic block operations over the coefficient ring, so it preserves rational coefficients without a soficity hypothesis.
Adjoints preserve the division closure, and the injective initial column blocks of a unit give invertible leading Gram blocks and hence actual scalar pivots.
Eliminating \(h,w\) in (9) yields exactly \(F-\lambda V^n\).
Clearing only the fixed rows leaves the moving coefficient unchanged.
Copy and partial sum equations give a unique lift with coordinate projection as inverse, adding one row per new variable.
Each occurrence has at most two equality constraints besides its use, and every partial sum has at most two uses counting its definition.
Thus the three-term bounds and single moving position hold simultaneously.

Restoring one row costs zero or one under integrality, including when the deleted row was the only row.
Two zero costs force \(e_j^*P=0\) by injectivity of the difference of distinct shift powers, giving zero cost everywhere.
This proves the exception bound and both weaker tests.
With equal endpoint masses the same fixed data give \(\theta^{n+1}\), strictly decreasing to zero with three distinct initial values, contradicting all three tests.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1603_v1.md#statement) | Both scopes, all four conditions, (1)–(4), sparsity, kernel projection and division closure. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1603_v1.md#argument) | Whole proof including (5)–(9), domains, all powers and phases, group choices, linearization and the converse tests. |
| [Finding](#finding) | [C1396](../../claims/Yin_C_A1396_v1.md#decision-reviewed-endpoint-circuits) | Two endpoint masses at trivial center, rational operations and recursive presentation. The periodic marker is a comparison only. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Universality for recursively presentable torsion-free groups. |
| [Finding](#finding) | [C347 v3](../../claims/Yin_C_A0347_v3.md#an-actual-linear-system-and-its-spectral-comparison) | Actual auxiliary systems and kernel dimensions only. |
| [Finding](#finding) | [C132](../../claims/Yin_C_A0132_v1.md#argument) | Gram elimination for affiliated units over a division closure. |
| [Finding](#finding) | [C17 v2](../../claims/Yin_C_A0017_v2.md#statement) | Comparison with growing matrix size on one infinite wreath product. |
