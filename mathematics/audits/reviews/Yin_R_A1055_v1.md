---
author: Yin
---

# Independent review of coset restrictions and the half-rank sign obstruction

## Finding

At 2026-12-21T14:18 UTC I reviewed the complete statement and argument of C1098 v1 at Git blob `5a1258a98ee2ee3c767ca7e74fb8f516f5217c09`.
I worked as an isolated agent with no role in developing the proof.
I formed initial findings from the mathematics and necessary inputs before consulting assessment rows, without prior review conclusions or proposer discussion.
The argument establishes the stated restrictions, including (1)–(8).
It leaves open the invertible compression alternative in C1092 and does not exclude every exceptional sign case.
This finding concerns the Claim alone.

The finite solution argument of C1092 works for the joint system in \(v,w\).
In affiliated columns, the condition \(C^*v\in\operatorname{im}D^*\) cuts out the orthogonal complement of the output space by the kernel projection of \(D\).
This validates density on both sides without assuming a closed Hilbert space range.
Right translates of the finite test vectors therefore detect every column.
Different cyclic classes have finite overlap even after the left translations from any one test row, so the tested output of each class is finite.
A common rational null column would clear to a nonzero finite vector invisible to every row.
The resulting invertible subsystem gives rational coordinates, and a genuine circle pole already violates square integrability.

I checked the reduced assembly map and Corollary 1.3 in the publisher TeX of HK97, and Definition 3.5, the Kaplansky trace and Theorem 6.3 on pages 9 and 18–19 of the author PDF of BCM04.
For countable amenable \(H\) the degree-zero map is onto, and torsion-freeness gives \(\Lambda_H=\mathbb Z\).
The induced trace on a projection class sums the diagonal group traces.
I accepted these source statements without auditing their proofs.

The coset coordinates respect right subgroup translations even for nonnormal subgroups.
The diagonal coefficients of \(b_E-b_E^2\) at the coset representatives sum to \(B_b(E)\).
Generation for each projection forces positive boundary on every proper nonempty finite set, giving strictness in both spectral estimates and the uniform comparison by fixed words.
Every occupied block for a proper subgroup uses strictly fewer terms, so the finite kernel criterion justifies successive elimination.
The singleton case gives the left coset bound, and adjunction gives the right coset bound.

At half rank the two affiliated images for \(1\pm u\) span the module and their dimensions sum to one, forcing their intersection to vanish.
The bounded inverse test would yield an idempotent whose range projection has the same forbidden trace, even before imposing selfadjointness.
In the exceptional case the normalized denominators yield finite covers, and finite solutions to \(p^*\xi=q^*b\) approximate the required pair over the common subgroup.
In the locally cyclic reduction, each coincidence for fixed translated cosets differs from the chosen representative pair by a common right multiplier.
Its membership tests agree because a nonidentity multiplier places both subgroups in the same class with the same power condition.
Thus injectivity kills the outside part, and inversion of the support gives the claimed odd conjugate intersection.

The odd differences fix weight sums and the even differences fix weight differences.
The extreme coefficients give equal widths and the same row identity at the endpoints, including width zero.
With both row products invertible, a right inverse for the first row forces the odd multiplier to be selfadjoint, and the second product forces a gap at zero.
Its positive projection would have trace one half.
For two levels in each parity the factorization uses a full-rank mixed pair and gives a smaller nonzero support of rank one half.
For actual heights, conjugation negates the character, giving the stated right cocycle and excluding width zero by generation.
The shifted compression is isometric on a subspace of dimension \(n\), so its trace estimate bounds the moment truncated at \(n+w\) by \(w\).
Monotone convergence yields (8).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1098_v1.md#statement) | All hypotheses and conclusions, including every nontrivial sign and both endpoint tests. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1098_v1.md#argument) | Complete proof from finite outputs to the height moment. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_A1098_v1.md#scope-for-the-zero-divisor-question) | Surviving cases and the projection support hypothesis. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Finite solutions, output projections, the kernel criterion, generation, finite abelianization and the exceptional unitary. |
| [Finding](#finding) | [C134](../../claims/Yin_C_A0134_v1.md#decision-coamenable-annihilators) | Left coset coordinates, finite convolution blocks and summed trace. |
| [Finding](#finding) | [HK97](../literature/HK97/Yin_U001.md#amenable-assembly) | Corollary 1.3 for countable amenable groups. |
| [Finding](#finding) | [BCM04](../literature/BCM04/Yin_U001.md#assembly-trace) | Theorem 6.3 and the torsion-free trace specialization. |
| [Finding](#finding) | [C7](../../claims/Yin_C_A0007_v13.md#clearing-cyclic-denominators-in-the-vertex-matrices) | Circle poles and continuity of rational coordinates. |
| [Finding](#finding) | [C19](../../claims/Yin_C_A0019_v1.md#compression-to-the-occupied-cosets) | Boundary trace calculation and its validity for arbitrary subgroups. |
| [Finding](#finding) | [C37](../../claims/Yin_C_A0037_v1.md#statement) | Invariant extension and reversal of the index-two subgroup character. |
