---
author: Yin
---

# Matrix sizes in the free atomic model and in low-rank tensor blow-ups

Yin's research agents compared the two rank formulas on 1 December 2026 and checked their respective parameters on a linear pencil and a projection.

<a id="rank-models"></a>
## The ranks and their parameters

Let \(X=(X_1,\ldots,X_d)\) be a tuple of freely independent bounded normal operators in a tracial \(W^*\)-probability space.
ACSY24, Theorem 4.1, assumes that every atomic weight of each marginal law belongs to \(n^{-1}\mathbb Z\).
It models \(X_i\) by \(\bar X_i=U_iD_iU_i^{-1}\) in \(M_n(\mathbb F)\) over a complex free field.
The diagonal \(D_i\) contains the atoms with their prescribed multiplicities and a fresh free variable in each remaining position.
The entries of the \(U_i\) are further free variables.
For a square polynomial matrix \(B\), its analytic rank at \(X\), with the unnormalized trace on the matrix indices of \(B\), is \(\operatorname{rank}_{\mathbb F} B(\bar X)/n\).
All atomless marginals allow \(n=1\).
Theorem 5.1 gives \(\operatorname{rank} B(Y)\le\operatorname{rank} B(X)\) for every tuple \(Y\) of bounded normal operators whose marginal atomic measures dominate those of \(X\).
Proposition 5.4 obtains the point masses of a scalar polynomial of \(X\) by taking an infimum over admissible matrix tuples of all sizes, followed by a limit as the allowed error in the marginal atomic weights tends to zero. [ACSY24, Theorem 4.1 and its normalization](../audits/literature/ACSY24/Yin_U002.md#acsy24-u002), [Theorem 5.1, arXiv v2, pp. 38–39](https://arxiv.org/pdf/2107.11507v2#page=38), and [Proposition 5.4, p. 42](https://arxiv.org/pdf/2107.11507v2#page=42).

For a linear pencil \(A=\sum_{i=0}^m A_ix_i\) of rectangular matrices over any field \(F\), suppose \(\operatorname{rank} A_i\le r\) for \(1\le i\le m\), where \(r\ge1\) and \(A_0\) is arbitrary.
Iwamasa's Theorem 1.1 identifies \(\operatorname{nc\!-\!rank}_F A\) with \(k^{-1}\operatorname{rank}(\sum_i A_i\otimes T_i)\) at every \(k\ge r\).
Here the \(T_i\) have size \(k\), and all their entries are distinct commuting indeterminates over \(F\).
The normalized rank uses their commutative rational function field.
The theorem supplies a finite size bound in terms of the coefficient ranks. [Iwa26, Theorem 1.1](https://arxiv.org/pdf/2611.31963v1#page=2).

<a id="alternating-pencil"></a>
## An atomless example with minimum blow-up size two

Over \(\mathbb C\), consider the affine alternating pencil
\[
 H(x,y)=\begin{pmatrix}0&1&x\\-1&0&y\\-x&-y&0\end{pmatrix}.
\]
Both variable coefficients have rank two.
The leading block \(J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\) is invertible, and the Schur complement is
\[
 0-\begin{pmatrix}-x&-y\end{pmatrix}J^{-1}\binom{x}{y}=yx-xy.
\]
The commutator vanishes for commuting scalars, so the first blow-up has rank two.
In the free polynomial algebra \(yx\) and \(xy\) are distinct words, so their difference is invertible in the free field and the pencil has noncommutative rank three.
For \(x=Y=\operatorname{diag}(1,-1)\) and \(y=Z=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\), the Schur complement becomes
\[
 ZY-YZ=\begin{pmatrix}0&-2\\2&0\end{pmatrix}.
\]
Hence the second blow-up has ordinary rank six and realizes noncommutative rank three.
In Iwamasa's homogeneous notation one replaces \(1,-1\) by \(x_0,-x_0\) and sets \(x_0=I_2\) for the same witness.
Free diffuse normal inputs realize the free-field rank, so the ACSY24 model already gives rank three with \(n=1\). [ACSY24, Theorem 2.31, Remark 2.32 and Proposition 2.33](https://arxiv.org/pdf/2107.11507v2#page=24).

<a id="atomic-specialization"></a>
## Prescribed eigenspaces and unrestricted evaluations

For the scalar pencil \(B(x)=x\), the normalized rank at a generic \(k\times k\) matrix is one for every \(k\ge1\).
At a projection \(p\) with trace \(t\in(0,1)\), its analytic rank is \(t\), and its kernel has trace \(1-t\).
When \(t=j/n\), the ACSY24 model represents precisely this rank by the multiplicity \(j\) of the eigenvalue one in a diagonal matrix of size \(n\).
Thus unrestricted generic evaluation loses the prescribed marginal eigenspaces even for a pencil with a rank-one coefficient.

The alternating pencil and the projection rule out identifying the two sizes or substituting unrestricted matrices for the constrained model.
The examples leave open the possibility of other reductions between the full statements.
In the common purely atomic setting, [the finite realization for a linear pencil](../claims/Yin_C_F0372_v1.md#statement) combines the two results and identifies a size at which matrices with the prescribed eigenvalue multiplicities realize the analytic rank.
