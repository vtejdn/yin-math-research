---
author: Yin
---

# Relations in a cyclic permutation module and the surviving private coordinates

In [C2804](Yin_C_A2804_v1.md#a-matrix-factor-and-the-commensurator) for [A0006 v2](../tasks/Yin_T_A0006_v2.md#contract) on [S49](../strategies/Yin_S_A0049.md), a drop of rank leaves open the possibility of a transfer without a common factor on the left.
We give an identity on the input side that uses relations of the output rows.
Part of the identity already bounds the dimension to discard in [C2807](Yin_C_A2807_v1.md#statement).
It is not necessary to divide all the original rows by the same difference.

## Statement

Take a torsion-free discrete group \(G\), \(1\ne z\in G\), \(Z=\langle z\rangle\), \(C=\operatorname{Comm}_G Z\), and
\[
             d=1-z,\qquad Y A=d I_k,\qquad
             Y\in M_k(\mathbb ZG),\quad A\in M_k(\mathbb QG).             \tag{1}
\]
As in C2804 write \(Y=\sum_i Y_i x_i\) by distinct right cosets \(C x_i\).
For \(p\ge1\) an integer let \(d_p=1-z^p,\ Z_p=\langle z^p\rangle\), and write \(\pi_p\) for coefficient summation on right cosets \(Z_p g\).
Use the rational row space
\[
       \mathcal R_p=\ker\big(\ \cdot Y:
             \mathbb Q[Z_p\backslash G]^{1\times k}
                   \longrightarrow\mathbb Q[Z_p\backslash G]^{1\times k}\big).
\]
Right multiplication is the ordinary action on the indicated cosets.
Let \(\mathcal R_{p,s}\) be spanned as a rational vector space by its relations with at most \(s\) nonzero entries, counting the coordinate and coset together.

### Divided relations

Every relation in \(\mathcal R_p\) is invariant under right multiplication by \(z\), with support in \(Z_p\backslash C\).
For any finite rational lift \(T\) of such a row there is a unique finite rational row \(V_T\) satisfying
\[
                              T Y=d_p V_T .                              \tag{2}
\]
It is integral for integral \(T\).
The class of \(V_T\) modulo rows \(U Y\) with \(U\) over \(\mathbb QG\) depends linearly on the relation alone.

Write \(A=\sum_b u_b A_b\) by distinct left cosets \(u_b C\), with \(A_b\) over \(\mathbb QC\).
For all sufficiently divisible \(p\), meaning every multiple of one positive integer, \(T_b=d_p A_b d^{-1}\) is a finite rational matrix over \(C\).
Its rows project to relations.
Applying (2) row by row gives
\[
                       I_k=\sum_b u_b V_{T_b}.                           \tag{3}
\]
In particular a stack of \(Y\) and divided lifts of any vector space spanning family of \(\mathcal R_p\) contains a finite stack with a left inverse over \(\mathbb QG\).

If \(Z\lhd C\), take \(p=1\).
In this case \(\mathcal R_1\) is exactly the left module of row relations on the horizontal concatenation
\[
                          [\,\bar Y_i\,]_i
                               \quad\text{over }\mathbb Q[C/Z],           \tag{4}
\]
where bars denote reduction.
It is generated as a module by the rows \(\bar T_b\).
The short span \(\mathcal R_{1,s}\) is itself a submodule.

### Testing private coordinates

Let \(H\le G\) be arbitrary.
Fix finitely many distinct input positions \(d_j=(b_j,w_j H)\), \(1\le b_j\le k,\ j\in J\), on the left coset space \(G/H\).
For a rational subspace \(\mathcal S\subseteq\mathcal R_p\) put
\[
  \mathcal K_p(\mathcal S)=
       \{v\in\mathbb C[G/H]^k:Yv=0,\quad V_T v=0
                                      \text{ whenever }\pi_p(T)\in\mathcal S\}.
\]
All vectors have finite support and the matrices act on the left.
One lift for each member of a spanning family suffices.

Choose a common set of representatives \(x\) of the double cosets \(H\backslash G/C\).
Within each choose representatives \(h x\) for the left cosets of \(C\), with \(h\in H\).
For the calculation below only finitely many are used.
Split the rows
\[
             w_j^{-1}e_{b_j}^* A=\sum_{x,h} h x U_{j,x,h},
           \qquad U_{j,x}=\sum_h U_{j,x,h},                               \tag{5}
\]
where the \(U_{j,x,h}\) have coefficients in \(\mathbb QC\).
For all sufficiently divisible \(p\) for the choices in (5), the expressions \(d_p U_{j,x} d^{-1}\) are finite and project to relations.
Again \(p=1\) works if \(Z\lhd C\).
Form one vector per private position,
\[
               \gamma_j=
         \big(\pi_p(d_p U_{j,x} d^{-1})+\mathcal S\big)_
                                      {x:\ H\cap x Z x^{-1}\ne\{1\}}
                  \quad\text{in }\bigoplus_x\mathcal R_p/\mathcal S,      \tag{6}
\]
using just the displayed double cosets in the direct sum.
Then
\[
        \boxed{\quad
        \dim_{\mathbb C}\operatorname{pr}_{\{d_j:j\in J\}}\mathcal K_p(\mathcal S)
                   \le \dim_{\mathbb Q}\operatorname{span}\{\gamma_j:j\in J\}.
        \quad}                                                            \tag{7}
\]
This holds for every choice in (5) with admissible \(p\).
For \(G=C\) and \(Z\le H\), one double coset suffices.
Only the rank of the indicated finite list is needed even if the relation quotient is infinite-dimensional.

## Argument

### Finite rows on the two sides

Right multiplication of a relation by \(Y A\) proves invariance under \(z\).
At any occupied coset the orbit must be finite.
Thus \(g z^m g^{-1}\in Z_p\) for some \(m>0\), which puts \(g\) in \(C\).
On finite polynomials, \(\ker\pi_p=d_p\mathbb QG\) by consecutive summation of coefficients on each \(Z_p g\).
The same summation is integral for integral coefficients.
The difference is injective on finite sums by the infinite order of \(z\).
This gives (2), and changing \(T\) by \(d_p U\) changes \(V_T\) by \(U Y\).

Work temporarily with affiliated matrices and the regular trace summed on the diagonal, so \(d\) and \(d_p\) are invertible.
By [C2804 (8) and the finiteness of the blocks](Yin_C_A2804_v1.md#separating-the-blocks-on-the-right),
\[
                         A d^{-1}Y=I,\qquad
                         A d^{-1}Y_i\in M_k(\mathbb QG).
\]
In fact each \(A_b d^{-1}Y_i\) is over \(\mathbb QC\).
Choose \(m>0\) with \(c z^m c^{-1}\in Z\) on the finite supports in the \(Y_i\).
Then \(d^{-1}Y_i(1-z^m)\) is a finite rational matrix over \(C\) by summing a signed geometric progression for each term.
Multiply the finite \(A d^{-1}Y_i\) by \(1-z^m\) on the right, which preserves each left coset of \(C\).
The component on \(u_b C\) of the product is \(u_b A_b d^{-1}Y_i(1-z^m)\).
Cancelling on the right identifies the component before multiplication and proves the assertion.

Take \(p>0\) with \(c^{-1}z^p c\in Z\) for every \(c\) on the supports of the \(A_b\).
Every multiple works.
Then \(d_p c d^{-1}=c(1-c^{-1}z^p c)d^{-1}\) is finite over \(C\) by the same geometric sum.
Thus \(T_b\) is finite.
The matrix \(A_b d^{-1}Y=\sum_i(A_b d^{-1}Y_i)x_i\) is finite, and \(T_b Y=d_p(A_b d^{-1}Y)\).
This proves (3) and the assertion about the left inverse by lifting finite linear combinations of relations and using the change of lifts.
If \(Z\lhd C\), all the requirements on \(p\) allow \(p=1\).

### Normality inside the commensurator

Take \(p=1\) and \(Z\lhd C\).
The support assertion and the separation of the cosets \(C x_i\) give (4), since on each block the reduction is the usual group algebra multiplication in \(C/Z\).
Left translation by \(C/Z\) preserves the support count, proving the submodule assertion.

Conjugation \(\sigma(c)=d c d^{-1}\) acts on \(\mathbb QC\) as an automorphism.
It fixes \(c\) if \(c\) commutes with \(z\), and gives \(-z c\) when \(c z c^{-1}=z^{-1}\).
The inverse conjugation also preserves \(\mathbb QC\), giving \(-z^{-1}c\) in the second case.
For a row relation take \(T\) supported in \(C\).
Multiplying (2) by \(A\) and cancelling \(d\) yields
\[
                        \sigma^{-1}(T)=V_T A .
\]
Keep just the terms in \(C\) on the right, using the left coset decomposition of \(A\).
With \(P_C\) denoting restriction of group coefficients to \(C\) this gives
\[
                   T=\sum_b \sigma\big(P_C(V_T u_b)\big)\,T_b .
\]
Reducing proves generation in (4).

### Evaluation on the left coset space

Each \(U_{j,x,h}\) in (5) is a left translate by an element of \(C\) of a row of some \(A_b\), or zero.
Indeed the multiplication by \(w_j^{-1}\) permutes the left cosets of \(C\).
Thus the rows
\[
                    B_{j,x,h}=U_{j,x,h}d^{-1}Y,\qquad
                    B_{j,x}=\sum_h B_{j,x,h}
\]
are finite.
As above, use \(p\) with \(c^{-1}z^p c\in Z\) on the union of the supports of the \(U_{j,x,h}\).
Then \(B_{j,x}=V_{d_p U_{j,x}d^{-1}}\) and (6) is defined.

For \(v\in\mathcal K_p(\mathcal S)\) the map
\[
         \pi_p(T)+\mathcal S\longmapsto (V_T v)_{x^{-1}H}
\]
is well defined and rational linear by (2) and the two kernel conditions.
For every such \(T\) projecting to a relation, \(V_T v\) is fixed by \(z^p\), since \(T Y v=0\).
If \(H\cap x Z x^{-1}=\{1\}\) then the orbit of \(x^{-1}H\) under \(Z_p\) is infinite, so this value vanishes.
Multiply (5) on the right by \(d^{-1}Y\) before acting on the coset space.
Both resulting sides are finite by the preceding proof.
Evaluating at \(H\) gives
\[
                v_{d_j}=\sum_{x,h}(B_{j,x,h}v)_{x^{-1}H}
                        =\sum_x(B_{j,x}v)_{x^{-1}H}.
\]
Here \(x^{-1}h^{-1}H=x^{-1}H\) for \(h\in H\).
Thus every rational dependence of the vectors (6) is also a dependence of the corresponding coordinate functionals on \(\mathcal K_p(\mathcal S)\).
These functionals are complex linear, so a rational basis selected from the vectors suffices to bound their complex rank.
This proves (7).

## Current assessment

[Selected decision](#decision-reviewed-cyclic-relations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:30 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite row relations on the indicated cyclic cosets, identity after division, module generation under normality and dimension comparison (7). |
| argument | [Argument](#argument) | Clearing, both block restrictions, conjugation, lifting, action on finite vectors and evaluation. |
| dependency | [C2804](Yin_C_A2804_v1.md#decision-reviewed-commensurator-transfer) | Inverse in the affiliated algebra and finiteness of the right-coset blocks. |
| support | [C2807](Yin_C_A2807_v1.md#decision-reviewed-orbit-minors) | Use of the projected kernel on specified positions. |

### Decision reviewed-cyclic-relations

| Field | Value |
| --- | --- |
| date | 2026-12-31T20:33 |
| status | proved |
| reason | I accept the proof. Clearing on the right first isolates the coefficients in each left coset, after which the opposite conjugations give the finite lifted rows. On the input space each coordinate evaluation factors through the displayed quotient without assuming normality of H or of the cyclic subgroup. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite row relations on the indicated cyclic cosets, identity after division, module generation under normality and dimension comparison (7). |
| argument | [Argument](#argument) | Clearing, both block restrictions, conjugation, lifting, action on finite vectors and evaluation. |
| dependency | [C2804](Yin_C_A2804_v1.md#decision-reviewed-commensurator-transfer) | Inverse in the affiliated algebra and finiteness of the right-coset blocks. |
| support | [C2807](Yin_C_A2807_v1.md#decision-reviewed-orbit-minors) | Use of the projected kernel on specified positions. |
| review | [R2798](../audits/reviews/Yin_R_A2798_v1.md#finding) | Independent review of the entire statement, both directions of clearing and the evaluation of relations after division. |
