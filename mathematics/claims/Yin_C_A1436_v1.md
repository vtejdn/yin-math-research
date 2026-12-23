---
author: Yin
---
# A locally indicable quotient preserves a finite rank denominator exactly

The kernel of an extension need not have integral ranks.
If it has a common rank denominator, passing to a locally indicable quotient above it leaves that denominator unchanged.
On each orbit of the simple blocks of the kernel, the regular closure of the group is a matrix ring over a Hughes-free division ring.
This also gives a stably flat intermediate map even when the kernel is not known to be a universal localization.

I developed this argument on 23 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0003](../tasks/Yin_T_A0003_v3.md#contract), along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
It prepares logarithmic estimates on the individual corners and the comparison of subgroup filtrations.
Compare the [division case of C513](Yin_C_A0513_v1.md#statement) and [C399 v4](Yin_C_A0399_v4.md#rings-rank-groups-and-filtrations) on finite denominators.

## Statement

Let \(k\subseteq\mathbb C\) be a unital subring closed under conjugation.
For a discrete group \(J\) let \(U_J=L^0(\mathcal N(J))\) be the affiliated algebra for left convolution with the group trace \(\tau\).
Use the sum trace on matrices and the ranks of range projections.
Let \(D_J,R_J\) denote the actual division closure and the actual \(*\)-regular closure of \(kJ\) in \(U_J\), respectively.
Let \(d_k(J)\) be the least common positive integer denominator of all finite matrix ranks over \(kJ\), or infinity if none exists.

Let \(N\lhd G\) with locally indicable quotient \(Q\).
If \(d_k(N)<\infty\), then
\[
           d_k(G)=d_k(N),\qquad
           D_N=R_N\ \Longrightarrow\ D_G=R_G .                         \tag{1}
\]
The crossed product \(B=R_N*Q\) formed with lifts in \(G\) embeds by evaluation in \(U_G\).
The inclusion
\[
                               B\longrightarrow R_G                  \tag{2}
\]
is [stably flat](../audits/literature/NR01/Yin_U001.md#higher-tor-boundary).

More precisely, the semisimple Artinian ring \(R_N\) has finitely many primitive central idempotents.
For each orbit of these idempotents under \(Q\) choose a representative \(z\), with stabilizer \(L_z\le Q\), and a minimal nonzero projection \(p\in zR_N\).
For \(F=pR_Np\) we have
\[
                pBp=F*L_z,\qquad
                pR_Gp=\text{a Hughes-free division ring for }F*L_z .    \tag{3}
\]
Here \(pR_Gp\) is generated as a division ring by \(pBp\).
The summand for this orbit in (2) is the corresponding map of full matrix rings of the same size, with one diagonal place per member of a complete orthogonal decomposition into minimal projections in the orbit blocks.

## Argument

### Matrix units on an orbit

Use [C399 v4, the dimension group argument](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) on the unital \(*\)-subring \(kN\).
It applies to any such subring, giving semisimplicity with finite length and projection traces in \(d_k(N)^{-1}\mathbb Z\).
We use the [actual inclusions of subgroup algebras](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients) throughout.
Each lift of \(Q\) normalizes \(R_N\), and the action on its central idempotents is independent of the lift.
The crossed product embeds because distinct cosets are independent over \(U_N\).
Indeed for finitely many left coefficients \(a_i\) multiply by \((1+\sum_i a_i a_i^*)^{-1/2}\) on the left to reduce to bounded coefficients with disjoint Fourier supports as in [C1431](Yin_C_A1431_v1.md#division-closures).
The multiplier is injective.
Thus \(B\subseteq R_G\), and it is closed under the involution.

The central idempotents of \(R_N\) are projections since each commutes with its adjoint and hence is a normal idempotent.
For one orbit the sum \(e\) of its central idempotents commutes with \(G\), so is central in \(U_G\).
Within each block decompose its identity into orthogonal minimal projections, beginning with \(p\) in the chosen block.
Such a decomposition exists by descent on the finite module length.
A minimal projection gives a primitive idempotent, since a nontrivial proper subideal of its right ideal would give a smaller projection by relative inversion.
Conversely all primitive idempotents in one simple Artinian block are equivalent by matrix units.
Conjugation by lifts of \(Q\) carries the blocks in the orbit to each other.
Hence all these projections \(p_i\) with sum \(e\) are equivalent to \(p=p_1\) in \(B\).
Choose \(x_i\in p_i Bp,\ y_i\in p Bp_i\) with
\[
                   x_i y_i=p_i,\qquad y_i x_i=p ,
\]
using \(p\) for the first pair.
This identifies \(eB\) with matrices over \(pBp\) and \(eU_G\) with matrices over \(pU_Gp\), by entries \(y_i a x_j\).
No unitarity of the change of coordinates is needed.

Write \(\dot q\) for a lift of \(q\in Q\).
If \(q\notin L_z\), then \(pR_N\dot q p=0\) by the orthogonality of the central blocks.
If \(q\in L_z\), then \(\dot q p\dot q^{-1}\) and \(p\) are equivalent in the block \(zR_N\).
Take \(a,b\) implementing the equivalence, with \(ab=p\), \(ba=\dot q p\dot q^{-1}\), supported in the corresponding corners.
Then \(u_q=a\dot q\) is a unit of \(pU_Gp\) with inverse \(\dot q^{-1}b\).
It generates \(pR_N\dot q p\) over \(F\) on either side by multiplication with that inverse.
The coefficient ring \(F\) is a division ring by primitivity.
This proves the first assertion of (3).

### Normalized ranks in the corner

Use \(\tau/\tau(p)\) on \(pU_Gp\).
This gives a normalized Sylvester rank on \(F*L_z\).
Let \(H\le L_z\) and \(\chi:H\to\mathbb Z\) be onto with kernel \(J\).
Write \(\widetilde H,\widetilde J\) for the preimages in \(G\).
Take the corner homogeneous unit \(t=u_q\) at a lift \(q\) of one in \(H\).
Then
\[
            U=pU_{\widetilde J}p,\qquad \alpha=\operatorname{Ad}_t
\]
give a regular ring and a rank-preserving automorphism of it.
Indeed conjugation by \(\dot q\) preserves the whole subgroup algebra of affiliated operators, and the corner factors \(a,b\) above map the transformed corner back to the original one with the two products equal to the respective identities.
Rank is unchanged by multiplication with units in the ambient corner.
The same reasoning with \(R_N*J\) shows that \(\alpha\) preserves \(F*J\).
We have the evaluation map from \(U[t^{\pm1};\alpha]\) to \(pU_{\widetilde H}p\).

By [Jaikin-Zapirain and López-Álvarez, Proposition 3.5](../audits/literature/JZLA20/Yin_U001.md#natural-extensions) it suffices for natural extension of the rank to prove
\[
                    \operatorname{rk}(I_n+A t)=n,\qquad A\in M_n(U).   \tag{4}
\]
The proposition requires only a rank-preserving automorphism at this point.
In particular \(t\) need not be unitary.
The circle of characters given by \(\chi\) on \(\widetilde H\) fixes \(U\) and multiplies \(t\) by the circle parameter.
Let \(T=A t\) and \(T_m=T\mathbf1_{[0,m]}(|T|)\).
The bounded \(T_m\) have the same transformation rule as \(T\), and \(\operatorname{rk}(T_m-T)\to0\) by finiteness of the trace.
For \(I_n+w T_m\) the [regularized trace logarithm submean inequality of C509](Yin_C_A0509_v1.md#the-leading-coefficient-and-its-cost) on the disk compares the value at zero to the average at \(|w|=1\).
All the boundary singular laws coincide by that circle action.
Decreasing the regularization to zero shows the ordinary trace logarithm of \(|I_n+T_m|\), counting the kernel, is at least zero, exactly as in [C513, (2)](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
This argument uses a finite trace in the corner.
Thus these matrices have full rank, and rank subadditivity gives (4).

The natural extension formula restricts from \(U\) to \(F*J\) because all finite truncation matrices over \(F*J\) are the same in both computations.
It gives precisely [C814, (3)](Yin_C_A0814_v1.md#a-laurent-series-realization) for \(F*H\).
Since \(L_z\) is locally indicable, [C814](Yin_C_A0814_v1.md#statement) with equal lower and upper ranks makes the normalized rank integer-valued on all matrices over \(F*L_z\).
Indeed the only finitely generated subgroup with finite abelianization is trivial, with rank over the division ring \(F\) already integral.

### The corner division ring

Let \(D(p)\) be the division closure of \(pBp\) inside \(pU_Gp\).
Every scalar there is the value of an expression with inversions at actual units.
Such expressions admit [Schur realizations](Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) over \(pBp\) with an invertible matrix pivot.
Thus each normalized scalar rank is the difference of the integral rank of a bordered matrix and the size of that pivot.
A nonzero scalar has rank one by faithfulness, hence is invertible in the affiliated corner and in \(D(p)\).
So \(D(p)\) is a division ring, closed under adjoints by the same property of \(pBp\).

The division subring for \(J\) above lies in \(pU_{\widetilde J}p\) by reflection of units under subgroup inclusion, applied after adjoining \(1-p\).
Powers of \(t\) are independent over that subring by the circle action.
Indeed applying finitely many distinct circle parameters separates the terms of a finite relation by Fourier inversion on a cyclic group of order larger than the degree span.
A single term vanishes only for zero coefficient because \(t\) is a corner unit.
Thus the skew Laurent polynomial ring over this division subring embeds, with its fraction division ring equal to the one for \(H\) by generation as in [C1431](Yin_C_A1431_v1.md#division-closures).
This is the [Hughes-free condition](../audits/literature/JZLA20/Yin_U001.md#hughes-free) on \(D(p)\).

### Reassembling the blocks

In each \(eU_G\) take the full matrix ring over \(D(p)\) in the coordinates above.
The product of these subrings over the finitely many orbits contains \(B\).
It is generated as a ring by \(B\) and the \(D(p)\), so is closed under the involution.
It is regular by the matrix description and the involution is positive definite in the ambient affiliated algebra.
Thus it is a \(*\)-regular ring containing \(kG\), and contains \(R_G\).
Conversely \(R_G\) contains each \(D(p)\), since it contains \(B\) and is closed under actual inverses by relative inversion.
For inversion inside the corner use \(a+(1-p)\) and subtract \(1-p\) from its inverse.
This proves equality and (3).
If \(D_N=R_N\), then \(B\subseteq D_G\), and the same corner inverse argument gives \(R_G\subseteq D_G\).
The opposite inclusion holds by regularity.

For a finite matrix over \(R_G\), its rank on each orbit is an integer multiple of \(\tau(p)\).
Indeed after passing to the displayed matrix coordinates, elimination over \(D(p)\) reduces it to a rectangular diagonal matrix with entries \(p\) and zero.
The coordinate maps between the direct sum of the \(p_i\)-spaces and copies of the \(p\)-space preserve dimension since their products in the two orders give the respective identities.
Equivalently each of the two rank inequalities follows by factoring through the corresponding coordinate maps in the opposite direction.
Hence every rank over \(kG\) belongs to \(d_k(N)^{-1}\mathbb Z\), and restriction to \(N\) proves equality in (1).

Finally apply [C1431](Yin_C_A1431_v1.md#statement) to (3) on each orbit.
The self-tensor and the positive self-Tor assertions carry over to full matrix rings.
Explicitly, for a free right resolution of \(D(p)\) over \(pBp\), take matrices of the indicated size in each degree.
These are free right modules over the matrix ring, and after tensoring with the new target the complex is the matrix of the old tensor complex by matrix multiplication on the indices.
This identification holds on free modules, hence term by term, with the multiplication map as augmentation to the target after tensoring.
Finite products split by the central idempotents.
This proves (2).

## Current assessment

[Selected decision](#decision-reviewed-finite-denominator)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T15:59 |
| status | open |
| reason | The rank and closure assertions at finite denominator and the intermediate stable flatness require independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Preservation of every finite rank denominator along a locally indicable quotient, the corner division rings, closure equality when it holds on the kernel and stable flatness over the intermediate crossed product. |
| argument | [Argument](#argument) | Matrix units on each orbit, natural extension for nonunitary corner lifts by spectral truncation, integral ranks in each normalized corner and the decomposition of the regular closure. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Semisimplicity and the dimension group of the regular closure for a general unital star subring of the affiliated algebra. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions, ranks and reflection of units for subgroups. |
| dependency | [JZLA20, U001](../audits/literature/JZLA20/Yin_U001.md#natural-extensions) | Proposition 3.5 for a rank-preserving automorphism of a regular ring. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Submean inequality for the bounded regularized matrix pencil. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary logarithm on the circle after decreasing regularization. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Integrality for a crossed product over a division ring with the natural extension property. |
| dependency | [C12](Yin_C_A0012_v1.md#decision-reviewed-compatible-specialization) | Schur realizations over the input ring with actual matrix inverses. |
| dependency | [C1431](Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | Cyclic fraction rings, independence of subgroup cosets and stable flatness over a crossed product on a locally indicable group. |
| support | [JZLA20, U001](../audits/literature/JZLA20/Yin_U001.md#hughes-free) | Hughes freeness for a crossed product. |
| support | [NR01, U001](../audits/literature/NR01/Yin_U001.md#higher-tor-boundary) | Stable flatness convention. |

### Decision reviewed-finite-denominator

| Field | Value |
| --- | --- |
| date | 2026-12-23T16:02 |
| status | proved |
| reason | I accept the proof after R1392. The statement now makes explicit the unital coefficient subring convention of the proof and review. Spectral truncation in the corner gives the rank test without assuming integrable logarithms, and the same full matrix coordinates transport both the denominator and the self-Tor calculation. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Preservation of every finite rank denominator along a locally indicable quotient, the corner division rings, closure equality when it holds on the kernel and stable flatness over the intermediate crossed product. |
| argument | [Argument](#argument) | Matrix units on each orbit, natural extension for nonunitary corner lifts by spectral truncation, integral ranks in each normalized corner and the decomposition of the regular closure. |
| dependency | [C399 v4](Yin_C_A0399_v4.md#decision-reviewed-regular-graph-filtrations) | Semisimplicity and the dimension group of the regular closure for a general unital star subring of the affiliated algebra. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Actual inclusions, ranks and reflection of units for subgroups. |
| dependency | [JZLA20, U001](../audits/literature/JZLA20/Yin_U001.md#natural-extensions) | Proposition 3.5 for a rank-preserving automorphism of a regular ring. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Submean inequality for the bounded regularized matrix pencil. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Ordinary logarithm on the circle after decreasing regularization. |
| dependency | [C814](Yin_C_A0814_v1.md#decision-reviewed-rank-comparison) | Integrality for a crossed product over a division ring with the natural extension property. |
| dependency | [C12](Yin_C_A0012_v1.md#decision-reviewed-compatible-specialization) | Schur realizations over the input ring with actual matrix inverses. |
| dependency | [C1431](Yin_C_A1431_v1.md#decision-reviewed-positive-tor) | Cyclic fraction rings, independence of subgroup cosets and stable flatness over a crossed product on a locally indicable group. |
| support | [JZLA20, U001](../audits/literature/JZLA20/Yin_U001.md#hughes-free) | Hughes freeness for a crossed product. |
| support | [NR01, U001](../audits/literature/NR01/Yin_U001.md#higher-tor-boundary) | Stable flatness convention. |
| review | [R1392](../audits/reviews/Yin_R_A1392_v1.md#finding) | Independent inspection of the full statement and proof, including the cyclic criterion for nonunitary lifts, both closure conclusions and stable flatness of the intermediate inclusion. |
