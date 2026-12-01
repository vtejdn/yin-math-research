---
author: Yin
---

# Left cyclic-field invariance and the remaining cross-side inverse step

This is one bounded conditional check for the original mixed list \((g,g,k)\) in A0003.
The fixed inputs are [C193 v9](../claims/Yin_C_A0193_v9.md#decision-reviewed-common-kernels) and the independently inspected [L84 comparison](../ledger/Yin_L_A0084_v1.md).
The additional invariance below is a hypothesis of this check, not a consequence of right-module structure or of the original finite-rank equation.
No conditional rational-recovery theorem or counterexample to that conditional assertion is established here.

## Exact additional hypothesis and its scope

Keep the actual fractions \(F_i,\Phi_i\), the actual blocks \(Z_i\in\operatorname{GL}_2(B)\), and both original endpoint triples in L84, with \(B=\mathbb C(h)\).
The first-side fractions are \(F_i=d_i^{-1}n_i\); the adjoints \(\Phi_i^*\) are the fractions from the actual adjoint-flipped second side.
Let \(q,\widetilde q\in\mathcal N(K)\), \(K=\langle h,g,k\rangle\), be the projections of the actual common right kernels
\[
 Q=\ker(F_1-F_3)\cap\ker(F_2-F_3)=qU_K,
\]
\[
 \widetilde Q=
   \ker(\Phi_1^*-\Phi_3^*)\cap\ker(\Phi_2^*-\Phi_3^*)
      =\widetilde qU_K.
\]
The conditional hypothesis is
\[
                       qh=hq,\qquad
                       \widetilde qh=h\widetilde q. \tag{1}
\]
Equivalently the two modules are invariant under left multiplication by \(B\).
Both directions refer to these actual modules: invariance under \(h,h^{-1}\) makes their closed Hilbert ranges reducing for the unitary \(h\), while commutation with \(h\) gives commutation with its bounded functional calculus and its rational affiliated inverses.

In particular all \(b\in B\) commute with \(q,\widetilde q\).
This does not assert that they commute with the other marked elements or with the fractions \(F_i,\Phi_i\).

The condition is not the local criterion in [C131 v3](../claims/Yin_C_A0131_v3.md#statement).
That criterion quantifies over every finite-complex-rank test operator commuting with every marked translation on a finite-dimensional witness space, with a prescribed vanishing vector.
Condition (1) instead concerns two generally infinite-complex-rank kernel projections and one cyclic generator.
No such test-operator quantifier or finite-dimensional space has been supplied here.
Likewise, (1) does not by its definition give the tensor closure
\(\delta V\subseteq\sum_j\Psi_j(V\otimes_{\mathbb C}V)\)
on the prescribed witness space in [C171](../claims/Yin_C_A0171_v1.md#statement).
The two conditions have different objects and quantifiers; no equivalence between them is asserted.

## What the additional invariance actually removes

For \(i=1,2\), \(v\in Q\), and \(b\in B\), condition (1) does give
\[
                         (F_i-F_3)b v=0.            \tag{2}
\]
Thus the uncontrolled coefficient commutator identified in L84 vanishes on \(Q\).
There is the corresponding assertion for the actual adjoint-side kernel \(\widetilde Q\).

Write the actual block as
\[
 Z_i=\begin{pmatrix}\alpha_i&\beta_i\\
                         \gamma_i&\delta_i\end{pmatrix},
 \qquad
 m_i(X)=-(\beta_i+X\delta_i)^{-1}
                         (\alpha_i+X\gamma_i).      \tag{3}
\]
L84 gives the original operator identity \(\Phi_i=m_i(F_i)\).
For every \(F_j\), all the inverses needed for \(m_i(F_j)\) are defined.
Indeed \(B+F_jB=d_j^{-1}(B+g_jB)\), and the column \((\beta_i,\delta_i)^{\mathsf T}\) is nonzero.
The corresponding binomial is therefore a unit.
The invertibility of \(Z_i\) also shows that \(m_i(F_j)\notin B\), and that it is another nontrivial binomial fraction for the same label \(g_j\).
This follows by applying the invertible coefficient matrix in (3) to the right \(B\)-basis \(d_j,n_j\).

Equation (2) consequently gives
\[
 (\beta_i+F_i\delta_i)q=(\beta_i+F_3\delta_i)q,\qquad
 (\alpha_i+F_i\gamma_i)q=(\alpha_i+F_3\gamma_i)q.      \tag{4}
\]
Equality of these products on \(qU_K\) alone does not justify equality of their inverses on that same module.
Their images of \(qU_K\) need not be \(qU_K\).

## The exact inverse transport still required

For one fixed block, direct multiplication gives the difference identity
\[
 m_i(X)-m_i(Y)=
 -(\beta_i+X\delta_i)^{-1}(X-Y)
                     [\gamma_i+\delta_i m_i(Y)].    \tag{5}
\]
Indeed multiplying by \(\beta_i+X\delta_i\) leaves
\[
 -(\alpha_i+X\gamma_i)
       -(\beta_i+X\delta_i)m_i(Y)
       =-(X-Y)[\gamma_i+\delta_i m_i(Y)].
\]
No coefficients have been commuted past \(X\) or \(Y\).

For \(Y=F_3\), put
\[
                        R_i=\gamma_i+\delta_i m_i(F_3).
\]
Each \(R_i\) is a unit.
If \(\delta_i=0\), invertibility of \(Z_i\) gives \(\gamma_i\ne0\).
Otherwise
\(R_i=\delta_i[m_i(F_3)+\delta_i^{-1}\gamma_i]\),
and the nontrivial binomial-fraction property just proved makes the bracket a unit.

Consequently
\[
 \ker[\Phi_i-m_i(F_3)]
                     =R_i^{-1}\ker(F_i-F_3).        \tag{6}
\]
This is a justified transport for the actual individual block.
To make the direct substitution \(\Phi_i=m_i(F_3)\) hold on the unchanged module \(Q\), it would suffice to prove
\[
                       R_iQ\subseteq\ker(F_i-F_3).  \tag{7}
\]
The stronger common-invariance \(R_iQ\subseteq Q\) would also suffice.
For general blocks neither assertion has been established from (1).
When \(\delta_i\ne0\), the unit \(R_i\) lies outside \(B\), since \(m_i(F_3)\notin B\).
When \(\delta_i=0\), by contrast, \(R_i=\gamma_i\in B^\times\), so (1) does supply the needed invariance for this individual block.
That special case does not by itself identify the three target transformations or settle the original label equations below.

One may instead use the transported modules in (6).
But obtaining the original adjoint-side common kernel from them additionally requires an actual shared map or a valid comparison of their possibly different target values \(m_i(F_3)\).
No such comparison has been established from (1) in this check.
In particular, the second-side given module uses the adjoints of the \(\Phi_i\); it is not automatically the common right kernel of the unstarred differences \(\Phi_i-\Phi_3\).

## The common-map special case is retained

Different displayed blocks do not imply different fractional transformations.
If
\[
                           Z_i=\lambda_i Z,\qquad
                           0\ne\lambda_i\in\mathbb C,
\]
all three maps \(m_i\) equal the same map \(m\).
Their right transport units in (5) are the same up to the nonzero complex factor \(\lambda_i\).
Writing \(R\) for the common unit after removing those scalar factors, one does obtain
\[
 \ker(\Phi_1-\Phi_3)\cap\ker(\Phi_2-\Phi_3)
                                  =R^{-1}Q.         \tag{8}
\]
The inverse-block relation in L84 then requires
\(\sum_i\lambda_i^{-1}=0\), which is consistent.
This is a legitimate shared-map instance, not an excluded case.

The scalar-multiple condition is sufficient for a common map; it is not asserted necessary.
Nor is a common unstarred right kernel in (8) identified with the given adjoint-side kernel \(\widetilde Q\) without another argument.
This bounded check has not used the actual endpoint equations to derive such an identification or a contradiction.
No inference of impossibility from unequal \(Z_i\) is retained.

## Compressing the real label equations leaves group commutators

Use L84's actual columns and rows
\[
 a_i=R_i^{(0)\,-1}\begin{pmatrix}-g_i\\1\end{pmatrix},
 \qquad b_i=(-g_i,1)S_i^{(0)\,-1},
\]
where \(R_i^{(0)},S_i^{(0)}\in\operatorname{GL}_2(B)\) are the original endpoint basis-change matrices.
The superscript here distinguishes them from the transport units \(R_i\) in (6).
Thus the original equations are
\[
 \mathsf e K_E=0,\qquad K_F\mathsf f=0,
\]
with
\[
 K_E=\begin{pmatrix}a_1&0&a_3\\0&a_2&a_3\end{pmatrix},
 \qquad
 K_F=\begin{pmatrix}b_1&0\\0&b_2\\b_3&b_3\end{pmatrix}. \tag{9}
\]

Because (1) makes the basis coefficients commute with the projections,
\[
 a_i q-(qI_2)a_i
     =R_i^{(0)\,-1}\begin{pmatrix}-[g_i,q]\\0\end{pmatrix}, \tag{10}
\]
\[
 b_i(\widetilde qI_2)-\widetilde q b_i
                  =(-[g_i,\widetilde q],0)S_i^{(0)\,-1}. \tag{11}
\]
Thus the new invariance removes coefficient commutators but retains commutators with the actual external labels \(g,g,k\).

Set
\[
 \Delta_E=K_E(qI_3)-(qI_4)K_E,\qquad
 \Delta_F=K_F(\widetilde qI_4)-(\widetilde qI_3)K_F.
\]
Their blocks are exactly (10)--(11), with the repeated third blocks in (9).
The compressed original endpoint coordinates obey
\[
 \mathsf e(qI_4)K_E=-\mathsf e\Delta_E,\qquad
 K_F(\widetilde qI_4)\mathsf f=\Delta_F\mathsf f.      \tag{12}
\]
There is no established reason for these residual expressions to vanish.

The actual identity coordinates are still retained.
If \(1=\mathsf e x\), \(u=\mathsf e y\), \(1=\xi\mathsf f\), and \(u=\eta\mathsf f\) with the original \(B\)-coordinate vectors, then (1) gives
\[
 q=\mathsf e(qI_4)x,\quad uq=\mathsf e(qI_4)y,\qquad
 \widetilde q=\xi(\widetilde qI_4)\mathsf f,\quad
 \widetilde q u=\eta(\widetilde qI_4)\mathsf f.
\]
But these compressed rows and columns solve the original label equations only if the residuals in (12) can be controlled.
They cannot be treated as new unchanged solutions merely because the \(1,u\) coordinate identities survive.

## Outcome and exact stopping boundary

The added left \(B\)-invariance is a real additional hypothesis, distinct from the original full local criterion.
It closes the coefficient-commutator step (2), and all actual individual inverses and kernel transports have been tracked in (5)--(6).
The original real-label compression still leaves (10)--(12), and the non-\(B\) units in (7) are not known to preserve the required modules.

No proof that these extra invariance hypotheses suffice for rational recovery has been obtained.
No actual torsion-free counterexample to that conditional assertion has been constructed either.
The check stops at those exact inverse/shared-action and external-label residuals, without adding invariance under \(F_3\), \(g\), \(k\), or their division closures.
Such additions would be new hypotheses and are not implicit in (1).

The useful retained result is the precise conditional transport calculation and the location of the still-unproved step.
Further repetition of the coefficient-rank identities, or silently commuting a non-\(B\) transport unit through a kernel projection, would not settle it.

## Inspection boundary

The complete conditional identities and remaining inverse and group-label steps are independently checked in [R289](../audits/reviews/Yin_R_A0289_v1.md#conditional-transport-and-compressed-residuals).
That finding verifies the actual module and inverse orders while retaining the absence of a sufficiency or counterexample conclusion.
No sufficiency or counterexample conclusion for the added invariance hypothesis is adopted.
