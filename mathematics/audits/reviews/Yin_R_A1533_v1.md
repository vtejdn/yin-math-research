---
author: Yin
---
# Finite restrictions of a free pencil at fixed rank

## Finding

At 2026-12-24T04:16 UTC an independent agent for Yin checked the full [C1573 proposal](../../claims/Yin_C_A1573_v1.md#decision-initial) of 04:14 UTC.
The reviewer had no part in developing the proof and read the proposal first, then its mathematical inputs, in a separate context without development discussions, defenses or prior findings on the proposal.
The statement and proof pass, including the option to keep all finitely many columns and the assertion about families of allowed entries.

### The grid on finite rectangles

For a finite nonempty list the free Haar formula of C883 applies with zero constant coefficient.
Its comparison of the least maximizer uses [C408](../../claims/Yin_C_A0408_v1.md#a-uniform-formula) with identity automorphisms and faithful tracial rank on the ambient affiliated algebra.
Only the restriction of this rank to the coefficient ring needs the grid.
For the empty list the unique maximizer is the input identity and the rank is zero.

I checked the argument for (5) in C1572 directly through its initial decision, without assuming the remaining assertions there.
For any finite rectangle \(L\) with kernel projection \(K\), let \(E\) be the support of the coefficient expectation of \(K\) and \(C\) the cokernel projection of \(LE\).
Minus terminal deletion \(D_v\) gives \([L,D_v]=A_v\otimes P_\Omega\) for the corresponding restricted coefficient, with the positive sign at the vacuum.
The two products can be tested on word matrix entries even for infinitely many letters.
Since \(D_v\) commutes with \(E\), multiplying the commutator by \(C\) and \(EK\) gives zero.
Vacuum compression and passage to supports give \(C(A_v E\otimes I)=0\) for every \(v\).
The converse range inclusion follows from Fourier uniqueness.
Thus \(E\) attains the full maximum, and equality in the restricted kernel bound forces every maximizer to contain \(K\), hence \(E\).
This uses no group model for the coefficient algebra.
Along a finite exhaustion the maxima stabilize on the grid, after which the least maximizers increase and stabilize by their traces.
Normality on the increasing coefficient spans then gives the same maximum and least maximizer for the full list.

### The three restrictions

The range projections increase under column exhaustion, and for each fixed column set the adjoint range projections increase under row exhaustion.
Polar decomposition and normality therefore give the full rank as the supremum of rectangle ranks.
Finiteness and the grid force attainment.
A skipped row annihilates the current kernel and all its later subspaces.
Each retained row costs at least \(1/d\) in rank, and the same argument on adjoints bounds the number of columns when these too are selected.
At zero rank one may take no rows or letters, even with all columns retained.

For \(r_J<r\) the full objective at \(E_J\) is strictly below \(\beta_J\).
Some single new image must therefore enlarge the closed span there.
If the maximum stays fixed after its addition, every new maximizer contains \(E_J\) and none equals it.
The two integer coordinates consequently visit distinct pairs in a set of size \((dr+1)(dn+1)\), including the starting pair.
This proves both letter bounds since the selected column count satisfies \(n\le dr\) when reduced.

### The logarithm and the infimum

Ordered Gram matrices of equal finite rank have the same support by faithfulness.
Regularization in this finite corner permits trace logarithm comparison even for an infinite original matrix.
Polar decomposition identifies the nonzero spectral measures on passing to the adjoint.
For letter deletion the mixed derivative in C1573 follows by cyclic differentiation as in C468 and has nonnegative trace since \(I-BR^{-1}B^*=\epsilon(BB^*+\epsilon I)^{-1}\).
The character acting on discarded generators preserves the group trace and rotates all the required Fourier coefficients simultaneously.
The submean inequality therefore compares the two regularized values.
Their kernel terms coincide, and on the positive spectra monotone convergence after subtraction from a finite upper bound allows either logarithm to be \(-\infty\).
The restriction preserves membership of each entry in the allowed set, so taking infima in both directions works separately for each algebra and over the family.

The cited inputs cover the uses identified above.
The inspection concerns the pencil argument alone and makes no assessment of the other counts in C1572 or of Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1573 statement](../../claims/Yin_C_A1573_v1.md#statement) | All sizes, both letter bounds, prescribed finite columns, rank and omitted-zero logarithm, and both infimum assertions. |
| [Finding](#finding) | [C1573 argument](../../claims/Yin_C_A1573_v1.md#argument) | Full rectangle, letter and logarithm arguments through the initial decision. |
| [Finding](#finding) | [C883](../../claims/Yin_C_A0883_v1.md#decision-reviewed-largest-tensor-rank) | Free Haar kernel formula, terminal deletion, least projection and discrete coefficient restriction. |
| [Finding](#finding) | [C1572](../../claims/Yin_C_A1572_v1.md#decision-initial) | Argument for (5) on finite rectangles with countably many letters and its applicability to general tracial coefficients. |
| [Finding](#finding) | [C468](../../claims/Yin_C_A0468_v1.md#decision-reviewed-lamp-comparison) | Finite-corner trace differentiation and subharmonicity only. |
