---
author: Yin
---

# Finite sections of formal series and iteration of a kernel and image decomposition

For [A0007](../tasks/Yin_T_A0007_v4.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#contract) I developed this argument on 15 December 2026 UTC after discussion with a delegated researcher for Yin on the role of lattice covolumes in extensions by a free group.
Suppose one applies an integral matrix to a subspace, keeps its image and also retains the kernel as a separate subspace.
What happens if these outputs, jointly, are the spaces with which one started?
Below the sum of the logarithms on all the pieces is nonnegative under the determinant hypothesis on the original group.
The proof encodes repeated decompositions in an integral polynomial matrix.
It uses only finite sections over the original group.
It does not evaluate the polynomial at complex arguments.

## Statement

Let \(G\) be any discrete group satisfying \(D(G)\), the [nonnegativity of the omitted-zero logarithm](../tasks/Yin_T_A0008_v2.md#original-question) for every finite square integral group-ring matrix.
Use left convolution, canonical trace and its sum over matrix diagonals.
Write \(U\) for the affiliated algebra and \(R\) for the actual \(*\)-regular closure of \(\mathbb QG\) in \(U\) as in [C516](Yin_C_A0516_v1.md#statement).
Use \(\mathcal P(T)\) for the integral of the logarithm on the positive singular values, with zero omitted.
By [C516 (1)](Yin_C_A0516_v1.md#regular-closure-and-scalar-extension) it is finite on every finite matrix over \(R\).
A subspace in \(m\) coordinates will mean the range of an orthogonal projection \(P\in M_m(R)\), equivalently its module of affiliated columns \(PU^m\).
We use the same letter for it and the projection.
Maps between subspaces are taken with their domain and target projections.
For bounded maps, images as subspaces are closed images.
All kernel, image and intersection projections used below are over \(R\), by [matrix regularity and the relative inverse formulas](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions).
A map \(P\to Q\) over \(R\) is an isomorphism if its initial and final projections are \(P,Q\), with affiliated inverse between them.
This convention allows a bounded map with unbounded inverse.

Let \(P\in M_m(R)\) be such a projection and \(A,B\in M_m(\mathbb ZG)\).
Set
\[
           P_1=\ker(A|_P),\qquad P_0=P-P_1 .
\]
Suppose \(A P_0\) and \(B P_1\) are isomorphisms from the indicated subspaces onto two orthogonal subspaces whose sum is \(P\).
No condition is imposed on the image of \(B P_0\).
Then
\[
                   \mathcal P(A P_0)+\mathcal P(B P_1)\ge0.          \tag{1}
\]
This includes the case of one integral endomorphism that is an isomorphism on \(P\).
The main use of the second operation is to copy the kernel isometrically, making its logarithm zero.

In particular, take finitely many subspaces \(W_i\) and rectangular integral matrices \(T_i\) acting on them.
Let \(K_i\) be the kernel within \(W_i\) and \(V_i\) the image.
Suppose the two direct sums
\[
                       \bigoplus_i W_i,\qquad
                       \bigoplus_i(K_i\oplus V_i)
\]
agree after adjoining a common subspace in separate coordinates, padding with zero subspaces as necessary, and permuting individual ambient coordinates.
Then
\[
                         \sum_i\mathcal P(T_i W_i)\ge0.             \tag{2}
\]
Even though the ranges and the kernels may have nonintegral dimensions, there is no rounding in (1) or (2).

The proof also gives the limit and product rule (3)–(4) for all the indicated formal matrices, and the bound (6) on compression to an arbitrary subspace over \(R\).
The latter bound is uniform in the degree and coefficients of the polynomial whenever its compression satisfies the stated formal inverse condition.

## Argument

### Maps between subspaces

The determinant of an isomorphism between subspaces uses the original trace restricted to the initial projection.
It agrees with the determinant on the final projection for the adjoint.
The logarithm is additive under composition of such maps and under block sums.
For composition identify each target with the source by the polar partial isometry in the ambient von Neumann algebra, using matrix corners if the sizes differ.
These identifications preserve the traces by traciality.
The resulting square maps have both logarithmic tails finite by unitary invariance between these spaces and C516 for the original maps.
Use [Haagerup and Schultz, the logarithmic ring and multiplicativity](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) on the finite corner, normalizing the trace there and multiplying back by its original mass.
Zero spaces contribute zero.
For an invertible block triangular map with isomorphisms on the diagonal, the logarithm is the sum on the diagonal.
Indeed factor off the diagonal and use that an elementary shear is conjugate to its inverse by a sign, as in [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero).
The factors involved before polar identification have entries over \(R\), including the inverses of the diagonal maps between their supports.
This argument applies also to decompositions into orthogonal summands inside the given subspaces.

### A limit on finite sections

Use a central variable \(t\), and consider a formal power series \(S(t)\) with coefficients over \(R\) mapping a fixed subspace \(E\) to another \(F\).
Suppose it has a two-sided inverse between them over the ring of Laurent series with coefficients over \(R\) and exponents bounded below.
The products with the inverse are the constant projections \(E,F\), in the respective orders.
Use a nonnegative integer \(d_S\) such that the inverse has no degree below \(-d_S\).
For \(n\ge1\) let \(S_n\) act on \(n\) copies by multiplication modulo \(t^n\), on coefficients of degrees \(0,\ldots,n-1\).
We claim the finite limit
\[
                    \lambda(S)=\lim_{n\to\infty}
                                   \mathcal P(S_n)/n                 \tag{3}
\]
exists, and for composable series under these hypotheses
\[
                    \lambda(TS)=\lambda(T)+\lambda(S).              \tag{4}
\]
A series with isomorphic constant term has \(\lambda(S)=\mathcal P(S(0))\) by triangularity in each section.
The series \(E_0+t^d E_1\) on an orthogonal decomposition \(E=E_0+E_1\), \(d\) a nonnegative integer, has value zero since each section is a partial isometry.

First, the kernel of \(S_n\) is supported on the last \(d_S\) input positions, and the image contains all vectors vanishing in the first \(d_S\) output positions.
For the kernel, a vector of polynomial coefficients mapped to order at least \(n\) must have order at least \(n-d_S\) by multiplying with the Laurent inverse.
For the image, the Laurent inverse applied to a vector supported from \(d_S\) onward has no negative coefficients, so one can truncate it.
These are statements on affiliated columns, with the same supporting projections in the Hilbert spaces.
More generally, preimages of vectors supported on the last \(h\) positions vanish below position \(n-h-d_S\), by the same kernel argument with \(n-h\) in place of \(n\).

Suppose for now that the two limits for \(T,S\) on the right of (4) exist.
For \(n>d_S+d_T\), the kernel \(K=\ker T_n\) lies in the image \(J\) of \(S_n\).
On the orthogonal complement of \(\ker S_n\), write \(W\) for the preimage of \(K\).
On its initial space, \(S_n\) is a block triangular isomorphism with one diagonal block \(S_n|_W:W\to K\) and the other obtained by projecting the image of the remaining domain to \(J-K\).
This follows from the isomorphism onto \(J\) and the definition of \(W\).
On \(K^\perp\) in the intermediate space the map \(T_n\) is an isomorphism to its image.
Restrict it to \(J-K\).
If \(J\) is proper this restriction can have a different logarithm from \(\mathcal P(T_n)\).
To account for that term put \(W'=(T_n^*|_{\operatorname{im} T_n})^{-1}(F^{\oplus n}-J)\).
Here the inverse notation refers to the preimage of the indicated subspace.
Indeed \(F^{\oplus n}-J\) lies in the image of \(T_n^*\) since \(K\le J\).
The orthogonal complement of \(W'\) within \(\operatorname{im} T_n\) is the image of \(T_n|_{J-K}\).
Thus the same triangular calculation for \(T_n^*\), or its adjoint, gives
\[
 \mathcal P((TS)_n)=\mathcal P(T_n)+\mathcal P(S_n)
                        -\mathcal P(S_n|_W)-\mathcal P(T_n^*|_{W'}). \tag{5}
\]
In fact the two retained diagonal blocks compose to give the product on the orthogonal complement of its kernel, since \((TS)_n=T_n S_n\).

The two subtractions are independent of \(n\) once \(n>d_S+d_T\).
For \(W\) all preimages of \(K\) are supported in the last \(d_S+d_T\) positions.
Within them \(K\), \(\ker S_n\), \(W\) and the restriction of \(S_n\) are determined by the two sections of this fixed length, translated to the end.
The truncated matrices on these positions have no output in the preceding positions.
For \(W'\) apply exactly this argument to the reversed adjoints in opposite order.
Reversing the \(n\) positions changes \(T_n^*\) into the section of the power series with degree-\(j\) coefficient \(([t^j]T)^*\).
The adjoint coefficients of the Laurent inverse give its inverse with the same bound on negative degrees.
The same applies to \(S\).
If \(d_S+d_T=0\) both subtractions are zero.
The numbers in (5) are all finite by C516, also for the restrictions since the subspace projections are obtained by finite regular operations.
This proves (4) and existence on the left whenever the two limits on the right exist.

To get existence in (3) for every \(S\), use induction on \(d_S\).
At zero the constant term is an isomorphism by taking constant terms of the two inverse identities.
For \(d_S>0\), let \(E_1\) be the kernel within \(E\) of the constant coefficient and \(E_0=E-E_1\).
Then
\[
                S(t)=S'(t)(E_0+tE_1),\qquad
                S'(t)=S(t)(E_0+t^{-1}E_1)
\]
with \(S'\) a power series.
In \(S'(t)^{-1}=(E_0+tE_1)S(t)^{-1}\) the coefficient at \(-d_S\) is zero.
Indeed the image of the corresponding coefficient of \(S(t)^{-1}\) is in \(E_1\) by the inverse product at that degree.
The induction and the product calculation apply.
This proves both (3) and (4).
The same reasoning permits finite direct sums, with their values added by the formula on each section.

### Compression with a fixed cost

For every subspace \(P\) as in the statement there is a real constant \(c(P)\) such that, for every square integral polynomial matrix \(Z(t)\) on the ambient coordinates whose compression admits a Laurent inverse on \(P\),
\[
                             \lambda(PZP)\ge -c(P).                 \tag{6}
\]
By [C516 (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) there is a fixed rectangular integral matrix \(D\) and a coordinate map \(J\) with image of \(J|_{\ker D}\) exactly \(P\).
Indeed take the graph of the projection \(P\) and its output selector, on affiliated columns, clearing scalar denominators in the equations.
Put
\[
 L=\ker D\cap\ker J,\qquad P'=\ker D-L,\qquad C=J|_{P'}:P'\to P .
\]
Then \(C\) is an isomorphism over \(R\).
Consider the integral polynomial
\[
                      \mathcal B(t)=
          \begin{pmatrix}0&D\\D^*&J^* Z(t) J\end{pmatrix}.           \tag{7}
\]
The constant subspace \(\ker D^*\oplus L\) is killed by all its coefficients and their adjoints.
Remove this direct zero summand.
On the remaining coordinates, in the order \(\operatorname{im}D,\ (\ker D)^\perp,\ P'\), it has the form
\[
             \begin{pmatrix}
                 0&D_0&0\\ D_0^*&H&E\\0&F&C^*(PZP)C
             \end{pmatrix},
\]
where \(D_0\) is the isomorphism on the supports of \(D\) and \(H,E,F\) are polynomials over \(R\) on their respective blocks.
For the two leading rows and columns the inverse is
\[
           \begin{pmatrix}
              -(D_0^*)^{-1}H D_0^{-1}&(D_0^*)^{-1}\\
                             D_0^{-1}&0
           \end{pmatrix}.
\]
Thus the Schur complement is precisely \(C^*(PZP)C\).
The two elimination shears have isomorphic constant terms of logarithm zero, so their values in (3) vanish.
After interchanging its row spaces the leading block has triangular constant term with logarithm \(2\mathcal P(D)\).
By (4) the limit for (7) on the remaining subspaces is therefore
\[
                         2\mathcal P(D)+2\mathcal P(C)+\lambda(PZP).
\]
Removing the fixed zero summand has no effect on the omitted-zero logarithm of any finite section.
Before its removal the sections are square integral matrices over \(G\), so this limit is nonnegative by \(D(G)\).
This proves (6) with \(c(P)=2\mathcal P(D)+2\mathcal P(C)\), independent of \(Z\).

### Separating successive operations by their degrees

With \(P_0,P_1\) as in (1), write
\[
                 H_0=A P_0+B P_1 .
\]
This is an isomorphism of \(P\) to \(P\) by the two orthogonal decompositions.
Its logarithm is the sum in (1).
For any integer \(s\ge1\) let
\[
       e_j=2^{s-j},\quad X_j=A+t^{e_j}B,\quad
       D_j=P_0+t^{e_j}P_1,\qquad 1\le j\le s .
\]
We claim that the compression of the integral product \(X_s\cdots X_1\) has value \(s\mathcal P(H_0)\) in (3).

Use \(R_j\) for a series of maps in this construction, distinct from the notation for the coefficient ring.
Set \(R_0=0\).
Inductively let \(R_{j-1}(t)\) map \(P\) to \(P^\perp\), of order at least \(2e_j\).
Use \(P\) also for the inclusion of its range into the ambient space.
Then
\[
                L_j:= X_j(P+R_{j-1})D_j^{-1}
                     = H_0+O(t^{e_j}) .
\]
The order notation means vanishing of each coefficient below the stated degree.
Indeed \(X_jP D_j^{-1}=A P_0+B P_1+t^{e_j}B P_0\), since \(A P_1=0\).
The term involving \(R_{j-1}\) loses at most \(e_j\) degrees.
Thus \(C_j=P L_j:P\to P\) has invertible constant term \(H_0\) and inverse a power series, by the formal geometric sum with positive order remainder.
Set \(R_j=(1-P)L_j C_j^{-1}\), of order at least \(e_j\), which is \(2e_{j+1}\) when \(j<s\).
We obtain the identities
\[
 \begin{split}
          X_j(P+R_{j-1})&=(P+R_j)C_jD_j,\\
          P X_s\cdots X_1P&=C_sD_s\cdots C_1D_1 .
 \end{split}
\]
Every factor in the second identity has a Laurent inverse with a finite bound on the negative degrees.
The \(C_j\) each have value \(\mathcal P(H_0)\) and the \(D_j\) have value zero.
This proves the claim by (4).
Using (6) now gives \(s\mathcal P(H_0)\ge -c(P)\) for every \(s\), proving (1).
The formal series here keep the order of the coefficients.
We used no commutation of \(H_0\) with either \(P_i\).

### Combining several subspaces

Under the hypothesis of (2) put all input spaces and the common summand in separate coordinate blocks.
Include the zero padding and write \(P\) for the resulting projection.
Use the prescribed coordinate permutation from the output direct sum onto \(P\).
Before the permutation take \(A\) to send each input to its \(V_i\) block by \(T_i\), leave the common summand unchanged by the ambient identity, and put zero in the kernel blocks.
Take \(B\) to copy each whole input coordinate block to the corresponding \(K_i\) block by the ambient identity, with zeros elsewhere.
These are integral matrices on the padded ambient spaces, of the same size after the permutation.
On the kernel of \(A|_P\), the map \(B\) is the desired isometry onto the kernel blocks.
The other output subspaces are orthogonal to these blocks and together they exhaust \(P\) after the permutation.
Thus (1) gives (2).

The proof only uses the selected ring \(R\) for subspaces and maps.
It makes no assertion for an arbitrary projection of the group von Neumann algebra.

## Current assessment

[Selected decision](#decision-reviewed-formal-compression)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:42 |
| status | open |
| reason | A sequence of integral decompositions returning to its original subspaces can be repeated at separated formal degrees. The limit on sections, its two boundary corrections and the application require independent assessment. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both nonnegative sums (1)–(2) with arbitrary subspaces over the stated regular closure, existence and additivity of (3) and the uniform compression bound (6). |
| argument | [Argument](#argument) | Maps on supports, both corrections in (5), finite inverse delays, the integral saddle matrix, the iteration at separated degrees and simultaneous padding. |
| dependency | [C516](Yin_C_A0516_v1.md#statement) | Finiteness of both tails for finite matrices over the actual regular closure of the rational group algebra. |
| dependency | [C516 (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | One integral system realizing the graph, allowing a nonzero auxiliary kernel. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | The actual matrix support projections, affiliated modules and relative inverses. |
| dependency | [Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity in finite tracial corners. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Inverses and block shears, with unnormalized matrix traces. |

### Decision reviewed-formal-compression

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:47 |
| status | proved |
| reason | Independent review verifies the limit and the two boundary corrections for arbitrary Laurent inverses of finite negative order. I accept the product rule, the uniform compression bound and both applications to integral maps on the prescribed subspaces. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both nonnegative sums (1)–(2) with arbitrary subspaces over the stated regular closure, existence and additivity of (3) and the uniform compression bound (6). |
| argument | [Argument](#argument) | Maps on supports, both corrections in (5), finite inverse delays, the integral saddle matrix, the iteration at separated degrees and simultaneous padding. |
| dependency | [C516](Yin_C_A0516_v1.md#statement) | Finiteness of both tails for finite matrices over the actual regular closure of the rational group algebra. |
| dependency | [C516 (3)](Yin_C_A0516_v1.md#a-single-graph-for-both-tails) | One integral system realizing the graph, allowing a nonzero auxiliary kernel. |
| dependency | [JZ19](../audits/literature/JZ19/Yin_U001.md#regular-closure-definitions) | The actual matrix support projections, affiliated modules and relative inverses. |
| dependency | [Haagerup and Schultz](../audits/literature/HS07/Yin_U001.md#affiliated-logarithms) | Logarithmic ring and multiplicativity in finite tracial corners. |
| dependency | [C513](Yin_C_A0513_v1.md#the-logarithmic-ring-and-a-polynomial-at-height-zero) | Inverses and block shears, with unnormalized matrix traces. |
| review | [R626](../audits/reviews/Yin_R_A0626_v1.md#finding) | Independent verification of the full statement and argument, including the fixed kernel summands, finite sections and separated formal degrees. |
