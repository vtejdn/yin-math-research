---
author: Yin
---

# Lifting finite-rank cycles through the scalar diagonal

In a finite-rank commutator equation each vector tensor admits two actions of the scalars.
They agree over the complex numbers.
Keep their difference to first order over the rationals.
We compute the obstruction to lifting the homogeneous equation, including its values before applying the trace.

## Statement

### Two scalar actions

Let \(G\) be a discrete group with a generating set \(S\).
Let \(M=\mathcal N(G)\) with group trace \(\tau\), \(H=L^2(M)\), \(U=L^0(M)\).
All tensors and sums of chains are algebraic.
Write
\[
  B=\mathbb C\otimes_{\mathbb Q}\mathbb C,\qquad
  I=\ker(B\xrightarrow{\mathrm{mult}}\mathbb C),\qquad
  \Omega=\Omega_{\mathbb C/\mathbb Q},\qquad
  W=\operatorname{span}_{\mathbb C}dF(G)\subseteq\Omega ,
\]
using the minimal field of the matrix rank loci of [C1025](Yin_C_A1025_v1.md#statement).
On \(V=U\otimes_{\mathbb Q}U\) let \(B\) act on the two factors, and define
\[
     D:\bigoplus_{s\in S}V\longrightarrow V,\qquad
                  D_s(v\otimes w)=vs\otimes w-v\otimes s w .
\]
Thus \(N=\operatorname{coker}D=U\otimes_{\mathbb Q G}U\).
Modulo \(I\) the same map \(D_0\) uses complex tensors and has cokernel
\(P=U\otimes_{\mathbb C G}U=N/IN\).
Set \(Z=\ker D_0\).
Use the outer \(U\)-bimodule structures.

There is an exact sequence of \(U\)-bimodules
\[
     Z\xrightarrow{\ \Phi\ }\Omega\otimes_{\mathbb C} P
                      \xrightarrow{\ \theta\ } IN/I^2N\longrightarrow0,
                    \qquad
     \theta(dc\otimes[x])=(c\otimes1-1\otimes c)x\bmod I^2N.       \tag{1}
\]
Here \(x\in N\) is any representative.
The map \(\Phi\) takes the **negative** of the boundary of any rational lift of a cycle, modulo \(I^2\) and first-order boundaries, as specified below.
A cycle is in its kernel exactly when it lifts to a cycle over \(B/I^2\) with the same reduction modulo \(I\).

Use \(R_{\mathbb Q}(G)\) for the actual star-regular closure of \(\mathbb Q G\) inside \(U\).
Then
\[
 \operatorname{span}_{\mathbb C}d(R_{\mathbb Q}(G)\cap\mathbb C)
                 \otimes_{\mathbb C}P
       \ \subseteq\ \operatorname{im}\Phi
       \ \subseteq\ W\otimes_{\mathbb C}P .                         \tag{2}
\]
For a free product of two nontrivial groups both inclusions are equalities.
In particular on \(G*\mathbb F_2\) the last term of (1) identifies with
\((\Omega/W)\otimes_{\mathbb C} P\), now taking \(P\) on this larger group but keeping \(W\) from \(G\).

### Ordinary finite-rank operators

Let \(Z_H\) denote the cycles with entries in \(H\otimes_{\mathbb C}H\).
These are the tuples of ordinary finite-rank operators with finite support in \(S\) satisfying
\[
                 \sum_s[\rho_s,T_s]=0,\qquad
         \rho_s\xi=\xi s,\quad
          T_{v\otimes w}\xi=v\tau(w\xi).
\]
Multiplication \(P\to U\) followed by the trace makes sense on the second factors occurring in \(\Phi(Z_H)\) by the formula below.
For \(z\in Z_H\) write \(\phi(z)=(\mathrm{id}\otimes\tau\mathrm{mult})\Phi(z)\).
Then on **the original group**
\[
                       \boxed{\quad\phi(Z_H)=W.\quad}              \tag{3}
\]
Thus the dimension of this image is \(\operatorname{trdeg}_{\mathbb Q} F(G)\).
Every cycle in \(Z_H\) lifts modulo \(I^2\) with affiliated tensor factors if and only if \(F(G)\) is algebraic over the rationals, equivalently if every cycle in \(Z\) so lifts.
This does not require the lifting factors themselves to lie in \(H\).

## Argument

### The two quotients

Dividing \(V\) by the image of \(D\) balances every product of generators by telescoping, and each inverse by applying \(D_s\) to \(v s^{-1}\otimes s^{-1}w\) and changing sign.
This proves the assertion about \(N\) and, on imposing complex balancing, the assertion about \(P\).

The map \(dc\mapsto c\otimes1-1\otimes c\bmod I^2\) identifies \(\Omega\) with \(I/I^2\).
Indeed the displayed rule is a derivation into this quotient and its values generate since the differences generate \(I\).
An inverse is induced on \(I\) by \(a\otimes b\mapsto b\,da\), whose product rule uses the multiplication map as scalar action and thus kills \(I^2\).
This uses the [ordinary universal differential](../audits/literature/The26b/readme.md#yin-on-scalar-differentials).
Choosing complex bases of the two vector spaces \(U\) shows that \(V\) is free over \(B\).
Thus multiplication identifies \(IV/I^2V\) canonically with \(\Omega\otimes_{\mathbb C}(V/IV)\), and likewise in the source.
The induced first-order boundary is \(\mathrm{id}\otimes D_0\) by \(B\)-linearity.

For \(z\in Z\) lift its entries to \(V\).
The negative boundary belongs to \(IV\).
Reduce modulo \(I^2 V\) and project the second factor to \(P\).
A change of lift adds a first-order boundary, so this defines \(\Phi\).
All maps commute with the outer actions.
The resulting class vanishes precisely when a correction with entries in \(IV\) cancels the boundary modulo \(I^2V\).
Surjectivity of \(\theta\) follows from the definition of \(IN\).
Its composite with \(\Phi\) is zero.
Conversely an element of \(IV\) representing a class killed by \(\theta\) lies in \(I^2 V+\operatorname{im}D\), by the quotient defining \(N\).
Writing it as a negative boundary modulo \(I^2V\), the tuple giving this boundary reduces to a cycle and realizes the required class.
This proves (1).

### A formula on the common finite spans

Write a cycle as
\[
              z_s=\sum_{i,j}c^s_{ij}v_i\otimes w_j ,
\]
using independent lists on each side spanning all the factors on that side.
Introduce one extra identity label \(0\) with \(s_0=e\), writing \(s_a=a\) for the other labels.
Set \(z_0=-\sum_{s,i,j}c^s_{ij}v_i s\otimes w_j\).
It also equals \(-\sum_{s,i,j}c^s_{ij}v_i\otimes s w_j\).
Consequently it belongs to the tensor product of the two chosen spans, by extending bases, and has coefficients \(c^0_{ij}\).
Use the matrix \(X_{ij}=\sum_a c^a_{ij}s_a\).
The row \(v=(v_i)\) and column \(w=(w_j)\) satisfy \(vX=0,\ Xw=0\) by independence of the two lists.

In fact for **any** such coefficients and lists with \(vX=0,\ Xw=0\), even without independence, we have a cycle and
\[
            \Phi(z)=\sum_{a,i,j}dc^a_{ij}
                               \otimes (v_i\otimes_{\mathbb C G}s_a w_j).
                                                                    \tag{4}
\]
To see this lift the coefficients to the first tensor factor.
The identity label has zero boundary, so may be included.
The terms with \(v_i s_a\) sum to zero even over the rationals by \(vX=0\), grouping by \(j\).
In the terms with \(s_a w_j\) subtract the expression with coefficients on the second side, which is zero by \(Xw=0\), grouping by \(i\).
The remaining differences give (4) with the sign of (1).
If the factors lie in \(H\), each \(v_i s_a w_j\) is integrable.
Thus the trace used in (3) is applied after multiplication on a tensor in \(\Omega\otimes_{\mathbb C}L^1(M)\).

### Bounds before taking the trace

Put \(R=R_{\mathbb C}(G)\), defined with complex coefficients.
The balanced product \(P\) already balances every element of \(R\).
Indeed multiplication \(R\otimes_{\mathbb C G}R\to R\) is an isomorphism by [Jaikin-Zapirain, Proposition 6.1](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization).
The equality \(r\otimes I_U=I_U\otimes r\) maps to \(P\) and one may multiply on the outside.
The same reasoning applies to \(R_{\mathbb Q}(G)\) in \(N\), since the rational subring also generates its actual star-regular closure and the proposition applies to unital star-subrings.
In particular for \(c\in R_{\mathbb Q}(G)\cap\mathbb C\) multiplication by \(c\otimes1-1\otimes c\) kills \(N\).
This gives the lower bound in (2) by (1).

Let \(\delta\) be a scalar derivation annihilating \(F(G)\) and \(X'_{ij}=\sum_a\delta(c^a_{ij})s_a\).
Let \(Q,P_X\) be the kernel projections of \(X^*,X\), respectively.
They belong to the matrix rings over \(R\) by [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
We have \(v=vQ,\ w=P_Xw\) by the relative inverse identities, valid on affiliated columns and rows.
Applying \(\delta\) as functional on (4) and using balancing for these projections gives
\[
    \sum_{ij} v_i\otimes_{\mathbb C G}X'_{ij}w_j
             =\sum_{ij}v_i\otimes_{\mathbb C G}(QX'P_X)_{ij}w_j=0
\]
by [C1048](Yin_C_A1048_v1.md#coefficient-fields-and-derivations).
Every functional killing \(W\) is such a derivation.
Taking a basis of \(P\) and testing the finitely many coordinates proves the upper bound.
The free product conclusions now follow from [C1025](Yin_C_A1025_v1.md#one-group-and-one-auxiliary-group), including \(F(G*\mathbb F_2)=F(G)\) by its description using the actual rational closure.

### All the scalar directions on the original group

For \(v_i=\eta_i^*, w_j=\xi_j\) in \(H\), tracing (4) gives
\[
               \sum_{a,i,j}\langle s_a\xi_j,\eta_i\rangle\, dc^a_{ij},
\]
with inner product linear in the first argument.
The equations \(vX=0,\ Xw=0\) mean exactly that \(\eta,\xi\) are the two kernel vectors in [C1048](Yin_C_A1048_v1.md#recovering-the-differentials).
Conversely every pair of kernel vectors for such a pencil gives this value by (4).
The identification with finite-rank operators, including the commutator sign, follows directly from \(\tau(w\xi s)=\tau(s w\xi)\), as in [C131](Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank).

To include inverse letters in an arbitrary pencil, replace each use of \(s^{-1}\xi_j\) by a new unknown \(y\) with equation \(s y-\xi_j=0\).
In blocks this gives \(\left(\begin{smallmatrix}A&B\\ C&D'\end{smallmatrix}\right)\) with \(D'\) diagonal in the marks and \(C\) rational, both fixed under scalar differentiation.
The original pencil is \(A-B(D')^{-1}C\).
Lift the right kernel column by appending \(-(D')^{-1}Cw\) and the left kernel row by appending \(-v B(D')^{-1}\).
These are Hilbert space vectors, and differentiating the two varying blocks gives exactly the original pairing on the two lifts.
Thus all the pencil values in C1048 occur already for this marking.
Their span is \(W\) by that claim, and the image is linear.
This proves (3).
The lifting equivalences follow from (1)–(3) and the dimension assertion of C1048.

## Current assessment

[Selected decision](#decision-reviewed-cycle-differentials)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:55 |
| status | open |
| reason | Check the first-order quotient, balancing through both regular closures, the formula with dependent factors and the lift from a fixed marking. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact sequence, two bounds on the cycle image, equality for free products, the trace image and lifting criterion on an arbitrary discrete group. |
| argument | [Argument](#argument) | First scalar neighborhood, finite common spans, projection balancing and the two kernel vectors, with elimination of inverse labels. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-scalar-differentials) | Presentation and universal property of the scalar differentials. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Balancing across the actual regular closure over both coefficient fields. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Matrices of kernel projections in the regular closure. |
| dependency | [C1025](Yin_C_A1025_v1.md#statement) | Minimal field and the equality for free products. |
| dependency | [C1048](Yin_C_A1048_v1.md#statement) | Scalar derivative annihilators, their dimension and the two-kernel pairing on pencils. |
| support | [C131](Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) | The finite-rank tensor identification and sign convention. |

### Decision reviewed-cycle-differentials

| Field | Value |
| --- | --- |
| date | 2026-12-20T22:59 |
| status | proved |
| reason | The two group rings are unital star-subrings. The quotient calculation and the trace pairing give the full obstruction and its scalar span on the given marking. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Exact sequence, two bounds on the cycle image, equality for free products, the trace image and lifting criterion on an arbitrary discrete group. |
| argument | [Argument](#argument) | First scalar neighborhood, finite common spans, projection balancing and the two kernel vectors, with elimination of inverse labels. |
| dependency | [The26b](../audits/literature/The26b/readme.md#yin-on-scalar-differentials) | Presentation and universal property of the scalar differentials. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#epic-rank-linearization) | Balancing across the actual regular closure over both coefficient fields. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Matrices of kernel projections in the regular closure. |
| dependency | [C1025](Yin_C_A1025_v1.md#statement) | Minimal field and the equality for free products. |
| dependency | [C1048](Yin_C_A1048_v1.md#statement) | Scalar derivative annihilators, their dimension and the two-kernel pairing on pencils. |
| support | [C131](Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank) | The finite-rank tensor identification and sign convention. |
| review | [R1013](../audits/reviews/Yin_R_A1013_v1.md#finding) | Entire statement and proof, including both applications of the star-subring result. Its hypothesis is now explicit at the cited step. |
