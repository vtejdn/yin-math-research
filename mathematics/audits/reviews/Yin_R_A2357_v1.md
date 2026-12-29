---
author: Yin
---

# Independent review of recovery with overlapping finite orbits

## Finding

At 2026-12-29T16:54 UTC an isolated agent for Yin independently checked the whole [initial proposal of C2387 v1](../../claims/Yin_C_A2387_v1.md#decision-initial), dated 2026-12-29T16:51 UTC.
The reviewer had no part in development and received the fixed proposal, the applicable rules and the necessary dependency texts without development discussions, defenses or prior review findings.
The statement and proof pass at the stated scope.

### Recovery on cosets

Restricting to fewer active columns extends each kernel vector by zero.
Disjointness forces the coefficient of every basis vector meeting a deleted column to vanish, and a surviving singleton set of finite directions stays a singleton.
For the sum row each nonzero kernel vector needs at least two coordinates, so \(m-1\) disjoint supports on \(m\ge3\) active columns are impossible.
At \(m=2\) the single support has signs \(1,-1\), giving exactly (2).

For a finite column restriction, retaining all reached rows allows extension of a kernel vector by zero.
The partition by \(J_i\) is invariant under the commuting factors, so the infinite-orbit factors cancel on finite support.
The last rows then kill all components with more than one finite direction.
With a single finite direction the twisted cycle has a nonzero scalar as its \(n\)-th power, hence a square-free annihilating polynomial even at a nonunitary character.
Its homogeneous difference power therefore imposes invariance.
Taking phases respects monomial transport and the common scalar times signs on each disjoint support, including zero scalars.
The resulting unitary kernel vector contradicts the regular lower bound, which extends from almost every character to every character by continuity on finite vectors.
The maximal-ideal argument covers every specialization since the residue field is finitely generated over \(\mathbb Q\) and embeds into \(\mathbb C\).
Thus the full minors generate the unit ideal and the adjugate formula acts on arbitrary fibers by rational sums of transports.

Inverting infinite-orbit factors successively confines each intermediate support to finitely many finite intervals because both tails vanish.
The marks therefore involve finitely many positions and edge endpoints, including a marked return to the same vertex on an orbit of length one.
Off the marks, the polynomial on the lifted orbit vanishes if one zero repeats and is constant when bounded.
This uses only the local calculation of C2377, without its global nonamenability hypothesis.
Together with the signed supports it gives propagation of zeros and, for unitary transports, equality of norms.
An infinite component must vanish in either solution class.
An unmarked finite component avoiding the boundary keeps whole signed supports and entire orbits of the unique finite direction at each vertex.
Its restriction extended by zero solves every homogeneous row because the other factors commute with the corresponding difference.
The finite left inverse kills this solution.
Only finitely many finite components touching marks can contribute, giving one support bound before any fiber map is applied.

### Descent, coefficients and equality

The projection kills \(DY\), so the small tail on the last block passes by contraction to all output coordinates along a common sequence.
In C2348 the free abelian kernels and lifted coefficient subgroups used at each descent lie inside the previously allowed preimages.
The gap passes to the trivial character and gives the same norm approximations for the projection blocks.
At zero projected output the finite remainder has a square summable preimage, now finite by recovery.
The corner estimates in C2348 (6)–(11) concern one output coordinate with finitely many bounded left coefficients, unchanged by the number of last rows.
Countably many coordinates suffice in the subgroup of the labels.

After normalization, C2332 (3) applies to the adjoint equations with trivial coefficient subgroup at the largest rank, with ordinary equality at rank zero.
The leading map intertwines every change of origin, hence also the rational recovery on the support of the entire original column.
The same lift works almost everywhere in the angular parameter.
Monomial multiples and sums cannot raise the maximum order at any translate, so removal of the selected leading image gives the strict decrease used in C2348.
This yields (6) with positive rank groups drawn from subgroups of the original right groups.

The finite residual in (6) puts \(Y_i\) in \(\mathcal A\).
Each intermediate product of remaining factors on \(Y_i\) is still there, as required for C2371 v2 (3).
Successive divisions preserve the additive coefficients and cost at most \(n_i\) extra factors in total, with the stated conjugations.
Integrality of \(R\) now permits the case \(r=0\) of C2348 on each entry of \(T\).
For the shorter representation, \(D(Y-Z)\) is finite by (6)–(7), so \(B_DD=1\) and recovery at the trivial subgroup make \(Y-Z\) finite.
This ensures the auxiliary solution uses only allowed positive rank groups.
In the second descent recovery agrees with that solution modulo lower ranks by uniqueness, while C2333 (1) keeps the right side within the original lengths and powers with rational combinations of weights.
At \(T=0\) the lifted equations are abelian fraction relations, so C2333 (4) and the word identifications suffice even if the destination loses the gap or orbit restrictions.

### Uniform bounds and example

Violations of (2) have finite witnesses in words and positive powers, and rational finite tuples detect failure of the prescribed gap.
Right translations only conjugate the second lists.
For each kernel vector, fixing its rational weight substitutions in the shorter lift gives rational equations by C2334.
Summing the resulting subspaces for a basis gives the full kernel.
Rational witnesses can be enumerated without recognizing infinite orbits, and the triangular moment tests still use invertible diagonal factors in their actual order.
This supplies the effective cover for the mixed formats with the original promises of C2364 and C2377.
The separate additive conclusion applies to every bounded linear combination of product entries with common first lists, as required for the integer coefficient formulas for the projection.
The two ordinary systems in C2364 consequently retain their kernel comparison, and the spectral truncation counts all inverse factors, including repetitions.
This gives its estimates through (7), including the displayed height bound in C2387 under the solution hypothesis.

In the example the residue modulo six rules out every nontrivial torsion projection of an element of \(L\) with zero first coordinate.
Cyclic reduction also preserves torsion-freeness on adjoining the free factor.
The reduced words in the two products of conjugate involutions retain their nonzero indices, so their lifts form a free pair.
Projection onto the last factor excludes any return of \(c\), while \(a^2=b^3\) gives both other returns.
The free pair estimate of C2338 makes the third component asymptotically orthogonal to the others.
The sum row then forces it to vanish in norm and forces the first two components to be asymptotically opposite with nonvanishing norms.
Normalizing one would give almost invariance under the lifted free pair, contradicting the same estimate.

The cited project inputs match the uses below, with no unresolved source issue identified in those uses.
The review accepts the fixed dependencies at their stated interfaces and does not reassess their full proofs or source histories.
It establishes neither existence of a generalized inverse in these formats for arbitrary matrices nor completion of a Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2387 statement](../../claims/Yin_C_A2387_v1.md#statement) | Both row conditions, tail implication, two representations, equality transfer and conditional generalized inverse conclusions. |
| [Finding](#finding) | [C2387 argument](../../claims/Yin_C_A2387_v1.md#argument) | Whole proof from finite restrictions through the two descents, uniformity and torsion-free example. |
| [Finding](#finding) | [C2348](../../claims/Yin_C_A2348_v1.md#decision-reviewed-successive-products) | Quotient induction, critical lattice and corner estimates, removal, second descent and tail test for abelian fractions. |
| [Finding](#finding) | [C2377](../../claims/Yin_C_A2377_v1.md#decision-reviewed-interpolation) | Homogeneous finite orbit calculation and alternative pair formats with their promises. |
| [Finding](#finding) | [C2332](../../claims/Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Separation modulo lower ranks on normalized adjoint equations. |
| [Finding](#finding) | [C2333](../../claims/Yin_C_A2333_v1.md#decision-reviewed-retained-directions) | Length and direction control in rank reduction and positive word certificates. |
| [Finding](#finding) | [C2371 v2](../../claims/Yin_C_A2371_v2.md#decision-reviewed-normal-abelian) | Repeated single-direction division with the original additive coefficients. |
| [Finding](#finding) | [C2338](../../claims/Yin_C_A2338_v1.md#decision-reviewed-two-directions) | Testing the gap and orthogonality for free pairs. |
| [Finding](#finding) | [C2334](../../claims/Yin_C_A2334_v1.md#decision-reviewed-uniform-fractions) | Rational certificates and the strict moment tests for the finite cover. |
| [Finding](#finding) | [C2364](../../claims/Yin_C_A2364_v1.md#decision-reviewed-row-bounds) | Mixed formats, effective tests, projection and support, ordinary systems and spectral estimates (3)–(7). |
