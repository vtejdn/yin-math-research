---
author: Yin
---
# Rank approximation by tests of corank one over the kernel

## Finding

At 2026-12-23T15:19 UTC I independently checked the full [statement](../../claims/Yin_C_A1429_v1.md#statement) and [argument](../../claims/Yin_C_A1429_v1.md#argument) for Yin through [the initial decision](../../claims/Yin_C_A1429_v1.md#decision-initial).
I had no role in developing the proof.
I received the fixed proposal and checked its mathematical prerequisites at the uses below in a separate context, without proposer discussion, defenses or prior findings on this proposal.
The proof establishes (1), (2) and the stated specializations.

### The two rank bounds

In (3) the product construction gives a triangular auxiliary block by solving first for the right factor.
For inversion the old output equation with right side \(x\) makes the old \(T\) the new auxiliary block, so the unit hypothesis on the operand suffices at every depth.
Consequently a zero kernel expression has a system over \(kN\) with invertible \(D\) in \(U_N\) and Schur complement zero, including the case of no auxiliary variables.

At the second tuple the chosen variables still give the exact evaluated output.
Only the equations introducing inverses contribute new residuals, each multiplied on the right by its current input.
Polar decomposition equates the traces of the two inverse defects, and the [affiliated product bounds](../literature/MSY23/Yin_U004.md#lemma-59-a-local-domain-aware-proof) give (4) even for unbounded intermediate inputs.
After deleting \(E\) and reordering columns the matrix is \(\left(\begin{smallmatrix}D'&0\\c'&e'\end{smallmatrix}\right)\).
Restrict the first input to \((D')^\dagger D'\) and subtract \(c'(D')^\dagger\) times the first block row from the second.
The resulting diagonal blocks are \(D',e'\), proving the lower rank bound even for singular \(D'\).
The first \(d\) columns cost at most \(d\) in the upper bound.
Restoring \(E\) costs at most \(\Delta_e\) in either direction, giving precisely (5).
Recursion follows proper subexpressions, so repeated uses give only finite multiplicities.

### Transfer of the factorization

Restriction to the marked subgroup preserves trace and inverse operations by the coset decomposition.
In [C1427](../../claims/Yin_C_A1427_v1.md#elimination) the remaining border in the first test is a sum of at most one column and one row with their corner counted once.
The other two tests use a vanishing Schur complement or have full rank, with the zero-entry cases covered by scalar pivots.
Thus the upper factorization needs only the indicated polynomial inverse rules and finite zero identities of C1426.
Changing representatives inserts kernel words \(uv^{-1}\), and unitary conjugation commutes with the relative inverses.
These operations are exact before imposing the collected coefficient identities, including for a word presentation with cancellations at the original tuple.
Conjugation stability of \(k\) covers adjoints.
The two lines of (5) therefore account for all inverse and coefficient errors without assuming the quotient survives.
Rank subadditivity propagates them to \(A'-X'Y'\), while the original selected minor bounds the opposite error by its nullity, vacuously at rank zero.
Clearing rational denominators by a nonzero scalar preserves every rank and full submatrix.

### Logarithms and approximation

The regular closure in C516 contains the division closure since it contains inverses at affiliated units.
The logarithmic hypothesis thus covers kernel coefficients and their inverses, and C1426 covers the other polynomial units.
The block inverse formulas put the inverses of all required auxiliary and full system matrices in the logarithmic ring.
HS07 then gives finite ordinary logarithms with summed trace, and C1427 gives this for the selected minor.

For amenable \(N\) the restricted kernel group ring is a domain and its nonzero elements already have affiliated inverses.
This supplies both the hypothesis of Linnell's Theorem 2.6 and the embedding of its fractions.
Common right multiples reduce coefficient comparisons to polynomial identities and inverse rules, leaving only relators as singular tests.
Exact trace one gives \(\tau((w'-1)^*(w'-1))=0\), hence each fixed relator holds eventually under moment agreement.

For each fixed full square \(W\) scaled to a contraction, C1422 bounds its new nullity by the trace of \((I-W^*W)^m\) at the limit when moments agree to the required length.
With \(m\) proportional to \(R\), the spectral mass of \(W^*W\) below \(m^{-1/2}\) is \(o(1/\log m)\) by integrability of the negative logarithm, and the remaining contribution is exponentially small in \(\sqrt m\).
This bound is uniform over the approximants for the fixed finite list.
Under trace convergence alone, first fixing \(m\) and then increasing it uses only the absence of an atom at zero to control the full squares.
Thus (1) gives convergence when the positive rank excesses vanish as well.
Both conclusions apply to regular representations of arbitrary marked groups.

**Source coverage.**
The cited project arguments and the recorded source inspections cover the uses above, including the domain qualification in Lin06 and the matrix inversion criterion in HS07.
I found no missing source input.
I used those inspections at their recorded scope without a fresh audit of the original publications.
This finding covers C1429 and its dependency interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1429_v1.md#statement) | All three quotient tests, arbitrary tracial tuples, the integral option, (1), (2), convergence and amenable kernels. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1429_v1.md#argument) | Systems (3), residuals (4), both inequalities (5), finite factorization, relators and moment bounds. |
| [Finding](#finding) | [C1427](../../claims/Yin_C_A1427_v1.md#decision-reviewed-quotient-matrices) | Marked subgroup, factorization at rank, full minor and its ordinary logarithm. |
| [Finding](#finding) | [C1426](../../claims/Yin_C_A1426_v1.md#decision-reviewed-division-coefficients) | Finite fraction identities, affiliated polynomial units and logarithmic inverses. |
| [Finding](#finding) | [C1422](../../claims/Yin_C_A1422_v1.md#decision-reviewed-amenable-blocks) | Affiliated rank inequalities, subgroup amenability and fixed-square moment comparison. |
| [Finding](#finding) | [C516](../../claims/Yin_C_A0516_v1.md#decision-reviewed-regular-logarithms) | Logarithmic membership from the omitted-zero hypothesis over the kernel. |
| [Finding](#finding) | [Lin06, U001](../literature/Lin06/Yin_U001.md#amenable-domain-localization) | Right Ore property of the amenable kernel domain under Theorem 2.6. |
| [Finding](#finding) | [HS07, U001](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and reciprocal spectral law for full matrices. |
