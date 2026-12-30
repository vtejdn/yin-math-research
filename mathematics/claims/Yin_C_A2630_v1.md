---
author: Yin
---

# Detecting the first output before a long delay

On 30 December 2026 UTC a strategy delegate for Yin tested the simultaneous replacements in [S49](../strategies/Yin_S_A0049.md#route) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract).
Here I use that calculation to analyze the square after removing every matching equation of [C2623](Yin_C_A2623_v1.md#statement).
Allow the new instructions to mix the clock and data, with no restriction on the powers of the clock shift \(V\).
The obstruction below comes from the time shift \(S\) of [C2619](Yin_C_A2619_v1.md#statement).
When the instructions have \(S\)-degree zero, the first fifteen outputs already detect any loss except for a rank failure or the costs of the auxiliary equations and the direct term.
This tests the logarithm on the whole space and requires no approximation at an intermediate time.

## Statement

Let \(G=J\rtimes\langle S\rangle\) with \(\langle S\rangle\cong\mathbb Z\), and put \(\alpha=\operatorname{Ad}_S\).
Use left convolution, regular trace summed on matrix diagonals, \(\mathcal P\) for the logarithmic integral omitting the kernel and \(\ell\) for the logarithm counting the kernel.
Write \(U_H=L^0(\mathcal N(H))\) for \(H=J,G\) and use the [logarithmic ring of C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
For integers \(r\ge1\) and \(h\ge r\) take the square
\[
        T=\begin{pmatrix} S^h a & L\\ R&I-X\end{pmatrix},
        \qquad X=S D ,
        \qquad
        a\in U_J,\quad L\in U_J^{1\times r},\quad
        R\in U_J^{r\times1},\quad D\in M_r(U_J).
        \tag{1}
\]
Suppose all four coefficients are obtained from a joint integral square over \(J\) by taking the Schur complement at an affiliated invertible pivot \(K\), with blocks ordered as \(\left(\begin{smallmatrix}a&L\\R&D\end{smallmatrix}\right)\).
More generally one may use separate systems with \(K\) their direct sum, selecting the required entries.
Let \(M\) be any integral square over \(G\) with Schur complement \(T\) at an affiliated invertible pivot \(K_0\).
We set aside a loss on either pivot by first taking \(\ell(K),\ell(K_0)>-\infty\).
Then all four coefficients are in the logarithmic ring by C513.

Define columns, scalar outputs and matrices over \(U_J\) by
\[
        w_0=R,\qquad w_{j+1}=\alpha(Dw_j),\qquad
        c_j=Lw_j,\qquad W_j=(w_0,\ldots,w_{j-1}).
        \tag{2}
\]
Test the ranks of \(W_1,\ldots,W_r\), the scalars \(c_0,\ldots,c_{r-1}\) and \(a\).
If any rank is nonintegral, an integral matrix over \(J\) has nonintegral rank.
For torsion-free \(G\) this would give a torsion-free counterexample to both bounds by [C1114](Yin_C_A1114_v1.md#statement), possibly on another group.
In the remaining cases the following bounds hold.

* If \(c_d\) is the first nonzero scalar among the indicated outputs, \(M\) is injective and
  \[
                \mathcal P(M)\ge \ell(K_0)+\ell(c_d).                 \tag{3}
  \]
* If all \(r\) outputs vanish, every later output vanishes too.
  Then \(M\) is injective for \(a\ne0\) and has nullity one for \(a=0\), with
  \[
                \mathcal P(M)\ge \ell(K_0)+\mathcal P(a).             \tag{4}
  \]

In particular no strong Atiyah hypothesis on the class of groups is needed.
Only finitely many ranks over \(J\) enter these alternatives.
At bounded sizes and coefficient sums of the integral systems all the ranks and nonpivot scalar costs are tested by integral matrices over \(J\) of bounded sizes and coefficient sums, independently of \(h\).
In the clock application below, the selected measured inputs give a strict dimension increase at every step up to the prescribed length.
With the actual replacement using one clock scalar and an identity at the last time, (5) below gives a determinant bound without testing the instruction ranks.

## Argument

### The first output

By induction \(X^jR=w_jS^j\).
For \(d<r\) as in (3), subtract \(L\sum_{j=0}^{d-1} X^j\) times the lower block row from the upper row of (1), with the empty sum zero.
This keeps the upper left entry since \(LX^jR=c_jS^j=0\) for \(j<d\), and leaves \(LX^d\) at upper right.
Multiply the upper row on the left by \(S^{-d}\).
The result is a polynomial in nonnegative powers of \(S\) with constant coefficient
\[
         \begin{pmatrix}0&S^{-d}LX^d\\R&I\end{pmatrix}.
\]
Indeed \(h>d\), and \(S^{-d}LX^d\) has degree zero.
The Schur complement at the identity is \(-\alpha^{-d}(c_d)\).
It is injective because its rank is a nonzero integer at most one.
If \(\ell(c_d)>-\infty\), [C513 (2)](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) and the zero logarithms of the shear and row unitary give (3) after restoring \(K_0\).
For \(\ell(c_d)=-\infty\) the bound is vacuous, but injectivity still follows from the rank calculation below.

For any square polynomial of size \(b\) in nonnegative \(S\)-degrees over \(U_J\) with injective constant coefficient, clear the coefficients on the left by a common bounded injective multiplier over \(J\).
For coefficients \(A_i\), the choice \((I+\sum_i A_i A_i^*)^{-1/2}\) works as in C513.
Every finite lower triangular interval matrix of [C509 (1)](Yin_C_A0509_v1.md#statement) for the bounded polynomial is injective by successive solution from its diagonal.
Its rank at length \(n\) is \(nb\), so (1) there gives full rank \(b\) on the group.
The multiplier, row operations and auxiliary elimination preserve the affiliated kernel dimension, giving the asserted injectivity of \(M\).

### Why the columns cannot first be observed later

Use the [right modules of affiliated columns](Yin_C_A0453_v1.md#conventions-on-modules-and-traces).
Put \(E_j=W_j U_J^j\), with \(E_0=0\).
The modules increase inside \(U_J^r\).
If \(E_{j+1}=E_j\), then \(w_j\in E_j\) and \(v\mapsto\alpha(Dv)\) preserves \(E_j\) by semilinearity and (2).
Thus every subsequent column lies in \(E_j\).
If all inclusions up to \(E_r\) are strict, the integer dimensions increase by at least one each time and \(E_r=U_J^r\).
Here equality of dimensions for nested projection modules gives equality by faithfulness.
Consequently \(E_r\) is invariant in both cases.
When the first \(r\) outputs vanish, \(L\) annihilates this module.

Over \(U_G\) the module \(E=W_r U_G^r\) is invariant under \(X\) since \(X w_j=w_{j+1}S\).
It contains the image of \(R\) and \(LE=0\).
The matrix \(I-X\) is invertible in the logarithmic ring with \(\ell(I-X)\ge0\) by C513 at constant coefficient \(I\).
Its restriction to \(E\) is injective into \(E\), hence onto by the dimension of its image projection.
It follows that \(L(I-X)^{-1}R=0\), without summing a series.
The remaining Schur complement of (1) equals \(S^h a\), proving (4) for \(a\ne0\) by elimination and rank integrality of \(a\).
For \(a=0\) the nullity is one.
Delete the scalar external row and column of \(M\), ordering \(M\) so that these correspond to the top left entry of (1).
The resulting square retains the full rank of \(M\) and has Schur complement \(I-X\) at \(K_0\).
Its logarithm is at least \(\ell(K_0)\), and [C509's submatrix comparison](Yin_C_A0509_v1.md#stabilization-and-iteration) gives (4).

### Fixed integral costs

All rank tests and every nonzero scalar \(u=c_d\) or \(u=a\) used in (3)–(4) are Schur complements of integral systems \(B_u\) over \(J\), allowing rectangular outer blocks for \(W_j\).
Use copies of the given coefficient systems, conjugating every entry by the required power of \(S\), and impose the sums and products in (2) with identity on the intermediate outputs.
The pivot \(K_u\) is block triangular with diagonal blocks given by the conjugated pivots and identities.
For clarity, impose a linear relation \(y=A x+Bz,\ 0=Cx+Kz\) for each application of the prescribed system.
With the input columns already available, the unknowns \(z,y\) give triangular pivots \(K,I\).
Linear combinations of earlier outputs need only identity pivots.
Use the same construction at each conjugated system and retain the desired final equation.
Elimination shifts ranks by the integer pivot size, proving the rank alternative.
For a nonzero scalar of rank one,
\[
                     \ell(u)=\mathcal P(B_u)-\ell(K_u).
\]
At bounded order and total absolute integral coefficient sum for \(M\) and the coefficient systems, the orders and coefficient sums of these tests are bounded in terms of those bounds and \(r\) alone.
Conjugation permutes group labels and (2) uses at most \(r-1\) steps.
Hence \(\ell(K_u)\) is bounded above by its order times the logarithm of the maximum of one and its coefficient sum.
Unbounded loss thus requires a rank failure or unbounded loss on \(K_0,K\) or one of the indicated bounded systems over \(J\).
The tests over \(J\) can be larger than \(M\), so this gives no induction on matrix order.

### The clock application

Use the square in [the ordered product calculation of C2619](Yin_C_A2619_v1.md#the-ordered-product-and-its-actual-positive-trace) before the extra rows and multiply its first row by \(S^{m-1}\).
Use \(r=15,\ h=m-1\ge15\), \(a=1-P_*\),
\[
     L=(e^* Q_* R_\nu)_{\nu=1}^5,\qquad
     R=(P_*e)_{\nu=1}^5,\qquad D=\bigoplus_\nu R_\nu(I-Q_*).
\]
These are exactly (1) whenever the substituted coefficients have integral systems of bounded complexity over the kernel of the \(S\)-height.
They can use both signs of the \(V\)-height.
The original measured comparisons are outside these assumptions.
In particular simultaneous specification of the successive coefficient matrices as unrelated fiber values misses the recurrence (2) for the actual group action.

The measured construction shows exactly where integer dimensions would fail on the selected inputs.
In (2) use the measured coefficients with initial column \(R\Pi\) in place of \(R\), where \(\Pi=\sum_i\Pi_i\) is the union of the clock events in [C2619](Yin_C_A2619_v1.md#reading-the-position-by-two-finite-sums).
Then \(R\Pi=R\Pi_0\).
For \(0\le j<m\), \(X^j R\Pi\) has image supported on \(\Pi_j\) in each register since the instructions preserve each time space and \(S\) advances the time.
The output after applying \(L\) vanishes for \(j<m-1\).
For \(j=m-1\), multiplying the output by \(S^{1-m}\) gives the injective product of [C2619 (4)](Yin_C_A2619_v1.md#the-ordered-product-and-its-actual-positive-trace) on \(\Pi_0\).
Hence each earlier column is already injective on \(\Pi_0\) before the right multiplication by \(S^{-j}\).
The columns \(X^j R\Pi S^{-j}\) have pairwise orthogonal ranges and common rank \(\tau(\Pi_0)\).
Thus the rank at step \(j\le m\) is exactly
\[
                j\tau(\Pi_0)=\frac{2j}{(2m-1)(2m)(2m+1)} .
\]
This calculation on the measured inputs does not identify \(\Pi\) with an integral system.
The alternative (3) applies to a whole replacement with a first nonzero scalar output, without restricting its columns by \(\Pi\).

One direct attempt to remove the matching equations fails unconditionally.
Pad the measured lists by a final identity and use the raw mark \(p=p_0\) as \(P_*\), with \(Q_*=S^{-1}p S\).
On the selected space \(\Pi\) these are exactly the first and last time indicators of [C2619 (1)](Yin_C_A2619_v1.md#reading-the-position-by-two-finite-sums).
Replace the upper row blocks \(e^*Q_*R_\nu\) by \(e^*Q_*\).
They agree there because the evaluated instructions preserve each time space and the last instruction is the identity.
This keeps the measured small inputs on \(\Pi\), without asserting global injectivity after the tests are dropped.

In the virtually abelian clock take the subgroup generated by the lamps and \(V\), which is the kernel of the \(S\)-height there.
Replace \(p\) by any scalar \(P\) obtained from an integral system over this subgroup with affiliated invertible pivot \(K_P\).
Take \(Q=S^{-1}P S\) and allow arbitrary joint instructions over \(J\) as above.
If \(P\ne0\), it has rank one and \(\ell(P)\ge-\ell(K_P)\) by the [clock rank and determinant calculation of C2623](Yin_C_A2623_v1.md#the-value-of-the-stack-and-integrality-of-its-systems).
Thus the very first coefficient \(c_0=5QP\) is injective and the first-output proof gives
\[
           \mathcal P(M)\ge \ell(K_0)+\log 5-2\ell(K_P).                 \tag{5}
\]
This case uses no rank test on the instructions.
If \(P=0\), the column \(R\) vanishes and \(a=1\), giving \(\mathcal P(M)\ge\ell(K_0)\).
In both cases \(M\) is injective.
If \(K_0\) is block triangular with separate copies of the two selector pivots and nonnegative logarithms on all other diagonal blocks, then \(\mathcal P(M)\ge0\).
Even extra output rows on these columns cannot reduce the logarithm since they increase the input Gram in positive order.
One may first use regularization as in [C2623](Yin_C_A2623_v1.md#keeping-a-square-submatrix).
For the resulting injective rectangular matrix \(B\), the square \(\left(\begin{smallmatrix}I&B\\B^*&0\end{smallmatrix}\right)\) has logarithm \(2\mathcal P(B)\) by elimination at the identity.
At bounded complexity the positive part is bounded, so a right invariant input space of trace \(\beta\) with norm ratio at most \(e^{-s}\) must have \(s\beta\) bounded by [C448 (4)](Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).
This excludes the required divergence of that product.

The first missing step for a general construction of this form is a short integral system carrying the loss, or the exhibited rank alternative.
The argument leaves open a genuinely joint replacement in which \(S\)-powers inside the instructions destroy (1).
This supplies no bound for an arbitrary integral replacement of the infinite-support coefficient in [C2622](Yin_C_A2622_v1.md#statement) or of the whole interval system of [C2620](Yin_C_A2620_v1.md#one-operator-on-the-intervals).

## Current assessment

[Selected decision](#decision-reviewed-first-output)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:37 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The first r outputs of a scalar system, the limited rank alternative, the fixed coefficient costs and the clock application after deleting the matching equations. |
| argument | [Argument](#argument) | Elimination in nonnegative degree, invariance of the column module, realization by copies, increments on the selected time spaces and the sign with the raw selector. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The logarithmic ring, constant coefficient bound (2), subgroup inclusion and shear operations. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Interval rank limit in (1) and the equal-rank submatrix comparison. |
| dependency | [C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Images and dimensions of affiliated right modules. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free divergence from a nonintegral matrix rank. |
| dependency | [C2619](Yin_C_A2619_v1.md#decision-reviewed-geometric-clock) | Time selectors and ordered product, including their action on each time space. |
| dependency | [C2623](Yin_C_A2623_v1.md#decision-reviewed-geometric-guard) | Clock rank and determinant sign and the extra row and square comparisons. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The dimension estimate (4) at a spectral threshold. |
| support | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | Comparison with the remaining infinite-support input. |
| support | [C2620](Yin_C_A2620_v1.md#decision-reviewed-common-permutation-action) | Scope of the unresolved realization of the interval system. |

### Decision reviewed-first-output

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:41 |
| status | proved |
| reason | The semilinear column span stabilizes or exhibits a rank obstruction within the stated length. In the clock application (5) uses a nonzero selector. The exclusion of unbounded depth times mass uses the triangular pivot condition or another uniform bound on the same costs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The first r outputs of a scalar system, the limited rank alternative, the fixed coefficient costs and the clock application after deleting the matching equations. |
| argument | [Argument](#argument) | Elimination in nonnegative degree, invariance of the column module, realization by copies, increments on the selected time spaces and the sign with the raw selector. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | The logarithmic ring, constant coefficient bound (2), subgroup inclusion and shear operations. |
| dependency | [C509](Yin_C_A0509_v1.md#decision-reviewed-cyclic-logarithm) | Interval rank limit in (1) and the equal-rank submatrix comparison. |
| dependency | [C453](Yin_C_A0453_v1.md#conventions-on-modules-and-traces) | Images and dimensions of affiliated right modules. |
| dependency | [C1114](Yin_C_A1114_v1.md#decision-reviewed-scalar-tail) | Torsion-free divergence from a nonintegral matrix rank. |
| dependency | [C2619](Yin_C_A2619_v1.md#decision-reviewed-geometric-clock) | Time selectors and ordered product, including their action on each time space. |
| dependency | [C2623](Yin_C_A2623_v1.md#decision-reviewed-geometric-guard) | Clock rank and determinant sign and the extra row and square comparisons. |
| dependency | [C448](Yin_C_A0448_v1.md#decision-reviewed-injective-determinants) | The dimension estimate (4) at a spectral threshold. |
| support | [C2622](Yin_C_A2622_v1.md#decision-reviewed-single-dyadic-coefficient) | Comparison with the remaining infinite-support input. |
| support | [C2620](Yin_C_A2620_v1.md#decision-reviewed-common-permutation-action) | Scope of the unresolved realization of the interval system. |
| review | [R2612](../audits/reviews/Yin_R_A2612_v1.md#finding) | Independent review of the full statement and argument, including scalar rank detection, injection at infinite loss and the precise pivot conditions. |
