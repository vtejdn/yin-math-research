---
author: Yin
---

# One large eigenspace for an exponential grid of rational scalars

I pursued the short modular decompositions in [S49](../strategies/Yin_S_A0049.md#route) for Yin on 30 December 2026 UTC.
Using all the labels in [C782](Yin_C_A0782_v1.md#a-central-extension-for-one-direction) at each prime reduces the seventh power in [C608](Yin_C_A0608_v1.md#statement) to a fourth power.
The same small collection of rows and columns suffices to realize all the numerators at once.

## Statement

Use the fixed finitely presented torsion-free group \(U\) of [C413](Yin_C_A0413_v1.md#two-elements-of-a-finitely-presented-group) with the universality property there.
Use left convolution, regular trace summed on matrix diagonals, the logarithmic determinant \(\mathcal P\) omitting zero, and the sum \(\|\cdot\|_{\ell^1}\) of absolute group coefficients across all entries as in [A0006](../tasks/Yin_T_A0006_v2.md#contract).
All unmarked logarithms are natural.
In \(\ll,\gg,\asymp\) allow constants to depend on \(0<\epsilon<1/2\), which is fixed.

There is a power of two \(d\), fixed with \(\epsilon\), with the following property.
For every sufficiently large dyadic integer \(N\), choose **any** \(\lfloor\kappa N/\log N\rfloor\) primes in \((N/16,N]\), where \(\kappa>0\) is a sufficiently small fixed constant depending on \(\epsilon\).
Write \(Q\) for their product, so \(\log Q\asymp N\).
There are a size \(k\asymp N^4\), a projection \(E\in M_k(\mathcal N(U))\) of trace at least \((1-\epsilon)k\), and matrices \(B_a\in M_k(\mathbb ZU)\), \(1\le a\le Q\), satisfying
\[
 \begin{split}
   B_a E=E B_a&=-d^4(a/Q) E,\qquad
                  B_a^{-1}\in M_k(\ell^1(U)),\\
   \dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}\{B_a:1\le a\le Q\}
       &\ll N,\\
   \max_{1\le a\le Q}\|B_a\|_{\ell^1}
       &\ll N^{23/2}\sqrt{\log N},\qquad
   \|B_1\|_{\ell^1}\ll N^{23/2}/\sqrt{\log N}.
 \end{split}                                                         \tag{1}
\]
Uniformly in \(a\),
\[
 (1-\epsilon/2)\log(Q/a)-O(\log N)
       \le -\mathcal P_U(B_a)/k\le\log(Q/a).
                                                                    \tag{2}
\]
In particular the normalized loss at \(a=1\) is at least \((1-\epsilon)\log Q\), of order \(k^{1/4}\).

For all sufficiently large real \(x\) the supremum of \(-\mathcal P_U(B)/k\) over all sizes and integral matrices of coefficient norm at most \(x\), even requiring an absolutely summable inverse, is
\[
                            \gg (x\sqrt{\log x})^{2/23}.               \tag{3}
\]
If [complex strong Atiyah for torsion-free groups](../tasks/Yin_T_A0001_v1.md#contract) fails, then on one two-generator torsion-free group \(J\), in one fixed size \(h\), we have for all sufficiently large \(x\)
\[
 \sup_{Y\in M_h(\mathbb ZJ),\ \|Y\|_{\ell^1}\le x} -\mathcal P_J(Y)
       \gg \frac{(x\sqrt{\log x})^{2/23}}
         {(1+\log x)^3(1+\log(1+\log x))^2}.                          \tag{4}
\]
Here the constants may depend also on the witness to failure.
This would contradict even a lower bound \(-C_{J,h}(2+\|Y\|_{\ell^1})^\alpha\) in each fixed size on each such group for any one fixed \(\alpha<2/23\).
The construction over \(U\) allows the size to grow, leaving the torsion-free questions of A0006 open.

## Argument

### All the row labels at a prime

The [prime count of C608](Yin_C_A0608_v1.md#argument) permits every fixed \(0<\kappa<1/3\).
For a chosen prime \(p\) take the group in [C782 (3)](Yin_C_A0782_v1.md#a-central-extension-for-one-direction).
It is finitely presented and torsion-free with a central element \(\zeta_p\) of infinite order.
The entire field occurs in that presentation, before restricting the arrays to a set of fixed cardinality.
Here use all \(u,v\in\mathbb F_p\) in the arrays as well.

Let \(s=\lfloor p/6\rfloor\), let \(\mathcal D=C^3\) for an \(s\)-element subset \(C\subset\mathbb F_p\), and put \(n_p=p s^3\).
Use the Lagrange functions \(f_b\) on the grid as in [C782 (4)](Yin_C_A0782_v1.md#integral-corrections-on-the-lines).
Over the group ring in characteristic \(p\) form the \(n_p\)-by-\(p^3\) and \(p^3\)-by-\(n_p\) arrays
\[
  U^0_{(u,b),z}=-f_b(z)\lambda_{z,u}^{-1},\qquad
  V^0_{z,(v,b')}= f_{b'}(z)\rho_{z,v}\xi_{i(b',0),v}^{-1}
                 \qquad(z\in\mathbb F_p^3).
\]
Here \(i(z,t)\) is the line through \(z\) in direction \((1,t,t^2)\).
In each product entry the middle label is \(\xi_{i(z,v-u),u}\) except for the extra multiplier \(\zeta_p\) when \(u=v\) and \(z\in\mathcal D\).
The ordinary sum on each line vanishes, since \(f_b f_{b'}\) there has degree at most \(6(s-1)<p-1\).
The exceptional correction uses \(f_b(z)f_{b'}(z)=\mathbf1_{\{z=b=b'\}}\) on the grid and the final inverse cancels the line label.
Hence
\[
                         U^0 V^0=(1-\zeta_p)I_{n_p}.                  \tag{5}
\]
Each leg has at most one label per entry, and the list of nonzero products for a fixed entry uses at most \(p^2+1\) distinct labels before summing.
There are \(p^2\) ordinary lines of this direction and at most one additional surviving position on the grid before collection.

### One target and two digit arrays

Take \(d=2^l\) with \(1/d\le\epsilon/16\) and use the [Promislow tensor of C480 (2)](Yin_C_A0480_v1.md#an-integral-matrix-with-zero-augmentation) over \(K^l\).
It gives \(S\ge0\) of rank one in size \(d\) and
\[
             y=d^4 I_d-S=\sum_{\alpha=1}^J
                   c_\alpha E_{i_\alpha j_\alpha}(1-g_\alpha)
\]
with fixed integer coefficients and all \(g_\alpha\) of infinite order.
In the product of \(K^l\) and the groups for (5), adjoin a stable letter for each \((p,\alpha)\) conjugating \(\zeta_p\) to \(g_\alpha\).
As in [C480](Yin_C_A0480_v1.md#the-same-target-at-many-primes), HNN extensions over these infinite cyclic subgroups preserve the embeddings and torsion-freeness.
The resulting finitely presented group embeds in \(U\).
Right cosets preserve the regular trace and spectral measures on the subgroups, and inclusion preserves the coefficient norm and absolutely summable inverses.

Take \(t=\max_p n_p\asymp N^4\) and write \(D=dt\).
Repeat (5) diagonally \(\lceil t/n_p\rceil\) times and retain the first \(t\) output rows and input columns.
For each summand of \(y\) put the left array in row block \(i_\alpha\), multiplied on the left by the stable letter and by \(c_\alpha(Q/p)^{-1}\) modulo \(p\).
Put the right array in column block \(j_\alpha\), multiplied on the right by the inverse letter.
Concatenating the middle coordinates gives factors \(U_p,V_p\) over \(\mathbb F_p U\) with
\[
       (Q/p) U_p V_p=y\otimes I_t\bmod p,\qquad
                  U_p:D\times w_p,\quad V_p:w_p\times D,\quad
                       w_p\ll N^3.                                  \tag{6}
\]
The number of copies is bounded independently of \(\kappa\).
Each entry of either factor still has at most one label.
For each output entry the products still use \(O(N^2)\) labels, since the two outside multipliers are fixed for each summand and copy.

Let \(l_p=\lceil\log_2 p\rceil\) and \(b_p=(l_p+1)w_p\).
For \(U_p\) take the usual binary digits \(U_{p,i}\) of each coefficient represented in \([0,p-1]\), adding a zero digit at \(i=l_p\).
For \(V_p\) take signed digits \(V_{p,j}\) in \(\{0,\pm1\}\), independently across entries, by the following rule.
For a coefficient with representative \(f\in[0,p-1]\) start with \(m_0=f-p\) with probability \(f/p\) and \(m_0=f\) otherwise.
For \(0\le j<l_p\) put \(\delta_j=0\) for even \(m_j\), and take a fresh fair sign \(\delta_j\) for odd \(m_j\).
Set \(m_{j+1}=(m_j-\delta_j)/2\) and finally \(\delta_{l_p}=m_{l_p}\).
The absolute value at each step is at most the preceding absolute value divided by two and rounded up, so the last digit has absolute value at most one.
The weighted sum of the digits with weights \(2^j\) is \(m_0\).
The first \(l_p\) digits have zero conditional means given the past, and \(m_j\) has mean zero at every step by induction.
Consequently all digits have mean zero and
\[
            \mathbb E\left|\sum_j x_j\delta_j\right|^2
                         \le 2\sum_j|x_j|^2                           \tag{7}
\]
for deterministic scalars \(x_j\).
Indeed the first \(l_p\) digits are pairwise orthogonal in the second moment and the last is bounded.
Zero entries stay zero and no new group labels enter.

Let \(L_p\) be the horizontal concatenation of the \(U_{p,i}\) and \(R_p\) the vertical concatenation of the \(V_{p,j}\).
For \(2\le a\le Q\) take
\[
  D_{p,a}=\big([a\,2^{i+j}]_p I_{w_p}\big)_{0\le i,j\le l_p},
       \qquad T_{p,a}=D_{p,a} R_p ,
\]
where \([\,\cdot\,]_p\) denotes the centered residue.
For the distinguished numerator \(a=1\) take a separate \(b_p\)-by-\(D\) matrix \(T_{p,1}\).
In its block \(i\) lift the coefficients of \(2^i V_p\) independently by the mean-zero rule for \(m_0\) above, using no further digit expansion.
For every \(a\) this gives
\[
               (Q/p)L_p T_{p,a}\equiv a\, y\otimes I_t\pmod p.         \tag{8}
\]
All \(T_{p,a}\) vanish on \(\ker R_p\cap\ker T_{p,1}\).
In particular realizing the distinguished numerator separately costs at most \(b_p\) additional kernel conditions.

### Simultaneous control of the coefficients

For \(0\le r\le2l_p\) put \(H_{p,r}=\sum_{i+j=r}U_{p,i}V_{p,j}\).
Fix an output entry and let \(Z_{r,g}\) be its coefficient at \(g\) in \(H_{p,r}\).
For a fixed \(r\), each middle index \(z\) of (6) contributes to at most one label, and its contribution there is a linear combination of the signed digits of one right coefficient.
There is at most one left digit for each \(j\) in this combination.
By (7) the second moment is \(O(l_p)\).
These contributions at distinct \(z\) are independent and centered.
It follows that
\[
  \sum_g\mathbb E|Z_{r,g}|^2\ll w_p l_p,\qquad
  \mathbb E\sum_{r,g}|Z_{r,g}|
       \ll l_p(N^2 w_p l_p)^{1/2}\ll N^{5/2}(\log N)^{3/2}.
\]
The second inequality uses Cauchy–Schwarz and the label count in (6).
Since \(|[a 2^r]_p|/p\le1\) for every \(a\), summing over the \(D^2\) output entries gives a choice of \(R_p\) with
\[
   \max_{2\le a\le Q} p^{-1}\|L_p T_{p,a}\|_{\ell^1}
       \le \sum_r\|H_{p,r}\|_{\ell^1}
       \ll D^2 N^{5/2}(\log N)^{3/2}.                                 \tag{9}
\]
This choice uses only the expectation of the right side.

For \(p^{-1} L_p T_{p,1}\), each product in one output entry uses a centered right coefficient divided by \(p\), of absolute value at most one.
The nonzero left digits are one and the right choices are independent for distinct pairs of a middle index and digit.
Thus the sum over labels of the second moments is at most \(b_p\) in that entry.
The same label count and Cauchy–Schwarz now give a separate choice with
\[
             p^{-1}\|L_p T_{p,1}\|_{\ell^1}
                       \ll D^2 N^{5/2}\sqrt{\log N}.                  \tag{10}
\]

### The common eigenspace and the logarithm

Set \(b=\sum_p b_p\).
Since \(b\ll\kappa N^4\) and \(D\asymp N^4\) with constants independent of \(\kappa\), fix \(\kappa\) small enough that \(b\le\epsilon D/32\).
Write \(P=\bigoplus_p pI_{b_p}\), concatenate the \(L_p\) horizontally into \(L\) and stack the \(T_{p,a}\) into \(T_a\).
Put
\[
  F_a=S+(a/Q)y,\qquad
  Z_a=\sum_p p^{-1}L_p T_{p,a}-F_a\otimes I_t,\qquad
  B_a=\begin{pmatrix}P&T_a\\ L&Z_a\end{pmatrix}.                       \tag{11}
\]
Every coefficient of \(QZ_a\) is integral and vanishes modulo every \(p\mid Q\) by (8).
Squarefreeness gives integrality in size \(k=D+b\).
The inverse of \(F_a\) is absolutely summable by the [Neumann series proof of C480](Yin_C_A0480_v1.md#the-integral-matrix-and-its-inverse).
Indeed \(F_a=(1-a/Q)S+(d^4a/Q)I_d\) has strictly positive lower bound and uniformly bounded upper bound on the same virtually abelian group.
Elimination with pivot \(P\) and Schur complement \(-F_a\otimes I_t\) proves the inverse assertion for \(B_a\).

The coefficient norm of \(F_a\) is bounded independently of \(N,a\).
The first three blocks in (11) together cost \(O(N(1+\log N)k^2)\), since each entry of \(T_{p,a}\) uses at most \(l_p+1\) digits with weights at most \(p\) in absolute value.
Now sum (9) and (10) separately over \(O(N/\log N)\) primes to obtain both bounds in (1).
For \(a\ge2\) the matrix in (11) is affine over \(\mathbb Q\) in \(a\) and the scalars \([a2^r]_p\), with at most \(1+\sum_p(2l_p+1)=O(N)\) parameters.
Adding \(B_1\) preserves the claimed span bound.

In the last \(D\) coordinates intersect the kernels of \(S\otimes I_t,L^*\), every \(R_p\) and every \(T_{p,1}\).
The projection \(E\) onto this space with zero first component has trace at least
\[
             D-t-3b\ge (1-\epsilon/2)k .
\]
On it all \(T_a\) vanish and \(F_a\otimes I_t\) acts by \(d^4 a/Q\).
Formula (11) and its adjoint give (1).
On the complementary space the logarithm is bounded above by \(O(k\log N)\) by the coefficient estimates.
This gives the first inequality of (2).
For the other use [bounded elimination as in C480](Yin_C_A0480_v1.md#logarithm-and-eigenspace) and \(F_a\ge(d^4a/Q) I_d\) to obtain
\[
         \mathcal P_U(B_a)=\sum_p b_p\log p+t\,\mathcal P_U(F_a)
                               \ge -k\log(Q/a).
\]

### Coefficient budgets and fixed size

Take \(\epsilon=1/4\) and \(a=1\).
For (3) take the largest power of two at most \(\gamma(x\sqrt{\log x})^{2/23}\) for a sufficiently small fixed \(\gamma>0\).
Then \(N^{23/2}/\sqrt{\log N}\ll\gamma^{23/2}x\) for sufficiently large \(x\) with an absolute implied constant, since \(\log N\sim (2/23)\log x\).
Thus the norm fits the budget and (2) gives the claimed order from below.

Under the failure hypothesis in (4), use [C500 (1)](Yin_C_A0500_v1.md#decision-reviewed-fixed-size-loss) for \(B_1\).
The positive singular mass at or below \(d^4/Q\) is at least \(3k/4\).
With \(H(x)=(1+\log x)^3(1+\log(1+\log x))^2\) this gives a fixed-size integral \(Y_N\) over a torsion-free group, of norm \(\ll N^{23/2}/\sqrt{\log N}\), with positive singular mass \(\gg 1/H(k)\) at or below \(C k d^4/Q\).
The latter threshold is at most \(\exp(-cN)\) for fixed \(c>0\) and large \(N\).
The positive logarithmic part is \(O(\log N)\), hence \(-\mathcal P(Y_N)\gg N/H(N)\).
Restrict to the support subgroups and use the [countable embedding of C500](Yin_C_A0500_v1.md#integral-realization-and-the-fixed-group) to take one two-generator torsion-free group.
Choosing \(N\) as for (3), with a possibly smaller \(\gamma\), proves (4) and its power consequence.

## Current assessment

[Selected decision](#decision-reviewed-common-grid)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:37 |
| status | open |
| reason | The proposed argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The common space, inverse and span, all four estimates and the conditional implication. |
| argument | [Argument](#argument) | Whole proof including (5)–(11), the simultaneous digit estimates and both cost comparisons. |
| dependency | [C782](Yin_C_A0782_v1.md#decision-reviewed-logarithmic-loss) | The full central presentation (3), torsion-freeness, infinitude and the line calculation in (4). |
| dependency | [C608](Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts) | Elementary prime count in the indicated interval. |
| dependency | [C480](Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) | Promislow tensor, cyclic extensions, absolutely summable inverse and logarithmic elimination. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed universal finitely presented torsion-free group. |
| dependency | [C500](Yin_C_A0500_v1.md#decision-reviewed-fixed-size-loss) | Conditional fixed-size comparison (1) and passage to one two-generator group. |

### Decision reviewed-common-grid

| Field | Value |
| --- | --- |
| date | 2026-12-30T00:40 |
| status | proved |
| reason | All row labels can use the same point set in C782. The signed digits give a uniform estimate for the weighted sums, and only the distinguished numerator needs one additional collection of kernel conditions. I accept the logarithmic estimates with the failure hypothesis for fixed size. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The common space, inverse and span, all four estimates and the conditional implication. |
| argument | [Argument](#argument) | Whole proof including (5)–(11), the simultaneous digit estimates and both cost comparisons. |
| dependency | [C782](Yin_C_A0782_v1.md#decision-reviewed-logarithmic-loss) | The full central presentation (3), torsion-freeness, infinitude and the line calculation in (4). |
| dependency | [C608](Yin_C_A0608_v1.md#decision-reviewed-short-integral-lifts) | Elementary prime count in the indicated interval. |
| dependency | [C480](Yin_C_A0480_v1.md#decision-reviewed-torsion-free-loss) | Promislow tensor, cyclic extensions, absolutely summable inverse and logarithmic elimination. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Fixed universal finitely presented torsion-free group. |
| dependency | [C500](Yin_C_A0500_v1.md#decision-reviewed-fixed-size-loss) | Conditional fixed-size comparison (1) and passage to one two-generator group. |
| review | [R2467](../audits/reviews/Yin_R_A2467_v1.md#finding) | Independent inspection of (1)–(11), the digit moments and simultaneous choices, the group and ring operations, and the five dependencies at their interfaces. |
