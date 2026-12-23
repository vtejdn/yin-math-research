---
author: Yin
---
# Three cosets and a four by four test over the kernel

For a group ring element on three cosets of a normal subgroup we can test the exceptional return with eight ordinary group ring entries over that subgroup.
The sum of absolute coefficients in this test increases by at most a factor of three.
For scalar inputs, integrality of the regular ranks of these tests and the single coefficients suffices for injectivity.

I obtained the estimates on 23 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
They use [the two quotient selections of C1498](Yin_C_A1498_v1.md#statement) and [the affiliated calculation of C1499](Yin_C_A1499_v1.md#statement).

## Statement

Let \(\Gamma\) be a discrete group with normal subgroup \(K\).
Let \(T\in\mathbb C\Gamma\) have support meeting exactly three \(K\)-cosets.
After right translation in \(\Gamma/K\) so one coset is the identity, suppose the three cosets generate a torsion-free subgroup \(Q\) with infinite image in the isometry group of the Euclidean plane.
Write \(L=\|T\|_1\) for the sum of absolute coefficients.
Use left convolution, regular traces summed on matrix diagonals, \(\nu\) for kernel dimension and \(\ell\) for the logarithmic integral of singular values counting a nonzero kernel as \(-\infty\).

The following assertions hold.

1. If all square matrices of size four over \(\mathbb C K\) have integral regular rank, \(T\) is injective.
   For \(T\) integral the rank assumption need only concern integral matrices.
2. In the integral case under the corresponding rank assumption, suppose every injective integral four by four matrix over \(K\) of coefficient sum at most \(3L\) has \(\ell_K\ge-M\), where \(M\ge0\).
   Then
   \[
                         \mathcal P_\Gamma(T)=\ell_\Gamma(T)\ge-M.      \tag{1}
   \]
   In particular the determinant inequality for these kernel tests passes with \(M=0\).
   Individual finiteness of the logarithm on injective integral matrices of this size suffices for individual finiteness here.

More precisely right translate in \(\Gamma\), restrict to the preimage of \(Q\), and name the three coset terms \(A,B,C\) with degrees \(1,x,y\) as in C1498.
It suffices that the three nonzero terms translated separately into \(\mathbb C K\) be injective and, in the second selection of C1498, that the following single test have integral rank.
Form
\[
           F_0=\begin{pmatrix}
              A&0&0&C\\
              B&C&0&0\\
              0&A&C&0\\
              0&0&B&A
           \end{pmatrix}.                                             \tag{2}
\]
Multiply on the left and right by diagonal group matrices to get \(F\) over \(K\), as specified below.
For \(L=\|A\|_1+\|B\|_1+\|C\|_1\) one has \(\|F\|_1\le3L\).
Only the three separate logarithms and that of \(F\) when injective are needed in (1).

Without the integrality assumption on \(F\), still assuming injective coset terms, in this second selection
\[
                    6\nu_\Gamma(T)\le\nu_K(F)\le1 .                   \tag{3}
\]
If \(\nu_K(F)=1\) then \(T\) is injective.
If all three terms have finite logarithms, then
\[
 \begin{array}{ll}
  \ell_\Gamma(T)\ge \big(2\ell_\Gamma(B)+\ell_K(F)\big)/6
                  &\text{if }\nu_K(F)=0,\\[2mm]
  \ell_\Gamma(T)\ge\max_{D=A,B,C}\ell_\Gamma(D)
                  &\text{if }\nu_K(F)=1 .
 \end{array}                                                          \tag{4}
\]
Thus a nonzero kernel here requires a strictly fractional kernel in (2) over the subgroup.

## Argument

### The subgroup matrix

All translations and restrictions above preserve the singular law by unitarity, the regular trace and the coset decomposition.
Integral ranks in size four imply integral ranks for the three translated scalar terms by adjoining three identity entries on the diagonal.
Each nonzero term has positive rank because its image on the identity basis vector is nonzero.
Thus it is injective, hence a unit of the affiliated algebra after translation, by the finite trace.
Whenever its logarithm is finite the unit belongs with its inverse to the logarithmic ring by [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).

The first selection gives the rank and lower bound directly from [C1499 (1)](Yin_C_A1499_v1.md#statement).
In the second, use the cycle matrix (2).
For the diagonal multipliers choose one group element per row and per column so that the degree of every occupied entry becomes the identity in \(Q\).
Indeed the incidence graph is a single eight-cycle.
Choose one vertex multiplier to be the identity and solve successively for the next multiplier in \(Q\) along seven edges so that the left and right multiplier times the intervening degree give the identity.
Consistency at the last edge is exactly the vanishing of the return word \(yx y^{-2}x\) in \(Q\), by the order of the diagonal and off-diagonal entries in (2).
Lift the multipliers arbitrarily to the group.
This puts \(F\) over \(K\), preserving the singular law and all coefficient sums, with
\[
                        \|F\|_1=3\|A\|_1+2\|B\|_1+3\|C\|_1 .
\]

### The one-dimensional obstruction

Set \(X=A^{-1}B,\ Y=A^{-1}C\) and \(W=Y X Y^{-2}X\) as in C1499.
Factor \(\operatorname{diag}(A,C,C,A)\) out of \(F_0\) on the left.
The remaining identity plus cyclic shift has successive weights \(C^{-1}B,C^{-1}A,A^{-1}B,A^{-1}C\).
The three identity eliminations leave \(1-W\).
Thus
\[
             \nu_K(F)=\nu_K(1-W),\qquad
             \ell_K(F)=2\ell_\Gamma(A)+2\ell_\Gamma(C)+\ell_K(1-W)      \tag{5}
\]
where the second assertion assumes finite logarithms for the three terms.
Indeed the eliminations use invertible operations over the affiliated algebra and, for the logarithmic identity, shears of zero logarithm in the logarithmic ring.
Subgroup restriction applies on both sides.

By [C1499 (2)](Yin_C_A1499_v1.md#statement) this proves (3) and the first line of (4).
If the dimension in (5) equals one then \(1-W=0\) by faithfulness.
[C1499 (3)](Yin_C_A1499_v1.md#statement) gives injectivity and the second line of (4).
These cases exhaust the possibilities under the stated rank assumption.
For integral inputs \(L\ge3\), so even after padding the three individual terms to size four the coefficient sums are at most \(L+3\le3L\).
All three logarithms are at least \(-M\) by the hypothesis, and if \(F\) is injective its logarithm is at least \(-M\) too.
The first line of (4) then gives at least \(-M/2\), and every other bound is at least \(-M\).
For individual finiteness one may take \(M\) from this finite list of injective tests.
This proves all assertions.

## Current assessment

[Selected decision](#decision-reviewed-three-cosets)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T23:01 |
| status | open |
| reason | The integral rank criterion, coefficient counts and exact relation to the return await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injectivity and transfer of logarithm bounds for group ring elements meeting three cosets, with the four by four kernel test and explicit estimates. |
| argument | [Argument](#argument) | Move the eight-cycle to the kernel by diagonal translations, identify its last pivot and use the two possible integer nullities. |
| dependency | [C1498](Yin_C_A1498_v1.md#decision-reviewed-planar-images) | Normalization and the two quotient selections including the relation at the eight-cycle. |
| dependency | [C1499](Yin_C_A1499_v1.md#decision-initial) | Rank and logarithm estimates for homogeneous terms, including the identity case. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic inverse criterion and multiplicativity for the pivot calculation. |

### Decision reviewed-three-cosets

| Field | Value |
| --- | --- |
| date | 2026-12-23T23:03 |
| status | proved |
| reason | I accept the proof. Moving the eight entries to the kernel preserves the singular law. Its last pivot has nullity at most one, and at nullity one the identity formula replaces the singular lower bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injectivity and transfer of logarithm bounds for group ring elements meeting three cosets, with the four by four kernel test and explicit estimates. |
| argument | [Argument](#argument) | Move the eight-cycle to the kernel by diagonal translations, identify its last pivot and use the two possible integer nullities. |
| dependency | [C1498](Yin_C_A1498_v1.md#decision-reviewed-planar-images) | Normalization and the two quotient selections including the relation at the eight-cycle. |
| dependency | [C1499](Yin_C_A1499_v1.md#decision-reviewed-homogeneous-blocks) | Rank and logarithm estimates for homogeneous terms, including the identity case. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Logarithmic inverse criterion and multiplicativity for the pivot calculation. |
| review | [R1459](../audits/reviews/Yin_R_A1459_v1.md#finding) | Independent inspection of the full statement, explicit translations into the kernel, rank alternatives and all coefficient and logarithm estimates. |
