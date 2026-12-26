---
author: Yin
---

# Positive singular values and exact ranks of rectangular matrix polynomials

<a id="statement"></a>
## Both parities without a full rank assumption

Use the [fixed independent Wigner laws](Yin_C_F0604_v1.md#statement) in \(g\) colors with arbitrary coupling across sizes and scaling \(N^{-1/2}\).
Let \(P\) be any fixed \(p\)-by-\(q\) matrix polynomial in the selfadjoint letters with complex coefficients.
Write \(P_N=P(W^{(N)})\).
Use the free standard semicircular tuple \(s\) in a finite von Neumann algebra with a faithful normal tracial state \(\tau\).
Let \(\nu_P\) denote the spectral measure of \(|P(s)|\) with the **unnormalized** channel trace \(\operatorname{Tr}_q\otimes\tau\), and \(r=\nu_P((0,\infty))\).

The number \(r\) is an integer.
On finite Hermitian substitutions of size \(N\) one has \(\operatorname{rank}P(X)\le rN\).
Let
\[
      k=\min\{rN-\operatorname{rank}P(X):
          N\text{ positive odd},\ X\text{ admissible at size }N\}.   \tag{1}
\]
Here the [admissible coordinates](Yin_C_F0612_v1.md#statement) use the real spans of the upper laws, Hermitian reflection below and the real spans of the diagonal laws.
Both \(r,k\) have terminating finite tests with these subspaces and the exact coefficients as data.
In particular \(0\le k\le r\).
For a deterministic \(C>0\), outside summable failure probabilities,
\[
     \operatorname{rank}P_N=rN-\mathbf1_{\{N\ {\rm odd}\}}k,\qquad
                   \|P_N\|+\|P_N^\dagger\|\le N^C .                 \tag{2}
\]
Almost surely, simultaneously for every continuous \(f:(0,\infty)\to\mathbb R\) of growth at most \(C_f(1+|\log x|)^v\) with arbitrary finite \(v>0\),
\[
             \frac1N\sum_{s_i(P_N)>0}f(s_i(P_N))
                          \longrightarrow\int_{(0,\infty)} f\,d\nu_P. \tag{3}
\]
In particular the sum of logs of all positive singular values divided by \(N\) has a finite limit, including when a positive fraction of the singular values vanish.
These results serve the [pseudoinverse question](../tasks/Yin_T_F0012_v4.md#axis-b-operators).

<a id="argument"></a>
## Passing to an affine pencil

We first give the algebraic reductions, then the singular estimates.
For a \(p\)-by-\(q\) polynomial choose the [word chains](Yin_C_F0385_v15.md#linearization) entry by entry.
For each term \(c\,x_{i_1}\cdots x_{i_l}\) in entry \((a,b)\) with \(l\ge2\) take the indicated unit upper triangular block \(Q_w\), with left block \(-c x_{i_1} e_a e_1^{\mathsf T}\) and right block \(x_{i_l} e_{l-1}e_b^{\mathsf T}\).
Concatenate on the left and stack on the right, with the direct sum \(Q\) of the pivots of order \(d\).
With \(D\) the terms of degree at most one this gives
\[
     L=\begin{pmatrix}D&B\\C&Q\end{pmatrix}
       =\begin{pmatrix}I&BQ^{-1}\\0&I\end{pmatrix}
          \begin{pmatrix}P&0\\0&Q\end{pmatrix}
          \begin{pmatrix}I&0\\Q^{-1}C&I\end{pmatrix}.               \tag{4}
\]
Thus \(L\) is affine and differs from \(P\oplus I_d\) by invertible polynomial factors on the two sides.
All identities hold at every substitution, with the empty auxiliary part allowed.
It suffices first to compute the ranks for an affine pencil.

<a id="factor"></a>
## An affine factorization that preserves the actual rank

Write \(L\) for any affine pencil from \(b\) channels into \(a\), including the drift \(L_0\) in \(\mathcal L(W)=\sum_{j=0}^g L_j W\) for a channel subspace \(W\).
Choose \(W\) maximizing \(\dim W-\dim\mathcal L(W)\).
Put \(c=b-\dim W,\ e=\dim\mathcal L(W),\ R=c+e\).
Use orthonormal coordinates in the domain ordered as \(W^\perp,W\), and in the range as \(\mathcal L(W),\mathcal L(W)^\perp\).
Then
\[
           L=\begin{pmatrix}D_0&B_0\\C_0&0\end{pmatrix}
             =\underbrace{\begin{pmatrix}I_e&D_0\\0&C_0\end{pmatrix}}_{U}
              \underbrace{\begin{pmatrix}0&B_0\\ I_c&0\end{pmatrix}}_{V}.
                                                                         \tag{5}
\]
Thus \(R\le\min(a,b)\), using also the test spaces zero and the full domain.
For the square homogeneous rank formula and affine factorization compare [GGOW20, Theorems 1.4 and 1.17](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001).
We give the argument with a drift and rectangular factors here.
The case \(R=0\) gives the zero pencil and needs no singular estimate.

Neither \(C_0\) nor \(B_0^*\) shrinks any domain subspace, where we use the affine adjoint in the same selfadjoint letters.
Indeed if \(C_0\) shrinks \(H\subseteq W^\perp\), enlarging \(W\) by \(H\) increases its dimension by more than that of its image span.
If \(B_0^*\) shrinks \(H\subseteq\mathcal L(W)\), restrict \(W\) to the perpendicular of the span of the adjoint coefficient images of \(H\) there.
The domain dimension falls by less than \(\dim H\) and its joint image is perpendicular to \(H\) in \(\mathcal L(W)\).
Both would contradict maximality.

A tall affine pencil with this property admits full column rank evaluations for the given laws on all sufficiently large even sizes almost surely.
Indeed append enough columns to make a square, with one new independent selfadjoint letter per entry of the appended columns.
Every subspace projecting nontrivially onto the new coordinates has full image span by those new matrix units.
The other subspaces are covered by hypothesis.
Apply the [fixed affine theorem](Yin_C_F0385_v17.md#statement) with additional fixed centered variance-one upper laws and zero new diagonals.
Even sizes always work.
One may extend the given space by independent draws and then discard them, since the rank assertion on the original columns involves only the original tuple.
Zero columns to be tested require no assertion.
Apply this argument to both pencils above.
It follows by (5) that \(U\) has full column rank and \(V\) full row rank on the same eventual even samples, giving rank \(RN\) for \(L\) there.

The following square polynomial of order \(R\) will detect ranks on **all** substitutions,
\[
                     S=U^* L V^* .
\]
Indeed \(L=UV\) implies \(\operatorname{ran} LV^*=\operatorname{ran}U VV^*=\operatorname{ran}L\) by the range identity for \(V\).
The restriction of \(U^*\) to \(\operatorname{ran}U\) is injective.
Hence
\[
           \operatorname{rank} S(X)=\operatorname{rank} L(X)
                          \quad\text{for every Hermitian tuple } X.   \tag{6}
\]
In particular a square word linearization \(J\) of \(S\) as in (4), with \(d'\) auxiliary channels, is nonshrunk.
A shrinking subspace would force singularity at every evaluation, contrary to the full even rank just obtained.

<a id="test"></a>
## Ranks and finite tests

By (4) and (6),
\[
       \dim\ker J(X)= RN-\operatorname{rank}L(X)
                     =(R-d)N-\operatorname{rank}P(X) .              \tag{7}
\]
Here use the channel changes in (5) on \(L\) throughout.
We have \(r=R-d\) by the [rank convergence for polynomials](Yin_C_F0477_v1.md#arrays) on the even samples, since fixed second moments imply (L-off) and (D-trunc).
This proves the integer assertion and the universal finite upper bound.
Equation (7) identifies (1) with the odd minimum for \(J\), hence the [fixed-law rank theorem](Yin_C_F0610_v1.md#statement) gives the rank part of (2) with summable failures.
If \(R=0\) in the reduction then \(d=0\) and \(P=0\), so the conclusion already holds.

The maximization uses only finitely many dimension choices and subspace inclusions given by real polynomial equations.
In fact minimize \(b-\dim W+\dim H\) subject to \(L_j W\subseteq H\) for all coefficients, using orthogonal projections with prescribed integer traces.
Every minimizer has \(H=\mathcal L(W)\).
One can select orthonormal bases in (5) by the same [real polynomial tests](../audits/literature/Cos00/readme.md#ordered-real-field), for instance by lexicographic minimization on the compact set of allowed unitaries at the chosen dimensions.
Each successive minimum of a coordinate over the remaining compact set is defined by the upper and lower order tests on that set.
Use the finite odd test for \(J\), with the original real spans.
This proves termination with exact parameters.

<a id="tails"></a>
## Transferring the positive singular values

In decreasing order write \(s_i(H)\) for singular values of a finite matrix \(H\), with zeros appended.
For a matrix of rank \(t\), put \(a_l(H)=s_{t-l+1}(H)\) for \(1\le l\le t\).
Suppose \(H=E F G\) and both \(H,F\) have rank \(t\).
With \(j=\lfloor(l-1)/3\rfloor+1\) the [product inequality](Yin_C_F0187_v32.md#triangular) gives
\[
      a_j(H)\le s_{t-l+1+2(j-1)}(H)
                      \le s_j(E)\, a_l(F)\,s_j(G) .                   \tag{8}
\]
Indeed \(t-j+1\ge t-l+1+2(j-1)\), and applying the singular inequality twice gives the second comparison.
Thus a polynomial upper bound for \(\|H^\dagger\|,\|E\|,\|G\|\) gives one for \(\|F^\dagger\|\) using \(l=1\).
At rank zero both inverses are zero.
Taking logarithms also gives
\[
          \log^-a_l(F)\le
              \log^-a_j(H)+\log^+s_j(E)+\log^+s_j(G).
\]
Each index \(j\) is used at most three times.
Therefore for every integer \(v\ge1\) the normalized sums, divided by \(N\), of the \(v\)-th powers on the left are bounded if the three corresponding sums on the right are bounded.

All fixed polynomial factors have polynomial operator norm outside summable failure probabilities, since each letter has expected squared Frobenius norm \(O(N)\) and the threshold \(N^2\) for its norm suffices.
Their positive singular log power sums divided by \(N\) are almost surely bounded for every fixed integer power by the [sample input estimate](Yin_C_F0393_v1.md#paths) and the singular sum and product inequalities.
For example \(s_{2i-1}(AB)\le s_i(A)s_i(B)\) and \(s_{2i-1}(A+B)\le s_i(A)+s_i(B)\) allow summation with each input index charged at most twice and a fixed additive cost in the logarithm.
Use \(\log^+0=0\).

Apply the fixed-law rank theorem to \(J\), including the polynomial bound and the log power conclusions on its nonzero singular values.
Use (8) first on \(J\) with \(F=S\oplus I_{d'}\) by (4), then on \(S=U^* L V^*\) by (6), and finally on \(L\) with \(F=P\oplus I_d\) by (4).
The identity summands add no logarithms and can be dropped at each step.
All hypotheses on the exterior factors have just been verified.
This gives the norm assertion in (2) and almost sure boundedness of the normalized sums of both signs of log powers on the positive singular values of \(P_N\).

By the weak singular convergence in the rank convergence result, the singular measures with the domain convention and weight \(1/N\) converge weakly almost surely on \([0,\infty)\) to \(\nu_P\).
The zero masses converge by (2).
Hence one can remove them on both sides.
Intersect with the countably many integer power events above.
A higher integer power gives vanishing tails near zero and infinity for every stated smaller power on the remaining measures, including the limit by continuous cutoffs.
Truncation now proves (3) on this same event.

## Current assessment

[Selected decision](#decision-rectangular-reviewed)

## Assessment history

### Decision rectangular-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:17 |
| status | open |
| reason | Independent inspection of the rank factorization, dimension reduction and positive singular sums is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ranks and singular values](#statement) | Arbitrary fixed rectangular matrix polynomials including free singular ones on both parities. |
| argument | [Linearization](#argument) | Whole proof, starting with reduction by invertible polynomial factors. |
| support | [Factorization](#factor) | Maximal deficiency and the rank-preserving square polynomial. |
| support | [Finite decisions](#test) | Identification of the rank parameters and the terminating odd test. |
| support | [Singular bounds](#tails) | Transfer at equal rank, polynomial norms and all logarithmic powers. |
| dependency | [fixed independent Wigner laws](Yin_C_F0604_v1.md#statement) | Entry distributions and coupling convention. |
| dependency | [admissible coordinates](Yin_C_F0612_v1.md#statement) | Real spans and the finite odd nullity test for the resulting square linearization. |
| support | [pseudoinverse question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use in expressions involving singular denominators. |
| dependency | [word chains](Yin_C_F0385_v15.md#linearization) | Affine realization by entrywise chains and polynomial shears. |
| support | [GGOW20, Theorems 1.4 and 1.17](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001) | Attribution for the known rank characterization and factorization in the square homogeneous setting. The argument here is direct. |
| dependency | [fixed affine theorem](Yin_C_F0385_v17.md#statement) | Eventual even regularity with independent appended columns. |
| dependency | [rank convergence for polynomials](Yin_C_F0477_v1.md#arrays) | Free range dimension from even samples and the weak singular limit with domain convention. |
| dependency | [fixed-law rank theorem](Yin_C_F0610_v1.md#statement) | Odd minimum and positive logarithms for the full square pencil. |
| dependency | [real polynomial tests](../audits/literature/Cos00/readme.md#ordered-real-field) | Testing channel subspaces and selecting real coordinates. |
| dependency | [product inequality](Yin_C_F0187_v32.md#triangular) | Decreasing singular inequalities including rectangular products. |
| dependency | [sample input estimate](Yin_C_F0393_v1.md#paths) | Pathwise positive singular bounds for each letter. |

### Decision rectangular-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T14:24 |
| status | proved |
| reason | The independent review verifies the maximal deficiency argument, the square polynomial with the same rank at every Hermitian tuple and all equal-rank singular comparisons. Removing any limiting mass at zero uses the domain convention with weight one over the site count. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Ranks and singular values](#statement) | Arbitrary fixed rectangular matrix polynomials including free singular ones on both parities. |
| argument | [Linearization](#argument) | Whole proof, starting with reduction by invertible polynomial factors. |
| support | [Factorization](#factor) | Maximal deficiency and the rank-preserving square polynomial. |
| support | [Finite decisions](#test) | Identification of the rank parameters and the terminating odd test. |
| support | [Singular bounds](#tails) | Transfer at equal rank, polynomial norms and all logarithmic powers. |
| dependency | [fixed independent Wigner laws](Yin_C_F0604_v1.md#statement) | Entry distributions and coupling convention. |
| dependency | [admissible coordinates](Yin_C_F0612_v1.md#statement) | Real spans and the finite odd nullity test for the resulting square linearization. |
| support | [pseudoinverse question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use in expressions involving singular denominators. |
| dependency | [word chains](Yin_C_F0385_v15.md#linearization) | Affine realization by entrywise chains and polynomial shears. |
| support | [GGOW20, Theorems 1.4 and 1.17](../audits/literature/GGOW20/Yin_U001.md#ggow20-u001) | Attribution for the known rank characterization and factorization in the square homogeneous setting. The argument here is direct. |
| dependency | [fixed affine theorem](Yin_C_F0385_v17.md#statement) | Eventual even regularity with independent appended columns. |
| dependency | [rank convergence for polynomials](Yin_C_F0477_v1.md#arrays) | Free range dimension from even samples and the weak singular limit with domain convention. |
| dependency | [fixed-law rank theorem](Yin_C_F0610_v1.md#statement) | Odd minimum and positive logarithms for the full square pencil. |
| dependency | [real polynomial tests](../audits/literature/Cos00/readme.md#ordered-real-field) | Testing channel subspaces and selecting real coordinates. |
| dependency | [product inequality](Yin_C_F0187_v32.md#triangular) | Decreasing singular inequalities including rectangular products. |
| dependency | [sample input estimate](Yin_C_F0393_v1.md#paths) | Pathwise positive singular bounds for each letter. |
| review | [Independent review](../audits/reviews/Yin_R_F0621_v1.md#finding) | Independent review of the rectangular rank formula, finite odd test and positive singular logarithms. |
