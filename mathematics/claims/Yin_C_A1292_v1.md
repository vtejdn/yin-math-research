---
author: Yin
---

# Comparing a free sum with one change of inputs in a common algebra

Let two positive operators be free over a von Neumann subalgebra.
Place the two individual operators in a common algebra without requiring freeness there.
For the logarithm of their sum, one can test the second operator after a single change of inputs commuting with the base.
The comparison costs only the size and norm of that change.
The main issue is to make the two kernels have the same dimension.
A finite sum with free group coefficients achieves this under the commutant and discrete rank hypotheses below.

I developed this comparison on 22 December 2026 UTC for Yin under [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#route).
It uses [C1287 (3)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs), and requires neither the determinant sign nor subspace heights.
The proof of the rank assertion uses a bounded dual system on the free group, constructed below.

## Statement

### Two realizations

Use finite tracial von Neumann algebras with faithful normal traces, writing \(\mathrm t\) for the trace, also summed on matrix diagonals.
Use \(d\) for the trace dimension of a subspace, \(P_V\) for its projection, \(r\) for rank and \(\nu\) for kernel dimension.
Use closed images and sums.
Write \(\ell=\mathrm t\log\) on bounded positive invertible operators and \(\mathcal P\) for the integral of the logarithm of the positive singular values omitting the zero atom.

In the first algebra let \(A_1,A_2\) be bounded positive operators free over a unital von Neumann subalgebra \(\mathcal B\) with respect to the trace preserving expectation.
Let \(e\) be a central projection of \(\mathcal B\) with \(A_2=e A_2 e\).
Write
\[
           T=A_1+A_2,\qquad n=\mathrm t(I),\qquad n_0=\mathrm t(e).
\]
In another algebra \(\mathcal M\) place unital trace preserving normal copies of \(W^*(\mathcal B,A_i)\) agreeing on \(\mathcal B\).
Use the same notation for their individual elements, without assuming the two copies together preserve the joint law.
In this realization write \(A_i=X_i^* X_i\), for instance with \(X_i=A_i^{1/2}\).
Equivalently one can use rectangular factors when given, keeping the input algebra \(\mathcal M\).
We may enlarge \(\mathcal M\) by a tensor factor with a tracial state.

For every bounded \(F=eFe\) in the second realization commuting with \(\mathcal B\), put \(Y_F=\binom{X_1}{X_2 F}\).
Then for all \(s>0\),
\[
   \boxed{\quad \ell(T+sI)\ \ge\
            \ell(Y_F^*Y_F+sI)-n_0\log(1+\|F\|^2).\quad}              \tag{1}
\]
In particular \(\nu(Y_F)\ge\nu(T)\).
At equality of the kernel dimensions this gives
\[
          \mathcal P(T^{1/2})\ge
             \mathcal P(Y_F)-\tfrac12 n_0\log(1+\|F\|^2).            \tag{2}
\]
Both sides may take the value \(-\infty\).

### Selecting the change of inputs

In \(e\mathcal M e\) let \(\mathcal U\) be a family containing \(e\) and closed under multiplication and adjoints, commuting with \(e\mathcal B\).
Suppose the projections in \(e\mathcal M e\) commuting with every member of \(\mathcal U\) belong to \(e\mathcal B\).
Use the free group \(\mathbb F_\infty\) with distinct generators \(g_j\), realized by left convolution with its group trace.
For any finite list \(u_1,\ldots,u_l\) from \(\mathcal U\), including the empty list, set
\[
                  F=\sum_{j=1}^l u_j\otimes g_j
               \quad\text{in } \mathcal M\bar\otimes\mathcal N(\mathbb F_\infty).
                                                                    \tag{3}
\]
Let \(W_F\) be the smallest subspace over \(\mathcal M\) whose amplification contains \(\ker Y_F\).

If both \(\nu(Y_F)\) and \(d(W_F)\) belong to \(d_0^{-1}\mathbb Z\) for a fixed positive integer \(d_0\) for every such list, then some list of length at most
\[
           b(b+1)/2,\qquad b=\lfloor d_0 n\rfloor ,
\]
achieves equality of kernel dimensions in (2).
It suffices that the dimensions of all finite joins of conjugates of \(\ker Y_F\) by group elements of the free factor belong to that lattice.
In particular the latter test only uses group elements in finitely many free letters at a time.

The assertions also apply in the following case.
Suppose \(\mathcal M\) is a square matrix algebra over \(\mathcal N(P)\) for a discrete group \(P\) with the group trace summed on matrix diagonals, the \(X_i\) and members of \(\mathcal U\) have entries over \(kP\) for a conjugation-stable subfield \(k\subseteq\mathbb C\), and the actual division closure of \(kP\) is a division ring.
Then one can take \(d_0=1\).
If all finite matrices over \(kP\) are of determinant class, \(\mathcal P(T^{1/2})\) is finite.

## Argument

### Logarithms with a fixed change of inputs

Use [the interior subordination and logarithm identities of C1287 (3)](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs), which use [Belinschi, Bercovici and Liu (3.7)](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis).
They hold here since they only require bounded positive operators free over a von Neumann subalgebra and \(s>0\).
Normalize the trace for subordination if necessary and use the original trace for logarithms.
The zero input case is immediate.

Thus there are \(C,H_i\) in the base with
\[
 \begin{split}
 D_i&=A_i+H_i,\qquad E(D_i^{-1})=C^{-1},\qquad C\ge H_i\ge s I,\\
 H_1+H_2&=C+sI,\qquad
 \ell(T+sI)=\ell(D_1)+\ell(D_2)-\ell(C).
 \end{split}                                                         \tag{4}
\]
The two individual expectation identities hold also in the second realization, by pairing against the common base.
Since \(A_2\) is supported on \(e\), \(D_2\) equals \(C\) on \(I-e\), with no off-diagonal terms between those two blocks.
Indeed there \(D_2=H_2\) is already in the base and the inverse identity determines it.

Work in the second realization.
The inequality \(H_1\ge sI\) gives
\[
 \begin{split}
 \ell(Y_F^*Y_F+sI)
    &\le \ell(D_1+F^*D_2 F)\\
    &=\ell(D_1)+\ell(D_2)+\ell(D_2^{-1}+F D_1^{-1}F^*).
 \end{split}                                                         \tag{5}
\]
For the order comparison integrate the trace derivative of the logarithm on the segment.
For the identity factor out \(D_1^{1/2}\) on both sides, interchange the Gram operators of \(D_2^{1/2}F D_1^{-1/2}\) after adding the identity, and factor out \(D_2^{1/2}\).
This uses [bounded multiplicativity and the trace derivative](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation).

Put \(D=C^{1/2}(D_2^{-1}+F D_1^{-1}F^*)C^{1/2}\).
This is the identity on \(I-e\), and
\[
           \mathrm t(eD)\le n_0(1+\|F\|^2).
\]
In fact the first term contributes \(n_0\) by (4).
For the second, \(F^* C F\le\|F\|^2 e C\) by commutation, so cycling against \(D_1^{-1}\) and applying (4) gives the bound.
Scalar Jensen on the spectral law in the \(e\) corner gives \(\ell(D)\le n_0\log(1+\|F\|^2)\), also immediate for a zero corner.
Combine this with (4) and (5) to obtain (1).

Divide (1) by \(\log s<0\) and take \(s\downarrow0\).
The ratios of logarithms tend to kernel dimensions by bounded convergence on the fixed spectral intervals.
This gives \(\nu(T)\le\nu(Y_F)\).
When equal, subtract the common kernel term before passing to the limit.
Monotone convergence off zero after using a fixed upper bound gives (2).

### Rank with free group coefficients

For a fixed list let \(K=\ker X_1\).
Use \(B_j=X_2u_j\) on this subspace.
Then
\[
     \nu(Y_F)=\max_{W\subseteq K}
             \left(d(W)-d\left(\sum_{j=1}^l B_j W\right)\right),       \tag{6}
\]
where the trials are projections over \(\mathcal M\).
The smallest maximizer is \(W_F\).

Indeed write \(p\) for the kernel projection of
\[
                        Z=\sum_j B_j\otimes g_j
\]
on the amplification of \(K\), so \(p\) projects onto \(\ker Y_F\).
The empty sum vanishes.
Let \(E_0\) take the partial trace on the free group.
Then \(W_F\) is the support of \(E_0(p)\), since a projection over the first algebra contains \(p\) on amplification precisely when it contains that support, by positivity and faithfulness.
In particular \(W_F\subseteq K\).

On any trial \(W\) the image of the restriction of \(Z\) lies in the amplification of \(V=\sum_j B_j W\).
The kernel within it has dimension at most \(\mathrm t(p)\), proving the upper bound on the right of (6).
Equality requires that kernel to be all of \(p\), so every maximizer contains \(W_F\).

Take now \(W=W_F\) and use as \(q\) the projection in \(V\) after amplification orthogonal to the image of \(Z|_W\).
On the free group Hilbert space define a contraction \(D_j'\) by
\[
             D_j'\delta_x=
             \begin{cases}
                -\delta_{xg_j^{-1}}, & x\text{ ends in }g_j
                                   \text{ in reduced form},\\
                 0,&\text{otherwise}.
             \end{cases}
\]
For left multiplication by the positive generators
\[
                     [g_i,D_j']=\mathbf1_{\{i=j\}}\pi_{\mathbb C\delta_1}.
\]
Indeed a nonempty reduced word keeps its last letter under left multiplication unless the entire word cancels, in which case that letter was negative.
At the empty word one obtains exactly the displayed contribution.
Using these operators on the second factor and the input and output copies, multiply the commutator of \(Z|_W\) by \(q\) on the left and \(p\) on the right.
Both terms vanish, since \(Zp=0\), \(q Z|_W=0\), and \(D_j'\) preserves the amplification of \(W\).
We obtain
\[
        0=q(B_j\otimes\pi_{\mathbb C\delta_1})p,\qquad
        0=E_0(q) B_j E_0(p).
\]
The second equality is the identity-to-identity matrix entry in the free group coordinates.
Since \(E_0(p)\) has dense range in \(W\), \(E_0(q)\) kills \(V\).
It is supported there, so \(q=0\).
The image thus has dimension \(d(V)\), proving equality in (6).

### Choosing a finite list

Start with the empty list.
Write \(\alpha=\nu(Y_F)\), \(W=W_F\) and \(V=\sum_j X_2u_j W\).
Suppose \(\alpha>\nu(T)\).
There must be \(u\in\mathcal U\) with \(X_2 u W\not\subseteq V\).
Otherwise take
\[
             Q=(I-e)\mathcal H+\sum_{u\in\mathcal U} u W
\]
on the input Hilbert space \(\mathcal H\) in the second realization before amplification.
The second term reduces all members of \(\mathcal U\) since the family is closed under products and adjoints.
Its projection belongs to \(e\mathcal B\) by hypothesis.
Thus \(P_Q\in\mathcal B\).
As \(e\in\mathcal U\) and \(X_2(I-e)=0\), we have \(W\subseteq Q\) and \(X_2 Q=V\).
It follows that
\[
        \alpha=d(W)-d(V)
           \le d(Q)-r(X_1 P_Q)-r(X_2 P_Q)\le\nu(T).
\]
The two ranks are the same in both realizations by taking Grams with \(P_Q\).
In the first realization the inequality on the right follows by intersecting the two kernels within \(Q\).
Their intersection lies in the kernel of \(T\).
This gives a contradiction.

Append the indicated \(u\) with a fresh generator.
The maximum in (6) cannot increase, and its old smallest maximizer now has strictly smaller objective.
If \(\alpha\) stays unchanged, the new smallest maximizer is an old maximizer, so strictly contains the former smallest one.
While \(\alpha>\nu(T)\), the pair \((d_0\alpha,d_0 d(W))\) therefore moves strictly in the order of decreasing first coordinate followed by increasing second coordinate.
Both are integers between one and \(b\) then, with the first at most the second.
There are at most \(b(b+1)/2\) such pairs.
By (1) the process must reach equality within the claimed length.

### Checking the two dimensions

The join of all conjugates of \(p\) by the free group is the amplification of \(P_{W_F}\).
Indeed it commutes with the free group, so lies in \(\mathcal M\otimes I\).
To see this take normal slices in the first position.
The slices are central in the free group algebra of bounded convolutions and therefore scalar, since square summability forces their group coefficients to vanish on the infinite nonidentity conjugacy classes.
These classes are infinite already by conjugation by unused free letters.
The join is the smallest such amplified projection containing \(p\), proving the claim.
Finite joins increase to this projection, so the common lattice on their dimensions gives both required dimensions by normality, using \(p\) itself for the first.

In the group case [C513](Yin_C_A0513_v1.md#statement) gives the division property on \(P\times\mathbb F_\infty\), and also determinant class on that group if assumed on \(P\).
Here the quotient is locally indicable, since a nontrivial subgroup of a free group acts freely on its Cayley tree and hence is free, as in [C377 v4](Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank).
Every kernel projection of a matrix over the group ring with coefficients in \(k\) is over the division ring.
Indeed elimination describes its kernel by a column basis and the inverse of the Gram matrix of this basis gives the projection.
The Gram matrix is invertible by full column rank and the faithful Hilbert space representation, using affiliated polar decomposition.
The same reasoning applies to spans of finitely many such subspaces, and dimensions are the numbers of basis columns by the same decomposition.
Consequently \(d_0=1\) works, and (2) with the selected list proves the last assertion.

## Current assessment

[Selected decision](#decision-reviewed-change-of-inputs)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-22T18:09 |
| status | open |
| reason | The logarithm comparison, free group rank test and selection bound await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both realizations, (1)–(3), both lattice tests, the length bound and the group case. |
| argument | [Argument](#argument) | Regularized comparison, dual system and partial trace, (6), the successive dimension changes and the group hypotheses. |
| dependency | [C1287](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) | General base subordination and logarithm identities at a positive regularization. |
| dependency | [BBL21 U001](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior identity over a general base. |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity and the trace logarithm derivative. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Division property and determinant class after tensoring by a free group. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) | Free group action on a tree with trivial stabilizers. |

### Decision reviewed-change-of-inputs

| Field | Value |
| --- | --- |
| date | 2026-12-22T18:13 |
| status | proved |
| reason | The review checks the uniform logarithmic cost, minimality in (6) and the two dimensions controlling selection. The statement now repeats the common unit and summed group trace conventions used in that review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both realizations, (1)–(3), both lattice tests, the length bound and the group case. |
| argument | [Argument](#argument) | Regularized comparison, dual system and partial trace, (6), the successive dimension changes and the group hypotheses. |
| dependency | [C1287](Yin_C_A1287_v1.md#the-cost-of-the-shared-inputs) | General base subordination and logarithm identities at a positive regularization. |
| dependency | [BBL21 U001](../audits/literature/BBL21/Yin_U001.md#upper-half-plane-subordination-without-a-kernel-hypothesis) | Interior identity over a general base. |
| dependency | [FK52 U001](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity and the trace logarithm derivative. |
| dependency | [C513](Yin_C_A0513_v1.md#statement) | Division property and determinant class after tensoring by a free group. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#the-specified-finite-index-kernel-is-free-of-finite-rank) | Free group action on a tree with trivial stabilizers. |
| review | [R1243](../audits/reviews/Yin_R_A1243_v1.md#finding) | The entire argument and all cited inputs at use, with the common input unit and the group trace summed on matrix diagonals in the group case. |
