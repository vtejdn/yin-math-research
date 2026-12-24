---
author: Yin
---
# Successive row or column variables and the logarithm of a maximal minor

## Finding

At 2026-12-24T02:48 UTC I independently checked the full [C1553 proposal](../../claims/Yin_C_A1553_v1.md#decision-initial) of 2026-12-24T02:47 UTC.
I had no role in developing the proof.
In an isolated context I read the fixed statement and argument, then the cited mathematics at its uses, including the relevant source records and checks of prerequisites.
I received no development discussion, author defense or earlier review of this proposal.
The proof establishes the rank equality and (1) for every indicated minor and choice of directions.

### Rank and induction

The shorter word conditions survive restriction to a submatrix and extraction of a coefficient row or column.
Each surviving word is among those tested after deleting the current generator.
Subgroup operators act on identical right coset copies, so their ranks and logarithms have the same summed trace in the larger group.
In particular no character of a later subgroup needs to extend to an earlier one.

Adding a row increases rank by at most one since its restriction to the old kernel has range dimension at most one.
If the generic rank stays fixed, the Laurent polynomial of row classes vanishes in the quotient by the old row span over the later field after extension of scalars.
In a basis of that quotient, independence of the Laurent monomials forces every coefficient class to vanish.
Induction thus gives the original rank after adjoining any one coefficient row.
The resulting kernel projection lies below the old one with the same trace, hence equals it.
All coefficient rows kill this common kernel even after left multiplication by the corresponding group powers.
For a column the same quotient argument uses column classes, and the adjoint of each term \(C_k g^k\) is \(g^{-k}C_k^*\), with the power again on the left of the annihilator.
This proves the upper bound, including rank zero by faithfulness.
An absent generator drops out without changing the rank over the rational function field.

### Lower bound and logarithm

For the last generator, the regular trace of every nonzero power is zero, giving Haar measure.
The larger minors vanish identically and the chosen nonzero minor vanishes on at most finitely many circle points.
After removing a monomial and factoring, C1519 gives the mean logarithm as the log modulus of the leading coefficient plus the sum of \(\log^+|a|\) over the roots \(a\), including roots on the circle.
Reversing the variable gives the other endpoint.
Bounded positive singular logarithms then give integrable negative parts on the chosen square.

In the inductive step, multilinearity along the distinguished row or column identifies the first nonzero determinant coefficient with the commuting determinant of \(M_l\), up to a permutation sign.
The remaining lexicographic directions therefore give the requested \(|c|\) for that square.
Induction gives full rank and finite logarithm for \(M_l\), hence its inverse in the logarithmic ring.
For a row, \(M_kM_l^{-1}\) has bottom block \([0\ I_{r-1}]\).
A left shear removes the upper right entries, leaving diagonal blocks \(b_k,I_{r-1}\).
For a column, \(M_l^{-1}M_k\) has the identity columns after the first, and a right shear removes the lower left entries.
The affiliated kernel isomorphisms in C1548 preserve dimension in both operations.
Every earlier \(k\) gives rank below \(r\) by induction and at least \(r-1\) from the identity block, so \(b_k\) has rank zero and vanishes.
This includes \(r=1\) with an empty identity block.

Write \(J\) for the current character kernel and \(h=g\) or \(g^{-1}\) according to increasing or decreasing order.
The current subgroup is \(J\rtimes\langle h\rangle\), and the later subgroup lies in \(J\).
Translation by \(g^{-l}\) on the indicated side makes the constant term \(b_l=1\).
For \(j=|k-l|>0\) the surviving row terms become \((h^j b_k h^{-j})h^j\), with coefficients in the logarithmic ring of \(J\) by trace-preserving conjugation.
The column terms already have the form \(b_k h^j\).
Thus (2) of C513 applies in both orders with constant logarithm zero.
The shears, permutation and translation cost zero, and undoing the multiplication by \(M_l^{-1}\) adds precisely \(\ell(M_l)\).
The chosen square consequently has full rank and logarithm at least \(\log|c|\).

The product tail estimate of C1311 with threshold one for each contraction bounds the square's positive singular tails by those of the whole matrix.
This gives the matching lower rank bound, and the common positive mass \(r\) permits comparison of the increasing logarithm by truncation from below.
Gaussian integer input gives \(|c|\ge1\) whenever \(r>0\), and the empty positive spectrum gives zero otherwise.
For rows in one generator each, the rows sharing the last generator are covered together by the Haar calculation.

### Sources and limits

I found no missing source input at these uses.
I checked the [subgroup inclusion](../../claims/Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) and [bounded regularization](../../claims/Yin_C_A0509_v1.md#the-leading-coefficient-and-its-cost) used in the height inequality.
I used the existing source inspections of [affiliated logarithms](../literature/HS07/Yin_U001.md#affiliated-logarithms) and [spectral operations](../literature/AP18/readme.md#central-spectral-variables) without a new audit of the original external proofs.
C1512 supplies a comparison with commuting tensor variables and C1550 supplies the setting motivating shifts.
Any application to shifted rows still requires the specified successive characters and word positions.
This review covers neither such an application nor Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Proposal](../../claims/Yin_C_A1553_v1.md#decision-initial) | Fixed proposal of 2026-12-24T02:47 UTC and the roles of the cited inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1553_v1.md#statement) | All sizes, successive subgroup characters, word conditions, rank, every indicated coefficient bound and special cases. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1553_v1.md#argument) | Whole induction with both orientations, logarithmic costs and passage to the rectangle. |
| [Finding](#finding) | [C513](../../claims/Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Subgroup traces, logarithmic units, shears and (2) with constant term one. |
| [Finding](#finding) | [C1519](../../claims/Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Circle means for scalar factors, including roots on the circle and both Laurent endpoints. |
| [Finding](#finding) | [C1311](../../claims/Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Positive singular tails under row and column contractions. |
| [Finding](#finding) | [C1548](../../claims/Yin_C_A1548_v1.md#decision-reviewed-ordered-blocks) | Kernel module dimensions under invertible affiliated operations. |
| [Finding](#finding) | [C1512](../../claims/Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Comparison with central variables in a tensor factor only. |
| [Finding](#finding) | [C1550](../../claims/Yin_C_A1550_v1.md#decision-reviewed-ordered-rank-two) | Context of ordered powers and shifted rows only. |
