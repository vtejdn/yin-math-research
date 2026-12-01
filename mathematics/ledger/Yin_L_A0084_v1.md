---
author: Yin
---

# Cross-side coefficient blocks and the missing kernel transport

This is one bounded cross-side pairing check under the accepted [C193 v9](../claims/Yin_C_A0193_v9.md#decision-reviewed-common-kernels).
It uses the original mixed list \((g,g,k)\), its actual \(C_2\) character and its two simultaneous endpoint triples.
It does not replace either endpoint triple by independently chosen fractions.
The calculation below reaches an exact reformulation of the original balanced tensor rank, but no new restriction on the two operator-kernel stacks.
That limitation is part of the result.

## Original planes and their actual two-by-two blocks

Use \(H=\langle h\rangle\), \(B=\mathbb C(h)\), \(U=U_G\), \(D=D_G\), and the original witness hypotheses of C193 v9.
Under its hypothetical nonmembership \(u\notin D\), exactly three external primitive pairs remain:
\[
 (l_i,r_i,g_i),\qquad (g_1,g_2,g_3)=(g,g,k).
\]
Their balanced boundaries are
\[
 t_i=l_i g_i\otimes_B r_i-l_i\otimes_B g_i r_i.
\]
Write
\[
 E_i=l_i(B+g_iB),\qquad F_i=(B+Bg_i)r_i.
\]
The \(E_i\) are right \(B\)-planes, the \(F_i\) are left \(B\)-planes, and on each side every pair is complementary in a four-dimensional total space.

Choose a right \(B\)-basis \(e_3=(w_3,z_3)\) of \(E_3\) and project it onto \(E_1,E_2\).
This gives bases \(e_i=(w_i,z_i)\) of \(E_i\) with
\[
                             e_3=e_1+e_2.            \tag{1}
\]
Choose a left \(B\)-basis \(f_3=(v_3,t_3')^{\mathsf T}\) of \(F_3\) and project it onto \(F_1,F_2\).
This gives bases \(f_i=(v_i,t_i')^{\mathsf T}\) with
\[
                             f_3=f_1+f_2.            \tag{2}
\]
The temporary prime on \(t_i'\) distinguishes the basis vector from the boundary tensor \(t_i\).

There are actual matrices \(R_i,S_i\in\operatorname{GL}_2(B)\) determined by these bases:
\[
 e_i=(l_i,l_i g_i)R_i,\qquad
 f_i=S_i\begin{pmatrix}r_i\\g_i r_i\end{pmatrix}.
                                                               \tag{3}
\]
For example, the columns of \(R_i\) are the right \(B\)-coefficients of the actual elements
\[
 w_i=l_i d_i,\qquad z_i=l_i n_i,\qquad d_i,n_i\in B+g_iB.
\]
The rows of \(S_i\) are the left \(B\)-coefficients of
\[
 v_i=\alpha_i r_i,\qquad t_i'=\beta_i r_i,\qquad
 \alpha_i,\beta_i\in B+Bg_i.
\]
The binomial-unit assumptions make each native pair a basis and each nonzero \(d_i,\alpha_i\) a unit.
Thus (3) records the real original labels and primitive legs, not arbitrary independently selected coefficient blocks.

Put
\[
                 \Omega=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
 \qquad Z_i=R_i^{-1}\Omega S_i^{-1}\in\operatorname{GL}_2(B).
                                                               \tag{4}
\]
In tensor-coordinate notation,
\[
                              t_i=e_i Z_i f_i.       \tag{5}
\]
Indeed \((l_i,l_i g_i)\Omega(r_i,g_i r_i)^{\mathsf T}\) is exactly the signed boundary \(t_i\).
The products in (5) stand for sums of balanced simple tensors; they are not operator products in \(U\).

## The four-by-four coefficient matrix

Use the total first basis \(\mathsf e=(e_1,e_2)\) and total second basis
\(\mathsf f=(f_1^{\mathsf T},f_2^{\mathsf T})^{\mathsf T}\).
By (1)--(5),
\[
 \delta_Bu=\sum_i t_i=\mathsf e\,\mathscr Z\,\mathsf f,
 \qquad
 \mathscr Z=
   \begin{pmatrix}
       Z_1+Z_3&Z_3\\
       Z_3&Z_2+Z_3
   \end{pmatrix}\in M_4(B).                          \tag{6}
\]
Because \(u\notin B\), the balanced tensor has rank two over \(B\).
Thus \(\operatorname{rank}_B\mathscr Z=2\).

That rank condition is exactly
\[
                      Z_1^{-1}+Z_2^{-1}+Z_3^{-1}=0.  \tag{7}
\]
To see both directions, let \(\mathscr D=\operatorname{diag}(Z_1,Z_2)\),
\(U_0=(I_2,I_2)^{\mathsf T}\), and \(V_0=(I_2,I_2)\).
Then
\[
 \mathscr Z=\mathscr D+U_0Z_3V_0.
\]
For a vector in its kernel, set \(s=V_0x\).
The equation gives \(x=-\mathscr D^{-1}U_0Z_3s\), and hence
\[
       [I_2+(Z_1^{-1}+Z_2^{-1})Z_3]s=0.
\]
This gives a bijection of the two kernels.
Consequently
\[
 \operatorname{rank}_B\mathscr Z
   =2+\operatorname{rank}_B[I_2+(Z_1^{-1}+Z_2^{-1})Z_3].
\]
Rank two is equivalent to the vanishing of the displayed two-by-two matrix, which is precisely (7).

The calculation is an algebraic factorization of the fixed coefficient matrix, not an independently normalized replacement witness.
A common change \(e_i\mapsto e_iR\), \(f_i\mapsto Sf_i\), with \(R,S\in\operatorname{GL}_2(B)\), changes every block to \(R^{-1}Z_iS^{-1}\).
It changes every inverse to \(SZ_i^{-1}R\), preserving (7).
Independent changes of the three blocks would not retain (1)--(3).

## The actual coordinates of the identity and the detected element

Let \(x,y\in B^4\) and \(\xi,\eta\in B^{1\times4}\) be the actual coordinates
\[
                 1=\mathsf e x,\quad u=\mathsf e y,
 \qquad          1=\xi\mathsf f,\quad u=\eta\mathsf f.
\]
Define \(X=[x\ y]\) and \(Y=(\xi^{\mathsf T},\eta^{\mathsf T})^{\mathsf T}\).
Then the original tensor equality says exactly
\[
                              \mathscr Z=X\Omega Y. \tag{8}
\]
Both \(X\) and \(Y\) have rank two.
This records the actual \(1,u\) vectors on both sides, rather than only an unspecified rank-two tensor.

From (7),
\[
 [Z_1^{-1}\ Z_2^{-1}]\,\mathscr Z=0,\qquad
 \mathscr Z\begin{pmatrix}Z_1^{-1}\\Z_2^{-1}\end{pmatrix}=0.
\]
Write \(x=(x_1,x_2)^{\mathsf T}\), \(y=(y_1,y_2)^{\mathsf T}\) in two-vector blocks and \(\xi=(\xi_1,\xi_2)\), \(\eta=(\eta_1,\eta_2)\).
The coordinate constraints are
\[
 \begin{split}
 Z_1^{-1}x_1+Z_2^{-1}x_2&=0,&
 Z_1^{-1}y_1+Z_2^{-1}y_2&=0,\\
 \xi_1Z_1^{-1}+\xi_2Z_2^{-1}&=0,&
 \eta_1Z_1^{-1}+\eta_2Z_2^{-1}&=0.                  \tag{9}
 \end{split}
\]
They identify the first and second tensor factor spaces inside the four-dimensional spaces.
They do not give Hilbert-space orthogonality or a statement that two affiliated operator kernels are disjoint.

## Individual operator pairings and the retained label equations

Set
\[
             F_i=d_i^{-1}n_i,\qquad
             \Phi_i=\beta_i\alpha_i^{-1}.
\]
Thus \(e_i=w_i(1,F_i)\) and \(f_i=(1,\Phi_i)^{\mathsf T}v_i\).
The \(F_i\) are the first-side fractions of C193 v9; the adjoints of the \(\Phi_i\) are the fractions obtained from the actual adjoint-flipped second side.

Each original boundary also gives the exact operator identity
\[
                         (1,F_i)Z_i
                         \begin{pmatrix}1\\\Phi_i\end{pmatrix}=0.
                                                               \tag{10}
\]
This is not obtained by cancelling the possibly nonunit primitive legs.
Instead use the genuine coefficient identities
\[
 (1,F_i)R_i^{-1}=d_i^{-1}(1,g_i),\qquad
 S_i^{-1}\begin{pmatrix}1\\\Phi_i\end{pmatrix}
       =\begin{pmatrix}1\\g_i\end{pmatrix}\alpha_i^{-1}.
\]
They turn the left side of (10) into
\[
 d_i^{-1}(1,g_i)\Omega
       \begin{pmatrix}1\\g_i\end{pmatrix}\alpha_i^{-1}=0.
\]
The last vanishing is the actual equality \(g_i-g_i=0\).

Writing \(Z_i=(z_{i,ab})_{a,b=1}^2\), the coefficient
\(z_{i,12}+F_i z_{i,22}\) is a unit.
Indeed the second column of \(Z_i\) is nonzero and \(F_i\notin B\), so this is a nonzero element of \(B+F_iB=d_i^{-1}(B+g_iB)\).
Thus (10) equivalently gives the actual fractional relation
\[
 \Phi_i=-(z_{i,12}+F_i z_{i,22})^{-1}
                  (z_{i,11}+F_i z_{i,21}).          \tag{11}
\]
The coefficients here are on the indicated side of \(F_i\); they are not central scalars in \(U\).

The original group-label equations can also be retained without changing bases.
Define
\[
 a_i=R_i^{-1}\begin{pmatrix}-g_i\\1\end{pmatrix},
 \qquad b_i=(-g_i,1)S_i^{-1}.
\]
Then \(\mathsf e K_E=0\) and \(K_F\mathsf f=0\), where
\[
 K_E=\begin{pmatrix}a_1&0&a_3\\0&a_2&a_3\end{pmatrix}
       \in M_{4,3}(D_K),\qquad
 K_F=\begin{pmatrix}b_1&0\\0&b_2\\b_3&b_3\end{pmatrix}
       \in M_{3,4}(D_K),\quad K=\langle h,g,k\rangle. \tag{12}
\]
These are operator matrices over the actual rational group algebra.
Their entries retain \(g,g,k\).
They must not be assigned the ranks or kernels of the scalar coefficient matrix \(\mathscr Z\) merely because the same bases occur in their definitions.

## The missing connection to the two common-kernel stacks

C193 v9 forces a nonzero right kernel
\[
 Q=\ker(F_1-F_3)\cap\ker(F_2-F_3),
\]
and its actual adjoint-side data force the corresponding common kernel for the adjoints of \(\Phi_1,\Phi_2,\Phi_3\).
Equations (7), (9) and (11) are exact cross-side data, but the present calculation does not transport \(Q\) to that second kernel.

The precise obstacle to a direct substitution is the noncentral coefficient action.
For \(v\in Q\) one has \((F_i-F_3)v=0\).
For \(b\in B\), however,
\[
                         (F_i-F_3)b v=[F_i-F_3,b]v,
\]
and the commutator on the right is not controlled by the coefficient-rank identities.
The fact that \(Q\) is a right \(U_K\)-module permits multiplication \(v\mapsto vb\), not the left multiplication \(v\mapsto bv\) needed in (11).
No invariance of \(Q\) under left \(B\)-multiplication, or commutation of its kernel projection with \(h\), has been established.
The analogous issue arises on the other endpoint side.

The present calculation has not established conditions identifying the three actual transformations in (11) as one shared transform.
Distinct blocks alone would not exclude that possibility: multiples of one block by nonzero complex scalars induce the same displayed fractional transformation.
Such special cases have not been excluded by this comparison.
Consequently this calculation has not supplied a common kernel transport of the kind proved from the single shared third-fraction coefficient matrix in C193 v9.
Using one without establishing its actual coefficient and kernel-action conditions would drop cross-side data.

A proof relating the two stack kernels would need an additional valid consequence of the operator equations (12), the original identity coordinates, or the actual canonical group action that controls these commutator terms.
The finite coefficient identity (7) alone gives none in this calculation.
No premise that \(D_L\), \(D_{K_0}\) or \(D_K\) is a division ring is added.

## Bounded outcome and stopping point

The requested four-by-four matrix, its three actual two-by-two blocks, and the coordinates of \(1,u\) have been obtained explicitly.
Its rank-two condition is exactly the inverse-block identity (7), so that part is an equivalent form of the already known balanced tensor rank.
The additional individual relations (10)--(11) retain the original labels but arise from the single-term product identity, rather than a new common-kernel exclusion.

This bounded check has not produced a new cross-side positivity, orthogonality, trace bound or injectivity statement beyond C193 v9.
In particular no sign or orthogonality of operator kernels is inferred from algebraic \(B\)-plane complementarity.
The check stops here, with the uncontrolled left \(B\)-action and the actual operator equations (12) identifying the missing connection.
Repeated coefficient normalization or another expansion of (7) would not complete that connection.

The exact block formulation and this failed kernel-transport step are useful retained comparison material.
They do not refute the original mixed-label question, and they do not justify another unbounded search within the same coefficient-rank reformulation.

## Inspection boundary

The complete final comparison is independently checked in [R285](../audits/reviews/Yin_R_A0285_v1.md#actual-blocks-and-the-missing-transport).
That finding verifies every block and operator formula and the narrowed conclusion that this calculation has not established the missing kernel transport.
It also records the correction distinguishing differing blocks from the special case of a shared fractional transformation.
No new common-kernel exclusion or Task conclusion is adopted here.
