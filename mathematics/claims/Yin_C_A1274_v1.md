---
author: Yin
---

# Separating small singular values at a free sum over a finite-dimensional algebra

On 22 December 2026 UTC I investigated the vertex costs in [S49](../strategies/Yin_S_A0049.md#route) for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract).
The logarithmic comparison of [C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) has a constant depending on the two kernel projections.
I use its metric at positive regularization to estimate the inverse directly, after separating blocks where the two ranks add up exactly to the available dimension.
This gives a comparison of distributions and an additive formula that also works for a sequence.
The ranks needed along the sequence are those on finitely many fixed base subspaces.

## Statement

Let \(\mathcal B_0\) be finite-dimensional with a fixed faithful tracial state.
In each member of a sequence and at its limit let \(\mathcal M_1,\mathcal M_2\) lie in a finite von Neumann algebra with faithful normal tracial state extending that of \(\mathcal B_0\).
Suppose the two subalgebras contain \(\mathcal B_0\) and are free over it for the trace-preserving expectation.
All matrix traces \(\mathrm t\) sum the diagonal entries using the given trace.
Let \(L_a\) be a uniformly bounded \(p_a\)-by-\(n\) matrix over \(\mathcal M_a\), \(a=1,2\), with joint star moments of the entries and the fixed base converging to those at the limit.
Write
\[
 L=\binom{L_1}{L_2},\qquad \mathcal B=M_n(\mathcal B_0),\qquad
 \delta(W)=\mathrm t(W)-\sum_a r(L_a W)
\]
for projections \(W\in\mathcal B\), where \(r\) is tracial rank.
We usually suppress the sequence index.
Use \(b_X(t)=\mathrm t(\mathbf1_{(0,t]}(|X|))\) and \(\mathcal P(X)\) for the integral of the logarithm on the positive singular values, with zero omitted.
In particular \(\mathcal P(0)=0\).

Choose the following flag **at the limit**.
Start at \(W_0=0\).
Of the maximizers of \(\delta\) strictly containing the current projection, choose one of smallest trace as the next projection, stopping when none remains.
This gives \(W_0<\cdots<W_h\), possibly with \(h=0\).
Append the identity as \(W_{h+1}\) if \(W_h\ne I\), and write \(l\) for the resulting number of nonzero increments.
The hypothesis on ranks is
\[
 r(L_a W_j)\ \text{eventually equals its limit value for each chosen }a,j
 \quad (0\le j\le l).                                                   \tag{1}
\]
For a single pair use the constant sequence, so no rank hypothesis is required.
For each evaluation let \(Q_{aj}\) project onto the closed image of \(L_a W_j\) and set
\[
 V_j=W_j-W_{j-1},\qquad D_{aj}=(I-Q_{a,j-1})L_a V_j\qquad (1\le j\le l).
\]

The following hold at the limit and at all sufficiently late indices, with the same constants.

* The nullity of \(L\) is the maximum of the **limiting** defect \(\delta\).
  The logarithm has the form
  \[
               \mathcal P(L)=
                    \sum_{j=1}^h\sum_a\mathcal P(D_{aj})+R,             \tag{2}
  \]
  where \(R\) is real and converges to the corresponding \(R\) at the limit.
  This is an equality also if one or more summands are \(-\infty\).
* For \(n>0\) there are \(c,C>0\) such that
  \[
             b_L(c t^{2l})\le C t+\sum_{j=1}^h\sum_a b_{D_{aj}}(t)
                          \qquad(0<t\le1).                             \tag{3}
  \]
  All the \(D_{aj}\) on the right involve just one factor at a time.
  In particular the discarded last block, when present, incurs no such term.
  One has \(l\le\dim_{\mathbb C}\mathcal B\).

We give the precise residual in the proof.
For its strictly deficient and balanced cases the distribution estimates are respectively \(O(t^2)\) and \(O(t)\) on singular values.
The constants can depend on the limiting pair and the sequence.
The result gives no uniformity over arbitrary moving matrices at the factors without control of the ranks in (1).

## Argument

### Two estimates for sums of projections

Use a finite-dimensional base \(\mathcal D\) in a finite tracial algebra of total mass \(m>0\), with the same restricted trace at every index.
This will also apply on a nonzero base corner with the restricted trace.
Let \(P_1,P_2\) be projections free over the base with converging joint star moments including \(\mathcal D\).
Write
\[
 T=P_1+P_2,\qquad K_a=I-P_a,\qquad
 d(X)=\sum_a\mathrm t(K_a\wedge X)-\mathrm t(X)
\]
for base projections \(X\).
The following strict inequalities are tested only at the limit.

1. If \(d(X)<0\) for every nonzero \(X\), then \(\mathrm t((T+sI)^{-1})=O(1)\).
2. If \(d(X)<0\) for every nonzero proper \(X\) and \(\sum_a\mathrm t(P_a)=m\) at the limit and eventually, then \(\mathrm t((T+sI)^{-1})=O(s^{-1/2})\).

Both estimates hold uniformly for \(0<s\le1\) at the limit and eventually along the sequence.
They imply injectivity and the respective bounds \(O(t^2),O(t)\) for the mass of \(T\) on \((0,t^2]\), by taking \(s=t^2\).

Let \(E\) denote expectation onto the base, and \(\ell=\mathrm t\log\) on positive invertible elements, using the restricted trace on corners.
Apply [the positive-regularization calculation through (4) of C515](Yin_C_A0515_v1.md#the-logarithm-of-a-free-sum) with \(A_a=P_a\).
It gives
\[
 \begin{split}
 C_s&=E((T+sI)^{-1})^{-1},\qquad sI\le H_a\le C_s\le 3I,\\
 E((P_a+H_a)^{-1})&=C_s^{-1},\qquad H_1+H_2=C_s+sI,\\
 F(C_s)&\le \ell(T+sI)+m\le m(\log 3+1),\\
 F(C)&=\sum_a\mathrm t_{K_a}\log(K_a C K_a|_{K_a})-\ell(C).            \tag{4}
 \end{split}
\]
The bound on \(F\) uses the comparison immediately following (4) there, before taking the infimum, with \(\mathcal P(P_a)=0\).

We need coercivity uniform along the sequence.
For \(H\in\mathcal D\) positive of norm one, take \(f_H(u)=F(e^{-uH})\) for \(u\ge0\).
In case 2 require also that \(H\) have minimum eigenvalue zero.
Each admissible direction at the limit has \(f_H(u)>0\) for some finite \(u>0\).
Indeed the [convexity and derivative calculation of C515, (8)](Yin_C_A0515_v1.md#the-lower-bound-when-all-defects-are-nonpositive) gives a convex function vanishing at zero whose limiting derivative is
\[
          -\sum_j(\lambda_j-\lambda_{j-1})
                      d(\mathbf1_{[\lambda_j,\infty)}(H))>0 ,
\]
using the distinct positive eigenvalues in increasing order and \(\lambda_0=0\).
Convexity and the value at zero apply at every index.
At each fixed \(u\) the functions converge uniformly in the directions.
Indeed the logarithms can be taken on the whole space with arguments \(I-K_a+K_a e^{-uH}K_a\) of spectrum in \([e^{-u},1]\).
Polynomial approximation, moment convergence and compactness of the coefficients in the finite-dimensional base give uniform convergence.
A finite open cover by directions with a strictly positive lower bound at a fixed time on each member therefore gives
\(f_H(u)\ge\eta u\) for \(u\ge u_0\), with common \(\eta>0,u_0>0\), at the limit and eventually.
This follows by monotonicity of the secant slope from zero.
When there are no directions in case 2 every positive base metric is scalar.

In case 1 apply this to \(C_s/3\), since \(F(bC)=F(C)+d(I)\log b\) and the extra term is bounded.
Every positive contraction other than \(I\) that is invertible is of the displayed exponential form.
We obtain a uniform bound on \(\|C_s^{-1}\|\), hence the first estimate.
In case 2 apply it to \(C_s/\|C_s\|\) using \(d(I)=0\) at each relevant index.
This gives a uniform bound on \(\|C_s\|\|C_s^{-1}\|\).
Now put \(v=\|C_s\|\).
Taking traces of (4) gives
\[
 \begin{split}
 m+s\,\mathrm t(C_s^{-1})
   &=\sum_a\mathrm t(H_a C_s^{-1})
     =2m-\sum_a\mathrm t\big(P_a(P_a+H_a)^{-1}\big)\\
   &\le 2m-\frac{m}{1+v},
 \end{split}
\]
where \(H_a\le vI\) and the projection traces sum to \(m\).
Thus \(sm/v\le s\,\mathrm t(C_s^{-1})\le mv/(1+v)\).
It follows that \(v\ge\sqrt s\).
The condition number bound proves the second estimate since \(\mathrm t((T+sI)^{-1})=\mathrm t(C_s^{-1})\).

### Strict inequality for general summands

In case 1 we may replace the projections by uniformly bounded positive operators \(A_a\) free over the base, with the same moment convergence hypothesis and \(K_a=\pi_{\ker A_a}\) at the limit.
The defect is upper semicontinuous in \(X\) there.
For example \(\mathrm t(K_a\wedge X)=\mathrm t(X)-r(A_a X)\), and rank is lower semicontinuous by continuous approximation from below to the indicator of the positive spectrum of the absolute value.
Nonzero base projections form a compact set.
Hence there is a uniform strict margin.
Choose a small \(\epsilon>0\) that is not an atom of either limiting spectral measure and such that replacing \(K_a\) by \(\mathbf1_{[0,\epsilon]}(A_a)\) preserves the strict margin up to a factor of two.
Indeed each increase in an intersection dimension is bounded by the trace increase by the dimension formula.
The projections \(P_a=\mathbf1_{(\epsilon,\infty)}(A_a)\) converge in joint moments including the base.
To see this approximate the indicators by continuous contractions with transition in a small interval about \(\epsilon\), use weak convergence, and bound the trace error in each product by the trace norm of the replaced factor times the norms of the others.
These projections are still free over the base.
Invert the inequality \(\sum A_a\ge\epsilon\sum P_a\) after adding \(sI\).
Case 1 for the projections, with the rescaled regularization and the trivial bound for \(s\ge\epsilon\), proves the claimed inverse bound.

### The flag and the maps on its increments

The maximum of \(\delta\) is the nullity by [C515, (2) and (10)](Yin_C_A0515_v1.md#the-graph-cuts-and-coefficient-automorphisms) applied to \(L_a^*L_a\).
Freeness after matrix amplification follows by expanding the centered products entrywise.
Equivalently \(\delta(X)=\sum_a\mathrm t(\pi_{\ker L_a}\wedge X)-\mathrm t(X)\).
At the limit the maximum exists also by upper semicontinuity.
There are only finitely many base projection traces, by finite dimensionality, and the nonzero increments are linearly independent.
Thus the flag is well defined with the stated length bound.
The case \(n=0\) is immediate.

In each evaluation put \(S_{aj}=\pi_{\operatorname{im}D_{aj}^*}\), using closed images throughout, and \(K_{aj}=V_j-S_{aj}\).
The final support of \(D_{aj}\) is \(Q_{aj}-Q_{a,j-1}\), since projecting the image of \(L_a W_j\) off the previous closed image leaves the closed span of the projected new columns.
For a base projection \(X\le V_j\), the same observation with \(X\) in place of \(V_j\) gives
\[
 \begin{split}
 d_j(X)&=\sum_a\mathrm t(K_{aj}\wedge X)-\mathrm t(X)
       =\mathrm t(X)-\sum_a r(D_{aj} X)\\
       &=\delta(W_{j-1}+X)-\delta(W_{j-1}).                         \tag{5}
 \end{split}
\]
The two Grams, or their support projections, are free over \(V_j\mathcal B V_j\) inside the \(V_j\) corner.
Indeed the conditional expectation there is the compressed expectation, and a centered element of either compressed algebra remains centered in the ambient one.

All the indicated operators and projections converge in joint star moments with the base.
First use (1) for the range projections of \(L_a W_j\).
For a uniformly bounded matrix with converging moments and ranks converging to the limit rank, the spectral projections onto the positive spectrum of its two Grams are approximated in trace norm by continuous functions vanishing at zero and equal to one beyond a small interval.
The error tends to zero uniformly at late indices as the interval shrinks, by weak convergence with convergence of the zero masses.
Polynomial approximation and the product estimate above give the joint assertion.
This proves it for the \(Q_{aj}\), then for the \(D_{aj}\), and finally for the \(S_{aj}\) by the same reasoning since \(r(D_{aj})=\mathrm t(Q_{aj}-Q_{a,j-1})\) stabilizes by (1).

Write \(\nu=\max\delta\) at the limit.
For \(1\le j\le h\) consider the map
\[
 U_j:V_j\longrightarrow S_{1j}\oplus S_{2j},\qquad
                   x\longmapsto(S_{1j}x,S_{2j}x).
\]
Here and below projections also denote their ranges.
Its Gram is \(T_j=S_{1j}+S_{2j}\).
There are two cases.

* When \(j=1\) and \(\nu>0\), use the complementary projections \(K_{a1}\).
  Their defect for \(X\le V_1\) is \(d_1(V_1-X)-d_1(V_1)\) by the dimension formula on complements.
  At the limit this is strictly negative for every \(X\ne0\) by minimality of the first chosen trace.
  Hence \(2V_1-T_1\) is injective with the first inverse estimate.
  On \((0,2)\) its spectral measure equals that of \(T_1\).
  Indeed \(Z=S_{11}-S_{21}\) has \(Z^2=T_1(2V_1-T_1)\) and \(ZT_1=(2V_1-T_1)Z\), so its polar partial isometry intertwines the open spectral parts.
  The two endpoint masses of \(T_1\) are \(\nu\) at zero and zero at two.
  The latter follows from injectivity of \(2V_1-T_1\), and the former by symmetry on \((0,2)\) and \(\mathrm t(T_1)=\mathrm t(V_1)-\nu\) from (1) and (5).
  Thus \(U_1\) has dense image by equality of its rank and the dimension of its target, and \(b_{U_1}(t)=O(t^2)\).
* In every other case with \(1\le j\le h\), one has \(d_j(V_j)=0\) by (1) and (5), and strictly negative defect on all nonzero proper \(X\le V_j\) at the limit by the minimal next trace.
  The second estimate applies to \(T_j\).
  Thus \(U_j\) is injective with dense image, since the total target dimension equals \(\mathrm t(V_j)\), and \(b_{U_j}(t)=O(t)\).

If \(l=h+1\), the remaining map is \(D_l=\binom{D_{1l}}{D_{2l}}\) on \(V_l\).
By the stopping rule and (5) its limiting defect is strictly negative at every nonzero \(X\le V_l\).
The general strict estimate for \(D_{al}^*D_{al}\) makes \(D_l\) injective there with \(b_{D_l}(t)=O(t^2)\).
All conclusions apply at the limit and eventually, which uses only finitely many applications of the estimates.

### The triangular map

Decompose inputs along the increments, and outputs along the corresponding differences of the two flags \(Q_{aj}\), keeping the unused orthogonal complement.
The matrix is upper triangular in these blocks.
Each diagonal map with \(j\le h\) is \(U_j\) followed by the direct sum of the \(D_{aj}\) on \(S_{aj}\).
It has dense image in the full corresponding output block.
The last map when \(l=h+1\) can be given its own closed image as target, since earlier columns have zero component there and in the rest of that block.
Discard the unused outputs.
Back substitution shows that the only possible kernel is the first diagonal kernel, exactly of trace \(\nu\), with a zero kernel when \(h=0\).
Remove it from the first input.
Now all diagonal maps are injective between their indicated spaces with dense image.

The logarithms add on these diagonal maps, even with value \(-\infty\).
Indeed polar partial isometries identify the corresponding target and source corners without changing the trace.
For two blocks, a triangular matrix with diagonal \(A,D\) and upper block \(B\) factors as
\[
       \operatorname{diag}(I,D)
           \begin{pmatrix}I&B\\0&I\end{pmatrix}\operatorname{diag}(A,I).
\]
The shear has ordinary determinant one by conjugating it to its inverse with a sign.
Use [bounded determinant multiplicativity including zero determinants](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) on the identified finite corner and iterate.
The same argument for composition uses the polar identifications at the intermediate support as well.
Hence (2) holds with
\[
             R=\sum_{j=1}^h\mathcal P(U_j)
                      +\begin{cases}
                           \mathcal P(D_l)& l=h+1,\\
                           0& l=h .
                        \end{cases}
\]
Each term is finite and converges by moment convergence, constant kernel trace, bounded norms and the uniform power bounds.
For instance \(b_X(t)\le Ct\) bounds the negative logarithmic integral on \((0,t]\) by \(Ct(1+|\log t|)\) for \(0<t\le1\), by integration.

For (3) work on the orthogonal complement of the full kernel.
In block \(j\le h\) impose the vanishing of the component of \(x_j\) in the \((0,t]\) spectral subspace of \(|U_j|\), and of each component of \(U_j x_j\) in the corresponding subspace of \(|D_{aj}|\).
On the terminal block, when present, use the same constraint directly for \(|D_l|\).
The lost dimension is at most the right side of (3) by the rank bound for each target projection and the power estimates.
On the remaining subspace each diagonal map has lower norm bound \(t^2\), using \(t\ge t^2\) on the terminal block.
With \(y=Lx\), back substitution gives
\[
 \|x_j\|\le t^{-2}\left(\|y\|+M\sum_{k>j}\|x_k\|\right)
\]
for a common bound \(M\) on the off-diagonal blocks.
Iteration gives \(\|x\|\le C' t^{-2l}\|y\|\) with \(C'\) independent of the evaluation.
Taking \(c<1/C'\), the spectral subspace counted on the left of (3) meets this subspace trivially.
The dimension formula proves (3).

## Current assessment

[Selected decision](#decision-reviewed-free-cuts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T14:23 |
| status | open |
| reason | The two inverse estimates, the choice of the flag at the limit and the exact distribution and logarithm comparisons await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Limit flag, rank hypothesis (1), additive formula (2) with convergent remainder and positive singular-value inequality (3). |
| argument | [Argument](#argument) | Uniform coercivity, resolvent bounds, projection symmetry, terminal block, upper triangular maps and spectral dimension estimates. |
| dependency | [C515](Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms) | Nullity formula, positive-scale equations with the upper bound on the metric cost, convexity and limiting derivative along each fixed direction. |
| dependency | [Fuglede and Kadison](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products of bounded operators on a finite corner, including determinants equal to zero. |

### Decision reviewed-free-cuts

| Field | Value |
| --- | --- |
| date | 2026-12-22T14:27 |
| status | proved |
| reason | The minimal increments at the limit give the strict inequalities needed for the two uniform inverse estimates. The spectral comparison retains all diagonal costs even for a nonzero first kernel. R1225 verifies the proof, and the locator for C515 (10) has been corrected. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Limit flag, rank hypothesis (1), additive formula (2) with convergent remainder and positive singular-value inequality (3). |
| argument | [Argument](#argument) | Uniform coercivity, resolvent bounds, projection symmetry, terminal block, upper triangular maps and spectral dimension estimates. |
| dependency | [C515](Yin_C_A0515_v1.md#decision-reviewed-finite-edge-logarithms) | Nullity formula, positive-scale equations with the upper bound on the metric cost, convexity and limiting derivative along each fixed direction. |
| dependency | [Fuglede and Kadison](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Products of bounded operators on a finite corner, including determinants equal to zero. |
| review | [R1225](../audits/reviews/Yin_R_A1225_v1.md#finding) | Full proof and inputs, including exact rank use, both inverse estimates, changing projections, triangular maps and extended logarithms. |
