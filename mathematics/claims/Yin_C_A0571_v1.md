---
author: Yin
---

# Comparing two systems by their coefficient modules over a cyclic group

The main agent for Yin developed this argument on 14 December 2026 UTC for [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S31](../strategies/Yin_S_A0031.md#mechanism).
The [obstruction of C569](Yin_C_A0569_v1.md#statement) rules out a nonnegative additive length on all finitely presented modules over the series ring used there that is finite and strictly positive on \(R/PR\).
An inclusion of two modules may require representatives with arbitrarily large losses of degree for its inverse on the image.
In the determinant comparison there is extra information.
Two elimination systems for the same matrix provide explicit maps of their subquotients which extend to maps on the ambient vector spaces.
We compare sizes only along these maps.

## Statement

Let \(S\) be a right Ore domain with fraction division ring \(F\).
Assume every finitely generated right ideal of \(S\) is principal.
Let \(v:F^\times\to\mathbb R\) be a homomorphism in additive notation with
\[
           v(\operatorname{Det}_F D)\ge0
           \quad\text{for all square }D\text{ over }S
                                      \text{ invertible over }F.      \tag{1}
\]
Use the [Dieudonné determinant](Yin_C_A0517_v1.md#statement).
Let \(\alpha\) be an automorphism of \(F\) preserving \(S\) and \(v\).
Take either
\[
              R=S((u;\alpha))\ \subseteq\ \mathcal E=F((u;\alpha)),
              \qquad ua=\alpha(a)u ,
\]
with series of integer degrees bounded below, or the constant case \(R=S,\ \mathcal E=F\).
Let \(W\) be any right vector space over \(\mathcal E\) and \(V\subseteq W\) a right \(R\)-submodule.
Use the same notation for arbitrary finite direct sums, specifying the powers as needed.
Linear maps of the ambient spaces are right \(\mathcal E\)-linear.
Call an isomorphism of pairs an ambient linear isomorphism taking the specified submodule onto the specified submodule.

We use the following form of reduction for an invertible ambient map \(P\) taking \(V^l\) into itself.
After **separate** isomorphisms of pairs on input and output it has the form
\[
                    I_{W'}\oplus D,\qquad
                  (W',V')\oplus(\mathcal E^d,R^d),                  \tag{2}
\]
where \(D\) is a square matrix over \(R\) invertible over \(\mathcal E\).
The block of size \(d\) can be empty, and \(W'\) can have arbitrary dimension.
We allow finite block triangular systems whose diagonal blocks have such reductions, with arbitrary off-diagonal ambient maps taking the respective submodules into the corresponding submodules.

For each such system \(P\) there is a nonnegative real number \(w(P)\), independent of the reduction, with the following rules.

* It is unchanged by isomorphisms of pairs on input and output, and adds over the diagonal blocks of the triangular systems just described.
  The identity has value zero.
  For (2) with \(D\) supported on nonnegative degrees and constant matrix \(D_0\) invertible over \(F\),
  \[
                          w(P)=v(\operatorname{Det}_F D_0).         \tag{3}
  \]
  In the constant case take \(D_0=D\).
* Suppose \(P\) and \(Q\) are two systems admitting the reductions above,
  \[
       Q=\begin{pmatrix}P&C\\B&A\end{pmatrix},\qquad
                              X=A-BP^{-1}C ,
  \]
  on \(W^l\oplus W^n\) for \(Q\) and \(W^l\) for \(P\).
  The remaining blocks of \(Q\) preserve the indicated submodules from their respective domains to codomains.
  If \(X V^n\subseteq V^n\), then
  \[
                                  w(Q)\ge w(P).                    \tag{4}
  \]
  In particular the inverse of \(P\) need not preserve \(V^l\).

The consequence for many factors is as follows.
Let \(X_i\), \(1\le i\le h\), be invertible ambient maps on \(W^n\), with systems \(P_i,Q_i\) as in the second rule giving \(X_i=A_i-B_iP_i^{-1}C_i\), without assuming preservation by each \(X_i\).
If \(X_h\cdots X_1\) maps \(V^n\) into itself, then
\[
                       \sum_i\big(w(Q_i)-w(P_i)\big)\ge0 .          \tag{5}
\]
This covers a factor with no auxiliary variables by taking \(P_i\) empty.

## Argument

### Length on torsion modules over the coefficient domain

We need an additive length \(\lambda\) on torsion right \(S\)-modules, possibly infinite, with
\[
            \lambda(S^l/D S^l)=v(\operatorname{Det}_F D)
                                                               \tag{6}
\]
for \(D\) in (1), and with the value on any torsion module equal to the supremum of the values on its finitely generated submodules.
Here torsion means that each element is killed on the right by some nonzero element of \(S\).
This property is closed under submodules, quotients and extensions, multiplying annihilators in succession for extensions.
The [extension formulas in the review of JZ19 and Li21](../audits/literature/JZ19/Yin_U001.md#exact-rank-to-length) concern normalized ranks.
Our values here are on torsion modules and may be nondiscrete.
We prove the needed formulas directly.

Every finitely generated submodule of \(S^l\) is free of rank at most \(l\).
Project onto the first coordinate, split off a lift of a generator of its nonzero image if necessary, and apply induction to the kernel, a direct summand of the finitely generated submodule.
If the quotient of \(S^l\) is torsion, any relation submodule for this quotient contains a diagonal submodule with nonzero diagonal entries.
A finitely generated submodule containing it has rank \(l\), since the columns must span over \(F\).
Its basis stays independent over \(F\) by common right denominators.
In particular a finitely presented torsion module has a presentation as in (6).
Independence of that presentation follows from [C525 on the two covers](Yin_C_A0525_v1.md#an-additive-size-for-quotients-of-modules).
Indeed the pullback of two finite free covers splits over each cover and has bases with inclusion matrices triangular with the corresponding relation matrix and an identity on the diagonal.
Any invertible change over \(S\) has value zero by applying (1) to both it and its inverse.
If \(L_1\subseteq L_2\subseteq S^l\) are finitely generated of full rank, their basis matrices satisfy \(D_1=D_2 D'\) with \(D'\) over \(S\) invertible over \(F\), so
\[
           \lambda(S^l/L_1)=\lambda(S^l/L_2)+\lambda(L_2/L_1) .
\]
This uses (6) only for the finitely presented quotients in this display.

For a finitely generated torsion module \(M=S^l/L\) set
\[
            \lambda(M)=\inf_{L_i\subseteq L}\lambda(S^l/L_i),
\]
where \(L_i\) ranges over the finitely generated full submodules of \(L\).
They form a directed family under sums with union \(L\), and the values are nonincreasing under enlargement.
The infimum is finite.
For a second generating list adjoin it to the first, expressing its generators by the first list.
By subtracting those expressions the kernel for the enlarged list becomes \(L\oplus S^j\) up to an invertible change over \(S\), where \(j\) is the added length.
The submodules \(L_i\oplus S^j\) are cofinal in its finitely generated full submodules.
Thus the infimum is the same, proving independence by the common enlargement.
This also proves that the value for any fixed finite list of generators and a directed union of relation modules with torsion quotients is the infimum of those quotient values.

For a finitely generated submodule \(N\subseteq M\), lift its generators by a matrix \(U\) into \(S^l\), and let \(N_i\) be their image in \(S^l/L_i\).
Each \(L_i+U S^j\) is finitely generated of full rank.
The formula for the two full submodules gives
\[
      \lambda(S^l/L_i)=\lambda(S^l/(L_i+U S^j))+\lambda(N_i).
\]
The relations on the lifted generators of \(N_i\) are exactly the inverse images \(U^{-1}L_i\) with union \(U^{-1}L\).
Passing to infima of the two decreasing nets proves additivity for \(N,M,M/N\).

For every torsion module take the supremum over its finitely generated submodules.
This agrees with the previous values by monotonicity on finitely generated submodules.
When \(M\) is finitely generated and \(N\) arbitrary, \(M/N\) is obtained from the directed union of the relation modules for \(M/N_i\) over all finitely generated \(N_i\subseteq N\).
Thus the infimum formula and the supremum for \(N\) give additivity again.
For arbitrary \(M\), apply this case to each finitely generated \(M_i\subseteq M\) with \(M_i\cap N\).
The intersections contain every finitely generated submodule of \(N\) eventually, and the images contain every finitely generated submodule of \(M/N\) eventually by lifting generators.
Taking directed suprema proves additivity, including infinite lengths.
All formulas are unchanged under twists of the module action by powers of \(\alpha\), since applying \(\alpha\) entrywise to a presentation preserves (6) by Gaussian elimination and invariance of \(v\).

### The size on a filtered subquotient

In the series case put \(R_{\ge j}=\{a\in R:\operatorname{supp}a\subseteq[j,\infty)\}\).
For \(D\) in (2), put \(M=R^d/D R^d\), and let \(M_j\) be the image of \(R_{\ge j}^d\).
These are decreasing right \(S\)-submodules and \(M_j=M_0 u^j\).
The module \(M_0/M_1\) is a finitely generated torsion right \(S\)-module.
It is generated by the constant coordinate vectors.
To check torsion for a constant column \(a\in S^d\), take \(D^{-1}a\) over \(\mathcal E\).
If the degrees of \(D\) are bounded below by \(b\), keep the finitely many terms through degree \(-b\) of this inverse image.
Multiply on the right by \(s\in S\setminus\{0\}\) clearing all their right coefficients by the Ore condition, using powers of \(u\) on the left.
The resulting column belongs to \(R^d\) and its image by \(D\) agrees with \(as\) through degree zero.
This proves torsion.

For right \(R\)-submodules \(L'\subseteq L\subseteq M\) give \(Y=L/L'\) the filtration
\[
                  Y_j=((L\cap M_j)+L')/L' .
\]
Every successive quotient is a subquotient of \(M_j/M_{j+1}\) and \(Y_j=Y_0u^j\).
Thus
\[
         w(Y):=\lambda(Y_0/Y_1)<\infty,\qquad
            \lambda(Y_i/Y_j)=(j-i)w(Y)\quad(i<j).                  \tag{7}
\]
These sizes add for nested subquotients with the induced filtrations.
For example at degrees zero and one the image of \(Y_0/Y_1\) in the corresponding quotient for \(Y/Z\) is surjective, with kernel \((Z\cap Y_0)/(Z\cap Y_1)\).
Taking submodules and quotients in succession gives the same filtrations for a nested chain by intersection and image.
In the constant case take \(w(Y)=\lambda(Y)\) directly.

Suppose \(f:Y\to Z\) is a surjective right \(R\)-linear map between such filtered subquotients, possibly from different matrices.
In the series case assume there is a nonnegative integer \(d_0\) with
\[
                        f(Y_j)\subseteq Z_{j-d_0}
                            \quad\text{for all }j.                  \tag{8}
\]
Then \(w(Y)\ge w(Z)\).
For the constant case this is additivity.
For the series case take a finitely generated \(S\)-submodule \(L_0\subseteq Z_0/Z_1\), and choose lifts of its generators in \(Z_0\) and preimages in \(Y\).
Some \(Y_{-a}\), \(a\ge0\), contains this finite set of preimages.
For any integer \(n>0\), take the images of their right multiples by \(1,u,\ldots,u^{n-1}\).
All lie in \(f(Y_{-a})\cap Z_0\), and those at step \(j\) generate a copy of the twisted \(L_0\) in \(Z_j/Z_{j+1}\).
Consequently the image of \(f(Y_{-a})\cap Z_0\) in \(Z_0/Z_n\) has length at least \(n\lambda(L_0)\), by filtering at those \(n\) steps.
By (8) this image is a subquotient of \(Y_{-a}/Y_{n+d_0}\).
Hence
\[
                  n\lambda(L_0)\le (n+d_0+a)w(Y).
\]
First let \(n\) tend to infinity and then take the supremum over \(L_0\).
The order of these operations allows arbitrary preimages of finitely many generators.
This proves the inequality, without any requirement on the images of other submodules under \(f\).

In particular, for an isomorphism with (8) in both directions the two sizes agree.
A sufficient condition for (8) is that a map on the subquotients be given on representatives by a fixed matrix over \(\mathcal E\) between the two ambient finite-dimensional spaces.
In this condition every representative in the first \(R^d\) of a member of its numerator submodule must be sent to a representative in the second \(R^{d'}\) of the stated image, allowing the quotient by its denominator submodule.
A common lower bound for the degrees of the matrix then gives (8).
This condition need hold only for representatives of the prescribed submodule.

### Reduction and changes of variables

Set \(M_P=V^l/PV^l\) and compute \(w(P)\) by giving \(M_P\) the size of \(R^d/D R^d\) in (2).
More generally compute a size for every nested subquotient of \(M_P\) using its image under the reduction.
To verify independence, the projection to the finite output coordinates in (2) and the insertion of just those coordinates back into \(W^l\) are ambient linear maps sending the specified submodules into the corresponding submodules and inducing inverse isomorphisms on the quotients.
Composing insertion, any ambient linear map inducing a map on the desired subquotients, and projection for the second reduction gives a matrix over \(\mathcal E\).
The criterion after (8) applies, even when the middle map only sends appropriate representatives into the required submodule.
In particular two reductions give equal sizes on every subquotient by using the identity in both directions.
The same reasoning proves invariance under the isomorphisms of pairs.

If \(D\) has nonnegative degrees and \(D_0\) is invertible over \(F\), then the least degree of \(Dy\) for any nonzero series column equals the least degree of \(y\).
Indeed the constant block acts invertibly on its first nonzero coefficient when coefficients are written on the left.
Consequently \(M_0/M_1=S^d/D_0 S^d\) under the constant vector map, proving (3) by (6).
The constant case follows from (6) alone.

For a block triangular system with diagonal blocks admitting (2), perform the reductions on the diagonal separately.
The infinite identity blocks can all be eliminated using isomorphisms of pairs.
In detail their combined diagonal submatrix is triangular with identities on the diagonal.
It and its inverse preserve the sum of the submodules, by finite substitution.
Eliminating them leaves a finite triangular matrix over \(R\) with the original finite diagonal blocks, since any correction involving different blocks follows a strict chain of block indices.
This proves (2) for the full system.

Consider now
\[
                          L=\begin{pmatrix}P&C\\0&T\end{pmatrix}.
\]
There is an exact sequence \(0\to M_P\to M_L\to M_T\to0\) by first-coordinate inclusion and second-coordinate projection, since \(T\) is invertible on its ambient space.
The inverse on the image of the inclusion is induced by \((x,y)\mapsto x-CT^{-1}y\), used when \(y\) belongs to the image of the specified submodule under \(T\).
The inverse from \(M_T\) to the quotient by that inclusion is induced by \(y\mapsto(0,y)\).
These are ambient linear formulas and the inverse maps are well defined on the stated subquotients by subtracting columns of \(L\).
Thus the two sizes in \(M_L\) agree with \(w(P)\) and \(w(T)\).
Additivity for nested subquotients proves the triangular rule by induction and permutation of blocks.

### A comparison without a length on the whole category

For (4), let \(I\) be the image of \(C V^n\) in \(M_P\).
The first-coordinate map induces a surjection
\[
                               M_Q\longrightarrow M_P/I .
\]
The inverse from \(M_P/I\) to the quotient of \(M_Q\) by the kernel \(L\) of this map uses \(z\mapsto(z,0)\), since changing \(z\) by a member of \(P V^l+C V^n\) changes that class only by \(L\).
The two sizes therefore agree.
There is an injection
\[
                         I\longrightarrow L,\qquad
                   [Cy]\longmapsto [(0,Xy)] .                      \tag{9}
\]
Indeed \(Xy\) belongs to \(V^n\) by assumption.
The vector \((0,Xy)\) equals \(Q(-P^{-1}Cy,y)\).
Since \(Q\) is invertible on the ambient space this vector belongs to \(Q(V^l\oplus V^n)\) exactly when \(Cy\in PV^l\).
This gives both well-definedness and injectivity.

For the comparison of sizes use the **inverse on the image** of (9).
It is induced by the ambient linear map
\[
                 (z,w)\longmapsto C X^{-1}(w-BP^{-1}z)-z .           \tag{10}
\]
Here \(X\) is invertible on the ambient space by Schur elimination.
On the prescribed representatives one has
\[
                 (z,w)=(0,Xy)+Q(a,b),\qquad
                   y,b\in V^n,\quad a\in V^l .
\]
Then
\[
                 w-BP^{-1}z=Xy+Ba+Ab-Ba-BP^{-1}Cb=X(y+b).
\]
Thus (10) has value \(Cy-Pa\), a representative of the required class in \(I\).
It satisfies (8) after reduction, so \(w(I)\le w(\operatorname{im}(9))\le w(L)\) by surjectivity and nonnegativity.
Using the filtrations in the two original presentations,
\[
            w(P)=w(I)+w(M_P/I)\le w(L)+w(M_Q/L)=w(Q).
\]
This proves (4).
No forward bound for (9) is needed.

### Combining the systems

Use variables \(z_i\) for the auxiliary columns and \(y_0,\ldots,y_{h-1}\) for the external input and intermediate columns.
Take the residuals
\[
           P_i z_i+C_i y_{i-1},\qquad
           B_i z_i+A_i y_{i-1}-y_i\quad(i<h)
\]
with the first residual for every \(1\le i\le h\), and final output \(B_h z_h+A_h y_{h-1}\).
Including \(y_0\) and this final output gives the full system \(Q\).
In the blocks of inputs \((z_i,y_{i-1})\) it is upper triangular with diagonal blocks \(Q_i\).
Omitting \(y_0\) and the final output gives the auxiliary system \(P\).
In the ordering \(z_1,y_1,z_2,y_2,\ldots,z_h\) it is lower triangular with diagonal blocks \(P_i\) and negative identities.
Solving the auxiliary equations gives \(y_i=X_i y_{i-1}\) and final output \(X_h\cdots X_1 y_0\).
Thus (4) and the triangular rule give (5).

The comparison uses a fixed degree loss for the maps in (8).
Even when (1) holds, an arbitrary algebraic isomorphism of subquotients need not have this property.
The [injections of C569](Yin_C_A0569_v1.md#two-disjoint-images-with-trivial-kernels) illustrate why checking the direction used in (10) is necessary.
The bounded literature search on 14 December 2026 UTC covered length functions, exact ranks and coefficient modules.
All extension and comparison formulas for the present unnormalized torsion modules were proved above.

## Current assessment

[Selected decision](#decision-reviewed-filtered-systems)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-14T07:02 |
| status | open |
| reason | The torsion lengths, filtered comparison and reduction for a product of systems await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both choices of the outer ring, reductions in arbitrary ambient spaces, the Schur comparison and its application to products. |
| argument | [Argument](#argument) | Whole proof, including (6)–(10), extensions to arbitrary coefficient torsion modules, filtration bounds and all explicit maps in the directions used. |
| dependency | [C517](Yin_C_A0517_v1.md#statement) | Dieudonné determinant and elementary operations over a division ring. |
| dependency | [C525](Yin_C_A0525_v1.md#an-additive-size-for-quotients-of-modules) | Two free covers in the finitely presented torsion case of (6). |
| support | [JZ19 and Li21](../audits/literature/JZ19/Yin_U001.md#exact-rank-to-length) | Precedent for infimum and supremum formulas on modules in the normalized setting. |
| support | [C569](Yin_C_A0569_v1.md#closed-images-and-the-inverse-bound) | Distinction between algebraic injections and degree bounds on the inverse, for comparison with the proof of (4). |

### Decision reviewed-filtered-systems

| Field | Value |
| --- | --- |
| date | 2026-12-14T07:22 |
| status | proved |
| reason | Sizes on the induced filtrations of subquotients compare under surjections with bounded degree loss. The inverse in (10) has just this property. Triangular combination therefore gives the product inequality without imposing invariance under arbitrary module isomorphisms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both choices of the outer ring, reductions in arbitrary ambient spaces, the Schur comparison and its application to products. |
| argument | [Argument](#argument) | Whole proof, including (6)–(10), extensions to arbitrary coefficient torsion modules, filtration bounds and all explicit maps in the directions used. |
| dependency | [C517](Yin_C_A0517_v1.md#statement) | Dieudonné determinant and elementary operations over a division ring. |
| dependency | [C525](Yin_C_A0525_v1.md#an-additive-size-for-quotients-of-modules) | Two free covers in the finitely presented torsion case of (6). |
| support | [JZ19 and Li21](../audits/literature/JZ19/Yin_U001.md#exact-rank-to-length) | Precedent for infimum and supremum formulas on modules in the normalized setting. |
| support | [C569](Yin_C_A0569_v1.md#closed-images-and-the-inverse-bound) | Distinction between algebraic injections and degree bounds on the inverse, for comparison with the proof of (4). |
| review | [Independent finding R516](../audits/reviews/Yin_R_A0516_v1.md#finding) | Both outer rings, the extension of torsion length, the filtration comparisons, the two elimination systems and the scope clarification for C569. |
