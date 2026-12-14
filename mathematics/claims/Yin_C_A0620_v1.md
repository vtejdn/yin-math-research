---
author: Yin
---

# Comparing Schur complements by finite-rank differences and powers

The main researcher for Yin developed this argument on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S31](../strategies/Yin_S_A0031.md#a-cyclic-action-on-the-right).
The [comparison of C571](Yin_C_A0571_v1.md#statement) for two systems uses a size on subquotients and a degree bound on the inverse of an injection.
We prove the comparison from a finite matrix inequality alone.
The basic observation is that one fixed denominator suffices for all powers of a finite-rank perturbation of the identity preserving the prescribed submodule.
Its cost vanishes after division by the exponent.

## Statement

Let \(\mathcal E\) be a division ring, \(R\subseteq\mathcal E\) a subring with the same identity and \(v:\mathcal E^\times\to\mathbb R\) a homomorphism to the additive group.
Use the [Dieudonné determinant](../literature/pdf/Coh06.pdf#page=518) and write
\[
           \nu(D)=v(\operatorname{Det}_{\mathcal E}D),\qquad
           \nu(D)\ge0\quad
      \text{for every square }D\text{ over }R
                    \text{ invertible over }\mathcal E.                \tag{1}
\]
The inequality in (1) is the only positivity assumption.
In particular we do not require common right multiples in \(R\).

Use pairs \((W,V)\) of a right \(\mathcal E\)-space and a right \(R\)-submodule.
An admissible map is a right \(\mathcal E\)-linear map taking the designated submodule into the designated submodule.
A pair isomorphism is invertible with both maps admissible.
In finite coordinates use \((\mathcal E^d,R^d)\).
Say that a difference of maps admits a finite factorization if it factors by admissible maps through one such pair, with \(d<\infty\).

Consider an ambient isomorphism \(P\) between two pairs of arbitrary dimensions for which
\[
            P-P_0\text{ admits a finite factorization for some
                            pair isomorphism }P_0 .                   \tag{2}
\]
It is admissible, but its inverse need not be.
There is a nonnegative real number \(w(P)\) with the following properties.

* It vanishes on pair isomorphisms, is unchanged by them on either side, and adds under composition.
  For finite coordinates it gives \(\nu(P)\).
  In particular the [separate changes of variables of C571 (2)](Yin_C_A0571_v1.md#statement) to an identity and one finite block as in (1) give (2) here, with the value of the finite block.
* A finite block triangular system with diagonal blocks satisfying (2) and arbitrary admissible off-diagonal blocks satisfies (2) and has the sum of the diagonal values.
* Suppose both \(P\) and
  \[
                 Q=\begin{pmatrix}P&C\\ B&A\end{pmatrix}
  \]
  satisfy (2) on their respective pairs.
  The pairs for \(Q\) are the corresponding direct sums.
  If the Schur complement \(X=A-BP^{-1}C\) is admissible, then
  \[
                                w(Q)\ge w(P).                          \tag{3}
  \]
  The complement is an ambient isomorphism by elimination.
  No finite factorization is required of \(X\) or \(P^{-1}\) relative to a pair isomorphism.
* More generally for a composable finite list of such complements \(X_i\), with \(P_i,Q_i\) satisfying (2), only \(X_h\cdots X_1\) needs to be admissible to obtain
  \[
                          \sum_{i=1}^h (w(Q_i)-w(P_i))\ge0 .          \tag{4}
  \]
  The external pairs for the successive intermediate variables agree.

These conclusions apply even when there is no additive length with the desired value on all the subquotients of interest, as in the [obstruction of C569](Yin_C_A0569_v1.md#statement).
For the application in [C572](Yin_C_A0572_v1.md#positive-matrices-and-their-reductions), it remains necessary to verify (1) for the actual series ring and to compute the values of the site blocks.
We make no claim of positivity for all ordered series from the coefficient inequality alone.

## Argument

### Finite-rank differences

We recall the determinant on an automorphism \(T\) of an arbitrary right \(\mathcal E\)-space for which \(T-I\) has finite rank.
In the field case compare [Campbell, §1, p. 1](../literature/pdf/Cam17.pdf#page=1).
Take any finite dimensional subspace containing the image of \(T-I\).
It is invariant under \(T\), and the restriction is injective, hence invertible.
Put \(\delta(T)\) equal to \(\nu\) of this restriction, taking zero on the zero space.
Enlarging the subspace adds an identity on the quotient and leaves the value unchanged.
Any two choices have a common enlargement.
A subspace containing the two difference images works for a product too, so \(\delta\) is additive on products.
It is invariant under conjugation by arbitrary ambient isomorphisms, by transporting the subspace.
These facts use only the finite matrix rules of [Cohn, §7.10, p. 494](../literature/pdf/Coh06.pdf#page=518), with the conventions of [C517](Yin_C_A0517_v1.md#statement).
In particular a finite-rank shear has value zero and finite block triangular automorphisms differing from the identity by finite rank have the sum of the diagonal values.
For the latter take the direct sum of finite spaces containing the images in each output block of all blocks of the difference from the identity.

For maps \(U:\mathcal E^d\to W\) and \(Z:W\to\mathcal E^d\), invertibility of \(I+UZ\) implies that of \(I+ZU\) and
\[
                          \delta(I+UZ)=\nu(I+ZU).                      \tag{5}
\]
Indeed use the subspace \(\operatorname{im}U\) in \(W\) and eliminate at either identity block in the finite matrix with rows \((I,U)\), \((-Z,I)\) on that subspace and \(\mathcal E^d\).
The shear factors have value zero.

For (2) define
\[
                             w(P)=\delta(PP_0^{-1}).
\]
Finite factorizations are closed under sums by direct sum of the intermediate finite pairs, and are preserved by composition on either side with admissible maps.
If \(T-I\) has such a factorization and \(T\) is an ambient isomorphism, then \(\delta(T)\ge0\) by (5) with \(ZU\) over \(R\) and (1).
If \(T\) is a pair isomorphism then \(T^{-1}-I=-T^{-1}(T-I)\) also has such a factorization, giving \(\delta(T)=0\).
For two choices \(P_0,P_1\) in (2), the pair isomorphism \(P_0P_1^{-1}\) differs from the identity by such a factorization.
Thus \(w(P)\) is well defined and nonnegative.

For a second map \(J\) satisfying (2) with comparison \(J_0\), use \(J_0P_0\) for the composite \(JP\).
Indeed \(JP-J_0P_0=(J-J_0)P+J_0(P-P_0)\).
The product identity
\[
               JP(J_0P_0)^{-1}
                  =(JJ_0^{-1})\,J_0(PP_0^{-1})J_0^{-1}
\]
proves additivity.
This gives invariance under changes by pair isomorphisms.
In finite coordinates take the comparison to be the identity, and in a direct sum with an unchanged summand use the identity there too.
For a block triangular system, replace each diagonal by its comparison and keep the off-diagonal blocks.
This is a pair isomorphism by finite substitution, the difference has a finite factorization, and the triangular rule for \(\delta\) gives the claimed sum.

### One denominator for all powers

Suppose \(T\) is an automorphism of the ambient space of a pair and is admissible, and for some admissible maps \(U,Z\) to and from finite coordinates one has
\[
                     T=I+U D^{-1} Z,\qquad
                  D\text{ as in (1)}.                                  \tag{6}
\]
Here \(U\) goes from the finite coordinates to the pair and \(Z\) in the opposite direction.
The displayed difference need not itself have a finite factorization by admissible maps.
We claim \(\delta(T)\ge0\).
For every \(m\ge1\),
\[
         T^m=I+U D^{-1} Z\sum_{j=0}^{m-1}T^j,\qquad
             M_m=Z\Big(\sum_{j=0}^{m-1}T^j\Big)U\ \text{is over }R.
\]
Only forward powers occur in the second assertion, so admissibility suffices.
Using (5) and then (1) gives
\[
       m\delta(T)=\nu(I+D^{-1}M_m)
                 =\nu(D+M_m)-\nu(D)\ \ge\ -\nu(D).                    \tag{7}
\]
In particular \(D+M_m\) is invertible over \(\mathcal E\) by (5), even though this was not required in constructing \(M_m\).
Divide by \(m\) and let \(m\) increase.
A finite sum of differences of the form \(U D^{-1} Z\) can be used in (6) by taking the block diagonal of the denominators.
An ordinary finite factorization is the case \(D=I\).

### The comparison of two systems

Choose \(P_0,Q_0\) as in (2) and write \(P-P_0=U Z\) with both factors admissible through finite coordinates.
Then
\[
       P^{-1}=P_0^{-1}-P_0^{-1}U D^{-1} ZP_0^{-1},\qquad
                          D=I+ZP_0^{-1}U.                              \tag{8}
\]
This follows by multiplication, with \(D\) invertible by (5) applied to \(PP_0^{-1}\).
Also \(D\) is over \(R\).

Put
\[
   L=\begin{pmatrix}I&0\\-BP_0^{-1}&I\end{pmatrix},\qquad
   N=\begin{pmatrix}I&-P_0^{-1}C\\0&I\end{pmatrix},\qquad
   J=LQN,\qquad J_0=LQ_0N.
\]
Both shears are pair isomorphisms because \(A,B,C\) are admissible by (2) for \(Q\).
Thus \(J_0\) is a comparison for \(J\) and \(w(J)=w(Q)\).
The first diagonal block of \(J\) is \(P\), and the two off-diagonal blocks
\[
                     B'=B(I-P_0^{-1}P),\qquad
                     C'=(I-PP_0^{-1})C
\]
have finite factorizations.
The Schur complement of \(P\) is still \(X\), since the shears only add multiples of the first row or column to the second.
Set \(T=\operatorname{diag}(P_0,X)\).
It is an admissible ambient isomorphism, by the hypothesis on \(X\).
The difference \(T-J\) has diagonal blocks \(P_0-P\) and \(-B'P^{-1}C'\) and off-diagonal blocks \(-C',-B'\).
By (8), it is a finite sum of differences allowed in (6).
Adding \(J-J_0\) and composing on the right with \(J_0^{-1}\) shows that \(TJ_0^{-1}\) satisfies (6).
Consequently
\[
                              \delta(TJ_0^{-1})\ge0 .                   \tag{9}
\]

On the other hand \(J\) factors as
\[
        \begin{pmatrix}I&0\\B'P^{-1}&I\end{pmatrix}
              \operatorname{diag}(P,X)
        \begin{pmatrix}I&P^{-1}C'\\0&I\end{pmatrix}.
\]
Both shears differ from the identity by finite rank, so each has \(\delta=0\) with no admissibility required.
When multiplying by \(T^{-1}\) on the right, move the last shear across \(T^{-1}\) by conjugation.
Its value stays zero, and the diagonal product is \(\operatorname{diag}(PP_0^{-1},I)\).
Therefore
\[
                  w(Q)=\delta(JJ_0^{-1})
                        =w(P)+\delta(TJ_0^{-1})\ge w(P),
\]
proving (3).

For completeness, write the external variables \(y_0,\ldots,y_{h-1}\) and auxiliary variables \(z_1,\ldots,z_h\).
Use the outputs
\[
         P_i z_i+C_i y_{i-1},\qquad
         B_i z_i+A_i y_{i-1}-y_i\quad(i<h)
\]
and the last two outputs \(P_h z_h+C_h y_{h-1}, B_h z_h+A_h y_{h-1}\).
As in [C571](Yin_C_A0571_v1.md#combining-the-systems) the system with all inputs is upper triangular in \((z_i,y_{i-1})\) with diagonal \(Q_i\).
Omitting \(y_0\) and the last external output leaves a lower triangular system with diagonal \(P_1,-I,P_2,\ldots,-I,P_h\) in the order \(z_1,y_1,z_2,\ldots,y_{h-1},z_h\).
All off-diagonal maps are admissible.
Solving this latter system with zero residuals and \(y_0\) supplied gives \(y_i=X_i y_{i-1}\) and final external output \(X_h\cdots X_1 y_0\).
The triangular rule and (3) give (4).

## Current assessment

[Selected decision](#decision-reviewed-finite-differences)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T15:06 |
| status | open |
| reason | A single finite matrix bounds the cost of the denominator in every power. The comparison and its application to the product of systems await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All rules for (2), comparison (3) and products (4), with just the matrix positivity assumption (1). |
| argument | [Argument](#argument) | Whole proof including (5)–(9), the finite determinant, separate changes of variables, bounded cost across powers, the two shears and the composition formula. |
| dependency | [Coh06](../literature/pdf/Coh06.pdf#page=518) | Cambridge 2006, §7.10, p. 494, Dieudonné determinant on invertible matrices over a division ring, with [the conventions on pp. xvi–xvii](../literature/pdf/Coh06.pdf#page=18). |
| support | [Cam17](../literature/pdf/Cam17.pdf#page=1) | Author notes of 30 March 2017, §1, p. 1, for determinants of finite-rank perturbations of the identity over a field. |
| support | [C571](Yin_C_A0571_v1.md#combining-the-systems) | The combined system with the intermediate columns, displayed again here. |
| support | [C569](Yin_C_A0569_v1.md#statement) | Limitation on lengths of arbitrary subquotients in a cyclic example. |

### Decision reviewed-finite-differences

| Field | Value |
| --- | --- |
| date | 2026-12-14T15:39 |
| status | proved |
| reason | The difference between the two Schur systems uses only one fixed finite denominator. Its cost bounds the value of every power from below. This gives the comparison and its composition rule without a module length assumption. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All rules for (2), comparison (3) and products (4), with just the matrix positivity assumption (1). |
| argument | [Argument](#argument) | Whole proof including (5)–(9), the finite determinant, separate changes of variables, bounded cost across powers, the two shears and the composition formula. |
| dependency | [Coh06](../literature/pdf/Coh06.pdf#page=518) | Cambridge 2006, §7.10, p. 494, Dieudonné determinant on invertible matrices over a division ring, with [the conventions on pp. xvi–xvii](../literature/pdf/Coh06.pdf#page=18). |
| support | [Cam17](../literature/pdf/Cam17.pdf#page=1) | Author notes of 30 March 2017, §1, p. 1, for determinants of finite-rank perturbations of the identity over a field. |
| support | [C571](Yin_C_A0571_v1.md#combining-the-systems) | The combined system with the intermediate columns, displayed again here. |
| support | [C569](Yin_C_A0569_v1.md#statement) | Limitation on lengths of arbitrary subquotients in a cyclic example. |
| support | [Coh06, Lemma 0.5.8](../literature/pdf/Coh06.pdf#page=56) | Pages 32–33, (11)–(12), for the identity interchanging the two products in (5) and the inverse formula in (8), both verified directly. |
| review | [Independent finding R570](../audits/reviews/Yin_R_A0570_v1.md#finding) | Full proof of (1)–(9), the finite determinant, the comparison operator, the use of admissibility and the product with the intermediate columns. |
