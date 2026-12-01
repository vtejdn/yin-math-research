---
author: Yin
---

# Ordinary Brown limits for two repeated Wigner colors when one power is two

<a id="statement"></a>
## The infinite family

Fix \(p,q\ge2\) with \(\min(p,q)=2\).
In every dimension let \(X_N,Y_N\) be independent real symmetric Wigner matrices with the [fixed real two-moment input laws](../tasks/Yin_T_F0012_v3.md#contract).
In each color the independent strict upper entries are centered of variance one before division by \(\sqrt N\), the diagonals are independent with a fixed centered real law of finite second moment before the same scaling, and the two families are independent.
The strict upper laws of the two colors may differ; all dimensions may have any coupling.
Set \(P_{p,q}(x,y)=1+x^p y^q+yx\), \(P_N=P_{p,q}(X_N,Y_N)\), and let \(u(w)=\tau\log|P_{p,q}(s_x,s_y)-w|\) at free standard semicirculars.
Under each permitted coupling, almost surely,
\[
 N^{-1}\log|\det(P_N-wI)|\longrightarrow u(w)
   \quad\text{in local planar }L^1,\qquad
 \mu_{P_N}\Longrightarrow \mu^{\rm Br}_{P_{p,q}(s_x,s_y)} .
\]
The weak limit holds on one event for all bounded continuous real functions on the plane.
For \(h_N=\lceil\log(N+3)\log\log(N+3)\rceil\), ascending singular values \(t_a^{(N)}(w)\) of \(P_N-wI\), and each fixed \(R,\varepsilon>0\),
\[
 \sum_{N>h_N}\Pr\left\{N^{-1}\int_{|w|\le R}
    \sum_{a=1}^{h_N}\log^-t_a^{(N)}(w)\,dA(w)>\varepsilon\right\}<\infty .
\]
Constants and all fixed numbers of test parameters below may depend on \(p,q\), the input laws and the chosen compact regions.
The case \(p=q=2\) is the [ordinary quartic result](Yin_C_F0362_v7.md#statement).
We first treat \(q=2\), with arbitrary fixed \(p\ge2\); the last section handles \(p=2\) by transpose with exchanged inputs.

<a id="exterior"></a>
## An exterior with two augmented directions at every long-word degree

Let \(k=8(h_N+1)\), choose \(k\) deterministic sites \(I\) with complement \(J\), \(n=N-k,\ h=h_n\), and put \(X_0=X_{JJ},Y_0=Y_{JJ},U=X_{JI},V=Y_{JI},D=Y_{II},W=(Y^2)_{JI}=Y_0V+VD\).
On \(J\) put \(M=P_{p,2}(X_0,Y_0)-wI\), \(B=X_0^p\), always retaining the original normalization.
Use \(p\) physical channels numbered \(0,\ldots,p-1\).
In \(K_p(w)\) put \((1-w)I+YX\) at \((0,0)\), \(X\) at every \((j,j+1)\) with \(0\le j<p-1\), \(-I\) on the auxiliary diagonal, and \(XY^2\) at \((p-1,0)\).
All other blocks are zero.
Its Schur complement over the triangular auxiliary block is \(P_{p,2}(X,Y)-wI\).
If \(b^{(j)}\) denotes \(b\) in channel \(j\), the left and right normal arrays, in the order used below, are
\[
  F_L(b)=[(Yb)^{(0)},b^{(0)},b^{(1)},\ldots,b^{(p-1)}],
  \qquad
  F_R(b)=[b^{(0)},b^{(1)},\ldots,b^{(p-1)},(Y^2b)^{(0)}].
\]
For \(b\) padded by zero outside \(J\), an increment \(e_i b^{\mathsf T}+b e_i^{\mathsf T}\) of \(X\) changes \(K_p\) exactly by
\[
           F_L(e_i)F_R(b)^{\mathsf T}+F_L(b)F_R(e_i)^{\mathsf T}.
\]
The \(p+1\) matched pairs respectively give \(Y\,\delta X\), the \(p-1\) occurrences of \(\delta X\) above the diagonal, and \(\delta X\,Y^2\).

On the exterior orthogonal to the respective normals for all \(i\in I\), each channel vanishes on \(I\); the first left channel is also perpendicular to \(V\) and the first right channel to \(W\) in \(J\).
If \(Q_L,Q_R\) are the corresponding first-channel frames, the remaining auxiliary pivot gives the scalar compression \(Q_L^{\mathsf T}(M+BVV^{\mathsf T})Q_R\).
In fact the extra term \(VU^{\mathsf T}\) in \(YX\) vanishes against \(Q_L\), the term \(UW^{\mathsf T}\) in \(XY^2\) vanishes against \(Q_R\), and \((Y^2)_{JJ}=Y_0^2+VV^{\mathsf T}\).
The other \(p-1\) factors of \(X_0\) turn the surviving correction into exactly \(BVV^{\mathsf T}\).
For \(S\subset I\) use the matrix
\[
 Z_S=\begin{pmatrix}
 M&BV_S&V_S\\-V_S^{\mathsf T}&I&0\\V_S^{\mathsf T}Y_0&D_{SS}&0
 \end{pmatrix}.
\]
Eliminating the identity at \(S=I\) gives the border with off-diagonal blocks \(V,W^{\mathsf T}\), so
\[
 |\det Z_I|=\operatorname{vol}(V)\operatorname{vol}(W)
      |\det Q_L^{\mathsf T}(M+BVV^{\mathsf T})Q_R|.
\]
The [rectangular lower bounds](../ledger/Yin_L_F0070_v1.md#quartic) for \(V,W\) are unchanged: \(k=O(\log N\log\log N)\), the first bound uses iid real coordinates, and after conditioning on \(V\) the projected second cross block is \(\pi_{V^\perp} Y_0 V\).
Their net costs \(O(k\log N)=o(n)\).
The norm guard \(\max(\|X\|,\|Y\|)\le N^2\) fails with \(O(N^{-3})\) by Frobenius Markov.
These guards give polynomial upper bounds for the two volumes per column and polynomial lower bounds on the normal directions used below.

<a id="punctures"></a>
## The original principal trims and the punctured near-vectors

Use the [two-power scalar trims](Yin_C_F0367_v4.md#statement) for \(q=2\) on the whole size and on \(J\).
The following checks supply the stronger punctured input of the [matched-area construction](Yin_C_F0362_v7.md#quartic-common-pair).
Fix a compact nonreal region, put \(D_*=p+7\) and \(b_N=\lfloor n/\log^2 N\rfloor\).
On the left use \(B_L=X_0^p\), on the right \(B_R=Y_0\).
At each prescribed node, outside summable old-block exceptions, any unit vector \(f\) of the corresponding scalar frame with residual \(\le N^{-20D_*}\) satisfies
\[
   \inf_{\lambda\in\mathbb C}\|
          \pi_{T^c}(B_\bullet-\lambda)f\|\ge N^{-50D_*}
       \qquad (|T|\le b_N+4).                                    \tag{1}
\]
For either side, all such vectors are at distance at least \(\kappa=(C\log^3N)^{-C_p}\) from coordinate subspaces on \(b_N+O(1)\) sites outside \(O(N^{-J_*})\), for each prescribed fixed \(J_*>0\).
Indeed a real or imaginary part of large norm is a near-vector of the real polynomial \((P_{p,2}-w)(P_{p,2}-\bar w)\) or its transpose, whose highest repeated word has coefficient one and fixed degree \(2(p+2)\).
The [fixed-degree sparse-vector estimate](Yin_C_F0186_v42.md#word-spread) permits \(cn/\log(C\log^3N)\) removed sites; multiplying the residual by the polynomial norm \(O_p(N^{2(p+2)})\) still gives \(o(1)\).

A violation of (1) gives \(|\lambda|\le N^{3D_*}\) by this sparse bound and the norm guard.
Use a complex \(N^{-60D_*}\)-mesh for \(\lambda\), select a nearest \(\lambda_0\) and set \(E=\mathbf1_{\{|B_\bullet-\lambda_0|\le N^{-4D_*}\}}\).
For \(B_L=X_0^p\), the normalization of the coefficient vector of \(x^p-\lambda_0\) may only decrease its values on this sublevel set.
The [polynomial-sublevel interpolation](Yin_C_F0367_v4.md#directions) thus controls its rank by \(O_p(n/\log^2 N)\).
For \(B_R=Y_0\), one real spectral window suffices.
By spectral inversion on \(E^\perp\), the violating vector is within \(2N^{-46D_*}\) of
\[
  \operatorname{ran}E+(B_\bullet-\lambda_0)^{-1}_{E^\perp}
                        (I-E)\mathbb C^T .
\]
Condition on \(X_0\) on the left and on \(Y_0\) on the right.
The displayed spaces depend only on this frozen input and have dimension \(O_p(n/\log^2 N)\).
The coordinate-support count is \(\exp(O(n\log\log N/\log^2 N))\); the polynomial center mesh and the \(N^{-12D_*}\)-nets for the complex unit spheres and compact parameters together cost \(\exp(o(n))\).
The [original rectangle tests](Yin_C_F0367_v4.md#rectangles) for the other color now apply: the widths are proportional to \(\|X_0^p f_0\|\) on the left and \(\|Y_0^2 f_0\|\) on the right for the net point \(f_0\).
The numerical-range argument there bounds the corresponding quantity for \(f\) below by \(N^{-3D_*}\), and transferring to the net costs \(O_p(N^{2p+4-12D_*})\) in the residual and at most \(O_p(N^{2p+4-12D_*})\) in these input norms.
Thus each needed net event has conditional probability \(Ce^{-cn}\).
After the net union charge the old sparse, norm and interval-count exceptions separately; no pending random column is conditioned on a future guard.
This proves (1) at the scope used below.

<a id="augmented"></a>
## Matching and the last odd direction in the two-row augmentation

Condition on \(X_0,Y_0,D\) and expose the columns of \(V\) under their original independent law.
The polynomial degree in one column of \(Z_S\) and its number of extra rows and columns per site are unchanged from the [quartic terminal proof](Yin_C_F0362_v7.md#quartic-screening), because \(B=X_0^p\) is fixed in this filtration.
The left bottom space sees \(Bg,g\) and the right sees \(-g,Y_0g\) for the same new column.
The rank-four area calculation uses (1) and the sparse bound, so after removing up to \(b_N-4\) coordinates both sides still have an off-diagonal coefficient of inverse-polynomial size.
Specifically its physical quadratic is the symmetric matrix of \(u(B_\bullet v)^{\mathsf T}-v(B_\bullet u)^{\mathsf T}\) in an orthonormal two-dimensional subframe.
If the off-diagonal Frobenius norm is small, remove four further diagonal indices.
The two surviving rows from \(u,v\) have smallest singular value \(\ge\kappa\); the polarized determinant identity then forces their \(B_\bullet\)-images close to the same scalar multiple of these rows, contrary to (1), exactly as in the [punctured coefficient proof](Yin_C_F0362_v7.md#quartic-common-pair).
Greedy deletion provides \(c n/\log^2N\) disjoint coefficients at scale \(N^{-C_p}\).
The [two-copy and top-matching estimate](Yin_C_F0362_v7.md#quartic-screening) first takes the more frequent real or imaginary component and then conditions the original real coordinates into two copies selected by fair signs.
A fixed positive fraction of the disjoint top monomials survives at inverse-polynomial scale outside exponentially small matching failures.
The [real multilinear inequality](../audits/literature/MNV16/Yin_U001.md#matching-rank) thus gives \(n^{-1/2+o(1)}\) failure per projected area, and a union bound preserves the shared draw on the two sides.

Let \(r\le2h\) be the largest old singular gap \(t_r<N^{-Ah}t_{r+1}\) and put \(r=0\) if none occurs.
Choose \(A\) large after fixing all thresholds depending on \(p\).
At a gap, every unit vector in the bottom \(r\)-frame meets the residual hypothesis above for large \(N\).
After \(\lfloor r/2\rfloor\) good two-direction additions the projected volumes are at least \(N^{-C_p h}\).
Raw column norms larger than \(N^2\) cost \(O(N^{-3})\) per draw, separately from the coefficient tests.
When the old bottom \(r\) values are set to zero, the [exact block comparison](Yin_C_F0362_v7.md#quartic-gap) therefore gives nonzero singular product \(p_{n-r}(M)\operatorname{vol}(L_b)\operatorname{vol}(R_b^*)\), and inverse norm on the complements bounded by \(N^{C'_p h}(1+t_{r+1}^{-1})\).
Here \(p_j\) is the product of the \(j\) largest singular values and \(L_b,R_b^*\) are the projected augmented columns and adjoint rows on the old bottom frame.
The proof solves the bottom, top and auxiliary equations in that order and passes through the top-block inverse only once.
The blocks \(B,Y_0,D\) and the good columns have polynomial norm on the present guards.
Perturbing back by norm \(t_r\) changes that many leading singular values in product by a factor at least \(1/2\).
Even gaps end here.
At odd gaps there is one pure physical null line on each side before perturbation; afterwards the bottom lines deviate by at most \(N^{-(A-C''_p)h}\), and the bottom gap of the actual enlarged matrix satisfies \(s'_1/s'_2\le N^{-(A-C''_p)h}\).

For the last odd site, eliminate the orthogonal complements of these lines in the actual SVD.
After division by the previous largest singular product and the raw-coordinate factor \(N^{-2}\), the degree-four term of the true \(3\)-by-\(3\) Schur determinant is
\[
             s'_1\det Q(g)-x(g)\operatorname{adj}(Q(g))y(g).
\]
The two linear factors use \(x=(u'^*_0 B g,u'^*_0g)\) and \(y=(-g^{\mathsf T}v'_0,g^{\mathsf T}Y_0v'_0)^{\mathsf T}\); \(Q\) consists of the inverse on the complementary actual singular space between the altered row and column factors, up to sign and transpose symmetrization.
Its physical backward inverse differs from \(M^{-1}\) by rank \(O(k)\) at regular old nodes since its inverse residual has rank one and the old augmentation has rank cost \(O(k)\).
Thus the four kernels to be tested, up to signs, come from \((-I,Y_0)^{\mathsf T}M^{-1}(B,I)\).

For \(p=2\) their four node and coefficient directions are [already separated](Yin_C_F0362_v7.md#quartic-gap) on the branch \(xy=t,\ t^2+t+1=w\), where the functions are \(-x^2,-1,tx,t/x\).
For \(p>2\), the commuting curve
\[
      F_w(x,y)=x^p y^2+xy+1-w=0                                  \tag{1}
\]
is irreducible over \(\mathbb C(x)\) for \(w\ne1\).
Its discriminant is \(x^2(1+4(w-1)x^{p-2})\); the factor in parentheses has simple nonzero roots, so it is not a rational square.
The four residue coordinates, after multiplying by \(\partial_y F_w\) at a smooth generic point, are \(-x^p,-1,x^py,y\).
A constant linear relation would give a relation of degree at most one in \(y\) over \(\mathbb C(x)\), so irreducibility forces the coefficients of both powers of \(y\) to vanish identically, hence all four constants to vanish.
All other nodes, including distinct conjugates, have no pole on the same curve.
Transpose symmetrization leaves the commuting values unchanged.
This verifies the four-entry joint basis required by the [finite two-moment corner transfer](Yin_C_F0351_v8.md#ratios) and the [odd matching](Yin_C_F0362_v7.md#quartic-odd-matching).
The only denominator and its transpose are the nonzero free polynomial \(P_{p,2}-w\) and its transpose; the outer words have fixed degree and finite clipping errors telescope in rank.

More precisely, after any \(b_N-4\) forbidden sites the near-null physical lines still have their sparse lower norm, and two distinct early coordinates detect the symmetric product of \(\bar u'_0,v'_0\) at scale \(c\kappa^2/n\).
On two separate macroscopic later panels project away all four linear factors, all early-to-late mixed kernels and the old rank errors.
The detected functional of the late-to-late \(Q\) has a surviving high-rank corner, while every individual late-to-late entry on unit test vectors is bounded.
In the polarization of \(s'_1\det Q\) only the early-to-early times late-to-late pairing remains.
It is \(O(N^{C_p}s'_1/s'_2)\) because the complementary inverse occurs with norm \(1/s'_2\) only in the first factor.
For large \(A\) this is smaller than the detected term.
Expansion on the two late unit vectors then gives a four-distinct-index coefficient at least \(c\kappa^2/(n^2N^2)\) in the original normalized determinant polynomial.
All projections and supports concern this same old-measurable kernel array.
Iterate outside earlier indices to get the required size-four matching and the same original-law \(n^{-1/2+o(1)}\) failure bound.

Use the [eight deterministic starting groups](Yin_C_F0362_v7.md#quartic-orders) of \(h_N+1\) columns for the gap comparison.
Each group fails with probability \(n^{-1/2+o(1)}\) on the common admissible original-old-block event, even after its \(O(h)\) predictable steps; its initial sites are independent of those in the other seven groups in this conditional law.
Thus all groups failing at a prescribed node costs \(n^{-4+o(1)}\), plus the summable common old-block errors.
The same adjacent-gap calculation gives a lower bound \(e^{-C_p h^3\log N}p_{n-2h}(M)\min(1,t_{2h+1})^{2h}\) after a successful start, including \(r=0\).
For the rest of each predetermined order restore both augmented directions under the original \(Y\)-column law, without conditioning on selection of that order.
The same four independent kernels control the two-dimensional regular Schur determinant by the [actual product-panel theorem](Yin_C_F0363_v3.md#statement).
At \(a\) prescribed nodes its bad-ratio probability below \(N^{-7}\) is \(O(n^{-a/32})+O(e^{-cn})\) on the old guards.
Use 64 separated nodes and sum over at most \(k^{64}\) chronological assignments in each of the eight orders; the finite union has summable bad-area deviations by the fixed-order integration proof.
The all-starts-fail area is summable by integrating its single-node bound.
Outside the union of bad sets, an order with a successful start yields the bound on \(|\det Z_I|\) with an additional \(e^{-C_p k\log N}\) cost.
No rejected test changes a later column's distribution.

<a id="residues"></a>
## Node-supported residues for the \(p+1\) restored directions

Use a separate filtration revealing \(Y,X_{JJ},X_{II}\) and then the original independent strict upper columns \(X_{Ji}\).
Future increments vanish on the current exterior by the normal factorization above.
Write \(m=p+1\).
The full normal map on the left has least singular value at least \(cN^{-2}\): the \(J\)-part controls the coefficient of \(Ye_i\) by \(\sigma_{\min}(V)\), the \(I\)-part controls the site coefficients with the \(\|Y\|\) loss, and the other channels are orthogonal copies of coordinate sites.
The right map has least singular value at least \(cN^{-4}\) using \(W\) and \(\|Y^2\|\).
Minimizing over the future-normal coefficients gives the same floors for the current projected normals.
At a regular incoming exterior the highest, degree-\(2m\) part of its \(m\)-dimensional Schur ratio is, up to sign, \(c_w\det(F_R(g)^{\mathsf T}\widehat R F_L(g))\), with \(g\) here the raw column, \(|c_w|\ge c_pN^{-7m}\), and \(\widehat R\) the embedded backward inverse.
Indeed the quadratic Schur term is the original corner between the two normal-volume factors; their product is at least \(c_pN^{-6m}\), and the column normalization costs \(N^{-m}\) in the determinant.

For the original \(J\) principal pencil the rational part of the inverse is
\[
 (I,X_0^{p-1}Y_0^2,X_0^{p-2}Y_0^2,\ldots,X_0Y_0^2)^{\mathsf T}
       M^{-1}(I,X_0,\ldots,X_0^{p-1}).
\]
The additional polynomial part is the auxiliary inverse, with entries \(-X_0^{b-a}\) at auxiliary indices \(1\le a\le b\le p-1\) and zero elsewhere.
These formulas follow by triangular elimination and retain the nonscalar polynomial kernels too.
As in the [fixed-dimensional exterior proof](Yin_C_F0363_v4.md#restoration), the embedded inverse residual has rank \(O_p(k)\), and the padded old pencil and all fixed outside words differ from their current versions by rank \(O_p(k)\).
This uses only the codimension of the exterior and telescoping of a fixed number of input factors and does not require the full current pencil invertible.

At a simple pole of (1), the commuting residue of the \(m\)-by-\(m\) array of transpose-symmetric physical kernels, after multiplication by \(\partial_y F_w\), is the outer product of the following column and row, up to permutations:
\[
   r=(1,y^2,xy^2,\ldots,x^{p-1}y^2)^{\mathsf T},\qquad
   l=(y,1,x,\ldots,x^{p-1}) .
\]
For \(p=2\) restrict to one nonzero branch \(xy=t\) of the reducible curve, where \(t\ne0,\ 2t+1\ne0\) at nonreal \(w\).
The three functions in \(r\) have the distinct \(y\)-powers \(0,2,1\) and those in \(l\) the powers \(1,0,-1\), up to nonzero constants.
For \(p>2\), the entries of \(l\) are independent because \(y\notin\mathbb C(x)\) on the irreducible curve.
The entries of \(r\) are independent too: a nonzero relation would express \(y^2\) as a rational function of \(x\), and (1) would then express \(y=(w-1-x^p y^2)/x\) in \(\mathbb C(x)\).
Therefore there exist \(m\) simultaneous points on the same curve at which both evaluation matrices are invertible.
Indeed the two evaluation determinants are nonzero functions on the \(m\)-fold product by independence, and the product of this complex irreducible curve with itself is irreducible.
Equivalently, on any smooth open complex branch both families are analytically independent by irreducibility, so the two nonvanishing open dense conditions meet in the product of the branch neighborhoods.
Choose the points with \(x\ne0\) and \(\partial_yF_w\ne0\).
Summing the scaled residues at these points gives an invertible matrix, the product of the two evaluation matrices.
The polynomial part, scalar identity kernels, and every other distinct node and its conjugate have zero residue.
Every joint linear relation modulo scalars is therefore annihilated; finite-dimensional duality supplies the node-supported invertible matrix in the joint coefficient image.
Only scalar physical identity terms are removed, and the other polynomial terms remain among the joint kernels.

Local continuation of these finitely many smooth evaluation points with \(x\) fixed keeps the detector bounded and invertible on a neighborhood.
For each fixed tuple size take compact patches for the joint real/imaginary kernel basis and its subtuples by the [finite word-minor construction](Yin_C_F0363_v4.md#patches), since at the noncommuting origin \(w\ne1\) and all formal coefficients are rational in the node coordinates.
Restrict the patches to the detector neighborhoods using a finite subcover as required.
Their complements can have arbitrarily small ambient product measure outside the null collision and rank-drop loci.
The free distinct-coordinate corner and its [two-moment finite transfer](Yin_C_F0351_v8.md#ratios) apply to each nonzero real unit combination of the nonscalar joint basis.
The fixed outside words and polynomial pivot terms are handled by telescoping rank estimates before bounded regularization of \(M^{-1}\) and the transposed inverse.
The positive fraction of singular values in the physical corner survives the \(O_p(k)\) additional ranks.
The actual \(2m\) panels of the new real \(X\) column have product law before the fresh draw, also conditional on all earlier restored columns and the already fixed \(Y\).
The [joint-basis polarization](Yin_C_F0363_v4.md#polarization) and the [independent-panel theorem](Yin_C_F0363_v3.md#statement) now bound ratios below \(N^{-7m-3}\) at \(a\) prescribed nodes by \(Cn^{-a/2^{2m+1}}+Ce^{-cn}\).
Choose \(2^{2m+2}\) separated nodes and assign them to chronological bad transitions, only at regular incoming compressions.
Since \(m\) is fixed, the resulting power of \(k\) times \(n^{-2}\) is summable.
The [compact-patch area integration](Yin_C_F0363_v4.md#area) applies on each upper-half-plane compact; reflection uses the real inputs, and a strip at the real axis of arbitrarily small area may be removed.

The two filtrations join at the exact same initial physical exterior determinant after division by \(\operatorname{vol}(V)\operatorname{vol}(W)\), at logarithmic cost \(O_p(k\log N)\) on the guards.
Thus the original determinant has the lower bound from the two-row augmentation up to another \(e^{-C_p k\log N}\) outside sets with summable positive area-deviation probabilities.
The normalized deterministic loss tends to zero.
The [whole and old principal trims](Yin_C_F0367_v4.md#statement) supply the upper retained log, lower retained log and adjacent loss.
The uniform disk \(L^2\) bounds on the negative part of the ordinary monic logarithm and Brown potential give the exceptional-area passage by Cauchy--Schwarz, as in the [quartic conclusion](Yin_C_F0362_v7.md#quartic-orders).
This proves the local planar potential convergence in each coupling.
Taking distributional Laplacians gives vague and then weak convergence since the limiting Brown measure has total mass one.
The difference of ordinary and retained logs controls the bottom-\(h_N\) negative logs up to \(O_p(h_N\log N/N)\) from omitted positive parts on the guard.
Their integrated positive deviations are summable by applying the second Borel--Cantelli lemma in the independent-across-dimensions coupling.

<a id="transpose"></a>
## The short power in the other color

For any real symmetric pair, the exact ordinary-transpose identity is
\[
      P_{q,2}(Y,X)^{\mathsf T}
       =(I+Y^q X^2+XY)^{\mathsf T}=I+X^2Y^q+YX=P_{2,q}(X,Y).
\]
The shift \(wI\) is unchanged by ordinary transpose, so all shifted singular values and the ordinary determinant agree at that same \(w\).
The transposed model exchanges the two actual fixed entry laws and preserves their within-size independence and arbitrary cross-size coupling.
The two limiting shifted free singular laws also agree at each prescribed \(w\), by the [fixed Hermitized weak law](Yin_C_F0186_v4.md#statement) applied to these equal finite singular laws for the two tuples.
Integrating \(\log\) against equal free singular laws gives equal free potentials, without assuming convergence of either finite untruncated log for this identification.
The determinant series and the Brown conclusion thus transfer to \(p=2\), including \(1+x^2y^3+yx\).
For instance this word has six affine channels and the principal-trim proof uses four incoming and five outgoing directions.
Via transpose its degree-three-long exterior has four restoration directions, eight actual panels, per-node exponent \(1/512\), and 1024 nodes suffice for the area bound.
When both powers exceed two, \((Y^q)_{JJ}-Y_0^q\) contains more than \(VV^{\mathsf T}\), so the two-row augmentation proved here does not apply.

## Current assessment
[Selected decision](#decision-one-power-two-reviewed)

## Assessment history

### Decision one-power-two-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:53 |
| status | open |
| reason | The two-row augmentation, fixed-degree residue geometry and transpose transfer give a complete candidate for the original-law Brown limit whenever one of the two repeated powers is two. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [One power equal to two](#statement) | Two original real finite-variance colors, each fixed pair in this family, arbitrary cross-size couplings, ordinary planar limits and the bottom-log marginal series. |
| argument | [Physical exterior and terminal proof](#exterior) | Exact left and right normals and two-row augmentation, all original-law gaps and the degree-dependent final restoration. |
| support | [Punctured original frames](#punctures) | Sparse vectors, inverse images of coordinate erasures, and the independent-color rectangle inputs at both orientations. |
| support | [Augmented comparison](#augmented) | Two- and four-coordinate matching, the odd gap, scalar residue basis, fixed-order amplification and subsequent original-column law. |
| support | [Restored pole array](#residues) | Actual connected kernels, irreducible-curve evaluation, joint image, factor normalization, finite physical corners and multishift summability. |
| support | [Transposed model](#transpose) | Exact finite normalization and free singular-law transfer with the two Wigner colors exchanged. |
| support | [Principal two-power trims](Yin_C_F0367_v4.md#statement) | Full and near-full retained logarithms and the adjacent loss for the present powers. |

### Decision one-power-two-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:02 |
| status | proved |
| reason | The terminal restoration and the transpose transfer prove both full-sequence limits for each fixed pair with one power two. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Infinite family](#statement) | Original real two-moment inputs, both ordinary planar and weak Brown limits, and summable integrated losses. |
| argument | [Restoration](#exterior) | Punctured directions, augmented determinant, residue calculation, elimination and interchange of the two colors. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0370_v8.md#one-power-two-whole-proof) | Both powers, exact law and coupling conditions, and all terminal probability estimates. |
