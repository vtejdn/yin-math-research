---
author: Yin
---

# Gaussian corrections of sublinear rank for arbitrary nested evaluations

<a id="statement"></a>
## Corrections on an actual kernel

Use the [qualitative setting](Yin_C_F0827_v1.md#statement) for [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
Use \(N=mn\), fixed channel orders, the actual Moore–Penrose convention and arbitrary couplings over sizes.
Let \(F_n\) denote any fixed nested expression in the original letters with square output of order \(N\).
Let \(\mu\) be its free Brown probability.
The [nested result](Yin_C_F0799_v1.md#statement) already gives weak convergence in probability at all sizes.
Here the objective is an almost sure limit after adding a term of rank \(k=o(n)\) built using new letters.
There are two sufficient choices.

* If the original matrix differs from a reference with the same free limit by rank at most \(k\), and the reference has the resolvent bound (6) below, [that same rank suffices](#same-rank) without any norm bound on the difference.
* Under (L-off) and (D-trunc) alone, [some deterministic sublinear rank](#floor) depending just on the one-size laws and the expression suffices, even without a reference.

We give an exact [two-level criterion](#gaussian) for every sublinear rank.
The formula also permits [decaying amplitudes](#amplitude), giving corrections tending to zero in operator norm.
A development agent for Yin obtained the fixed-amplitude argument on 27 December 2026 UTC.

Write \(J_k(Z)\) for the sum of the \(k\) largest \(\log^+\) singular values of \(Z\), padded with zeros, with \(\log^+0=0\).
Use the [reference hypotheses (6)](Yin_C_F0827_v1.md#reference), namely almost sure weak convergence of \(A_n\) to \(\mu\) in the sense of eigenvalue probabilities and, for every \(h=o(n)\) on that path,
\[
                 \frac{J_h((zI-A_n)^{-1})}{N}\longrightarrow0
                      \qquad\text{in local area measure}.              \tag{6}
\]
The two-level condition (4) for a function \(L(z)\) varying with size means
\[
           L(z)-L(w)\longrightarrow U_\mu(z)-U_\mu(w)
\]
in product area measure on every disk squared, as in the [projective test](Yin_C_F0827_v1.md#transfer).
Use \(U_\mu(z)=\int\log|z-y|\,d\mu(y)\).
In the [weighted realization (7)](Yin_C_F0827_v1.md#realization), write \(\pi=\pi_{\ker L_0^*}\) for the kernel projection from an order \(qn\) nested expression \(L_0\) with injective free evaluation.
Its rank is \(k=o(n)\) almost surely.

<a id="argument"></a>
<a id="gaussian"></a>
## Independent Gaussian matrices on both sides of the kernel

In (7) now write \(F_n\) in place of \(A_n\), allowing any fixed nested expression on the original letters.
Take \(X=G,\ Y=H^*\) where \(G,H\) are independent \(N\)-by-\(qn\) matrices of independent centered circular complex Gaussians of second absolute moment \(1/n\), independent of the original data within each size.
Each \(n\)-square block is a linear combination \((W'+\mathrm i W'')/\sqrt 2\) of two new independent normalized GUE letters, with a separate pair per block and per matrix.
Indeed at two reflected positions the complex covariance and pseudocovariance vanish by the two equal variances and circular upper entries, and diagonal entries use independent real Gaussians.
The additional letters meet both qualitative hypotheses.
In particular the correction
\[
                        F_n+uG\pi H^*                                 \tag{8}
\]
is an actual fixed weighted Moore–Penrose expression for \(u=t/(1+t)\) at each fixed \(t>0\).

For every fixed \(u\ne0\), including arbitrary complex values in (8), the criterion for almost sure weak Brown convergence is (4) for the function
\[
 L_{n,k}(z)=\frac{\log|\det(zI-F_n)|+
                      J_k((zI-F_n)^{-1})}{N}.                         \tag{9}
\]
The Brown probability here is that of \(F(s)\).
The criterion uses no series condition on \(k\).
Indeed condition on the original data and write \(\pi=UU^*\) with \(U\) isometric.
Then \(GU,HU\) are independent Gaussian lists of width \(k\) with the same entry variances.
At a fixed level outside the finite spectrum the determinant ratio for (8) over the original equals
\[
             \det(I_k-u(HU)^*(zI-F_n)^{-1}GU).
\]
Apply [the one-step Gaussian determinant estimate](Yin_C_F0627_v1.md#gaussian) with \(Z=-u(zI-F_n)^{-1}\).
Except with conditional probability \(O(n^{-12})\) the log modulus differs from \(J_k(Z)\) by at most \(C(k\log(e n/k)+\log n)\) for \(1\le k\le n\).
At \(k=0\) the error is zero and \(k>n\) occurs only finitely often almost surely.
The change from \(J_k(Z)\) to the numerator correction in (9) costs at most \(k|\log|u||\).
The normalized errors vanish for every \(k=o(n)\).
Fubini on each fixed disk and Markov's inequality at area \(n^{-2}\) give summable failure probabilities for the area comparison.
Thus the potential of (8) differs from (9) by a quantity tending to zero in local area measure almost surely.
The same [two-level argument](Yin_C_F0510_v1.md#centering) proves the criterion, and the weak conclusion entails the centered local, mean and centered moment conclusions of (7).

<a id="same-rank"></a>
### A correction of the same rank as an arbitrary error

Suppose \(F_n=A_n+\Delta_n\), with a reference \(A_n\) satisfying (6) and weak convergence as above, and \(\operatorname{rank}\Delta_n\le k=o(n)\) eventually almost surely.
Assume the reference is a fixed nested expression with the same free value.
There is no norm hypothesis on \(\Delta_n\).
Then (8) converges weakly almost surely at every fixed \(u\ne0\), however slowly \(k/n\) tends to zero.
In particular one can take
\[
              F_n=A_n+X_0\pi Y_0
\]
with arbitrary fixed compatible nested \(X_0,Y_0\) on the original letters.
For affine \(X_0,Y_0,L_0\) and a single affine reference this uses one copy of the displayed extra denominator in (7) at weight one with multiplier \(2X_0\), and another copy at the actual weight with the independent Gaussian matrices.
Both copies may use the very same \(L_0\).
No extra kernel sites or lower bound on their number are needed.

To prove this, decompose (9) into the full positive singular log sum of \(zI-F_n\) and minus the negative singular log sum after dropping the \(k\) smallest singular values, all divided by \(N\).
Write the latter nonnegative sum as \(D_{n,k}(F_n,z)\), including the normalization.
For \(2k\le N\) rank interlacing gives
\[
             D_{n,2k}(A_n,z)\le D_{n,k}(F_n,z)
                                      \le D_{n,0}(A_n,z).
\]
Indeed each increasing singular value at index \(i>k\) lies between the reference values at \(i-k\) and \(i+k\), omitting the upper bound when \(i+k>N\).
This follows from the minimum-maximum principle by intersecting the test spaces with \(\ker\Delta_n\).
The difference of the outer sums tends to zero in local area by (6).

For a matrix \(T\) put \(P_n(T,z)=N^{-1}\sum_i\log^+s_i(zI-T)\).
On a disk \(|z|\le R\) replace each positive log by its minimum with \(\log M\), \(M>1\).
The omitted function \(\log^+(x/M)\) is \(1/M\)-Lipschitz and individual singular values change by at most \(|z|\) between \(0\) and \(z\).
The replacement therefore costs at most \(R/M\) in \(P_n(T,z)-P_n(T,0)\), irrespective of any large entries.
By rank interlacing each truncated sum for \(F_n\) differs from that for \(A_n\) by at most \(k\log M/N\).
First taking \(n\) large and then \(M\) large proves uniform convergence to zero of the difference of these centered positive terms.
Together the two comparisons show that (9) differs from the reference potential by \(P_n(F_n,0)-P_n(A_n,0)+o(1)\) in local area.
The scalar disappears in the two-level test.

<a id="floor"></a>
### A sufficient rank for every fixed nested reference

Fix instead any \(F_n\) of the stated nested kind and any qualitative one-size laws for its letters.
There exists a deterministic sequence \(d_n=o(n)\), depending only on these data, such that (8) has the almost sure conclusion at every fixed \(u\ne0\) whenever \(d_n\le k=o(n)\) eventually almost surely under every coupling.
The [prescribed kernel construction](Yin_C_F0827_v1.md#realization) on an additional independent letter realizes these ranks with fixed coefficients by taking \(k_n=d_n\) for all large sizes.
It can use any larger prescribed sublinear ranks as well.
This gives a full-sequence regularization of every such expression by changing the output only on a sublinear-dimensional range.

Write \(\sigma_z\) for the free singular probability of \(zI-F(s)\) and put
\[
      P(z)=\int\log^+ x\,d\sigma_z(x),\qquad
      D(z)=\int\log^- x\,d\sigma_z(x).
\]
By [the nested singular result](Yin_C_F0477_v1.md#arrays) there is weak convergence of the corresponding finite probabilities for almost every level on almost every path, and also at zero.
The free positive log moment at zero is finite.
For the positive terms truncated at \(\log M\) the same comparison with \(z=0\) as above costs at most \(|z|\) before passing to the weak limit, so \(P(z)\le P(0)+|z|\) almost everywhere.
Comparing two truncations above \(M\) costs at most \(|z|/M\) in the centered difference by the same Lipschitz bound.
Passing to the limit at fixed truncations, then removing them, gives
\[
               P_n(F_n,z)-P_n(F_n,0)\rightarrow P(z)-P(0)
\]
locally in area almost surely.
The Brown identity \(P(z)-D(z)=U_\mu(z)\) and local integrability of the Brown potential imply local integrability of \(D\).

For fixed positive integer \(j\) use the bounded continuous function \(f_j(x)=\min(j,\log^- x)\), extended at zero by \(j\).
Its normalized sums \(B_{n,j}(z)\) over the singular values of \(zI-F_n\) converge almost surely in local \(L^1\) to \(B_j(z)=\int f_j\,d\sigma_z\) by bounded convergence.
This holds under independence across sizes, so for each fixed \(j\) the probabilities of
\[
                 \|B_{n,j}-B_j\|_{L^1(D_j)}>1/j
\]
are summable by the second Borel–Cantelli lemma, with \(D_j\) the disk of radius \(j\).
Choose strictly increasing deterministic \(n_j\) with each corresponding tail sum below \(2^{-j}\).
Set \(j_n=j\) on \(n_j\le n<n_{j+1}\) and ignore the finite initial segment.
By the first Borel–Cantelli lemma for any coupling and monotone convergence of \(B_j\) to \(D\), we have \(B_{n,j_n}\rightarrow D\) in local \(L^1\) almost surely.

Take \(d_n=\lceil N/\sqrt{j_n}\rceil\).
The fraction of singular values below \(e^{-j_n}\) is at most \(B_{n,j_n}(z)/j_n\).
Hence on any fixed disk the area where their number exceeds \(d_n\) is bounded by the disk integral of \(B_{n,j_n}\) divided by \(\sqrt{j_n}\), tending to zero almost surely.
Outside this area \(D_{n,k}(F_n,z)\le B_{n,j_n}(z)\) for \(k\ge d_n\).
At every fixed \(j\) we also have \(D_{n,k}(F_n,z)\ge B_{n,j}(z)-jk/N\).
These bounds prove \(D_{n,k}(F_n,z)\rightarrow D(z)\) in local area measure by letting \(j\) increase after \(n\).
Thus \(L_{n,k}(z)-P_n(F_n,0)\) tends in that mode to \(U_\mu(z)-P(0)\), proving the claim by (9).

The degree obstruction in the scalar comparison arises from many factors sharing one random parameter.
The two independent Gaussian lists allow the [negative moment argument](Yin_C_F0627_v1.md#gaussian) to test individual rows and columns at a total cost of order \(k\log(e n/k)\).
The formula (9) still leaves a possible logarithmic loss when the correction is absent or smaller than the singular directions that need removal.
In particular this argument gives no almost sure conclusion for an arbitrary unmodified \(F_n\) on the singular sizes.

<a id="amplitude"></a>
## Corrections that vanish in norm

In the comparison (9) allow arbitrary \(F_n,\pi\) measured before drawing the independent Gaussian lists, with \(k=o(n)\) almost surely.
No expression assumption is needed for that comparison, only a specified target probability of finite positive logarithmic moment.
For \(0<|u_n|\le 1\) measurable before these draws, let \(b_n=\log(1/|u_n|)\).
The proof gives directly, almost surely in local area measure,
\[
 U_{\nu_n}(z)=
  \frac1N\left(\log|\det(zI-F_n)|
      +\sum_{j=1}^k(\log^-s_j^\uparrow(zI-F_n)-b_n)^+\right)+o(1),    \tag{10}
\]
where \(\nu_n\) is the eigenvalue probability in (8) with this amplitude and the singular values are in increasing order.
Indeed use \(J_k(-u_n(zI-F_n)^{-1})\) before replacing the prefactor in the one-step estimate.
Thus \(k b_n=o(n)\) preserves (9), for instance with \(b_n=\sqrt{n/(k+1)}\).
For this choice the operator norm of the added term tends to zero almost surely since both Gaussian matrices are bounded in norm eventually by the net estimate in the same proof.
This use of variable amplitudes is a separate size-dependent regularization.

There is also a fixed expression with this conclusion, using just one more \(qn\)-square matrix \(Z\) of independent centered circular Gaussian entries of variance \(1/n\), independent of the other data within each size.
It can be made from new GUE letters as for \(G,H\).
Use
\[
                        F_n+G\pi Z\pi H^*.                             \tag{11}
\]
For the kernel projection above this is a fixed nested expression with the same free value.
It is even a single affine realization when \(F_n\) has such a realization and \(L_0\) is affine.
Indeed add in direct sum the denominator, input and output blocks
\[
     \begin{pmatrix}
      L_0&I&0&0\\0&L_0^*&0&0\\0&-Z&L_0&I\\0&0&0&L_0^*
      \end{pmatrix},\qquad
   \operatorname{col}(H^*,0,0,0),\qquad [\,0\ \ 0\ \ 0\ \ -G\,].
\]
The two equations \(L_0r+v=b\), \(L_0^*v=0\) have a solution for every \(b\) and force \(v=\pi b\).
The second pair uses \(Zv\) as right side and forces the fourth unknown to be \(\pi Z\pi b\).
This gives (11) also with the minimum-norm convention.
The added triangular denominator is injective at the free tuple.

Conditionally on the original data \(Z_0=U^*ZU\) is a \(k\)-square matrix of independent circular entries of variance \(1/n\).
Almost surely eventually,
\[
     \|Z_0\|\le C\sqrt{(k+\log n)/n}=o(1),\qquad
               J_k(Z_0^{-1})\le C(k\log(e n/k)+\log n)=o(n)            \tag{12}
\]
on \(1\le k\le n\).
The norm bound uses two \(1/4\)-nets of at most \(9^{2k}\) points each and tail \(\exp(-ns^2)\) for any unit scalar pairing at threshold \(s\).
The log bound follows from the centered square Gaussian negative moment in the proof of (9), Markov at failure probability \(n^{-12}\), and \(J_k(Z_0^{-1})=-\log|\det Z_0|\) when \(\|Z_0\|\le1\).
In particular (11) differs from \(F_n\) by a matrix tending to zero in norm.

To see that (9) still applies, condition further on \(Z_0\) on the good sizes.
By unitary invariance its ordered singular values \(d_i\) can be used as weights on the independent rank-one summands of \(G\pi Z\pi H^*\).
They lie in \((0,1]\) and \(\sum_i\log d_i=-J_k(Z_0^{-1})\).
For \(T=(zI-F_n)^{-1}\) the upper bound on the log determinant ratio is
\[
                            J_k(T)+O(k)
\]
except with exponentially small failure, by the two Gaussian norm bounds and \(s_i^\downarrow(BTC)\le\|B\|\|C\|s_i^\downarrow(T)\) for the matrices on either side.
Indeed each factor in the determinant bound for the \(k\)-square identity plus the product is at most \(1+C's_i^\downarrow(T)\).

For the lower bound repeat the [phase extraction](Yin_C_F0627_v1.md#gaussian) in its one-step form.
In singular coordinates of \(T\), take \(a\le k\) giving the maximizing exterior power of \(T\).
Extract the phases of the first \(a\) column pairs by multiplying the columns of the first Gaussian list by independent phases and requiring degree one for the first \(a\) and zero for the others.
Then extract degree one on the first \(a\) rows of that list and of the conjugate of the other list by independent phases.
The determinant is affine in each phase since a single change has rank at most one.
The coefficient from Cauchy–Binet has modulus
\[
           e^{J_k(T)}\left(\prod_{i=1}^a d_i\right)
                                   |\det G_a|\,|\det H_a|,
\]
where the two \(a\)-square submatrices have independent centered circular entries of variance \(1/n\).
The only change in the logarithmic lower bound of the phase proof is a loss of at most \(J_k(Z_0^{-1})\) before the \(O(k\log(e n/k)+\log n)\) error at failure probability \(O(n^{-12})\).
The missing case \(a=0\) uses the constant term.
Applying (12) and the disk argument proves the same comparison with (9).
Thus (11) gives both sufficient conclusions with a vanishing correction of rank \(k\) eventually almost surely, since the two rectangular lists have full column rank and \(Z_0\) is invertible when \(k\le n\).
No limit for the original uncorrected matrix is inferred from norm closeness.

## Current assessment

[Selected decision](#decision-gaussian-rank-reviewed)

## Assessment history

### Decision gaussian-rank-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:18 |
| status | open |
| reason | The criterion, sufficient ranks and norm-vanishing regularizations await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Gaussian corrections](#statement) | A two-level criterion at arbitrary sublinear rank, two sufficient choices, and vanishing corrections. |
| argument | [Conditional comparison](#argument) | Gaussian lists, the logarithm in (9) and the probability and area quantifiers. |
| argument | [Rank comparison](#same-rank) | Arbitrary errors of at most the prescribed rank relative to a qualifying reference. |
| argument | [Sufficient rank](#floor) | A deterministic sublinear sequence for each original expression and sequence of laws. |
| argument | [Vanishing corrections](#amplitude) | The exact clipped comparison (10), an extra compressed Gaussian and a fixed expression for (11). |
| dependency | [qualitative setting](Yin_C_F0827_v1.md#statement) | Conventions and scope for independent arrays. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularization at singular sizes. |
| dependency | [nested result](Yin_C_F0799_v1.md#statement) | Uncorrected limit in probability and free positive log moment. |
| dependency | [reference hypotheses (6)](Yin_C_F0827_v1.md#reference) | Resolvent hypothesis, with normal and polynomial cases. |
| dependency | [projective test](Yin_C_F0827_v1.md#transfer) | Notation for the comparison of potentials at two levels. |
| dependency | [prescribed kernel construction](Yin_C_F0827_v1.md#realization) | Fixed realization and construction of any sublinear kernel rank. |
| dependency | [phase extraction](Yin_C_F0627_v1.md#gaussian) | Conditional determinant comparison, square Gaussian negative moment, phase extraction and operator bounds. |
| dependency | [two-level argument](Yin_C_F0510_v1.md#centering) | Removing the level-independent scalar and recovering the spectral measure. |
| dependency | [the nested singular result](Yin_C_F0477_v1.md#arrays) | Weak singular laws, ranks and finite positive free log moment. |

### Decision gaussian-rank-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T21:25 |
| status | proved |
| reason | The independent review verifies the Gaussian comparisons, rank bounds and both forms of vanishing regularization. The measurable version uses orthogonal projections and fresh Gaussian lists conditionally independent given the original data and amplitude at that size. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Gaussian corrections](#statement) | A two-level criterion at arbitrary sublinear rank, two sufficient choices, and vanishing corrections. |
| argument | [Conditional comparison](#argument) | Gaussian lists, the logarithm in (9) and the probability and area quantifiers. |
| argument | [Rank comparison](#same-rank) | Arbitrary errors of at most the prescribed rank relative to a qualifying reference. |
| argument | [Sufficient rank](#floor) | A deterministic sublinear sequence for each original expression and sequence of laws. |
| argument | [Vanishing corrections](#amplitude) | The exact clipped comparison (10), an extra compressed Gaussian and a fixed expression for (11). |
| dependency | [qualitative setting](Yin_C_F0827_v1.md#statement) | Conventions and scope for independent arrays. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Regularization at singular sizes. |
| dependency | [nested result](Yin_C_F0799_v1.md#statement) | Uncorrected limit in probability and free positive log moment. |
| dependency | [reference hypotheses (6)](Yin_C_F0827_v1.md#reference) | Resolvent hypothesis, with normal and polynomial cases. |
| dependency | [projective test](Yin_C_F0827_v1.md#transfer) | Notation for the comparison of potentials at two levels. |
| dependency | [prescribed kernel construction](Yin_C_F0827_v1.md#realization) | Fixed realization and construction of any sublinear kernel rank. |
| dependency | [phase extraction](Yin_C_F0627_v1.md#gaussian) | Conditional determinant comparison, square Gaussian negative moment, phase extraction and operator bounds. |
| dependency | [two-level argument](Yin_C_F0510_v1.md#centering) | Removing the level-independent scalar and recovering the spectral measure. |
| dependency | [the nested singular result](Yin_C_F0477_v1.md#arrays) | Weak singular laws, ranks and finite positive free log moment. |
| review | [Independent review](../audits/reviews/Yin_R_F0832_v1.md#finding) | Independent review of Gaussian corrections at sufficient ranks and fixed realizations tending to zero in norm. |
