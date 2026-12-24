---
author: Yin
---

# A tail bound for the inverse of an alternating block matrix

Under square summability of the powers of \(ab\) in the two-norm, the inverse of the block matrix with off-diagonal entries \(-a,-b\) has no larger upper tail than the two entries together, up to a constant change of scale at large thresholds.
The entries may be unbounded.
A direct truncation need not keep them centered.
We first estimate the inverse for centered truncations and then absorb their small means before counting the discarded dimensions.

I developed this estimate for Yin on 24 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
For the decomposition by the action of each syllable compare [Ricard and Xu, pp. 3 and 8](../literature/pdf/RX06--arxiv-v2.pdf#page=8).
We give the required product estimate below.

## Statement

Let \(\Gamma=G*H\) be a free product of discrete groups.
Use the trace \(\mathrm t\) summed on diagonals, \(\|F\|_2^2=\mathrm t(F^*F)\), and \(m_F(t)=\mathrm t\mathbf1_{(t,\infty)}(|F|)\).
Take \(n\ge1\) and matrices \(a\in M_n(L^2(LG)),\ b\in M_n(L^2(LH))\) with entrywise trace zero.
Suppose
\[
                        \sum_{j\ge0}\|(ab)^j\|_2^2<\infty .
\]
Then the following inverse exists and is square integrable.
For some \(C\ge1\), \(t_0\ge1\) and every \(t\ge t_0\),
\[
         R=\begin{pmatrix} I&-a\\-b&I\end{pmatrix}^{-1},
                    \qquad m_R(Ct)\le m_a(t)+m_b(t).                \tag{1}
\]
Also \(R-I\) is the square norm sum of the positive powers of \(\left(\begin{smallmatrix}0&a\\ b&0\end{smallmatrix}\right)\), and the square norms of those powers decay geometrically.

## Argument

### Alternating products

An alternating product of centered matrices is supported on words with the prescribed sequence of factors, all syllables nonidentity.
Its Fourier coefficient on such a word is the product of the corresponding matrix coefficients.
This follows first for finite sums by normal form and then by approximating the factors in square norm.
Indeed for two consecutive segments \(Y,Z\) the squared Hilbert–Schmidt norms of the coefficients give
\[
                         \|YZ\|_2\le\|Y\|_2\|Z\|_2                  \tag{2}
\]
by unique concatenation and the matrix product inequality.
This proves convergence of finite approximations by multilinearity, and convergence in measure identifies the limit with the affiliated product.

Choose \(k\ge1\) with \(\|(ab)^k\|_2<1/2\).
Every pair \(a',b'\) of centered matrices on the respective factors sufficiently close in square norm has \(\|(a'b')^k\|_2\le3/4\) by (2).
It follows that there are constants \(C_0\ge\sqrt n,\ 0<\rho<1\) uniform on such a neighborhood with
\[
               \|x_1\cdots x_l\|_2\le C_0\rho^l                    \tag{3}
\]
for every alternating segment of length \(l\) in \(a',b'\), including empty segments.
Indeed remove one initial \(b'\) if needed and split into blocks \((a'b')^k\) and a bounded length remainder.
This gives the claimed geometric decay and the square norm inverse by telescoping partial sums and passing to the limit in measure.

### Operator bounds for bounded letters

Assume in addition that \(a',b'\) are bounded and set \(D=\max(1,\|a'\|,\|b'\|)\).
For a letter \(x_i\) let \(P_i\) project onto the words beginning in its factor, in each of the \(n\) coordinates.
Decompose left multiplication into
\[
   C_i=P_i x_i(I-P_i),\quad A_i=(I-P_i)x_iP_i,\quad
                       B_i=P_i x_iP_i .
\]
The remaining block is zero by centering.
A creation \(C_i\) or a diagonal action \(B_i\) has output beginning in the factor of \(x_i\), forcing any letter immediately to its left to act by creation.
Thus in the product only
\[
             C_1\cdots C_j A_{j+1}\cdots A_l,\qquad
             C_1\cdots C_{j-1} B_j A_{j+1}\cdots A_l
\]
can occur, with \(0\le j\le l\) in the first case and \(1\le j\le l\) in the second.

For a nonempty prefix the norm of the string of creations is bounded by the square norm of the prefix product.
Indeed acting on a tail not beginning in the last letter's factor prepends all the syllables without cancellation.
Different tails give disjoint word sets since the prepended length is fixed.
For any one tail, the map on the \(n\) coordinates has squared norm bounded by the sum of squared Hilbert–Schmidt norms of the Fourier coefficients of the prefix.
For annihilations use adjoints in reverse order.
Each diagonal action has norm at most \(D\).
Using (3) gives for \(l\ge1\)
\[
                 \|x_1\cdots x_l\|
                       \le (2l+1)C_0^2 \rho^{l-1}D .
\]
The same series for the block inverse therefore converges in operator norm for bounded centered letters, with the norm of the inverse at most \(C_1 D\), for a constant \(C_1\) independent of \(D\).

### Removing the means before comparing ranks

For \(t\ge1\) set \(a_t=a\mathbf1_{[0,t]}(|a|)\), and define \(b_t\) in the same manner.
Let \(a'_t,b'_t\) be obtained by subtracting the matrices of their traces.
The norm of the trace matrix of \(a_t\) is at most
\[
            \|a-a_t\|_1
             \le t^{-1}\mathrm t\big(|a|^2\mathbf1_{(t,\infty)}(|a|)\big)
             =o(1/t).
\]
Here the trace norm bounds the operator norm of the entrywise trace by duality against constant rank-one matrices, and the original mean is zero.
The same applies to \(b\).
The centered pair converges in square norm to the original pair and has both norms at most \(2t\) for large \(t\).
The corresponding centered block inverse has norm at most \(2 C_1 t\).
Restoring the means perturbs the block before inversion by \(o(1/t)\), so a geometric series yields the inverse \(R_t\) for \(a_t,b_t\), with norm at most \(4 C_1 t\).

The affiliated identity \(R-R_t=R(R_t^{-1}-R^{-1})R_t\) gives
\[
              \operatorname{rk}(R-R_t)
                       \le m_a(t)+m_b(t),
\]
since the off-diagonal differences before inversion are the actual discarded tails.
Rank here is the trace of the range projection and cannot increase under multiplication, by the support inclusions and polar decomposition.
The space of \(|R|\) strictly above \(4 C_1 t\) intersects the kernel of \(R-R_t\) trivially, as the latter is contained in the domain of \(R\) with \(R=R_t\) there by boundedness of \(R_t\).
Comparing dimensions proves (1).

## Current assessment

[Selected decision](#decision-reviewed-alternating-tail)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:24 |
| status | open |
| reason | The bounded product estimate, stability under centering and rank transfer for unbounded variables await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Linear-scale upper tail bound for a block inverse with centered entries on different free factors, assuming square summability of the alternating powers. |
| argument | [Argument](#argument) | Use alternating segment estimates and the creation and annihilation decomposition, absorb the means of the truncated letters in operator norm and compare the discarded ranks. |
| support | [Ricard and Xu](../literature/pdf/RX06--arxiv-v2.pdf#page=8) | Comparison with the decomposition into creation, annihilation and diagonal actions. The proof derives the required estimates directly. |

### Decision reviewed-alternating-tail

| Field | Value |
| --- | --- |
| date | 2026-12-24T16:27 |
| status | proved |
| reason | I accept the proof after verifying geometric decay for nearby centered pairs, the creation and annihilation bounds, the cost of restoring the means and the exact rank of the discarded difference. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Linear-scale upper tail bound for a block inverse with centered entries on different free factors, assuming square summability of the alternating powers. |
| argument | [Argument](#argument) | Use alternating segment estimates and the creation and annihilation decomposition, absorb the means of the truncated letters in operator norm and compare the discarded ranks. |
| support | [Ricard and Xu](../literature/pdf/RX06--arxiv-v2.pdf#page=8) | Comparison with the decomposition into creation, annihilation and diagonal actions. The proof derives the required estimates directly. |
| review | [R1668](../audits/reviews/Yin_R_A1668_v1.md#finding) | Full estimate through the truncation, including the zero letter and strict spectral cutoffs. |
