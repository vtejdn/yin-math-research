---
author: Yin
---

# Two independent directions among the merged endpoints of extra relations

## Statement

Use the two local pencils of a proposed complete traceless system and a marked cover \(H\to G\) as in the [two-direction matrix bound](Yin_C_A0361_v1.md#two-dual-columns-and-the-finite-matrix-bound).
In particular \(H\) can be the quotient of the free marking by the normal closure of the maximal root of one known relation.
Choose either side \(K,L\) for which the reference projection \(P_H=\operatorname{proj}\ker K_H^*\) satisfies \(P_H L=0\).
Here \(L\) has two columns.
Let \(Z>0\) be the numerical Gram matrix of the two dual columns on that side, and write \(L'=L Z^{1/2}\).
The positive lower bound on the original group is \(\mathbb E_G((L')^*P_G L')\succeq I_2\), with group trace applied entrywise.

For \(m\ge1\), choose \(C\) as in the cited bound and take
\[
             W=(I-K_H K_H^*/C)^m L'.
\]
The sum of the extra returns at order \(2m\) is the difference of the two endpoint Gram matrices of \(W\), one after merging its \(H\) coefficients over \(G\) and one before merging.
Each row at one original group endpoint contributes a Hermitian difference with at most one positive eigenvalue.
At every order for which \(\epsilon=\|\mathbb E_H(W^*W)\|<1/k\), for some positive integer \(k\), the folded rows having more than \(k\) contributing reference endpoints must span both directions.
Their two-row determinants have total squared modulus at least \((1-k\epsilon)^2\).
These conclusions hold at every sufficiently large order for each fixed \(k\).
Since a matrix coordinate and an original group element index each row, two independent rows can occur at the same group element.

More generally, either direction can be excluded at one finite order when its exact regrouped Gram matrix falls below the normalized lower bound on that direction.
Fitting all corrections on a specified finite support after merging gives a sharper test and an explicit positive term to subtract.
The last section exhibits nonabelian common loop groups and genuine common path labels for which the selected-side extra-return matrix is positive definite at every sufficiently large order.
The other side of the regular rank test fails in this example.

## The signed endpoint calculation

All group coefficients below have already been collected in \(H\).
For each output row \(a\) and each original endpoint \(g\), let \(J_e\) be the set of \(h\in H\) above \(g\) with nonzero row \(r_{a,h}=W(h)_{a,:}\), where \(e=(a,g)\).
Put \(n_e=|J_e|\), \(u_e=\sum_{h\in J_e}r_{a,h}\) and \(M_e=\sum_{h\in J_e}r_{a,h}^*r_{a,h}\).
Use just the occupied pairs.
Group Parseval gives
\[
       M_H=\mathbb E_H(W^*W)=\sum_e M_e,\qquad
       M_G=\mathbb E_G(W_G^*W_G)=\sum_e u_e^*u_e.
\]
Here \(W_G\) is the evaluated polynomial on \(G\).
Their difference sums the cross terms \(r_{a,h}^*r_{a,h'}\) over unequal reference endpoints above the same \(g\).
Indeed \(h^{-1}h'\) is exactly a relation of \(G\) surviving in \(H\).
The result is the relative heat matrix of the preceding theorem with exponent \(2m\), conjugated by \(Z^{1/2}\).
No coefficient canceled in the cover is counted a second time.
Elementary expansion gives the exact identity
\[
 M_G-M_H=\sum_e\left[(n_e-1)M_e
    -\sum_{\{h,h'\}\subset J_e}
        (r_{a,h}-r_{a,h'})^*(r_{a,h}-r_{a,h'})\right].             \tag{1}
\]
Each bracket also equals \(u_e^*u_e-M_e\), which is nonpositive on the kernel of the row \(u_e\).

By spectral calculus at \(G\), \(M_G\succeq\mathbb E_G((L')^*P_G L')\succeq I_2\).
At \(H\), \(M_H\to0\) entrywise and in numerical norm.
Cauchy--Schwarz gives \(u_e^*u_e\preceq n_e M_e\).
The sum over \(n_e\le k\) is therefore bounded above by \(k\epsilon I_2\).
For the remaining rows \(D_k\) one obtains
\[
       \sum_{e\in D_k}u_e^*u_e\succeq(1-k\epsilon)I_2,\qquad
       \sum_{\{e,f\}\subset D_k}
           \left|\det\begin{pmatrix}u_e\\u_f\end{pmatrix}\right|^2
                            \ge(1-k\epsilon)^2\quad(k\epsilon<1).
\]
The second formula is Cauchy--Binet applied to the two-column stack.
In particular the second largest occupied row multiplicity is at least \(1/\epsilon\) whenever \(0<\epsilon<1\).
Indeed remove one largest row, choose a unit input direction in its kernel and use the remaining multiplicity bound there.
These are necessary conditions jointly at the same order.
If the signed sum in (1) added to \(M_H\) falls below the identity on some direction, or the displayed determinant bound fails, this rules out the given data at that order.

## Fitting corrections on both finite endpoint lists

The same Gram lower bound works for any polynomial residual \(W=L'-K_H U\), since \(P_G W_G=P_G L'\).
The heat polynomial above has this form by telescoping.
Choose any finite set \(J\subset H\) of correction locations.
For \(\Lambda=H,G\), write \(J_\Lambda\) for its image and use all element and row coordinates on \(\{1\}\cup(\operatorname{supp}K_\Lambda)J_\Lambda\) as output coordinates.
Let \(T_\Lambda\) be the ordinary finite convolution matrix from inputs supported in \(J_\Lambda\) to these outputs, and \(l_\Lambda\) the two columns \(L'\) supported at the identity.
The matrix
\[
            \Theta_\Lambda=l_\Lambda^*(I-T_\Lambda T_\Lambda^\dagger)l_\Lambda
\]
is the least residual Gram in positive-semidefinite order among all such corrections.
This follows by orthogonal projection on the finite column space, including when \(T_\Lambda\) is singular.
The adjoint here and throughout finite regression is ordinary complex conjugate transpose.
The regular kernel projection kills every corrected convolution term, so \(\Theta_G\succeq I_2\) under the proposed system.

Take the fitted residual \(W\) on \(H\) and fold its coefficient rows to \(G\), forming the matrix \(U_{\rm fold}\) of rows \(u_e\) and filling absent rows with zero on the full output list.
When an output of \(K_H\) cancels completely under evaluation, any resulting location outside the indicated \(G\) list has zero folded residual.
One may therefore use the entire image of the \(H\) output list on \(G\).
The folded fit is a correction on \(J_G\).
Fitting once more gives precisely
\[
      \Theta_G-\Theta_H=(M_G-M_H)
              -U_{\rm fold}^*(T_G T_G^\dagger)U_{\rm fold},          \tag{2}
\]
where the signed first term is (1) for the reference fitted residual.
Formula (2) yields an exact finite comparison of the optimized Grams on the chosen lists.
Taking \(J\) large enough to contain the correction of a heat polynomial whose reference Gram is small makes \(\|\Theta_H\|\) at most that same bound.
Counts and signed sums on either list require the actual identifications at the finitely many words used, or proofs of the needed bounds on them.

## A nonabelian example for the selected-side bound

Take the free marking on \(a,b,c,s\), the known relator \(s(ab)^{-1}\), which is not a proper power, and the reference group \(H\) obtained by imposing it.
Then \(H\) is free on \(a,b,c\).
Impose the further relation \(c=ba\) to obtain \(G\) free on \(a,b\).
All original letters have distinct nonidentity values in \(G\).
Use the affine pencil
\[
 K_0=\begin{pmatrix} b&0&c\\-1&a&0\\0&-1&-1\end{pmatrix},
 \quad T=I_3+e_1 e_2^{\mathsf T},\qquad
 A=\operatorname{diag}(TK_0,TK_0)V ,
\]
with \(V\) the unitary six-square Fourier matrix with constant first column and with anchors \(e_1,e_4\).
The left kernel rows of \(K_0\) satisfy \(v_1=v_0 b,\ v_2=v_1 a=v_0 c\), indexing these three entries from zero.
In \(H\), \(ba-c\) has zero left kernel because a nontrivial infinite-order group element acts as bilateral shifts, giving zero projection \(P_H\).
In \(G\) the left kernel of \(TK_0\) has the row generator \(d=(1,b-1,c)\), since \(dT=(1,b,c)\).
The first diagonal entry of its source row-space projection \(d^*(dd^*)^{-1}d\) is \((4-b-b^{-1})^{-1}\succeq I/6\).
The two-coordinate projection Gram for \(A\) is therefore a scalar multiple of \(I_2\) with scalar at least \(1/6\).
The two copies have identical heat coefficients in the two diagonal blocks of \(AA^*\).
For unwhitened coordinate columns the exact folded Gram minus the reference Gram thus dominates \(I_2/12\) at every sufficiently large common heat order.
All extra relations here belong to the normal subgroup of \(H\) generated by \(c(ba)^{-1}\).

For the other graph take \(B\) with top block \(I_2\) and bottom row \((1+a+b,1+a+b)\), using both column anchors.
Every constant anchor product, including the three prescribed traceless combinations, is a constant left multiple of \(B\).
In the first column of \(A\) the two distinguished rows both have \((b-1+a+c)/\sqrt6\).
Consequently paths through this column with the identity labels connect the two anchors, and the closed-path group at the first anchor contains \(a,b\) by comparing the parallel edges.
On the column graph of \(B\) its bottom row supplies the identity path label between anchors and the same two loop generators.
In \(G\) the two closed-path groups therefore intersect in the entire nonabelian free group, and the actual common open label precludes separation in every finite quotient.
The positive selected-side comparison coexists with these graph properties and the three formal coefficient identities.
The full [same-group criterion](Yin_C_A0358_v1.md#statement) also requires the second stacked regular increment.
Here the leading identity in \(B\) gives \(\ker B=0\) and that increment is zero.
This example is a calibration of the selected-side endpoint test and supplies no complete traceless system.

## A deficit on the difference direction and the exact traceless coefficient test

With the same \(H,G,K_0,T,V\), replace the second \(TK_0\) block by \(I_3\) and multiply the resulting pencil on the left by the orthogonal matrix which acts by the real Hadamard matrix \(2^{-1/2}\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)\) on rows one and four and fixes the others.
Keep \(e_1,e_4\) as anchor columns and keep \(B\) with its leading identity.
At every heat order the two-coordinate difference between original and reference Grams is \(d_m\left(\begin{smallmatrix}1&1\\1&1\end{smallmatrix}\right)/2\).
Indeed before rotation the second block has exactly the same heat operator on both groups and the first root contributes a scalar difference \(d_m\) tending to at least \(1/6\).
Here the right-hand Fourier unitary cancels from \(AA^*\).
Thus \(d_m>0\) eventually while the signed excess vanishes on the single difference direction for all \(m\).
For any proposed strict two-coordinate lower bound on the relative heat matrix after the reference cutoff, this is an exact finite obstruction.
In the first column the two rotated anchor rows have coefficients proportional to \(a+b+c-1+1\) and \(a+b+c-1-1\).
In particular both have the label \(b\), giving an identity path between them, and row four has a parallel identity label and labels \(a,b\).
Thus both distinguished closed-path groups on this side contain \(G\), as do those of \(B\).
The rank-one deficit is a property of the signed excess and does not require separating open path labels.

One can strengthen the positive example with two copies of \(TK_0\) to have exactly the traceless inverse image in the formal coefficient test.
Let \(P_a=\operatorname{diag}(1,-1)\), \(P_b=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)\), \(P_c=I_2\), \(P_s=P_aP_b\).
These unitary matrices respect the reference marking.
Let \(A_p\) be the horizontal concatenation of the four blocks \(X_gI_2-P_g\), and \(B_p\) their vertical stack.
Use \(A'=\operatorname{diag}(A,A_p)\) and \(B'=B_p\), initially with first anchors \(\alpha_i'=(\alpha_i,e_i)^{\mathsf T}\) in block column notation, and with second anchors \(e_i^{\mathsf T}\).
For any target \(C\) with two columns the constant affine equation \(A' U+V' B_p=C\) is equivalent to \(C=A'_0 U+\sum_g A'_g U P_g\), by equating the degree-one coefficients.
On the top block this linear map is surjective.
Indeed for \(K_0\) a kernel element has row vectors \(u_1=u_2 P_a,\ u_3=-u_2,\ u_2(P_aP_b-P_c)=0\).
The last numerical matrix is invertible since \(P_aP_b\) has eigenvalues \(i,-i\), and the map is square.
The constant invertible coordinate changes preserve this surjectivity.
On the bottom block the image is the sum of the commutator spaces \(\{U_gP_g-P_gU_g\}\).
Its annihilator under the numerical trace pairing consists of the matrices commuting with all \(P_g\), hence consists of the scalars, so this image is \(\mathfrak{sl}_2(\mathbb C)\).
Consequently an anchor combination with coefficient matrix \(\Lambda\) passes exactly for \(\operatorname{tr}\Lambda=0\).

To restore coordinate anchors subtract row one from row seven and row four from row eight of \(A'\), and perform the same constant operation on its anchor columns.
The two anchored rows of \(A\) retain their support.
The summand \(A_p\) has full regular row rank on \(H,G\) because its \(cI-I\) block is an affiliated unit.
Thus every left kernel row before shearing has zero bottom pair, and multiplying by the inverse shear leaves every such row unchanged.
The limiting root Gram on \(G\) is consequently the same as in the two-copy positive example and the reference projection is still zero, giving a signed lower bound \(I_2/12\) at all sufficiently large common orders.
On the column graph of \(B_p\) each anchor has loop labels generating \(a,c\), from the terms of its diagonal blocks, and the \(b\)-block connects the two anchors.
Since \(c=ba\) in \(G\), these loops generate all of \(G\) and the open label sets are all of \(G\) on both graphs.
The \(cI-I\) block also gives \(B_p\) full column rank, so the second stacked regular increment remains zero.

## Assessment history

### Decision folding-and-refitting-the-two-endpoint-columns

| Field | Value |
| --- | --- |
| date | 2026-11-28T14:28 |
| status | proved |
| reason | Rowwise Gram identities and projection onto finite convolution images give the determinant bound and distinguish the two calibrated ranks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Rowwise Gram identities and projection onto finite convolution images give the determinant bound and distinguish the two calibrated ranks. |
| argument | [The signed endpoint calculation](#the-signed-endpoint-calculation) | Exact signed fiber contributions and the two-row determinant bound. |
| argument | [Fitting corrections on both finite endpoint lists](#fitting-corrections-on-both-finite-endpoint-lists) | Least-squares corrections before and after folding. |
| argument | [A nonabelian example for the selected-side bound](#a-nonabelian-example-for-the-selected-side-bound) | Positive two-copy example with coincident original labels. |
| argument | [A deficit on the difference direction and the exact traceless coefficient test](#a-deficit-on-the-difference-direction-and-the-exact-traceless-coefficient-test) | The rotated deficit and the exact traceless inverse image. |
| dependency | [Two dual columns and the finite matrix bound](Yin_C_A0361_v1.md#two-dual-columns-and-the-finite-matrix-bound) | A suppressed pair of anchor columns and its dual Gram lower bound. |
| dependency | [Statement](Yin_C_A0358_v1.md#statement) | The two formal and regular tests used to assess the examples. |
| review | [Folding and refitting the two endpoint columns](../audits/reviews/Yin_R_A0247_v1.md#folding-and-refitting-the-two-endpoint-columns) | Independent review of the fixed proof and its used interfaces. |

## Current assessment

[Selected decision](#decision-folding-and-refitting-the-two-endpoint-columns)
