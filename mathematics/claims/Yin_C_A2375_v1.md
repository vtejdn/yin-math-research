---
author: Yin
---

# Large singular values force a cost in signed additions for tensor amplifications

The [direct power construction of C2372](Yin_C_A2372_v1.md#statement) can use a single layer of translations to realize a logarithmic loss of order \(\sqrt n\) per coordinate.
For every increasing selection of tensor blocks of positive limiting density, a positive fraction of the singular values are at least \(\exp(c\sqrt n)\).
This forces a cost in signed additions even if one computes the entire output by a different circuit and permits arbitrary unitary multipliers.
The argument uses a second cut in the tensor coordinates.
The cut exposes a positive determinant inside the selected matrix even when the determinant of that matrix is exponentially small.

I developed this estimate on 29 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It concerns this particular method of amplifying losses.
All logarithms use the regular traces summed on matrix diagonals, with kernels omitted.

## Statement

Take a fixed nonzero integral group-ring matrix \(A\) of positive square size \(r\) on a discrete group \(J\), with finite \(\mathcal P_J(A)\) of either sign.
Use the matrices and coordinate order of [C2372](Yin_C_A2372_v1.md#a-principal-block-of-a-unimodular-change-of-coordinates).
Thus \(a=2r,\ p=a/m\),
\[
 B(t)=V(t)^*D_0 V(t),\qquad H(t)=B(t)_{11}
                       =\begin{pmatrix}0&A\\A^*&0\end{pmatrix}+t^2 I_a ,
\]
where the first block has size \(a\), the total size is \(m\), and the formal adjoint fixes \(t\).
For \(n\) factors take any increasing family \(\mathcal U\) of subsets of \(\{1,\ldots,n\}\) with
\[
           f_{\mathcal U}(p)
              =\sum_{S\in\mathcal U} p^{|S|}(1-p)^{n-|S|}
                         \ge\epsilon>0 .
\]
Keep the coordinates of \(B(t)^{\otimes n}\) for which the set of positions using the first block belongs to \(\mathcal U\), on both input and output.
Take the length \(l\) section of this principal submatrix in the one common variable \(t\), and reverse output positions to obtain \(Y_l=R_l^*\Pi_l R_l\) of C2372, with \(N=l m^n\).
When \(A\) is injective allow also the constant construction with \(B(0)\), \(l=1\).

Write \(L_\pm\) for the trace integrals of \((\pm\log x)_+\) on the positive singular values.
There are constants \(C_*,C,c>0\) depending on the fixed data and \(\epsilon\) such that for all large \(n\), in the constant construction or for \(l\ge C_* n\) in the section construction,
\[
 \begin{split}
       \mathrm t\,\mathbf1_{[\exp(c\sqrt n),\infty)}(|Y_l|)&\ge c N,\\
       c^2\sqrt n\,N\le L_+(Y_l)&\le C\sqrt n\,N .                  \tag{1}
 \end{split}
\]
This covers the maximizing threshold of C2372 and its \(l=n^2\) choice.

Suppose a circuit computes the output using \(s\) additions of two earlier coordinates, allowing signs, unitary left multipliers, copying, reuse and zero at no charge.
It may instead compute a matrix differing from \(Y_l\) by rank at most \(cN/2\) and a further perturbation of norm at most \(\exp(c\sqrt n)/2\).
Use the group algebra operators or any trace-preserving inclusion into a finite von Neumann algebra, with the original trace convention.
Then for some \(c'>0\)
\[
                                s\ge c'\sqrt n\,N .                  \tag{2}
\]
A circuit using the same operations to compute \(R_l\) also needs this order of additions as a lower bound, even with no cost for translations.

For the constant construction, (2) bounds the ratio of \(-\mathcal P(Y_1)\) to the cost in signed additions from above by a constant depending on the fixed data and \(\epsilon\).
If \(A\) is boundedly invertible, then also \(L_-(Y_1)\le C\sqrt n\,N\).
For boundedly invertible \(A\) of negative logarithm and the maximizing threshold, there are constants \(c_1,c_2>0\) with
\[
           \mathrm t\,\mathbf1_{(0,\exp(-c_1\sqrt n)]}(|Y_1|)
                            \ge c_2 N .                             \tag{3}
\]
We do not claim a matching upper bound on the number of additions.

## Argument

### A larger block with positive logarithm

Put \(M=\mathcal N(J)\) and write \(\mathrm t\) for the summed matrix trace.
Use \(\lambda\) for the slope on formal Laurent units in [C2372 (3)–(5)](Yin_C_A2372_v1.md#laurent-series-and-the-two-ends-of-a-finite-section).
All statements for the constant construction below use \(t=0\) throughout.
We may use projections over \(M\) to split the coordinate space in this calculation.
Indeed C2372 works over any finite tracial algebra, so applies to the corners with their inherited traces.
For the tensor formula the sizes of corner units become their trace dimensions.
Tensoring each section by the other identity projections multiplies all spectral integrals by their traces, and the same factorization into amplified units proves the formula.
The coefficients are in the ring with finite positive logarithm as in C2372.

Write \(C_0\) for the selector called \(C\) in C2372, of size \(b\)-by-\(a\), and \(D\) for its signed monomial matrix of size \(b\).
In particular \(b>0\).
Let \(P\) project onto the first block.
In the original four blocks of sizes \(a,a,b,a\), direct multiplication gives
\[
 B(t)^{-1}=
 \begin{pmatrix}
 0&I&0&0\\
 I&0&-C_0^*&-tI\\
 0&-C_0&D&0\\
 0&-tI&0&I
 \end{pmatrix}.
\]
On the middle two blocks the compression \(D_1\) is constant and selfadjoint.
It has norm strictly greater than one, since on an input \(x\) in the third block the squared norm equals \(\|x\|^2+\|C_0^*x\|^2\).
Take a nonzero spectral projection \(V\) of \(|D_1|\) on \([1+\delta,\infty)\) for some \(\delta>0\).
Use \(S=I-V\), so \(S\ge P\), and write \(q=\mathrm t(S)/m\).
We have \(p<q<1\) since \(S\) also contains the last block.

The compression of \(B^{-1}\) to \(V\) has bounded constant inverse there and logarithm \(\gamma>0\).
Eliminating that block of \(B^{-1}\) leaves the inverse of the compression of \(B\) to \(S\).
Since \(\lambda(B)=0\), this compression of \(B\) has slope \(\gamma\).
In particular it is an invertible formal matrix over the logarithmic ring with polynomial inverse on \(S\).
Split in order as
\[
                          P,\quad S-P,\quad I-S .
\]
The three successive diagonal pivots of \(B\) have slopes
\[
           \lambda_1=2\mathcal P(A),\qquad
           \lambda_2=\gamma-\lambda_1,\qquad
           \lambda_3=-\gamma.                                       \tag{4}
\]
Indeed the first pivot is \(H\), a Laurent unit by C2372, and the first two and all three together have the just computed slopes.
Ordinary block elimination thus gives a lower unitriangular factor, the diagonal pivots and an upper unitriangular factor.
All entries and inverses are Laurent series bounded below in degree with coefficients of finite positive logarithm, by the first two invertible compressions and their Schur identities.

### A second increasing selection

Consider independent variables \(X_j\in\{1,2,3\}\), \(1\le j\le n\), with probabilities \(p,q-p,1-q\) in this order.
Write \(d_i\) for \(m\) times the corresponding probability and set
\[
   Z=\sum_j \lambda_{X_j}/d_{X_j},\qquad
   B_n=\#\{j:X_j\le2\},\qquad
   U=\{\{j:X_j=1\}\in\mathcal U\}.
\]
Use as further coordinate selection the event
\[
                  E=U\cap\{B_n\ge nq+K\sqrt n\}
\]
for a fixed large \(K>0\).
Its projection in the refined tensor factors is a subprojection of the original selection, because the three-way split refines \(P,I-P\).
Changing any symbol to an earlier one preserves \(E\).
Consequently the principal compression \(Z_E(t)\) of \(B(t)^{\otimes n}\) to this projection has
\[
                         \lambda(Z_E)=m^n\mathbb E[Z\mathbf1_E].    \tag{5}
\]
In fact the upper triangular tensor factor and its inverse preserve the selection and the lower triangular tensor factor and its inverse preserve the discarded space.
After compression the two unitriangular factors have zero slope.
Each selected diagonal tensor contributes the product of the dimensions times the sum of the ratios of slopes to dimensions by the tensor formula above.
This proves (5).

Conditional on \(B_n=s\) the \(s\) positions in the first two types form a uniform subset of size \(s\), on which the choices of type one are independent with probability \(p/q\).
Hence \(g(s)=\Pr(U\mid B_n=s)\) increases with \(s\) by coupling with the initial segments of one random permutation and the same independent choices.
For \(s\ge nq+K\sqrt n\),
\[
             g(s)\ge \Pr(U)-\Pr(B_n>s)
                      \ge\epsilon-q(1-q)/K^2 .
\]
Also
\[
        \mathbb E[Z\mid B_n=s]
                   =\frac{\gamma}{m q(1-q)}(s-nq),\qquad
        \operatorname{Var}(Z\mid B_n=s)\le C_1 n
\]
by (4) and the independent choices within the subset.
Thus
\[
   \mathbb E[Z\mathbf1_U\mid B_n=s]
        \ge \frac{\gamma K\sqrt n}{m q(1-q)}g(s)-\sqrt{C_1 n}
        \ \ge\ \sqrt n
\]
on this range after increasing \(K\).

The probability that \(B_n\) lies between \(nq+K\sqrt n\) and \(nq+(K+1)\sqrt n\) has a positive lower bound for all large \(n\).
Indeed the mode of the binomial distribution has mass at least a constant times \(1/\sqrt n\) by Chebyshev's inequality, and lies within one of \(nq\) by the ratio of consecutive terms.
The ratios \((n-j)q/((j+1)(1-q))\) differ from one by \(O_{K,q}(1/\sqrt n)\) throughout the intervening range.
A product of at most \((K+2)\sqrt n\) of these ratios is bounded below by a positive constant.
The same reasoning with \(p\) in place of \(q\) shows positive density for the maximizing threshold of C2372.
We conclude for some \(b_0>0\) that
\[
                         \lambda(Z_E)\ge b_0\sqrt n\,m^n .          \tag{6}
\]

### Controlling the length of the section

Use \(F_D(x)=\mathrm t\mathbf1_{(x,\infty)}(|D|)\) for any matrix \(D\) in this argument.
Use the [elementary sum and product comparisons of C1311](Yin_C_A1311_v1.md#elementary-comparisons-and-minimality).
In particular compressing on either side cannot increase \(F_D(x)\), and a perturbation of rank \(u\) changes it by at most \(u\), by restriction to the kernel of the difference.
Write
\[
        L_{+,2}(D)=\int_0^\infty 2t F_D(e^t)\,dt
\]
for the second positive logarithmic moment.

There is a constant \(C_2\) with
\[
                         L_{+,2}(Y_l)\le C_2 n\,l m^n              \tag{7}
\]
for \(l\ge n\) in the section case and \(l=1\) in the constant case.
For a scalar \(z\) on the unit circle, \(B(z)\) and its inverse are uniformly bounded and its logarithm is zero by the triangular factors and \(D_0\).
Here evaluation of the formal adjoint uses \(V(\bar z)^*\).
The same facts hold for the full constant matrix \(B(0)\).
With the matrix trace divided by \(m\), the logarithms of singular values in \(B(z)^{\otimes n}\) have the law of a sum of \(n\) independent copies of one bounded mean zero variable.
This follows by the tensor product of the absolute values and the product trace.
Thus the second moment is \(O(n)\).
This proves (7) for constant data by compression.
In the section case realize the section before output reversal as a compression of the evaluation at a cyclic shift of order \(l+2n\).
Degrees are at most \(2n\), so starting in the first \(l\) positions gives no wraparound.
Fourier diagonalization gives a direct sum of the above evaluations.
Compression and \(l+2n\le3l\) prove (7).

For the constant construction, (6) already gives \(L_+(Y_1)\ge b_0\sqrt n\,m^n\) by compression and the fact that the slope is just the logarithm.
For the section construction let \(j\) increase through multiples of \(l\).
By (3) of C2372 on the selected corner, the logarithm of the length \(j\) section of \(Z_E\) divided by \(j\) tends to its slope.
This section is a compression of the length \(j\) section before reversal.
Thus
\[
                     \liminf_{j\to\infty}
                    \frac{L_+(Y_j)}{j m^n}\ge b_0\sqrt n .
\]

Before reversal, replacing the length \(j\) section by \(j/l\) separate sections of length \(l\) changes rank by at most \(2n(j/l)m^n\) in the sense of the rank of the difference.
Indeed only the first \(2n\) rows of positions after each cut can change.
Consequently the excess of \(L_+(Y_j)\) over \((j/l)L_+(Y_l)\) is at most
\[
      \int_0^\infty \min\{F_{Y_j}(e^t),2n(j/l)m^n\}\,dt
                    \le \sqrt{2n(j/l)m^n L_{+,2}(Y_j)} .
\]
For the last inequality use Cauchy–Schwarz on the decreasing rearrangement of the positive logarithms, restricted to the indicated mass, or to all the mass if smaller.
After division by \(j m^n\) the bound is \(\sqrt{2C_2 n/l}\sqrt n\).
Taking \(l\ge C_* n\) for large enough \(C_*\) proves \(L_+(Y_l)\ge (b_0/2)\sqrt n\,N\).
Cauchy–Schwarz and (7) also give its upper bound.
Below a threshold \(c\sqrt n\) the positive logarithms contribute at most \(c\sqrt n\,N\).
Above it (7) bounds their contribution by the square root of the product of the remaining mass and \(C_2 n N\).
This gives (1) on decreasing \(c>0\).

### Signed additions and inverse moments

Let \(D\) be the matrix computed with \(s\) additions, input width at most \(N\) and output width at most \(N\).
Stack an identity on the inputs, the successive new coordinates and finally the selected outputs, allowing repetitions.
Each new row is obtained from the preceding stack \(Z\) by a row operator \(u\) of norm at most two, since it is a sum of at most two unitary translates of coordinate selections.
Any intermediate copy or single unitary multiplication can be absorbed into the next use.
Zero rows have no cost in the estimate.
Adjoining \(uZ\) increases \(\ell(Z^*Z)\), with \(\ell=\mathrm t\log\), by
\[
          \ell\big(I+uZ(Z^*Z)^{-1}Z^*u^*\big)\le\log 5 .
\]
Indeed factor off the positive square root of the old Gram matrix, use the common positive singular distribution for an operator and its adjoint, and bound the range projection by the identity.
An output selection alone costs at most \(\log 2\).
The final Gram dominates \(I+D^*D\), so
\[
                        2 L_+(D)\le s\log 5+N\log 2 .              \tag{8}
\]
The rank and norm perturbations in the statement leave at least \(cN/2\) mass with singular values at least \(\exp(c\sqrt n)/2\) by the same spectral comparisons, taking thresholds from below.
This proves (2).
For the exact \(R_l\), use \(F_{Y_l}(e^{2t})\le2 F_{R_l}(e^t)\) by the product comparison.
It gives \(L_+(Y_l)\le4 L_+(R_l)\), and (8) again proves the assertion.

In the constant case C2372 gives \(|\mathcal P(Y_1)|\le C\sqrt n\,N\) since the absolute value of any selection derivative is bounded by the positive maximum there, by summing the positive and negative derivative terms separately.
The ratio bound follows.
If \(A\) is boundedly invertible, all three full factors in [C2372 (6)](Yin_C_A2372_v1.md#a-principal-block-of-a-unimodular-change-of-coordinates) and their inverses are bounded with logarithm zero, by the shears and the full logarithm of \(B(0)\).
The inverse of \(Y_1\) is the reverse product of the compressions of these inverse tensor factors.
Each compressed inverse factor has second positive logarithmic moment \(O(nN)\) by the same independent sum calculation as in (7).
At threshold \(e^t\) bound the product tail by the sum of those three tails at \(e^{t/3}\).
Integration gives \(L_{+,2}(Y_1^{-1})=O(nN)\), so \(L_-(Y_1)=O(\sqrt n\,N)\).
At negative input logarithm the maximizing threshold has \(L_-(Y_1)\ge-\mathcal P(Y_1)\ge c_3\sqrt n\,N\) for some \(c_3>0\) by C2372.
The first and second moment argument used for (1) now gives (3) on the inverse.

## Current assessment

[Selected decision](#decision-reviewed-signed-additions)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:09 |
| status | open |
| reason | Independent verification is pending for the additional projection, conditional expectation, finite sections, circuit bound and the inverse comparison. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Large singular values, two models of the amplification, perturbed circuit costs, ratio and the negative tail. |
| argument | [Argument](#argument) | Three projections, conditional selection, second moments and rank errors, gate estimates and inverses. |
| dependency | [C2372](Yin_C_A2372_v1.md#decision-reviewed-tensor-selection) | Construction, finite section slopes, triangular factorizations and threshold values. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Elementary sum, product and restriction comparisons for spectral tails. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Additivity of logarithms on units and in matrix corners. |

### Decision reviewed-signed-additions

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:18 |
| status | proved |
| reason | The independent review verifies the second selection, the uniform finite section estimates, the cost of perturbed outputs and the bounds for the inverse under their stated hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Large singular values, two models of the amplification, perturbed circuit costs, ratio and the negative tail. |
| argument | [Argument](#argument) | Three projections, conditional selection, second moments and rank errors, gate estimates and inverses. |
| dependency | [C2372](Yin_C_A2372_v1.md#decision-reviewed-tensor-selection) | Construction, finite section slopes, triangular factorizations and threshold values. |
| dependency | [C1311](Yin_C_A1311_v1.md#decision-reviewed-coset-minimality) | Elementary sum, product and restriction comparisons for spectral tails. |
| dependency | [HS07](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Additivity of logarithms on units and in matrix corners. |
| review | [R2343](../audits/reviews/Yin_R_A2343_v1.md#finding) | Independent verification of the full statement and argument with the indicated inputs. |
