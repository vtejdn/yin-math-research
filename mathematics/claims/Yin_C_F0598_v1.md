---
author: Yin
---

# Generic rank with sparse variable positions

For the [exact denominator question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) we adapt the two differential counts of [the complete graph criterion](Yin_C_F0595_v1.md#statement) to missing variables and arbitrary scalar offsets.
We use a partition with many neighbors in each class to replace complete incidence and the [rank bound for the gradient](Yin_C_F0596_v1.md#gradient) to handle the constant part.

<a id="statement"></a>
## A criterion uniform in the offsets and directions

Fix \(q,g\ge1\) and a real number \(\lambda>2\).
On \(n\) sites let \(E_j\) be the unordered edges of color \(j\), with all edge and color indicators independent and each probability at least \(\lambda\log n/n\) for large \(n\).
There are a constant \(\kappa>0\) and sets of graphs with summable failure probabilities on which the following holds simultaneously for all the indicated data.
One may first delete arbitrary edges, with at most \(\kappa\log n\) deletions incident to each vertex in each color.
Use \(E_j\) also for the remaining graphs in the algebraic conclusions.

Let \(D,B_1,\ldots,B_g\) be [strictly expanding](Yin_C_F0424_v1.md#statement) complex matrices of order \(q\), with every \(B_j\ne0\).
This means the total image is \(\mathbb C^q\) and \(\dim(DU+\sum_j B_j U)>\dim U\) for every nonzero proper subspace \(U\).
Take arbitrary complex offsets \(y_{il,j}\) for **all** ordered pairs including the diagonal, and arbitrary nonzero complex multipliers \(\alpha_{il,j}\) for both orientations of each edge in \(E_j\).
Use one indeterminate per unordered edge and color, and put
\[
 N_{il}=\mathbf1_{\{i=l\}}D+\sum_j y_{il,j}B_j,\qquad
 M(t)_{il}=N_{il}+\sum_{j:\{i,l\}\in E_j}\alpha_{il,j} t_{\{i,l\},j}B_j .
 \tag{1}
\]
There are no loops.
Write \(D_i=N_{ii}\) and \(\rho_{il,j}=\alpha_{li,j}/\alpha_{il,j}\) on the indicated edges.

We prove that \(\det M(t)\equiv0\) if and only if \(qn\) is odd and the following linear system has a nonzero complex solution \(S=\operatorname{diag}(S_i)\) in site matrices of order \(q\),
\[
 SN+N^{\mathsf T}S^{\mathsf T}=0,\qquad
 S_i B_j+\rho_{il,j}(S_l B_j)^{\mathsf T}=0
                       \quad(\{i,l\}\in E_j).
 \tag{2}
\]
Every nonzero solution is invertible, the solution space has dimension at most one, and in the identically singular case the nullity over \(\mathbb C(t)\) is exactly one.
In that case a generic kernel vector with one free coordinate is annihilated by no nonzero constant complex row.
The assertions use only the [two deterministic graph properties](#graph) with the fixed constants there.
The [denominator consequences](#domain) apply to independent atomless line components mixed with unrestricted other entries.
The threshold \(2\) is sharp among fixed constants in this uniform summability assertion, already for \(q=g=1\).

<a id="argument"></a>
<a id="graph"></a>
## Two graph properties

Set
\[
 h=gq(q+1)/2,\qquad L=20(h+gq+q+1).
\]
Use constants \(0<\beta<\tau/100\) and \(k=\lceil\delta n\rceil\) with \(\delta>0\) so small that for large \(n\)
\[
                  q(2q^2+q+g+4)k+q^2<\beta n .
 \tag{3}
\]
We will [verify the following properties](#sampling) with summable failure probabilities, simultaneously after any of the permitted deletions.

* In each color, any \(n\)-square matrix of rank at most \(q\) vanishing in both orientations of all its edges has fewer than \(k^2\) nonzero ordered off-diagonal entries.
  In particular every two disjoint sets of size at least \(k\) have a joining edge of each color, by testing a rectangle of ones.
* There is a partition into \(2q\) sets \(R_b,P_b\) for \(1\le b\le q\), each of size at least \(\tau n\).
  For every color, every part and every nonempty site set \(U\) of size at most \(\beta n\), at least \(L|U|\) distinct vertices of that part outside \(U\) have a neighbor in \(U\).

The first property over \(\mathbb C\) extends to matrices over a rational function field over \(\mathbb C\), by specializing while preserving every nonzero entry and avoiding every denominator.
Strict expansion also extends, by specializing a purported violating basis while keeping a nonzero basis minor and using the identically vanishing image minors.
By [noise nondegeneracy and duality](Yin_C_F0424_v1.md#pairs) the \(B_j\) have zero common kernel and their images span the whole space.
Adding a linear combination of the \(B_j\) to \(D\) preserves the image spans defining strict expansion.

Here is a consequence of the graph properties for any one color.
Use any union of parts, or two disjoint nonempty unions of parts and just their bipartite edges.
In the first case take the union nonempty and all its internal edges.
After deleting \(p\le\beta n\) vertices there are at most \(1+2p/(L-1)\) connected components.
Indeed, in the first case at least one component must have size at least \(k\), since otherwise accumulating components up to size between \(k\) and \(2k\) would give a forbidden empty cut.
The remaining components together have size less than \(k\) by the same cut test.
In the bipartite case fix either side as the first.
If no component has at least \(k\) vertices on that side, accumulate components to have between \(k\) and \(2k\) there.
All but fewer than \(k\) vertices on the other side must then be included, leaving a forbidden empty cut from those included vertices to the first side outside the accumulation.
Thus one component has at least \(k\) on the first side and hence all but fewer than \(k\) on the other side, and in turn all but fewer than \(k\) on the first side.
For the union of the remaining components in the first case the neighbor bound gives size at most \(p/L\).
In the bipartite case let \(s\) be the larger side size of that remainder.
Applying the neighbor bound into the opposite side gives \(Ls\le s+p\).
These bounds prove the component estimate.
In particular deleting at most \(6h\) vertices leaves each such graph connected, and a remaining induced graph on a union of parts is nonbipartite since any independent set has size less than \(2k\).

<a id="first"></a>
## First differential count

Suppose \(M\) has nullity \(r\ge1\) over \(\mathbb C(t)\).
Adjoin \(r\) independent indeterminates \(u\) as free coordinates of a kernel vector \(x=(x_i)\) obtained by linear elimination, and work over \(F=\mathbb C(t,u)\).
Use formal partial derivatives in \(t,u\).
As in the [complete graph differential count](Yin_C_F0595_v1.md#first), set
\[
 A_x v=(M(v)-N)x,\quad \mathcal Z=\ker A_x^{\mathsf T},\quad
 c=\dim\mathcal Z,\quad a=qn-\operatorname{rank}dx .
\]
Since \(M\,dx=-A_x\,dt\) and \(dt\) is onto, \(\operatorname{im}A_x=M\operatorname{im}dx\) and \(\ker M^{\mathsf T}\subseteq\mathcal Z\).
The variations in \(u\) span \(\ker M\) in \(\operatorname{im}dx\), so in fact
\[
                              a=c-r .                                 \tag{4}
\]
The defining equations of \(\mathcal Z\) are
\[
 z_i^{\mathsf T} B_j x_l+\rho_{il,j}z_l^{\mathsf T}B_j x_i=0
                                      \quad(\{i,l\}\in E_j).          \tag{5}
\]

Take the span of the \(x_i\) and try to select \(k\) disjoint bases from the list successively.
On success keep the entire current list, including these \(k\) bases.
If the unused vectors cease to span before success, discard the selected bases and repeat on the smaller span, stopping if it becomes zero.
At most \(q^2k\) indices are discarded, since there are at most \(q\) drops and each removes at most \(qk\) indices.
Denote the surviving indices by \(I\) and their span by \(U\).
If \(U=0\), the nonempty support \(J\) of \(x\) has size at most \(q^2k\).
Some \(B_j\) is nonzero on at least \(|J|/g\) of those vectors.
Their neighbors of this color outside \(J\) number at least \(L|J|/g-|J|>q|J|\).
For each such neighbor, one crossing edge gives a column of \(A_x\) supported there and nonzero, while \(dx\) has rank at most \(q|J|\).
This contradicts (4).

Thus \(s=\dim U\ge1\) and a set \(K\subseteq I\) of \(sk\) indices carries \(k\) disjoint bases of \(U\).
Write \(V=\sum_j B_jU\), \(b=\dim V\), and \(d=\dim\pi DU\) for the quotient map \(\pi:F^q\rightarrow F^q/V\).
For a fixed color, fewer than \(k\) vertices of \(I\setminus K\) have neighbors in \(K\) whose vectors fail to span \(U\).
Otherwise take \(k\) such sites and at each choose a row functional annihilating the neighboring vectors but nonzero on \(U\).
The matrix of these rows evaluated on the \(x_l\) for \(l\in K\), extended by zero to all remaining positions, has rank at most \(q\).
It vanishes in both orientations of every edge of this color and has at least \(k^2\) nonzero entries, since every selected row is nonzero on some member of every basis.

Restrict \(A_x\) to variables internal to \(I\), obtaining an image in \(V^I\) extended by zero elsewhere.
By (5) an annihilator on \(V^I\) is determined by its rows on \(K\) and the fewer than \(gk\) exceptional sites, because at every other site the test columns from \(K\) span \(V\).
The restricted image therefore has dimension at least \(b(|I|-sk-gk)\).
On the other hand
\[
 \operatorname{im}dx\subseteq U^n+Y,\qquad
                    \dim Y\le qs+q(n-|I|).
\]
Indeed differentiate the expansions on \(I\) in one common basis of \(s\) site vectors.
The coefficient derivatives give terms in \(U^n\), and the derivatives of the basis itself contribute at most \(qs\) dimensions.
The projection of \(M(U^n)\) to \((F^q/V)^n\) has dimension \(nd\), since only the separate diagonal copies of \(D\) survive.
Consequently \(M(U^n)\cap V^n\) has dimension at most \(n(s-d)\), and adding \(M Y\) increases this intersection dimension by at most \(\dim Y\).
Using \(\operatorname{im}A_x=M\operatorname{im}dx\) gives
\[
 b(|I|-sk-gk)\le n(s-d)+qs+q(n-|I|).
\]
If \(s<q\), strict expansion gives \(b+d\ge s+1\), so this inequality would imply \(n\le q(2q^2+q+g)k+q^2\), in contradiction with (3).
It follows that \(s=b=q\), and the restricted image bound gives \(a\le c\le q(q^2+q+g)k<\beta n\).

<a id="bounded"></a>
## Bounding the deficit by a constant

Choose a maximal independent subset of the rows of \(dx\) and let \(J\) consist of all sites with every row chosen.
Then \(p=n-|J|\le a\), and the coordinates of \(x_J\) are algebraically independent over \(\mathbb C\).
More generally, independence of differential rows modulo the rows of \(dx_E\) gives algebraic independence over \(\mathbb C(x_E)\).
Indeed a nonzero polynomial relation of least degree would differentiate modulo these rows to force every partial derivative to vanish at the same point, contradicting minimality in characteristic zero.

On \(J\) consider the system (5) with only internal edges.
To bound its nullity above we can specialize \(x_i=e_b\) on \(J\cap(R_b\cup P_b)\), since any nonzero minor at that specialization remains nonzero at the independent coordinates.
The map from \(z_i\) to the scalars \(z_i^{\mathsf T}B_j e_b\) for all \(j,b\) is injective.
At this specialization each color and unordered pair of classes \(b,b'\), allowing \(b=b'\), gives a system on one scalar per vertex of the corresponding bipartite or induced graph.
For distinct classes use \(z_i^{\mathsf T} B_j e_{b'}\) on class \(b\) and \(z_l^{\mathsf T} B_j e_b\) on class \(b'\).
For a repeated class use \(z_i^{\mathsf T}B_j e_b\).
An edge determines either scalar from the other by a nonzero multiplier.
Thus each component contributes at most one dimension, and the internal nullity is at most \(h(1+2p/(L-1))\).

If \(z_J=0\) in (5), then \(z_i=0\) at any remaining site with at least \(q\) neighbors of each color in \(J\).
Indeed the vectors at any \(q\) such neighbors form a basis, so \(B_j^{\mathsf T}z_i=0\) for each \(j\).
In a given color the set of \(s\) remaining sites with fewer than \(q\) neighbors in \(J\) satisfies \(Ls\le p+(q-1)s\) by the neighbor bound.
It follows that
\[
 c\le h+\left(\frac{2h}{L-1}+\frac{qg}{L-q+1}\right)p
       \le h+\frac a2 .
\]
Together with (4) this implies \(a,c\le2h\).

<a id="reference"></a>
## Choosing reference sites

In the [reference site argument](Yin_C_F0595_v1.md#parameters), the number of parameters must stay bounded even if the reference set has positive density.
Take \(R=\bigcup_b R_b\) and \(P=\bigcup_b P_b\).
The system (5) internal to \(R\) has nullity at most \(h\).
In fact use \(J\cap R\) and the classes \(R_b\) in the preceding specialization.
There are at most \(2h\) missing sites, so each graph is connected and every missing site has at least \(L-2h\ge q\) neighbors of each color in \(J\cap R\).
The same neighbor count holds for every site of \(P\).

Start with a basis of the internal solutions on \(R\) over \(\mathbb C(x_R)\).
For each \(i\in P\), the columns \(B_j x_l\) from neighbors \(l\in J\cap R\) of color \(j\), taken over all colors, span \(F^q\).
Select a basis of these columns in (5).
These equations prescribe \(z_i=T_i x_i\) with \(T_i\) depending linearly on the reference solution and with coefficients in \(\mathbb C(x_R)\).
Substituting in all equations gives a linear system in at most \(h\) reference parameters.
Keep a maximal independent set of rows and add to \(R\) their at most \(2h\) outside sites.
Solving just these rows gives a basis \(z^1,\ldots,z^c\) of \(\mathcal Z\), with the reference entries and the corresponding matrices \(T_i^\nu\) for \(z^\nu\) rational in the coordinates of the enlarged set.

For any site set \(E\) define \(a_E=q|E|-\operatorname{rank}dx_E\).
Starting with the enlarged set, adjoin any one or two outside sites whose differential rows are dependent modulo the current rows, until there is no such choice.
Each step increases \(a_E\) by at least one and \(a_E\le a\), so the final \(E\) contains at most \(2h+2a\le6h\) sites beyond \(R\).
Put \(W=[n]\setminus E\) and \(K_0=\mathbb C(x_E)\).
The graph of every color on \(W\) is connected and nonbipartite.
Every site in \(E\) has a neighbor of each color in \(W\) by the neighbor bound into \(P\).

We have \(z_E^\nu\in K_0^{q|E|}\), and on \(W\) we have \(z_i^\nu=T_i^\nu x_i\) with \(T_i^\nu\) over \(K_0\).
For \(v\in F^c\) put \(z(v)=\sum_\nu v_\nu z^\nu\), \(S_i(v)=\sum_\nu v_\nu(T_i^\nu)^{\mathsf T}\) on \(W\), and \(S(v)=\operatorname{diag}_{i\in W}S_i(v)\).
Substitute each basis vector separately in (5).
On \(W\) the coordinates at any one or two sites are algebraically independent over \(K_0\) by construction.
Comparing bilinear coefficients for two sites in \(W\), and linear coefficients for one site in \(W\) and one in \(E\), gives by linear combination
\[
 \begin{aligned}
 S_i(v)B_j+\rho_{il,j}(S_l(v)B_j)^{\mathsf T}&=0
                                &&(i,l\in W),\\
 S_i(v)B_j x_l+\rho_{il,j} B_j^{\mathsf T}z_l(v)&=0
                                &&(i\in W,\ l\in[n])
 \end{aligned}                                                        \tag{6}
\]
on the indicated edges.
In particular \(v\mapsto S(v)\) is injective.
If \(S(v)=0\), the second line gives \(B_j^{\mathsf T} z_l(v)=0\) for every \(l\in E\) and every \(j\) by taking a neighbor in \(W\).
Thus \(z(v)=0\) on \(E\) as well as on \(W\).

<a id="gradient"></a>
## Gradients for the full constant matrix

Write \(C=N_{WW}\), with subscripts on \(N\) denoting restrictions of the block rows and columns.
Define linear maps in \(v\) by
\[
 \begin{aligned}
 H(v)&=S(v)C+C^{\mathsf T}S(v)^{\mathsf T},\\
 Gv&=H(v)x_W+S(v)N_{WE}x_E+N_{EW}^{\mathsf T}z_E(v).
 \end{aligned}                                                        \tag{7}
\]
For each basis vector \(z^\nu\), (5) and \(Mx=0\) give \((z^\nu)^{\mathsf T}Nx=0\).
Differentiating along \(\ker dx_E\) kills the derivatives of the rational coefficients over \(K_0\).
Hence the columns of \(G\) annihilate \(dx_W(\ker dx_E)\) under the transpose pairing.
This last space has dimension
\[
       \operatorname{rank}dx-\operatorname{rank}dx_E
                     =q|W|-(a-a_E)
\]
by projection onto the coordinates of \(E\).
Using (4) gives
\[
 \operatorname{rank}G\le a-a_E,\qquad \dim\ker G\ge r+a_E .            \tag{8}
\]
Also \(z(v)\in\ker M^{\mathsf T}\) implies \(Gv=0\).
Indeed the second line of (6) gives
\[
 ((M-N)^{\mathsf T}z(v))_W=-S(v)((M-N)x)_W=S(v)(Nx)_W .
\]
Adding \((N^{\mathsf T}z(v))_W\) yields precisely \(Gv\).

The offsets couple different sites in (7), unlike the [diagonal gradient calculation](Yin_C_F0595_v1.md#second).
For any \(v\in F^c\) such that \(Gv\) has entries in \(K_0\), differentiate the second identity of (7) along \(\ker dx_E\cap\ker dv\).
Its right side in (7) has derivative \(H(v)dx_W\) on these variations and the left side has derivative zero.
The extra restriction \(\ker dv\) loses at most \(c\) dimensions of the preceding image, so
\[
                \operatorname{rank}H(v)\le a-a_E+c\le4h .            \tag{9}
\]
This applies even when \(v\) itself depends on all the variables.

<a id="uniqueness"></a>
## Uniqueness under the rank bound

Take any nonzero block diagonal \(S=\operatorname{diag}_{i\in W}S_i\) over \(F\) satisfying the first line of (6) and
\[
                \operatorname{rank}(SC+C^{\mathsf T}S^{\mathsf T})\le4h .
 \tag{10}
\]
The argument also applies with \(W=[n]\) and \(C=N\).
In a connected nonbipartite graph there is an even walk between every two vertices and an odd closed walk at each vertex, by detouring through an odd cycle if necessary.
For each color \(j\) use the even walks from one fixed vertex to see that \(S_i B_j=\lambda_{ij} K_j\), where \(K_j\) is the product at the fixed vertex and the nonzero scalars \(\lambda_{ij}\) are independent of the solution.
An odd closed walk gives \(K_j^{\mathsf T}=\epsilon_j K_j\) for a fixed scalar which is a sign whenever \(K_j\ne0\).
If the scalar is not a sign, all solutions have \(K_j=0\) and either sign may be used.
Every \(S_i\) is nonzero, since vanishing at one site would force all the noise products to vanish everywhere and the noise images span.

Put \(\mathcal L=\operatorname{span}_F\{K_j\}\).
All off-diagonal blocks of \(H=SC+C^{\mathsf T}S^{\mathsf T}\) lie in \(\mathcal L\) by (1) and the transpose signs.
For any linear functional \(\varphi\) killing \(\mathcal L\), the scalar matrix \((\varphi(H_{il}))_{i,l\in W}\) is diagonal of rank at most \(q\operatorname{rank}H\).
Indeed a functional on order-\(q\) matrices is a sum of at most \(q\) row-column evaluations, each giving a compression by separate left and right maps.
Taking a basis of at most \(q^2\) functionals of the annihilator of \(\mathcal L\) shows that the following holds outside a set of at most \(4hq^3\) sites,
\[
                 S_iD_i+(S_iD_i)^{\mathsf T}\in\mathcal L .            \tag{11}
\]
The left side is symmetric.
Applying the symmetric projection to an expansion in \(S_iB_j\) removes all terms of negative transpose sign.
Subtracting half the remaining coefficients times \(B_j\) from \(D_i\) gives a shifted drift \(D'_i\) with \(S_iD'_i\) alternating.
For each \(A\) among \(D'_i,B_1,\ldots,B_g\) the identity \(S_iA=\pm A^{\mathsf T}S_i^{\mathsf T}\) gives \(A(\ker S_i^{\mathsf T})\subseteq\ker S_i\).
These kernels have equal dimension, so strict expansion and \(S_i\ne0\) give invertibility at every site satisfying (11).

Let \(\widetilde S\) be another solution of the noise equations with the same rank bound, and write \(\widetilde H=\widetilde S C+C^{\mathsf T}\widetilde S^{\mathsf T}\).
Choose a site \(i_0\) where \(S_{i_0}\) is invertible and put \(U=\widetilde S_{i_0} S_{i_0}^{-1}\).
The even walks with the same multipliers give \(\widetilde S_iB_j=U S_i B_j\) for every \(i,j\), so \(\widetilde S_i=U S_i\).
The common transpose signs now yield \(U S_i B_j=S_i B_j U^{\mathsf T}\).
With \(\widehat U=\operatorname{diag}_{i\in W} U\) the matrix
\[
 \widetilde H-\widehat U H
      = C^{\mathsf T}S^{\mathsf T}\widehat U^{\mathsf T}
                  -\widehat U C^{\mathsf T}S^{\mathsf T}
\]
is therefore block diagonal and has rank at most \(8h\).
For large \(n\) some site \(i\) with \(S_i\) invertible has zero diagonal block in this difference.
Transposition gives \(U S_i D_i=S_iD_i U^{\mathsf T}\).
Thus \(S_i^{-1}U S_i A=A U^{\mathsf T}\) for every \(A=D_i,B_1,\ldots,B_g\).
The [scalar endomorphism argument](Yin_C_F0424_v1.md#pairs) applies to this strictly expanding tuple.
Its linear intertwining equations have complex coefficients, so their solution space over \(F\) is the scalar extension of the complex one.
Consequently \(U\) is scalar and \(\widetilde S\) is proportional to \(S\).

In particular (2) has at most one dimension of solutions, and every nonzero solution is invertible at every site since \(H=0\) gives (11) everywhere.
For odd \(qn\) such a solution makes \(SM(t)\) alternating of odd order, proving sufficiency.

<a id="restore"></a>
## Eliminating constant linear relations and restoring all sites

By (8), (9), injectivity of \(v\mapsto S(v)\) and uniqueness under (10),
\[
          1\ge\dim\ker G\ge r+a_E\ge1 .
\]
Thus \(r=1\), \(a_E=0\), and \(\operatorname{rank}G=c-1=a\).
Moreover
\[
                 \operatorname{im}G\cap K_0^{q|W|}=\{0\}.              \tag{12}
\]
Indeed if \(Gv\) belongs to this intersection, (9) makes \(S(v)\) proportional to the image of a fixed nonzero vector in \(\ker G\).
Injectivity then gives \(Gv=0\).
Since the columns of \(G\) span the entire annihilator of \(dx_W(\ker dx_E)\) by the dimension count, a constant linear relation \(b^{\mathsf T}x=0\) with \(b\in\mathbb C^{qn}\) forces \(b_W\in\operatorname{im}G\).
By (12) we have \(b_W=0\), and \(a_E=0\) then gives \(b_E=0\) on differentiating the relation.
Also the coordinates at any two distinct sites are algebraically independent over \(\mathbb C\), since the rows at \(E\) are independent and we arranged independence modulo those rows at any one or two outside sites.

Choose a nonzero \(z=z(v)\in\ker M^{\mathsf T}\).
Its \(S(v)\) on \(W\) is nonzero, satisfies the noise equations and meets (10).
Specializing the rational functions in this family at complex values preserving one nonzero entry produces a nonzero complex solution of the same equations and rank bound, since the rank upper bound is expressed by vanishing minors.
By uniqueness, rescale \(z\) and \(v\) over \(F\) so that \(S(v)\) on \(W\) is this complex family \(S\).
For \(l\in E\), choose for each color a neighbor \(i=i(l,j)\in W\).
The second line of (6) gives
\[
             B_j^{\mathsf T} z_l=-\rho_{il,j}^{-1}S_i B_j x_l .
\]
Applying a complex left inverse of \(w\mapsto(B_j^{\mathsf T} w)_j\) shows \(z_l=S_l^{\mathsf T} x_l\) for a complex matrix \(S_l\).
Now \(z=S^{\mathsf T}x\) on all sites, extending the notation \(S\) accordingly.
The pairwise algebraic independence gives the noise equations everywhere by (5).
Consequently
\[
        (SN+N^{\mathsf T}S^{\mathsf T})x
              =SMx+M^{\mathsf T}z=0 .
\]
Each row gives a constant linear relation, so (12) and its consequence above give the full first equation of (2).
The matrix \(S\) is invertible and \(SM\) is alternating.
Alternating matrices have even rank by successively splitting off nonsingular alternating planes.
Since the nullity is one, \(qn\) is odd, as required.

<a id="sampling"></a>
## Sampling the graphs

Both graph properties are preserved by adding edges, keeping the partition of the smaller graphs.
The assertion including robustness under deletions is likewise increasing, by restricting any deletion to the smaller graphs.
It suffices by coupling with independent uniforms to prove them for the common probability \(p=\lambda\log n/n\).

First we construct the partition and choose \(\tau,\beta\).
Except on events of summable probabilities all vertex degrees in all colors are between \(d\log n\) and \(D_*\log n\) for suitable \(0<d<D_*\).
Indeed a binomial degree \(Y\) satisfies
\[
 \mathbb P(Y<d\log n)\le
          n^{td}\exp(-(1-e^{-t})(n-1)p)
\]
for \(t>0\).
Choose \(t\) large and then \(d\) small so that \((1-e^{-t})\lambda-td>2\).
For the upper bound use \(\mathbb Ee^Y\le\exp((e-1)(n-1)p)\) and \(D_*>(e-1)\lambda+2\).
The union over \(gn\) degrees still gives summable bounds.

Fix such graphs and assign independent uniform labels from \(2q\) parts to the vertices.
At each vertex, in each color and for each part, the event of fewer than \(d_0\log n\) neighbors with that label, \(d_0=d/(4q)\), has probability at most \(n^{-\kappa_0}\) for some \(\kappa_0>0\).
This follows from the same negative exponential bound with \(t=1\) and mean at least \(2d_0\log n\).
Each event uses \(O(\log n)\) labels and each label occurs in \(O(\log n)\) events, so the event is independent of the collection outside itself and its \(O(\log^2 n)\) overlapping events.
We use the Lovász local lemma as stated in [Moser and Tardos, arXiv:0903.0544v3, Theorem 1.1, p. 1](../literature/pdf/MT10--arxiv-v3.pdf#page=1).
We checked and accept this statement with its collection independence hypothesis, without relying on an inspection of its proof.
For these events the dependency neighborhoods are the overlapping events, because the other events together involve disjoint sets of variables from the given event.
The common weight \(w=n^{-\kappa_0/2}\) gives \(w(1-w)^{O(\log^2 n)}\ge n^{-\kappa_0}\), so all these events can be avoided simultaneously.
In any such labeling each part has size at least \(\tau n\), \(\tau=d_0/D_*\), by counting incidences with that part in one color.

After any allowed deletion with \(\kappa\le d_0/2\) the same partition still has at least \(d_0\log n/2\) neighbors of each vertex in each part and color.
Set \(\zeta=d_0/(4(L+1))\).
For sufficiently small fixed \(\gamma>0\), except with summable failure probabilities no set of \(v\le\gamma n\) vertices in any one color spans at least \(\zeta v\log n\) edges.
Indeed at each \(v\ge1\) a union bound over the vertices and \(m=\lceil\zeta v\log n\rceil\) edges costs at most
\[
 \binom nv \binom{\binom v2}{m}p^m
 \le (en/v)^v \left(\frac{e\lambda v}{2\zeta n}\right)^m
 \le (v/n)^{\zeta v\log n/4}
\]
for large \(n\), taking \(\gamma\) small so that the middle base is at most \((v/n)^{1/2}\).
Taking \(\zeta\log(1/\gamma)>12\) gives a summable geometric bound after summing over \(v\) and the fixed colors.
Choose \(\beta<\min(\tau/100,\gamma/(L+1))\).
If a set of \(s\le\beta n\) vertices had fewer than \(Ls\) neighbors outside it in a specified part and color, adjoining these neighbors would give at most \((L+1)s\) vertices spanning at least \(d_0s\log n/4\) edges in that color by the label counts.
This contradicts the preceding bound and proves the partition property.

<a id="sampling-rank"></a>
### The rank test for a sampled color

Choose \(\delta\) as in (3).
We use a second independent graph and adapt the [product rank argument](Yin_C_F0498_v1.md#words) to exact zeros.
In a single color write \(\Gamma,\Gamma'\) for two independent graphs with probability \(p\).
Put \(m=\lfloor p\delta^2 n^2/8\rfloor\), and take \(\kappa>0\) small enough to satisfy the preceding restriction and \(\kappa n\log n\le m/10\) for large \(n\).
If after some permitted deletion \(\Gamma\) violates the first graph property, fix one witnessing complex matrix \(X=X(\Gamma)\).
There are at least \(k^2/2\) unordered pairs carrying a nonzero entry, at most \(m/10\) of them in the original \(\Gamma\).
Conditionally on \(\Gamma\), with probability at least \(1/2\) for large \(n\), at least \(2m\) such pairs occur in \(\Gamma'\), by the binomial variance bound since the mean is at least \(4m\).
Thus at least \(m\) such pairs lie in \(\Gamma'\setminus\Gamma\).

Condition on the union and intersection of the graphs.
The pairs present in just one graph are assigned independently and fairly to the two graphs.
Among assignments satisfying the two requirements, choose one and mark \(m\) of its indicated pairs in \(\Gamma'\setminus\Gamma\), choosing one nonzero orientation of each in its witness.
Remove all assignments placing at most \(m/10\) of the marked pairs in \(\Gamma\), and repeat until no qualifying assignment remains.
Each removal costs at most a fraction
\[
           e^{m/10}\big((1+e^{-1})/2\big)^m\le e^{-c_0m}
\]
of the original assignment space, by the negative exponential moment of the fair binomial count, for some \(c_0>0\).

For each chosen assignment factor its witness as \(X=UV\) with inner dimension \(q\), and form the polynomial in the \(2qn\) entries of two variable factors given by the product of the \(m\) selected oriented entries of their product.
This polynomial is nonzero at its own witness factors and zero at every later chosen pair of factors, since more than \(m/10\) of its selected edges are then in \(\Gamma\) and the later witness can be nonzero on at most \(m/10\) pairs there.
The resulting triangular evaluation matrix has full rank.
Thus the number of removals is at most
\[
          \binom{2qn+2m}{2qn}=\exp(O(n\log\log n))=\exp(o(m)).
\]
The conditional probability of the two requirements is at most \(e^{-c_0m}\exp(o(m))\) uniformly in the union and intersection.
Doubling this bound and taking a union over colors proves the rank test with summable failures.

<a id="domain"></a>
## Consequences for affine denominators

Take the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) and a fixed affine denominator \(Q\) injective at the free standard semicircular tuple \(s\) in the stated tracial model.
Apply the [strict flag construction](Yin_C_F0385_v15.md#blocks), which is available because any shrunk subspace would contradict this injectivity.
Discard inactive colors separately in each block.
Assume the random masks on active positions meet the stated independent lower bounds with \(\lambda>2\).
Given the masks, the diagonal data, the offsets and the nonzero multipliers, suppose the selected real coordinates in (1) are independent and atomless, with lower entries obtained by Hermitian reflection.
Unselected positions are fixed in the conditioning.
This includes independent mixtures of arbitrary atomic laws and translated atomless line laws with sufficient probability of selecting a line component.

Use the common good graph event for the finitely many noisy blocks.
No independence between blocks is needed.
Write \(p_n\) for the probability of this event together with the existence of some noisy block of odd order \(qn\) passing the nonzero solution test (2).
The test is measurable by linear elimination.
On the good event the conditional singularity probability of the entire denominator is exactly the indicator of this test in at least one such block.
Indeed the noiseless factors are nonzero constants, and a nonzero polynomial in independent atomless coordinates vanishes with probability zero by induction using one nonzero coefficient polynomial and the finite root test.
In particular
\[
              0\le \mathbb P\{\det Q(W)=0\}-p_n
                           \le\mathbb P\{\text{bad graphs}\}.
\]
Thus exactness eventually holds almost surely on even sizes under every coupling.
Exactness eventually through all sizes under every coupling is equivalent to \(\sum_n p_n<\infty\), by the first Borel–Cantelli lemma and the second one for independent sizes.
For some coupling the criterion is \(p_n\rightarrow0\), since the actual singularity probabilities differ from \(p_n\) by a sequence tending to zero.
Necessity follows by bounded convergence.
For sufficiency, use one uniform variable on \((0,1)\) to prescribe singularity whenever it is below the actual singularity probability, and sample the one-size law conditionally on the prescribed event, ignoring null choices.

If \(Q(s)^{-1}\) is bounded, use the [complete graph compactness argument](Yin_C_F0595_v1.md#probability) with the transpose signs obtained from odd walks.
Indeed a nonzero solution of (2) in an odd block forces \((S_iD_i)^{\mathsf T}=-S_iD_i\) and \((S_iB_j)^{\mathsf T}=\epsilon_j S_iB_j\) at each site.
Should such forms exist at diagonal vectors arbitrarily close to zero, pass to one block and sign pattern and normalize the matrices at the indicated sites to Hilbert–Schmidt norm one.
A subsequential limit gives the same equations with \(D\) in place of \(D_i\), and is invertible by the kernel argument after (11).
This creates an [odd obstruction](Yin_C_F0385_v17.md#statement) for auxiliary real symmetric inputs at negative signs and purely imaginary skew inputs with zero diagonal at positive signs.
The [bounded-inverse exclusion](Yin_C_F0394_v1.md#parity) contradicts this for the original full denominator.
Thus some \(\eta>0\) suffices for one site with all \(|W_{j,ii}|\le\eta\) to rule out the test on good graphs.
Under (D-trunc) the sum of the probabilities that a site fails this smallness test is \(o(n)\).
Site independence and the arithmetic-geometric mean inequality give \(p_n\le(o(n)/n)^n\).
The bad graph error is summable, so eventual exactness holds in every coupling.
With centered unit-variance raw upper entries and (L-off) as well, the [planar theorem](Yin_C_F0592_v1.md#statement) now applies through all sizes to each fixed affine realization with this denominator.
There is no assertion here about exactness for arbitrary purely discrete laws or about general continuous curves.

<a id="sharp"></a>
## Sharpness of the fixed constant for summability

For any fixed \(0<\lambda\le2\) take \(p=\lambda\log n/n\) for large \(n\), \(q=g=1\), \(Q(x)=x-3\).
Its free inverse is bounded because the standard semicircle has norm two.
Independently at each strict upper position take \(W_{il}=\xi/\sqrt n\) with raw entry \(\xi=\chi U/\sqrt p\), where \(\chi\) is Bernoulli of parameter \(p\) and \(U\) is independently uniform on \([-\sqrt3,\sqrt3]\).
These entries are centered of variance one and satisfy (L-off), since \(|\xi|/\sqrt n\le\sqrt{3/(np)}\rightarrow0\).
Use \(W_{ii}=3\) at \(\lfloor n/\log n\rfloor\) prescribed sites and zero elsewhere, so (D-trunc) holds.
The matrix entries here are normalized, with the raw diagonals at the prescribed sites equal to \(3\sqrt n\).

Any prescribed site isolated in the graph of selected upper positions makes \(Q(W)\) identically singular as a polynomial of the selected coordinates, even at even sizes.
For the number \(Z\) of these isolated sites one has
\[
 \mu=\mathbb EZ=\lfloor n/\log n\rfloor(1-p)^{n-1}
          \sim n^{1-\lambda}/\log n,\qquad
 \mathbb EZ^2\le\mu+\mu^2/(1-p).
\]
The second bound uses \(2n-3\) distinct edges incident to a specified pair.
Cauchy–Schwarz gives \(\mathbb P(Z>0)\ge\mu/(1+\mu/(1-p))\), whose sum over even sizes diverges including at \(\lambda=2\).
Thus no summable exceptional graph probabilities can give the uniform criterion at these constants, and independent sizes give infinitely many singular evaluations almost surely in the bounded free tier.
This distinguishes fixed multiples of \(\log n/n\) and leaves finer varying thresholds untreated.

## Current assessment

[Selected decision](#decision-sparse-reviewed)

## Assessment history

### Decision sparse-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:16 |
| status | open |
| reason | The graph expansion and the differential counts use one partition with bounded losses. Independent review of the determinant criterion, robustness to deletions and the summability threshold is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform graph test](#statement) | Affine offsets and arbitrary nonzero multipliers, allowed edge deletions, parity, uniqueness, generic kernel vectors, exact-domain consequences and sharp constant. |
| argument | [Graph properties](#argument) | Whole proof, starting with the two graph hypotheses and components after vertex deletion. |
| support | [First differential count](#first) | Image dimensions, coefficients and surviving bases. |
| support | [Bounded deficit](#bounded) | Specializing independent sites and counting the missing sites per color. |
| support | [References](#reference) | Restricting to half the parts, rational basis, enlargement and connectivity. |
| support | [Gradients](#gradient) | Offsets and the rank bound for gradients in the reference field. |
| support | [Uniqueness](#uniqueness) | Walks, transpose signs and comparison under small rank. |
| support | [Restoration](#restore) | Constant relations, all missing sites and exact parity. |
| support | [Sampling](#sampling) | Degree events, partition, small sets and deletion allowance. |
| support | [Products](#sampling-rank) | Robust rank test by double sampling and triangular evaluations. |
| support | [Denominators](#domain) | Atomless line mixtures, exactness in the bounded free tier, other tiers and coupling criteria. |
| support | [Sharpness](#sharp) | Isolated exceptional vertices giving nonsummable failures through the endpoint. |
| support | [exact denominator question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite denominator question. |
| dependency | [the complete graph criterion](Yin_C_F0595_v1.md#statement) | Dense homogeneous comparison. |
| dependency | [rank bound for the gradient](Yin_C_F0596_v1.md#gradient) | Rank argument for a fixed gradient, extended to the field of the reference parameters. |
| dependency | [strictly expanding](Yin_C_F0424_v1.md#statement) | Definition and drift convention. |
| dependency | [scalar endomorphism argument](Yin_C_F0424_v1.md#pairs) | Two-sided noise coverage and scalar endomorphisms. |
| dependency | [complete graph differential count](Yin_C_F0595_v1.md#first) | Formal derivatives and the annihilator of the edge map. |
| dependency | [reference site argument](Yin_C_F0595_v1.md#parameters) | Dependence of site matrices and recovery from free pairs. |
| dependency | [diagonal gradient calculation](Yin_C_F0595_v1.md#second) | Gradient method for diagonal data. |
| dependency | [Moser and Tardos, arXiv:0903.0544v3, Theorem 1.1, p. 1](../literature/pdf/MT10--arxiv-v3.pdf#page=1) | Local lemma at statement depth, including independence from the full collection outside the neighborhood. |
| dependency | [product rank argument](Yin_C_F0498_v1.md#words) | Counting selected products by triangular evaluation, adapted to a deletion allowance. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input laws and moment assumptions for the probabilistic assertion. |
| dependency | [strict flag construction](Yin_C_F0385_v15.md#blocks) | Decomposition at tight subspaces. |
| dependency | [complete graph compactness argument](Yin_C_F0595_v1.md#probability) | Use of small diagonal vectors in the limit of compatible signs. |
| dependency | [odd obstruction](Yin_C_F0385_v17.md#statement) | Auxiliary signs on an odd block of the fixed pencil. |
| dependency | [bounded-inverse exclusion](Yin_C_F0394_v1.md#parity) | Exclusion when the full free denominator is boundedly invertible. |
| dependency | [planar theorem](Yin_C_F0592_v1.md#statement) | Event-restricted and full-sequence conclusions when exactness is available. |

### Decision sparse-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T12:27 |
| status | proved |
| reason | The independent check verifies both graph properties under local deletions, the deficit and gradient estimates, restoration of the fixed entries and the sharp summability threshold for the specified line laws. The local lemma is used at statement depth. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Uniform graph test](#statement) | Affine offsets and arbitrary nonzero multipliers, allowed edge deletions, parity, uniqueness, generic kernel vectors, exact-domain consequences and sharp constant. |
| argument | [Graph properties](#argument) | Whole proof, starting with the two graph hypotheses and components after vertex deletion. |
| support | [First differential count](#first) | Image dimensions, coefficients and surviving bases. |
| support | [Bounded deficit](#bounded) | Specializing independent sites and counting the missing sites per color. |
| support | [References](#reference) | Restricting to half the parts, rational basis, enlargement and connectivity. |
| support | [Gradients](#gradient) | Offsets and the rank bound for gradients in the reference field. |
| support | [Uniqueness](#uniqueness) | Walks, transpose signs and comparison under small rank. |
| support | [Restoration](#restore) | Constant relations, all missing sites and exact parity. |
| support | [Sampling](#sampling) | Degree events, partition, small sets and deletion allowance. |
| support | [Products](#sampling-rank) | Robust rank test by double sampling and triangular evaluations. |
| support | [Denominators](#domain) | Atomless line mixtures, exactness in the bounded free tier, other tiers and coupling criteria. |
| support | [Sharpness](#sharp) | Isolated exceptional vertices giving nonsummable failures through the endpoint. |
| support | [exact denominator question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Finite denominator question. |
| dependency | [the complete graph criterion](Yin_C_F0595_v1.md#statement) | Dense homogeneous comparison. |
| dependency | [rank bound for the gradient](Yin_C_F0596_v1.md#gradient) | Rank argument for a fixed gradient, extended to the field of the reference parameters. |
| dependency | [strictly expanding](Yin_C_F0424_v1.md#statement) | Definition and drift convention. |
| dependency | [scalar endomorphism argument](Yin_C_F0424_v1.md#pairs) | Two-sided noise coverage and scalar endomorphisms. |
| dependency | [complete graph differential count](Yin_C_F0595_v1.md#first) | Formal derivatives and the annihilator of the edge map. |
| dependency | [reference site argument](Yin_C_F0595_v1.md#parameters) | Dependence of site matrices and recovery from free pairs. |
| dependency | [diagonal gradient calculation](Yin_C_F0595_v1.md#second) | Gradient method for diagonal data. |
| dependency | [Moser and Tardos, arXiv:0903.0544v3, Theorem 1.1, p. 1](../literature/pdf/MT10--arxiv-v3.pdf#page=1) | Local lemma at statement depth, including independence from the full collection outside the neighborhood. |
| dependency | [product rank argument](Yin_C_F0498_v1.md#words) | Counting selected products by triangular evaluation, adapted to a deletion allowance. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Input laws and moment assumptions for the probabilistic assertion. |
| dependency | [strict flag construction](Yin_C_F0385_v15.md#blocks) | Decomposition at tight subspaces. |
| dependency | [complete graph compactness argument](Yin_C_F0595_v1.md#probability) | Use of small diagonal vectors in the limit of compatible signs. |
| dependency | [odd obstruction](Yin_C_F0385_v17.md#statement) | Auxiliary signs on an odd block of the fixed pencil. |
| dependency | [bounded-inverse exclusion](Yin_C_F0394_v1.md#parity) | Exclusion when the full free denominator is boundedly invertible. |
| dependency | [planar theorem](Yin_C_F0592_v1.md#statement) | Event-restricted and full-sequence conclusions when exactness is available. |
| review | [Independent review](../audits/reviews/Yin_R_F0602_v1.md#finding) | Affine edge variables on sparse graphs, deletion tolerance, rank and the sharp fixed multiple for atomless line mixtures. |
