---
author: Yin
---
# Independent review of the quadratic encoding with two nilpotent coefficients

## Finding

At 2026-12-24T02:12 UTC I found the full [statement and argument of C1544 v1](../../claims/Yin_C_A1544_v1.md#statement) correct through the [initial decision](../../claims/Yin_C_A1544_v1.md#decision-initial).
I reviewed the proposal for Yin as a separate agent outside proof development, with the fixed text, its mathematical prerequisites and the applicable rules.
I received no proposer discussion, defense or earlier review of this proposal.
This finding covers the encoding and its bounds only.

### The two extensions and the fractions

Projection killing \(H\) detects every nonempty reduced word on either list, since adjacent runs with distinct indices leave a nonzero intervening power of the conjugating letter.
This works even for repeated or trivial marks.
The first HNN map therefore identifies free bases, and the map to \(\mathbb Z^2\) after this step certifies that both generators of the second pair of associated subgroups have infinite order.
The base embeds at each step, and any torsion would fix a vertex in the corresponding tree and hence come from the torsion-free base.
The finite lists require only finitely many new relations.
The relation for \(h_j\) has \(2j+1\) copies of \(c^{\pm1}\).
After substitution it has \(4j+4\) letters of type \(\eta\) and \(4j+2\) of type \(\delta\), with zero exponent sum in each type.
This verifies the length and balance for either orientation.
The second relation respects the common image \((-1,1)\) of \(\delta,\eta\).
Thus \(y=\delta x\) gives the required basis images and recovers both old generators with \(x\), independently of \(T\).

On right cosets the original operator is a direct sum of identical copies, with the regular trace evaluated on the identity coset.
The factorizations \(X=x(1+2\eta)=(1+2\delta)x\) and their counterparts for \(Y\) give \(UV=f(\eta)\) and \(VU=f(\delta)\) in that order.
For \(g=\eta,\delta\), the regular trace of \(g^j\) vanishes for every nonzero integer \(j\) since \(g\) has infinite order, so its spectral law is Haar measure.
On the unit circle \(|1+2z|\ge1\) and its mean logarithm is \(\log 2\).
Both \(1-p\) and \(1-2p\) have modulus \(1/|1+2z|\), and their ratio is \(-z\).
Inversion reverses the ratio and retains the minus sign.
Balance cancels all signs and makes each word trivial upon commuting the variables.

### Elimination and bounds

Before step \(l\) the input plus the preceding increments equals \((1-b_l p_l)u_l\).
Adding the next increment gives \((1-a_l p_l)u_l\), so the output of the recurrence has the original product order.
Subtracting the initial value implements \(w_\lambda-1\) as required by the augmentation expansion.
The triangular inverse of \(D\) is bounded, with diagonal pivots contributing \(-l_0\log 2\) in total to \(\ell(D)\).
The two block eliminations give \(\operatorname{diag}(T,D)\) and \(\operatorname{diag}(I_k,D+JG)\).
An invertible change on the domain identifies the kernels by a bounded module isomorphism, preserving their trace dimensions by polar decomposition.
The shears have full logarithm zero, so these reductions preserve the full logarithm even at \(-\infty\), as well as bounded invertibility in both directions.

The even counts allow paired padding to \(m\) of each type, which adds \(-(2m-l_0)\log 2\) to the full logarithm.
The length count implies (4), including the empty expansion where \(m=2\) and \(Z\) consists solely of the two padding pairs.
For integral input each slot contributes a single signed coefficient in \(G\), and each row of \(J\) copies one coordinate.
Thus adding \(JG\) increases the entry bound of two by at most one.
If the expanded word length is at most \(d\) and each input and output occurs at most \(r\) times, rows of \(G\) and columns of \(J\) have absolute sums at most \(rd\).
The opposite sums are at most one, and the variable part of each triangular word block has both sums at most \(d+2\).
This proves the asserted uniform bounds after padding and insertion of the identity blocks.

Over the commutative rational function field the first Schur complement is \(I_k\), giving (5) from the balanced pivots.
Setting \(s=t\) yields leading coefficient \(\det(C+F)=2^m\).
The disjoint column sets therefore give rank \(m\) for each matrix.
The additional identity block contributes \(2m\) to each end rank, and the only surviving blocks of the squares are \(-C,-F\) in the stated positions, killed by the next multiplication.
The last elimination produces \(CUV+FVU\) in addition to the identity.
Multiplication on the right by \(XI_n\) then produces \(BYX\) and adds \(6m\log 2\), for the net increase \(4m\log 2\).
Injectivity on both sides permits the reduced logarithms even in the divergent case.
At the commuting specialization the two factors are \(b'/(a+2b')\) and \(-a/(a+2b')\), each raised to \(m\).
Evenness removes the sign, and clearing denominators proves the polynomial identity also on \(a+2b'=0\).

### Source scope

I found the recorded sources sufficient at the invoked scope.
I checked the [HNN normal form](../../claims/Yin_C_A0377_v3.md#normal-form-source) and [tree action](../../claims/Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) through the recorded DW13 inputs, and the [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and [logarithmic product rule](../literature/HS07/Yin_U001.md#affiliated-logarithms) through C513.
The [bounded product formula](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) includes zero determinants, and scaling the normalized trace by the matrix size gives the summed convention.
I used those established inputs without a new audit of the original papers.
The square-zero comparison supplies context only, since both squares here have positive rank.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1544_v1.md#statement) | All group, operator, polynomial, rank, integral and size assertions in (1)–(4) and the surrounding text. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1544_v1.md#argument) | Both embeddings, ordered fractions, triangular realization, both Schur complements, padding, (5), nilpotent blocks and final multiplication. |
| [Finding](#finding) | [C124 v2](../../claims/Yin_C_A0124_v2.md#decision-reviewed-one-free-product) | Free bases and two-generator embedding for finite lists. |
| [Finding](#finding) | [C413](../../claims/Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Formula (6), abelianization and the normal form and tree arguments for both extensions. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Subgroup restriction, full logarithmic multiplicativity and elementary shears. |
| [Finding](#finding) | [C1519](../../claims/Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Scalar circle mean for the two bounded fractions. |
| [Finding](#finding) | [C1543](../../claims/Yin_C_A1543_v1.md#decision-reviewed-square-zero-end) | Comparison of the ordered expression and the square-zero hypothesis only. |
