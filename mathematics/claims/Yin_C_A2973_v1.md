---
author: Yin
---

# All binary tensor choices cost exactly the worst single weight

On 1 January 2027 UTC along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions) for Yin on [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract), I tested simultaneous weights at finite table order.
Conditioning on the other tensor positions reduces the entire comparison to one position.
Two extra maps close an otherwise arbitrary product to the identity without an uncontrolled loss at any spectral precision.

## Statement

### Conditional weights

For any positive invertible pair \(A=(A_0,A_1)\) in a finite tracial algebra with probability trace, use the [normalized gain \(b_N(A_0,A_1;p)\) of C2972](Yin_C_A2972_v1.md#all-binary-tensor-mixtures).
Write
\[
             F_A(\theta)=v((1-\theta)A_0+\theta A_1)-v(A_0)
\]
where \(v\) is half the trace logarithm.
For another such pair \(B\), in possibly a different tracial algebra, and **each** \(N\ge1\),
\[
 \sup_p |b_N(A_0,A_1;p)-b_N(B_0,B_1;p)|
                 =\sup_{0\le\theta\le1}|F_A(\theta)-F_B(\theta)|.    \tag{1}
\]
The left side uses any probability distribution on binary paths of length \(N\).

### Finite order greater than one

Use the [finite table and regular join hypothesis of C2966](Yin_C_A2966_v1.md#the-two-differences).
Let \(K'=(K_n,s^{-1}K_ns)\), \(0<\kappa I\le K_n\le R I\), \(R=1+\|Y\|^2\), and \(G_n=F_{K'}\) as a function of the weight.
If \(2\le q<\infty\), for each \(n\), each \(\eta>0\) and each \(N_0\ge2\) one can choose a dyadic table assignment and two words as in [C2972 (1)](Yin_C_A2972_v1.md#relative-singular-lists) with exact transport, identity columns and
\[
 \begin{split}
     \epsilon&<\eta,\qquad
     \max_{2\le N\le N_0}\mathcal I_N<\eta,\qquad
     \|\ell_{A_0^{1/2}}-\ell_{K_n^{1/2}}\|_1<\eta,\\
     \sup_{0\le\theta\le1}|F_A(\theta)-G_n(\theta)|
                 &\le \frac{\log R+(5/2)\log 2}{q}+\eta .            \tag{2}
 \end{split}
\]
Thus (1) gives the same real bound simultaneously at every tensor order and distribution.
For the subtracted gain \(g_N(\theta)\) in C2972, one adds at most \(\log(R/\kappa)/(4\sqrt N)\) on the right, and can let this term and \(\eta\) tend to zero along \(n,N\to\infty\) with \(N_0\ge N\).
This gives a bound in terms of just the norm and the order, even for infinite regular loss.
For \(q=\infty\), [C2972](Yin_C_A2972_v1.md#statement) already makes the first term on the right zero.

## Argument

### Replacing a single position

Use the [congruence formula of C2972 (4)](Yin_C_A2972_v1.md#tensor-mixtures-with-arbitrary-correlations), taking half the log spectral variable of \(A_0^{-1/2}A_1A_0^{-1/2}\).
The same proof uses just the two positive invertibles and their trace, with no conjugacy assumption.
Replace the laws at the \(N\) positions one by one.
At a single position, after fixing all other variables, the scalar logarithm is
\[
                        \log(\alpha+\beta e^{2z})
\]
with \(\alpha,\beta\ge0\), \(\alpha+\beta>0\).
The difference in expectations divided by two is exactly the difference of the two single gains at \(\theta=\beta/(\alpha+\beta)\), since the common \(\log(\alpha+\beta)\) cancels.
Summing and dividing by \(N\) gives the upper bound in (1).
The product probabilities at each fixed weight give the converse, by factoring the tensor sum.

### A reference value at every weight

For a positive \(D\le R I\), boundedly invertible, put
\[
  f(D,Z;\theta)=v((1-\theta)D+\theta Z^*DZ)-v(D)
\]
for a unitary \(Z\).
Define
\[
   u(D;\theta)=v((1-t)D+t R I)-v(D),\qquad t=\min(\theta,1-\theta).
\]
Then
\[
   0\le u(D;\theta)-f(D,Z;\theta)
      \le \tfrac12\log R-v((D+Z^*DZ)/2).                            \tag{3}
\]
For \(0<\theta\le1/2\) take \(x=(1-\theta)/\theta\).
The difference is \(v(xD+R I)-v(xD+Z^*DZ)\), nonnegative and nonincreasing in \(x\) by trace differentiation and inverse ordering.
In detail its derivative is half the trace of the difference of those inverses multiplied by \(D\), nonpositive by cyclicity and the reversal of order under inversion.
The latter follows by conjugating the smaller positive operator to the identity.
Use \(x=1\) for the upper estimate.
For \(1/2\le\theta<1\) conjugate by \(Z\) and use \(Z^*\) with the complementary weight.
The endpoints are immediate.
For the regular pair the right side is at most \(\tfrac12\log(2R)\), by \(v(K_n+s^{-1}K_n s)\ge0\).

### Closing a cyclic list of unitaries

Take a large even multiple \(d\) of \(m\), let \(a\) be the decreasing spectral rearrangement of \(K_n\), and use the positive diagonal \(D\) with entries the geometric averages of \(a\) over the \(d\) equal cells.
By [the finite realization in C2972](Yin_C_A2972_v1.md#the-two-required-lists) take a complex unitary \(L_*\) of size \(d\) for which \(f(D,L_*;\theta)\) differs from \(G_n(\theta)\) by \(o(1)\), uniformly on \([0,1]\) as \(d\to\infty\) at fixed \(n\).
Indeed the relative log singular list is the cell average of the regular list and the single log sum divided by two is one-Lipschitz in the log singular variable.
Also \(u(D;\theta)-u(K_n;\theta)=o(1)\) uniformly by the same scalar estimate using the log list of the square roots.
Write \(v_d\) for the ordinary normalized volume here.

On \(q\) cyclically ordered copies use a block shift with successive unitary blocks
\[
             L_*,\ldots,L_*,\ X,\ Y_*,\qquad
             P=L_*^{q-2},\qquad Y_*=P^{-1}X^* ,
\]
using \(q-2\) initial blocks.
The cyclic shift raised to \(q\) is the identity since \(Y_*XP=I\) and cyclic permutations of the product are conjugate to it.
Conjugating \(D^{\oplus q}\) by this shift gives the componentwise conjugations by the successive blocks.
The single gain is the average of their single gains.

Let \(E,F\) denote the first and last halves of the coordinate space and write \(P_E\) for orthogonal projection onto \(E\).
Choose \(X\) so that both \(P_E X|_F\) and \(P_E XP|_F\) have every singular value at least \(1/\sqrt2\).
Indeed, in \(F,PF\) take orthonormal bases \(f_i,g_i\) with \(\langle f_i,g_j\rangle=\alpha_i\mathbf1_{i=j}\), \(0\le\alpha_i\le1\), by singular value decomposition.
The normalized sums \((f_i+g_i)/\sqrt{2+2\alpha_i}\) are orthonormal.
Projection onto their span has the required lower bound on both spaces since the respective diagonal overlaps are \(\sqrt{(1+\alpha_i)/2}\).
Take a unitary \(X\) mapping that span to \(E\).

For \(Z=X\) or \(Z=XP\), keep the first half of the rows of each of \(D^{1/2},D^{1/2}Z\) in the stack.
The selected square has absolute determinant at least
\[
                        \left(\prod_{i\le d/2} D_{ii}\right)2^{-d/4}
\]
by block triangularity.
Its Gram matrix is dominated by \(D+Z^*DZ\).
Hence
\[
      v_d((D+Z^*DZ)/2)
          \ge\int_0^{1/2}\log a(t)\,dt-\tfrac34\log2 .              \tag{4}
\]
The left side is unchanged for \(Z^*\), so the second estimate also holds for \(Y_*\).
On the other hand [C2967's opposite-order bound](Yin_C_A2967_v1.md#an-upper-bound-from-opposite-spectral-orders) gives
\[
   v((K_n+s^{-1}K_ns)/2)
    \le\tfrac12\int_0^1\log((a(t)+a(1-t))/2)\,dt
    \le\int_0^{1/2}\log a(t)\,dt .
\]
Thus (4) is at least \(-\tfrac12\log2-\tfrac34\log2\).
By (3) the last two blocks and the regular input all have gains between their respective reference functions and those functions minus \(\tfrac12\log R+\tfrac54\log2\).
Each of the last two errors is therefore at most this much plus \(o(1)\), uniformly at every weight.
Averaging all the errors gives the right side of (2) up to \(o(1)\).

### From the cyclic shift to table assignments

Denote this shift by \(Z_*\).
Take real approximate assignments with distinguished matrices \(P_b\) of growing sizes \(b\) tending in eigenvalue law to uniform measure on the \(q\)-th roots, by [C2967](Yin_C_A2967_v1.md#attainable-spectral-phases-of-the-distinguished-label).
Since \(Z_*^q=I\), the eigenvalues of \(Z_*\otimes P_b\) have that same limit at fixed \(d\).
Apply the [matching and stability argument of C2972](Yin_C_A2972_v1.md#stability-and-the-prescribed-table) to \(I_{qd}\otimes P_b\) and this target.
Here one can use disjoint arbitrarily small arcs about the roots, leaving only a vanishing fraction unmatched.
The desired positive matrix is \(D^{\oplus q}\otimes I_b\).
As there, one first takes \(d\) large so that \(D\) can be replaced to the required tolerance by the compression with identity columns.
Then one makes the table error and the spectral matching error small at this dimension, realifies the data and uses the same dyadic transfer.
The normalized square perturbations make arbitrarily small changes to both log singular lists, since \(\kappa>0\) is fixed.
Thus the weighted gains change uniformly by arbitrarily little by the one-position log sum formula.
This proves (2).
For the constant paths use the bound in [C2972 (3)](Yin_C_A2972_v1.md#all-binary-tensor-mixtures), whose proof uses only exact transport, the common spectral interval and the zero mean of the ordinary relative log list.

## Current assessment

[Selected decision](#decision-reviewed-all-weights)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:30 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The tensor supremum for all probabilities at each fixed order, a norm bound divided by the finite table order and the comparison after subtracting the constant paths. |
| argument | [Argument](#argument) | Conditional replacement, a common reference at all weights, a cyclic shift with two closing blocks, the selected determinant and simultaneous table realization. |
| dependency | [C2972](Yin_C_A2972_v1.md#statement) | Congruence, finite realization of the three spectral lists, stability, simultaneous table matching and the bound for constant paths. |
| dependency | [C2967](Yin_C_A2967_v1.md#decision-reviewed-spectral-pairing) | Opposite order estimate and the finite cyclic spectral limit. |
| dependency | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Finite table, exact transport and regular join assumptions. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace logarithm differentiation. |

### Decision reviewed-all-weights

| Field | Value |
| --- | --- |
| date | 2027-01-01T22:34 |
| status | proved |
| reason | Conditioning on the other positions leaves one scalar weight, with product probabilities giving equality at each order. Two closing blocks preserve the volume estimate independently of the spectral lower bound and complete the shift to an operator of the required finite order. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The tensor supremum for all probabilities at each fixed order, a norm bound divided by the finite table order and the comparison after subtracting the constant paths. |
| argument | [Argument](#argument) | Conditional replacement, a common reference at all weights, a cyclic shift with two closing blocks, the selected determinant and simultaneous table realization. |
| dependency | [C2972](Yin_C_A2972_v1.md#decision-reviewed-horn-mixtures) | Congruence, finite realization of the three spectral lists, stability, simultaneous table matching and the bound for constant paths. |
| dependency | [C2967](Yin_C_A2967_v1.md#decision-reviewed-spectral-pairing) | Opposite order estimate and the finite cyclic spectral limit. |
| dependency | [C2966](Yin_C_A2966_v1.md#decision-reviewed-two-subtractions) | Finite table, exact transport and regular join assumptions. |
| dependency | [C1192](Yin_C_A1192_v1.md#decision-reviewed-unit-intervals) | Trace logarithm differentiation. |
| review | [R2964](../audits/reviews/Yin_R_A2964_v1.md#finding) | Independent review of both comparisons, including the cyclic shift, the two selected row sets, the constant for all weights, realification and index bounds. |
