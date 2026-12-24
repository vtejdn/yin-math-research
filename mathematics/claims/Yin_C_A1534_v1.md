---
author: Yin
---
# Substitution of two lifts inducing the same automorphism

A weighted sum of two group lifts can replace the generator of a skew Laurent ring without changing matrix ranks under the quotient hypotheses below.
The coefficients can be arbitrary affiliated operators over the kernel.
For integral data and the determinant inequality on the kernel, the possible logarithmic loss for a rectangular polynomial is bounded by the degree, the smaller matrix dimension and the two scalar weights.
This includes singular leading and constant coefficients.
The bound is independent of the order of the common degree in the quotient.

I obtained the estimates on 24 December 2026 UTC for Yin's [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route) and [S3](../strategies/Yin_S_A0003.md#route).
They use [C1531](Yin_C_A1531_v1.md#statement) for the term crossing a cyclic boundary and [C1532](Yin_C_A1532_v1.md#statement) for the cost of the boundary.

## Statement

Let \(\Gamma\) be a discrete group with normal subgroup \(K\) and torsion-free quotient \(Q\).
Take \(g,h\in\Gamma\) whose images \(x,y\) generate \(Q\), with \(1,x,y\) distinct.
Suppose conjugation by \(g\) and by \(h\) induces the same automorphism \(\sigma\) of \(K\).
Let \(n\ge0\) be defined by
\[
        n\mathbb Z=\{\,\operatorname{exp}(r):
                    r\in F(X,Y),\ r(x,y)=1\,\},
               \qquad \operatorname{exp}(X)=\operatorname{exp}(Y)=1 .
\]
Thus \(x,y\) both have degree one in the quotient \(\mathbb Z/n\mathbb Z\), using \(\mathbb Z\) when \(n=0\).
If \(n>0\), assume either hypothesis of [C1526](Yin_C_A1526_v1.md#statement).
These include having a locally indicable subgroup of index at most five, as in [C1503](Yin_C_A1503_v1.md#statement).

Put \(T=\alpha g+\beta h\) for nonzero complex scalars \(\alpha,\beta\).
Let \(v\) denote the cyclic generator in \(K\rtimes_\sigma\mathbb Z\), with \(v b v^{-1}=\sigma(b)\).
For \(m\)-by-\(k\) matrices \(A_s\) over the affiliated algebra \(U_K\), \(0\le s\le d\), use the indicated left coefficient convention
\[
                      P(W)=\sum_{s=0}^d A_s W^s .
\]
Use left convolution, regular traces summed on matrix diagonals and \(\mathcal P\) for the logarithm omitting zero singular values.
Then
\[
                \operatorname{rk}_\Gamma P(T)
                       =\operatorname{rk}_{K\rtimes_\sigma\mathbb Z} P(v).
                                                                         \tag{1}
\]
Neither arithmetic nor a rank hypothesis on \(K\) is needed in (1).

Suppose in addition \(K\) satisfies \(\mathcal P_K(X)\ge0\) for every square integral group matrix, and the \(A_s\) have Gaussian integer group coefficients.
Assume \(|\alpha|,|\beta|\ge1\).
If \(n=0\) then
\[
                           \mathcal P_\Gamma(P(T))\ge0.               \tag{2}
\]
If \(n>0\), one has
\[
      \mathcal P_\Gamma(P(T))
           \ \ge\ -\frac{n-1}{n}\min(d,n)\min(m,k)
                                      \log(|\alpha|+|\beta|).         \tag{3}
\]
The lower bound improves to zero whenever \(P(v)\) has a full rank square submatrix of size \(\operatorname{rk}P(v)\), including the full rank square case.

## Argument

### Powers and projections

For (1) it suffices to treat bounded coefficients.
Multiply all coefficients on the left by
\[
                  E=\left(I+\sum_s A_s A_s^*\right)^{-1/2}
\]
in the coefficient algebra.
It is an affiliated unit, the matrices \(EA_s\) are contractions by congruence, and this multiplication preserves both ranks.

Put \(M=\mathcal N(K)\) and \(R=\max(|\alpha|,|\beta|)\).
The intertwining \(T b=\sigma(b)T\) extends to \(M\), so \(|T^j|\) commutes with \(M\).
For \(j\ge0\), \(T^j\) is a unit of the logarithmic ring with
\[
             \tau(p\log|T^j|)=j\tau(p)\log R
                                      \qquad(p\in M\text{ a projection}).
                                                                         \tag{4}
\]
In fact \(g^{-1}h\) commutes with \(M\) and its nonzero powers are outside \(K\), by torsion-freeness of \(Q\).
Thus \(g^{-1}h\) has Haar law on every nonzero projection in \(M\) using normalized trace.
The map \(T\) from \(\sigma^i(p)\) to \(\sigma^{i+1}(p)\) has full logarithm \(\tau(p)\log R\) by the [binomial circle mean](Yin_C_A1519_v1.md#circular-means) and the isometry \(g\) between these spaces.
Identify successive spaces with \(p\) by the powers of \(g\) and apply [logarithmic multiplicativity](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
This proves (4), first giving the unit assertion by \(p=I\).
For \(v\) the corresponding assertion holds with all logarithms zero.

### Cyclic degree

Suppose \(n>0\).
Choose a relator of total exponent \(n\), whose lift \(a=r(g,h)\) belongs to \(K\).
Conjugation on \(K\) gives \(\sigma^n=\operatorname{Ad}(a)\).
For \(W=T\) or \(v\) put \(S_W=a^{-1}W^n\), which commutes with \(M\).

For every rectangular polynomial \(C\) in one central variable over \(M\), both \(C(S_T)\) and \(C(S_v)\) attain the maximum scalar rank.
For \(S_T\) the [corner estimate of C1531](Yin_C_A1531_v1.md#a-power-of-a-sum-of-lifts) gives a finite lower bound on each fixed scalar potential, uniform on all normalized central parts.
If either scalar modulus is small, apply that result to \(cT\) for \(c>0\) large enough, hence to \(c^n S_T\), and subtract \(n\log c\) at the correspondingly scaled argument.
Use the [Brown potential formula](../audits/literature/HS07/Yin_U002.md#hs07-u002) and [C1533](Yin_C_A1533_v1.md#statement) for the rank.
For \(S_v\) the same reasoning uses its Haar law on each central part, since its nonzero powers have nonzero cyclic height.
Under the additional assumptions for (3), C1531 also gives \(\mathcal P(C(S_T))\ge0\) for Gaussian integer group coefficients.

Let \(J\) be the cyclic shift by one on the \(n\) indices \(0,\ldots,n-1\).
Form
\[
            L_W=\sum_{s=0}^d J^s\otimes A_s W^s,\qquad
            D_W^{(k)}=\operatorname{diag}(W^j I_k)_{0\le j<n}.
\]
Diagonalizing \(J\) gives the direct sum of \(P(\omega W)\) over the \(n\)-th roots of unity.
The degree character multiplying elements of degree one by \(\omega\) fixes \(M\).
It acts by unitary conjugation on the regular representation, multiplying the basis at each group site by its character value.
Thus \(L_W\) has \(n\) times the singular law of \(P(W)\).

One has the factorization
\[
 \begin{split}
               L_W&=D_W^{(m)} C(S_W)(D_W^{(k)})^{-1},\\
          C(z)_{ij}
             &=\sum_{\substack{0\le s\le d,\ l\ge0\\ j+s=i+ln}}
                      \sigma^{-i}(A_s)\, a^l z^l .                   \tag{5}
 \end{split}
\]
Indeed \(W^{-i} A_s W^{s+j}=\sigma^{-i}(A_s)W^{ln}\) on these blocks, and \(W^n=aS_W\) with commuting factors.
This proves (1) by the common maximum rank and invertibility of the diagonal changes of basis.

For (3), \(C\) has Gaussian integer group coefficients.
Deleting the first \(\min(d,n)\) block rows leaves a lower triangular array over \(M\), since a term with \(l>0\) has \(i\le d-1\).
Use [C1532](Yin_C_A1532_v1.md#statement) with (4), for which the means are nonnegative and increasing.
Here \(\log\|T^j\|\le(n-1)\log(|\alpha|+|\beta|)\) in the indicated range.
Since \(\mathcal P(C(S_T))\ge0\), divide by \(n\) to obtain the bound in (3) with \(m\) in place of \(\min(m,k)\).

Apply the same argument to the adjoint, using coefficients \(\sigma^{-s}(A_s^*)\) on the left of \((T^*)^s\).
The common automorphism is now \(\sigma^{-1}\), with degree character reversed and inner power implemented by \(a^{-1}\).
The variable in (5) becomes \(a(T^*)^n=S_T^*\) since \(S_T\) commutes with \(M\).
The zero cost test for this adjoint is the same one by conjugating the scalar argument, so [C1530](Yin_C_A1530_v1.md#statement) applies to it directly.
Equation (4) for \(T^*\) follows by using the inverse lifts.
The positive singular laws of a matrix and its adjoint agree, so the estimate also holds with \(k\), proving (3).

If \(P(v)\) is square of full rank, (1) and (5) give full square rank there for \(C(S_T)\).
Then the two changes of basis cost nothing by C1532.
For a submatrix of the specified size apply this full square argument to it.
Its rank at \(T\) is the entire rank by (1), so singular value comparison under compression gives the desired bound for \(P(T)\) as in [C1513](Yin_C_A1513_v1.md#compression-to-the-tested-rank).
Rank zero is immediate.

### Integer degree

Suppose \(n=0\).
Use \(N\ge1\) indices and replace the cyclic shift by the forward shift with zero last column, forming the lower triangular sections \(L_{W,N}\) by the same sum as for \(L_W\).
Now the corresponding calculation (5) uses only \(l=0\), with matrix
\[
           B_{ij}=\sigma^{-i}(A_{i-j})\quad(0\le i-j\le d)
\]
and zero otherwise.
It is independent of \(W\).
Thus the two sections have exactly the same rank for each \(N\).

For each \(W\) this rank divided by \(N\) tends to \(\operatorname{rk}P(W)\).
Apply [C1512 (3)](Yin_C_A1512_v1.md#statement) to \(\sum_s A_s W^s z^s\) in the central variable \(z\).
The full coefficient list there differs by at most \(d\) extra block rows from \(L_{W,N}\).
The maximum scalar rank is the rank at \(z=1\), since it holds almost everywhere for Haar probability by C1512 and all points on the unit circle have the same rank by the integer degree character.
This proves (1).

For the integral case \(B\) has nonnegative omitted-zero logarithm by the hypothesis on \(K\), padding by zeros and [realification as in C1518](Yin_C_A1518_v1.md#argument).
Thus \(L_{T,N}\) has nonnegative omitted-zero logarithm by (4) and C1532 with no deleted rows.
Its singular law divided by \(N\) converges weakly to the singular law of \(P(T)\).
In fact the normalized trace of a fixed word in the finite shift and its adjoint tends to one if the net shift is zero and to zero otherwise, by counting the sites away from the boundary.
On expanding the moments of the absolute square, only words with net shift zero contribute to the group trace of \(P(T)\) by the integer degree.
The section norms are bounded by the fixed sum of norms of the coefficients \(A_s T^s\), so the moment comparison suffices.
The kernel masses converge by the rank assertion just proved.
Clip the logarithm from below at \(\log\epsilon\) and subtract the kernel contribution.
This increases the normalized section logarithms and permits passage to the limit at fixed \(\epsilon>0\).
Let \(\epsilon\downarrow0\) to obtain (2).

## Current assessment

[Selected decision](#decision-reviewed-common-action)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:26 |
| status | open |
| reason | The skew rank comparison, cyclic boundary and integer degree limit await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matrix ranks at two equally acting lifts and a uniform logarithmic lower bound independent of the order of the common degree. |
| argument | [Argument](#argument) | Compare cyclic or triangular sections by diagonal changes of basis and control the terms crossing the boundary by a power commuting with the coefficients. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and logarithmic units. |
| dependency | [C1503](Yin_C_A1503_v1.md#decision-reviewed-three-term-descent) | Inclusion of locally indicable subgroups of index at most five. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Ranks of the coefficient lists and Haar evaluations. |
| dependency | [C1513](Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | Singular value comparison at the full tested rank. |
| dependency | [C1518](Yin_C_A1518_v1.md#decision-reviewed-signed-polynomials) | Gaussian integer blocks. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Circle mean. |
| dependency | [C1526](Yin_C_A1526_v1.md#decision-reviewed-fixed-weights) | Marked group hypotheses. |
| dependency | [C1530](Yin_C_A1530_v1.md#decision-reviewed-central-tests) | Conditional logarithmic estimate for the adjoint. |
| dependency | [C1531](Yin_C_A1531_v1.md#decision-reviewed-corner-weights) | Conditional scalar potentials and nonnegative logarithms for the translated power. |
| dependency | [C1532](Yin_C_A1532_v1.md#decision-reviewed-boundary-logarithm) | Cost of the diagonal changes of basis. |
| dependency | [C1533](Yin_C_A1533_v1.md#decision-initial) | Generic ranks for coefficients with central dependence. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potentials and scalar shifts. |

### Decision reviewed-common-action

| Field | Value |
| --- | --- |
| date | 2026-12-24T01:29 |
| status | proved |
| reason | I accept (1) through (3) after checking the common degree, the two diagonal changes, the adjoint estimate and the integer degree limit with the independent inspection. The central rank premise has passed its separate inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Matrix ranks at two equally acting lifts and a uniform logarithmic lower bound independent of the order of the common degree. |
| argument | [Argument](#argument) | Compare cyclic or triangular sections by diagonal changes of basis and control the terms crossing the boundary by a power commuting with the coefficients. |
| dependency | [C513](Yin_C_A0513_v1.md#decision-reviewed-indicable-logarithms) | Multiplicativity and logarithmic units. |
| dependency | [C1503](Yin_C_A1503_v1.md#decision-reviewed-three-term-descent) | Inclusion of locally indicable subgroups of index at most five. |
| dependency | [C1512](Yin_C_A1512_v1.md#decision-reviewed-tensor-ranks) | Ranks of the coefficient lists and Haar evaluations. |
| dependency | [C1513](Yin_C_A1513_v1.md#decision-reviewed-tensor-cost) | Singular value comparison at the full tested rank. |
| dependency | [C1518](Yin_C_A1518_v1.md#decision-reviewed-signed-polynomials) | Gaussian integer blocks. |
| dependency | [C1519](Yin_C_A1519_v1.md#decision-reviewed-reduced-potentials) | Circle mean. |
| dependency | [C1526](Yin_C_A1526_v1.md#decision-reviewed-fixed-weights) | Marked group hypotheses. |
| dependency | [C1530](Yin_C_A1530_v1.md#decision-reviewed-central-tests) | Conditional logarithmic estimate for the adjoint. |
| dependency | [C1531](Yin_C_A1531_v1.md#decision-reviewed-corner-weights) | Conditional scalar potentials and nonnegative logarithms for the translated power. |
| dependency | [C1532](Yin_C_A1532_v1.md#decision-reviewed-boundary-logarithm) | Cost of the diagonal changes of basis. |
| dependency | [C1533](Yin_C_A1533_v1.md#decision-reviewed-central-ranks) | Generic ranks for coefficients with central dependence. |
| dependency | [HS07 U002](../audits/literature/HS07/Yin_U002.md#hs07-u002) | Brown potentials and scalar shifts. |
| review | [R1493](../audits/reviews/Yin_R_A1493_v1.md#finding) | Independent inspection of both degree cases, the cyclic and triangular sections, the two boundary estimates and the full rank improvement. |
