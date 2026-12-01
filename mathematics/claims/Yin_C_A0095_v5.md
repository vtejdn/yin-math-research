---
author: Yin
---

# Commutation from a third commutator on six labels

## Statement

Use the exactly presented Gardam group \(\Gamma\) and the inverse-closed set
\[
       S_6=\{a,a^{-1},b,b^{-1},b^2,b^{-2}\}.
\]
For arbitrary complex coefficients \(z_g,w_g\), including zero coefficients, put
\[
       D_z=\sum_{g\in S_6}z_g g,
       \qquad Y_w=\sum_{g\in S_6}w_g g^{-1}.
\]
Then
\[
       [D_z,[D_z,[D_z,Y_w]]]=0
                 \quad\Longrightarrow\quad [D_z,Y_w]=0.
 \tag{1}
\]
There is no conjugacy condition relating \(w\) to \(z\) in this assertion.
Since \(S_6\) is inverse-closed, it concerns every pair of elements of the complex linear span of \(S_6\).
In particular, specializing \(w_g=\overline{z_g}\) proves the normality implication for every element supported on an arbitrary subset of \(S_6\), with no full-support requirement.

This is a deduction from the frozen six-label coefficient expansion of [C95 v4](../claims/Yin_C_A0095_v4.md#actual-labels-and-polynomial-rows) and its [native computation](../computations/programs/Yin_J_A0005/normality_symmetric_probe.py).
It uses no new support, nonlinear solver or enlarged word search.

## Argument

### The eight coefficient pairs

Write \(A=a^{-1}\), \(B=b^{-1}\), \(F=b^2\), and \(f=b^{-2}\), in the established seven-letter normal notation.
Thus \(S_6\) has the ordered distinct labels \((a,A,b,B,F,f)\).
Work first in the polynomial group algebra over independent commuting variables and write
\[
 H=[D_z,Y_w]=\sum_h H_hh,
 \qquad E=\operatorname{ad}_{D_z}^3(Y_w)=\sum_g E_gg.
 \tag{2}
\]
The frozen exact expansion has sixteen nonzero \(H\)-coefficient polynomials, in the following eight opposite pairs.
Every other coefficient is identically zero.

| Output \(h\) | Coefficient \(H_h\) | Output with coefficient \(-H_h\) |
| --- | --- | --- |
| \(AF\) | \(z_Aw_f-z_Fw_a\) | \(g\) |
| \(BA\) | \(z_Bw_a-z_Aw_b\) | \(c\) |
| \(C\) | \(z_bw_A-z_aw_B\) | \(ab\) |
| \(G\) | \(z_aw_F-z_fw_A\) | \(fa\) |
| \(aB\) | \(z_aw_b-z_Bw_A\) | \(fC\) |
| \(aF\) | \(z_aw_f-z_Fw_A\) | \(bC\) |
| \(bA\) | \(z_bw_a-z_Aw_B\) | \(cF\) |
| \(cB\) | \(z_Aw_F-z_fw_a\) | \(fA\) |

The displayed output words are actual normal forms in \(\Gamma\), as determined by [C105 v2](../claims/Yin_C_A0105_v2.md#a-finite-complete-rewriting-system).
Each displayed coefficient contains exactly two distinct unstarred variables.
The argument below uses both of them, rather than choosing a multiplier that might vanish on the coefficient vector being tested.

### Both square multipliers for each coefficient

The following sixteen identities hold in the commutative coefficient polynomial ring over \(\mathbb Q\).
As in (2), \(E_q\) denotes the coefficient at the actual group normal word \(q\) in the third commutator.
The symbols \(E\), \(F\), \(G\) occurring inside a subscript are group letters or their inverses, and are not separate coefficient operators.

| \(h\) | Multiplier \(m\) | Exact identity \(mH_h=\cdots\) |
| --- | --- | --- |
| \(AF\) | \(z_A^2\) | \(E_{AAAF}\) |
| \(AF\) | \(z_F^2\) | \(E_{AFFF}\) |
| \(BA\) | \(z_A^2\) | \(E_{BAAA}\) |
| \(BA\) | \(z_B^2\) | \(\tfrac13(-E_E+2E_{bcfB})\) |
| \(C\) | \(z_a^2\) | \(-E_{aaab}\) |
| \(C\) | \(z_b^2\) | \(E_{FC}+E_{bFCB}\) |
| \(G\) | \(z_a^2\) | \(E_{aaG}\) |
| \(G\) | \(z_f^2\) | \(E_{ebG}\) |
| \(aB\) | \(z_a^2\) | \(E_{aaaB}\) |
| \(aB\) | \(z_B^2\) | \(\tfrac15(-E_{BG}+2E_{GB})\) |
| \(aF\) | \(z_a^2\) | \(E_{aaaF}\) |
| \(aF\) | \(z_F^2\) | \(E_{aFFF}\) |
| \(bA\) | \(z_A^2\) | \(E_{bAAA}\) |
| \(bA\) | \(z_b^2\) | \(\tfrac13(2E_{BAFF}+E_{bAF})\) |
| \(cB\) | \(z_A^2\) | \(E_{cBDB}\) |
| \(cB\) | \(z_f^2\) | \(E_{cffB}\) |

Every identity was verified against the original integer rows, not inferred solely from the successful-membership flags in the frozen output.
For each displayed \(H_h\), its coefficient vector was multiplied by the indicated square in the fixed 336-column basis.
The right side was independently summed from the stated original \(E\)-rows with exact rational coefficients and compared in every column.
All sixteen comparisons gave equality, and all eight opposite-row pairings were also checked against the original \(H\)-rows.
Where a single original row already gives the target, it is used directly; the four remaining identities use two original rows.
The only denominators in this selected table are three and five, both invertible over \(\mathbb C\).

For illustration, the first two identities give
\[
 E_{AAAF}=z_A^3w_f-z_A^2z_Fw_a,
 \qquad E_{AFFF}=z_Az_F^2w_f-z_F^3w_a.
\]
These are identities for the independent variables, before imposing any nonvanishing or adjoint conditions.

### Proof with arbitrary zero coefficients

Fix any complex specialization \((z,w)\) and suppose that the left side of (1) is zero.
Every coefficient \(E_g(z,w)\) is then zero, because distinct group elements form a basis of the group algebra.

Take one row from the eight-pair table and write
\[
                     H_h=z_iw_j-z_kw_l.
\]
The two corresponding identities in the sixteen-row table give
\[
                       z_i^2 H_h=0,
                       \qquad z_k^2 H_h=0.
 \tag{3}
\]
If \(z_i\ne0\), the first equality implies \(H_h=0\).
If \(z_k\ne0\), the second equality implies \(H_h=0\).
If both are zero, the displayed formula for \(H_h\) itself gives \(H_h=0\), with no restriction on \(w_j,w_l\).
Thus \(H_h\) vanishes in every case.
Its opposite coefficient also vanishes, and the complete list of coefficient pairs proves \(H=0\).
This proves (1).

Taking \(w_g=\overline{z_g}\) makes \(Y_w=D_z^*\) and gives the asserted normality conclusion on every coefficient subset of \(S_6\).
No division by a coefficient that may be zero occurs in this proof.
No induction through the coefficient subsets or new nonlinear feasibility computation is needed.

### Input preservation and exact limits

The responsible native input remains the unchanged [symmetric six-label program](../computations/programs/Yin_J_A0005/normality_symmetric_probe.py), whose existing output is `mathematics/computations/outputs/Yin_J_A0005/normality_symmetric_probe.json`.
That output contains the original \(E\)- and \(H\)-integer rows, the actual group normalizations, both monomial bases, and all quadratic multiplier memberships and separating functionals.
The row expansions and the interpretation of their actual group outputs remain those in [C95 v4](../claims/Yin_C_A0095_v4.md#actual-labels-and-polynomial-rows).
The present deduction uses those frozen rows as algebraic input and records the selected new identities completely above.
The deduction does not require rerunning or enlarging the finite search.

The conclusion applies to two arbitrary elements of this six-dimensional complex group-ring subspace and to the specified third commutator.
It does not assert the same implication for arbitrary finite supports, for all second elements \(Y\in\mathbb C[\Gamma]\), or for higher iterates whose intermediate elements leave the subspace.
The normality consequence covers every coefficient subset here, but it does not prove that every element on these labels has no arbitrary finite annihilator.
The full [A0002 question](../tasks/Yin_T_A0002_v1.md#contract) therefore remains open.

## Assessment history

### Decision candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T20:53 |
| status | open |
| reason | The independent-coefficient commutation implication on all six-label coefficient faces and its sixteen square identities await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Commutation from the third commutator for every pair in the specified complex subspace, allowing all zero coefficients and independently chosen coefficient vectors. |
| argument | [Argument](#argument) | Complete eight coefficient pairs, sixteen square identities, all zero/nonzero cases and exact deduction from the frozen native rows. |

### Decision reviewed-arbitrary-six-label-coefficients

| Field | Value |
| --- | --- |
| date | 2026-12-01T21:05 |
| status | proved |
| reason | Independent review verifies every new square-multiplier identity and the exhaustive zero-coefficient argument for two independent coefficient vectors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Commutation from the third commutator for every pair in the specified six-dimensional subspace, including all coefficient subsets. |
| argument | [Argument](#argument) | Whole eight-pair expansion, sixteen exact square identities, complete zero/nonzero argument and fixed-input limits. |
| review | [Independent whole finding](../audits/reviews/Yin_R_A0274_v1.md#whole-finding) | Complete new statement and argument, exact new identities against the independently reconstructed original rows, with all expanded quantifiers checked. |

## Current assessment

[Selected decision](#decision-reviewed-arbitrary-six-label-coefficients)
