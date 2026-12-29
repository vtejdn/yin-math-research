---
author: Yin
---

# Independent review of direction and coefficient control for abelian fractions

## Finding

At 2026-12-29T13:13 UTC I found the full statement of [C2333 v1](../../claims/Yin_C_A2333_v1.md#decision-initial) proved by its proposed argument.
I reviewed the 13:11 UTC proposal for Yin as an isolated agent with no role in its development.
I received the fixed proposal and checked its cited inputs at their uses, without development dialogue, author defenses or prior findings on the proposal.
I took the selected separation theorem of C2332 as an input.
This review covers neither a fresh proof audit of that theorem nor completion of the broader Task.

### Lattice reduction

One injective height on the lattice orients all terms and all smaller rank representations at once.
Reversal, passage to common multiples and the telescoping identity for signed integer powers use integral Laurent numerators.
Each cancellation trades one factor for one factor and decreases the sum of the multiplicities away from the distinguished direction in the chosen dependence.
Once a direction disappears the next dependence has fewer available directions.
This proves termination with the stated length and origin of each term.

Clearing denominators identifies almost everywhere equality with Laurent polynomial equality by Fourier uniqueness.
The positive expansions have finite support below each height bound, and expansion of each translate in the definition of \(\mathcal L_{<}\) stays in its subgroup coset.
Consequently, after setting aside the smaller rank terms, the full rank sum vanishes away from finitely many proper affine subspaces.
On a fixed coset of the intersection of the full rank lattices, membership in every contributing translate is constant.
Deep in a smaller cone inside any chamber, avoiding the parallel directions of the exceptional subspaces, all translated signs agree with the homogeneous signs.
This region contains arbitrarily large balls, hence grids of arbitrary size in that coset, also in rank one.
Interpolation in each variable gives a polynomial identity on the whole real space for this coset and chamber.
The common perturbation selects a single such identity at a wall, evaluated at the original point in its original coset.

For each coordinate the new cut is an integer threshold because \(\ell_j(y)=q_j+\ell_j(b)\) and the perturbation resolves equality.
Telescoping the cuts restricts one coordinate to finitely many values.
The binomial polynomials have integer values even at negative integers, and each remaining shifted ray differs from the original ray by an integral Laurent polynomial.
Thus each correction loses a direction and retains an integer multiple of its own coefficient, even if the original coefficients are linearly dependent.

### Subgroup and transfer assertions

The common power kills finite torsion while preserving the infinite order of each direction.
At each return \(b=xhx^{-1}\), cancellation removes one left factor and puts one inverse difference on the right.
The endpoint translations commute with the return elements in the original abelian group, so all absorbed \(h\)'s on the branch lie in the same conjugate abelian group.
After the returns, finite-index splitting and collection give equal groups within each top rank commensurability class and distinct double cosets for each group.
Translation of the endpoint by the abelian group and right multiplication by \(H\) preserve transversality for every remaining subgroup.

C2332 (3) therefore applies to the actual vector in the finite span of the right coefficients.
The lattice conclusion can be used on the original list in this span, so no change of coefficient basis enters the integer operations.
The largest rank drops, and the only further operations on the right coefficients are left multiplication by elements of \(H\) and integral combinations.
With the target set aside until rank zero, separation on the coset \(H\) recovers the target with the same length bound after conjugating the commuting factors.
For trivial \(H\) it recovers each group ring coefficient separately, including the case of length zero.

The finite equalities preserve the word descriptions, the returns and the changes of representatives.
For a lattice replacement the cleared polynomial identity has fixed vector coefficients and survives substitution of commuting labels even if the lattice map loses injectivity.
Evaluation sends each tensor to \(f x\eta\) in that order.
The lattice denominators are powers of the promised labels, and the temporary inverse for a return is justified by conjugacy to the fixed infinite-order \(h\).
The final identities in \(U_H\) persist under subgroup inclusion.
This proves the finite witness for each given relation without requiring preservation of transversality or distinct cosets.

### Source scope

I verified the edition and cited passages of Milev, arXiv:0910.4675v3, on pages 1 and 5–10.
Lemma 2.1(b,c), Lemma 2.2 and equation (5) give the cited comparisons for elongation, termination and binomial coefficients.
C2333 supplies its own calculations, including the translated cosets and the correction at the walls.
C764 (11) gives the stated cyclic comparison with a wider class of functions in one variable.
I found no missing source input at these uses and made no external proof audit or priority determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2333 statement](../../claims/Yin_C_A2333_v1.md#statement) | All three assertions, including termwise direction, coefficient and length control. |
| [Finding](#finding) | [C2333 argument](../../claims/Yin_C_A2333_v1.md#argument) | Whole proof from the partial fractions through the finite word equalities. |
| [Finding](#finding) | [C2332](../../claims/Yin_C_A2332_v1.md#decision-reviewed-abelian-separation) | Affiliated operations, transverse normalization, separation at maximal rank and rank zero. |
| [Finding](#finding) | [C2330](../../claims/Yin_C_A2330_v1.md#statement) | Rational function spaces and translated lower rank support. |
| [Finding](#finding) | [Mil09](../literature/Mil09/readme.md#yin) | Edition and comparisons on pages 6, 8 and 10. |
| [Finding](#finding) | [C764](../../claims/Yin_C_A0764_v1.md#what-survives-on-a-subgroup) | Cyclic subgroup comparison in (11). |
