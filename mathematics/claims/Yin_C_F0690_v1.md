---
author: Yin
---

# Rank reduction for perturbations with coupled channel coefficients

<a id="statement"></a>
## Finite matrices and the two ranks

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) the [power loss on repeated units](Yin_C_F0689_v1.md#statement) suggests retaining the off-diagonal entries that can accompany a diagonal perturbation.
We give a deterministic criterion with no semisimplicity, invertibility or independence assumption on the channel matrices.

Use \(m\) channels and a site space \(\mathbb C^N\), with a conjugation-invariant subspace \(U\).
Take any \(X\) on their tensor product, any \(m\)-square matrices \(A_j,B_j\) and numbers \(0\le \rho_j\le1\), \(1\le j\le l\).
Keep \(m,l\ge1\) fixed.
Use ordinary transpose and put
\[
 \begin{split}
     D(F)&=\sum_{j=1}^l \rho_j
                       (A_j\otimes F_j+B_j\otimes F_j^{\mathsf T}),\\
     K_r&=\max_F|\det(I+D(F)X)|,\qquad
       F_j=\pi_U F_j\pi_U,\quad\|F_j\|\le1,\quad
                                    \operatorname{rank}F_j\le r .     \tag{1}
 \end{split}
\]
Thus ranks and norms are imposed on site coefficients.
They need not bound the norms of the channel matrices.
Form the vertical stack
\[
 \begin{split}
    \mathcal B&=\operatorname{col}_{j=1}^l
                \big((\rho_j A_j\otimes I_N)X,\,
                      (\rho_j B_j\otimes I_N)X\big),\\
    b_h&=\inf_{P\in{\rm GL}_m(\mathbb C)}s_h^\downarrow\big(
       (I_{2l}\otimes P\otimes I_N)\mathcal B(P^{-1}\otimes I_N)\big).
 \end{split}                                                         \tag{2}
\]
Singular values decrease and are continued by zeros.
The similarity is taken **after** multiplying each channel coefficient into \(X\).

For every integer \(r\ge0\), \(h\ge1\), and \(H\ge1\) with \(b_h<H\),
\[
 \begin{split}
     K_r&\le (6\sqrt{2l}H)^{2lmr}\,
                           K_{\min(r,2m(h-1))},                       \tag{3}\\
     K_r&\le (1+K_{2m})^{2lmr}.                                      \tag{4}
 \end{split}
\]
The second bound requires no singular estimate.
In fact each nonzero eigenvalue of any \(D(F)X\) in (1) is an eigenvalue for another such choice with every rank at most \(2m\).
Its modulus is bounded by \(K_{2m}\).

Here is a sufficient derivative test for (4).
Write
\[
                S_j(u,w)=A_j\otimes u w^{\mathsf T}
                                       +B_j\otimes w u^{\mathsf T}.
\]
In each single insertion \(V=\rho_j S_j(u,w)\), take \(\|u\|,\|w\|\le1\) with at least one of the vectors in \(U\), permitting either endpoint.
For a polynomial \(p_X(\xi)\) of the physical pairings \(x_a^{\mathsf T}X_{ik} x_b\) in the \(N\)-square blocks of \(X\), keep all variable identifications in the initial unit balls, as in [the test with shared arguments](Yin_C_F0667_v1.md#statement).
Put \(\|p\|_X=\max_\xi |p_X(\xi)|\) there.
For each fixed \(b\ge1\) there is a finite list of such forms, with coefficients polynomial in the entries of the \(A_j,B_j\), independent of the \(\rho_j\), with the following property.
Assume
\[
  \dim\ker X<N,\qquad \operatorname{rank}X\ge2m,\qquad
   \max_\xi |D p_X(\xi)[X V X]|\le H_1\|p\|_X                         \tag{5}
\]
for the list, \(H_1\ge1\), and every single insertion above.
All channel coefficients are held fixed in this differentiation.
Then
\[
                              K_b\le C H_1^C,                          \tag{6}
\]
where the list sizes, degrees and constants depend only on \(m,l,b\).
The conclusion uses the norm as evaluated even for very ill-conditioned channel matrices.
The premise on (5) for these forms may be stronger than knowing it separately for a fixed scalar family unrelated to the channel coefficients.

In particular, suppose \(N\le C n\) and for \(h\ge C_0\log n\) through \(n\),
\[
       \log^+ b_h\le C\log(e n/h)+
                  C_n\log^+(C m_n/h)+C,\qquad
       C_n\ge0,\quad C_n m_n=o(n).                                   \tag{7}
\]
For \(r=o(n)\), (5) with \(b=2m\) and \(\log H_1=o(n/\log n)\) gives \(\log K_r=o(n)\).
This implication is pointwise and is uniform wherever the displayed bounds are uniform.
If there is also a fixed \(h_0\) with \((1+\log^+ b_{h_0})\log n=o(n)\), it suffices to have \(\log H_1=o(n)\) using \(b=\max(1,2m(h_0-1))\).
The bounds make no claim of (5) or (7) for any specific random pencil.

<a id="argument"></a>
<a id="rank"></a>
## Compression on the site coefficients

We adapt [the weighted rank calculation](Yin_C_F0666_v1.md#reduction).
Use, for a given \(P\) in (2), its displayed stack \(Z\), and let \(L(F)\) be the horizontal concatenation of the \(2l\) maps \(I_m\otimes F_j,\ I_m\otimes F_j^{\mathsf T}\), in that order per index.
Then
\[
                 L(F) Z=(P\otimes I_N)D(F)X(P^{-1}\otimes I_N).
\]
In particular \(\|L(F)\|\le\sqrt{2l}\), and its rank is at most \(2lmr\).

We first give the elementary simultaneous restriction used twice below.
For \(F\) as in (1) and prescribed scalar site vectors spanning subspaces \(V_j,W_j\) of dimension at most \(k\) each, we can keep all the actions \(F_j|_{V_j}\) and \(F_j^{\mathsf T}|_{W_j}\) with ranks at most \(\min(r,2k)\).
Project \(V_j,W_j\) into \(U\) first, which keeps the tests equivalent because \(U\) is conjugation invariant.
For the resulting spaces put
\[
       P_j=\pi_{V_j+\overline{F_j^{\mathsf T}W_j}},\qquad
       Q_j=\pi_{F_j V_j+\overline{W_j}},\qquad
                        F_j'=Q_j F_j P_j.
\]
Then \(F_j'\) has the claimed rank and support and is contractive.
It agrees with \(F_j\) on \(V_j\).
The transpose agrees on \(W_j\) since \(Q_j^{\mathsf T}\) fixes \(W_j\) and \(P_j^{\mathsf T}\) fixes \(F_j^{\mathsf T} W_j\).

Choose \(P\) with \(s_h^\downarrow(Z)<H\) and write \(Z=Z_0+D_1 D_2^*\) with \(\|Z_0\|\le H\), the two factors having at most \(h-1\) columns.
For \(|t|=1/(2\sqrt{2l}H)\) set
\[
        R=(I+t L(F) Z_0)^{-1}t L(F) D_1 .
\]
Then \(R=t L(F)(D_1-Z_0 R)\).
Apply the restriction to all \(m\) channel components of the at most \(h-1\) columns of \(D_1-Z_0R\) in each of the two slots per \(j\), with \(k=m(h-1)\).
This leaves \(R\) unchanged by the displayed equation and invertibility for the new contractions as well.
Hence in
\[
             \det(I+t L(F) Z)=
                     \det(I+t L(F) Z_0)\det(I+D_2^*R)
\]
the second factor is fixed.
For the original and new coefficients the modulus of the first factor lies between \(2^{-2lmr}\) and \((3/2)^{2lmr}\), by the norm and rank bounds.
Thus on this circle the original modulus is at most \(3^{2lmr} K_{\min(r,2m(h-1))}\), using the allowed coefficients \(tF'_j\).
The determinant has degree at most \(2lmr\) in \(t\), and applying the maximum principle to the reversed polynomial gives (3).

For (4) take \(P=I_m\) and a nonzero eigenvector \(v\) of \(L(F)Z\).
Use the restriction with \(k=m\) on the channel components in the slots of \(Zv\).
It keeps the eigenvector and eigenvalue exactly.
For any eigenvalue \(\lambda\) so obtained the determinant with \(tF'\) has factor \(1+t\lambda\).
Replace this factor by \(t+\bar\lambda\).
On the unit circle the modulus is unchanged and the constant term of the new polynomial has modulus \(|\lambda|\).
The maximum principle and the rank bound on \(F'\) therefore give \(|\lambda|\le K_{2m}\).
At most \(2lmr\) eigenvalues of the original product are nonzero with multiplicity.
Multiplying their bounds after adding one proves (4).

<a id="derivative"></a>
## Finite derivative list for a channel pencil

Use the [commuting derivatives](Yin_C_F0650_v1.md#derivatives) obtained by substituting \(X[R]=X(I-R X)^{-1}\) and differentiating once in each variable for \(R=\sum t_i V_i\) at zero.
Call a list allowed if there is at most one unrestricted endpoint in the entire list.
For each fixed form \(p\) and fixed order \(q\), we have the following consequence of (5) for a finite enlarged list,
\[
           \max_\xi|\partial_{V_1}\cdots\partial_{V_q}p_X(\xi)|
                                   \le C H_1^C\|p\|_X                 \tag{8}
\]
on all allowed lists of that length.
The construction is the [mixed derivative induction](Yin_C_F0667_v1.md#mixed).
We check it here for arbitrary channel entries.

At a step from order \(q\ge1\) to \(q+1\) take the first insertion fully restricted and fix its channel index \(j\).
Use the **unweighted** bilinear function \(L_\xi(x,y)=\partial_{S_j(x,y)}p_X(\xi)\) and its minors
\[
                  d_i=\det[L_\xi(x_k,y_t)]_{k,t=1}^i,\qquad d_0=1
\]
with independent new arguments and the same \(\xi\).
The rank of \(L_\xi\) in its two arguments is at most \(2m\) times the number of occurrences of pairings in the polynomial, uniformly in the channel entries.
Indeed the derivative on each pairing is the sum of two bilinear forms on the \(m\)-component lists of contractions with the two endpoints, through \(A_j\) and \(B_j\).
Each has rank at most \(m\).
The minors up to one more than this bound are new forms of the same kind with coefficients polynomial in the channel entries.
Use the lower orders for them and \(p\), over the finitely many choices of \(j\).
Order one uses (5) itself.

Let \(r_*\) be the actual maximum rank of \(L_\xi\).
Take the simultaneous choice of \(\xi,x_k,y_t\) in [the polynomial selection argument](Yin_C_F0650_v1.md#argument) for the nonzero minors \(d_1,\ldots,d_{r_*}\) and the desired derivative with the actual endpoints fixed.
Here the constants depend on the degrees and counts alone, also with coefficients depending on the channel matrices.
The pivot minors have moduli at least a fixed multiple of their respective norms.
The minors of order \(r_*+1\) and all their derivatives in the remaining \(q\) variables vanish in the square-free Taylor ring by (8) through order \(q\).
This handles \(r_*=0\) as well.
The [pivot expansion](Yin_C_F0650_v1.md#pivots) at the chosen list in that ring reads
\[
    \rho_j L_\xi(u,w)=\sum_{i=1}^{r_*}\rho_j (d_i/d_{i-1})
                          (d_i[u]/d_i)(d_i[w]/d_i),
\]
with substitution in \(X\) understood, replacing the last row or column for the indicated endpoint.
Both replaced ratios, the pivot ratio divided by its constant term and its normalized reciprocal have coefficients bounded by \(C H_1^C\), by the lower orders and the chosen lower bounds for the pivots.
For any subset of at most \(q-1\) of the remaining directions, all fully restricted, the derivative of either replaced ratio times \(\rho_j|(d_i/d_{i-1})(0)|\) is bounded by \(C H_1^C\|p\|_X\).
Indeed the [cofactor expansion with one free endpoint](Yin_C_F0650_v1.md#restriction) uses \(\rho_j L_\xi(u,y_t)\) or \(\rho_j L_\xi(x_k,w)\), each an actual derivative in (5).
It uses derivatives of \(p\) of orders at most \(q\), including that one, and normalized smaller minors.
At least one of the two ratios receives such a subset in every term of the product rule, since at most one direction can have an unrestricted endpoint.
This proves (8) with constants independent of the pivot sizes, the weights and the channel entries.

<a id="trace"></a>
## Completing the two sides

For each \(N\)-vector \(u\) put \(I(u)=I_m\otimes u\), with \(m\) columns.
Use free lists \(Y,W\) of \(m\) columns each in the full \(mN\) space, every site component column in each channel being a separate unit-ball argument.
Set
\[
           R'=[I(u),Y],\qquad L^{\mathsf T}=[W,I(u)],\qquad
                  p_X(u,Y,W)=\det(L X R').
\]
This test has positive norm by [the completion argument](Yin_C_F0667_v1.md#test) with \(r=s=m\).
Indeed \(\dim\ker X<N\) ensures \(XI(u)\) has full column rank at some \(u\), since otherwise testing all coordinate \(u\)'s gives \(N\) independent null vectors.
The same applies to \(X^{\mathsf T}I(u)\).
One \(u\) works for both by the product of two nonzero minor polynomials.
In \(\operatorname{ran}X\) extend \(\operatorname{ran}XI(u)\) to a \(2m\)-space where \(I(u)^{\mathsf T}\) has rank \(m\), first lifting a basis of the missing image and then using \(\operatorname{rank}X\ge2m\).
Take preimages of the extra columns in \(Y\), complete the rows by \(W^{\mathsf T}\), and rescale into the balls.

For \(V=\rho_j S_j(u,w)\) use \(S_j=R'P'+Q'L\) with the top \(m\) rows of \(P'\) equal to \(A_j I(w)^{\mathsf T}\), the last \(m\) columns of \(Q'\) equal to \(I(w)B_j\), and the rest zero.
Modulo \(t^2\),
\[
       LX[tV]R'=(I+t\rho_j LXQ') (LXR') (I+t\rho_j P'XR').
\]
This gives \(\partial_V p_X=p_X\operatorname{Tr}(VX)\), holding also at zero values of the determinant.
No inverse of \(A_j\) or \(B_j\) occurs.

For a coefficient list \(F\) of rank at most \(b\) per member in (1), put \(D=D(F)\), \(L_0=2lmb\).
Singular decomposition within \(U\) writes \(D\) as a sum of at most \(lb\) actual insertions with both endpoints restricted and scalar factors of modulus at most one.
Here conjugates of right singular vectors stay in \(U\).
Apply (8) to the completion determinant through order \(L_0\).
For \(V=\rho_j S_j(u,w)\) with \(w\) restricted and \(u\) free, differentiate the trace identity \(k\) times along \(D\), for \(0\le k<L_0\).
The [power trace induction](Yin_C_F0667_v1.md#powers) gives
\[
                   |\operatorname{Tr}(V\partial_D^k X)|\le C H_1^C .
\]
In detail the left derivative costs at most \(C H_1^C\|p\|_X\) by (8) and expansion of each \(D\).
The lower trace derivatives on the right obey the same bound after multiplication by the appropriate derivatives of \(p\), by induction on \(k\).
The remaining product of \(p_X\) and the desired trace is bounded uniformly in \(u,Y,W\).
The simultaneous polynomial choice for these factors cancels \(\|p\|_X>0\).
All insertions are fixed during differentiation, even with \(u\) used in the test itself.
Finally \(\operatorname{Tr}((DX)^i)=\operatorname{Tr}(D\partial_D^{i-1} X)/(i-1)!\).
Apply the preceding bound after expanding the outer \(D\).
Newton's identities bound the determinant coefficients through order \(L_0\), exhausting the degree.
This proves (6).

<a id="sequence"></a>
## Reducing a sublinear rank to a bounded one

Use (3) while \(r\ge 8m(C_0+1)\log n\), with \(h=1+\lfloor r/(4m)\rfloor\) and \(H=2\max(1,b_h)\).
For brevity keep \(r\) for the current rank.
The new rank is at most \(r/2\) and the loss in log is bounded by
\[
           C' r\left(1+\log(e n/r)+C_n\log^+(C' m_n/r)\right)
\]
using (7).
Starting at \(r_0=o(n)\), the sum of the first two terms costs \(O(r_0\log(e n/r_0))=o(n)\) for positive \(r_0\) by geometric summation.
The last term costs \(O(C_n m_n)=o(n)\) by summing on the dyadic intervals below \(C'm_n\).
This leaves rank \(O(\log n)\).
Now (4) and (6) at \(2m\) give the first assertion under (7).
If the fixed index estimate is available use (3) once more at that index, then (6) at the stated fixed rank.
All reductions preserve the full coefficient restrictions in (1).
This completes the proof.

## Current assessment

[Selected decision](#decision-coupled-rank-reviewed)

## Assessment history

### Decision coupled-rank-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:04 |
| status | open |
| reason | Compressing each coefficient on both sides preserves either the low-rank inverse factor or one prescribed eigenvalue. The reductions and the derivative criterion for this coupled family await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Coupled channel matrices](#statement) | Both rank reductions, eigenvalue preservation, the finite derivative criterion and the two asymptotic implications. |
| argument | [Restricting both slots](#argument) | Whole proof including the simultaneous restrictions, derivatives, power traces and logarithmic cutoff. |
| support | [Derivative argument](#derivative) | Induction with all channel matrices held fixed. |
| support | [Completion](#trace) | Full channel determinant with the same vector on both sides. |
| support | [Ranks](#sequence) | Summing the losses from a sublinear rank to the finite test. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role of the determinant bound on singular samples. |
| support | [power loss on repeated units](Yin_C_F0689_v1.md#statement) | Motivation for allowing off-diagonal entries. |
| dependency | [the test with shared arguments](Yin_C_F0667_v1.md#statement) | Initial unit balls and the common variable conventions. |
| dependency | [the weighted rank calculation](Yin_C_F0666_v1.md#reduction) | Projection on two slots in the previous rank calculation. |
| dependency | [commuting derivatives](Yin_C_F0650_v1.md#derivatives) | Taylor convention for mixed insertions. |
| dependency | [mixed derivative induction](Yin_C_F0667_v1.md#mixed) | Use of both argument orders with the scalar weight kept out of the minors. |
| dependency | [the polynomial selection argument](Yin_C_F0650_v1.md#argument) | Simultaneous choices with degree-dependent constants. |
| dependency | [pivot expansion](Yin_C_F0650_v1.md#pivots) | Expansion by nonzero pivots in a truncated Taylor ring. |
| dependency | [cofactor expansion with one free endpoint](Yin_C_F0650_v1.md#restriction) | Ratio bound using one restricted and one possibly free endpoint. |
| dependency | [the completion argument](Yin_C_F0667_v1.md#test) | Free rows and columns giving a nonzero test. |
| dependency | [power trace induction](Yin_C_F0667_v1.md#powers) | Cancellation by simultaneous choice and recovery of all power traces. |

### Decision coupled-rank-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T05:10 |
| status | proved |
| reason | The independent review verifies the simultaneous restrictions of the two transpose actions and the compression for each individual eigenvalue. The cofactor and trace arguments retain all common variables and single weights, giving both stated implications for the coupled maximum. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Coupled channel matrices](#statement) | Both rank reductions, eigenvalue preservation, the finite derivative criterion and the two asymptotic implications. |
| argument | [Restricting both slots](#argument) | Whole proof including the simultaneous restrictions, derivatives, power traces and logarithmic cutoff. |
| support | [Derivative argument](#derivative) | Induction with all channel matrices held fixed. |
| support | [Completion](#trace) | Full channel determinant with the same vector on both sides. |
| support | [Ranks](#sequence) | Summing the losses from a sublinear rank to the finite test. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Role of the determinant bound on singular samples. |
| support | [power loss on repeated units](Yin_C_F0689_v1.md#statement) | Motivation for allowing off-diagonal entries. |
| dependency | [the test with shared arguments](Yin_C_F0667_v1.md#statement) | Initial unit balls and the common variable conventions. |
| dependency | [the weighted rank calculation](Yin_C_F0666_v1.md#reduction) | Projection on two slots in the previous rank calculation. |
| dependency | [commuting derivatives](Yin_C_F0650_v1.md#derivatives) | Taylor convention for mixed insertions. |
| dependency | [mixed derivative induction](Yin_C_F0667_v1.md#mixed) | Use of both argument orders with the scalar weight kept out of the minors. |
| dependency | [the polynomial selection argument](Yin_C_F0650_v1.md#argument) | Simultaneous choices with degree-dependent constants. |
| dependency | [pivot expansion](Yin_C_F0650_v1.md#pivots) | Expansion by nonzero pivots in a truncated Taylor ring. |
| dependency | [cofactor expansion with one free endpoint](Yin_C_F0650_v1.md#restriction) | Ratio bound using one restricted and one possibly free endpoint. |
| dependency | [the completion argument](Yin_C_F0667_v1.md#test) | Free rows and columns giving a nonzero test. |
| dependency | [power trace induction](Yin_C_F0667_v1.md#powers) | Cancellation by simultaneous choice and recovery of all power traces. |
| review | [Independent review](../audits/reviews/Yin_R_F0694_v1.md#finding) | Independent review of the two rank reductions and the derivative test for coupled channel coefficients. |
