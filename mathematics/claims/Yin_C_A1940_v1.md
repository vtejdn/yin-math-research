---
author: Yin
---

# Reducing tensor intersections to intertwiners of two matrices of orders two and three

On 26 December 2026 UTC a delegated researcher for Yin investigated the [ordinary tensor comparison of C541](Yin_C_A0541_v1.md#scope-of-the-comparison) in [S13](../strategies/Yin_S_A0013.md#next-discriminating-step-and-decision-conditions) for Yin's [A0003](../tasks/Yin_T_A0003_v3.md#contract).
It concerns finite matrices of arbitrary sizes.
The researcher found the simultaneous cut (3) and the reduction to (1) with large slice ranks.
I checked these steps and used the cut to reduce the entire finite matrix problem to three common coordinates, even very close to a fixed unitary representation of a finite group.
The reduction leaves the bound on the number of indices open.

## Statement

### A reduction preserving the number of indices

For complex Hilbert spaces \(H,A,B\) of finite positive dimensions and subspaces \(P\subset H\otimes A,\ Q\subset H\otimes B\), use the common order \(H,A,B\) to define
\[
 W(P,Q)=(P\otimes B)\cap(A\otimes Q),\qquad
 b(P,Q)=\frac{\dim W(P,Q)}{\dim A\dim B}.
\]
The two slice ranks of a vector are the dimensions of its smallest supporting subspaces on \(A\) and \(B\).
Suppose \(\dim H=k\), \(n\ge2\) and
\[
 b_{ij}=b(P_i,Q_j),\qquad b_{ij}\ge b_{ii}+\eta\quad(i\ne j),\qquad \eta>0,
\]
with separate coefficient spaces \(A_i,B_j\) of dimensions \(a_i,b_j\).
In particular \(b_{ii}+\eta\le k\).
Fix a rational \(\gamma\in[\eta/4,\eta/2]\) and take
\[
 \ell=\lceil 40 k/\eta\rceil,\qquad L=k^2+1+\ell^2,\qquad m=L+1.
\]
There are new subspaces \(\widehat P_i,\widehat Q_j\) with the same indices, common coordinate space \(\widehat H\) of dimension \(8m\), and coefficient spaces \(\widehat A,\widehat B\) each of dimension \(2d\), where \(d\) can be arbitrarily large.
They satisfy
\[
 \boxed{
 b(\widehat P_i,\widehat Q_j)
 = b(\widehat P_i^\perp,\widehat Q_j^\perp)
 =\frac{(b_{ij}-b_{ii}-\gamma)_+}{4k}.}                         \tag{1}
\]
In particular both diagonals vanish and every off-diagonal entry is at least \(\eta/(8k)\).
Every nonzero vector in either of the two intersections in (1) has both slice ranks greater than \(d/\ell\).
Each new subspace has half the dimension of its ambient space, and for **every** \(J\subseteq\widehat H\),
\[
 \frac{\dim(\widehat P_i\cap(J\otimes\widehat A))}{2d},\quad
 \frac{\dim(\widehat Q_j\cap(J\otimes\widehat B))}{2d}
 \ \le\ \frac{\dim J}{2}.                                      \tag{2}
\]
The same inequalities hold for their orthogonal complements.

Thus a bound for the lengths under all these additional restrictions, depending only on the common coordinate dimension, the gap and the lower bound on both relative slice ranks, would give a bound for the original problem.
The construction applies to each finite array, with no passage to a subsequence and no uniform bound on the original coefficient dimensions.

### Three common coordinates

There is a second reduction with just **three** common coordinates and equal coefficient dimensions \(D\) on the two sides.
Put
\[
        h=L+2,\qquad q=2L+1,\qquad D=3hqd,\qquad
                   \rho=\frac{L+1}{\ell hq}.
\]
For \(d\) as in the construction of (1), there are pairs of \(D\)-square matrices \((A_i',B_i')\) for the rows and \((C_j',D_j')\) for the columns.
The first member of each pair squares to the identity and the second cubes to the identity.
Use ordinary transposes in
\[
 \begin{split}
        E_i&=\{(x,A_i'x,B_i'x):x\in\mathbb C^D\},\\
        F_j&=\{(y,(C_j')^{\mathsf T}y,(D_j')^{\mathsf T}y):y\in\mathbb C^D\}.
 \end{split}
\]
Use ordinary complex dimension in the formula
\[
 \begin{aligned}
      \mathcal I_{ij}&=\{Z:A_i'Z=ZC_j',\quad B_i'Z=ZD_j'\},\\
       b(E_i,F_j)&=\frac{\dim\mathcal I_{ij}}{D^2}
                   =\frac{(b_{ij}-b_{ii}-\gamma)_+}{9khq}.           \tag{6}
 \end{aligned}
\]
Every nonzero member of \(\mathcal I_{ij}\) has rank greater than \(\rho D\).
Thus the same lower bound holds for the two slice ranks of every nonzero vector in \(W(E_i,F_j)\).
For a subspace \(J\subseteq\mathbb C^3\), each of the new graph subspaces \(E_i,F_j\) has intersection dimension at most \(D\dim J/3\) with \(J\otimes\mathbb C^D\).

All pairs of matrices before taking transposes can be taken arbitrarily close in operator norm to the same pair of unitaries, the amplification of a fixed pair of three-by-three matrices generating a finite group.
Nevertheless the sum of ranks of the two changes needed to make any one pair completely reducible is at least
\[
                        \frac{\eta D}{18khq}-\frac{1}{\rho^2 D}.       \tag{7}
\]
Complete reducibility means a direct sum of irreducible pairs after a common similarity, with no restriction on the sizes of the summands or the similarity.
The changed pair in (7) need not retain the orders.
In particular the bound holds for changing to a pair simultaneously similar to unitaries.

Consequently the finite matrix length question for all \(k,\eta\) is equivalent to the following question.
Given \(\delta>0\), is there a bound on \(n\), independent of \(D\), for the intertwiners of such pairs of orders dividing two and three with \(\mathcal I_{ii}=0\) and \(\dim\mathcal I_{ij}\ge\delta D^2\) for \(i\ne j\)?
One may even prescribe a positive norm tolerance depending arbitrarily on \(D\) for the approximation to the indicated unitary pair.
The converse uses the graph description itself with \(k=3\).
The constants in the two forward reductions do not depend on the initial coefficient sizes.

## Argument

### Cutting a finite list of subspaces by a single operator

Fix \(1\le p\le d\) and \(\ell p>8d\).
On \(A\otimes B\) with \(A=B=\mathbb C^d\), consider
\[
       D=\sum_{s=1}^{\ell} C_s\otimes R_s,\qquad
       C_s\in M_{p,d}(\mathbb C),\qquad R_s\in M_d(\mathbb C).
\]
Fix any finite list of subspaces of \(A\otimes B\).
Outside a Lebesgue null set of parameters depending on this list, every member \(K\) satisfies
\[
          \dim(K\cap\ker D)=(\dim K-pd)_+.                         \tag{3}
\]
Moreover every nonzero vector in \(\ker D\) has matrix rank greater than \(d/\ell\) under \(A\otimes B=M_d(\mathbb C)\).

To prove this, fix a nonzero matrix \(Z\) of rank \(r\) and factor \(Z=FG\) with \(F\) of full column rank \(r\) and \(G\) of full row rank \(r\).
The equation \(DZ=0\) in the tensor notation reads
\[
       \sum_s C_s Z R_s^{\mathsf T}=UV=0,\qquad
       U=[C_1F,\ldots,C_\ell F],\qquad
       V=(G R_s^{\mathsf T})_{s=1}^\ell
\]
where the blocks of \(V\) are stacked vertically.
For fixed \(Z\), \(U,V\) are independently arbitrary of sizes \(p\times h,h\times d\), with \(h=\ell r\).
When \(\operatorname{rank}V=t\), specifying that rank costs \((h-t)(d-t)\) complex parameters and imposing \(UV=0\) then costs \(pt\).
Indeed an invertible \(t\)-by-\(t\) minor determines the remaining block from its rows and columns, and the \(p\) rows of \(U\) must kill the \(t\)-dimensional range.
For \(t=0\) the condition is simply \(V=0\).
The total codimension for this stratum is
\[
                         (h-t)(d-t)+pt.                          \tag{4}
\]

If \(h\le p+d\), (4) is at least \(ph/4\).
This follows from the second term for \(t\ge h/4\).
For \(t<h/4\), \(h\le 2d\) gives \((h-t)(d-t)>3hd/8\).
Since \(ph/4>2dr\), even allowing all rank \(r\) matrices \(Z\) cannot use up this codimension.
Those matrices have at most \(2dr\) parameters from the factorization above.
This excludes every such \(Z\) in the kernel, in particular every nonzero matrix of rank at most \(d/\ell\).

If \(h>p+d\), subtracting \(pd\) from (4) gives \((h-t-p)(d-t)\ge0\).
For each prescribed \(K\) choose a subspace \(K_0\subseteq K\) of dimension \(\min(\dim K,pd)\).
A nonzero \(Z\) in \(K_0\) up to rescaling now costs at most \(pd-1\) parameters.
Consequently \(D\) is injective on \(K_0\) outside a null set.
Its target has dimension \(pd\), proving (3).

For the parameter count, on any chart of fixed rank \(r\) choose \(r\) independent columns of \(Z\) as \(F\) and recover \(G\) using an invertible minor.
The free entries in lifting \(U,V\) to \(C_s,R_s\) can be chosen by solving on this minor.
Use charts for \(V\) of rank \(t\) and solve the equations on \(U\) by the same elimination.
For \(Z\in K_0\) one may set any one nonzero coordinate in a basis of \(K_0\) equal to one, restricting the resulting formulas to the designated rank stratum.
Each projection to the bad parameter tuples therefore lies in the image of rational formulas with fewer complex parameters than the target dimension.
Such images have measure zero by the covering argument in [C1919](Yin_C_A1919_v1.md#an-intersection-with-large-slice-ranks).
There are only finitely many ranks, charts and prescribed subspaces.
In particular, for finitely many rows with different \(p_i\) and lists, the same \(R_s\) may be used for all rows, with separate \(C_{is}\).
The exceptional set of any one row is still null on adjoining the other rows' parameters.

### From intersections to square matrices

Use \(A=B=\mathbb C^d\), taking \(d\) a common multiple of all \(ka_i,b_j\) and of the denominators of \((b_{ii}+\gamma)/k\).
Identify \(A\) for row \(i\) with \(H\otimes A_i\) tensored with a multiplicity space of dimension \(d/(ka_i)\).
Identify \(B\) for column \(j\) with \(B_j\) tensored with a multiplicity space of dimension \(d/b_j\).
All identifications are unitary.
On \(A\otimes B\) put
\[
              N_{ij}=(I-\pi_{P_i})+(I-\pi_{Q_j}),
\]
with the orthogonal projections placed on their original coordinates and identities on the missing factors.
The sum is positive and its kernel \(K_{ij}\) consists of the original intersection tensored with both multiplicity spaces.
Hence \(\dim K_{ij}/d^2=b_{ij}/k\).
The first summand is a matrix depending only on \(i\) tensored with \(I_B\).
Expanding the second in matrix units of \(H\) gives \(k^2\) terms, each a matrix on \(A\) depending only on \(i\) tensored with one on \(B\) depending only on \(j\).

Set \(p_i=d(b_{ii}+\gamma)/k\), so \(1\le p_i\le d\) and \(\ell p_i\ge10d\).
Apply (3) to all \(K_{ij}\) in row \(i\), using common \(R_s\) and separate \(C_{is}\) as above, and write \(D_i=\sum_s C_{is}\otimes R_s\).
Then
\[
 M_{ij}=N_{ij}+D_i^*D_i
       =\sum_{s=1}^L X_{is}\otimes Y_{js},\qquad
 \frac{\dim\ker M_{ij}}{d^2}=\frac{(b_{ij}-b_{ii}-\gamma)_+}{k}.    \tag{5}
\]
Indeed the last summand adds \(\ell^2\) terms \(C_{is}^* C_{it}\otimes R_s^* R_t\), and positivity gives \(\ker M_{ij}=K_{ij}\cap\ker D_i\).
Every nonzero element of this kernel has matrix rank greater than \(d/\ell\).
The adjoint has the same kernel.

### Two graphs and their orthogonal complements

Use \(H_0=\mathbb C^m\oplus\mathbb C^m\), numbering the coordinates in either summand from \(0\) to \(L\).
Put
\[
 T_i=\begin{pmatrix}0&X_{i1}&\cdots&X_{iL}\\
                  0&I&&\\[-2pt]
                  \vdots&&\ddots&\\
                  0&&&I\end{pmatrix},
 \qquad
 S_j=\begin{pmatrix}0&0&\cdots&0\\
                  Y_{j1}&0&&\\[-2pt]
                  \vdots&&\ddots&\\
                  Y_{jL}&&&0\end{pmatrix}
\]
on \(\mathbb C^m\otimes A\) and \(\mathbb C^m\otimes B\), respectively.
On the common amplification, the kernel of \(T_i+S_j\) consists of the vectors with component \(0\) equal to \(z\in\ker M_{ij}\) and components \(s>0\) equal to \(-(I_A\otimes Y_{js})z\).
The last \(L\) rows force those components and the first row becomes \(-M_{ij}z=0\).
For \(T_i^*+S_j^*\) the same argument gives \(z\in\ker M_{ij}^*\) and components \(-(X_{is}^*\otimes I_B)z\).

Choose two lists of four real numbers \(\lambda_r,\mu_s\), \(0\le r,s<4\), each with distinct entries and \(\lambda_0=\mu_0=0\).
Require \(T_i+S_j+(\lambda_r-\mu_s)I\) to be invertible for every \(i,j\) and \((r,s)\ne(0,0)\).
This excludes finitely many proper affine hyperplanes for real forbidden differences, by the finite spectra of the matrices.
Take the graphs
\[
       E_{ir}=\operatorname{graph}(T_i+\lambda_r I)
                      \subseteq H_0\otimes A,\qquad
       F_{js}=\operatorname{graph}(-S_j+\mu_s I)
                      \subseteq H_0\otimes B.
\]
Their intersection after amplification is the graph over the kernel of the displayed difference.
For the orthogonal complements, write a vector as \((-T_i^*u-\lambda_r u,u)\) in the first complement and \((S_j^*u-\mu_s u,u)\) in the second.
This gives the kernel of the adjoint difference.
Consequently only \((0,0)\) can give nonzero intersections in either calculation, and projecting to coordinate \(0\) of the first or second summand, respectively, identifies them with \(\ker M_{ij}\).
For each row, different \(E_{ir}\) intersect trivially because their operators differ by a nonzero scalar multiple of the identity.
The same is true within each column for the \(F_{js}\).

### Achieving the scalar bounds

Let \(U,U',V,V'\) be based copies of \(\mathbb C^2\).
Use the four orthonormal vectors in \(U\otimes U'\) given by
\[
       2^{-1/2}(u_0\otimes u'_0\ \pm\ u_1\otimes u'_1),\qquad
       2^{-1/2}(u_0\otimes u'_1\ \pm\ u_1\otimes u'_0),
\]
in any fixed order \(\omega_0,\ldots,\omega_3\).
Use their counterparts \(\nu_s\) in \(V\otimes V'\).
Take
\[
 \begin{aligned}
 \widehat H&=H_0\otimes U\otimes V,\qquad
 \widehat A=A\otimes U',\qquad \widehat B=B\otimes V',\\
 \widehat P_i&=\bigoplus_r E_{ir}\otimes\mathbb C\omega_r\otimes V,\qquad
 \widehat Q_j=\bigoplus_s F_{js}\otimes U\otimes\mathbb C\nu_s ,
 \end{aligned}
\]
placing factors in the indicated spaces.
Each graph has dimension \(md\), giving the asserted half dimensions.
Expanding a vector in the two orthonormal bases, the coefficient of \(\omega_r\otimes\nu_s\) must lie in \(W(E_{ir},F_{js})\).
For the complements the corresponding requirement is membership in \(W(E_{ir}^\perp,F_{js}^\perp)\).
Only the coefficient at \((0,0)\) can survive.
This proves (1) by (5) and the denominator \(4d^2\).
For a nonzero vector in either intersection one can extract its nonzero \(z\) above by a coordinate projection on \(H_0\) and product functionals on the other four two-dimensional factors, up to a nonzero scalar.
These extractions cannot increase either slice rank, so both exceed \(d/\ell\).

For (2), maximize
\[
 J\longmapsto
     \dim(\widehat P_i\cap(J\otimes\widehat A))-d\dim J
\]
over \(J\subseteq\widehat H\).
The function is supermodular by the dimension formula, since the intersection for a sum contains the sum of the intersections.
There is a largest maximizer, as the sum of two maximizers is again a maximizer and dimensions are bounded.
The simultaneous exchange of the two basis vectors on \(U,U'\) preserves each line \(\mathbb C\omega_r\).
So does the simultaneous sign change on the second basis vectors.
Every unitary on \(V\) preserves the row space.
Applying these symmetries to the objective shows that the largest maximizing \(J\) is invariant under the exchange and sign change on \(U\) and under every unitary on \(V\).
The two transformations on \(U\) generate its full matrix algebra, by taking the coordinate projections from the sign change and then the matrix units using the exchange.
The same holds on \(V\).
Invariance under both systems of matrix units implies \(J=J_0\otimes U\otimes V\) for a subspace \(J_0\subseteq H_0\).

On this maximizer the intersection dimension is \(2\sum_r\dim(E_{ir}\cap(J_0\otimes A))\).
Pair the four graphs in two pairs.
Within either pair the two subspaces in the sum intersect trivially inside \(J_0\otimes A\), giving an upper bound \(d\dim J_0\) for the sum within the pair.
Thus the dimension is at most \(4d\dim J_0=d\dim J\), proving the row inequality.
Exchanging the roles of the two pairs of two-dimensional spaces proves the column inequality.
For the complement of a half-dimensional row space we have
\[
 \dim(\widehat P_i^\perp\cap(J\otimes\widehat A))
 = 2d\dim J-\dim\widehat P_i
      +\dim(\widehat P_i\cap(J^\perp\otimes\widehat A))
 \le d\dim J,
\]
by taking the orthogonal complement of the sum and applying the row bound to \(J^\perp\).
The column formula is identical.

### Encoding a sum of tensors by two linear maps

We give a separate use of (5).
Identify \(A\otimes B\) with matrices from \(B^*\) to \(A\) in the given bases.
Then \(\ker M_{ij}\) consists of the matrices \(Z\) such that
\[
                    \sum_{s=1}^{L} X_{is} Z Y_{js}^{\mathsf T}=0 .
\]
We encode this equation in two simultaneous intertwining equations.
First on the row side use \(L+1\) copies of \(\mathbb C^d\), followed by an output space \(\mathbb C^d\).
On the column side use the same \(L+1\) copies, followed by \((\mathbb C^d)^L\).
Thus the two total dimensions are \(hd,qd\), respectively.
The first operator on each side acts by the same \(L+2\) distinct nonzero scalars in order on the \(L+2\) blocks.
Call it \(R\) on the row side and \(\widetilde R\) on the column side.
The second operators \(T,\widetilde T\) have just the following blocks.

* From copy one into each of copies \(2,\ldots,L+1\) take the identity on both sides.
* From each copy \(s\le L\) to the output take \(X_{is}\) on the row side and the inclusion into summand \(s\) on the column side.
* From the last copy to the output take zero on the row side and the column of maps \(Y_{js}^{\mathsf T}\), \(1\le s\le L\), on the column side.

An intertwiner \(U\) from the column pair to the row pair is block diagonal since \(RU=U\widetilde R\).
The identity blocks of \(TU=U\widetilde T\) make the first \(L+1\) diagonal entries equal to a single \(Z\).
The first \(L\) output equations give the last diagonal block as the row \([X_{is}Z]_s\), and the last equation is precisely the displayed equation on \(Z\).
This gives a linear bijection with \(\ker M_{ij}\).
Moreover
\[
                         \operatorname{rank} U\ge(L+1)\operatorname{rank}Z.
\]

### Imposing the two orders

For either pair, denoted for the moment by \(R,T\) on a space \(V\), put
\[
     P=-I+\epsilon R,\qquad Q=-I+\epsilon T,\qquad
     F=\begin{pmatrix}I&I&I\\I&0&P\\0&I&Q\end{pmatrix}
                      \quad\text{on }V^3 .
\]
Use the same positive \(\epsilon\) for the finitely many pairs.
For sufficiently small \(\epsilon\), \(P,Q,I-P-Q\) are invertible, hence \(F\) is invertible by elimination on the last two rows.
Use the pair
\[
     S=\operatorname{diag}(I,-I,-I),\qquad
     T_3=F\operatorname{diag}(I,\omega I,\omega^2 I)F^{-1},
                             \qquad \omega=e^{2\pi\mathrm i/3}.
\]
It has the required two orders.
For an intertwiner from the pair with tildes to this pair, the first equation gives a block diagonal matrix \(\operatorname{diag}(U,V_2)\) of sizes one and two in block units.
The second gives
\[
           \operatorname{diag}(U,V_2)\widetilde F
                                  = F\operatorname{diag}(Z_1,Z_2,Z_3)
\]
for three rectangular maps, since the eigenvalues are distinct.
The top block row gives \(Z_1=Z_2=Z_3=U\).
Columns one and two give \(V_2=\operatorname{diag}(U,U)\).
The last column now says \(U\widetilde P=PU,\ U\widetilde Q=QU\), precisely the preceding intertwining conditions because \(\epsilon\ne0\).
Every such \(U\) works, so dimension is unchanged and each individual rank triples.

To obtain the norm assertion, conjugate both matrices by the positive square root of the fixed scalar block matrix
\[
                  G=\begin{pmatrix}1&0&0\\0&2&-1\\0&-1&2\end{pmatrix}.
\]
Here and below use identity amplifications on \(V\).
At \(\epsilon=0\) the columns of \(F\) are pairwise \(G\)-orthogonal with squared norm three in the scalar calculation.
Thus both limiting matrices after conjugation are unitary.
In the orthonormal basis supplied by the transformed columns divided by \(\sqrt3\), the second is \(\operatorname{diag}(1,\omega,\omega^2)\).
The first is \(2\pi_{\mathbb C(1,1,1)^{\mathsf T}}-I\), since the original first basis vector is the average of the three columns of the original \(F\).
Conjugating this involution by the three powers of the second matrix gives involutions about three mutually orthogonal lines, so these conjugates commute.
They generate a finite group normalized by the matrix of order three, proving finiteness of the generated group.
Now take \(\epsilon\) sufficiently small by continuity of the finite matrices.
Conjugation on each side changes intertwiners by invertible left and right multipliers and preserves rank and dimension.

Take \(q\) copies of the resulting row pair and \(h\) copies of the column pair to reach size \(D\) on both sides.
Identify the amplified coordinates on each side so the limiting pair is exactly the same.
A matrix intertwining the final pairs consists of \(qh\) independently chosen intertwining blocks.
Thus its space has dimension \(qh\dim\ker M_{ij}\), while any nonzero block has rank greater than \(3(L+1)d/\ell=\rho D\).
In \(W(E_i,F_j)\) the matrix at the first common coordinate determines the other two by left multiplication by the row operators and also by right multiplication by the column operators, using the transposes in the definition of \(F_j\).
This proves (6).
Taking one coordinate cannot increase either slice rank.

### Restriction to a scalar subspace in three coordinates

For a line in \(\mathbb C^3\) the graph intersection would require a simultaneous eigenvector, unless the first component of the line is zero, when the intersection is already zero.
There is no simultaneous eigenvector for \(S,T_3\).
A vector in one eigenspace of \(T_3\) has form \((x,x,0),(x,0,x)\) or \((x,Px,Qx)\), and a nonzero such vector has nonzero first and lower parts.
There is also no common left eigenvector.
A functional in the first block alone cannot vanish on two of the three column spaces of \(F\).
For a functional on the last two blocks, vanishing on two such spaces forces zero by invertibility of \(P,Q\) and the displayed forms of the first two columns.
A left eigenvector for \(T_3\) would vanish on two of these spaces.
The properties persist under the similarities and direct sums.

For a plane, the restriction is given by the kernel of \(xI+yS+zT_3\) for scalars \(x,y,z\) not all zero, or of its transpose.
If \(z=0\), the rank is at least one third of the total by the two eigenspace dimensions of \(S\).
Otherwise take a cube root of unity \(\lambda\) for which \(x+z\lambda\ne\pm y\).
At most two roots are excluded.
On the \(\lambda\)-eigenspace of \(T_3\) the map is injective by invertibility of \((x+z\lambda)I+yS\).
That space has dimension one third of the total.
This proves the plane bound, including the transposed case by equality of ranks.
The other two scalar subspaces give equality.

### Distance in rank to completely reducible pairs

Fix \(i\ne j\) and abbreviate \(\mathcal I=\mathcal I_{ij}\).
Suppose the two row operators are changed by maps of ranks summing to \(e\) so that they form a completely reducible pair.
Restrict to the subspace of intertwiners \(Z\) killed on the left by both changes.
This costs at most \(eD\) dimensions.
The remaining space is exactly the intertwiner space into the largest common invariant subspace of the changed pair contained in the common kernel of the changes.
Indeed every such image is invariant for the changed pair, and the sum of all eligible invariant subspaces is eligible.
Conversely all intertwiners into this sum are intertwiners for the original pair as well.

This invariant subspace is completely reducible.
For clarity, in a direct sum of simple modules, any submodule has a complement given by a subcollection of the simple summands.
Take a maximal subcollection with sum disjoint from the submodule.
Modulo the sum of the submodule and that complement, every remaining summand vanishes by simplicity and maximality.
The submodule is therefore also isomorphic to a quotient of a sum of simples.
Such a quotient is a direct sum of simples, by taking a maximal independent collection of nonzero images of the summands.

Decompose the invariant subspace into irreducible summands.
Every nonzero map into one of these summands is onto it, and has rank greater than \(\rho D\) since it is an original intertwiner.
Thus there are at most \(1/\rho\) summands receiving a nonzero map.
The dimension of the maps into a single summand \(S_0\) is at most \(D/\dim S_0\).
Indeed \(r\) independent maps give a surjection onto \(S_0^r\).
A proper image would admit a nonzero map from the quotient to \(S_0\) by the preceding decomposition.
Composing gives a nontrivial scalar relation, since every endomorphism of \(S_0\) is scalar by taking an eigenvalue and using irreducibility on its eigenspace.
Thus the remaining dimension is at most \(1/\rho^2\).
A change to the column pair is handled by transposing all maps and exchanging sides.
Transposing preserves complete reducibility since the annihilator of an invariant subspace of a dual irreducible pair is invariant under the original pair.
For either change we have
\[
           \frac{\eta}{18khq}D^2\le\dim\mathcal I
                      \le eD+\rho^{-2}.
\]
This proves (7).
Pairs simultaneously similar to unitary pairs are completely reducible, by passing to the unitary model and taking invariant orthogonal complements.

### Remaining obstruction

The transformation preserves the entire array up to the explicit row thresholds and common scaling in (1).
In particular even simultaneous control of scalar subspaces, a zero diagonal and equality of the two ambient half dimensions leave the full question of bounded length.
Compared with [C1919](Yin_C_A1919_v1.md#statement), bounded slice ranks cannot be required on either the intersection or the complementary intersection of a putative long array under these restrictions.
The argument does not produce long arrays in the first place.
The gap in (1) can be far below the [near-equality regime of C1923](Yin_C_A1923_v1.md#consequences-of-near-equality), where the deficit controls endomorphisms on the column spaces.
A length bound in the resulting regime, or an example of unbounded length with a fixed positive gap, is still needed.

## Current assessment

[Selected decision](#decision-reviewed-three-coordinates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:36 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both reductions for arbitrary finite matrix sizes, simultaneous transversality, scalar bounds, the two orders, high slice ranks and the rank distance to completely reducible pairs. |
| argument | [Argument](#argument) | All dimension and parameter counts, the two graph constructions, the two intertwining calculations, norm approximation, scalar restrictions and rank perturbations. |
| dependency | [C1919](Yin_C_A1919_v1.md#decision-reviewed-large-slice-ranks) | The elementary measure-zero argument for lower-dimensional rational charts, and conventions on slice rank. |
| support | [C541](Yin_C_A0541_v1.md#scope-of-the-comparison) | Origin of the ordinary tensor comparison. |
| support | [C1923](Yin_C_A1923_v1.md#consequences-of-near-equality) | Earlier upper bound near its extremal gap and its scope. |

### Decision reviewed-three-coordinates

| Field | Value |
| --- | --- |
| date | 2026-12-26T10:41 |
| status | proved |
| reason | I accept both finite matrix reductions, including the simultaneous cut, the scalar and slice bounds, and the graph test for the two orders even at arbitrary positive norm tolerance. The length bound itself remains open for three coordinates. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both reductions for arbitrary finite matrix sizes, simultaneous transversality, scalar bounds, the two orders, high slice ranks and the rank distance to completely reducible pairs. |
| argument | [Argument](#argument) | All dimension and parameter counts, the two graph constructions, the two intertwining calculations, norm approximation, scalar restrictions and rank perturbations. |
| dependency | [C1919](Yin_C_A1919_v1.md#decision-reviewed-large-slice-ranks) | The elementary measure-zero argument for lower-dimensional rational charts, and conventions on slice rank. |
| support | [C541](Yin_C_A0541_v1.md#scope-of-the-comparison) | Origin of the ordinary tensor comparison. |
| support | [C1923](Yin_C_A1923_v1.md#consequences-of-near-equality) | Earlier upper bound near its extremal gap and its scope. |
| review | [R1907](../audits/reviews/Yin_R_A1907_v1.md#finding) | Independent verification of both constructions and all dimension, perturbation and approximation claims. |
