---
author: Yin
---
# Short integer circuits for many integral quotients of convolution products

This project deduction was developed for Yin by the main researcher with the researchers on the determinant construction and the final scalar multipliers on 21 December 2026 UTC, for [A0006](../tasks/Yin_T_A0006_v2.md#contract).
In [C1103](Yin_C_A1103_v1.md#statement), multiplication by two modular factors is inexpensive compared with the logarithmic loss.
Dividing a product of matrices is a separate issue.
Here one can discard a low part of a binary expansion, compute the high part on progressively coarser sets of shifts and then restore an **integer** error by many short matrix multiplications.
The inputs to the different tables must be shared, and the large dense correction matrices must act by convolution in all but one coordinate.

## Statement

Use the [signed addition circuits of C482](Yin_C_A0482_v1.md#statement), with no group translation needed here.
For a list of integer maps on the same input, a cost per copy means the total number of gates to apply the entire list to each of \(J\) independent input vectors, divided by \(J\).
One can choose \(J\) a power of two polynomially bounded in the large integer \(P\), or use any multiple of this \(J\).
The outputs in each assertion are multiplied by one common positive integer of size \(P^{O(1)}\) with all prime factors bounded independently of \(P\).
The constructions, including this multiplier, are effective.

1. For fixed \(k\ge1\) and fixed rational \(\epsilon>0\), let \(l\) convolution kernels in \(k\) integer variables have coefficients of at most \(H_0\) bits.
   Here \(l,H_0\) are polynomially bounded, \(H_0\ge\log_2(2P)\) and the input box and each kernel box have side lengths \(O(P)\).
   All the convolutions on one input cost
   \[
                   O\big(P^{k+\epsilon}(H_0+l H_0^{0.45})\big)       \tag{1}
   \]
   per copy, including all their output coefficients.
   One can also use cyclic convolution by reducing the output indices, for periods \(O(P)\).

2. Fix \(k\ge0\).
   The input is indexed by \((t,y)\) in an integer box, where \(t\) is a single coordinate and \(y\) has \(k\) coordinates.
   All boxes below have side lengths \(O(P)\).
   Each table \(g\) specifies three integer linear maps
   \[
                 F_g,\quad D_g,\quad T_g .
   \]
   The first and last are scalar convolutions in \(t\) between intervals, leaving \(y\) alone.
   The middle map keeps \(t\) and convolves in \(y\), with an arbitrary kernel for each \(g,t\).
   Thus these are Toeplitz matrices, with zero extension and restriction to the indicated boxes.
   The boxes in the \(y\) variables before and after the middle map are each fixed across \(t\) in a table.
   The final map may use a different output interval in \(t\) from the input interval.
   A convolution in zero variables is scalar multiplication.

   There are \(O(P^{0.1})\) tables.
   In each table take \(O(P^{0.455})\) lists of scalar integers \(\lambda_{g,a,t}\), indexed by \(a\).
   Fix a positive integer \(Q_g\) per table.
   Every kernel coefficient, scalar and denominator has \(O(P^{0.9}\log P)\) bits.
   For each \(g,a\) request any subset of the output indices \(t\) for which **all** the coefficients of the map
   \[
               x\longmapsto
               \frac{\lambda_{g,a,t}}{Q_g}(T_g D_g F_g x)_{t,y}    \tag{2}
   \]
   are integral for every output \(y\).
   Then all requested outputs of all tables on the common input cost
   \[
                          O(P^{k+1} P^{1-10^{-5}})                 \tag{3}
   \]
   per copy.
   This includes \(Q_g=1\) or any of the three maps equal to the identity.
   One may translate intervals and boxes, reindexing inputs and outputs, and may take different requested indices for different lists.

3. Let an \(m\times m\) matrix have entries given by cyclic convolutions on the same product of a fixed number of cyclic groups of volume \(V\), the product of their orders.
   For kernels of at most \(B\ge1\) bits, with \(V,m,B\) polynomially bounded in \(P\), the matrix costs
   \[
                         O(Vm^{1.26}B P^\epsilon)                  \tag{3a}
   \]
   per copy for each fixed rational \(\epsilon>0\).

All three estimates hold for the transpose of the whole map from one copy to the requested outputs, now applied on independent copies of that transpose.

## Argument

### Fixed rational formulas and integer additions

The [rational case of Theorem 6.3 of DLSW26](../audits/literature/DLSW26/Yin_U001.md#dlsw26-u001) gives, for some fixed \(b\ge2\), a rational bilinear formula of length \(h<b^{2.26}\) for the product of two \(b\)-square matrices.
Here \(b\) can be taken to be a power of two.
This uses the exponent defined by **exact** tensor rank over the rationals.
I accept this input in the scope of the linked proof check.
The formula can even be found by enumeration of finite rational lists, checking the identities on pairs of matrix units and interleaving the searches over \(b\).
All three maps of the formula can be made integral by multiplying them by one fixed integer \(d\), so the output is \(d^3\) times the product.

Take a fixed integer matrix of size \(u\times v\) with entries of at most \(B\ge1\) bits, and apply it to \(J\) independent vectors.
Set \(m=\min(u,v)\) and \(M=\max(u,v)\), with \(m\ge1\).
Tile along the longer axis in pieces of length at most \(m\).
Pad each tile to a square of side \(b^j\) with \(j=\lceil\log_b m\rceil\).
Use batches of \(b^j\) independent columns and the same recursion depth for all tiles.
The integer bilinear formula works on blocks since its products take one block from each side in the given order.
Every path has \(j\) levels and each square product acquires the common factor \(d^{3j}\).
At the leaves the fixed multipliers have \(O(B+\log(2P))\) bits for polynomially bounded dimensions, since one level grows their maximum by at most a fixed factor.
Compute each multiplication by such a fixed integer by binary addition.
The other operations on variable data take a bounded number of gates per scalar position at each node.
Summing the recursion, with \(h\ge b^2\) by flattening, gives \(O((b^j)^{2.26}(B+\log(2P))\log(2P))\) gates per square batch.
Adding the overlaps and dividing by the batch size gives a bound per copy of
\[
           O\big(Mm^{0.26}(B+\log(2P))\log(2P)\big).               \tag{4}
\]
The case \(m=1\) is included.
The same construction works for a family of fixed matrices of one padded shape.
All stages below have only a bounded number of such shapes, and can use a common number of copies since the batch sizes are powers of the same \(b\).

We also use the [integer interpolation in C1103](Yin_C_A1103_v1.md#simultaneous-integer-operations).
A convolution on a fixed number of axes of polynomial lengths, padded to fit the ordinary linear product, uses recursive evaluation, scalar products and interpolation.
For each fixed \(\eta>0\), one can take both the number of leaves and the cost of the two outer linear maps to be \(O(P^\eta)\) times the padded volume.
Indeed choose a fixed arity \(b_0\) such that the exponent \(\log_{b_0}(2b_0-1)\) is sufficiently close to one for the given axes and lengths.
The constant evaluation maps raise bit sizes by only \(O(\log(2P))\) over all levels, and using the adjugates of the fixed Vandermonde matrices in interpolation gives a common multiplier of polynomial size.
For vector inputs and matrix kernels use the same evaluation on every component.
At one leaf apply the evaluated matrix to the evaluated vector, adding over the inner index before interpolation.
This follows by linearity from scalar convolution, since the maps on all components agree.
Reversing one index permits a sum over \(j\) of coefficients times the input at \(i+j\).
Boxes of unequal sizes can be padded to common lengths and translated before these operations.
All estimates below allow \(P^\eta\) for arbitrarily small fixed rational \(\eta>0\), including logarithmic factors by decreasing the individual allowances.
The auxiliary multipliers at every stage depend only on the padded dimensions and the fixed formulas.

### A list of ordinary convolutions

At a scalar evaluation position of (1) the \(l\) fixed multipliers have \(O(H_0)\) bits.
Use batches of at most \(\lceil H_0^{0.55}\rceil\) of them.
Write a signed binary expansion with bit index \(iL+j\), \(0\le j<L=\lceil H_0^{0.225}\rceil\), \(0\le i<O(H_0^{0.775})\), using one common bound on \(i\).
For a variable input \(x\) form \(2^{iL}x\) by \(O(H_0)\) doublings.
Use (4) with the signed bit matrix indexed by (multiplier, \(j\)) and \(i\).
Both dimensions are \(O(H_0^{0.775})\), and \(0.775\cdot1.26<1\).
Recombination by successive doublings and additions takes \(O(H_0^{0.775})\) gates per batch.
This proves (1) after the outer evaluations and interpolations, since the batch count is \(O(1+l H_0^{-0.55})\).
Reduction by periods uses only addition.

### Shift indices for the product

For (2) put \(H=\lceil C P^{0.9}\log_2(2P)\rceil\) with \(C\ge1\) large enough for each individual bit bound.
Use the digit widths
\[
         L=2^{\lfloor0.0475\log_2 H\rfloor},\qquad
         L_1=L,\quad L_2=L^2,\quad L_3=L^4.
\]
Use widths \(L_1,L_1,L_2\) for \(F_g,D_g,T_g\) respectively.
For an integer matrix \(A\) and its assigned width \(u\), write \(A=\sum_{j\ge0}2^{ju}A[j]\), expanding each kernel coefficient in base \(2^u\) with the sign of that coefficient on every digit.
Use zero digits beyond \(\lceil H/u\rceil-1\).
For \(\lambda_{g,a,t}/Q_g\) use the signed digits \(c_{g,a,t}[j]\) of width \(L_3\) with shifts \(jL_3\), truncating toward zero with error at most \(2^{-6H}\).
It suffices to take \(-\lceil6H/L_3\rceil\le j\le\lceil H/L_3\rceil\).

First work with unscaled values, ignoring the common positive multipliers of the circuits.
Take
\[
 \begin{split}
     X_0[i]&=2^{iL_1}x\quad(i\ge0),\qquad X_0[i]=0\quad(i<0),\\
     X_{1,g}[i]&=\sum_j F_g[j] X_0[i+j],\\
     X_{2,g}[i]&=\sum_j D_g[j] X_{1,g}[L i+j],\\
     X_{3,g}[i]&=\sum_j T_g[j] X_{2,g}[L^2 i+j],\\
     Y_{g,a,t,y}&=\sum_j c_{g,a,t}[j]\,(X_{3,g}[j])_{t,y}.
 \end{split}                                                       \tag{5}
\]
Only finite arrays are needed.
Take \(|i|L_3\le8H\) at level three and, going back one level at a time, allow \(10H,12H,14H\) in the corresponding units \(L_2,L_1,L_1\).
Each backward step adds at most \(H\) to the absolute shift.
A term of the digit expansion enters \(Y\) exactly when its total shift
\[
             j_4 L_3+j_3 L_2+j_2 L_1+j_1 L_1
\]
is nonnegative.
Only \(X_0\) discards negative shifts.
In particular \(Y\) is integral, even though the last digit list can begin at a negative index.

### Cost of the retained terms

Pad to \(r=\lceil C'P^{0.1}\rceil\) tables and \(A=\lceil C'P^{0.455}\rceil\) lists per table for a sufficiently large constant \(C'\).
For the next estimates divide the total cost per copy by \(P^{k+1}\) and allow a factor \(O(P^\eta)\) as above.
The length on a shift axis of width \(u\) is \(O(H/u)\).

* For \(X_1\) use the \(L\) inputs \(2^e X_0[i]\), \(0\le e<L\), which are available by \(O(H)\) doublings in total in this normalization.
  Split each \(F_g[j]\) into its \(L\) signed bit matrices.
  Evaluate the simultaneous convolution in \(t\) and the shift index, independently at each \(y\).
  The fixed matrix at a leaf has \(r\) rows indexed by the table and \(L\) columns indexed by the bit.
  Its entries have \(O(\log(2P))\) bits.
  Since \(r\ge L\), (4) gives the bound
  \[
                          H+r(H/L)L^{0.26}.
  \]
  The evaluations and interpolations also fit this bound.

* For \(X_2\) take \(u=L\) and for \(X_3\) take \(u=L^2\).
  In either step the input width is \(u\), the output width is \(u^2\) and the kernel \(K\) has digit width \(u\).
  Write the digit index as \(j=ul+e\) with \(0\le e<u\).
  At requested shift index \(i\) the input index is \(u(i+l)+e\).
  Regard these inputs as \(u\) separate sequences in \(i+l\), one per \(e\).
  For each \(0\le f<u\), use the \(f\)-th signed bit of \(K[ul+e]\) on the \(e\)-th sequence, summing over \(e\) and convolving in the shift index and the spatial axes of \(K\).
  Here the other spatial coordinates are held fixed.
  There are \(u\) output sequences, recombined with weights \(2^f\) by successive doublings and additions.
  The matrices at the leaves have shape \(u\times u\), with \(O(\log(2P))\) bits per entry.
  By (4) the bound for the step is
  \[
                     r (H/u^2) u^{1.26}=rH u^{-0.74}.
  \]
  This includes the outer operations and recombination.

* Finally, for \(Y\) the digit matrix of the last list is indexed by \((a,f)\) with \(f\) a bit within a digit, and \(j\) the signed shift index.
  The padded lengths are \(A L_3\) and \(O(H/L_3)\), respectively, with \(A L_3=o(H/L_3)\).
  The matrix can depend on \(g,t\).
  After multiplication by (4), recombine over \(f\) at cost \(O(A L_3)\) per table in the present normalization.
  The total bound for this step is
  \[
                         r(H/L_3)(A L_3)^{0.26}.
  \]

### Restoring the error

Compute the coefficients of the desired and retained maps in advance.
For one entry, the error from truncating the scalar expansion is at most \(P^{O(1)}2^{3H-6H}\) since only polynomially many products of three kernel coefficients contribute.
The remaining omitted terms have negative total shift and four signed digits.
Their total absolute contribution is bounded by
\[
                       P^{O(1)}2^{2L_1+L_2+L_3}.
\]
Thus on requested rows the difference of (2) and \(Y\) is an **integer** matrix with entries of \(O(L_3+\log(2P))\) bits.
For a fixed pair of input and output \(t\) indices every such matrix block depends on \(y\) only through the difference of output and input coordinates.
Indeed, only the middle map changes these coordinates, in both (2) and (5).
Restrict the kernel to differences attained in the specified boxes, and set it to zero elsewhere.
The same reasoning applies to a whole unrequested \(t\) row set to zero.
This use of the integral rows avoids a separate rounding operation on the variable inputs.

For each table apply interpolation in the \(k\) coordinates of \(y\) to this error.
There are \(O(P^{k+\eta})\) leaves, or just one when \(k=0\).
Each uses a padded \(O(AP)\)-by-\(O(P)\) matrix with \(O(L_3+\log(2P))\)-bit coefficients.
By (4) its contribution in the normalization of the preceding section is bounded, up to \(O(P^\eta)\), by
\[
                          r A P^{0.26} L_3 .
\]
The two branches now have polynomially bounded positive integer multipliers.
Multiply each branch by the multiplier of the other by binary addition, and add, to get one multiplier on the exact output.

With \(H=P^{0.9+o(1)}\), the exponents in \(P\) of the normalized bounds before the \(P^\eta\) allowance are at most
\[
  0.9,\qquad
  1-0.74\cdot0.0475\cdot0.9,\qquad
  0.1+0.9\cdot0.81+0.26(0.455+0.9\cdot0.19),\qquad
  0.1+0.455+0.26+0.9\cdot0.19 .
\]
The last two are \(0.99176\) and \(0.986\).
A combined allowance of \(P^{0.001}\) and the \(P^{o(1)}\) logarithmic factors still give (3).

### Cyclic matrices and transposes

For (3a), unfold the periods to boxes.
Each ordinary product axis needs at most twice its period and the number of axes is fixed.
Use the same evaluation for all entries, apply (4) at each leaf with \(m\) input and \(m\) output components, and add the overlaps modulo each period.
The evaluated bit size is \(O(B+\log(2P))\), so the bound follows.
Every integer scalar used for clearing denominators in these arguments comes from a bounded number of fixed formulas each applied through \(O(\log P)\) levels.
Their product has the stated size and prime support.
For transposes use the [reverse addition rule in C1103](Yin_C_A1103_v1.md#simultaneous-integer-operations) on all \(J\) copies together.
The added input and output counts fit the respective estimates.

## Current assessment

[Selected decision](#decision-reviewed-convolution)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T15:46 |
| status | open |
| reason | The three integer circuit bounds, including the recovery of the discarded shifts, await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three estimates, common positive integer factors, effective constructions, batch sizes and transposes. |
| argument | [Argument](#argument) | Exact rational formulas, integer multiplication, interpolation, shifts, integral correction, costs and output scaling. |
| dependency | [DLSW26](../audits/literature/DLSW26/Yin_U001.md#dlsw26-u001) | Existence of a fixed rational bilinear matrix product formula of exponent strictly below 2.26. |
| dependency | [C1103](Yin_C_A1103_v1.md#decision-reviewed-short-factors) | Recursive convolution with a common bounded-prime multiplier and transposition of addition circuits. |
| support | [C482](Yin_C_A0482_v1.md#statement) | Meaning of a signed addition circuit and its use for determinant estimates. |

### Decision reviewed-convolution

| Field | Value |
| --- | --- |
| date | 2026-12-21T16:04 |
| status | proved |
| reason | The rational rank bound gives fixed integer formulas with controlled scaling. The shifts and the integral correction have the claimed costs with common inputs, as checked independently. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All three estimates, common positive integer factors, effective constructions, batch sizes and transposes. |
| argument | [Argument](#argument) | Exact rational formulas, integer multiplication, interpolation, shifts, integral correction, costs and output scaling. |
| dependency | [DLSW26](../audits/literature/DLSW26/Yin_U001.md#dlsw26-u001) | Existence of a fixed rational bilinear matrix product formula of exponent strictly below 2.26. |
| dependency | [C1103](Yin_C_A1103_v1.md#decision-reviewed-short-factors) | Recursive convolution with a common bounded-prime multiplier and transposition of addition circuits. |
| support | [C482](Yin_C_A0482_v1.md#statement) | Meaning of a signed addition circuit and its use for determinant estimates. |
| review | [R1064](../audits/reviews/Yin_R_A1064_v1.md#finding) | All three costs, the exact rational rank input, the integral error recovery, transposition, scale and repetitions. |
