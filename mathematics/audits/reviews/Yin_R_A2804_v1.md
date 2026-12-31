---
author: Yin
---

# Augmented rank loss and the cost of triangular diagonal blocks

## Finding

At 2026-12-31T20:59 UTC an isolated agent who took no part in developing the proof independently checked the full statement and argument of C2815 v1.
The reviewer received the fixed mathematical text, the construction inputs below and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract), without prior findings or development discussion.
The argument establishes (1)–(4) with the prime sets specified below.
It gives a restriction on these transformations of the arithmetic matrices and their circuit linearizations.
The determinant questions in the contract remain outside this finding.

**Local rank.**
In either construction the augmented Schur complement vanishes because the central label augments to one.
The rational rank per unscaled copy is therefore \(\sum_g m_g\), with nullity \(n_0\).
At a table prime \(p\), eliminating the other tables by unit pivots leaves an integral matrix over \(\mathbb Z_{(p)}\) with lower right block \(UV/Q_g\).
Projection of its reduced image onto the first output has image \(\operatorname{im}\bar V\).
In the kernel of this projection, any lifted outer input \(x\) satisfies \(Vx\in p\mathbb Z_{(p)}^{m_g}=Q_g\mathbb Z_{(p)}^{m_g}\).
The lower output is the reduction of \(U(y+Vx/Q_g)\) for inner input \(y\), and \(x=0\) realizes all of \(\operatorname{im}\bar U\).
This proves the exact reduced rank sum for the residual matrix, even if either rank vanishes.
The eliminated pivots contribute equally to both ranks.
If \(p\mid D_0\), the entire augmented matrix reduces to zero and the drop is \(l\sum_g m_g\).
Otherwise the scalar preserves both ranks.

**Sheet maps.**
Write \(A,B\) for the arrays of rows in C1108 (8), using the prescribed weights in C2801 when applicable.
After augmentation and reduction, the main maps on sheet arrays are
\[
 (U_{\rm main}z)_{\rho,k}
   = ((Q_g/p)w_p) A^{\mathsf T} M_p z_{k-p\rho},
 \qquad
 (V_{\rm main}x)_k=B\sum_{\rho\in[R]}x_{\rho,k+p\rho}.
\]
The two signs follow from the stack and its transpose, with indices modulo \(S\).
The mask acts on point coordinates, and neither grid array depends on the block or sheet.
The first map repeats shifted outputs of one map per sheet and the second sums shifted inputs before applying one map per sheet.
Each rank is thus at most \(Ss^{d+1}\) before the extra \(m_g-m_0\) columns or rows.
Subtracting both bounds from \(m_g\) gives at least \(\Delta\).
Both lengths \(2r_0\) and \(2r_0-1+s\) are comparable to \(s\), so \(m_*/m_0=O(P^9/(NP^{20}))\) and \(Ss^{d+1}/m_0=O(P^{-20\cdot10^{-9}})\).

**Triangular outputs.**
Each homomorphism preserves augmentation, and the augmented changes have inverses over the local ring at every selected prime.
Integral elimination of a unit triangular circuit pivot and identity summands leave both the drop and the rational nullity unchanged.
Combining maximal diagonal minors gives a triangular minor over either field, allowing empty selections for rank zero.
Thus the rational excess is nonnegative and equals the sum of the diagonal nullities minus \(un\).
Subtracting the modular diagonal rank sum from the whole rational rank gives an upper bound on the whole drop, exactly the right side of (2).

For each retained integral block fix one nonzero minor of rational rank \(r\) for all primes.
If its reduction has rank \(b\), unit elimination leaves \(r-b\) rows divisible by \(p\), and \(r-b\ge\delta_p(D_i)\).
The determinant of the empty minor is one.
Prime factorization therefore bounds the weighted sum of drops by the log absolute determinant.
The product of absolute column sums bounds the absolute determinant directly by expansion over permutations.
Augmentation can only decrease each absolute sum, and \(\log x\le x/\mathrm e\) on positive column sums gives (3) after summation, including the case of nonpositive \(ul\Delta-\sigma\).

A common coefficient bound \(C\) gives \(|a_i|\le\exp(C/\mathrm e)<P\) eventually, uniformly in the number of blocks.
The denominator conclusion tests each prime missing from the four denominators, so omitted auxiliaries must have zero drop at each prime tested.
An empty \(\Pi\) alone gives no restriction.
Under integral equivalence (4) uses all primes of \(Q\), with \(I\) chosen for that set.
Indeed \(\log Q\ge P\log 2-\log P\) and \(m_0/n_0\asymp P^{20\cdot10^{-9}-10^{-6}}\) give the asserted power when \(\sigma=o(ul m_0)\).
The bound is aggregate, and rational invertibility alone allows a drop of \(h\) for \(pI_h\).

**Source scope.**
The construction interfaces below supply all specialized inputs.
The local changes of basis and the column estimate named after Hadamard were checked directly.
No external attribution check or fresh audit of the arithmetic circuit costs, group construction or spectral estimates was performed.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2815_v1.md#statement) | All hypotheses and conclusions, including the bounded blocks, prime sets and circuit version. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2815_v1.md#argument) | Entire local rank, factorization, triangular rank and arithmetic cost argument. |
| [Finding](#finding) | [C1108 parameters](../../claims/Yin_C_A1108_v1.md#parameters-and-the-split-weights) | Dimensions, distinct primes and table partition. |
| [Finding](#finding) | [C1108 interpolation](../../claims/Yin_C_A1108_v1.md#triangles-and-interpolation) | Point labels and common arrays in (8). |
| [Finding](#finding) | [C1108 matrix](../../claims/Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) | Sheet shifts, reductions, corrections, pivots and (13). |
| [Finding](#finding) | [C1108 copies](../../claims/Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences) | Full scaled direct sum and outer dimension. |
| [Finding](#finding) | [C2801 length](../../claims/Yin_C_A2801_v1.md#a-longer-line-with-a-prescribed-initial-segment) | Modified line length and weights. |
| [Finding](#finding) | [C2801 substitutions](../../claims/Yin_C_A2801_v1.md#line-identities-and-integral-division) | Widths, correction count, common rows and modified Schur complement. |
| [Finding](#finding) | [C2801 copies](../../claims/Yin_C_A2801_v1.md#costs-and-the-final-columns) | Full scaled direct sum and outer dimension. |
| [Finding](#finding) | [C2814 normalizations](../../claims/Yin_C_A2814_v1.md#the-two-normalizations) | Integral elimination of the auxiliary gate equations only. |
