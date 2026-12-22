---
author: Yin
---
# Independent review of gapped inverses and the lamplighter projections

## Finding

At 2026-12-22T01:47 UTC I found that the [argument of C1197 v1](../../claims/Yin_C_A1197_v1.md#argument) establishes its [whole statement](../../claims/Yin_C_A1197_v1.md#statement) at Git blob `40fe46bc4802deaca6146cf5ca8fd981e593d7ef`.
In particular, one algebra suffices for all the indicated atoms and every simultaneous assignment of real first variations.
The example has torsion and concerns the specified intermediate algebra.
I assessed no Task for completion.

I reviewed the fixed mathematics for Yin as a separate agent in an isolated context, without participating in development or repair.
I received the scope, mathematical inputs, applicable rules and human objective without proposer dialogue or prior verdicts.
I formed my initial findings before reading assessments or prior reviews.
For C1195 I verified the initial blob `ae9f803cf399ac6fc65e07cecc5a94cb14e56960` by omitting the appended decision and restoring the initial selector in memory.

### Restriction of states and ranks

The gap gives continuous calculus on the spectrum of \(X^*X\) with cutoff \(g^2\), including the case \(X=0\).
Thus every stage stays in \(\overline B\).
For a unitary \(U\) in \(B\) and \(\lambda\) on the circle outside its ambient spectrum, the inverse of \(U-\lambda I\) in [C1194](../../claims/Yin_C_A1194_v1.md#automatic-boundedness) acts on the entire larger cyclic domain.
The spectral measure estimate and inverse Cayley transform therefore give the required contractivity there even if the vector is not cyclic for \(B\).

On that domain a symmetric idempotent \(Q\) satisfies \(\|Qv\|^2=\langle Qv,v\rangle\), so its extension is an orthogonal projection.
The range of the extension of \(TY\) contains the dense image of the domain in \(\overline{\operatorname{ran}T}\) by \(TYT=T\) and lies in that closed space.
Applying the same argument to the algebraic adjoints identifies \(YT\) with the initial projection.
Since \(T\) is injective there, \(YTY=Y\) forces agreement with the represented bounded inverse between supports.
This checks the induction for rectangular blocks and their adjoints, and each element at a union belongs to an earlier stage.

The common norm bound gives pointwise continuity of extension by approximation.
Equations (15)–(16) of C1186 v2 then apply to every quadratic bilateral valuation, with the same resolvent on smaller matrices regardless of the center.
For (17) the integrand at a fixed matrix comes from a norm-continuous function of \(t\) in the common completion, so Riemann sums approximate its integral uniformly over states.
The tracial states form a closed subset of the compact state space, and the bounded tracial valuations have the Hausdorff pointwise topology.

I checked the two reductions of \(Y_1XY_2\) using only the shared \(X,X^*\) and the separate support identities.
Repeating them for \(X^*\) fixes both sets of generators without requiring the ring maps to preserve adjoints.
Agreement passes to unions, so the unital epimorphism hypothesis of C1040 holds.
The rank description in C1186 v2 (14) commutes with restriction.
The displayed factorizations give both inequalities between the ranks of \(X,X^*\) and the reverse of the product bound for \(XX^*X\).
This verifies necessity of (1).

### First variations and the cells

I checked C1195 (4) in both directions.
Unitary mixing, polarization and the two least squares comparisons identify the second coordinate with an additive functional on the selfadjoint part.
The coupling on \(1+2h\) identifies the two sides.
Conversely a comparison gives a positive difference of the two operators \(K\) by testing on vector states, and a tie in the first coordinate forces equality by faithfulness.
The \(t^2\) law on scalar marks gives real linearity since every selfadjoint element is a difference of squares and every nonnegative scalar is a square.
Thus restriction is ordinary restriction of functionals vanishing at one, and any proper inclusion of these star algebras admits a nonzero separating functional.

The marked edge is the first of the \(n\) one-edges in [C177](../../claims/Yin_C_A0177_v1.md#the-edge-projection-on-one-cell).
Its squared coordinate in the unit interior eigenvector is \(m/[n(n+m)]\), including when either run has length one.
The two denominators have strictly positive eigenvalues on every cell, which suffices for affiliated inversion although there is no uniform lower bound.
The resulting \(T,W\) are simultaneously diagonal there with eigenvalues \(n,m\) on the line and zero off it.
On the line \(X_r\) has value \(k^2/(1+k^2)\) for \(k=am-cn\), zero exactly at \(m/(n+m)=r\) and at least \(1/2\) otherwise.
Off the line its value is one.

The division closure contains \(E\) and all the indicated scalar inverses, and its bounded part is inverse-closed in the group von Neumann algebra.
The positive definite regular closure remains star regular in every finite matrix size by the [JZ19 source unit](../literature/JZ19/Yin_U001.md#regular-closure-definitions).
Thus the rectangular relative inverses, equivalently the corresponding blocks after padding with zeros, have entries there and are bounded at a gap.
The scalar pivots of C1194 for \(B\) and the lower bound one for \(I+X^*X\) over \(C\) verify the two matrix hypotheses.

By C178 the bounded interpolant has no pole on the interval, and the two endpoint corrections lie in \(B\).
The remaining corrections are a finite sum of the \(p_r\).
A finite linear combination of these projections in \(B\) would agree at every interior rational with a rational function vanishing on a cofinite subset, forcing every coefficient to vanish.
Hence a basis extension on \(C_{\rm sa}/B_{\rm sa}\) allows arbitrary real values on all these classes at once, with no summability condition.
The scalar marks read those values since \(p_r^*p_r=p_r\).

The shift and a single lamp generate \(\Gamma\), so C131 v1 gives existential witnesses for the [unrestricted equation](../../tasks/Yin_T_A0003_v3.md#contract).
For \(u=p_r\in R_\Gamma\setminus D_\Gamma\), C174 applies to the graph symmetry \(2P_u-I_2\).
In its notation, \(\limsup_{\rho\downarrow0}a_f(\rho)\le1/2\) for every lift \(f\), and the half-plane construction gives a lift for which \(a_f(\rho)\to1/2\).

### Evidence checked

I checked the applicable coverage in [R1145](Yin_R_A1145_v1.md#finding), [R1146](Yin_R_A1146_v1.md#finding), [R1137 v2](Yin_R_A1137_v2.md#finding) with its [unchanged recognition arguments](Yin_R_A1137_v1.md#exact-bilateral-recognition-over-arbitrary-unital-rings), and [R999](Yin_R_A0999_v1.md#equations-and-the-image-of-pullback).
Restoring the initial selections also reproduced the reviewed blobs of C1194 and C1186 v2.
For the group inputs I checked the [atom](Yin_R_A0176_v1.md#spectral-atoms), [spectral function](Yin_R_A0176_v1.md#spectral-functions) and [angular](Yin_R_A0176_v1.md#angular-contractivity) findings, and the [C131 self-review](Yin_R_A0165_v1.md#group-algebra-criterion) with the [independent check of the equation](Yin_R_A1146_v1.md#finite-rank-and-source-scope).
I found no unresolved issue in those applications.
I used the recorded spectral calculus and regular ring inputs at their inspected scopes without re-auditing the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1197_v1.md#statement) | All restriction results, the single algebra, all interior atoms, arbitrary assignments, finite rank and probability. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1197_v1.md#argument) | Whole proof including cyclic domains, unions, ring maps, ranks, integer run lengths and both closure tests. |
| [Finding](#finding) | [C1194](../../claims/Yin_C_A1194_v1.md#decision-reviewed-extension-from-the-bounded-part) | Contractivity on the larger cyclic domain, matrix pivots and algebraic least squares. |
| [Finding](#finding) | [C1195](../../claims/Yin_C_A1195_v1.md#statement) | Formula (4), homogeneity and restriction at the same faithful trace. |
| [Finding](#finding) | [C1195 argument](../../claims/Yin_C_A1195_v1.md#argument) | Polarization, necessity and sufficiency for homogeneous variations, and separation. |
| [Finding](#finding) | [C1186 v2](../../claims/Yin_C_A1186_v2.md#decision-reviewed-symmetric-spaces-and-valuations) | Exact ranks, bilateral state recovery, fixed bounds, central comparisons and bounded tracial integration. |
| [Finding](#finding) | [C1040](../../claims/Yin_C_A1040_v1.md#decision-reviewed-base-change) | Affine homeomorphism onto a closed face for unital ring epimorphisms. |
| [Finding](#finding) | [C177](../../claims/Yin_C_A0177_v1.md#decision-spectral-atoms) | Cell decomposition, marked coordinate, rational endpoints and nonrational interior projections. |
| [Finding](#finding) | [C178](../../claims/Yin_C_A0178_v1.md#decision-spectral-functions) | Bounded interpolants, endpoint freedom and independence modulo the bounded division closure. |
| [Finding](#finding) | [C174](../../claims/Yin_C_A0174_v1.md#decision-angular-contractivity) | Uniform angular probability for lifts of the graph symmetry, upper bound and attainment. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Regular membership implies the unrestricted finite-rank equation for the finitely generated group. |
| [Finding](#finding) | [JZ19](../literature/JZ19/Yin_U001.md#regular-closure-definitions) | Positive definiteness, finite matrix regularity and relative inverses. |
