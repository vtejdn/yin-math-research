---
author: Yin
---

# Ordinary Brown limit for the quartic with two repeated real Wigner colors

<a id="statement"></a>
## Polynomial, laws and quantifiers

Let \(X_N,Y_N\) be independent real symmetric Wigner matrices in each dimension.
For each color take iid strict upper entries from a fixed centered variance-one real law divided by \(\sqrt N\), and independent iid diagonal entries from a fixed centered real law of finite second moment divided by \(\sqrt N\).
Allow arbitrary coupling of these within-size laws across dimensions.
Set \(P_4(x,y)=1+x^2y^2+yx,\ P_N=P_4(X_N,Y_N)\) and \(p=P_4(s_1,s_2)\) for free standard semicirculars.
Write \(u(w)=\tau\log|p-w|\), let \(t^{(N)}_a(w)\) be the ascending singular values of \(P_N-wI\), and put \(h_l=\lceil\log(l+3)\log\log(l+3)\rceil\).
The proposed limits under each such coupling are
\[
 N^{-1}\log|\det(P_N-wI)|\longrightarrow u(w)
 \quad\text{almost surely in local planar }L^1,
 \qquad
 \mu_{P_N}\Longrightarrow \mu_p^{\rm Br}\quad\text{almost surely}.
\]
The weak limit holds on one probability-one event for every bounded continuous real test function.
For each \(R,\varepsilon>0\), the one-size marginals satisfy
\[
 \sum_{N>h_N}\Pr\left\{N^{-1}\int_{|w|\le R}
      \sum_{a=1}^{h_N}\log^-t_a^{(N)}(w)\,dA(w)>\varepsilon\right\}<\infty .
\]
This quartic has the [two original principal trims](Yin_C_F0367_v3.md#statement).
This version supplies the linked terminal argument for the same laws.
The [full finite-variance task](../tasks/Yin_T_F0012_v3.md#contract) includes other scalar polynomials and arbitrary admissible Hermitian inputs.

<a id="old"></a>
## The original principal block and its accessible rows and columns

Fix any compact set of nonreal nodes, use \(k=8(h_N+1)\) omitted sites \(I\) with complement \(J\), \(n=N-k,\ h=h_n\), and retain the original scaling on \(X_0=X_{JJ},Y_0=Y_{JJ}\).
Let \(M=P_4(X_0,Y_0)-wI\), \(t_1\le\cdots\le t_n\) its singular values, and \(V=Y_{JI}, D=Y_{II}, W=(Y^2)_{JI}=Y_0V+VD\).
In the underlying [augmented matrix identity](../ledger/Yin_L_F0070_v1.md#quartic) each new column produces the pair \(X_0^2 g,g\) acting on the left bottom singular frame and the pair \(-g,Y_0g\) on the right, where \(g\) is the same fresh real column.
The [reviewed five-channel directions](Yin_C_F0367_v3.md#five-channels) give a physical lower bound against scalar alignment with \(X_0^2\) and \(Y_0\) on the appropriate low spaces.
For the proof below, a bottom frame always refers to the original \(M\), unless an enlarged matrix is explicitly specified.
On the input norm guard \(K=\max(2,\|X_0\|,\|Y_0\|)\le N^2\) one has \(\|P_4(X_0,Y_0)\|\le C N^8\).
The failure probability of the full two-color guard is \(O(N^{-3})\) by the expected squared Hilbert--Schmidt norm; no pending cross-column law is conditioned on that full guard.

For any unit vector with right or left residual at most \(N^{-20}\), the [fixed-degree sparse-vector estimate](Yin_C_F0186_v42.md#word-spread) gives distance at least \(\kappa=(C\log^3 N)^{-C'}\) from all coordinate subspaces on \(c n/\log(C\log^3 N)\) or fewer sites outside \(O(N^{-J_0})\) old-block exceptions for any prescribed fixed \(J_0\).
Indeed the larger real or imaginary part of the vector is a near-vector of the real polynomial \((P_4-w)(P_4-\bar w)\) or its transpose, whose degree-eight highest word has coefficient one.
Its residual after this substitution and normalization is \(O(N^8 N^{-20})\).
The sparse bound holds on the entire indicated unit sphere at each prescribed node, uniformly in the failure estimate on the compact set.

<a id="quartic-punctured-direction"></a>
## Removing finitely many coordinates from the directional tests

The following strengthening applies on the left with \(B=X^2\) and on the right with \(B=Y\), as required by the augmented matrix.
At first take any fixed integer \(L\); a growing allowed size is justified below.
Outside summable old-block exceptions one has
\[
        \|\pi_{T^c}(B-\lambda)f\|\ge N^{-30}                     \tag{1}
\]
for every \(|T|\le L\), every complex \(\lambda\), and every unit vector \(f\) in the corresponding singular frame with residual \(\le N^{-20}\).
The failure rates are uniform on the compact set for each prescribed node.
By the sparse near-vector bound above, simultaneously over \(T\), \(\|\pi_{T^c}f\|\ge\kappa=(C\log^3 N)^{-C'}\) for large \(N\).
Thus on the full polynomial norm guard a violation of (1) requires \(|\lambda|\le N^5\).

On the left condition on \(X\) and use the fixed-vector estimate for \(P_4^*\) in the [two-rectangle proof](Yin_C_F0367_v3.md#quartic-two-rectangles).
On the right condition instead on \(Y\); the quadratic term in the independent color \(X\) is \(X^2 Y^2f\).
Choose a real or imaginary part of \(Y^2 f\) of norm at least \(\|Y^2f\|/\sqrt2\); the same adjacent two-rectangle difference followed by projection onto its final sites gives an exponentially small probability at width \(c\|Y^2 f\|\) for each fixed input vector and target.
The numerical-range bound \(|{\rm Im}\langle f,P_4 f\rangle|\le K^2 t+K\sqrt t\), now with \(t=\|Y^2 f\|\), gives \(t\ge cN^{-4}\) for a right near-vector on the guard.
Its left counterpart with \(t=\|X^2 f\|\) is the corresponding step of the fixed proof; here the letters \(X,Y\) in the single-vector tests denote the old blocks.

Take a complex \(N^{-40}\)-mesh for \(\lambda\) in that polynomial disk, and let \(\lambda_0\) be a nearest mesh point.
Set \(\delta=N^{-\gamma}\) with \(\gamma\) from the thin-slice estimate and \(E=\mathbf 1_{\{|B-\lambda_0|\le\delta^2\}}\).
For \(B=X^2\), the rank of \(E\) is \(O(n/\log^2 N)\) by the two real \(X\)-windows; for \(B=Y\) one \(Y\)-window suffices.
For a violation of (1) the vector \((B-\lambda_0)f\) differs from its \(T\)-supported projection by at most \(2N^{-30}\).
Consequently \(f\) has distance at most \(2N^{-30}\delta^{-2}\) from
\[
   \operatorname{ran}E+
   (B-\lambda_0)^{-1}_{E^\perp}(I-E)\mathbb C^T.
\]
The inverse in this formula is the inverse on the complementary spectral space, and the space is determined by the conditioned input, \(T,\lambda_0\) alone.
Its dimension is at most \(\operatorname{rank}E+L\).
Use \(N^{-20}\)-nets and the same polynomial norm comparison as in the two-rectangle proof.
The number of possible coordinate sets is \(O_L(n^L)\); the parameter mesh has polynomial size, while the sphere-net cost is \(\exp(O(n/\log N))\).
The required independent-color test on every relevant net point retains width at least \(cN^{-5}\), whereas the residual forced by a violation on the guard is \(O(N^{-12})\).
The two-rectangle exceptions remain exponentially small after these unions.
The old sparse, norm and count exceptions are charged separately.

<a id="quartic-common-pair"></a>
## A surviving off-diagonal coefficient on every punctured set

On these old-block events the following single-draw estimate works simultaneously for the left and the right frames.
For either choice let \(u,v\) be an orthonormal basis of any two-dimensional tested subspace, and let \(A=\operatorname{sym}(u(Bv)^{\mathsf T}-v(Bu)^{\mathsf T})\) with ordinary transpose in the symmetrization. For real \(g\), \(|g^{\mathsf T}Ag|\) is the projected two-column determinant modulus.
Fix any \(T\) of bounded size and write \(J=T^c\).
The off-diagonal entries of \(A_{JJ}\) have Frobenius norm at least \(c\kappa^2 N^{-30}\), uniformly over all such choices when (1) and the sparse bound include four further removed coordinates.
To prove this, remove also the four largest diagonal entries of \(A_{JJ}\), leaving \(J'\).
The matrix \(A\) has rank at most four, so the Frobenius tail of the diagonal of \(A_{JJ}\) off its four largest entries is at most its distance to \(A_{JJ}\), by best rank-four approximation.
Consequently \(\epsilon=\|A_{J'J'}\|\le2\|\operatorname{off}(A_{JJ})\|_{\rm HS}\).
Let \(U\) have rows \(u_{J'}^{\mathsf T},v_{J'}^{\mathsf T}\), and \(W\) have rows \((Bu)_{J'}^{\mathsf T},(Bv)_{J'}^{\mathsf T}\).
The sparse bound for unit linear combinations gives \(\sigma_{\min}(U)\ge\kappa\), so the Moore--Penrose right inverse \(S\) has norm at most \(\kappa^{-1}\).
Complex test vectors are allowed in the following deterministic matrix identity:
\[
  \det(Ua,Wa)=a^{\mathsf T}A_{J'J'}a .
\]
For \(b\in\ker U\), polarization against \(a=Se_1,Se_2\) shows \(\|Wb\|\le C\epsilon\kappa^{-1}\|b\|\).
Testing \(a=Sc\) shows \(|\det(c,WSc)|\le\epsilon\kappa^{-2}\|c\|^2\).
Taking \(c=e_1,e_2,e_1+e_2\) bounds both off-diagonal entries of \(WS\) and the difference of its diagonal entries by \(C\epsilon\kappa^{-2}\).
Hence \(WS\) is within that distance of \(\lambda I_2\) for some \(\lambda\).
Since \(\|U\|\le1\) and \(I-SU\) projects onto \(\ker U\), these tests give \(\|W-\lambda U\|\le C\epsilon\kappa^{-2}\).
Its first row and (1) imply \(\epsilon\ge c\kappa^2 N^{-30}\), as required.
Some off-diagonal coefficient on the complement of any such \(T\) thus has absolute value at least \(c\kappa^2N^{-30}/n\).

<a id="quartic-screening"></a>
## Disjoint starting groups for the original-law terminal comparison

Use the augmented matrix at the deterministic sites above.
Write \(M=P_4(X_0,Y_0)-w,\ B=X_0^2,\ V=Y_{JI},\ D=Y_{II}\) and \(W=Y_0V+VD\).
In the first filtration fix \(X_0,Y_0,D\); the \(k\) columns of \(V\) are independent at their original scale.
For a selected subset \(S\) of sites, denote the augmented principal matrix by
\[
 Z_S=\begin{pmatrix}M&BV_S&V_S\\-V_S^{\mathsf T}&I&0\\
                     V_S^{\mathsf T}Y_0&D_{SS}&0\end{pmatrix}.
\]
The two columns and rows at a new site have physical entries \([Bg,g]\) and \(\binom{-g^{\mathsf T}}{g^{\mathsf T}Y_0}\), respectively.
In these formulas \(g\) is the new raw vector divided by \(\sqrt N\) when forming \(Z_S\).
All entries involving the other auxiliary channels and \(D\) are fixed before the new vector.

In (1) allow any \(|T|\le b_N=\lfloor n/\log^2 N\rfloor\) after decreasing the fixed support fraction if necessary.
The [sparse-vector input](Yin_C_F0186_v42.md#word-spread) permits \(c n/\log(C\log^3N)\) deletions, larger than \(b_N+O(1)\).
The resolvent-added spaces in the punctured argument now have dimension \(O(n/\log^2N)\), and \(\sum_{j\le b_N+O(1)}\binom nj=\exp(O(n\log\log N/\log^2 N))\).
Their \(N^{-20}\)-nets and all supports therefore still cost \(\exp(o(n))\).
The bound on a nonzero quadratic coefficient outside the removed coordinates in the preceding section holds uniformly up to \(b_N\) decremented by four.
Greedily choosing distinct quadratic monomials and removing their endpoints supplies at least \(c n/\log^2N\) disjoint coefficients of magnitude \(N^{-C}\) in each single-side area.
Here and below constants in polynomial thresholds may be increased by a fixed amount, independently of \(h\).

For any fixed degree \(d\) used here (two or four), these top-degree matchings imply failure probability \(n^{-1/2+o(1)}\) at a sufficiently smaller inverse-polynomial threshold for the original real entry law.
To see this take a real or imaginary part retaining coefficients of absolute value at least \(N^{-C}/\sqrt2\) for half the disjoint sets.
Independently at every coordinate draw two copies of its original law, and select one using an independent fair sign, as in the [two-copy matching argument](Yin_C_F0194_v3.md#two-copy-matching).
With probability \(1-e^{-c n/\log^2 N}\) a fixed positive fraction of the disjoint sets have all \(d\) half-differences above a fixed positive magnitude.
This follows from independence across the disjoint sets and nondegeneracy of the fixed law.
Conditional on the pairs, reduce the polynomial in the fair signs by their square identities.
At each surviving \(d\)-element set the top coefficient is precisely the old coefficient times those \(d\) half-differences: any degree-\(d\) monomial involving fewer distinct coordinates cannot contribute there.
After rescaling apply the second bound of [Meka--Nguyen--Vu, Theorem 1.6](../audits/literature/MNV16/Yin_U001.md#matching-rank) to the resulting real multilinear polynomial.
For fixed \(d\) its cost is \((\log n)^{O_d(1)}/\sqrt{n/\log^2 N}=n^{-1/2+o(1)}\).
This argument allows arbitrary lower-degree coefficients, also if they depend on the previously exposed columns.

At a node \(w\) let \(r\le2h\) be the largest gap \(t_r<N^{-Ah}t_{r+1}\) in the ascending singular values of \(M\), taking \(r=0\) if there is none.
Take \(A\) sufficiently large after choosing all fixed inverse-polynomial area thresholds below.
In prescribed order, expose \(\lfloor r/2\rfloor\) complete two-row/two-column sites.
At each choose two-dimensional subspaces in the left and right bottom \(r\)-frame coordinates perpendicular to all previous projected columns on that side.
The two single-side matching bounds and a union bound give both projected areas above \(N^{-C_1}\) outside \(n^{-1/2+o(1)}\) conditional failure.
Both area statements are for the normalized columns, paying \(N^{-1}\) in each area.
There is no independence assumption on the two areas.
The old frame vectors may be chosen at each step from the already observed data; the punctured old guard applies on their entire sphere.
This gives lower bounds \(N^{-C_1h}\) on the two projected volumes for all \(2\lfloor r/2\rfloor\) columns.
Norms of all raw columns used at these steps may be restricted to \(N^2\) at per-draw cost \(O(N^{-3})\).
The increasing number of steps changes the failure bound per starting group to \(n^{-1/2+o(1)}\).

<a id="quartic-gap"></a>
## The comparison at an even gap and the last direction at an odd gap

Replace the bottom \(r\) singular values of the old \(M\) by zero, leaving its singular frames unchanged, and denote the resulting augmented matrix after the sites above by \(Z_*\).
In the old singular coordinates its equations have blocks
\[
 \begin{pmatrix}T&0&L_t\\0&0&L_b\\R_t&R_b&D_s\end{pmatrix},
\]
where \(T\) is the top \(n-r\) diagonal block, and \(L_b,R_b^*\) have \(r\) rows and \(2\lfloor r/2\rfloor\) columns.
Their least singular values are at least \(N^{-C_2 h}\) by the area lower bounds and polynomial upper norms of the other directions.
The latter follow from \(K\le N^2\), the current raw norm guards and \(k=O(h)\).
For even \(r\) this matrix is invertible.
For odd \(r\) its right and left null lines lie entirely in the original bottom frame and have physical unit vectors \(v,u\) perpendicular to the corresponding \(R_b^*,L_b\) columns.
In the orthogonal complements of these lines, or on the whole space at an even gap, the determinant modulus is
\[
 p_{n-r}(M)\operatorname{vol}(L_b)\operatorname{vol}(R_b^*).
\]
Indeed the surjective \(R_b\) and injective \(L_b\) become invertible square blocks in those coordinates, so the bottom two block rows contribute exactly these two determinants independently of \(D_s\).
The inverse norm on those complements is at most \(N^{C_3h}(1+t_{r+1}^{-1})\).
To solve the displayed system, first solve for the auxiliary unknown via \(L_b\), then solve the top equation with \(T^{-1}\), and finally solve for the old bottom unknown via \(R_b\).
There is just one factor \(T^{-1}\) in this sequence.

The actual augmented matrix differs by norm at most \(t_r\).
The gap gives \(t_r N^{C_3h}(1+t_{r+1}^{-1})\le N^{-(A-C_4)h}\) since \(t_{r+1}\) itself is polynomially bounded above.
Thus the nonzero singular product of \(Z_*\) changes by a factor at least \(1/2\) when comparing the same number of largest values of the actual matrix for all large \(N\).
This follows by individual singular-value perturbation and multiplication over at most \(n+2k\) factors.
An even gap is finished at this point, and at \(r=0\) one starts with the original determinant.
For odd \(r\), let \(Z'\) denote this actual matrix, let \(s'_1\le s'_2\) be its bottom two singular values, and let \(u',v'\) be paired unit singular vectors for \(s'_1\).
Then \(s'_1\le t_r,\ s'_2\ge [2N^{C_3h}(1+t_{r+1}^{-1})]^{-1}\).
The two vectors are within \(C N^{-(A-C_4)h}\) of the physical lines \(u,v\) up to phase: on the corresponding complementary space \(Z_*\) (or its adjoint) has the inverse bound above, and the residual of \(u'\) or \(v'\) for that operator is at most \(2t_r\).
In particular their physical parts \(u'_0,v'_0\) are still separated from \(b_N+O(1)\)-sparse vectors by \(\kappa/2\). The choices of phases do not change these distances or the absolute value of the area coefficients.

At the last site of the odd comparison use the SVD of \(Z'\), and eliminate its top block except for \(s'_1\).
Let \(S\) denote the backward map from that SVD inverse, extended by zero on the last singular endpoints, so \(\|S\|\le1/s'_2\).
After division by \(p_{\dim Z'-1}(Z')\) and a scalar phase, the exact new determinant is a \(3\)-by-\(3\) Schur determinant with corner \(s'_1\), top row \(x\), left column \(y\), and bottom block \(D_{\rm eff}\).
The row and column are affine functions of the new column, and \(D_{\rm eff}\) has degree at most two.
Writing \(g\) for the unnormalized raw column, the linear parts multiplied by \(\sqrt N\) are
\[
    x(g)=(u_0'^* B g,u_0'^*g),\qquad
    y(g)=(-g^{\mathsf T}v'_0,g^{\mathsf T}Y_0v'_0)^{\mathsf T}.
\]
Let \(Q(g)\) be the quadratic part of \(D_{\rm eff}\) multiplied by \(N\); it is minus the two-row/two-column product through the old physical block of \(S\).
Thus the homogeneous degree-four term after multiplication by \(N^2\) is
\[
        s'_1\det Q(g)-x(g)\operatorname{adj}(Q(g))y(g).          \tag{2}
\]
There is no assumption that the first summand here can be discarded in operator norm.

To check the physical kernel in \(Q\), pad \(M\) by the identity on the previously added auxiliary coordinates.
This differs from \(Z'\) by rank \(O(k)\); the residual \(I-Z'S\) has rank one.
At regular old nodes multiplication by the padded old inverse therefore shows that the physical block of \(S\) differs from \(M^{-1}\) by rank \(O(k)\), including when \(s'_1=0\).
The four kernels, up to fixed signs and transpose symmetrization, are those of
\[
       \binom{-I}{Y_0}\,M^{-1}\,(B,I).
\]
At a commuting specialization \(x\ne0,\ y=t/x,\ t^2+t+1=w\), the residues of their four entries after multiplying by the common derivative in \(y\) are \(-x^2,-1,tx,t/x\).
At a nonreal node \(t\ne0\) and \(2t+1\ne0\); these four functions of \(x\) are linearly independent.
The other distinct nodes, including conjugates, have no pole there.
This proves joint independence of all four entries across the nodes modulo scalar kernels.
They are regular at the noncommuting origin, and their fixed outside factors have bounded word degree.
The [two-moment finite-corner transfer](Yin_C_F0351_v8.md#ratios) and [basis and projection argument](Yin_C_F0363_v4.md#patches) therefore give the following bounds on compact separated node sets outside exponentially small old-block exceptions for each prescribed tuple.
On each ordered distinct pair of four deterministic physical panels, the real and imaginary kernel family has bounded-norm approximants with total error rank as small a fixed fraction of \(n\) as required, and every real unit combination of the approximants has \(cn\) singular values above \(c>0\).
This uses the nonzero scalar polynomial denominator and its transpose at the free semicirculars, the free distinct-projection corner test, and the bounded cutoff and rank comparison for the original old block.
The \(O(k)\) further rank errors of the current pseudoinverse fit within that fraction.
Real and imaginary parts are taken before applying the rank tests, and transpose symmetry uses no conjugation of \(w\).

<a id="quartic-odd-matching"></a>
## Four distinct coordinates at the last odd site

After forbidding any set of at most \(b_N-4\) coordinates, choose two other indices \(i\ne j\) with
\[
 |\overline{(u'_0)_i}(v'_0)_j+\overline{(u'_0)_j}(v'_0)_i|
                       \ \ge c\kappa^2/n .
\]
In fact the symmetric product of the restrictions of \(\bar u'_0,v'_0\) has rank at most two.
Remove the two largest diagonal entries on the allowed sites.
Both residual vector norms remain at least \(\kappa/2\), so their symmetric product has Frobenius norm at least \(c\kappa^2\), since its squared Frobenius norm is at least half the product of their squared norms.
As in the punctured area proof, the tail of the diagonal off those two entries is bounded by the off-diagonal Frobenius norm; this gives the stated pair.

Choose two of the four physical panels disjoint from \(i,j\).
Polarize (2) in directions \(e_i,e_j,c,d\), with \(c,d\) unit vectors in these two separate panels.
Require \(x(c)=y(c)=x(d)=y(d)=0\), and require all mixed kernel entries \(Q(e_i,c),Q(e_j,c),Q(e_i,d),Q(e_j,d)\) to vanish, using the symmetric bilinear kernels in this notation.
These are only finitely many real linear constraints per panel, imposed on real \(c,d\); impose also the forbidden coordinates and the rank-error ranges so every late-to-late entry is given by its bounded approximant.
In the second term of (2) only the linear functional of the late-to-late kernel \(Q(c,d)\) formed from \(x(e_i),y(e_j)\) and \(x(e_j),y(e_i)\) survives.
Its coefficient norm is at least \(c\kappa^2/n\), since evaluating the adjugate on the matrix unit that pairs \(x_2,y_1\) gives precisely the displayed sum, up to sign and fixed polarization constants.
Choose \(c,d\) on the remaining subspaces so that the absolute value of this functional is at least \(c'\kappa^2/n\).
Indeed the real part of the complex linear functional has coefficients on the real and imaginary kernels whose joint Euclidean norm equals the complex coefficient norm, and the projected corner still has a positive fraction of its singular values above this scaled threshold.
The real and imaginary constraints, the \(o(n)\) forbidden coordinates, and the rank errors have already been deducted from the available corner rank.

For the first term of (2), the only surviving pairing in the polarization of the determinant uses \(Q(e_i,e_j)\) and \(Q(c,d)\).
The early entry is at most \(N^C/s'_2\) by the pseudoinverse norm and polynomial bounds on \(B,Y_0\); the late entry is bounded independently of \(N\) by the rank-error projection and bounded approximants.
Thus the contamination costs at most \(N^C s'_1/s'_2\), smaller than half the desired \(c'\kappa^2/n\) for sufficiently large \(A\).
This is the reason for requiring the late constraints on mixed kernels.
Bounding both quadratic factors by \(1/s'_2\) would not follow from the gap ratio.

Expand this polarized coefficient over the supports of \(c,d\), whose \(\ell^1\) norms are at most \(\sqrt n\).
Some monomial with four distinct indices in the actual normalized determinant polynomial has coefficient at least \(c\kappa^2/(n^2N^2)\).
The fourfold mixed derivative sees no lower degrees.
Repeat outside the used coordinates to obtain \(c n/\log^2 N\) disjoint such monomials.
The two-copy matching estimate gives a last-site bad probability \(n^{-1/2+o(1)}\), with an inverse-polynomial successful lower bound relative to \(p_{\dim Z'-1}(Z')\).
This establishes the odd comparison on the original input law, with neither an independent replacement of a reflected entry nor an unobserved scalar auxiliary parameter.

<a id="quartic-orders"></a>
## Deterministic orders and recovery of the original determinant

Divide the \(k\) sites into eight predetermined groups of \(h_N+1\) sites.
For each group use a deterministic full ordering beginning with that group, followed by all other sites.
For a fixed node, the initial comparison in that ordering only uses its first \(\lceil r/2\rceil\le h_N\) sites.
Conditional on the common admissible old blocks \(X_0,Y_0,D\), the eight initial failures are independent: they use disjoint \(Y_{Ji}\) columns.
Each has probability at most \(n^{-1/2+o(1)}\), including all its steps; polynomial raw-norm guard failures can also be added separately.
Here the common guards use only the old principal blocks and \(D\) (in particular its polynomial norm); other norm failures are discarded by a union bound, without conditioning on a successful guard for pending cross columns.
The probability that all eight groups fail is \(n^{-4+o(1)}\) plus the summable common old exceptions.
For \(r=0\) there is no initial failure.
The adjacent-gap comparisons after the last large gap give, for at least one ordering outside these exceptions, an initial lower bound
\[
    e^{-C h^3\log N}p_{n-2h}(M)\min(1,t_{2h+1})^{2h}.
\]
Indeed the initial value is already at least \(p_{n-r}(M)N^{-Ch}\), and the at most \(2h\) remaining adjacent ratios are bounded below by \(N^{-Ah}\).
The largest gap and whole comparison may depend on the node.
Old inverses at exact old roots are needed only at planar-almost-every prescribed node, by Fubini.

For each of the eight deterministic orderings analyze the remaining augmentations **without conditioning on that ordering being chosen**.
At a regular incoming \(Z_S\) the new determinant ratio is a two-dimensional Schur determinant in a genuinely independent raw \(Y\)-column, of degree at most four, with degree-four term \(N^{-2}\det Q(g)\), up to a sign.
The old inverse differs from padded \(M^{-1}\) by rank \(O(k)\) as above, this time without a leftover singular mode.
The four independent quotient kernels and the same finite physical-corner and projected Fourier estimates satisfy the [actual product-panel theorem](Yin_C_F0363_v3.md#statement) for \(m=2\), with four independent panels of the current column.
Equivalently the [joint-quotient polarization argument](Yin_C_F0363_v4.md#polarization) uses an invertible node-supported matrix in the full four-entry coefficient image.
Ratios below \(N^{-7}\) therefore have joint conditional bound \(C n^{-d/32}+Ce^{-cn}\) on \(d\) assigned nodes at a step.
Count only transitions at or after their required initial sites and with nonzero incoming determinant.
Assign 64 compact separated upper-half-plane nodes to chronological failures for this fixed ordering.
The product of conditional bounds summed over at most \(k^{64}\) assignments is \(O(k^{64}n^{-2})\) plus summable old exceptions.
By the [separated-tuple integration](Yin_C_F0363_v4.md#area) the probabilities of positive bad-area deviations are summable for this ordering.
Take the finite union over all eight orders.
The same conclusion for failure of all starting groups follows directly by integrating the per-node summable bound and applying Markov.
At every good parameter one may now use any successful initial group followed by that group's already-controlled original-law order.
Each fixed-order regular-step event is estimated under the original sampling law, including histories on which its initial test failed; only the nodewise starting index and regularity enter the test. The winning-group choice occurs after excluding the union of bad transitions for all eight original-law orders, so a failed-group column needs no conditional resampling.

The resulting bound on \(|\det Z_I|\) yields the compressed exterior determinant by the [augmented identity](../ledger/Yin_L_F0070_v1.md#quartic) after division by \(\operatorname{vol}(V)\operatorname{vol}(W)\).
Both volumes are at most \(N^{Ck}\) on the polynomial guard.
The same calculation there gives \(\sigma_{\min}(V),\sigma_{\min}(W)\ge c>0\) outside summable exceptions since \(k=O(\log N\log\log N)\).
For \(W\) this uses projection off \(\operatorname{ran}V\), where \(W\) acts as \(Y_0V\); its fixed-direction covariance has a macroscopic spectral lower bound and its net cost \(O(k\log N)\) is \(o(n)\).

Finally recover the original two-channel pencil
\[
     K_w=\begin{pmatrix}(1-w)I+YX&X\\ XY^2&-I\end{pmatrix}.
\]
In a separate filtration reveal all \(Y,X_{JJ},X_{II}\) followed by the independent \(X_{Ji}\).
For \(a\) padded by zero outside \(J\), the new \(X\) increment at site \(i\) changes \(K_w\) by
\[
 F_L(e_i)F_R(a)^{\mathsf T}+F_L(a)F_R(e_i)^{\mathsf T},\qquad
 F_L(b)=[(Yb,0),(b,0),(0,b)],\quad
 F_R(b)=[(b,0),(0,b),(Y^2 b,0)] .
\]
The exterior imposes \(f_I=0\) in both channels and the extra condition \(f_{0,J}\perp V\) on the left or \(f_{0,J}\perp W\) on the right.
On eliminating the unchanged auxiliary \(-I\) pivot there, the old scalar block is \(M+X_0^2 VV^{\mathsf T}\), between these two frames.
Indeed \((Y^2)_{JJ}=Y_0^2+VV^{\mathsf T}\), the cross term of \(YX\) is killed on the left by \(V^\perp\), and that of \(XY^2\) on the right by \(W^\perp\).
This gives precisely the determinant just controlled from \(Z_I\), without an assumption of invertibility of either input.
The rectangular floors and \(\|Y\|\le N^2\) give polynomial least singular bounds for all left and right normals and for current-site normals after projecting off future normals, by the first-component \(J\) and \(I\) estimates in the [three-direction restoration](Yin_C_F0362_v5.md#cubic-terminal-tests).
The right side uses \(\|Y^2\|\le N^4\) and \(W=(Y^2)_{JI}\).
Their two current three-volumes have product at least \(cN^{-18}\).
In the three-dimensional Schur ratio the degree-six term has coefficient of absolute value at least \(cN^{-21}\) after normalizing the raw column, times \(\det(F_R(g)^{\mathsf T}\widehat R F_L(g))\) with those maps now formed on the raw \(g\).
Here the two normal-volume factors and \(N^{-3}\) are outside this quadratic-form determinant, and \(\widehat R\) is the inverse on the incoming oblique exterior embedded from left to right.
The residual rank, padding and outside-word telescoping give \(O(k)\) error ranks relative to the old principal pencil, exactly as for the [oblique exterior](Yin_C_F0351_v9.md#restoration).
The old inverse has blocks \(\left(\begin{smallmatrix}M^{-1}&M^{-1}X_0\\X_0Y_0^2M^{-1}&X_0Y_0^2M^{-1}X_0-I\end{smallmatrix}\right)\), so include the polynomial pivot term.
On the commuting curve above its rows and columns contribute \((1,xy^2,y^2)\) and \((y,1,x)\), respectively, multiplying the scalar pole.
Choose \(y=1,2,3,\ x=t/y\), with \(t\ne0\); these two three-by-three evaluation arrays are invertible by the powers \(0,1,2\) and \(1,0,-1\).
Multiply the individual residues by the nonzero derivatives and sum to obtain an invertible node-supported matrix; other node poles and the polynomial term are excluded.
The [joint-basis patch argument](Yin_C_F0363_v4.md#patches) and the original two-moment finite-corner comparison apply to the fixed-degree outer words and the single old denominator.
They give the projected corner and Fourier hypotheses on generic compact patches without assuming that nine scalar kernels are independent.
The actual six panels of the fresh \(X\)-column are independent in this filtration.
The [joint six-panel estimate](Yin_C_F0363_v4.md#polarization) bounds ratios below \(N^{-30}\) at \(d\) nodes by \(Cn^{-d/128}+Ce^{-cn}\) on the old guards.
Use 256 node assignments and the same patch exhaustion and area integration to obtain summable positive bad-area deviations for this final filtration.

Multiplication of good ratios gives the initial displayed lower bound for \(|\det(P_4(X_N,Y_N)-w)|\) up to a further factor \(e^{-Ck\log N}\).
The normalized deterministic loss tends to zero, and the two original trims and old adjacent loss are the [independently reviewed quartic estimates](Yin_C_F0367_v3.md#statement).
The upper retained log controls the positive discrepancy.
The negative part of the ordinary monic log has a uniform disk \(L^2\) bound by Jensen, and the free Brown potential has the same negative-part bound and bounded positive part on disks.
Consequently the lower discrepancy on the exceptional parameter sets of vanishing area tends to zero in disk integral by Cauchy--Schwarz.
This gives a candidate local planar \(L^1\) potential limit and full-sequence almost-sure weak Brown convergence under each permitted coupling for the stated real two-moment quartic.
The bottom-\(h_N\) integrated negative-log deviations are summable by comparing the retained and ordinary limits under the independent-size coupling and applying second Borel--Cantelli, as in the [real commutator-cubic passage](Yin_C_F0362_v6.md#area).

## Current assessment
[Selected decision](#decision-quartic-terminal-reviewed)

## Assessment history

### Decision quartic-terminal-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:36 |
| status | open |
| reason | The original-law matched area tests, one-mode Schur comparison at odd gaps and finite collection of deterministic orders give a candidate complete terminal proof for the quartic. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Quartic Brown limit](#statement) | Two original real finite-variance Wigner colors, admissible diagonal laws, arbitrary couplings, ordinary planar potentials, Brown convergence and bottom-log probability series. |
| argument | [Original principal block and full terminal argument](#old) | Physical left and right inputs, punctured coefficient estimates, matching, augmented determinant and final oblique restoration. |
| support | [Punctured directions](#quartic-punctured-direction) | Real two-rectangle and sparse-vector tests with resolvent images of deleted coordinates. |
| support | [Area coefficients](#quartic-common-pair) | Rank-four diagonal removal and surviving quadratic coefficients in any surviving subframe. |
| support | [Disjoint coefficients and ordinary-law failure rates](#quartic-screening) | Two-copy sign selection, real projection, top-degree matching and the two-volume flag. |
| support | [Even gap and odd residual space](#quartic-gap) | Exact product at the truncated gap, one-inverse complementary estimate and perturbation to the true enlarged matrix. |
| support | [Odd final column](#quartic-odd-matching) | Early and late constraints keeping the true \(s'_1\det Q\) contamination below a mixed physical coefficient. |
| support | [Original sampling orders and whole determinant](#quartic-orders) | Independent initial groups, unconditional regular transition tests per deterministic order, augmented and physical Schur restoration, and potential limits. |
| support | [Two original principal trims](Yin_C_F0367_v3.md#statement) | Physical-size normalization, both retained limits, and adjacent loss on the full and prescribed near-full original minors. |
| support | [Top-matching inequality](../audits/literature/MNV16/Yin_U001.md#mnv16-u001) | Real multilinear polynomial on independent fair signs after conditioning the original coordinates into pairs. |

### Decision quartic-terminal-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T18:43 |
| status | proved |
| reason | The original-law matching estimates and disjoint starting groups supply the even and odd initial comparisons. Restoring the augmented and physical exteriors gives the ordinary planar potential and Brown limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Real two-moment quartic](#statement) | Full-sequence almost-sure planar potential and Brown convergence, and the bottom-log deviation series under each allowed coupling. |
| argument | [Complete quartic restoration](#old) | Punctured directions, common-column area, original-law even and odd gap treatment, fixed orders, panel estimates and area limits. |
| dependency | [Principal trims and their adjacent loss](Yin_C_F0367_v3.md#statement) | The same quartic and the original real two-moment principal restrictions. |
| review | [Independent quartic terminal whole-proof review](../audits/reviews/Yin_R_F0370_v7.md#quartic-terminal-whole-proof) | All real-law stages including screening without conditioning on a selected group, odd-gap restoration and the ordinary planar limits. |
