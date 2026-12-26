---
author: Yin
---

# Bounding the mean excess of intersections and excluding tensor arrays near one quarter

On 26 December 2026 UTC a delegated researcher for Yin investigated the [ordinary tensor comparison of C541](Yin_C_A0541_v1.md#scope-of-the-comparison) for [A0003](../tasks/Yin_T_A0003_v3.md#contract) along [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions).
The researcher obtained the zero-diagonal mean bound, the endomorphism argument for matrix pairs and the limitation of the permutation test.
I added the mean estimate with a positive diagonal, extended the endomorphism argument to one arbitrary tracial side and allowed approximation of the other side by finite sections.
These tests use the dimension of the entire intersection.
They require no individual vector of small slice rank, which need not exist by [C1919](Yin_C_A1919_v1.md#statement).

## Statement

Let \(P_i,Q_i\) for \(1\le i\le n\) be projections in a common finite von Neumann algebra of total trace \(k\) with faithful normal trace \(\mathrm t\).
Put
\[
 b_{ij}=\mathrm t(P_i\wedge Q_j),\qquad d=\frac1n\sum_i b_{ii}.
\]
Then
\[
          \boxed{\quad\frac1{n^2}\sum_{i,j} b_{ij}-d
                         \le \frac{k-d}{4} .\quad}                    \tag{1}
\]
The bound is sharp as a supremum over all lengths, even with commuting projections.
In particular \(b_{ij}\ge b_{ii}+\eta\) for \(i\ne j\) implies \((1-1/n)\eta\le(k-d)/4\).

Now take an integer \(k\ge1\), \(H=\mathbb C^k\), and use a separate tracial algebra \(M_i\) for each row and \(N_j\) for each column, all with faithful normal tracial states.
Let \(P_i\in M_k(M_i)\), \(Q_j\in M_k(N_j)\).
For a pair, take the meet in \(M_k(M_i\bar\otimes N_j)\) with separate positions and product state, summing over the \(k\) common coordinates.
All pairs embed together by taking the finite spatial tensor product of every row and column factor.
Each meet trace is unchanged by normality, so (1) applies.

Suppose **one side** can be approximated as follows.
On the column side this means that for each \(j\) and arbitrarily small \(\epsilon>0\), some projection \(Q'_j\) in \(M_k(M_v(\mathbb C))\), with normalized trace on \(M_v\), gives meet traces within \(\epsilon\) of \(b_{ij}\) simultaneously for the \(n\) original \(P_i\).
There is no bound on \(v\).
Then for constants \(c_k>0,N_k<\infty\), whenever \(n>N_k\) there are \(i\ne j\) with
\[
                            b_{ij}-b_{ii}<k/4-c_k.                   \tag{2}
\]
The same conclusion holds with column margins \(b_{ij}-b_{jj}\), and either side may be the approximated one.
This includes finite matrices of arbitrary sizes and projections over the rank closure of the complex regular closure of a countable amenable group on the approximated side, allowing different groups.
The other side can vary arbitrarily.
We prove the approximation assertion for groups with the finite Følner sets used below.
Here the regular closure means the actual \(*\)-regular closure of the complex group ring inside the affiliated algebra.

In the last part we also give a limitation of a particular tensor amplification for arbitrary positive gaps.
We have no general exclusion of long arrays at smaller gaps.

## Argument

### A mean bound in any common space

Put \(C_i=P_i\wedge Q_i\), \(C=n^{-1}\sum_i C_i\), and
\[
 \alpha(W)=\frac1n\sum_i\mathrm t(P_i\wedge W),\qquad
 \beta(W)=\frac1n\sum_i\mathrm t(Q_i\wedge W).
\]
The dimension formula in \(W\) gives
\[
    \alpha(W)+\beta(W)\le \mathrm t(W)+\frac1n\sum_i\mathrm t(C_i\wedge W)
                       \le\mathrm t(W)+\mathrm t(CW),
\]
since \(WC_iW\) dominates the meet.
Apply [C984 (1)–(3)](Yin_C_A0984_v1.md#conditional-spectral-projections) to the projection \(\bigoplus_i P_i\) in the direct sum with equal weights and the diagonal inclusion of the common algebra.
Use the full affiliated algebra as coefficient ring, normalize the common trace first and multiply all dimensions back by \(k\).
The inclusion preserves all ranks, and the objective in C984 is \(\alpha(W)-t\,\mathrm t(W)\).
It gives a positive contraction \(D\) with upper levels \(W_t\), exactness \(\alpha(W_t)=\mathrm t(DW_t)\) for \(0<t\le1\), and
\[
                  \alpha(Q_j)\le\int_0^1\mathrm t(Q_j\wedge W_t)\,dt.
\]
Integrate the preceding inequalities, using \(\int_0^1 W_t\,dt=D\).
\[
 \begin{aligned}
 \frac1{n^2}\sum_{i,j} b_{ij}-d
 &\le\int_0^1\beta(W_t)\,dt-\mathrm t(C)\\
 &\le\mathrm t(D-D^2+CD-C)\\
 &=\tfrac14\mathrm t((I-C)^2)-\mathrm t\!\left((D-(I+C)/2)^2\right)
 \le (k-d)/4 .
 \end{aligned}
\]
The identity uses cyclicity and the final inequality uses \(0\le C\le I\).

For sharpness take the same common summand of trace \(d\) in all projections.
On the remaining space of trace \(k-d\), for \(d<k\), give equal masses to a basis indexed by \(\mathbb F_2^m\).
For each nonzero linear functional take the coordinate projections of its zero and one sets respectively.
Different functionals are pairwise independent, so each off-diagonal intersection on this summand has trace \((k-d)/4\).
The diagonal there is zero.
Let \(m\) tend to infinity.
For \(d=k\) take just identities.

### Reducing to a small diagonal

Suppose (2) fails in any of the stated versions.
There are arrays of arbitrarily large length with the chosen margins at least \(k/4-\xi\) for each fixed \(\xi>0\).
By (1),
\[
                         d\le 4\xi + k/n.
\]
Thus for each sufficiently large integer \(s\) we can take arbitrarily many indices with individual diagonal entries below \(1/(16s)\), by taking \(\xi\) sufficiently small and the initial length sufficiently large.
All their off-diagonal entries are at least \(k/4-\xi\).
Transpose if necessary to put the approximable side on the columns and approximate within \(1/(32s)\).
We have reduced to arbitrarily long arrays with
\[
 b_{ii}<1/(8s),\qquad b_{ij}\ge k/4-1/s \quad(i\ne j),
\]
where the columns are projections onto subspaces \(F_j\subseteq H\otimes B_j\) with \(B_j\) finite dimensional of dimension \(d_j\).
Keep the notation \(P_i,M_i\) for the other side.

### Scalar tests after taking a subset

For \(L\subseteq H\) with projection \(\pi_L\) write
\[
 e_i(L)=\mathrm t(P_i\wedge(\pi_L\otimes I)),\qquad
 f_i(L)=\dim(F_i\cap(L\otimes B_i))/d_i .
\]
Choose an array sufficiently long to keep \(s\) indices with
\[
                e_i(L)+f_j(L)\le\dim L+1/s
                      \qquad\text{for all }i,j,L.                 \tag{3}
\]
Here is the finite selection argument.
On the diagonal the excess is at most \(b_{ii}<1/(8s)\) by the dimension formula inside the common projection on \(L\).
For ordered pairs call the event that (3) fails for some \(L\) a violation.
The [polynomial incidence test of C541](Yin_C_A0541_v1.md#a-finite-dimensional-test-for-free-intersections) with gap \(1/s\) supplies finitely many scalar arrays of bounded rank, with bounds depending only on \(k,s\).
All vanish at every violation, and at least one is nonzero at each diagonal position.
Indeed the two complementary ranks there on \(L\) are \(\dim L-e_i(L)\) and \(\dim L-f_j(L)\).
Use grid step and separation tolerance at most \(1/(8s)\), with threshold sum at most \(\dim L-1/(2s)\) in the two tests.
A violation supplies such a rounded pair and thus a nonzero solution of one homogeneous list.
Conversely any such solution forces excess at least \(1/(4s)\), excluding the diagonal.
Projective elimination and expansion of the resulting finitely many polynomials give the stated rank bounds before any infinite-index argument.
Only the incidence part of C541 is used here.
If every forward pair of an ordered subset is a violation, these arrays are lower triangular on that subset.
For any one array the diagonal positions where it is nonzero give an invertible triangular submatrix, so the subset length is at most the sum of the rank bounds.
The same reasoning applies to backward pairs.
Color each unordered pair by both ordered violation bits.
The [finite coloring argument used in C1918](Yin_C_A1918_v1.md#counting-at-one-point) gives a homogeneous subset longer than the sum of the rank bounds and of size at least \(s\), on choosing the original array sufficiently long.
Both bits must vanish.
Keep \(s\) of the indices.

### Consequences of near equality

For fixed \(i\) apply C984 to \(P_i\) over \(M_i\), with the scalars as the smaller algebra and matrix size \(k\).
Write \(D_i\in M_k(\mathbb C)\) for the resulting contraction and \(L_t\subseteq H\) for its upper levels.
Thus
\[
      e_i(L)\le\operatorname{Tr}(D_i\pi_L),\qquad
      e_i(L_t)=\operatorname{Tr}(D_i\pi_{L_t}),\qquad
      e_i(H)=\operatorname{Tr}D_i ,
\]
where \(\pi_L\) projects onto \(L\) and \(\operatorname{Tr}\) is the sum of the diagonal entries.
For a finite-dimensional coefficient space \(V\) of dimension \(v\) and \(U\subseteq H\otimes V\) write
\[
                  m_i(U)=\mathrm t((P_i\otimes I_V)\wedge\pi_U),
\]
placing \(\pi_U\) on the first and last positions.
Use the tracial state on \(M_i\), and sum traces over \(H\) and \(V\).
There is no division by \(v\) here.
For \(v>0\) apply C984 with the projection \(P_i\otimes I_V\) over \(M_i\bar\otimes M_v\) and the smaller algebra \(M_v\) on the last position, now using normalized trace on that position.
The largest optimizer is invariant under every unitary on \(V\) because these preserve the objective.
Thus its matrix entries on \(V\) are scalar, so the optimizer has the form \(L\otimes V\).
Restricting the objective to these trials gives exactly \(e_i(L)-t\dim L\).
The largest optimizer is consequently \(L_t\otimes V\).
Using C984 (3) gives
\[
 \frac{m_i(U)}{v}\le
             \int_0^1\frac{\dim(U\cap(L_t\otimes V))}{v}\,dt .
\]
In particular for \(j\ne i\), (3) gives
\[
 k/4-1/s\le b_{ij}\le\int_0^1 f_j(L_t)\,dt
 \le\operatorname{Tr}(D_i-D_i^2)+1/s
 =k/4-\operatorname{Tr}((D_i-I/2)^2)+1/s .
\]
Thus \(\operatorname{Tr}((D_i-I/2)^2)\le2/s\).
Put \(\epsilon=2\sqrt{2k/s}\).
By Cauchy–Schwarz and the preceding trial inequalities,
\[
 \begin{split}
  |e_i(H)-k/2|&\le\epsilon/2,\qquad f_i(H)\le k/2+\epsilon,\\
  \delta_i(U):=\tfrac12\dim U-m_i(U)&\ge-\epsilon v .
 \end{split}                                                       \tag{4}
\]
Indeed \(m_i(U)\le\operatorname{Tr}((D_i\otimes I_V)\pi_U)\) by the second trial inequality, and the squared Hilbert–Schmidt norm of the difference from the half identity is \(v\operatorname{Tr}((D_i-I/2)^2)\).
The upper bound for \(f_i(H)\) follows from (3) and \(\epsilon/2\ge1/s\).
Conversely \(k/4-1/s\le b_{ij}\le f_j(H)/2+\epsilon\) for \(i\ne j\), by applying (4) to \(F_j\).
Hence \(f_j(H)\to k/2\) uniformly.

### Small tests and their common endomorphisms

Let \(\delta=s^{-1}\sum_i\delta_i\).
The diagonal term and the \(s-1\) off-diagonal terms in its value on \(F_j\) give
\[
          \delta(F_j)\le d_j\big(\epsilon/2+1/s+k/(4s)\big).        \tag{5}
\]
Several elementary properties of \(\delta_i,\delta\) will be used.
In the next three observations let \(h\) denote any of them.

* The function \(h\) is submodular on subspaces of \(H\otimes V\).
  In fact each \(m_i\) is supermodular by the dimension formula, since the intersection for a sum contains both intersections and hence their closed sum.
  Also \(|h(H\otimes V)|\le\epsilon v\) by (4).
* For a linear map \(T:V\to V'\) and \(U\subseteq H\otimes V\), write \(TU\) for the image under \(I_H\otimes T\).
  Then
  \[
               h(U)\ge h(U\cap(H\otimes\ker T))+h(TU).             \tag{6}
  \]
  We use dimension over \(M_i\), taking closed images when necessary and computing dimension by the sum of the diagonal traces over the finite coordinates.
  The tensor intersection defining \(m_i(U)\) maps into that defining \(m_i(TU)\), with kernel the intersection for \(U\cap(H\otimes\ker T)\).
  The ordinary dimensions of \(U\), its kernel and its image satisfy equality.
  When \(U\) is the entire inverse image of a subspace of \(H\otimes\operatorname{im} T\), (6) is equality by splitting \(V\) along \(\ker T\).
  In particular the value on a subspace supported on a smaller coefficient space is independent of the ambient enlargement.
* For \(U_0\subseteq U\), the difference \(m_i(U)-m_i(U_0)\) lies between zero and \(\dim U-\dim U_0\), by restricting the quotient map to the tensor intersection and bounding its image dimension by that of \(U/U_0\) with the identity over \(M_i\).
  Hence
  \[
                     |h(U)-h(U_0)|\le(\dim U-\dim U_0)/2.          \tag{7}
  \]

Put \(\theta=\sqrt{\epsilon}\).
Define a unital algebra \(R\subseteq\operatorname{End}(H)=H\otimes H^*\) by
\[
 R=\{X:(X\otimes I_V)U\subseteq U
       \text{ whenever }v\le k,\ U\subseteq H\otimes V,\quad
                                                   \delta(U)\le\theta\}.
\]
It suffices to take the standard coordinate spaces of those dimensions.
I claim
\[
                  \delta(R)\le k^2(\theta+4k\epsilon).              \tag{8}
\]
Each restriction defining \(R\) is the intersection over \(w\in U\) of the requirements \(Xw\in U\), with the identity on the coefficient space implicit.
For one such vector let \(T_w:H^*\to V\) be contraction against \(w\), and put \(K=H\otimes\operatorname{im}T_w\).
The single requirement on \(X\) defines the inverse image of \(U\cap K\) under \(I_H\otimes T_w\), since that map sends \(X\) to \(Xw\).
Submodularity and (4) yield
\[
       \delta(U\cap K)
       \le\delta(U)+\delta(K)-\delta(U+K)\le\theta+2k\epsilon.
\]
By the equality case of (6), the inverse image adds \(\delta(H\otimes\ker T_w)\), at most \(k\epsilon\).
At most \(k^2\) of these individual linear requirements suffice to define \(R\), since each strict decrease in an intersection drops its dimension by at least one.
For their successive intersections submodularity costs at most \(k\epsilon\) per operation, using the lower bound (4) for each sum inside \(H\otimes H^*\).
This gives (8), also if \(R=\operatorname{End}(H)\) by the full-space bound.

### Controlling the action on a large test

For \(Q\subseteq H\otimes V\) and \(X\in R\) write
\[
                 r_X(Q)=\dim(Q+XQ)-\dim Q.
\]
I claim
\[
         r_X(Q)\le\frac{k^2}{\theta}\big(\delta(Q)+\epsilon v\big).
                                                                    \tag{9}
\]
If \(r_X(Q)>0\), take \(w\in Q\) with \(Xw\notin Q\).
Its support \(V_0=\operatorname{im}T_w\) has dimension at most \(k\).
The space \(Q_0=Q\cap(H\otimes V_0)\) fails the invariance test for \(X\), so \(\delta(Q_0)>\theta\).
Let \(\overline Q\) be the image of \(Q\) under the quotient by \(V_0\) on the coefficient position.
By (6),
\[
                \delta(Q)>\theta+\delta(\overline Q).
\]
Also \(r_X(Q)\le k^2+r_X(\overline Q)\), since the quotient commutes with \(X\) and removes at most \(k\dim V_0\le k^2\) dimensions from \(Q+XQ\).
Repeat while the rank is positive.
The coefficient dimension decreases strictly, and the final defect is at least \(-\epsilon v\) by (4).
This bounds the number of steps by \((\delta(Q)+\epsilon v)/\theta\), as required.

Write \(RQ=\sum_{X\in R}XQ\).
The identity belongs to \(R\), and using a basis of \(R\) requires at most \(k^2\) terms.
Consequently (5) and (9) give uniformly in \(j\)
\[
 \frac{\dim RF_j-\dim F_j}{d_j}
 \le\frac{k^4}{\theta}\big(3\epsilon/2+1/s+k/(4s)\big)
                                      \ \longrightarrow\ 0.        \tag{10}
\]

### Returning to the diagonal

Choose \(i\) with \(\delta_i(R)\le\delta(R)\).
The subspace \(RF_i\) is the sum of \(Rw\) over a basis of \(F_i\), of length at most \(kd_i\).
For each vector, \(Rw\) is the image of \(R\) under \(I_H\otimes T_w\).
By (6) and (4),
\[
               \delta_i(Rw)\le\delta_i(R)+k\epsilon.
\]
For a sum, submodularity can be used without a loss proportional to \(d_i\) per addition.
Indeed each new intersection with \(Rw\) is contained in \(H\otimes\operatorname{im}T_w\), whose coefficient dimension is at most \(k\).
Thus its defect is at least \(-k\epsilon\) by (4).
It follows by (8) that
\[
 \frac{\delta_i(RF_i)}{d_i}
 \le k\big(\delta_i(R)+2k\epsilon\big)
 \le k\big(k^2(\theta+4k\epsilon)+2k\epsilon\big)
                                        \ \longrightarrow\ 0
\]
as an upper bound.
On the other hand (7), (10) and the small diagonal give
\[
       \frac{\delta_i(RF_i)}{d_i}
       \ge\frac{\delta_i(F_i)}{d_i}-o(1)
       =\tfrac12 f_i(H)-b_{ii}-o(1)\ \longrightarrow\ k/4 .
\]
This contradiction proves (2).

The proof uses the closeness of the off-diagonal entries to the bound from the scalar flags twice.
It forces the scalar estimates (4), and it bounds the averaged deficit of every \(F_j\) in (5).
For a general positive \(\eta\) the latter upper bound can stay of order \(d_j\) even if all the scalar estimates hold with \(\epsilon=0\).
Then (9) need give no small error for an algebra with small defect in (8).
A transfer to the diagonal at those gaps remains open.

### Finite sections on one side

Consider \(Q=Q_j\) over the rank closure of the regular closure for a countable amenable group \(\Gamma\).
By [C417](Yin_C_A0417_v1.md#operations-and-limits) it is a rank limit of projections over the regular closure.
Indeed approximate \(Q\) by matrices in that ring and take their range projections, using continuity of the relative inverse.
For the product trace the resulting rank errors are unchanged on adding a row factor.
Meet traces change by at most those errors by [C1918](Yin_C_A1918_v1.md#passing-to-a-probability-on-finite-matrices).
Thus we may work with one projection over the regular closure.

By [C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) there is a finite matrix \(B\) over \(\mathbb C\Gamma\) and a constant coordinate map \(A\) to \(k\) coordinates such that the closed image of \(\ker B\) under \(A\) has projection \(Q\).
These images are exact on affiliated modules by taking range supports, and the same equations work after adding the row factor \(M_i\).
Consequently the meet trace with \(P_i\) is
\[
            \nu\binom B{(I-P_i)A}-\nu\binom BA ,
\]
where \(\nu\) denotes kernel trace.
Indeed the first kernel maps onto the intersection on affiliated columns, with kernel the second displayed kernel, so polar decomposition gives the difference.

For either stack \(Z\), take a finite \(S\subseteq\Gamma\) containing its support and the identity.
Use a common \(S\) for all rows, with all coefficients now viewed over the respective \(M_i\).
For a nonempty finite \(F\subseteq\Gamma\), use all inputs on \(F\) and all outputs on \(SF\), writing \(Z_F\) for that finite matrix over \(M_i\).
The rank comparison with the full matrix is
\[
           |F|\operatorname{rk} Z\le \operatorname{rk} Z_F
                       \le |SF|\operatorname{rk} Z .
\]
This is the input version of the argument of [C1474](Yin_C_A1474_v1.md#a-whole-row-section), with arbitrary tracial coefficients.
Indeed the initial support of \(Z_F\) dominates the compression of the initial support of \(Z\) to \(F\), since a kernel vector extends by zero.
Its final support lies below the compression of the full final projection to \(SF\), since every output extends to a vector in the full range.
The two compressed traces are the stated multiples of the full rank by the constant diagonal trace on the group sites.
Use the left Følner condition \(|SF|/|F|\to1\).
Thus the two nullities divided by \(|F|\) converge to those of the two stacks.
For the finite problem let \(Q'\) be the projection onto \(A\ker B_F\), with \(A\) acting site by site and its output on \(F\).
This is a scalar projection on \(H\otimes\mathbb C^F\) since \(B\) has scalar group coefficients.
The constant maps on the lower rows of the two stacks add zero rows on \(SF\setminus F\).
The same difference of normalized nullities computes exactly the meet trace for \(Q'\) with \(P_i\).
This gives simultaneous approximation for any finite list of rows.

### A limitation of counting ranks over permutations

Return to the special case of zero diagonal and both sides finite dimensional.
Write \(E_i\subseteq H\otimes A_i\) for the range of \(P_i\), with \(a_i=\dim A_i\) and \(B_j,F_j,d_j\) as above.
Let \(Z_j=(H\otimes B_j)/F_j\).
The inclusion of \(E_i\) followed by the quotient on the common coordinate gives
\[
        X_{ij}:E_i\otimes B_j\longrightarrow A_i\otimes Z_j.
\]
Its kernel has dimension \(a_i d_j b_{ij}\).
Assume at least two indices and \(b_{ij}\ge\eta>0\) for \(i\ne j\), so \(e_i(H)\ge\eta\).
Each diagonal map is injective, and the rank of each off-diagonal map divided by its input dimension is at most \(q_i=1-\eta/e_i(H)\).

Take a list \(i_1,\ldots,i_m\), allowing repetitions.
On the tensor product of its inputs, first apply all the inclusions, permute the \(m\) copies of \(H\) by \(\sigma\), then apply all the quotient maps.
Call the result \(X_\sigma\).
Reordering input and output factors identifies it with the tensor product of the \(X_{i_r,i_{\sigma(r)}}\), where the permutation sends position \(r\) to \(\sigma(r)\).
Consequently \(X_{\rm id}\) is injective, and the rank of \(X_\sigma\) divided by the common input dimension is bounded by
\[
         u_\sigma=\prod_{r\,:\,i_r\ne i_{\sigma(r)}}q_{i_r}.
\]
Let \(S_\sigma\) be the permutation on \(H^{\otimes m}\).
An identity \(I\otimes C=\sum_{\sigma\ne{\rm id}} S_\sigma\otimes C_\sigma\) with arbitrary auxiliary matrices of common shape gives
\[
 X_{\rm id}\otimes C=\sum_{\sigma\ne{\rm id}} X_\sigma\otimes C_\sigma,
 \qquad
 \operatorname{rank} C\le\sum_{\sigma\ne{\rm id}}u_\sigma\operatorname{rank} C_\sigma .
\]
The last estimate comes from adding the individual ranks.
If every \(q_i\ge k^{-1/2}\), this estimate follows already from the permutation identity alone.
Indeed, take the diagonal matrix entry on a word of length \(m\) in the \(k\) basis letters.
Then \(C\) is the sum of those \(C_\sigma\) for which the word is fixed.
Bound its rank by the sum of their ranks and average over independent uniform letters.
For \(c(\sigma)\) cycles including the fixed positions, the probability of fixation is \(k^{c(\sigma)-m}\).
This is at most \(k^{-|\operatorname{supp}\sigma|/2}\le u_\sigma\), since a cycle of length \(l\ge2\) costs \(l-1\ge l/2\) equalities.
The condition on the \(q_i\) therefore defeats this rank count in every tensor degree.
The calculation leaves open joint estimates for the images of the terms and stronger individual estimates derived from the particular subspaces.

## Current assessment

[Selected decision](#decision-reviewed-quarter-bound)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:00 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The sharp mean bound with nonzero diagonal, strict improvement for long tensor arrays under one-sided approximation, amenable example and scope of the permutation test. |
| argument | [Argument](#argument) | Averaging, finite scalar tests, the two defect estimates and invariant subspaces, finite sections and the permutation count. |
| dependency | [C984](Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | The largest optimizers and (1)–(3) for a projection with the smaller algebra included normally, including equality on all levels. |
| dependency | [C541](Yin_C_A0541_v1.md#decision-reviewed-central-descent) | The bounded-rank polynomial tests and projective elimination on scalar subspaces only. |
| dependency | [C1918](Yin_C_A1918_v1.md#decision-reviewed-tensor-intersections) | The finite coloring argument and the estimate on meet traces under rank perturbations. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Approximation by projections over the regular closure using continuity of the relative inverse. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | The description by coordinates of solutions of finite group-ring equations, with the supports on affiliated modules. |
| dependency | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | The finite section method for ranks, proved here for input restrictions with arbitrary finite tracial coefficients. |

### Decision reviewed-quarter-bound

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:08 |
| status | proved |
| reason | I accept the sharp mean inequality, the strict tensor bound near one quarter for either approximable side, the amenable group application with the canonical group trace and the limitation of the permutation bound. Smaller positive gaps and deletion remain open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | The sharp mean bound with nonzero diagonal, strict improvement for long tensor arrays under one-sided approximation, amenable example and scope of the permutation test. |
| argument | [Argument](#argument) | Averaging, finite scalar tests, the two defect estimates and invariant subspaces, finite sections and the permutation count. |
| dependency | [C984](Yin_C_A0984_v1.md#decision-reviewed-conditional-refinement) | The largest optimizers and (1)–(3) for a projection with the smaller algebra included normally, including equality on all levels. |
| dependency | [C541](Yin_C_A0541_v1.md#decision-reviewed-central-descent) | The bounded-rank polynomial tests and projective elimination on scalar subspaces only. |
| dependency | [C1918](Yin_C_A1918_v1.md#decision-reviewed-tensor-intersections) | The finite coloring argument and the estimate on meet traces under rank perturbations. |
| dependency | [C417](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Approximation by projections over the regular closure using continuity of the relative inverse. |
| dependency | [C158 v2](Yin_C_A0158_v2.md#decision-reviewed-exact-subgroup-supports) | The description by coordinates of solutions of finite group-ring equations, with the supports on affiliated modules. |
| dependency | [C1474](Yin_C_A1474_v1.md#decision-reviewed-scaled-sections) | The finite section method for ranks, proved here for input restrictions with arbitrary finite tracial coefficients. |
| review | [R1888](../audits/reviews/Yin_R_A1888_v1.md#finding) | Independent review of the complete argument, its approximation hypothesis and its six immediate dependencies. |
