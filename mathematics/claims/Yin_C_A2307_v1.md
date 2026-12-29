---
author: Yin
---

# Exact rational scalars in a corner of an inverse at sublinear cost per coordinate

I obtained this construction for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The small Schur complement of [C1108](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) can have a prescribed numerator.
Using two copies with the same diagonal makes the desired rational scalar exact, including the cancellation of the central difference.

## Statement

Let \(\delta=10^{-9}\).
Given \(a\in\mathbb Z\), \(b\in\mathbb N\) positive, put
\[
           r=a/b,\qquad L=\left\lceil\log_2(2+|a|+b)\right\rceil .
\]
There are a finitely presented torsion-free group \(G\), positive integers \(n\le N\) and an injective \(M\in M_N(\mathbb Z G)\) satisfying
\[
 \begin{gathered}
     \text{each row and column of }M
            \text{ has sum of absolute coefficients at most three},\\
     \boxed{\quad P M^{-1} P^*= r I_n,\qquad
                   N/n\le C L^{1-\delta},\qquad N\le C L^C .\quad}     \tag{1}
 \end{gathered}
\]
Here \(C\) is absolute, \(P\) selects the first \(n\) coordinates and the inverse is in the algebra of affiliated operators for the regular representation.
The presentations and matrices may be chosen computably from \(a,b\).
There is no assertion of polynomial running time or of bounded norm for the full inverse.

For comparison suppose every square integral matrix over \(G\) has nonnegative logarithmic Fuglede–Kadison determinant omitting zero.
Then for **any** realization of the first identity in (1) with these row and column bounds, \(M\) injective, \(a\ne0\) and \(a,b\) coprime,
\[
                 n\log\max(|a|,b)\le N(\log 2+3\log5).               \tag{2}
\]
Thus (1) for large reduced height requires groups failing this sign condition.
The construction allows \(N\) to grow and does not by itself contradict a bound at fixed width and coefficient sum.

## Argument

### Changing one residue target

Use the parameters of [C1108 (2)–(4)](Yin_C_A1108_v1.md#parameters-and-the-split-weights).
Write \(P_0=2^m\) for the parameter called \(P\) there, to distinguish it from the coordinate selection here.
Take \(m\) a sufficiently large multiple of 2000, with \(8L\le P_0\le C_0 L\) for an absolute \(C_0\), by rounding up and using a fixed minimum.
The product \(Q\) of \(\lfloor P_0/m\rfloor\) primes above \(P_0\) has \(\log_2 Q\ge P_0/2\).
Use the same primes, cells, geometry and interpolation for two targets \(c=a,b\).

For a target \(c\), change the congruence in C1108 (3) to
\[
                        (Q/p)w_p=c\bmod p.                           \tag{3}
\]
The Chinese remainder choice of \(\rho_{\tau,a'}\) in each row \(a'\) still works because the factor multiplying it is prime to each prime in that row.
The representative is still taken between zero and the row product minus one.
This includes the possibility that the weight vanishes.
The bit bound \(H_0\) for \(w_p\), and the row and column factorizations in (4) there with their bit bounds, are unchanged.
Those factorizations use the displayed product defining \(w_p\), independently of the congruence target.

Keep the pivot \(B_*\), the diagonal \(D\) and the label \(\zeta\) of [C1108 (10)–(13)](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed).
Recompute the stacks, their integral remainders and removed terms with the new weights.
The stack congruences are prescriptions modulo distinct primes with no division by a weight.
The line divisibilities in (9) there involve no weights.
Thus (12) there still holds.
In its matrix \(Z\) replace the last parenthesis by
\[
                 \sum_g\sum_{p\ \mathrm{in}\ g}w_pD_g/p-cD/Q .
\]
After multiplication by \(Q\), at the prime \(p\) of table \(g\) only the term with this prime and the final term can survive.
They cancel by (3) and \(D_g\equiv D\bmod Q_g\).
Hence the parenthesis is integral.
The reduced coefficients \(c_{g,t}\) of [C1108 (8)](Yin_C_A1108_v1.md#triangles-and-interpolation) have \(O(H)\) bits.
The unreduced coefficient in \(D\) has absolute value at most \(2^{N_{\rm line}}\) with \(N_{\rm line}=O(P_0^{1-\delta})\), the quantity called \(N\) there.
Since \(|c|\le 2^{P_0/8}\), each coefficient of \(cD/Q\) has absolute value at most one for sufficiently large \(P_0\).
The integral correction still has \(O(H)\) bits, using the \(H_0\) bound and at most \(P_0\) summands.
Subtracting the computed product through the pivot now gives
\[
                     Z_c-U_c B_*^{-1}V_c
                           =-(\zeta-1)D\,c/Q .                     \tag{4}
\]

### Keeping the same cost and the same labels

We detail the uniformity needed to apply the [circuit estimates of C1108](Yin_C_A1108_v1.md#circuit-conventions-and-the-scalar-middle-matrix).
All lifts for the scalar middle have the same box and digit bounds.
In the error estimate below its digit recurrence the subtracted part costs only the bound on \(\sum_p |w_p|/p\) as before.
The pivot and the new final correction therefore fit in (17) there.
For the moved rows the weights in (19) enter through the two factors for row or column subsets.
For the final [division in (20)](Yin_C_A1108_v1.md#dividing-the-aligned-sum), the exact quotient is obtained before the multiplication by the weight.
In (21) the weighted scalar on a diagonal line retains \(O(H)\) bits.
For [the off-diagonal terms](Yin_C_A1108_v1.md#organizing-all-off-diagonal-terms), the separation by \(a'\) and the column index uses just (4) of C1108.
Keep all roles, including those with zero scalar multipliers.
The sheet permutations, matching positions, edge labels and extra triangle relations are independent of the changed scalar weights.
In particular the same \(T\) geometric copies give the same diagonal labels for the two computations.
Thus (22) there and its signed cancellation still apply to each.

Use [the final repetitions of C1108](Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences), taking a common multiple of the required batch counts for both computations.
There are still a fixed number of families with polynomially bounded counts and clearing multipliers.
Use a common positive multiplier \(D_0\) by ordinary binary scaling at the outputs as there.
The cost of this final scaling is \(O(n P_0^{0.1}\log P_0)\), absorbed in the bound below.
With \(J\) further copies and \(n=JT n_0\), we now have signed circuits for both matrices
\[
           M_c=D_0\bigoplus
              \begin{pmatrix} B_*&V_c\\ U_c&Z_c\end{pmatrix}
                    \quad(c=a,b),
\]
of total size and gate count \(O(n P_0^{1-\delta})\), with \(n\) polynomially bounded in \(P_0\).
The direct sum uses the corresponding assigned labels in each copy.
Use the same finitely presented torsion-free triangle group of C1108 for both, with \(\zeta\) of infinite order.
In the outer \(n\) coordinates the two Schur complements are \(aD'\) and \(bD'\) for one and the same \(D'\).
The latter is an affiliated unit, since the nonzero integer diagonal coefficients multiply group unitaries and \(1-\zeta\) is injective by circle integration.

### A square system and its inverse

Introduce outer variables \(x,y,z\) of length \(n\) and pivot variables \(v_a,v_b\) of the corresponding inner sizes.
Form the square system with right hand side \(f\) only in the first block,
\[
                 x=f,\qquad
          M_a\binom{v_a}{x}=\binom0y,\qquad
          M_b\binom{v_b}{z}=\binom0y .                              \tag{5}
\]
It is invertible over the affiliated algebra.
Indeed, for arbitrary right hand sides one can first recover \(x\), then \(v_a\) by its pivot, then \(y\), and finally \((v_b,z)\) by the second pivot and the invertible Schur complement \(bD'\).
For the displayed data, \(bD'z=y=aD'x\), so \(z=r f\).
This does not require invertibility of \(M_a\).

Apply [C482, reduction to three terms](Yin_C_A0482_v1.md#reduction-to-three-terms-in-each-row-and-column) to the signed circuit for the left sides in (5), moving \(y\) to the left.
Acyclic definition rows and copy equations have unit pivots.
With their extra right hand sides set to zero the original variables solve exactly (5), and arbitrary extra right hand sides only change the original right hand sides after elimination.
Thus the enlarged matrix remains invertible over the affiliated algebra, and in particular is injective on the regular Hilbert space.
The size is bounded by a constant times the original width plus the number of gates.
Place the \(x=f\) equations first among the rows and \(z\) first among the columns.
This proves (1).

Every finite search and choice in C1108 is effective for sufficiently large permitted parameters.
The two residue choices, common repetitions and the circuit conversion are finite algorithms.
One can fix the lower threshold once for all inputs since all changed bounds were uniform in the indicated range of targets.
This gives the claimed computable choice.

### The opposite bound under the determinant sign condition

In \(M-z P^*P\), zero is a full-rank parameter.
For \(z=1/r\) the affiliated columns \(M^{-1}P^*\) have rank \(n\) and lie in the kernel of this pencil.
The rank assertion follows by multiplying on the left by \(M\).
Apply [C2294 (2)–(3)](Yin_C_A2294_v1.md#rectangular-pencils) with \(N\) columns, \(\|P^*P\|=1\) and \(\|M\|\le3\) by the two absolute sum bounds.
The generalized multiplicity at \(1/r\) is at least \(n\), and its absolute logarithmic height is \(\log\max(|a|,b)\) for a reduced fraction.
This proves (2).

## Current assessment

[Selected decision](#decision-reviewed-rational-corners)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:44 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact rational inverse corners on torsion-free groups, effective size bounds and the comparison under the determinant sign condition. |
| argument | [Argument](#argument) | Prescribed residue targets, common geometry and clearing factors, a sparse system and the height estimate. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Arithmetic parameters, interpolation, common geometric copies, circuit and repetition estimates, and effectiveness with the changes detailed here. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Acyclic conversion with three signed terms per row and column. |
| dependency | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Integral pencil height bound under the determinant sign condition. |

### Decision reviewed-rational-corners

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:47 |
| status | proved |
| reason | The changed residues preserve both the signed cancellation and the arithmetic costs. The two Schur complements are scalar multiples of one affiliated unit, giving the exact ratio. R2275 checked these changes and the contrasting height bound independently. The large-height consequence uses reduced inputs as in (2). |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact rational inverse corners on torsion-free groups, effective size bounds and the comparison under the determinant sign condition. |
| argument | [Argument](#argument) | Prescribed residue targets, common geometry and clearing factors, a sparse system and the height estimate. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | Arithmetic parameters, interpolation, common geometric copies, circuit and repetition estimates, and effectiveness with the changes detailed here. |
| dependency | [C482](Yin_C_A0482_v1.md#decision-reviewed-fixed-template) | Acyclic conversion with three signed terms per row and column. |
| dependency | [C2294](Yin_C_A2294_v1.md#decision-reviewed-eigenvalue-heights) | Integral pencil height bound under the determinant sign condition. |
| review | [R2275](../audits/reviews/Yin_R_A2275_v1.md#finding) | Independent inspection of both conclusions, including the weight-dependent steps of C1108, sparsification and the height comparison. |
