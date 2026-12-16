---
author: Yin
---

# Localizing singularity and determinant losses to the exposed sites

<a id="statement"></a>
## Strict pencils with a sparse directional component

Use [the ordinary matrix hypotheses and direction tests](Yin_C_F0515_v1.md#statement) for a strictly expanding tuple of size \(q\), with at least one active noise coefficient.
Write \(M\) for the full pencil of size \(qn\), \(b=\log n\), \(h=\lceil400q^2 b\rceil\).
Use \(T\) from the [ordinary site construction](Yin_C_F0502_v1.md#statement), \(O=T^c,\ t=q|T|\), placing \(T\) first.
Write
\[
     M=\begin{pmatrix}H&U\\ V&D\end{pmatrix},\qquad
     M_*=\begin{pmatrix}H&U\\ V&0\end{pmatrix},\qquad
     C_T=\begin{pmatrix}H\\ V\end{pmatrix},\qquad R_T=(H\ \ U).
\]
Define the nonnegative number \(B_T\) at each evaluation by
\[
 B_T^2=
 \sum_{\substack{I,J\supseteq [t]\\ |I|=|J|\le 2t}}
                   |\det (M_*)_{I,J}|^2
    =\det\begin{pmatrix}H&UU^*\\ -V^*V&H^*\end{pmatrix}.                \tag{1}
\]
Use empty determinant one.
Thus this test uses only the exposed entries touching \(T\), after selecting the sites.
Over the field, \(B_T>0\) means at least one of its minors in the sum is nonzero over the field.
Write \(l\) for the [free normalized log determinant](Yin_C_F0509_v1.md#statement) of the strict pencil.
Use invertibility and rank over that field, or over \(\mathbb C\) for a numerical tuple.

Almost surely the following hold.

* Eventually \(M\) is invertible if and only if \(B_T>0\), equivalently if and only if \(C_T,R_T\) both have rank \(t\).
  No growth restriction on \(a_n\) is needed.
* On invertible sizes, away from a fixed finite base set, on every compact region of regular evaluations up to sets of area tending to zero, eventually
\[
                     \log^+\|(M^{-1})_{O,O}\|\le 5b^4+3a_n .           \tag{2}
\]
  The bound holds for the numerical case without exceptions in the unused parameter.
* If \(a_n=o(n)\), on invertible sizes there exist real numbers \(c_n\) such that
\[
                 \frac1n\log|\det M|-c_n\longrightarrow q l .          \tag{3}
\]
  If \(a_n=o(n/b)\), one has the more precise limit
\[
                   \frac1n\log\frac{|\det M|}{B_T}
                                           \longrightarrow q l .       \tag{4}
\]
  In both displays convergence is in every finite \(L^v_{\rm loc}\), \(1\le v<\infty\), of the maximum absolute error over sheets, or ordinary convergence for numerical data.
  Use the same scalar \(c_n\) at all levels on all sheets.
  The assertions concern the indicated sizes on the path even when their probabilities are small.

For a numerical tuple, if \(a_n=o(n/b)\) and additionally
\[
                    n^{-1}\sum_i\log^+|W_{j,ii}|\to0
                                 \quad\text{in each color},             \tag{5}
\]
then on that path convergence of \(n^{-1}\log|\det M|\) to \(q l\) along any subsequence is equivalent to
\[
      \frac1n\log\det(C_T^* C_T)\to0,\qquad
      \frac1n\log\det(R_T R_T^*)\to0                                    \tag{6}
\]
along the same subsequence, including the full sequence.
Here \(\log 0=-\infty\).
This is a criterion for the [fixed determinant problem](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions).
Condition (5) is not required for (1)–(4).

<a id="exposed"></a>
## An identity for the exposed rows and columns

First let \(H\) be invertible.
A minor in (1) with \(r\) additional rows and columns equals \(\det H\) times the corresponding minor of \(-VH^{-1}U\).
For \(r>t\) all such minors vanish.
Summing squared moduli gives
\[
 B_T^2=|\det H|^2
            \det(I+U^* H^{-*} V^* V H^{-1}U)
\]
by the singular value computation for exterior powers, where \(H^{-*}=(H^{-1})^*\).
Taking the Schur complement in the determinant in (1) proves the identity by \(\det(I+AB)=\det(I+BA)\), obtained by eliminating either diagonal identity of the corresponding two-by-two block matrix.
Continuity gives (1) for all \(H\).

In the kernel of the matrix on the right in (1) one has \(Hx=-UU^*y,\ H^*y=V^*Vx\).
Thus \(y^*Hx\) is both \(-\|U^*y\|^2\) and \(\|Vx\|^2\).
This kernel is exactly \(\ker C_T\oplus\ker R_T^*\).
It follows that \(B_T>0\) is equivalent to the two rank conditions.
The equivalence over the field follows by evaluation away from the zeros and poles of the finitely many nonzero minors at each size.
Both ranks are necessary for invertibility of \(M\).

<a id="regularize"></a>
## Passing through a singular \(H\) or \(M\)

Write \(F(M)\) for the square root of the sum of squared moduli of **all** minors of \(M\) containing the \(t\) prescribed coordinates on both sides.
There is no size cutoff here.
Then \(F(M_*)=B_T\), since minors with more than \(t\) additional rows vanish by rank.
The zero set of \(F\) is unchanged by adding the ordinary block \(D\).
Indeed, in a single entry change every affected minor changes by a multiple of a smaller prescribed minor.
For invertible \(M\), use the [complementary minor identity in (3)](Yin_C_F0508_v1.md#variation) to write
\[
              \frac{F(M)}{|\det M|}
               =\det(I+\mathcal B^*\mathcal B)^{1/2},
                 \qquad \mathcal B=(M^{-1})_{O,O}.                      \tag{7}
\]
The statements can be used for \(2t\le qn\), which holds eventually almost surely.

Replace \(H\) alone by \(H'=H+\delta_n I_t\), writing \(M'\) for the changed matrix.
As in the [small auxiliary change](Yin_C_F0509_v1.md#ordinary), take deterministic \(0<\delta_n<1/n\) ensuring almost surely \(H'\) is invertible over the field, and \(M'\) is also whenever \(M\) is.
Further require that almost surely eventually except on area at most \(1/n\) on the disk of radius \(n\), on every sheet, the following tests hold at regular evaluations outside null sets.
Use \(D_n=4b^4+3a_n\).

1. On invertible sizes for \(M\),
   \(\|(M'^{-1})_{O,O}-\mathcal B\|\le1\).
2. On sizes where \(M\) is singular but \(B_T>0\),
\[
                |\det M'|<e^{-2qn(1+D_n)}F(M') .                        \tag{8}
\]

For clarity, field invertibility of \(H'\) fails for only finitely many changes on each sample by monicity, and that of \(M'\) on the indicated event in the first test likewise by its constant term.
Fubini excludes a null set of deterministic choices.
For the second test \(F(M)>0\) at almost every level on every sheet by the zero-set observation.
Hence at fixed \(n\) both tests hold at almost every such evaluation for all sufficiently small changes there by continuity, with undefined inverses in the first test counted as failures.
Use bounded convergence for the failing area and make the probability of exceeding \(1/n\) at most \(n^{-3}\).
The same construction for constant matrices uses just the probability of failure at that size.
All tests can use countable regular charts and measurable rank and area tests.

The correction \(K=V(H')^{-1}U\), set to zero where \(H'\) is singular, has the required range and adjoint range since the off-diagonal blocks between \(O,T\) come from the Hermitian inputs.
It is determined by the permitted revealed data.
The [least singular value bound](Yin_C_F0515_v1.md#statement) thus makes \(D-K\) invertible with inverse norm at most \(e^{D_n}\) eventually on the retained sets.
There \(M'\) is invertible away from null sets and \((M'^{-1})_{O,O}=(D-K)^{-1}\).
By (7) we have
\[
                     F(M')/|\det M'|\le e^{qn(1+D_n)} .
\]
A single regular chart of positive area now excludes (8) for all sufficiently large sizes, by intersection of the retained sets.
This also works directly for numerical matrices, using an unused regular parameter if needed.
This proves sufficiency of the two ranks.
The first test gives (2).

<a id="comparison"></a>
## Two scales of the comparison

Apply the [strict comparison (1)](Yin_C_F0509_v1.md#statement) on the invertible sizes.
First take the prescribed site spaces on both sides enlarged by its two level-independent spaces, and its fixed cutoff \(2r-1\).
The compressed inverse norm is no larger than the left side of (2) before taking \(\log^+\).
For \(a_n=o(n)\) the sum of this fixed number of positive inverse logs divided by \(n\) tends to zero in measure on every bounded disk, by compact exhaustion.
It tends to zero in all the asserted norms by the [exponential bounds (2)](Yin_C_F0508_v1.md#statement) and [convergence in area criterion](Yin_C_F0506_v1.md#limit).
Replacing the prescribed minor term by a scalar as in the strict comparison gives (3).

For \(a_n=o(n/b)\) take only the site spaces and cutoff \(h\).
The argument with (2) still makes the entire normalized sum negligible in all these norms.
The minor term here uses \(B(M)\) from the prescribed minor estimate.
It can be replaced by \(B_T\) since the [two-way comparison at order \(2t\)](Yin_C_F0508_v1.md#separation) gives
\[
  |\log B(M)-\log B_T|\le
   H_{2t}(P)+\log\left(\sum_{i=0}^{2t}\binom{qn}{i}\right),
   \quad P=0_t\oplus D,\quad H_j(P)=\sum_{i=1}^j\log(1+s_i^\downarrow(P)).
\]
The final term is \(o(n)\) by the binomial bound \(\binom{m}{i}\le(em/i)^i\) and \(t=o(n)\).
The first is \(o(n)\) uniformly on compact regular sets by the [positive singular log estimate](Yin_C_F0509_v1.md#ordinary-limit).
Both minor logs divided by \(n\) differ from real scalars by errors tending to zero in every asserted norm, by [the algebraic norm bound (1)](Yin_C_F0506_v1.md#statement) at degree \(O(1+t)\).
Thus the normalized replacement holds in those norms too, proving (4).

<a id="volumes"></a>
## The row and column volumes

Put \(c_T=\det(C_T^*C_T),\ r_T=\det(R_T R_T^*)\).
We prove the deterministic bounds
\[
 \frac{c_T r_T}
      {\det(I+U^*U)\prod_{i=1}^t\max(1,s_i(C_T)^2)}
  \ \le\ B_T^2\ \le\
    \min\{c_T\det(I+U^*U),\,r_T\det(I+V^*V)\}.                         \tag{9}
\]
Prove them first for invertible \(H\).
Write \(C_T=Q S\) with \(Q\) isometric, \(S=(C_T^* C_T)^{1/2}\), and denote by \(Q_0\) the first \(t\) rows.
For \(J=Q_0 Q_0^*\) we have
\[
      0<J\le I,\quad J^{-1}=I+H^{-*}V^*V H^{-1},\qquad
      B_T^2=c_T\det J\det(I+U^*(J^{-1}-I)U).
\]
For the upper bound increase the last positive semidefinite summand to \(U^*J^{-1}U\).
The product of the last two determinants then equals \(\det(J+UU^*)\le\det(I+UU^*)\).
Taking adjoints gives the other upper bound.
For the lower bound this increase costs a factor at most \(\det(I+U^*U)\).
Indeed \(\det(I+A+B)\le\det(I+A)\det(I+B)\) for positive semidefinite \(A,B\), by factoring out \(I+A\) and using \(B^{1/2}(I+A)^{-1}B^{1/2}\le B\).
These determinant monotonicities follow from eigenvalue monotonicity, or by conjugating by the inverse square root of the larger positive definite matrix.
Finally \((H\ \ U)=(Q_0\ \ U)\operatorname{diag}(S,I)\).
The squared norm of the top exterior power of the left side is \(r_T\), and that of the first factor on the right is \(\det(J+UU^*)\).
The squared norm of the same exterior power of the last factor is at most the product in the denominator of (9).
This proves the lower bound, and continuity extends (9).

Under (5), \(H_{2t}(M)=o(n)\) by the same positive singular log estimate with full diagonals.
Each rectangular submatrix has singular values bounded by those of \(M\) by compression.
Thus the logarithms of the explicit denominator factors and the additional determinant factors on the right of (9) are \(o(n)\), and \(\log^+c_T+\log^+r_T=o(n)\).
Consequently \(n^{-1}\log B_T\to0\) exactly under (6).
The rank equivalence and (4) finish the proof, also when singular sizes recur.

## Current assessment

[Selected decision](#decision-exterior-reviewed)

## Assessment history

### Decision exterior-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:54 |
| status | open |
| reason | An auxiliary principal change and the ratio of all prescribed minors to the determinant exclude any remaining singularity when both exposed ranks are full. Two comparison scales give the scalar and explicit offsets. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Singularity, offsets and volumes](#statement) | Strict numerical and algebraic statements with their two growth assumptions. |
| argument | [Exposed coordinates](#exposed) | Full proof starting with the small determinant and the rank test. |
| support | [Principal change](#regularize) | Choice, contradiction via all prescribed minors and transfer to invertible sizes. |
| support | [Two scales](#comparison) | Use of the two cutoffs, low minors and area convergence. |
| support | [Row and column volumes](#volumes) | Two-sided deterministic bounds and the vanishing criterion. |
| dependency | [The ordinary matrix hypotheses and direction tests](Yin_C_F0515_v1.md#statement) | Law hypotheses and inverse bound on the Schur complement. |
| dependency | [Ordinary site construction](Yin_C_F0502_v1.md#statement) | Site selection, allowed information and ranges. |
| dependency | [Free normalized log determinant](Yin_C_F0509_v1.md#statement) | Free normalizations and strict comparison with the two cutoffs. |
| support | [Fixed determinant problem](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Scope of the numerical criterion. |
| dependency | [Complementary minor identity in (3)](Yin_C_F0508_v1.md#variation) | Identity (3) for the sum over all orders. |
| dependency | [Small auxiliary change](Yin_C_F0509_v1.md#ordinary) | Auxiliary change method for existing inverses. |
| dependency | [Exponential bounds (2)](Yin_C_F0508_v1.md#statement) | Centered bounds for projected singular sums. |
| dependency | [Convergence in area criterion](Yin_C_F0506_v1.md#limit) | Upgrade from area convergence. |
| dependency | [Two-way comparison at order \(2t\)](Yin_C_F0508_v1.md#separation) | Replacing the low minor norm by the one without ordinary entries. |
| dependency | [Positive singular log estimate](Yin_C_F0509_v1.md#ordinary-limit) | Positive log estimates for restricted and full diagonals. |
| dependency | [The algebraic norm bound (1)](Yin_C_F0506_v1.md#statement) | Area norms for vectors of low minors. |

### Decision exterior-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-16T02:58 |
| status | proved |
| reason | The two exposed ranks decide eventual invertibility. Independent review verified the passage through singular principal blocks, both comparison scales and the lower and upper volume estimates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Singularity, offsets and volumes](#statement) | Strict numerical and algebraic statements with their two growth assumptions. |
| argument | [Exposed coordinates](#exposed) | Full proof starting with the small determinant and the rank test. |
| support | [Principal change](#regularize) | Choice, contradiction via all prescribed minors and transfer to invertible sizes. |
| support | [Two scales](#comparison) | Use of the two cutoffs, low minors and area convergence. |
| support | [Row and column volumes](#volumes) | Two-sided deterministic bounds and the vanishing criterion. |
| dependency | [The ordinary matrix hypotheses and direction tests](Yin_C_F0515_v1.md#statement) | Law hypotheses and inverse bound on the Schur complement. |
| dependency | [Ordinary site construction](Yin_C_F0502_v1.md#statement) | Site selection, allowed information and ranges. |
| dependency | [Free normalized log determinant](Yin_C_F0509_v1.md#statement) | Free normalizations and strict comparison with the two cutoffs. |
| support | [Fixed determinant problem](../tasks/Yin_T_F0013_v2.md#strengthened-conclusions) | Scope of the numerical criterion. |
| dependency | [Complementary minor identity in (3)](Yin_C_F0508_v1.md#variation) | Identity (3) for the sum over all orders. |
| dependency | [Small auxiliary change](Yin_C_F0509_v1.md#ordinary) | Auxiliary change method for existing inverses. |
| dependency | [Exponential bounds (2)](Yin_C_F0508_v1.md#statement) | Centered bounds for projected singular sums. |
| dependency | [Convergence in area criterion](Yin_C_F0506_v1.md#limit) | Upgrade from area convergence. |
| dependency | [Two-way comparison at order \(2t\)](Yin_C_F0508_v1.md#separation) | Replacing the low minor norm by the one without ordinary entries. |
| dependency | [Positive singular log estimate](Yin_C_F0509_v1.md#ordinary-limit) | Positive log estimates for restricted and full diagonals. |
| dependency | [The algebraic norm bound (1)](Yin_C_F0506_v1.md#statement) | Area norms for vectors of low minors. |
| review | [Independent review](../audits/reviews/Yin_R_F0520_v1.md#finding) | All conclusions for strict pencils, including the numerical vanishing criterion. |
