---
author: Yin
---
# Full rank of the correction matrix for generic integral lifts on the full triangle complex

In the marked triangle construction two rectangular matrices multiply to a central difference times the identity in positive characteristic.
After lifting the factors to integers one can subtract that difference and divide by the characteristic.
At every nontrivial unitary character of the center this correction matrix has full rank for a Zariski open dense set of lifts.
All coefficients at grid points may be fixed at their original interpolation values.
The proof uses the free generators connecting the determinant levels, together with a dimension inequality for subspaces of one finite coefficient space.

I obtained this project deduction as a delegated researcher for Yin on 23 December 2026 UTC for [A0005](../tasks/Yin_T_A0005_v1.md#contract).
The [leg estimates of C1358](Yin_C_A1358_v1.md#statement) give the rank of the product for certain lifts.
Here we treat the correction itself, with a different criterion on the coefficients, in the [full central extension of C756](Yin_C_A0756_v1.md#one-central-generator-for-all-the-faces).
The jump at the trivial character leaves all individual character ranks integral.

## Statement

### The full complex and the matrices

Use the full point set and the grid of [C755](Yin_C_A0755_v1.md#a-regular-incidence-system-of-large-girth).
Thus \(k=\mathbb F_q\), \(q=p^a\) with \(p\) prime and \(a\ge1\), \(q\ge32\cdot1600^{200}\), \(s=\lfloor q/800\rfloor\), and
\[
  Z=k^{200},\qquad E=C^{200},\qquad |C|=s,\qquad
  m=q^{200},\quad r=s^{200},\quad n=qr .
\]
Here \(C\) consists of the first \(s\) elements of \(k\) in the chosen ordering.
Points are the matrices \(I_2+\sum_{j=1}^{50}U^j Z_j\) over \(k[U]/(U^{51})\), in the affine coordinates of C755 with first coordinate \(z_0=(Z_1)_{12}\).
The line \(i(z,t)\) of color \(t\in k\) through \(z\) consists of the \(z(I_2+cU\binom1t(-t,1))\), \(c\in k\).
Every line lies in a single determinant level \(Z_h=\{z:\det z=h\}\).
By [C765](Yin_C_A0765_v1.md#conclusions) there are \(H=q^{50}\) levels of size \(q^{150}\).

Use all faces of the complex with apexes \(O_z\), common tips \(V_u,W_v\) for \(u,v\in k\), legs \(l_{z,u}:O_z\to V_u\), \(r_{z,v}:O_z\to W_v\), and hypotenuses \(x_{i,u}:V_u\to W_{u+t}\) for lines of color \(t\).
Use based edge labels \(g_e\) with a spanning tree and multiply paths in traversal order.
In the extension \(\widetilde G\) of C756 the central generator \(\zeta\) has infinite order, and with \(i=i(z,v-u)\) the relation is
\[
  g_{l_{z,u}} g_{x_{i,u}}g_{r_{z,v}}^{-1}
  =\begin{cases}
     \zeta^{-1}& z\in E,\ v-u=z_0,\\
     1&\text{otherwise}.
    \end{cases}
\]
Write \(\operatorname{rk}_w\) for rank in the twisted regular representation at \(\zeta=w\in\mathbb T\).
Equivalently, choose a section of \(G=\widetilde G/\langle\zeta\rangle\) with factor set \(\zeta^{c(g,g')}\) and use left translations with multiplier \(w^{c(g,g')}\), as in [C1358](Yin_C_A1358_v1.md#the-estimate-on-the-legs).
Rank is the trace of the range projection, with trace at the identity summed over matrix diagonals.

Put \(R=ar\), \(N=qR=an\), \(d=aq^{150}\), \(M=Hd=am\).
For \(z\in Z\) take scalar matrices \(F_z,G_z\in M_{R,a}(\mathbb C)\) whose block rows are indexed by \(b\in E\).
The same matrices are used at every tip.
Let \(I_b:\mathbb C^a\to\mathbb C^R\) denote the coordinate inclusion at \(b\).
Fix any subset \(K\subseteq E\) and require \(F_b=G_b=I_b\) for \(b\in K\).
Define
\[
 B_{u,z}=F_z g_{l_{z,u}}^{-1},\qquad
 D_{z,v}=G_z^{\mathsf T}g_{r_{z,v}},\qquad D_1=DJ ,
\]
where the signed permutation with translation blocks \(J\) has its only nonzero block in column \((b,u)\) at \(V_u\) in row \((b,u+b_0)\) at \(W_{u+b_0}\), equal to
\(-I_a g_{x_{i(b,b_0),u}}^{-1}\).
Thus \(B\) has size \(N\times M\) and \(D_1\) has size \(M\times N\).

### The coefficient condition and the ranks

In \(\mathbb C^R\) take the coordinate subspaces \(E_h\) on \(E\cap Z_h\).
Put
\[
 e_h=\dim E_h,\qquad
 d_h=e_h+a|Z_h\setminus K|,\qquad
 \rho=\frac{\sum_h d_h}{R}=\frac{M+R-a|K|}{R}.
\]
For \(L=F,G\) define
\[
 U_h(L)=E_h+\sum_{z\in Z_h\setminus K}\operatorname{ran}L_z .
\]
Our hypothesis on each of the two arrays is
\[
 \dim U_h(L)=d_h\quad(\text{all }h),\qquad
 \sum_h\dim(U_h(L)\cap W)\le \rho\dim W
                      \quad(W\subseteq\mathbb C^R\text{ a subspace}).       \tag{1}
\]

Under (1), at every \(w\in\mathbb T\),
\[
 \operatorname{rk}_w B=\operatorname{rk}_w D_1
    =\operatorname{rk}_w(BD_1)=M .
\]
For any \(\alpha\in\mathbb C\setminus\{0\}\), excluding also \(-qw\) when \(K\ne\varnothing\),
\[
 \operatorname{rk}_w(BD_1-\alpha I_N)=N,\qquad
 \operatorname{rk}_w(D_1 B-\alpha I_M)=M .                           \tag{2}
\]
In particular
\[
 \operatorname{rk}_w\left(\frac{BD_1-(1-\zeta)I_N}{p}\right)
   =\begin{cases}
      M&w=1,\\
      N&w\ne1 .
     \end{cases}                                                     \tag{3}
\]
These conclusions concern von Neumann rank and do not require a spectral gap.

Condition (1) holds on a Zariski open dense subset of the free scalar entries with the prescribed columns on \(K\).
The same holds if, for every \(b,z\), the \(a\times a\) block of \(G_z\) at \(b\) is the transpose of the corresponding block of \(F_z\).
This permits identical lifted multiplication matrices in both leg arrays before the placement of \(J\).

Specifically, in any fixed \(\mathbb F_p\)-basis of \(k\), require the blocks of \(F_z\) and the corresponding blocks of \(G_z^{\mathsf T}\) to be integral lifts of multiplication by
\[
 f_b(z)=\prod_{\nu=0}^{199}\ \prod_{\lambda\in C\setminus\{b_\nu\}}
             \frac{z_\nu-\lambda}{b_\nu-\lambda}.
\]
All free entries may be chosen independently in their residue classes, or the two lifts may be taken identical as above.
The matrix in (3) is then integral by the [full grid product identity of C1358](Yin_C_A1358_v1.md#the-product-on-the-marked-incidences), which uses the interpolation values on all of \(E\) modulo \(p\).
For each fixed grid the proportion of these choices satisfying (1) tends to one as the free integer representatives vary in \([-T,T]\) and \(T\to\infty\).
This includes \(K=E\), with no change at any marked point.
For lifts satisfying (1), the matrix in (3) has rank \((M+(l-1)N)/l\) in every quotient by \(\zeta^l=1\), \(l\ge1\), by averaging the characters.
It yields no violation of the rank lattice \(l^{-1}\mathbb Z\) of [A0005](../tasks/Yin_T_A0005_v1.md#contract), including after restriction to any set of central characters.

## Argument

### Independent letters at the tips

At a fixed \(w\), right multiplication by \(J^{-1}\) turns \(BD_1-\alpha I_N\) into
\[
                           X=BD-\alpha J^{-1}.
\]
For each \(h\) use the local based edges in the complex on \(Z_h\) to form \(B_h,D_h\) by retaining just these point indices.
Write \(J_h^{-1}\) for the corresponding part of \(J^{-1}\) on \(E_h\) at all tips, extended by zero on the other coordinates.
We use this notation for the inverse between the indicated coordinate subspaces.
Put \(A_h=B_hD_h-\alpha J_h^{-1}\).
The local central relation is the same as in the full group.
If a piece has no marks its relations are untwisted.

For rank calculations we may use the tracial free product of the local twisted group von Neumann algebras with one free Haar unitary \(Y_{h,P}\) for every level \(h\) and every tip \(P\), all free from the local algebras.
Set
\[
 T_h=\operatorname{diag}_{u}(I_R Y_{h,V_u}),\qquad
 S_h=\operatorname{diag}_{v}(I_R Y_{h,W_v}^{-1}).
\]
In these coordinates the three matrices \(X,B,D\) have the ranks of
\[
 \sum_h T_h A_h S_h,\qquad
 [\,T_h B_h\,]_h,\qquad
 [\,D_h S_h\,]_{h}^{\rm vert},                                       \tag{4}
\]
respectively, where the second array is horizontal and the third vertical.

To verify the freedom in (4), replace each common tip by a new vertex joined to its copy in each piece, using edges directed from the common tip to the local copies.
Contracting the stars of these new edges recovers the original complex.
In the other description, choose a tree in each piece, then a tree in the bipartite graph of levels and common tips.
As in [the free product decomposition of C765](Yin_C_A0765_v1.md#free-factors-and-the-matrix-labeling), the based presentation has the local generators and the connecting letters off this last tree, with no relators on these letters.
The same tree change works in the central presentation because changing the path to a face conjugates its based word and the specified value is central.
A change of the paths to vertices replaces each edge label by \(k_{\rm start}g_e k_{\rm end}^{-1}\).
This amounts to unitary row and column changes for \(B,D,X\), with the apex factors cancelling in \(BD\).
With the tree letters set to one the path from a row tip \(V_u\) through a piece to \(W_v\) has the two outside letters in (4), in exactly that order.
The twisted trace is zero on every word projecting to a nonidentity element of the ordinary free product, so the local twisted algebras and remaining letters have the free product trace.

For the version with *all* letters free, let \(P_y\) be the product along the bipartite tree from a root to its vertex \(y\), using the \(Y\)'s with the traversal signs.
Replace each letter by \(P_{\rm tip}Y_{h,{\rm tip}}P_h^{-1}\) and each local coefficient \(a_h\) by \(P_h a_h P_h^{-1}\).
This makes the tree letters trivial and changes (4) only by exterior unitaries, including block changes on the apex indices.
The remaining letters and conjugated coefficient algebras still have the required joint trace.
Indeed on the underlying ordinary free product, deleting the tree letters is a left inverse on the words in the changed generators, so every nonidentity reduced word there still has nonidentity image.
Scalar twisting factors do not affect this test, and the conjugations preserve each local trace.
The joint trace determines the ranks by applying the spectral theorem to the squared absolute values of these bounded matrices.
This proves (4).

### The rank test for both sets of letters

Write \(\mathcal V=\bigoplus_u\mathbb C^R\), \(\mathcal W=\bigoplus_v\mathbb C^R\).
We call a subspace of either space a direct sum over tips when it is a direct sum of subspaces in these displayed blocks.
Use \(\pi_P\) for the numerical orthogonal projection onto a subspace \(P\), also for its amplification on the regular Hilbert space.
Write \(|P|=\dim_{\mathbb C}P\).

We claim
\[
 \operatorname{rk}_w X
   =\min_{P,Q}\left(2N-|P|-|Q|
                   +\sum_h\operatorname{rk}_w(\pi_P A_h\pi_Q)\right),       \tag{5}
\]
over direct sums \(P\subseteq\mathcal V,\ Q\subseteq\mathcal W\) over tips.
Here each local rank uses the corresponding twisted trace.
Apply [C976, formula (1)](Yin_C_A0976_v1.md#a-pencil-with-coefficients-on-the-left) to (4), first using the \(S_h\) letters on the right, with all \(T_h\) and local entries in the coefficient algebra.
The inverses of the chosen free Haar unitaries are again free Haar unitaries.
For a numerical trial subspace \(Q'\subseteq\mathcal W\), the coefficient images being added are the images of \(T_h A_h\) on the separate coordinate projections of \(Q'\) to the \(v\) blocks.
Replacing \(Q'\) by the direct sum \(Q\) of those projections leaves this sum of images unchanged and can only increase the trial dimension.
Thus the first minimum is over \(Q\), with value
\[
 N-|Q|+\operatorname{rk}\big[\,T_h A_h\pi_Q\,\big]_h
\]
inside the minimum.
For each fixed numerical \(Q\), apply C976 to the adjoint of the displayed horizontal array.
The coefficients are now local entries and numerical matrices, free from the \(T_h^*\) letters.
The same coordinate argument gives a direct sum \(P\) over the \(u\) blocks.
The coefficient images now lie in separate output blocks indexed by \(h\), and their sum has rank \(\sum_h\operatorname{rk}_w(\pi_Q A_h^*\pi_P)\).
This proves (5) since adjoints preserve rank.
Only complex subspaces are varied in either minimum.
The second calculation is valid for each such \(Q\) in the same tracial free product and does not require independence from a randomly chosen subspace.

Likewise one application to the adjoint of the second array in (4), and one to the third array, give
\[
 \begin{split}
 \operatorname{rk}_w B
    &=\min_P\left(N-|P|+\sum_h\operatorname{rk}_w(\pi_P B_h)\right),\\
 \operatorname{rk}_w D
    &=\min_Q\left(N-|Q|+\sum_h\operatorname{rk}_w(D_h\pi_Q)\right).           \tag{6}
 \end{split}
\]

### The loss at the tips

Write \(P^\perp=\bigoplus_u W_u\), \(x=N-|P|\), and set
\[
 b_{hu}=\dim(E_h\cap W_u),\qquad
 c_{hu}=\dim(U_h(F)\cap W_u).
\]
Since the \(E_h\) are disjoint coordinate blocks and by (1),
\[
             \sum_{h,u} b_{hu}\le x,\qquad
             \sum_{h,u} c_{hu}\le\rho x.                              \tag{7}
\]
All columns of \(F\) on one level are independent, since those on \(K\) are distinct coordinates in \(E_h\) and (1) gives independence of all the others modulo \(E_h\).
At a single tip \(u\), the corresponding row of blocks in \(B_h\) is this scalar matrix times a diagonal unitary of translations.
After projecting its output to \(W_u^\perp\) the rank is at least \(d-c_{hu}\).
Consequently the loss from \(d\) for the whole \(\pi_P B_h\) is at most \(\min_u c_{hu}\).
Summing and averaging over the \(q\) tips bounds the total loss by \(\rho x/q\).
Here
\[
       32\le M/R=(q/s)^{200}\le1600^{200}\le q/32,\qquad
       M/R\le\rho\le M/R+1<q .
\]
Thus (6) gives rank \(M\) for \(B\).
Use the same argument with \(\overline{G_z}\) for \(D^*\), since the coefficient blocks of \(D\) used the transpose.
Complex conjugation preserves (1) by conjugating the test subspace as well.
Hence \(D_1\) has dense range and \(B\) is injective, giving rank \(M\) for the product.

For (5) we need to control the projections of a larger local matrix.
Let \(B_h'\) retain just the columns at \(Z_h\setminus K\), and \(D_h'\) the corresponding rows.
Let \(I_h^V\) and \(I_h^W\) include the \(E_h\) coordinates at all the indicated tips.
Set
\[
 L_h=[\,I_h^V\ \ B_h'\,],\qquad
 R_h=\begin{bmatrix}(I_h^W)^*\\ D_h'\end{bmatrix},\qquad
 j_h=qe_h+d_h-e_h .
\]
The two inner sizes are \(j_h\).
For a kernel vector of \(\pi_P L_h\), project further at tip \(u\) onto \((E_h+W_u)^\perp\).
This eliminates the first \(qe_h\) inputs.
The remaining input of size \(d_h-e_h\) lies in a kernel of dimension \(c_{hu}-b_{hu}\), because its scalar coefficient columns are independent modulo \(E_h\) and span \(U_h(F)/E_h\) there.
Indeed the image of \(W_u\) in the quotient meets this span in dimension \(c_{hu}-b_{hu}\), and the leg translations on the input form a unitary diagonal.
The dimension of the projection of the kernel to these remaining inputs is therefore at most \(\min_u(c_{hu}-b_{hu})\).
The kernel with remaining inputs zero has dimension \(\sum_u b_{hu}\).
Using polar decomposition for the coordinate projection restricted to the kernel and then (7) gives
\[
 \begin{split}
 \sum_h (j_h-\operatorname{rk}_w(\pi_P L_h))
 &\le \sum_{h,u} b_{hu}+\sum_h\min_u(c_{hu}-b_{hu})\\
 &\le (1-1/q)\sum_{h,u} b_{hu}+q^{-1}\sum_{h,u} c_{hu}
 \le \left(1+\frac{\rho-1}{q}\right)x .                             \tag{8}
 \end{split}
\]
The same bound for \(R_h\pi_Q\) holds with \(y=N-|Q|\) in place of \(x\), by applying the argument to the adjoint.

### The fixed columns and the scalar shift

For \(\alpha\) as in (2), we have
\[
                         A_h=L_h C_h R_h
\]
with a boundedly invertible middle matrix \(C_h\) of size \(j_h\).
On the \(d_h-e_h\) extra inputs it is the identity.
On the \(qe_h\) mark coordinates it is \(-\alpha J_h^{-1}\) plus the products of the columns and rows indexed by \(K\cap Z_h\).
These products act separately for each \(b\in K\cap Z_h\) since the prescribed coefficient blocks are \(I_b\).
At such a point let \(L_b\) denote the column of left leg translations and \(R_b\) the row of right leg translations on its \(a\) coordinates, and write \(J_b\) for that part of \(J\).
Then
\[
 R_b J_b L_b
  =-\sum_{u\in k}g_{r_{b,u+b_0}}g_{x_{i(b,b_0),u}}^{-1}
                  g_{l_{b,u}}^{-1} I_a
  =-qw I_a
\]
in the representation, by the inverse of the marked relation.
Thus \(L_bR_bJ_b-\alpha I\) is invertible, since \(T=L_bR_bJ_b\) satisfies \(T^2=-qwT\) and \(\alpha\ne0,-qw\).
The other mark blocks are invertible using just \(\alpha\ne0\).
This proves the assertion about \(C_h\).

The rank of a composition through \(j_h\) coordinates is at least the sum of the two ranks minus \(j_h\), by bounding the kernel on the intermediate image by the whole kernel of the second map.
Thus (8) and its adjoint version yield
\[
 \sum_h\operatorname{rk}_w(\pi_P A_h\pi_Q)
 \ge \sum_h j_h-\left(1+\frac{\rho-1}{q}\right)(x+y)
 = \left(1+\frac{\rho-1}{q}\right)(N-x-y).
\]
For \(x+y\le N\) this is at least \(N-x-y\), and for \(x+y>N\) the latter bound follows from nonnegativity.
Every trial in (5) therefore gives at least \(N\).
This proves the first equality in (2).
For \(\alpha\ne0\), \(D_1\) and \(\alpha^{-1}B\) identify the two kernels of the shifted products by mutually inverse maps, proving the second equality.
For \(w\ne1\) we have \(1-w\ne-qw\) since \(q>2\).
At \(w=1\) the shift is zero, so the product rank gives (3).

### Genericity with prescribed columns

We prove (1) for one array at a time.
Write its free columns at level \(h\) as an \(R\times(d_h-e_h)\) numerical matrix \(Z'_h\).
Full rank modulo \(E_h\) holds outside the zero set of a nonzero minor since \(d_h\le2d\) and \(d/R\le1600^{200}/q^{50}<1/16\).
Assume these ranks for now.

Fix \(0<x<R\) and a test space \(W\) of dimension \(x\), and write
\[
 z=R-x,\quad b_h=\dim(E_h\cap W),\quad c_h=\dim(U_h\cap W),\quad
 t_h=d_h-c_h,\qquad U_h=U_h(L).
\]
For fixed intersection dimensions, the image of \(Z'_h\) in the quotient by \(W+E_h\) has rank
\[
              d_h-e_h-c_h+b_h .
\]
The quotient has dimension \(z-e_h+b_h\).
The resulting rank constraint costs
\[
                         (c_h-b_h)(z-t_h)                              \tag{9}
\]
scalar parameters.
Indeed for a matrix of size \(i\times j\) and rank \(k\), on a chart with a chosen invertible \(k\times k\) minor the other entries are determined rationally by the \(k\) rows and \(k\) columns through the minor.
This saves \((i-k)(j-k)\) parameters, including the zero rank case.
The coordinates along \(W+E_h\) remain free.

If \(\sum_h c_h>\rho x\), the sum of (9) is greater than \(xz\).
For \(z\ge4d\) we have \(z-t_h\ge z/2\) and \(\sum_h(c_h-b_h)>(\rho-1)x\) since \(\sum_h b_h\le x\).
For \(z<4d\) we have \(\sum_h t_h<\rho z\) and \(c_h-b_h\ge d_h-e_h-t_h\), so the sum of (9) is at least
\[
 \sum_h(d_h-e_h-t_h)(z-t_h)
 \ \ge\ (\rho-1)Rz-(2d+z)\sum_h t_h
 \ >\ ((\rho-1)R-6d\rho)z>Rz .
\]
The last inequality uses \(d/R<1/16\) and \(\rho\ge32\).

To account for the variation of \(W\), write its basis matrix with an identity minor using \(xz\) free parameters.
On finitely many choices of minors one can select a basis of \(W+E_h\) from the given columns and coordinate vectors and complete it by coordinate vectors.
Thus the quotient coordinates and their inverse changes in the count (9) are rational in the chosen parameters.
The choices of all integer dimensions and charts are finite.
For each violating case the array entries are rational functions of strictly fewer parameters than the number of free entries.
They satisfy a nonzero polynomial relation.
Indeed the monomials of degree at most \(k\) in the entries, after multiplication by the \(k\)-th power of a common denominator, are polynomials of degree \(O(k)\) in those fewer variables, so for large \(k\) there is a linear dependence by counting monomials.
Multiplying the finitely many such relations and the selected full rank minors gives a nonzero polynomial whose nonvanishing implies (1).
The spaces of dimension zero and \(R\) always satisfy the inequality.

Use the product of the polynomials for the two arrays.
With identical lifted blocks the second array is obtained by an invertible permutation of the free scalar entries of the first, so the product remains nonzero.
Restricting each free entry to a fixed residue class modulo \(p\) also preserves nonvanishing as a polynomial after affine substitution.
In a product of growing integer intervals the zero set of a fixed nonzero polynomial has density tending to zero.
This follows by induction on the variable count using the degree bound for roots in the last variable off the zero set of a nonzero coefficient.
This proves the integral assertion.

### Scope of the test

The freedom to change representatives even at zero residues outside the prescribed grid columns matters here.
In fact the direct lift of the interpolation coefficients by least nonnegative residues always fails the first condition in (1).
Fix all affine coordinates in \(C\) except the \((1,2)\) entry of \(Z_{50}\), which varies over \(k\).
The resulting \(q\) points have the same determinant, since changing this entry only changes an off-diagonal entry at degree \(50\), and the other off-diagonal entry has zero constant term.
Their interpolation columns are supported on just the \(s\) grid points with the same fixed coordinates.
The \(aq\) scalar columns therefore lie in a space of dimension \(as<aq\).
For every \(K\) the first part of (1) would require these columns to be independent.
This failure of the sufficient condition leaves the actual ranks for those representatives undecided.
We also make no assertion that the particular random lifts in C1358 satisfy (1).
For a single determinant level the free letters used in (4) are absent after the tree change, so the full grid argument gives no corresponding rank conclusion for the individual groups of C765.

## Current assessment

[Selected decision](#decision-reviewed-generic-marks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-23T06:08 |
| status | open |
| reason | The rank test for the two families of free letters, the fixed mark calculation and the genericity argument await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both coefficient conditions, all shifts and characters in (2) and (3), the integral lifts and cyclic quotients. |
| argument | [Argument](#argument) | Tree changes, two free rank calculations, losses at the tips, the fixed marks, parameter count and limitation on the least nonnegative representatives. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Parameters, affine coordinates, grid, matrix labels of points and lines. |
| dependency | [C756](Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Central presentation, infinite central generator, torsion-free quotient and cyclic quotients with their exact torsion. |
| dependency | [C765](Yin_C_A0765_v1.md#decision-reviewed-determinant-levels) | Determinant level sizes, full subcomplexes and the free product from their common tips. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | The minimum formula for a pencil in free Haar unitaries with coefficients in a tracial von Neumann algebra, applied in (5) and (6). |
| dependency | [C1358](Yin_C_A1358_v1.md#decision-reviewed-central-lifts) | Full grid modular product with restriction of scalars and the signed permutation, used for integrality of (3). |

### Decision reviewed-generic-marks

| Field | Value |
| --- | --- |
| date | 2026-12-23T06:39 |
| status | proved |
| reason | I accept the two rank tests and the dimension estimate with the prescribed columns fixed. The generic conclusion allows changes of the other lifts. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both coefficient conditions, all shifts and characters in (2) and (3), the integral lifts and cyclic quotients. |
| argument | [Argument](#argument) | Tree changes, two free rank calculations, losses at the tips, the fixed marks, parameter count and limitation on the least nonnegative representatives. |
| dependency | [C755](Yin_C_A0755_v1.md#decision-reviewed-hyperbolic-examples) | Parameters, affine coordinates, grid, matrix labels of points and lines. |
| dependency | [C756](Yin_C_A0756_v1.md#decision-reviewed-cyclic-separation) | Central presentation, infinite central generator, torsion-free quotient and cyclic quotients with their exact torsion. |
| dependency | [C765](Yin_C_A0765_v1.md#decision-reviewed-determinant-levels) | Determinant level sizes, full subcomplexes and the free product from their common tips. |
| dependency | [C976](Yin_C_A0976_v1.md#decision-reviewed-free-factor-rank) | The minimum formula for a pencil in free Haar unitaries with coefficients in a tracial von Neumann algebra, applied in (5) and (6). |
| dependency | [C1358](Yin_C_A1358_v1.md#decision-reviewed-central-lifts) | Full grid modular product with restriction of scalars and the signed permutation, used for integrality of (3). |
| review | [R1316](../audits/reviews/Yin_R_A1316_v1.md#finding) | Independence of the letters, coefficient conditions, rank calculations and choice of lifts. |
