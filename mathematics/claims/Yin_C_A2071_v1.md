---
author: Yin
---

# Complementary ranks on all input projections and finite attainment

A delegated researcher obtained this argument for Yin on 27 December 2026 UTC for [A0003 v3](../tasks/Yin_T_A0003_v3.md#contract) on [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
Ask for an opposite to the rank of a given group-ring matrix on all input projections at once, with an error bounded by the dimension of a boundary.
In the binary lamplighter calculation below this fails even at integer rank, although the ordinary numerical residue then vanishes.
The group in that calculation has torsion.
On the positive side the test gives an approximation with just the original letters in all comparison matrices, at the cost of increasing matrix size.
The issue of attainment at a finite size survives.

## Statement

### One bound at all projections

Use left convolution of a finitely generated discrete group \(G\), \(M=\mathcal N(G)\) with group trace \(\tau\), \(U=L^0(M)\), and the actual division and star-regular closures \(D_G,R_G\) in \(U\).
Use the sum \(\mathrm t\) of traces on matrix diagonals for rank and nullity \(\nu\).
Take the identity and the given generators as \(S\).
For a projection \(e\in M\), a finite subset \(F\) of \(G\) and a matrix \(A\) of width \(n\), put
\[
 e_F=\bigvee_{s\in F}s e s^*,\qquad
 b(e)=\tau(e_S)-\tau(e),\qquad
 f_A(e)=\operatorname{rk}(A(I_n\otimes e)).
\]
Write \(f\sim h\) when \(|f(e)-h(e)|\le C b(e)\) at every \(e\) for one finite constant \(C\).
At \(b(e)=0\) this requires equality.
For every generator \(s\), the rank of \([e,s]\) is \(2(\tau(e\vee s e s^*)-\tau(e))\), since the kernel of the difference of two projections consists of the common image and the common kernel.
This rank is unchanged on replacing \(s\) by its inverse.
The product rule for commutators and subadditivity now give
\[
        \tau(e_F)-\tau(e)\le C_F b(e)
                   \quad\text{for every finite }F\ni 1.
\]
Indeed each added subspace costs at most its individual increase over \(e\).
Thus the relation is independent of the finite marking.

The proposed test on \(A\) over \(\mathbb CG\) is
\[
 \exists B\text{ over }\mathbb CG,\quad \exists m\in\mathbb Z,\qquad
             f_A+f_B\sim m\tau.                                      \tag{1}
\]
Allow empty blocks.
Block sum adds functions, so (1) asks whether \(f_A\) has an additive inverse among these functions modulo \(\sim\) and integer multiples of \(\tau\).
At \(e=1\) one recovers the numerical opposite required by [C1985 (3)](Yin_C_A1985_v1.md#the-intersection).
A failure of (1) for one matrix on a torsion-free \(G\) would refute deletion on that very group.
Indeed the kernel projection has entries in \(R_G\) by [matrix regularity in JZ19, Sections 3–4](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
If any entry is outside \(D_G\), that entry satisfies the original equation with both fractions by [C131 v1](Yin_C_A0131_v1.md#statement).

For every \(A\), rationality of the kernel projection implies (1).
For a fixed \(B\) and \(m=\operatorname{rk}A+\operatorname{rk}B\) integral, the condition on those data is equivalent to the [vanishing infimum (3)](#the-exact-gap-between-the-test-and-rationality) for some fixed number of extra identity coordinates.
Attainment at a finite size for some such data is equivalent to rationality of the projection.
In the direction from rationality one may even take \(d=1\) and a constant comparison matrix in (3).

The [twelve copies of the signed current](#the-numerical-opposite-can-miss-the-obstruction) have integer rank but admit no \(B\) in (1).
The discrepancy cannot be bounded even on a sequence of projections of trace tending to one.
In contrast, for groups with the [conjugation gap below](#where-to-test-the-mechanism) the numerical opposite suffices for (1).

## Argument

### Necessity
For each fixed matrix \(X\) over \(R_G\), the rank of the commutator with diagonal copies of \(e\) is bounded by \(C_X b(e)\) by the product rule and [C540, crossing an event boundary](Yin_C_A0540_v1.md#crossing-an-event-boundary).
Use the calculation in [C1384, compression on the regular closure](Yin_C_A1384_v1.md#compression-on-the-regular-closure) before taking any limit.
Dropping the part of \(Xe\) outside \(e\) changes rank by at most this bound.
Replacing \(eXYe\) by \(eXeYe\) has the same type of error, from \(eX(1-e)Ye\).
Here and below matrix sizes determine the diagonal copies.
Consequently invertible row and column transformations over \(R_G\) preserve \(f_X\) modulo \(\sim\), by applying the product bound first to the transformations and then to their inverses.
In particular \(f_{XY}(e)\le\min(f_X(e),f_Y(e))+O(b(e))\) for any two fixed compatible matrices over \(R_G\).
Apply this bound to \(H=X^\dagger X\) and \(X=XH\), with \(X^\dagger\) the inverse between supports extended by zero, to obtain \(f_X\sim f_H\).
For a projection \(P\) over \(R_G\), the rank of \(ePe-(ePe)^2=eP(1-e)Pe\) bounds the difference between rank and trace of \(ePe\), by the spectral projection on \((0,1)\).
This proves
\[
       f_X\sim (e\mapsto \mathrm t((X^\dagger X)e)),\qquad
       f_A+ f_{\pi_{\ker A}}\sim n\tau.                              \tag{2}
\]
If \(P=\pi_{\ker A}\) is over \(D_G\), use [C131 v2](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations) and [C1985](Yin_C_A1985_v1.md#linear-operations-and-rank-arithmetic) to write \(P=\alpha L^{-1}\beta\) with \(L\) an affiliated unit of size \(l\) over the group ring and \(\alpha,\beta\) constant.
The group-ring matrix
\[
                   B=\begin{pmatrix}L&\beta\\-\alpha&0\end{pmatrix}
\]
is equivalent by invertible transformations over \(D_G\) to \(I_l\oplus P\).
This gives (1) with \(m=l+n\).
In particular, (1) does not assume that the image of \(P\) is free as a module over \(D_G\).

### The exact gap between the test and rationality

For fixed \(A,B\) with \(\operatorname{rk}A+\operatorname{rk}B=m\in\mathbb Z\), take
\[
 T=A\oplus B\oplus I_j,\qquad k=m+j,\qquad w=\text{width of }T.
\]
Then (1) for these \(B,m\) amounts to the following condition for some integer \(j\ge0\), fixed before taking the infimum.
\[
 \inf_{\substack{d\ge1,\ V\in M_{dw,dk}(\operatorname{span}_{\mathbb C}S)}}
                 d^{-1}\nu(T^{\oplus d}V)=0 .                       \tag{3}
\]
One may take \(j\ge1\).
If \(k=0\), then both \(A,B\) vanish, (1) and (3) are immediate, and one may add an identity to avoid empty comparisons.
Here multiplication takes place entirely in the original group.

Indeed, apply [C1120 (2)](Yin_C_A1120_v1.md#matrix-substitutions) to the maps \(T E_{ih}s\) from \(U^k\) to the image of \(T\), for all scalar matrix units of size \(w\) by \(k\) and \(s\in S\).
Its matrix substitutions are exactly the products in (3).
For a projection module \(W\le U^k\), let \(eU\) be the sum of its coordinate images.
Then \(W\le(eU)^k\) and the sum of the images of \(W\) under the indicated maps is \(T\big((e_SU)^w\big)\), since each coordinate can be sent separately to each position.
Thus the supremum of input dimension minus summed image dimension is unchanged on considering \(W=(eU)^k\) alone.
In particular (3) means
\[
              f_A(e_S)+f_B(e_S)+j\tau(e_S)\ge (m+j)\tau(e)
                        \quad\text{for every }e.                    \tag{4}
\]
By monotonicity (1) gives (4) with any integer \(j\ge C\).
Conversely (4) bounds \(m\tau(e)-f_A(e)-f_B(e)\) from above by \(w b(e)\), by counting the additional input dimension.
Apply this also at \(1-e\).
One has \(b(1-e)\le |S| b(e)\) by the individual commutator bounds.
By (2) the sum of the two discrepancies is \(O(b(e))\) since the two traces of the initial support add to \(m\).
This gives the other sign.

Requiring **attainment** in (3) for some choice of \(B,m,j\) is equivalent to rationality of \(\pi_{\ker A}\).
For the forward implication put \(Z=T^{\oplus d}V\).
Injectivity gives rank \(dk\), so its image on affiliated columns equals the image of \(T^{\oplus d}\) by faithfulness of the trace.
The Gram projection \(Z(Z^*Z)^{-1}Z^*\) is rational by [Gram elimination](Yin_C_A0131_v2.md#linear-pencils-for-scalar-rational-operations).
Its first block gives the left support \(Q\) of \(A\), hence \(A^\dagger=A^*(AA^*+I-Q)^{-1}\) and \(\pi_{\ker A}=I-A^\dagger A\) are rational.
Conversely for the border \(B\) above take \(j=0,\ d=1\) and use the constant map \(V(x,z)=(x,z,x)\) on \(U^n\oplus U^l\).
In the kernel one has \(Ax=0,\ Lz=-\beta x,\ \alpha z=0\), hence \(Px=0\).
The first equation gives \(Px=x\), forcing \(x=z=0\).
An identity block can always be added simultaneously to \(T,V\).

Thus replacing finite attainment by an infimum imposes a specific boundary estimate.
This is the distinction from the free letters used to realize the dimension inequality in [C2009 (1)](Yin_C_A2009_v1.md#a-finite-set-of-translations) and [C2032 (6)](Yin_C_A2032_v1.md#argument).
Here there is no claim of finite attainment from (4).

### The numerical opposite can miss the obstruction

Take \(G=C_2\wr\mathbb Z\), with the shift \(u\) and the lamp at zero as generators.
Use the signed current matrix \(h\) of [C173](Yin_C_A0173_v1.md#statement), and \(A=h^{\oplus 12}\).
Its rank is 11.
Indeed each cell of equal run lengths \(n,n\) contributes one kernel dimension by [the cell calculation](Yin_C_A0177_v2.md#binary-cells-in-the-indicated-representations).
Summing the diagonal entries of the cell projection over the possible positions of the origin gives one.
The probability of the prescribed cell starting at a fixed site is \(2^{-2n-2}\), whose sum over \(n\ge1\) is \(1/12\).
Thus the numerical opposite is available even with no extra block.

Suppose (1) holds for a group-ring matrix \(B\) and integer \(m\).
For a periodic binary configuration \(\omega\) of period \(a\), write \(X_\omega\) for the matrix over \(\mathbb C(z)\) obtained by grouping the sites in a period, with \(z\) the translation by one period as in [C138](Yin_C_A0138_v1.md#finite-height-relations-at-a-periodic-configuration).
The estimate in (1) would force
\[
       \operatorname{rk}_{\mathbb C(z)} A_\omega+
       \operatorname{rk}_{\mathbb C(z)} B_\omega=ma                     \tag{5}
\]
at every period.

In the Fourier representation of the lamps fix a propagation radius \(R\ge1\) for \(A,B\), enlarged to include every bit read in each column.
Take \(N\) a multiple of \(a\).
Choose a cylinder \(c\) prescribing the periodic configuration throughout the windows needed at input heights \(0,\ldots,N-1\).
On disjoint further sites require one bit equal to one followed by \(N+2R+2\) zero bits.
This guarantees that \(u^i c u^{-i}\) are pairwise orthogonal for \(-R\le i\le N+R\), since a nonzero shift of that marker by at most \(N+2R\) steps forces incompatible bits.
Write \(e=\sum_{i=0}^{N-1}u^i c u^{-i}\).
The lamp commutes with \(e\), so \(\tau(e)=N\tau(c)\) and \(b(e)=\tau(c)>0\).

For either matrix \(X\) the maps \(u^ic\) identify the input summands with \(cU\), and likewise for the enlarged list of output heights.
Each local coefficient acts by its prescribed scalar after the corresponding translation.
Consequently \(f_X(e)\) is \(\tau(c)\) times the ordinary complex rank of the periodic matrix on these \(N\) input heights with all rows kept.
This last rank differs from \((N/a)\operatorname{rk}_{\mathbb C(z)} X_\omega\) by a bounded amount independent of \(N\).
Indeed wrap the height interval into a cycle with a generic nonzero scalar multiplier at the seam.
Only the boundary columns change after embedding both output spaces by zero extension, so the change of rank is bounded.
On the \(N/a\) cells the translation by one period then has the distinct roots of that multiplier as eigenvalues.
Choose the multiplier so that all its \((N/a)\)-th roots avoid the finitely many exceptional nonzero evaluations of a maximal nonvanishing Laurent minor of each matrix of positive rank.
Each cell after diagonalization contributes exactly the Laurent rank.
Divide (1) by \(N\tau(c)\) and let \(N\) increase to obtain (5).

For \(\omega\) repeating \(1^n0^q\), [C173, consecutive runs](Yin_C_A0173_v1.md#kernel-on-two-consecutive-runs) gives
\[
       \operatorname{rk}_{\mathbb C(z)} B_\omega
               =(m-12)(n+q)+12\,\mathbf1_{\{n=q\}}.                 \tag{6}
\]
The upward jump in (6) is impossible even for rectangular \(B\).
Here is a variation on the [two-run determinant argument](Yin_C_A0173_v1.md#a-finite-sum-of-products-for-every-rational-numerator) that allows both diagonal blocks to be singular.

For all sufficiently large \(n,q\), separate the two runs with their boundary positions labelled at each end.
The matrix is
\[
                  \operatorname{diag}(C_n,D_q)+YZ,
\]
where the factorization of the crossing entries uses a fixed number \(b_0\) of columns of \(Y\).
Indeed outside fixed end strips the shifts and bit windows stay in the same run.
The crossing entries, including the powers of \(z\) at the seam, are constant in the end labels.
Thus the top and bottom parts of \(Y\) depend only on \(n,q\) respectively, and similarly for the two parts of \(Z\).
Border the diagonal matrix by \(Y,Z,-I_{b_0}\), increasing rank by \(b_0\) by the Schur formula.
Eliminate maximal pivots in \(C_n,D_q\) separately, with ranks \(c_n,d_q\).
The remaining interior-to-interior blocks vanish.
The remaining interior rows meet only the \(b_0\) border columns, so each run needs at most \(b_0\) of these rows, by taking a basis separately in each run.
The analogous column reduction costs at most \(b_0\) columns per run.
After padding with zeros, the remaining matrix \(H_{nq}\) has fixed size, at most \(3b_0\) in each direction.
The new border block is a constant plus separate pivot corrections in \(n\) and \(q\).
Thus every entry, and hence every fixed minor, is a finite sum of products of a function of \(n\) and a function of \(q\) over \(\mathbb C(z)\).

Now the rank on the left of (6) is \(c_n+d_q-b_0+\operatorname{rk}H_{nq}\).
Fixing one index at a time in (6) shows that the two integers \(c_n-(m-12)n\) and \(d_n-(m-12)n\) are bounded.
Pass to an infinite common index set where the pair is constant.
Then \(H_{nq}\) has a constant rank \(r_0\) off the diagonal and strictly larger rank on it.
One fixed minor of size \(r_0+1\) is nonzero at infinitely many diagonal entries and vanishes off the diagonal.
Its scalar array has unbounded finite submatrix ranks, contradicting the finite sum of products.
This excludes (1) for \(A\), without first assuming a rational formula for its kernel projection.

### Where to test the mechanism

The step from a limit of normalized ranks to a uniform bound at the boundary matters even on cuts approaching the identity.
In the failed test above take \(m=\operatorname{rk}A+\operatorname{rk}B\) if this is integral.
For a period violating (5), the defects divided by \(b(e)\) are unbounded whereas \(\tau(e)\to0\) by the marker length.
By (2) and \(b(1-e)\le |S|b(e)\), the bound also fails on \(1-e\).
These projections have trace tending to one and give the canonical state in the limit.
The limit in [C1384 (6)](Yin_C_A1384_v1.md#laws-from-compression) loses this information.
For the binary lamplighter even uniqueness of the graph law holds by [C1384](Yin_C_A1384_v1.md#application-to-wreath-products).

A possible torsion-free refutation would be a matrix of **integer** rank for which (1) fails for every \(B\).
One way this could happen uses projections with small boundary relative to both sides and an upward jump forced for every proposed complementary matrix on a coupled array of cuts.
Such a refutation requires an actual realization of the cuts.
Replacing the lamp by \(\mathbb Z\) and forcing exact equality of character values at repeated sites fails by [C138](Yin_C_A0138_v1.md#encoding-the-input-columns).
The difference of the two lamps is injective there, so no nonzero projection can be supported on that equality.
The calculation supplies no torsion-free instance.

There is also a restriction on where this can work.
If conjugation has the gap [C2009 (2)](Yin_C_A2009_v1.md#a-finite-set-of-translations) on \(G\) itself, enlarge \(S\) by the gap set.
Applied to \(e-\tau(e)\), the gap gives \(2b(e)\ge\gamma^2\tau(e)(1-\tau(e))\) by bounding squared Hilbert space distance by rank for a difference of projections.
For every \(A\) of width \(n\), \(f_A(e)\le n\tau(e)\) and \(f_A(e)\ge \operatorname{rk}A-n(1-\tau(e))\).
Together with \(0\le f_A(e)\le\operatorname{rk}A\), these give
\[
 |f_A(e)-\operatorname{rk}A\,\tau(e)|
           \le n\min(\tau(e),1-\tau(e))\le 4n b(e)/\gamma^2 .
\]
Thus (1) adds nothing to the numerical residue on these groups.
In this regime a stronger open condition asks whether for **every** integer-rank \(A\) one can attain (3) after some identity stabilization with \(B\) empty.
The gap gives the infimum without the scalar coverage assumption of [C2032](Yin_C_A2032_v1.md#statement).
Attainment with \(B\) empty would remove the integer-rank obstruction on this class, leaving the availability of negative residues.
Failure with \(B\) empty alone would only exclude this strengthened construction.
For arbitrary groups one still needs the simultaneous opposite in (1) and finite attainment for some such opposite.
[The unrestricted finite-rank equation](Yin_C_A0131_v1.md#statement) detects \(R_G\), so neither the reductions nor the example with torsion resolve the original equivalence.

## Current assessment

[Selected decision](#decision-reviewed-complementary-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:06 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The boundary condition (1), equivalence with the infimum (3), finite attainment with an auxiliary matrix, rank-eleven obstruction on the binary lamplighter, projections approaching the identity and the spectral gap case. |
| argument | [Argument](#argument) | Compression and Schur bordering, the matrix substitution formula, exact recovery, marker cuts, finite interval elimination with singular blocks and the estimates at small boundary. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational matrix operations, regularity of the larger closure and the numerical residue comparison. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Characterization of the original finite-rank equation over the group algebra. |
| dependency | [C540](Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | Bounds on the rank of commutators with the initial projection for each fixed entry of the regular closure. |
| dependency | [C1384](Yin_C_A1384_v1.md#decision-reviewed-compressions) | Compression on the regular closure and comparison with limits of graph laws, including the lamplighter case. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Square group-ring pencil realization of rational matrices and Gram inversion. |
| dependency | [C1120](Yin_C_A1120_v1.md#decision-reviewed-twist-descent) | The matrix substitution formula (2) over a finite tracial von Neumann algebra. |
| dependency | [C173](Yin_C_A0173_v1.md#decision-two-run-kernel) | Signed current operator, ranks on the two-run configurations and the original determinant comparison. |
| dependency | [C177 v2](Yin_C_A0177_v2.md#decision-reviewed-decorated-lamps) | Binary cell decomposition and dimensions for the signed current. |
| dependency | [C138](Yin_C_A0138_v1.md#decision-periodic-scalar-test) | The lamp Fourier representation, periodic matrix convention, and the obstruction for repeated continuous lamp coordinates. |
| support | [C2009](Yin_C_A2009_v1.md#a-finite-set-of-translations) | Comparison with a free direct factor and the statement of the conjugation gap. |
| support | [C2032](Yin_C_A2032_v1.md#argument) | Comparison with using free directions in an amalgam. |

### Decision reviewed-complementary-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-27T11:12 |
| status | proved |
| reason | I accept the boundary estimate, the zero infimum and finite attainment criteria and both examples at their stated scopes. The locator for matrix regularity now points directly to JZ19 as checked in R2038. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The boundary condition (1), equivalence with the infimum (3), finite attainment with an auxiliary matrix, rank-eleven obstruction on the binary lamplighter, projections approaching the identity and the spectral gap case. |
| argument | [Argument](#argument) | Compression and Schur bordering, the matrix substitution formula, exact recovery, marker cuts, finite interval elimination with singular blocks and the estimates at small boundary. |
| dependency | [C1985](Yin_C_A1985_v1.md#decision-reviewed-free-factor-residues) | Rational matrix operations and the numerical residue comparison, with the regular-closure convention made explicit in R2038. |
| dependency | [C131](Yin_C_A0131_v1.md#decision-group-algebra-criterion) | Characterization of the original finite-rank equation over the group algebra. |
| dependency | [C540](Yin_C_A0540_v1.md#decision-reviewed-kernel-characters) | Bounds on the rank of commutators with the initial projection for each fixed entry of the regular closure. |
| dependency | [C1384](Yin_C_A1384_v1.md#decision-reviewed-compressions) | Compression on the regular closure and comparison with limits of graph laws, including the lamplighter case. |
| dependency | [C131 v2](Yin_C_A0131_v2.md#decision-division-closure-criterion) | Square group-ring pencil realization of rational matrices and Gram inversion. |
| dependency | [C1120](Yin_C_A1120_v1.md#decision-reviewed-twist-descent) | The matrix substitution formula (2) over a finite tracial von Neumann algebra. |
| dependency | [C173](Yin_C_A0173_v1.md#decision-two-run-kernel) | Signed current operator, ranks on the two-run configurations and the original determinant comparison. |
| dependency | [C177 v2](Yin_C_A0177_v2.md#decision-reviewed-decorated-lamps) | Binary cell decomposition and dimensions for the signed current. |
| dependency | [C138](Yin_C_A0138_v1.md#decision-periodic-scalar-test) | The lamp Fourier representation, periodic matrix convention, and the obstruction for repeated continuous lamp coordinates. |
| support | [C2009](Yin_C_A2009_v1.md#a-finite-set-of-translations) | Comparison with a free direct factor and the statement of the conjugation gap. |
| support | [C2032](Yin_C_A2032_v1.md#argument) | Comparison with using free directions in an amalgam. |
| review | [R2038](../audits/reviews/Yin_R_A2038_v1.md#finding) | Independent review of every statement and argument, all direct inputs, the periodic rank obstruction and the spectral gap estimate. |
