---
author: Yin
---

# Equal residual weights in the short integer circuits

The obstruction of [C2798](Yin_C_A2798_v1.md#equations) and [C2799](Yin_C_A2799_v1.md#output-condition-and-cost) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md) uses the different binomial weights of the actual trial columns.
Here all the scalar weights on the original inputs can be chosen equal to one, with the same power saving on the signed circuit.
The change concerns the construction itself, before assigning any coordinates to an overgroup.

## Statement

Use the [signed circuits and parameters of C1108](Yin_C_A1108_v1.md#parameters-and-the-split-weights) on its sufficiently large powers \(P=2^m\) with \(2000\mid m\).
Use group trace summed on matrix diagonals, left convolution, \(\mathcal P\) the logarithmic integral on positive singular values omitting the kernel, and \(b_X(t)\) the trace on \(0<|X|\le t\).
In particular write
\[
  d=20,\quad \delta=10^{-9},\quad s=\lfloor P^{1-\delta}\rfloor,\quad
  r_0=2(d+1)(s-1)+1,\quad R=\lfloor P^{10^{-6}}\rfloor,\quad S=32PR+1.
\]
Use \(Q\) for the product of \(\lfloor P/\log_2 P\rfloor\) chosen primes in \((P,16P)\).
Fix any constant \(C_0>0\).
For arbitrary nonzero integers \(a_0,\ldots,a_{s-1}\) with \(\log_2 |a_i|\le C_0s\), the construction can be made with the following conclusions.

There are a finitely presented torsion-free group \(G\) with an infinite order central element \(\zeta\), polynomially bounded positive integers \(n,k,D_0\), and an injective \(X\in M_k(\mathbb ZG)\) with a signed circuit of \(s_X\) gates satisfying
\[
        k+s_X=O(n P^{1-10^{-9}}),\qquad
       -\infty<\mathcal P_G(X)\le-c nP,\qquad
        b_X(2^{-P/4})\ge n .                                           \tag{1}
\]
There are \(n\) original input positions, in whole copies indexed within each copy by \((u,b,b',l)\) with \(0\le u<R,\ 0\le b<s,\ b'\in\{0,\ldots,s-1\}^d\), and \(l\) a sheet modulo \(S\).
With \(E\) the inclusion of these coordinates, there is \(W\in M_{k,n}(\mathbb Z[1/Q]G)\) such that
\[
         E^* W=I,\qquad
         X W=-\frac{D_0}Q\, E(\zeta-1)
                         \operatorname{diag}(a_b\,\xi_{u,b',l}).       \tag{2}
\]
Here the \(\xi\)'s are group elements of the corresponding copies.
The identity is simultaneous over all columns.
The construction is effective given the parameters and weights, with bounds uniform for fixed \(C_0\).
In particular \(a_b=1\) gives only two output terms with the same scalar multiplier in every column.
Neither a fixed number of output rows nor a way to assign the columns to such rows is asserted.

## Argument

### A longer line with a prescribed initial segment

Put
\[
       M=2r_0-1,\qquad N=M+s .
\]
Thus \(s-1\) sites are added to each line compared to C1108.
With \([X^j]\) denoting coefficient extraction in a formal indeterminate, set
\[
 \begin{split}
   A(X)&=\sum_{b=0}^{s-1}a_b X^b,\qquad
   B(X)=\sum_{j=0}^{s-1} X^j [X^j]\big(A(X)(1-X)^{-M}\big),\\
   C(X)&=(1-X)^M B(X)=\sum_{t=0}^{N-1} c_t X^t .
 \end{split}
\]
We have \(c_b=a_b\) for \(b<s\) by multiplication modulo \(X^s\).
For all \(a_b=1\), one has \([X^j]B=\binom{M+j}{j}\) for \(j<s\).
In general \(|[X^j]B|\le s\,2^{C_0s+M+s}\) by the binomial series, so \(\log_2(2+|c_t|)=O_{C_0}(s)\).
No nonvanishing beyond the prescribed segment is required.

For every polynomial \(F\) of degree at most \(2r_0-2\),
\[
                           \sum_{t=0}^{N-1} c_t F(t)=0                 \tag{3}
\]
over any field after reducing the integer coefficients \(c_t\) there.
For a monomial of degree \(i<M\) this is the evaluation of \((X\,d/dX)^i C(X)\) at one, and at least one factor \(1-X\) remains.
Use (3) in place of the old highest finite difference.

### Line identities and integral division

We specify the substitutions throughout the proof of C1108, retaining its notation locally.
Use the same prime tables and the same weights \(w_p\) in (3) and (4) there.
For the [partitions of C1108](Yin_C_A1108_v1.md#partitions-and-their-incidence-graphs) let \(t\) run over the new \([N]=\{0,\ldots,N-1\}\) throughout.
One still has \(N=O(P^{1-\delta})<P\) eventually.
Hence distinct sites prescribe the direction uniquely at every prime and the point counts used in the short-cycle bound are still \(O(P^{(d+1)j})\), saving \(P^d\) when the diagonal occurs.
The distribution and the three-direction probability estimate are unchanged.
Delete \(O(P^8)\) off-diagonal lines as before, and use the same sheet assignments and relations (6) and (7) there.
The diagonal exponent still selects exactly the grid \([s]^{d+1}\).
The main and extra widths now use
\[
             n_0=R S s^{d+1},\qquad m_0=S N(16P)^d,\qquad
             m_0/n_0=O(P^{d\delta-10^{-6}}),
\]
and there are still \(O(SP^9)\) extra positions since a deleted line has \(N=O(P)\) points per sheet.

Use \(c_{g,t}=[c_t]_{Q_g}\) in [C1108 (8)](Yin_C_A1108_v1.md#triangles-and-interpolation).
The interpolation rows \(A_{g,z}\) are unchanged functions of the point.
At an active prime they have degree at most \(r_0-1\) along the whole new line and are still the coordinate rows at grid points.
The right row is \(c_{g,t} A_{g,z}\).
Equation (3) above gives precisely C1108 (9), so each quotient in (11) there is integral.
Consequently in [C1108 (10)–(13)](Yin_C_A1108_v1.md#the-integral-matrix-to-be-computed) the diagonal \(D\) now has entries \(a_b\xi_{u,b',l}\).
Indeed the extra twist in (7) occurs only on the grid, where \(c_b=a_b\), and the diagonal \(D_g\) uses the reduction of this same weight.
The parenthesis in the definition of \(Z\) is still integral by the congruence for \(w_p\).
For its bit bound the \(D_g\) have entries with scalar size below \(Q_g\), while \(|a_b|/Q<1\) eventually since \(\log Q\ge P\log 2-\log P\) and \(s=o(P)\).
Thus the \(O(P^{0.9}\log P)\)-bit estimate at this step does not require the unreduced weights to fit that bit bound.

For [C1108 (20)](Yin_C_A1108_v1.md#dividing-the-aligned-sum), take the same triangular convolution \(T\) by \((1-X)^{r_0}\) on \(N\) rows.
Its inverse is the truncated convolution by \((1-X)^{-r_0}\), for this value of \(N\) as well.
After alignment the left row sequence is polynomial of degree at most \(r_0-1\) at each table prime.
The right sequence is such a polynomial times \(c_t\) modulo that prime.
These assertions still include intercepts outside the active box since the translated kernels use all required offsets as in C1108 (18).
For \(t\ge r_0\) the left transform vanishes modulo that prime by the finite difference.
For \(a<r_0\) the column of the inverse starting at \(a\) is
\[
                         \binom{r_0+t-a-1}{r_0-1}
                           \qquad(0\le t<N).
\]
Its initial zeros agree with this polynomial formula since \(a<r_0\), and the factorial is a unit.
Thus the paired right transform vanishes at those \(a\) by (3) above.
The two disjoint ranges still exhaust the rows.
The triangular lifts \(T_g,S_g\) and the correction \((S_gT_g-I)/Q_g\) therefore give exactly the integral decomposition (20).

### Costs and the final columns

In the [arithmetic estimates of C1108](Yin_C_A1108_v1.md#circuit-conventions-and-the-scalar-middle-matrix) the longer \(t\)-interval still has side \(O(P)\).
The Toeplitz first and last maps use the same coefficient reductions, including the row restrictions just verified.
The middle convolution in the other \(d\) coordinates may depend arbitrarily on \(g,t\) by [C1107 (2)–(3)](Yin_C_A1107_v1.md#statement).
On the right incorporate the reduced \(c_{g,t}\) into this middle kernel, also at each translated offset, before the final Toeplitz map.
Products of a bounded number of the reduced coefficients, and sums over polynomially many indices, have the same \(O(P^{0.9}\log P)\)-bit bound.
The numbers of tables and scalar lists per \(t\) are unchanged.
Thus the simultaneous costs (15) and (16) apply.
The digit decomposition of the sheet matrix is independent of \(c_t\).
The counts in (17) use \(m_0\) and its ratio to \(n_0\) as above, including the \(O(SP^9)\) extra positions.
Only the small diagonal correction in \(Z\) ever uses the unreduced weights outside the proof of congruences, and its bit bound was checked above.

The shifts for [C1108 (18) and (19)](Yin_C_A1108_v1.md#moving-rows-to-line-coordinates) still have \(O(P)\) displacements and the same Boolean formulas with \(t\) of \(O(\log P)\) bits.
The multipliers for (20) and (21) there are unchanged.
The diagonal circuits use \(O(Rm_0 P^{0.1})\) positions just as before.
For the [off-diagonal assignments of C1108](Yin_C_A1108_v1.md#organizing-all-off-diagonal-terms), each line continues to have exactly one point at each \(t\).
The position index separates \(t\) and the roles in the product.
The same partial matching condition therefore holds, with the same bound
\[
              O(R^2 S P^{d+1} P^{0.109}(1+\log P)^{O(1)})
\]
on the number of such indices.
The enlarged graphs have the required girth by the line deletion above.
Use [C1110](Yin_C_A1110_v1.md#statement) with the same padding rule and the resulting polynomial number \(T\) of copies.
Its auxiliary matching preserves the two tip link conditions.
The original apices still have simple links by the unique prime recovered from the sheet difference, and the added apex has a simple link by nonrepetition of auxiliary pairs.
The [central triangle construction of C787](Yin_C_A0787_v1.md#a-central-element-for-prescribed-triangular-relations) applies with the original exponents.
It gives the required group and \(\zeta\).
Hence both the identities and the estimate (22) of C1108 hold.

Finally apply the [fixed number of batches of C1108](Yin_C_A1108_v1.md#cost-logarithmic-integral-and-consequences), with the same bounds on box sizes and coefficient bits.
With \(J\) additional repetitions for the common multipliers one obtains \(n=JT n_0,\ k=O(n P^{0.1})\) and the asserted circuit bound for \(X\), which is \(D_0\) times the direct sum of the blocks \(K\) of (13) there.
All these sizes, repetitions and the multiplier are polynomially bounded.
The finite choices and the arithmetic operations on the supplied weights are effective.
For each copy use the column matrix \(W=\binom{-B_*^{-1}V}{I}\) and take their direct sum.
Since each \(Q_g\) divides \(Q\), this gives the claimed coefficient ring and (2) by the Schur identity.

The pivot is invertible and the diagonal Schur complement injective, since every \(a_b\ne0\) and \(1-\zeta\) is injective of logarithm zero by the Haar law.
As in C1108, bounded block shears and [determinant multiplication](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) give for each copy
\[
  \mathcal P_G(K)=
     \sum_g m_g \log Q_g-n_0\log Q+
                          \sum_{u,b,b',l}\log|a_b|
       \le (m_0-n_0)\log Q+O(SP^9\log Q+n_0s).
\]
Here \(m_g\) includes the extra positions of its table.
The error is \(o(n_0 P)\), \(m_0=o(n_0)\), and multiplication of the direct sum by \(D_0\) adds just \(k\log D_0=o(nP)\).
This proves the finite negative logarithm bound in (1).
By (2), \(W\) has closed range of dimension \(n\) and lower bound one.
On that range \(X\) has norm at most
\[
                         2 D_0\,2^{C_0s}/Q\le 2^{-P/4}
\]
eventually, by the prime product bound.
The range misses the spectral space strictly above this threshold, giving the last assertion of (1) by injectivity and dimension comparison.

## Current assessment

[Selected decision](#decision-reviewed-prescribed-weights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T19:29 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injective integer circuits with a common power saving, small singular space and freely prescribed nonzero initial weights of the specified heights, including all ones. |
| argument | [Argument](#argument) | Longer lines, exact moments and the checks of every change to the incidence, integral, circuit and logarithmic estimates of C1108. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | The prime tables, lines, Schur matrix, signed computation and batch estimates with the declared changes to N and the weights. |
| dependency | [C1107](Yin_C_A1107_v1.md#decision-reviewed-convolution) | Convolution products and integral division with the modified kernels. |
| dependency | [C1110](Yin_C_A1110_v1.md#decision-reviewed-recovery) | Partial matching recovery and the same circuit exponent. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Central extension of the triangle complex with the stated links. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Determinant multiplication and shears. |
| support | [C2798](Yin_C_A2798_v1.md#decision-reviewed-binomial-weights) | Restriction based on unequal binomial coefficients in the original construction. |
| support | [C2799](Yin_C_A2799_v1.md#decision-reviewed-position-count) | Original position count motivating this change of weights. |

### Decision reviewed-prescribed-weights

| Field | Value |
| --- | --- |
| date | 2026-12-31T19:34 |
| status | proved |
| reason | I accept the proof. Only the reduced row weights enter the large computations. The longer line still gives both triangular divisions, and the unreduced weights are small relative to the full product of primes. This changes the input of the binomial tests, without constructing a fixed-size matrix. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Injective integer circuits with a common power saving, small singular space and freely prescribed nonzero initial weights of the specified heights, including all ones. |
| argument | [Argument](#argument) | Longer lines, exact moments and the checks of every change to the incidence, integral, circuit and logarithmic estimates of C1108. |
| dependency | [C1108](Yin_C_A1108_v1.md#decision-reviewed-divergence) | The prime tables, lines, Schur matrix, signed computation and batch estimates with the declared changes to N and the weights. |
| dependency | [C1107](Yin_C_A1107_v1.md#decision-reviewed-convolution) | Convolution products and integral division with the modified kernels. |
| dependency | [C1110](Yin_C_A1110_v1.md#decision-reviewed-recovery) | Partial matching recovery and the same circuit exponent. |
| dependency | [C787](Yin_C_A0787_v1.md#decision-reviewed-superlinear-loss) | Central extension of the triangle complex with the stated links. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Determinant multiplication and shears. |
| support | [C2798](Yin_C_A2798_v1.md#decision-reviewed-binomial-weights) | Restriction based on unequal binomial coefficients in the original construction. |
| support | [C2799](Yin_C_A2799_v1.md#decision-reviewed-position-count) | Original position count motivating this change of weights. |
| review | [R2788](../audits/reviews/Yin_R_A2788_v1.md#finding) | Independent review of every change to C1108, the exact output equation, group, counts and cost. |
