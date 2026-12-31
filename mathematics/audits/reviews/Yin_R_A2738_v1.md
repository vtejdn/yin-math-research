---
author: Yin
---

# Review of kernel dimension for mixed coset sums

## Finding

On 2026-12-31 at 14:14 UTC, an isolated agent outside proof development independently reviewed the full [statement](../../claims/Yin_C_A2753_v1.md#statement) and [argument](../../claims/Yin_C_A2753_v1.md#argument) of C2753 v1 for Yin.
The initial review used the fixed mathematical texts identified below and the applicable rules, with no prior findings, development discussion or author responses.
The argument establishes both inequalities and the transfer assertion at the stated scopes.
The logarithmic consequences retain the additional hypothesis of C2733.

### Evaluation and rank

The relation errors vanish in the quotient by sequences of rank tending to zero, so changing word lifts in any fixed polynomial system preserves its limiting rank bounds.
C2751 supplies rank convergence on the amenable and locally indicable groups under exactly the two assumed word tests.
With trivial kernel and complex coefficients, C1436 gives a single division ring equal to the regular closure in the locally indicable case.
For each group with rank convergence the two polynomial nullities for a regular graph converge, including for differences.
The complete quotient in C2750 therefore receives an isometric extension from the regular closure to its rank closure.
These extensions respect subgroup inclusions by the same graph identities and continuity.

In C2750 (5) the free input and the separate zero-input auxiliary kernels give a convergent nullity for the graph without an output constraint.
The nullity with zero output has the required upper limit by the Gram moments on the whole marking.
Subtracting gives the lower limit for rank, using only rank convergence on each coefficient group.
Taking adjoints gives left translates with the same sum trace rank.
Finite entrywise approximation in rank proves the estimate for the specified presentations over rank closures, even for different groups in different columns.
This estimate alone would not transfer a zero relation.

### Zero relations

After translation by \(a_i^{-1}\), C2752 (1) applies with distinguished subgroup \(H_i\), height one and unit coefficients, absorbing the minus sign into the other unknowns.
An intersection piece \(c y\) has \(y\in D_{H_i\cap H'}=R_{H_i\cap H'}\) since local indicability passes to subgroups.
Both translated evaluations therefore agree, and the change to a coefficient on \(L\) belongs to \(R_L\).
The empty sum forces the isolated term to vanish.
Induction leaves regular coefficients on the amenable groups, as needed for the finite graphs.

The adjointed graphs of C516 (3) have right polynomial coefficients and fixed unit input, with unique affiliated output even when auxiliary solutions vary.
C2747 gives a simultaneous ordinary function solution with the prescribed supports by its implication from condition 1 to condition 2, valid for arbitrary \(L\).
The compatible right module maps are needed only on the finite intersection family of amenable subgroups.
They fix the polynomial right sides, so the graph outputs after applying the maps are the original \(x_i^*\).

On a part meeting the first sum of (4), write a restricted term as \(f t\) with \(f\) extended by zero on the intersection \(K\).
For a participating first term, \(t a_i\in H_i\) gives \(P_{H_i}(f t a_i)a_i^{-1}=P_K(f)t\).
For a participating last term, \(P_K(f)t b_j\in E_L\) since \(K\le L\) and \(t b_j\in L\).
Parts meeting only the last sum have a single vanishing term by disjointness.
Thus each cancellation takes place on one subgroup before translation and survives evaluation.
This reasoning never requires graph equations for a general element of \(E_H\) or a function map on a nonamenable \(L\).

For the row \(z\) of differences between the reconstructed and original last coefficients, \(d=(I+zz^*)^{-1/2}\) satisfies \((dz)(dz)^*\le I\).
The bounded entries of \(dz\) translated by \(b_j^{-1}\) have disjoint Fourier supports \(L b_j^{-1}\).
Their zero sum forces every entry to vanish, and \(d\) is invertible in \(U_L\).
Hence the reconstructed coefficients are exact, and undoing the regular corrections keeps them in \(E_L\).
This proves transfer of (3) for the collected coefficients and gives well-definedness for a fixed \(L\).
The lower rank bound then gives injectivity, and left translation preserves the presentation rule.

### Kernel columns and conditional consequences

In \(A_G C=J B\) the cosets need be distinct only within each output, so (3) places every entry of \(Bz\) in \(E_L\).
The matrix relative inverse \(B^\dagger\) belongs to the matrix space over \(R_L\).
Indeed, successively projecting each column off the previous range gives residuals \(w\) with range projections \(w(w^*w)^\dagger w^*\) over \(R_L\).
Each residual is a combination of the original columns over that ring, so summing the projections gives \(BB^\dagger=B T\) for some \(T\) over \(R_L\).
The same construction for \(B^*\) gives the initial projection \(P=B^\dagger B\) over \(R_L\), whence \(P T=B^\dagger\).
Thus both \(x_0\) and the columns of \(X_1\) use the same \(V_L\), and their kernel identities follow from \(BB^\dagger B=B\), including the zero matrix case.

Concatenation factors \(X\) through \(Y\) by using the corresponding column of coefficients \(\binom{1}{z}\) in each block.
Each lifted kernel identity holds for its own final group, so the finite concatenation has error of rank tending to zero.
The joint lower estimate for the chosen presentation and C2750 (4) give \(\liminf_l\nu(A(u_l))\ge\operatorname{rk}X\) before taking the supremum.
No common evaluation map for all final groups is needed.
Gram moments give the other rank bound, and faithfulness detects any nonzero column.
The square summable case follows by splitting over the finitely many distinct cosets and using trace \(L^2\) on \(L\).

When \(h=\nu(A_G)\), rank convergence and integrality under C2733 assertion 1 give eventual equality.
The same-rank bound and individual finiteness then bound the negative logarithmic part, giving the asserted lower bound with zero omitted.
Under that assertion and failure of uniformity, C2749 supplies the injective sequence with singular limit.
Right coset decomposition preserves the old ranks on each convergent enlargement, so the new estimate forces \(h=0\) there even if more subgroups qualify on the subsequence.

### Source scope

The cited project statements and constructions supply the interfaces used in C2753.
I found no missing substantive source for the new deductions.
I checked those interfaces as inputs, without a fresh audit of their underlying literature or a completion review of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2753 v1 statement](../../claims/Yin_C_A2753_v1.md#statement) | All hypotheses, spaces, quantifiers, transfer, rank and conditional conclusions. |
| [Finding](#finding) | [C2753 v1 argument](../../claims/Yin_C_A2753_v1.md#argument) | Whole proof including (3), simultaneous recovery, factorization and mixed-column estimate. |
| [Finding](#finding) | [C2752 v1](../../claims/Yin_C_A2752_v1.md#restricting-the-unknowns) | Scalar case of (1) with arbitrary other subgroups. |
| [Finding](#finding) | [C2751 v1](../../claims/Yin_C_A2751_v1.md#tracial-limit) | Word tests and normalization. |
| [Finding](#finding) | [C2751 v1](../../claims/Yin_C_A2751_v1.md#products-of-coefficients-from-different-groups) | Rank convergence on the two classes and the regular presentation estimate. |
| [Finding](#finding) | [C1436 v1](../../claims/Yin_C_A1436_v1.md#statement) | Trivial kernel in (1) and (3) with complex coefficients. |
| [Finding](#finding) | [C2750 v1](../../claims/Yin_C_A2750_v1.md#carrying-the-subgroup-rings-to-the-sequence) | Complete quotient, compatible extension, (4) and the hypotheses used in (5). |
| [Finding](#finding) | [C2747 v1](../../claims/Yin_C_A2747_v1.md#equations) | Solvability from condition 1 to condition 2 without amenability. |
| [Finding](#finding) | [C2747 v1](../../claims/Yin_C_A2747_v1.md#compatibility-on-finite-families) | Compatible maps (4) on all functions on the amenable family. |
| [Finding](#finding) | [C516 v1](../../claims/Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | Finite graph (3), its adjoint and the output at unit input. |
| [Finding](#finding) | [C2733 v1](../../claims/Yin_C_A2733_v1.md#marked-groups-and-low-mass) | Consequences of assertion 1 for integrality, equal ranks and individual loss. |
| [Finding](#finding) | [C2749 v1](../../claims/Yin_C_A2749_v1.md#the-loss-at-the-limit) | Conditional injective sequence and enlarged markings. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Trace, omitted-zero convention and scope of the torsion-free template question. |
