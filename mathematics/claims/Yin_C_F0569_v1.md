---
author: Yin
---

# Projecting the last singular direction for an exactly symmetric rank-two block

<a id="statement"></a>
## Centered comparison on symmetric ordinary sizes

Use the [planar array problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) with the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model).
Consider a strictly expanding block of least active rank two, with the [ordinary sites and symmetric correction](Yin_C_F0567_v1.md#statement) for the qualitative (L-off) and (D-trunc) arrays in any coupling.
Use an active coefficient supported in the first two rows and columns, invertible there, with the exact reflection sign required in that result.
Suppose the ordinary matrix \(L\) is complex symmetric over the field at the sizes under consideration, including its prescribed principal change.
Use the field, normalization, regular regions and principal correction of the [strict determinant comparison](Yin_C_F0566_v1.md#statement), working throughout in the given coordinates with the same bounded active block \(B\) and its bounded inverse on each regular region.
Require both necessary field inverses, and the same principal approximation to the true inverse as in that proof.
One may restrict to the event of exact ordinary symmetry over the field at each size.
For the full pencil \(M\) of channel order \(q\), almost surely on these sizes there are real \(c_n\) common to the disks and sheets such that
\[
                \frac1n\log|\det M|-c_n\longrightarrow q\,l(M(s))
\]
in every finite local \(L^v,\ v\ge1\), taking the maximum absolute error over the sheets.
Here \(s\) is the standard free semicircular tuple and \(l\) is the free logarithmic determinant with normalized channel trace.
In particular a symmetric full pencil has a symmetric ordinary matrix under the scalar principal change.
No assertion here gives that symmetry for a perturbed input law.

There is a useful identity before restriction to the Boolean cube.
For two members of the second star it lets one test the row change on the kernel of one observed column using the other member's full observation in that same column.
This gives the full projection at the second index as in [the one-sided bound](Yin_C_F0562_v1.md#statement), here with exact ordinary symmetry in the stated coordinates in place of its separation hypothesis.
For the first index, two normalized symmetric quadratic matrices are close to squares of linear vectors whenever the approximate kernels vary enough to require a further estimate.
The same identity then compares the two scalar squares on different subspaces of the two arguments.

<a id="argument"></a>
<a id="identity"></a>
## A scalar polarization

Use the [central cube](Yin_C_F0566_v1.md#primary) with \(x_0=1,\ x_j\in\{0,1\}\) for \(j>0\), homogenizing the central row and column as linear forms.
For two members write \(D,\widehat D\) for the symmetric deleted matrices, \(c(x)\) for their common border column and
\[
 f=-D^{-1}c,\quad \widehat f=-\widehat D^{-1}c,\qquad
 S=x_0^2 A_*-c^{\mathsf T}D^{-1}c,\quad
 \widehat S=x_0^2 A_*-c^{\mathsf T}\widehat D^{-1}c .
\]
At the second center let \(\pi_i\) extract the two marked channels.
With the actual row change \(u_0\) put
\[
 \widehat D-D=\pi_i^{\mathsf T}u_0+u_0^{\mathsf T}\pi_i,\qquad
 F=\pi_i f,\quad \widehat F=\pi_i\widehat f,\quad
 U=u_0 f,\quad \widehat U=u_0\widehat f,\qquad
 \Delta=\widehat S-S .
\]
For a scalar quadratic \(P\) write \(P[y,x]=(P(y+x)-P(y)-P(x))/2\).
Every complex column \(v\) of length two satisfies
\[
 \begin{aligned}
 (v^{\mathsf T}\Delta v)[y,x]
   &= (c(y)v)^{\mathsf T}(D^{-1}-\widehat D^{-1})c(x)v\\
   &= (\widehat F(y)v)^{\mathsf T}U(x)v
           +(\widehat U(y)v)^{\mathsf T}F(x)v .
 \end{aligned}                                                        \tag{1}
\]
The first equality uses the symmetry of the inverse difference.
The second uses \(\widehat D^{-1}(\widehat D-D)D^{-1}\).
In particular no extra term with exchanged arguments occurs in the second line.
For different columns the unpolarized identity is still
\[
  v^{\mathsf T}\Delta(x)w
     =(\widehat F(x)v)^{\mathsf T}U(x)w
                   +(\widehat U(x)v)^{\mathsf T}F(x)w .                \tag{2}
\]
At identical members the joint map \((F,\widehat F)\) has rank at most four, while \((F w,\widehat F v)\) can have rank four for independent \(v,w\).

<a id="second"></a>
## Full precision at the second index

Use the [full exponent disk test](Yin_C_F0562_v1.md#disk) at rank two on the event of exact symmetry over the field.
Keep its gap, scores, central cube and constants.
Use the separate [polynomial site theorem](Yin_C_F0539_v1.md#statement) throughout.
For projections starting at index three use the [ordinary proof](Yin_C_F0540_v1.md#ordinary) with the fixed invertible active block \(B\) in place of \(I_2\).
In its [equation (8)](Yin_C_F0540_v1.md#stars) insert \(B\) just before the sum over leaves.
The reflected column still vanishes on the selected maximal-minor direction.
Remove \(B\) after taking the adjugate of the transpose witness, using its bounded inverse on the enlarged chart.
This proves the same estimates with unchanged exponents in these coordinates.
The transpose uses \(B^{\mathsf T}\).
The primary disjoint forces in both disk proofs have minimum stretch bounded below by \(c/n\) on their active blocks for a fixed \(c>0\).
The full degree bounds use the original bordered minors.

Use equality of regularity labels for the [ordered packet selection](Yin_C_F0523_v1.md#selection).
A regular center has the determinant of the vectorized coefficients of \(F\) on each four positive axes bounded below by \(e^{-o(n)}\) at the specified point.
These are the separate width-eight degree-four tests for the four disjoint primary differences, using their polynomial lower stretch as in the [mixed determinant proof](Yin_C_F0562_v1.md#mixed).
Take sufficiently small fixed exceptions to leave at least \(0.9n\) centers.
The alternative at a regular center has its own such bound.
The annulus argument for the scaled determinants in the [polarization step](Yin_C_F0562_v1.md#division) therefore gives both individual surjections at cost \(e^{o(n)}\) on surviving lists.
Ordering by the minimum corner score of that disk test gives \(\|\Delta\|_\square\le e^{-t+o(n)}\) there.

Apply the [quadratic corner reduction](Yin_C_F0541_v2.md#argument) to \(\Delta\), with at most \(4r^3\) deletions for \(r=2\).
For a unit \(x\) on the retained axes with \(F(x)=0\), take \(v=e_1,e_2\) successively in (1).
The left side is at most \(e^{-t+o(n)}\) when \(\|y\|\le e^{o(n)}\).
Prescribe \(\widehat F(y)v\) to be each coordinate vector at that cost.
This gives \(\|U|_{\ker F}\|\le e^{-t+o(n)}\).
It also suffices for the transposed system, since its ordinary matrix and changed row coincide with the originals.
This replaces equation (4) of the polarization step.
Its signed maximal minors, annulus transfer and [recovery of the leading plane](Yin_C_F0562_v1.md#recovery) apply with \(B^{-1}\) acting on each vector of observed row sums before taking the first channel.
The marked scalar menus are unchanged.
The [area summation and complementary disks](Yin_C_F0562_v1.md#finish) now give its full exponent (1) at index two.
The symmetry condition is part of the one-member event used to select the entire cube and its alternatives.
No product law conditioned on symmetry is used.

<a id="deterministic"></a>
## A bound for the original cubics

Use the Boolean spaces and norms of the [two-error estimate](Yin_C_F0565_v1.md#statement), in particular \(\mathcal W(F)=\sum_{j,k} F_{jk} V_2\subset V_3\).
Use \(A\lesssim B\) and \(O_*(B)\) for bounds by \(C_m K^{C_m} B\), where \(m\) is the fixed number of positive axes and \(K\ge1\) bounds all test costs.
The constants are independent of every small singular or angular scale.
Write \(\gtrsim\) for the reversed inequality.

Assume \(0<\epsilon\le a\), and use a common bounded invertible change by congruence in the two central coordinates.
This acts by right multiplication on \(F,\widehat F,U,\widehat U\).
It preserves \(\mathcal W(F)\), and \(U\operatorname{adj} S\) changes by a bounded invertible right factor by the product rule for adjugates.
Bounds for both the change and its inverse are included in \(K\).
In the resulting coordinates suppose
\[
 \begin{gathered}
 S_{12}(e_0)=0,\qquad
 \|S\|_\square+\|\widehat S\|_\square\lesssim a,\qquad
        |S_{11}(x)|,\ |\widehat S_{11}(x)|\gtrsim a
                                      \quad\text{at every corner},\\
 \|\det S\|_\square+\|\det\widehat S\|_\square\lesssim a\epsilon ,
 \qquad
 \|\widehat S_{12}\|_{\square,T}\lesssim\|S_{12}\|_{\square,T}.
 \end{gathered}                                                        \tag{3}
\]
The last comparison is imposed on every sufficiently large restriction \(T\) used below.
Here and below restricting to positive axes \(T\) keeps \(x_0\), setting the other variables to zero.
Assume \(\|F\|_c+\|\widehat F\|_c\lesssim1\).
We will use two deletions of bounded total size, the first depending on \(S\) alone, and a map \(\Lambda\) of bounded rank chosen in that first step.
Both bounds are independent of \(m\).
On each sufficiently large restriction avoiding the first deletion assume that **each separately** of \(F,\widehat F\) maps
\[
                 \{x:x_0=0,\ \Lambda x_+=0\}
\]
onto all two by two matrices at cost \(O_*(1)\).
Also assume these individual surjections on every four positive coordinates alone without the \(\Lambda\) constraint.
Here \(x_+\) denotes the positive coordinates.
For restrictions after both deletions take at least nine positive coordinates and at least \(\operatorname{rank}\Lambda+4\).

On such a final restriction we have
\[
 \operatorname{dist}_\square\big(U\operatorname{adj} S,\mathcal W(F)\big)
                                             \lesssim a\sqrt{a\epsilon}. \tag{4}
\]
We give the argument next.

<a id="completion"></a>
## Completing the two matrices

Use the [bounded argument completion](Yin_C_F0565_v1.md#argument) of \(S\) including the first determinant extension in its [linear space argument](Yin_C_F0565_v1.md#extension).
This proof uses only (3) for the base matrix, with \(S(e_0)=\operatorname{diag}(d_0,\nu)\), \(|d_0|\asymp_* a,\ |\nu|\lesssim\epsilon\), where \(\asymp_*\) means both indicated inequalities.
It gives after the first deletion a symmetric quadratic matrix \(L_0\) in \(x_0,\Lambda x_+\) with \(L_0(e_0)=S(e_0)\), and \(R=S-L_0\) on corners.
In particular \(\|L_0\|_c+\|R\|_\square\lesssim a\), \(\|\det L_0\|_c\lesssim a\epsilon\), and for the determinant pairing \([X,Y]=\operatorname{Tr}((\operatorname{adj}X)Y)\)
\[
 \big\|[R(x),L_0(\cdot)]\big\|_c+|\det R(x)|\lesssim a\epsilon
                                                    \quad(x\text{ a corner}).
\]
The pairing with \(L_0(e_0)\) bounds \(|R_{22}|\lesssim\epsilon\), so symmetry and the determinant bound give \(|R_{12}|\lesssim\sqrt{a\epsilon}\).

On any restriction after the first deletion put
\[
 d=\max(\sqrt{a\epsilon},\|(L_0)_{12}\|_c),\qquad
 E=\operatorname{diag}(1,a/d),\qquad \lambda=a\epsilon/d^2,\qquad
 L_1=E L_0 E/a,\qquad R_1=E R E/a .
\]
Thus \(d\lesssim a\) and \(0<\lambda\le1\).
We have
\[
 \|L_1\|_c+\|R_1\|_\square\lesssim1,\qquad
 \|\det L_1\|_c+\big\|[R_1(x),L_1(\cdot)]\big\|_c\lesssim\lambda .        \tag{5}
\]
For entry 22 of \(L_0\), use \(\|(L_0)_{11}\|_c\gtrsim a\) and
\(\|(L_0)_{11}(L_0)_{22}\|_c\lesssim d^2\).
In fixed dimensions and degrees norms of polynomial products bound below a constant times the product of the norms, by compactness and absence of zero divisors.
This gives \(\|(L_0)_{22}\|_c\lesssim d^2/a\).
Condition (3) also gives
\[
                \|E S E/a\|_\square+\|E\widehat S E/a\|_\square
                                                               \lesssim1 .
\]
Indeed \(\|\widehat S_{12}\|_\square\lesssim d\), and at each corner division by \(\widehat S_{11}\) gives \(|\widehat S_{22}|\lesssim d^2/a\).

We record an elementary factorization for the case where \(\lambda\) is sufficiently small compared with a fixed reciprocal power of \(K\), allowing constants depending on \(m\).
For any symmetric matrix \(P\) of homogeneous quadratics bounded in coefficient norm by \(O_*(1)\), assume
\[
 \|\det P\|_c\lesssim\lambda,\qquad
 |P_{11}(e_0)|\gtrsim1,\qquad P_{12}(e_0)=0,\qquad \|P_{12}\|_c\gtrsim1 .
\]
Write
\[
 P_{11}=(s x_0+l)^2+A,\quad P_{12}=s x_0 h+B,\quad
 P_{22}=\nu' x_0^2+x_0 C+D'
\]
with \(l,h,C\) linear and \(A,B,D'\) quadratic in the positive coordinates.
Here \(s^2=P_{11}(e_0)\).
The coefficients at \(x_0^4,x_0^3,x_0^2\) give successively
\(\nu'=O_*(\lambda), C=O_*(\lambda), D'=h^2+O_*(\lambda)\).
The constant coefficient gives \(\|B\|_c^2\lesssim\|h\|_c^2+\lambda\), so \(\|h\|_c\gtrsim1\).
The coefficient at \(x_0\) gives \(2s h(lh-B)=O_*(\lambda)\).
Thus \(B=lh+O_*(\lambda)\), and the constant coefficient now gives \(A=O_*(\lambda)\), using the product lower bound each time.
Consequently
\[
                   P=g g^{\mathsf T}+O_*(\lambda),\qquad
                  g=(s x_0+l,h)^{\mathsf T}.                           \tag{6}
\]
The map \(g\) has a right inverse of cost \(O_*(1)\), first solving for \(h\) and then for \(x_0\).
It depends only on the linear arguments of \(P\) and \(x_0\).

Apply this to \(L_1\), whose off-diagonal coefficient norm is one in this range of \(\lambda\).
Equation (5) gives \(\|R_1\|_\square\lesssim\lambda\).
Indeed test the pairing against \(g g^{\mathsf T}\) at lifts of \(e_1,e_2,e_1+e_2\).
These three tests bound all three entries of each symmetric \(R_1(x)\).
For the complementary range the same estimate follows by increasing the fixed power of \(K\) in the upper bound.
It follows at all retained corners that
\[
    |\det(L_0+\Delta)|=|\det(\widehat S-R)|\lesssim d^2\lambda=a\epsilon .
\]
Use this first on the entire restriction after the first deletion.
The polynomial \(\det(L_0+\Delta)\) involves only the linear arguments of \(L_0\) and at most sixteen additional forms by (2).
The [second determinant extension](Yin_C_F0565_v1.md#extension) gives the same coefficient bound after a second bounded deletion.
On any final restriction recompute \(d,E,\lambda\) using that restriction.
All previous estimates for the base and the corner bounds still hold with the recomputed scales, and
\[
    L_2=E(L_0+\Delta)E/a,\qquad
                      \|\det L_2\|_c\lesssim\lambda .                   \tag{7}
\]

<a id="polarization"></a>
## Using the two kernels separately

For \(\beta\in\mathbb C^2\) put \(P_{j,\beta}=\beta^{\mathsf T} L_j\beta\), and set \(U_1=U E/a\), \(\widehat U_1=\widehat U E/a\).
By (1),
\[
 \begin{aligned}
 (P_{2,\beta}-P_{1,\beta})[y,x]
   &=(\widehat F(y)E\beta)^{\mathsf T}U_1(x)\beta\\
   &\hspace{9mm}+(\widehat U_1(y)\beta)^{\mathsf T} F(x)E\beta .
 \end{aligned}                                                        \tag{8}
\]
For every unit \(\beta\) this bilinear form has norm \(O_*(1)\).
In fact the quadratic is bounded on corners by (3) and the normalized corner estimates.
Mixed positive coefficients are controlled by second differences.
For each positive axis \(e_j\) take two disjoint sets of four other positive axes.
Use the separate sections on them to find \(v,w\) of norm \(O_*(1)\) with \(F(v)=F(e_j)\) and \(\widehat F(w)=\widehat F(e_j)\), respectively.
The right side of (8) vanishes at \(x=e_j-v,\ y=e_j-w\).
Only the \(j\)-th diagonal appears among the diagonal coefficients in the left side, so it is bounded as well.
First differences then give the mixed coefficients with \(x_0\) and the base gives the \(x_0^2\) coefficient.
Using the coordinate vectors and their normalized sum shows \(\|L_2\|_c\lesssim1\).

Write \(X=\ker F,\ Y=\ker\widehat F\) on the final linear space including \(x_0\).
For \(x\in X,\ \|x\|\le1\), use (8) with \(\widehat F(y) E\beta\) prescribed to be each coordinate vector.
Such \(y\) have norm \(O_*(1)\) since \(\|E\beta\|\gtrsim1\).
Thus \(\|U_1|_X\|\lesssim1\).
In particular, when \(\lambda\) is at least the reciprocal polynomial used in (6), the bound
\(\|U_1(x)\operatorname{adj} L_1(x)\|\lesssim\lambda\) holds on this unit ball by increasing the fixed cost.

For smaller \(\lambda\) write \(L_1=g g^{\mathsf T}+O_*(\lambda)\) as in (6).
The map \(g\) has a right inverse of cost \(O_*(1)\) on each of \(X,Y\).
Indeed subtract from an arbitrary lift the section of \(F\) or \(\widehat F\) on \(x_0=0,\Lambda x_+=0\) applied to its value.
This preserves \(g\).
On \(Y\times X\) equation (8) gives
\[
 P_{2,\beta}[y,x]=P_{1,\beta}[y,x]
          =(\beta^{\mathsf T}g(y))(\beta^{\mathsf T}g(x))
                        +O_*(\lambda)\qquad(\|x\|,\|y\|\lesssim1).      \tag{9}
\]
For each unit \(\beta\) lift \(\bar\beta\) separately to \(x_\beta\in X,\ y_\beta\in Y\) at that cost.
The right side at this pair is \(1+O_*(\lambda)\), so
\(\|P_{2,\beta}\|_c\gtrsim1\) uniformly in \(\beta\).

At the base \(L_2(e_0)=E\widehat S(e_0)E/a\) has upper left entry of modulus \(\gtrsim1\).
Shear the second column by subtracting the first times the ratio of entries 12 and 11 at the base, and use the transpose operation on the rows.
This congruence and its inverse cost \(O_*(1)\).
By the uniform lower bound just proved, the new entry 22 has coefficient norm \(\gtrsim1\).
The entry 11 has the same lower bound.
The determinant estimate (7) and the product lower bound imply that the new entry 12 has norm \(\gtrsim1\).
Apply (6) in this basis and undo the shear to get \(L_2=k k^{\mathsf T}+O_*(\lambda)\) in the original normalized basis, with \(\|k\|_c\lesssim1\).

Equation (9) at the lifted pair implies \(|\beta^{\mathsf T} k(y_\beta)|\gtrsim1\).
For any unit \(x\in X\) and unit \(\beta\) such that \(\beta^{\mathsf T}g(x)=0\), use (9) at \(y_\beta,x\).
It yields \(|\beta^{\mathsf T} k(x)|\lesssim\lambda\).
Now the left side of (8) is \(O_*(\lambda)\) for every \(y\) of norm \(O_*(1)\).
Prescribing \(\widehat F(y)E\beta\) as before gives \(\|U_1(x)\beta\|\lesssim\lambda\).
Every column of \(\operatorname{adj}(g(x)g(x)^{\mathsf T})\) lies in the kernel of \(g(x)^{\mathsf T}\), also when \(g(x)=0\).
By (6) and \(\|U_1|_X\|\lesssim1\) this proves
\[
              \|U_1(x)\operatorname{adj} L_1(x)\|\lesssim\lambda
                                          \qquad(x\in X,\ \|x\|\le1).
\]

Project the argument of this cubic onto \(X\) as in the [return to the actual corners](Yin_C_F0565_v1.md#quotient).
The difference belongs to \(\mathcal W(F)\) since the complementary projection factors linearly through \(F\).
In \(U_1\operatorname{adj} R_1\) project only the argument of \(U_1\), which is allowed for the same reason.
The bound \(\|R_1\|_\square\lesssim\lambda\) gives the same error.
By linearity of the order-two adjugate this bounds \(U_1\operatorname{adj}(E S E/a)\) modulo \(\mathcal W(F)\) by \(O_*(\lambda)\).
The matrix just bounded is \(d^{-2}U\operatorname{adj} S\,E^{-1}\).
Multiplication back costs at most \(O_*(ad)\), proving (4) since \(d\lambda=a\epsilon/d\le\sqrt{a\epsilon}\).

<a id="selection"></a>
## The tests on ordered changes

Use the [disk requirement](Yin_C_F0566_v1.md#argument) at \(t=v_1-v_0\ge2u^++100\alpha n,\ u=v_2-v_1\), with the full second-index estimate above.
Continue with the [primary cube and grouped base](Yin_C_F0566_v1.md#primary) on the event of exact symmetry.
Use the [symmetric principal deletion](Yin_C_F0567_v1.md#statement) and separate polynomial tests throughout.
Use the same finite force, recovery, graph and observation choices with \(p=27\) as in the [two alternatives](Yin_C_F0566_v1.md#choices).
If \(M\) bounds the total number of deletions in the deterministic argument and \(L_*\) bounds the rank of \(\Lambda\), take \(m\) large enough for \(m-2M\ge p,\ m-M\ge\max(40,L_*+4)\).
The two original counts from the bounded argument completion and the two determinant extensions suffice, since we used no other deletion in (4).

Take good annulus parameters for a member as in the [parameter argument](Yin_C_F0566_v1.md#parameters), replacing its joint tests by the separate tests below.
Require also the lower bound \(e^u\|d_* S(x)\|\ge e^{-g_0}\) on every grouped corner.
The grouping gives the requisite lower bounds at the specified point on all those corners by the same cofactor calculation, so the finite extra annulus losses are \(o(1)\).
At such parameters put \(a=\|S(e_0)\|\) and \(\epsilon=e^{-t+5g_0}\).
Then
\[
 a=e^{-u+o(n)},\qquad \min_x\|S(x)\|\ge a e^{-o(n)},\qquad
               \|\det S\|_\square\le a\epsilon e^{o(n)} .
\]
In the [positive parameter mass selection](Yin_C_F0566_v1.md#packets) use the score \(t+u=v_2-v_0\) of the member's base, independent of the sampled parameter.
This ensures \(\|\det\widehat S\|_\square\le e^{-t-u+o(n)}\) at common good parameters by the alternative's own scaled determinant bound.
Only this one ordering is needed.

For the congruence in (3) choose a unit column \(v\) with \(|v^{\mathsf T} S(x)v|\ge c_m\|S(x)\|\) at all corners.
Such a choice from a fixed finite list is possible by compactness of the tuple of normalized nonzero symmetric matrices.
For each tuple the product of their nonzero quadratic forms is nonzero, and the resulting open neighborhoods have a finite subcover.
Start the second column with a unitary complement to \(v\), and subtract the multiple of \(v\) making the base off-diagonal entry zero.
Denote the result by \(w\).
Both the basis and its inverse cost \(e^{o(n)}\) because the normalized base lower bound is fixed.
Make the choice from the first member alone before selecting comparison centers.

Use only the following bounded-rank pair tests, writing \(F,\widehat F,S,\widehat S\) here in the original coordinates.

* Include \(v^{\mathsf T}\widehat S(x)v/\widehat a\) at all corners, with \(\widehat a=\|\widehat S(e_0)\|\).
  These have the required diagonal lower and pair upper bounds by the choice of \(v\) and the good parameters.
* For each of \((v,w),(v,v+w),(w,v+w)\) write the pair as \((b,c)\).
  Use the [augmented minor construction](Yin_C_F0564_v1.md#test) on the full cube and every restriction of size at least \(m-M\), for the span of the entries of \(S\) and separately for that of \(\widehat S\), using degree two and the **four** forms \((F c,\widehat F b)\).
  Its Boolean multiplication argument needs at most \(4\cdot2+4\cdot4=24\) positive axes for four functions of degree two and four forms.
  At identical members these forms are obtained from all four entries of \(F\) by a bounded invertible substitution.
  Therefore the uniform coefficient lower bound of the augmented minor proof applies after this substitution at cost \(e^{o(n)}\).
  Identity (2) puts the difference of the scalar entries \(b^{\mathsf T}S c,\ b^{\mathsf T}\widehat S c\) in the product space of those four forms with \(V_1\).
  The [quotient comparison](Yin_C_F0564_v1.md#ordered) thus compares their two norms on each tested restriction in both directions.
  The three scalar functionals span the symmetric entries with inverse cost \(e^{o(n)}\), since subtracting the first from each of the other two gives the two diagonal functionals.
  The full-cube comparisons give \(\widehat a\asymp_* a\) using each member's own upper bound relative to its base norm.
  The first pair gives the last bound of (3) on every tested restriction.
  Together with the preceding corner tests this gives all of (3).
* Include each member's determinant on every four positive axes for its vectorized observation.
  For every eligible restriction after the first deletion chosen from the base include the determinants for both observations on four orthonormal directions in the positive kernel of \(\Lambda\) there.
  These directions are chosen from the base before testing sites.
  On the diagonal this determinant is a nonzero polynomial with coefficient norm bounded below, since the four directions can be completed to a unitary.
  The tested simultaneous column changes to the basis \(v,w\) preserve these separate right inverse estimates at subexponential cost.

All diagonal lower bounds involving the observations follow by the [single-frame theorem](Yin_C_F0539_v1.md#statement) with the padded width \(2(m+1)\) and the fixed degrees just used.
The [disjoint force substitution](Yin_C_F0564_v1.md#test) costs a polynomial in \(n\), since the active block and its inverse are bounded, the central identity controls the unforced coefficient, and all positive forces have disjoint support.
Choose exceptional fractions for the finite tests summing to less than \(1/100\).
Every factor is polynomial in finite numerical lists of the two individual members, splitting by their finite discrete choices.
In particular the bases \(v,w\), directions in the kernel of \(\Lambda\), and normalized matrices of the alternative are entries of those individual lists.
The product of tests is of bounded rank on every fiber and its upper bound is \(e^{o(n)}\).
Use the same Borel rank and basis choices and annulus availability argument as in the [mixed selection](Yin_C_F0566_v1.md#mixed), with the full good parameter set in place of each median half.
The qualifying center mass is at least \(1/4\) outside fewer than \(n/10\) centers per member by averaging.
For each permitted alternative a parameter mass at least \(c>0\) therefore supplies all bounds with \(K=e^{C\xi n+o(n)}\), by the cofactor estimates in that selection.
Here \(\xi\) is the small exponent in the permitted comparison, chosen after the fixed dimensions.

<a id="recovery"></a>
## Recovering the projected direction

Since \(u\ge-O(w_{\rm grid})\) by the principal deletion comparison, with \(w_{\rm grid}=n^{1-1/1000}\), (4) gives
\[
  \operatorname{dist}_\square\big(u_0 f\operatorname{adj} S,\mathcal W(F)\big)
                                      \le e^{-u-t/2+\alpha n}           \tag{10}
\]
on the surviving restriction in the original coordinates.
Indeed \(a\sqrt{a\epsilon}=e^{-3u/2-t/2+o(n)}\), so a fixed sufficiently small \(\xi\) absorbs all permitted comparison costs.
This estimate pays no factor growing with \(t\), even if \(t/n\) is unbounded.
For each alternative some fixed surviving list works on parameter mass at least \(c/2^m\) by pigeonholing the possible deletions.
The two alternatives of one mark have at least \(p\) common positive axes.
Further restriction preserves (10), and the [pigeonholing of marks](Yin_C_F0566_v1.md#transfer) gives one common \(p\)-subset for the observation.

Now use the [cubic direction](Yin_C_F0566_v1.md#directions) and [unforced recovery](Yin_C_F0566_v1.md#recovery) with \(m_R=t/2\).
Before selecting the first row in its (14), remove the common invertible block \(B\) from the vector-valued observation by \(B^{-1}\) at the sampled parameter.
The quantities transferred from the annuli are again the fixed scalar sums with level-independent weights.
The two alternatives use the same direction of the base on the same restricted list.
The residual of the recovered column is bounded by \(e^{-t+O(w_{\rm grid})}\), and the projected tail from index two by the full exponent argument above.
Consequently the leading unit vector has projection at most \(e^{-t/2+5\alpha n}\) off the allowed disk exceptions.
On the gap disks the leading line is unique and the right lines of \(L,L^{\mathsf T}\) coincide, so the same projection works for both, enlarging the two removed spaces if needed.
This yields the required product bound.
The conditional probability estimate and [area integration](Yin_C_F0566_v1.md#area) use exactly the single-member tests just specified, including the annulus loss for the separate polynomial tests.

On the complementary disks the full second-index estimate bounds the leading projected summand by \(e^{102\alpha n+O(w_{\rm grid})}\).
Thus the same dimension and area limits remove the remaining positive inverse logarithm in area on all sheets.
With the symmetric scalar change approximating the true ordinary inverse, use the [true inverse transfer](Yin_C_F0540_v1.md#projection) and enlarge by both spaces in the [one-logarithm comparison](Yin_C_F0542_v1.md#statement).
This gives the stated strict comparison with scalar centering and the same finite local norm upgrade as in the area integration.
Its extension to a general rational evaluation would require corresponding choices for every relevant strict block and every input perturbation used there.
The argument uses exact transpose symmetry in (1), including at both members, and supplies no estimate of the additional error under approximate symmetry.

## Current assessment

[Selected decision](#decision-symmetric-reviewed)

## Assessment history

### Decision symmetric-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:05 |
| status | open |
| reason | The scalar polarization uses the two separate observation kernels and a factorization of symmetric quadratics. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Symmetric comparison](#statement) | Full second projection and comparison on qualifying sizes. |
| argument | [Polarization](#argument) | Whole argument starting with the scalar identity. |
| support | [Second index](#second) | Separate observations and the full exponent. |
| support | [Cubic](#deterministic) | Bounds and pointwise assumptions. |
| support | [Factorization](#completion) | Both determinant extensions and linear square. |
| support | [Two kernels](#polarization) | Restricting the two arguments separately. |
| support | [Ordered comparisons](#selection) | Simultaneous tests compatible with exact symmetry. |
| support | [First direction](#recovery) | Annulus transfer, area and centering. |
| support | [planar array problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar question. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry convention. |
| dependency | [symmetric principal deletion](Yin_C_F0567_v1.md#statement) | Frozen corrections, coordinates and deletion bounds. |
| dependency | [strict determinant comparison](Yin_C_F0566_v1.md#statement) | Field and comparison conventions. |
| dependency | [the one-sided bound](Yin_C_F0562_v1.md#statement) | Full exponent test at rank two. |
| dependency | [primary cube and grouped base](Yin_C_F0566_v1.md#primary) | Primary forces and grouped cube. |
| dependency | [full exponent disk test](Yin_C_F0562_v1.md#disk) | Gaps, data and constants. |
| dependency | [single-frame theorem](Yin_C_F0539_v1.md#statement) | Polynomial tests on one frame in all uses. |
| dependency | [ordinary proof](Yin_C_F0540_v1.md#ordinary) | Full estimates from the next index. |
| dependency | [equation (8)](Yin_C_F0540_v1.md#stars) | Mark change with fixed invertible active block. |
| dependency | [ordered packet selection](Yin_C_F0523_v1.md#selection) | Order with equality of regularity labels. |
| dependency | [mixed determinant proof](Yin_C_F0562_v1.md#mixed) | Individual surjections. |
| dependency | [polarization step](Yin_C_F0562_v1.md#division) | Annuli and signed minors. |
| dependency | [quadratic corner reduction](Yin_C_F0541_v2.md#argument) | Deleting axes for a quadratic bound. |
| dependency | [recovery of the leading plane](Yin_C_F0562_v1.md#recovery) | Second-index recovery. |
| dependency | [area summation and complementary disks](Yin_C_F0562_v1.md#finish) | End of the disk proof. |
| dependency | [two-error estimate](Yin_C_F0565_v1.md#statement) | Boolean norms and product spaces. |
| dependency | [bounded argument completion](Yin_C_F0565_v1.md#argument) | Completion and pairing estimates. |
| dependency | [second determinant extension](Yin_C_F0565_v1.md#extension) | Two extrapolations. |
| dependency | [return to the actual corners](Yin_C_F0565_v1.md#quotient) | Passing through the observation quotient. |
| dependency | [disk requirement](Yin_C_F0566_v1.md#argument) | Product requirement on a gap disk. |
| dependency | [two alternatives](Yin_C_F0566_v1.md#choices) | List sizes and marks. |
| dependency | [parameter argument](Yin_C_F0566_v1.md#parameters) | Good annulus parameters. |
| dependency | [positive parameter mass selection](Yin_C_F0566_v1.md#packets) | Ordered selection on positive mass. |
| dependency | [disjoint force substitution](Yin_C_F0564_v1.md#test) | Augmented minors and substitution. |
| dependency | [quotient comparison](Yin_C_F0564_v1.md#ordered) | Scalar comparisons via four forms. |
| dependency | [mixed selection](Yin_C_F0566_v1.md#mixed) | Bounded rank and Borel choices. |
| dependency | [pigeonholing of marks](Yin_C_F0566_v1.md#transfer) | Common sublist for both alternatives. |
| dependency | [cubic direction](Yin_C_F0566_v1.md#directions) | One detecting polynomial row. |
| dependency | [unforced recovery](Yin_C_F0566_v1.md#recovery) | Unforced column and projection. |
| dependency | [area integration](Yin_C_F0566_v1.md#area) | Summation and upgrade. |
| dependency | [true inverse transfer](Yin_C_F0540_v1.md#projection) | Choice of correction and approximation. |
| dependency | [one-logarithm comparison](Yin_C_F0542_v1.md#statement) | Both inclusions at rank two. |

### Decision symmetric-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:14 |
| status | proved |
| reason | The scalar polarization preserves the two distinct kernels, and both symmetric factorizations retain the determinant precision. The separate tests and the common cubic observation then remove the last projected singular term. Independent review confirms the stated exact symmetry, field inverse and principal approximation hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Symmetric comparison](#statement) | Full second projection and comparison on qualifying sizes. |
| argument | [Polarization](#argument) | Whole argument starting with the scalar identity. |
| support | [Second index](#second) | Separate observations and the full exponent. |
| support | [Cubic](#deterministic) | Bounds and pointwise assumptions. |
| support | [Factorization](#completion) | Both determinant extensions and linear square. |
| support | [Two kernels](#polarization) | Restricting the two arguments separately. |
| support | [Ordered comparisons](#selection) | Simultaneous tests compatible with exact symmetry. |
| support | [First direction](#recovery) | Annulus transfer, area and centering. |
| support | [planar array problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar question. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Entry convention. |
| dependency | [symmetric principal deletion](Yin_C_F0567_v1.md#statement) | Frozen corrections, coordinates and deletion bounds. |
| dependency | [strict determinant comparison](Yin_C_F0566_v1.md#statement) | Field and comparison conventions. |
| dependency | [the one-sided bound](Yin_C_F0562_v1.md#statement) | Full exponent test at rank two. |
| dependency | [primary cube and grouped base](Yin_C_F0566_v1.md#primary) | Primary forces and grouped cube. |
| dependency | [full exponent disk test](Yin_C_F0562_v1.md#disk) | Gaps, data and constants. |
| dependency | [single-frame theorem](Yin_C_F0539_v1.md#statement) | Polynomial tests on one frame in all uses. |
| dependency | [ordinary proof](Yin_C_F0540_v1.md#ordinary) | Full estimates from the next index. |
| dependency | [equation (8)](Yin_C_F0540_v1.md#stars) | Mark change with fixed invertible active block. |
| dependency | [ordered packet selection](Yin_C_F0523_v1.md#selection) | Order with equality of regularity labels. |
| dependency | [mixed determinant proof](Yin_C_F0562_v1.md#mixed) | Individual surjections. |
| dependency | [polarization step](Yin_C_F0562_v1.md#division) | Annuli and signed minors. |
| dependency | [quadratic corner reduction](Yin_C_F0541_v2.md#argument) | Deleting axes for a quadratic bound. |
| dependency | [recovery of the leading plane](Yin_C_F0562_v1.md#recovery) | Second-index recovery. |
| dependency | [area summation and complementary disks](Yin_C_F0562_v1.md#finish) | End of the disk proof. |
| dependency | [two-error estimate](Yin_C_F0565_v1.md#statement) | Boolean norms and product spaces. |
| dependency | [bounded argument completion](Yin_C_F0565_v1.md#argument) | Completion and pairing estimates. |
| dependency | [second determinant extension](Yin_C_F0565_v1.md#extension) | Two extrapolations. |
| dependency | [return to the actual corners](Yin_C_F0565_v1.md#quotient) | Passing through the observation quotient. |
| dependency | [disk requirement](Yin_C_F0566_v1.md#argument) | Product requirement on a gap disk. |
| dependency | [two alternatives](Yin_C_F0566_v1.md#choices) | List sizes and marks. |
| dependency | [parameter argument](Yin_C_F0566_v1.md#parameters) | Good annulus parameters. |
| dependency | [positive parameter mass selection](Yin_C_F0566_v1.md#packets) | Ordered selection on positive mass. |
| dependency | [disjoint force substitution](Yin_C_F0564_v1.md#test) | Augmented minors and substitution. |
| dependency | [quotient comparison](Yin_C_F0564_v1.md#ordered) | Scalar comparisons via four forms. |
| dependency | [mixed selection](Yin_C_F0566_v1.md#mixed) | Bounded rank and Borel choices. |
| dependency | [pigeonholing of marks](Yin_C_F0566_v1.md#transfer) | Common sublist for both alternatives. |
| dependency | [cubic direction](Yin_C_F0566_v1.md#directions) | One detecting polynomial row. |
| dependency | [unforced recovery](Yin_C_F0566_v1.md#recovery) | Unforced column and projection. |
| dependency | [area integration](Yin_C_F0566_v1.md#area) | Summation and upgrade. |
| dependency | [true inverse transfer](Yin_C_F0540_v1.md#projection) | Choice of correction and approximation. |
| dependency | [one-logarithm comparison](Yin_C_F0542_v1.md#statement) | Both inclusions at rank two. |
| review | [Independent review](../audits/reviews/Yin_R_F0572_v1.md#finding) | Independent review of the centered comparison and full second projection for exactly symmetric ordinary matrices at rank two. |
