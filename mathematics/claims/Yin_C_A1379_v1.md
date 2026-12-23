---
author: Yin
---
# Eliminating repeated lamps by finite sets of kernel coordinates

Let a countable torsion-free group shift a copy of \(\mathbb Z^k\) at each group element.
We compute a class of ranks on this wreath product by a matrix on the acting group, up to an integer.
Each generator of the lamp at the identity can occur between a matrix of two columns and a matrix of two rows.
One of the generators can even use three columns and three rows.
The calculation allows the [strict inequality for repeated lamps in C1376](Yin_C_A1376_v1.md#deterministic-subspaces-in-a-repeated-block).

I developed this project deduction as a delegated researcher for Yin on 23 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) and [A0004](../tasks/Yin_T_A0004_v2.md#contract).
The decisive step is to let all variables in a finite set change together.
We replace their equations by a fixed linear subspace and recover exactly the dimension lost on reimposing the equations.
We use the finite variation and rationality results of [C1376, initial submission](Yin_C_A1376_v1.md#decision-initial), pending review at the time of this argument.

## Statement

### Reduction to a matrix on the acting group

Let \(\Gamma\) be a countable torsion-free discrete group and put
\[
           W=\left(\bigoplus_{g\in\Gamma}\mathbb Z^k\right)\rtimes\Gamma,
             \qquad k\ge1 ,
\]
using left translation on the sites.
Let \(u_1,\ldots,u_k\) be the generators at the identity site.
Take a matrix
\[
               T=A+\sum_{i=1}^k B_i(u_i I_{r_i})C_i,                    \tag{1}
\]
where \(A,B_i,C_i\) have sizes \(m\times n,m\times r_i,r_i\times n\), respectively.
All coefficients lie in \(\mathcal N(\Gamma)\).
Ranks use left convolution and the group trace summed on matrix diagonals.

Suppose all \(r_i\) are one or two, except that at most one \(r_i\) may be three.
There exist a finite matrix \(M\) over \(\mathcal N(\Gamma)\) and an integer \(j\ge0\) such that
\[
                    \operatorname{rk}_W T=\operatorname{rk}_\Gamma M-j .
                                                                         \tag{2}
\]
When all coefficients of (1) are over \(\mathbb C\Gamma\), the entries of \(M\) are over \(\mathbb C\Gamma\) too.
In particular, integral ranks on the acting group imply integral ranks and nullities for all these group-ring matrices on \(W\).
The conclusions persist under embeddings of \(W\), including into a finitely presented torsion-free group when \(\Gamma\) is recursively presentable, by [the presentation and embedding in C1376](Yin_C_A1376_v1.md#clearing-denominators).
No finite presentation of \(W\) is required.
The construction of \(M\) uses subspaces defined by the regular representation and makes no algorithmic assertion.

### A criterion for blocks of arbitrary size

Use [the Fourier coordinates of C1376](Yin_C_A1376_v1.md#fourier-coordinates-and-rank-comparisons).
Write \(I=\{1,\ldots,k\}\times\Gamma\).
Let the \(x_a\), \(a=(i,g)\in I\), be independent Haar circle variables, so \(u_i\) acts by multiplication by \(x_{i,g}\) at \(g\).
Write \(\omega=(x_a)_{a\in I}\) and put
\[
 \begin{aligned}
      K(\omega)&=\ker T(\omega),  & K'(\omega)&=\ker T(\omega)^*,\\
       c_a\xi&=(C_i\xi)(g),      & b_a w&= B_i(w\delta_g).
 \end{aligned}
\]
The two kernels are taken on the Hilbert spaces \(\ell^2(\Gamma)^n\) and \(\ell^2(\Gamma)^m\).
For a finite nonempty \(J\subseteq I\) use the ordinary complex spaces
\[
         E_J=\bigoplus_{(i,g)\in J}\mathbb C^{r_i},\qquad
         V_J(\omega)=\{(c_a\xi)_{a\in J}:\xi\in K(\omega)\}\subseteq E_J .
\]
Their image dimensions \(\rho(J)=\dim V_J(\omega)\) are almost surely constant by [C1376 (4)](Yin_C_A1376_v1.md#finite-dimensional-images-of-the-kernel).
We write \(V_a,\rho(a)\) for singletons.
Use \(\rho'(a)\) for the corresponding dimension of \(b_a^* K'(\omega)\).

Assume that \(I\) has a partition into finite sets permuted under simultaneous right translation of the positions, and that each part \(J\) satisfies
\[
           V_J(\omega)\text{ depends almost surely only on }(x_a)_{a\in J}.
                                                                         \tag{3}
\]
Dependence refers to the entries of the orthogonal projection.
Then (2) holds with
\[
                         j=\sum_{J\in\mathcal R}\rho(J),                \tag{4}
\]
where \(\mathcal R\) is a set of representatives of the orbits of parts.
This is a finite sum.
It suffices for (3) that
\[
                    \rho(J\cup\{a\})=\rho(J)+\rho(a)
                                \qquad(a\notin J).                     \tag{5}
\]
If every \(\rho(a)\le1\), such a partition satisfying (5) always exists.
The conclusions have a dual form for \(T^*\) with the conjugated circle variables and with \(c_a,b_a\) replaced by \(b_a^*,c_a^*\).

These tests allow arbitrary \(r_i\).
Two terms with \(r_i=3\) can already prevent **every** partition into finite sets satisfying (3) for either orientation.
We give such an example with integral rank.

## Argument

### Grouping observations that cannot be varied separately

Let \(P(\omega)\) project onto \(K(\omega)\) and define
\[
                  H_a(\omega)=\operatorname{ran}(P(\omega)c_a^*).
\]
Then \(\rho(J)\) is the dimension of the sum of the \(H_a\) for \(a\in J\), by taking the adjoint of the observation on the kernel.
All the almost sure dimension assertions hold simultaneously by countability.
The numbers are unchanged under right translation, since constant convolution operators commute with right translations and the field law is invariant.

Suppose (5) holds.
The joint image at \(J\cup\{a\}\) is all of \(V_J\oplus V_a\) by dimension.
Every observed value on \(J\) therefore has a lift \(\xi\in K(\omega)\) with \(c_a\xi=0\).
Changing \(x_a\) alone adds to \(T(\omega)\) a scalar multiple of \(b_a c_a\).
All these lifts remain solutions.
Thus after independent resampling of \(x_a\), the new \(V_J\) contains the original and almost surely has the same dimension.
This proves invariance under one replacement outside \(J\), hence under replacement on any finite set outside \(J\).
For each entry of the projection onto \(V_J\), conditional expectation given \(J\) and such a finite set equals conditional expectation given \(J\) alone by using independent replacements.
Approximation by cylinder functions proves (3).

Suppose now that every \(\rho(a)\le1\).
Give the zero spaces singleton parts.
Group the nonzero \(H_a\) by equality of their lines almost surely.
These equalities are determined by the dimensions for pairs, so they give a fixed partition permuted by right translation.

To see finiteness, an infinite part would contain infinitely many distinct \(a_l=(i,g_l)\) of the same type.
For fixed \(\omega\) the columns of \(P(\omega)c_{a_l}^*\) tend weakly to zero, since
\(c_{a_l}^* w=C_i^*(w\delta_{g_l})\).
Almost surely all their images lie in one line.
Consequently their norms tend to zero.
This is impossible because the operator norms have identical distributions by covariance and are positive almost surely.
Each part therefore satisfies (5), since a line distinct from another line meets it trivially.

### A fixed linear subspace for each orbit of parts

Use (3).
Each orbit has a part meeting \(\{1,\ldots,k\}\times\{e\}\), so there are at most \(k\) orbits.
Every finite part has trivial stabilizer.
Indeed the right powers of a nonidentity stabilizing element would give infinitely many positions in that part.
Thus every part is uniquely \(Jg\) for \(J\in\mathcal R\), \(g\in\Gamma\).
Identify its coordinate space with \(E_J\) by translation.

Use \(t=(t_a)_{a\in J}\in\mathbb T^J\) and let \(Z_J(t)\) on \(E_J\) multiply the \(a\)-block by \(t_a\).
Write \(V_J(t)\) for the measurable subspace supplied by (3).
Covariance gives the same function on \(Jg\) with \(t=(x_{i,hg})_{(i,h)\in J}\), denoted by \(t_{J,g}\).
Define \(L_J\subseteq E_J\oplus E_J\) as the smallest fixed linear space containing
\[
                      \{(w,Z_J(t)w):w\in V_J(t)\}                     \tag{6}
\]
for almost every \(t\).
One can take the image of the integral of the orthogonal projections onto (6), because a vector is in the kernel of that integral exactly when its projection is zero almost everywhere.
In particular on any conull set where (6) lies in \(L_J\), the span of (6) over that set is \(L_J\).
Write \(l_J=\dim L_J\).
Choose orthonormal coordinates on \(L_J\) and let \(W_J,N_J\) be its two maps into \(E_J\) giving the first and second entries.

For \(J\in\mathcal R\) stack the rows of the maps \(\lambda_{h^{-1}} C_i\) for \((i,h)\in J\) to obtain \(\widetilde C_J\).
Here \(\lambda\) denotes left translation on each scalar copy.
Concatenate \(B_i\lambda_h\) in the same order to obtain \(\widetilde B_J\).
The observation \((\widetilde C_J\xi)(g)\) collects the \(c_a\xi\) at \(a\in Jg\).
The columns of \(\widetilde B_J\) send each of the blocks back from \(g\) to \(hg\) before applying \(B_i\).
Thus the original equations can be written
\[
       A\xi+\sum_{J\in\mathcal R}\widetilde B_J z_J=0,\qquad
       w_J=\widetilde C_J\xi,\qquad
       z_J(g)=Z_J(t_{J,g})w_J(g).
                                                                         \tag{7}
\]
Indeed the grouping just permutes the positions in the direct sum of the intermediate spaces of (1).

Define \(M\) by the fixed equations on inputs \(\xi,\eta_J\), where \(\eta_J\in\ell^2(\Gamma,L_J)\),
\[
             A\xi+\sum_J \widetilde B_J N_J\eta_J=0,\qquad
                       \widetilde C_J\xi-W_J\eta_J=0\quad(J\in\mathcal R).
                                                                         \tag{8}
\]
This gives a finite matrix over the indicated coefficient algebra of \(\Gamma\).
It has \(n+\sum_J l_J\) scalar input copies.
On these inputs define the further bounded operator
\[
       (\Delta(\omega)(\xi,\eta))_J(g)
            =N_J\eta_J(g)-Z_J(t_{J,g})W_J\eta_J(g).                    \tag{9}
\]
It comes from a matrix over \(\mathcal N(W)\), since the individual shifted multiplications are \(\lambda_{h^{-1}}u_i\lambda_h\).
By (6) and (7), the simultaneous kernel of \(M,\Delta\) projects bijectively to the original kernel by taking \(\xi\).
Indeed the unique auxiliary coordinates are the pairs from (7) in \(L_J\), almost surely at every position.
Their square norms are summable because the \(\widetilde C_J\) are bounded and \(Z_J(t)\) is unitary.
The projection to \(\xi\) is a bounded intertwiner, so its polar decomposition gives equality of von Neumann dimensions.

### The cost of the remaining equations

Fix a part \(Jg\) and almost every \(\omega\).
By Fubini one can replace just its variables by almost every \(t\in\mathbb T^J\), keeping the descriptions (3), (6) and (7) valid at **all** parts.
For each such replacement and each \(w\in V_J(t)\) choose a solution of the replaced original system realizing \(w\) there.
Lift it by (7) to a solution of the fixed system (8).
When tested by (9) at the **original** \(\omega\), this solution gives zero away from \(Jg\), and its auxiliary pair at \(Jg\) is \((w,Z_J(t)w)\).

Finite linear combinations of these lifts can therefore prescribe **any** pair in \(L_J\) at \(Jg\), still satisfying (8) and all the equations of (9) away from that part.
This has two consequences.

* The kernel on \(L_J\) of the local map \((w,z)\mapsto z-Z_J(t_{J,g})w\) is exactly (6) at \(t_{J,g}\).
  Indeed a lift of a pair in this kernel satisfies all equations, so its first entry belongs to the original observed image.
  The converse follows from (6).
  The local rank is \(l_J-\rho(J)\).
* The closed image of \(\Delta(\omega)\) restricted to \(\ker M\) is the Hilbert direct sum of these local images.
  Inclusion follows from the form of (9).
  The reverse inclusion follows from the lifts with output supported in just one part, since the argument holds simultaneously for the countably many parts.

Use the product of \(\Delta\) with the orthogonal projection onto \(\ker M\) to compute this restricted rank.
The range projection is fiberwise the direct sum just described, so the trace at the identity, summed over the orbit representatives, gives \(\sum_J(l_J-\rho(J))\).
Subtracting from the dimension of \(\ker M\) yields
\[
        n-\operatorname{rk}_W T
         =n+\sum_J l_J-\operatorname{rk}_\Gamma M-\sum_J(l_J-\rho(J)).
\]
This proves (2) and (4).
Applying the calculation to \(T^*\) is legitimate because the conjugated circle variables again have the independent Haar law and the adjoint has the same rank.

### Why two columns and two rows suffice

For each \(a=(i,g)\) there is an orthogonality relation
\[
                   V_a(\omega)\perp b_a^*K'(\omega),\qquad
                          \rho(a)+\rho'(a)\le r_i .                   \tag{10}
\]
Here is the analytic point in this comparison.
Fix the other variables and write \(T(t)=T_0+t b_a c_a\).
By the [finite change calculation of C1376](Yin_C_A1376_v1.md#finite-changes-of-an-infinite-matrix), use the preimage of \(\operatorname{ran} b_a\) under \(T_0\) and quotient by \(\ker T_0\cap\ker c_a\).
This gives a finite-dimensional pencil whose kernel gives all the observed vectors under \(c_a\).
Choose a rational basis of that kernel by elimination and lift it using a fixed linear section.
Outside finitely many exceptional values of \(t\) the resulting solutions \(y(t)\) have observations spanning \(V_a\), since a nonzero maximal minor has only finitely many zeros.
Differentiation gives
\[
                         T(t)y'(t)=-b_a c_a y(t).
\]
Thus \(b_a V_a\) lies in the actual image of \(T(t)\) almost surely.
Taking scalar products with \(\ker T(t)^*\) proves (10).

If \(\rho(i,e)=0\), translation shows that \(C_i\) kills the entire kernel almost surely.
Append these rows at zero rank cost and subtract \(B_i(u_i I_{r_i})\) times them from the original output.
This eliminates the term.
If \(\rho'(i,e)=0\), append the columns \(B_i\) at zero rank cost and use the corresponding column operation.
These are the [rank comparisons of C1376](Yin_C_A1376_v1.md#fourier-coordinates-and-rank-comparisons).
Use zero extensions on the remaining coefficients.
Recompute the dimensions for the new matrix after each operation.
Their values may change, but each operation removes a whole type and does not increase any remaining \(r_i\).

If no terms remain, use the resulting constant matrix and \(j=0\).
Otherwise both dimensions are positive for every remaining type.
By (10) a type of width two has both dimensions one, and a type of width one cannot remain.
With at most one further type of width three we can use either the matrix or its adjoint so that **all** the remaining observation dimensions on the chosen side are one.
The partition by equality of lines now gives (2).
More generally the same argument works whenever the remaining dimensions on one side are all one, without a width bound.

### An infinite component with two terms of width three

Take \(\Gamma=\langle s\rangle\simeq\mathbb Z\), \(S=\lambda_s\), and write \(U,V\) for two independent origin lamps.
Consider the matrix
\[
            T=\begin{pmatrix}
              U&-I&0&0\\
              V&0&-I&0\\
              VS&0&0&-S\\
              0&V(I+S)&-U&-SU
             \end{pmatrix}.                                          \tag{11}
\]
For inputs \((\xi,p,q,r)\), take the two triples of observations to be
\[
             C_1(\xi,p,q,r)=(\xi,q,r),\qquad
             C_2(\xi,p,q,r)=(\xi,S\xi,(I+S)p).
\]
Use \(B_1(a,b,c)=(a,0,0,-b-Sc)\) and \(B_2(a,b,c)=(0,a,b,c)\).
These give (1) with \(r_1=r_2=3\).

The solutions are exactly
\[
                    p=U\xi,\qquad q=V\xi,\qquad r=S^{-1}VS\xi
\]
with arbitrary \(\xi\), since \(U\) commutes with both \(V\) and \(S^{-1}VS\).
Thus the group rank is three.
Write \(x_g,y_g\) for the two variables at \(g\).
The first image at \(g\) is the line spanned by \((1,y_g,y_{sg})\).
The second image there is the plane of triples
\[
                        (a,b,x_g a+x_{s^{-1}g} b).
\]
For the adjoint the kernel consists of
\[
            \big((I+S)^*V^* d,\ -U^* d,\ -S U^* S^* d,\ d\big)
\]
for arbitrary \(d\), by the last three adjoint equations and the adjoint of the same commutation calculation.
The \(B_1^*\) image at \(g\) is now the plane of triples
\((\overline y_g a+\overline y_{sg} b,-a,-b)\).
The \(B_2^*\) image is the line spanned by \((-\overline x_g,-\overline x_{s^{-1}g},1)\).

In either orientation (3) would make each individual image depend only on the part containing its position, by projecting the joint image to that position.
The displayed lines and planes recover each of their two parameters.
Independence and absence of atoms therefore force any part containing \((1,g)\) to contain \((2,g)\) and \((2,sg)\), and a part containing \((2,g)\) must contain \((1,g)\) and \((1,s^{-1}g)\).
This forces an infinite part.
Even the solution formulas with the free input fixed are affine in the variables on the chosen side, so all their mixed derivatives of order two and higher vanish.
Thus higher differentiation of these solutions cannot force finiteness of the parts in general.
This example leaves open a different elimination for two or more large blocks, for a single block of width at least four, and the general rank questions on torsion-free groups.

## Current assessment

[Selected decision](#decision-reviewed-lamp-parts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T08:29 |
| status | open |
| reason | The rank transfer, orbit partition and example obstructing finite parts await independent review, including the use of C1376. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction (2) at the indicated widths, (3)–(5) at arbitrary widths and the obstruction for two terms of width three. |
| argument | [Argument](#argument) | Observation spaces, fixed equations, lifting after replacement on one part, dimension calculation, elimination and both orientations of (11). |
| dependency | [C1376, initial submission](Yin_C_A1376_v1.md#decision-initial) | Fourier coordinates, rationality (4) and constant dimensions, finite changes, rank comparisons and the embedding consequence. |

### Decision reviewed-lamp-parts

| Field | Value |
| --- | --- |
| date | 2026-12-23T08:37 |
| status | proved |
| reason | Resampling one part spans all its admissible pairs. Orthogonality of the observed kernel and adjoint images yields finite parts on one side at the indicated widths. The example obstructs both orientations for the displayed factorization. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Reduction (2) at the indicated widths, (3)–(5) at arbitrary widths and the obstruction for two terms of width three. |
| argument | [Argument](#argument) | Observation spaces, fixed equations, lifting after replacement on one part, dimension calculation, elimination and both orientations of (11). |
| dependency | [C1376](Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Fourier coordinates, rationality (4) and constant dimensions, finite changes, rank comparisons and the embedding consequence. |
| review | [R1335](../audits/reviews/Yin_R_A1335_v1.md#finding) | Independent review of the entire argument, the example and all C1376 interfaces including the adopted assessment. |
