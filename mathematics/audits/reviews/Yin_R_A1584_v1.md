---
author: Yin
---
# Full norm neighborhoods of restrictions and regular inverses

## Finding

At 2026-12-24T09:42 UTC I independently checked the entire [C1624 proposal](../../claims/Yin_C_A1624_v1.md#decision-initial) for Yin in a separate agent context.
I had no role in its development and used the fixed proposal, its necessary mathematical inputs and the applicable rules.
I received no development discussion, defense or earlier finding on this proposal.
The statement follows at the stated scope, including the coefficient test for \(X\in M_N(\mathbb Z\Gamma)\) and both endpoint failures.

### Uniformity over the restrictions

Inducing an arbitrary subgroup representation and compressing to its identity coset gives precisely evaluation of the subgroup projection.
Taking suprema proves contractivity and gives the reverse norm inequality for inclusions, also on matrices.
The unitary coset action defines a contractive restriction on the full algebra, so finite template approximation is legitimate before examining labels.

Fix a template position and a permutation class \(g_0K_0\), where \(K_0\) is the action kernel.
On sheet \(s\) the translated class is
\[
     (a_s g_0 b_s)(b_s^{-1}K_0 b_s).
\]
The final position determines both original vertices and both sheets, so all contributions there have the same multipliers and distinct classes stay disjoint.
If the finite lift has error \(\varepsilon\), applying \(I-E_\Gamma\) to this entry costs at most \(2\varepsilon\) since it kills the target.
Projecting onto the displayed coset, undoing the two multipliers and projecting onto the earlier good sets \(a_t^{-1}\Gamma b_t^{-1}\) cannot increase that bound.
These last sets are cosets in the ambient group even if they extend outside the template group.
The resulting sums are supported in the template group and count each offending label exactly once.
The additional error is at most \(2k^2d!d\varepsilon\), uniformly bounded by a constant times \(\varepsilon\) at fixed size.

### Approximate eigenvectors and the two orbit tests

The translates of all coordinates form a countable family of bounded vectors.
On any subsequence their inner products admit a simultaneous subsequential limit, defining a unitary action by left translation on the completed quotient.
Uniform full norm approximation transfers the residual to this action since the vectors have norm one.
Replacing the target Gram by the approximating Gram costs at most the matrix error times the sum of the two matrix norms.
Condition (1) therefore forces both the projection off the first-factor line and each fixed group difference to tend to zero.
This argument needs no uniform spectral gap.

Once the input partition is fixed, the component projections commute with the limiting augmentation Gram, so simplicity confines \(w\) to one component.
After tree normalization the identity coset vector is fixed by all its labels and their inverses.
Undoing the input transport preserves the residual and makes any one nonzero coordinate \(w_i\) times a coset vector.
A generator moving that coset would give a difference of norm \(\sqrt{2}|w_i|\).
Finite generation makes the coset eventually fixed by the whole group, and transitivity forces \(\Lambda_j=\Gamma\).

The return paths in C1621 identify this group with the selected sheet stabilizer.
For a second orbit the isometry there intertwines each edge and its inverse, so it carries the entire Gram residual isometrically, also after induction and undoing the transports.
Its image has disjoint input support from \(w\) and hence distance one from the required first-factor line tensored with the representation space.
This excludes a second orbit along any infinite subsequence and gives index \(d_j\) in the finitely generated return group.
An isolated selected input also fits the argument with trivial return group.
The torsion-free and ends hypotheses of the index bounds are exactly those in C1621.

### Changes, coefficients and examples

The extra block adds no eigenspace at the tested value.
Unitary changes transport the input line by the inverse right change at augmentation, and invertible changes suffice for kernels.
This gives a neighborhood for each fixed resulting target.
For the coefficient test, every regular coefficient functional is bounded by the full norm, so finite approximation preserves the strict margin.
Each lifted copy has the same collected coefficient, within \(1/2\) of a unique integer, and a missing coefficient must correspond to zero.
Rounding downstairs therefore recovers the integral target exactly.

The fixed \(V_*\) has trivial abelianization and satisfies the presentation and torsion hypotheses.
Its free product with the infinite cyclic group is nonfree with infinitely many ends and at most three generators, so the index bound gives one.
The three-term pencils at \(\theta=2/409\) have summable inverses and hence are invertible in the full algebra.
The triangular eliminations, constant matrix pivots and permutations of C1483 have finite support in both directions after substituting \(huh^{-1}\) for the second letter.
Thus \(B^{-1}\) is summable as well.
The two letters still freely generate, preserving the regular gap of C1621 and its logarithm comparison for \(Z\).
Since \(M\le N\le cM\), the bound \(-M^{1+\alpha/205}+O(N)\) implies the claimed bound with exponent \(\alpha/410\) for large \(M\).
The two terms \(9B\) and \(-BB^*B\) each cost at most 27 signed occurrences per row or column.

The rows of \(C^j\) are finite probability distributions.
Convexity of \(z\mapsto |z|^{p/2}\) for \(p\ge2\) and the regular gap give \(\|C^j\|_p\le r^{2j/p}\), with the conjugate exponent in place of \(p\) below two by symmetry.
Since truncating \(B^{-1}\) in coefficient sum also approximates it in every regular operator norm, the inverse \(\frac{1}{9}\sum_{j\ge0}C^j B^{-1}\) belongs to the group-ring closure throughout the open range.
At infinity the constant vector is killed, and on \(\ell^1\) the column sums force every output to have total sum zero.

### Source scope

The cited project inputs cover the uses above.
I checked the index and logarithm interfaces against the [ends and generator results](../literature/Sta71/Yin_U001.md#sta71-u001) and [bounded multiplicativity](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) used by C1621.
The latter applies to regular invertibles with the normalized trace, then multiplication by \(N\) restores the summed trace.
I found no missing substantive source input.
I used the established pencil construction and group existence results at the indicated scopes without reauditing their underlying constructions or the original external proofs.
This finding covers C1624 alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1624_v1.md#statement) | All quantifiers, allowed changes, integral coefficient test, fixed group, logarithm, sparsity and inverse assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1624_v1.md#argument) | Entire proof including uniform deletions, limits in varying representations, both orbit tests, coefficient rounding and regular estimates. |
| [Finding](#finding) | [C1621](../../claims/Yin_C_A1621_v1.md#decision-reviewed-full-restrictions) | Restriction, induction, return groups, transfer of both adjoints and residuals, changes, index bounds and cubic construction with its gap and logarithm. |
| [Finding](#finding) | [C1620](../../claims/Yin_C_A1620_v1.md#decision-reviewed-weighted-inverses) | Fixed finitely presented group, three-term pencil, unweighted summability and loss at the specified parameter. |
| [Finding](#finding) | [C1483](../../claims/Yin_C_A1483_v1.md#decision-reviewed-cubic-covers) | Linear size and finite support of auxiliary factors and their inverses through the letter substitution. |
