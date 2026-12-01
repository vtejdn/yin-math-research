---
author: Yin
---

# Ordinary Brown limits for every fixed pair of powers of two real Wigner colors

<a id="statement"></a>
## The finite-variance family

For each fixed pair of integers \(p,q\ge2\) take \(P_{p,q}(x,y)=1+x^p y^q+yx\).
Take independent real symmetric Wigner colors \(X_N,Y_N\) under the [fixed real finite-variance laws](../tasks/Yin_T_F0012_v3.md#contract): each raw strict upper law is centered of variance one and the independent raw diagonal has mean zero and finite second moment, all divided by \(\sqrt N\) with ordinary reflection.
The two colors may have different laws and the coupling across sizes is arbitrary.
Write \(P_N=P_{p,q}(X_N,Y_N)\) and \(u(w)=\tau\log|P_{p,q}(s_x,s_y)-wI|\) for two free standard semicirculars.
For each such choice, almost surely,
\[
  N^{-1}\log|\det(P_N-wI)|\longrightarrow u(w)\quad\text{in local planar }L^1,
  \qquad \mu_{P_N}\Longrightarrow \mu^{\mathrm{Br}}_{P_{p,q}(s_x,s_y)} .
\]
The weak convergence holds on one event for all bounded continuous real planar tests.
For \(h_m=\lceil\log(m+3)\log\log(m+3)\rceil\), ascending singular values \(t_a^{(N)}(w)\) of \(P_N-wI\), and each fixed disk radius \(R>0,\varepsilon>0\),
\[
 \sum_{N>h_N}\Pr\left\{N^{-1}\int_{|w|\le R}
   \sum_{a=1}^{h_N}\log^-t_a^{(N)}(w)\,dA(w)>\varepsilon\right\}<\infty .
\]
Constants and finite panel or node counts may depend on the fixed pair, input laws and compact parameter patches.
The [one-short-power theorem](Yin_C_F0362_v8.md#statement) covers \(\min(p,q)=2\).
By the transpose argument below it suffices to treat \(p\ge q\ge3\).
The [deterministic mixed-area counterexample](Yin_C_F0377_v1.md#statement) motivates using only one or two pure linear observations at each initial site; no result about the frequency of that alignment is needed here.

<a id="argument"></a>
<a id="augmentation"></a>
## Original exterior and affine inner augmentation

Take \(k=40(h_N+1)\) deterministic sites \(I\) with complement \(J\), \(n=N-k,\ h=h_n\), for large \(N\).
Write \(X_0=X_{JJ},Y_0=Y_{JJ},U=X_{JI},V=Y_{JI},D=Y_{II},W=(Y^q)_{JI}\) and \(B=X_0^p,\ M=P_{p,q}(X_0,Y_0)-wI\), all with common \(N^{-1/2}\) normalization.
Use the \(p\)-channel pencil with root block \((1-w)I+YX\), \(X\) on each channel superdiagonal, \(-I\) on the auxiliary diagonal, and \(XY^q\) in the last-to-root block.
Its triangular Schur complement equals \(P_N-wI\).
Writing \(b^{(j)}\) for \(b\) in channel \(j\), the left and right maps of normal columns are
\[
 F_L(b)=[(Yb)^{(0)}, b^{(0)},\ldots,b^{(p-1)}],\qquad
 F_R(b)=[b^{(0)},\ldots,b^{(p-1)},(Y^qb)^{(0)}].
\]
An increment \(e_i b^{\mathsf T}+b e_i^{\mathsf T}\) of \(X\) gives the sum \(F_L(e_i)F_R(b)^{\mathsf T}+F_L(b)F_R(e_i)^{\mathsf T}\), accounting in order for \(Y\Delta X\), each superdiagonal, and \(\Delta X Y^q\).
For \(i\in I\) the common exterior orthogonal to these normals has all channels on \(J\); its first left and right frames \(Q_L,Q_R\) are also perpendicular to \(V,W\), respectively.
The triangular pivot leaves the scalar compression of \(M+B((Y^q)_{JJ}-Y_0^q)\) between these frames: \(VU^{\mathsf T}\) in \(YX\) is killed on the left and \(UW^{\mathsf T}\) in \(XY^q\) on the right, with all other principal hops equal to \(X_0\).
All determinant equalities here and below are in modulus when rows, columns or unitary frames are permuted.

To control this exterior first fix \(X_0,Y_0,D\), leaving the actual columns of \(V\) independent.
For a subset of sites replace \(V,D\) in the following matrix by \(V_S,D_{SS}\).
On the old side use channels \(f,z_1,\ldots,z_{q-2}\), each on \(J\), with old diagonal \(\operatorname{diag}(M,I,\ldots,I)\).
New unknowns are \(s_1,\ldots,s_{q-1},\lambda\) on the selected sites.
The top equation is
\[
 Mf+\sum_{j=1}^{q-1}B Y_0^{q-1-j}V s_j+V\lambda .
\]
The old identity rows are \(z_j-Vs_j\).
For the remaining \(q\) rows use, with \(s_0=s_q=0\),
\[
      s_i-Ds_{i-1}-V^{\mathsf T}Y_0^{i-1}f
          -\sum_{j=1}^{i-2}V^{\mathsf T}Y_0^{i-2-j}z_j,
          \qquad 1\le i\le q .
\]
Denote this affine augmented matrix by \(Z_S\).
At \(S=I\) the first \(q-1\) such equations solve \(s_i=(Y^i)_{IJ}f\) successively by the \(J,I\) block recurrence, and \(z_j=Vs_j\).
The last row consequently equals \(-W^{\mathsf T}f\) and the top correction is \(B((Y^q)_{JJ}-Y_0^q)f\).
Eliminating only identity pivots gives exactly
\[
    |\det Z_I|=\operatorname{vol}(V)\operatorname{vol}(W)
        |\det Q_L^{\mathsf T}(M+B((Y^q)_{JJ}-Y_0^q))Q_R|.
\]
For the actual initial comparison the independent new columns are normalized only when they enter this affine matrix.
<a id="many-power-normals"></a>
## The \(Y^q\)-normal floor and regular residues for longer powers

The large right normal \(W=(Y^q)_{JI}\) still has a uniform rectangular floor under the original fixed real two-moment law.
For \(H_j=(Y^j)_{II}\), \(H_0=I\), the same block recurrence gives
\[
        W=\sum_{a=0}^{q-1}Y_0^a V H_{q-1-a}.
\]
Condition first on \(Y_0\) and test \(\mathcal K=[V,Y_0V,\ldots,Y_0^{q-1}V]\) on a fixed real unit vector in \(\mathbb R^{qk}\).
The image is \(\sum_{j=1}^k f_j(Y_0)v_j\), where \(v_j\) is the corresponding independent normalized column and \(f_j\) is a real polynomial of degree at most \(q-1\), with total coefficient squared norm one across all \(j\).
Choose \(q\) distinct fixed interior semicircle points \(t_1,\ldots,t_q\).
Vandermonde inversion gives \(\sum_i\sum_j|f_j(t_i)|^2\ge c_q\), uniformly in \(k\); by Cauchy--Schwarz the first derivative of \(\sum_j|f_j(t)|^2\) is uniformly bounded on \([-2,2]\) in terms of \(q\) alone.
Thus on at least one of \(q\) fixed intervals about these points the sum of squares is bounded below.
Each interval contains \(c n\) eigenvalues of \(Y_0\) except with exponentially small failure by the [one-color weak law and row concentration](Yin_C_F0367_v1.md#thin-spaces).
The raw input map has singular values \(N^{-1/2}(\sum_j|f_j(\lambda)|^2)^{1/2}\) indexed by eigenvalues \(\lambda\) of \(Y_0\).
The [independent-coordinate projection estimate](Yin_C_F0186_v41.md#flattening) then bounds \(\|\sum_j f_j(Y_0)v_j\|\ge c'\) outside \(Ce^{-cn}\) conditionally on that old block.
A net of mesh \(N^{-2q-2}\) costs \(\exp(O_q(k\log N))=\exp(o(n))\) for \(k=O_q(\log^3N)\).
On the original guard \(\|Y\|\le N^2\), the map \(\mathcal K\) has norm at most \(C_qN^{2q}\), which justifies this net extension.
Add the guard failure \(O(N^{-3})\) separately, without conditioning the columns of \(V\) on their norm.
The map is real, so the resulting lower singular bound is also valid on complex vectors.
Since the last coefficient block \(H_0\) of the displayed formula is \(I\), \(\|Wu\|\ge c'\|u\|\) outside the same exceptions, despite the dependence of the \(H_j\)'s on the columns of \(V\).
This controls the normal geometry of the final \(p+1\)-direction restoration independently of the inner \(q\)-row determinant.

For regular Schur steps the commuting residues still give an invertible matrix supported on a single node for every pair of powers.
By ordinary transpose and exchange of the two real colors, take \(p\ge q\).
Write \(t=xy\) off the coordinate axes.
When \(p>q\), the commuting curve \(1+x^p y^q+xy=w\) is
\[
                   x^{p-q}=(w-1-t)/t^q .
\]
Over \(\mathbb C(t)\) this binomial is Eisenstein at \(t=w-1\ne0\): the right side has a simple zero there, whereas the leading coefficient is a unit.
The Laurent change of variables \((x,y)\leftrightarrow(x,t/x)\) therefore gives an irreducible curve, also viewed over \(\mathbb C(x)\) or \(\mathbb C(y)\) because the original polynomial is primitive in both variables.
On this curve \(y\notin\mathbb C(x)\) and \(x\notin\mathbb C(y)\), since the respective degrees are \(q,p\ge2\).
If \(p=q\), take a nonzero simple branch \(xy=t\) of \(1+t^q+t=w\), excluding the finitely many critical levels in the planar argument.

For the outer \(p\)-channel pencil with final block \(XY^q\) the actual left and right physical normals are those of the [short-power terminal proof](Yin_C_F0362_v8.md#exterior), with \(Y^q\) replacing \(Y^2\) in the extra right normal.
The scalar pole gives the two vectors with entries \(\{y,1,x,\ldots,x^{p-1}\}\) and \(\{1,y^q,xy^q,\ldots,x^{p-1}y^q\}\).
For \(p>q\), a nontrivial relation in the second list implies \(y^q\in\mathbb C(x)\), hence \(y=(w-1-x^p y^q)/x\in\mathbb C(x)\); the first list is independent by the same nonrationality of \(y\).
For \(p=q\) both lists become distinct Laurent powers of \(x\) on the chosen branch.
For the regular \(q\)-row augmented updates above the row and column residue lists, up to signs and permutation, are \(\{1,y,\ldots,y^{q-1}\}\) and \(\{1,x^p,x^p y,\ldots,x^p y^{q-2}\}\).
The explicit old identity channels contribute polynomial terms and no poles.
For \(p>q\) a relation in the second list would give \(x^p\in\mathbb C(y)\) and hence \(x=(w-1-x^py^q)/y\in\mathbb C(y)\).
For \(p=q\), the second list consists of the powers \(0,-q,\ldots,-2\) of \(y\) on the chosen branch.
In both cases the corresponding lists give simultaneous invertible evaluation matrices by choosing points on the same smooth analytic branch, by simultaneous invertibility of the two evaluation determinants on the irreducible product of smooth branches, as in the [node-supported detector](Yin_C_F0362_v8.md#residues).
Summing the scaled residues and isolating distinct nodes supplies the requisite invertible **regular-step** direction in each coefficient image.


<a id="physical-kernels"></a>
## Physical kernels and uniform finite corners

For the unperturbed inverse of the augmented old matrix, the quadratic Schur kernel from new row \(i\in\{1,\ldots,q\}\) to new column \(j\in\{1,\ldots,q-1\}\) is
\[
 Y_0^{i-1}M^{-1}B Y_0^{q-1-j}
       -\mathbf 1_{j\le i-2}\,Y_0^{i-2-j},
 \qquad
 Q_{i,\lambda}=Y_0^{i-1}M^{-1}.
\]
Indeed the minus in the Schur term cancels the negative \(f\)-coefficient of each new row; the \(z_j\) term carries a second minus from its old identity row.
For same-site quadratic observations take ordinary transpose symmetrization; for different sites the displayed unsymmetrized entries and their two ordered orientations give the bilinear observations.
If the old bottom \(r\) scalar singular directions are excluded, replacing \(M^{-1}\) by this top inverse costs rank at most \(r\) per entry.
At a regular \(Z_S\) reached in an original order, pad the unperturbed old matrix by identities at its previously added sites.
Its difference from \(Z_S\) has rank \(O_q(k)\) because the entire difference is in the additional block rows or columns.
Hence its inverse and the actual backward inverse differ by the same rank bound.
The independent incoming column's physical linear factors in the new rows and columns are unchanged; internal \(D\) factors are already fixed and have degree zero.
This identifies the highest quadratic kernels, up to \(O_q(k)\) ranks, from the same raw independent column in both uses of the augmentation.

For each fixed number of distinct upper-half-plane nodes, take the joint real and imaginary transpose-symmetric kernel basis modulo scalar identities as in the [finite word-minor construction](Yin_C_F0363_v4.md#patches).
The rational expressions here are regular at the noncommuting origin for \(w\ne1\); the only inverse denominators are \(P_{p,q}-w\) and its ordinary transpose.
They evaluate in the faithful semicircular free field without zero singular atoms.
All polynomial terms in the displayed kernels are retained, and the degree of every outside factor is fixed.
Thus the word coefficient matrix has a nonzero finite maximal minor off a real algebraic null set, yielding genuine rational identities modulo scalars and bounded coefficients on compact patches.
For any nonzero real basis combination, two distinct free coordinate panels give a nonzero corner by the [free distinct-panel criterion](Yin_C_F0351_v9.md#kernels).
Continuity in measure and compactness give a uniform positive portion of singular values above a fixed threshold for each unit combination.
The [original finite second-moment transfer](Yin_C_F0351_v8.md#ratios) clips the outside words in rank and replaces \(M^{-1}\) by a bounded regularization, costing any sufficiently small prescribed fraction of ranks outside \(Ce^{-cn}\) on the old variables.
Consequently the finite kernels on each required ordered panel pair have bounded-norm approximants with the combined rank error smaller than the available positive fraction, and joint basis lower bounds on these approximants.
The previous \(O_q(k)\) changes fit in the remaining margin.
Scalar identities have zero corner on disjoint panels.
The same reasoning applies to the outer kernels computed below.
Regularity of old finite inverses is needed only for planar-almost-every prescribed node, by Fubini applied to their monic old determinants.
<a id="punctures"></a>
## Punctured pure directions on the old scalar singular spaces

Write \(d=p+q,\ D=d+5,\ b_N=\lfloor n/\log^2N\rfloor\) and work on a fixed compact nonreal region with \(n\sim N\).
For every normalized complex polynomial \(F\) of degree at most \(q-1\) (Euclidean coefficient norm one), every \(|T|\le b_N\), and every unit right scalar vector \(f\) with residual at most \(N^{-12D}\), the original old block satisfies
\[
                    \|\pi_{T^c}F(Y_0)f\|\ge N^{-30D}
                    \tag{5}
\]
outside a summable exception, uniformly in the chosen shift there.
In fact, use a coefficient mesh \(N^{-40D}\) on the normalized sphere and let \(F_0\) be the nearest mesh point.
On the guard \(\|Y_0\|\le N^2\), its substitution changes the tested vector by \(o(N^{-30D})\).
By the [polynomial sublevel interpolation and real-center counts](Yin_C_F0367_v4.md#directions), the spectral projection \(E=\mathbf 1_{\{|F_0(Y_0)|\le N^{-4D}\}}\) has rank \(O_d(n/\log^2N)\) uniformly over the mesh.
On its complement use the spectral inverse of \(F_0(Y_0)\), whose norm is at most \(N^{4D}\).
If (5) fails, \(f\) lies within \(2N^{-26D}\) of
\[
 \operatorname{ran}E+
 (F_0(Y_0)|_{E^\perp})^{-1}(I-E)\mathbb C^T .
\]
This space is determined before drawing \(X_0\) and has dimension at most \(\operatorname{rank}E+|T|\).
The union over \(T\) costs \(\exp(O(n\log\log N/\log^2N))\), the polynomial mesh costs a power of \(N\), and the \(N^{-12D}\)-nets of the normalized vectors in these spaces cost \(\exp(O_d(n/\log N))\).
As in the [independent-color rectangles](Yin_C_F0367_v4.md#rectangles), the assumed scalar residual forces \(\|Y_0^q f\|\ge N^{-3D}\) on the separate original norm guard.
Its nearby unit net vector keeps at least half that width, whereas its scalar residual at a nearby shift is \(O_d(N^{-12D+2d})\).
The exponential conditional failure for a fixed vector absorbs the described nets, a polynomial mesh for the shift, and the prescribed near-full minors.
The low-count and full norm exceptions are added at their original marginal probabilities.
The same argument with the roles exchanged gives the punctured estimate for normalized pure polynomials of \(X_0\) of degree at most \(p\) on the left.

For a predictable \(s\)-dimensional subframe (\(s=1,2\)), use either side's \(s\) selected pure columns, obtaining a formal \(s\)-by-\(s\) complex matrix \(A(g)\) linear in the raw column, with fixed conjugations of frame coefficients.
For unit complex \(v,d_0\), the coefficient norm of \(v^*A(\cdot)d_0\) after puncturing is at least \(N^{-30D}\) by (5) or its left counterpart, on applying it to the normalized subframe vector and the selected pure polynomial.
For circular standard complex Gaussian \(g\) on the permitted coordinates, \(A(g)d_0\) thus has covariance \(\ge N^{-60D}I\).
Its probability of norm at most \(2t\) is at most \(C_s(N^{30D}t)^{2s}\) by its density.
With probability at least \(7/8\) one has \(\|g\|\le4\sqrt n\) and \(\|A(g)\|\le N^{C_1}\) on this event by polynomial bounds on the coefficients.
Modulo common phase, the unit \(d_0\)'s have a net of size \(O_s((N^{C_1}/t)^{2s-2})\) at mesh \(t/(2N^{C_1})\): divide by the largest coordinate to use a bounded \((s-1)\)-complex-dimensional chart and normalize.
A sufficiently large fixed \(C_2\) and \(t=N^{-C_2}\) thus give one bounded formal \(g\) with both left and right active projected matrices having least singular value at least \(ct\), by a union over the two frame tests.
This use of a Gaussian supplies only a deterministic witness for original polynomial coefficients.

<a id="many-power-spare-corners"></a>
## Two pure directions and a complementary Schur corner

For the mixed alignment obstruction the two pure incoming columns \(I,B=X_0^p\) and two pure outgoing rows \(I,Y_0\) still suffice at the algebraic level if the remaining \(q-2\) directions of each site are tested through the old top inverse.
There is a specific spare direction in its joint coefficient image for every \(p\ge q\ge3\).
In the inner Schur kernel index the rows by \(y^j\), \(0\le j<q\), and the columns by \(1\) and \(x^p y^k\), \(0\le k\le q-2\), absorbing the fixed row signs and permutations.
For \(s=2\), the coordinate matrix \(H_s\) has entry one on \(j+k=q\) among the \(x^p y^k\) columns and zero elsewhere.
Its only nonzero block is the invertible antidiagonal between the unused rows \(j=2,\ldots,q-1\) and unused columns \(k=1,\ldots,q-2\).
For \(s=1\) use \(j+k=q-1\), between the unused rows \(j=1,\ldots,q-1\) and all \(x^p y^k\) columns.
The first row and the single column without \(x^p\) are the active ones in this case.
For \(p>q\), \(x^p\notin\mathbb C(y)\) on the irreducible curve as shown above, so any vanishing linear functional on the residue matrices must annihilate the coefficient of each power of \(y\) multiplying \(x^p\), in particular the indicated antidiagonal sum.
For \(p=q\), on \(xy=t\) that coefficient occurs with multiplier \(t^q\) and power \(j+k-q\).
For \(s=1\) this power is \(-1\), distinct from pure-column powers; for \(s=2\) it collides with the pure constant.
Use **two** different simple branches \(t_1,t_2\) of \(t^q+t=w-1\).
Their \(q\)-th powers differ by \(-(t_1-t_2)\); subtracting the constant-mode equations separates the antidiagonal from the pure constant.
Exclude the finitely many critical levels and \(w=1\).
The same functional argument cancels other distinct nodes and their conjugates by taking residues at this node alone.
In particular \(H_s\), with just the indicated node supported, belongs to the joint matrix image modulo scalar kernels.
For the real-image version, the complex residue functional annihilates the conjugate-node entries as well.
If a complex combination of joint basis coefficient matrices gives the real target at this node and zero in the conjugated coordinates, twice its real coefficient vector gives the same target in the real image.
This is the conjugate separation in the [joint-basis detector](Yin_C_F0363_v4.md#patches).
This structured direction has zeros on the active rows and columns, which will isolate their pure overlaps even if all the omitted mixed linear columns align.

<a id="many-power-boxes"></a>
## A projected initial comparison with many original columns

For a fixed regular old node let \(r\le2h\) be the largest gap \(t_r<N^{-Ah}t_{r+1}\) and put \(l=\lceil r/2\rceil\).
Take \(l\) sites in specified order with \(s_j=2\) except \(s_l=1\) if \(r\) is odd, so \(\sum_j s_j=r\).
At \(r=0\) the old determinant already supplies the initial product.
Use the affine \(q\)-coordinate augmentation above, with old block \(\operatorname{diag}(M,I,\ldots,I)\); all \(q-2\) extra old identity channels have size \(n\).
At a positive gap all selected bottom values lie below one, so their singular vectors are scalar physical vectors.
On the original polynomial norm guard this follows from \(t_r\le N^{-Ah}t_{r+1}\) for large \(N\).
Eliminating only the \((n-r)\) old scalar top and the identities gives the following normalized determinant, up to phase and the product \(p_{n-r}(M)\):
\[
        F(g_1,\ldots,g_l)=
        \det\begin{pmatrix}
        S_r&L(g)\\ R(g)&D+\mathcal Q(g,g)
        \end{pmatrix}.
\]
Here \(S_r\) is the old bottom diagonal, \(L\) and \(R\) are its true physical frame observations, and \(D\) is the fixed internal corner, with any fixed signs from the auxiliary rows.
The physical columns \(g_j\) in the following coefficient tests are raw: restore the factor \(N^{-1/2}\) in each linear occurrence in the final polynomial.
The degree in any one column is at most \(2q\), one linear occurrence per new row or column in the uneliminated pencil.
The top degree \(2q\) in **every** column is unchanged by \(D\) and gains the common factor \(N^{-ql}\).
The top inverse has norm at most \(\max(1,t_{r+1}^{-1})\) and differs in its first physical block from \(M^{-1}\) by rank at most \(r\).
The extra identity old channels contribute only fixed polynomial kernels.

For precision, the finite-corner input needed below is the following one at this old node.
On two fixed disjoint macroscopic physical panels, the finitely many same-site **symmetric** bilinear quadratic kernels have bounded-norm approximants after errors of arbitrarily small fixed fractional rank, and each real unit linear combination in a basis modulo scalar kernels has \(cn\) singular values above \(c\).
The visible coefficient image of that basis contains both \(H_1,H_2\).
This follows from the [physical kernel calculation](#physical-kernels), the [finite-corner transfer](Yin_C_F0351_v8.md#ratios) and [basis-patch formulation](Yin_C_F0363_v4.md#patches) for the explicit rational kernels of the augmentation; below it is used only at its fixed-node, fixed-degree scope.
Inter-site **unsymmetrized** kernels need no lower bound; their linear measurements against earlier probes can simply be set to zero.
These estimates were verified above for the actual old Schur kernels.

Set \(K=\lfloor n^{1/4}\rfloor\).
For each of the \(l\) sites construct \(K\) alternatives consisting of finite coordinate sets (boxes) disjoint at that site.
The aim is the following product property: for *every* choice of a box at each site, one monomial with \(2q\) distinct coordinates in each chosen box has absolute coefficient in \(F\) at least \(N^{-C h}\).
All boxes, constants and tests are fixed before any original new column is drawn.

First reserve \(2s_j\) disjoint maximum-volume coordinate bases for each alternative at site \(j\), successively outside all previously used indices, for the linear map \(g\mapsto(L_j(g),R_j(g))\) listing **all** old bottom entries on both sides.
Each basis needs at most \(2qr\) coordinates.
All these early reserves use \(O_q(h^2 K)=o(n/\log^2n)\) coordinates in total.
On the common remaining set choose one formal \(g_j^0\) for each site.
Choose them successively so that the \(s_j\) active pure columns and rows grow the two previously obtained volumes by at least \(N^{-C}\) each.
Indeed, test \(s_j\) orthogonal directions perpendicular to all earlier active columns on the respective old bottom frames; the punctured pure estimates (5) and its \(X_0\) counterpart apply there.
The fixed-dimensional complex Gaussian and projective-net test above, with a union bound for the two frames, gives both projected determinants and \(\|g_j^0\|\le C\sqrt n\) at once.
The product of the two resulting square active-frame determinant moduli is at least \(N^{-Cl}\).
Reproduce the *whole* pair \(L_j(g_j^0),R_j(g_j^0)\) on every reserved basis in its alternative, by expanding the common remaining coordinates in that maximum-volume basis.
Each coefficient is at most \(\|g_j^0\|_1\le Cn\); these sparse probes will occupy the \(2s_j\) early slots.
In particular every possible choice of alternatives gives the same early linear matrices.

For each site, each alternative, and each of its \(q-s_j\) remaining pairs of slots, construct a bounded finite combination of bilinear probes realizing \(H_{s_j}\) in the same-site quadratic matrix.
Use real unit vectors on the two different macroscopic panels.
Require all old bottom linear observations on either vector to vanish.
Require every mixed bilinear entry with all the previously fixed early vectors and with every late vector of an earlier pair to vanish, in both possible orders and using the kernels for their corresponding sites.
These are \(O_q(hK)\) linear constraints on each panel, with real and imaginary parts separated, since each pair will need only a bounded number of probes.
For this construction also remove all earlier coordinate supports and project off the rank-error ranges for the same-site matched corner.
On the remaining two subspaces every unit real combination of the basis kernels still has operator norm bounded below, because the lost rank is smaller than the available positive fraction.
The kernel evaluations on unit pairs are bounded above by the approximants there.
By finite-dimensional real convex duality the balanced convex hull of these evaluation vectors contains a Euclidean ball of fixed radius in the basis coordinates.
Thus each bounded target in that matrix image, in particular \(H_{s_j}\), is a linear combination of a bounded number of evaluations, with sum of absolute weights bounded by a fixed constant.
This follows also by Carathéodory's theorem after scaling by the ball radius.
Use a sum of paired evaluations for each specified pair of slots, so its two probe vectors in each term are matched; probes from different terms for the same pair are never used together.

The vectors in one such matched pair can be replaced by sparse vectors without changing any required evaluation.
For its first member take a maximum-volume coordinate basis for the finite linear list of bottom values, all mixed values with earlier probes, and every same-site quadratic entry against the current second member, on the allowed panel coordinates.
Expand this first unit vector on that basis in the observation image; the coefficients are bounded by \(\sqrt n\) by Cramer's rule.
Then do the same for its second member against the now sparse first member and all earlier tests.
There are \(O_q(hK)\) retained coordinates per vector.
The two panels are disjoint, and the union of supports for the terms of this matched pair is excluded in all subsequent pairs.
Rank-error range constraints need only hold while selecting the original dense unit pair: its actual bounded quadratic values, including all zeros, survive the sparse replacements exactly.
Thus the total number of forbidden coordinates over the construction is \(O_q((hK)^2)=o(n/\log^2 n)\), consistent with the earlier lower-rank and puncture budgets.
The real and complex test lists have boundedly many entries per previous probe even if the true inter-site inverse kernels have arbitrarily large individual norms.

Fix one alternative at each site and polarize the top degree of \(F\) in its \(2q\) separate slots there.
Sum over the chosen representations of \(H_{s_j}\) for all designated late pairs.
When \(S_r\) is replaced by zero, expansion in all old bottom rows and columns requires \(2r\) linear factors.
Every late linear observation vanishes, so all these factors use exactly the \(2r\) early slots.
The only remaining quadratic observations are the designated same-site matched pairs.
After their bounded weighted sums they give \(H_{s_j}\) on each pair.
Since each such matrix is supported on precisely the inactive rows and columns, the expansion leaves the two square determinants of the active early columns and rows, times the product of the nonzero complementary antidiagonal determinants.
In detail all early slots for one site carry the same linear observations, so their coefficient for this site is multiplied by \((2s_j)!\); the \(q-s_j\) copies of the same complementary matrix give the factor \((q-s_j)!\), with the fixed additional factor two if using bilinear symmetrization.
There is one overall sign from permuting the rows and columns.
The resulting modulus is at least \(N^{-Cl}\).

Restoring \(S_r\), a group of terms containing \(a\ge1\) old bottom entries has only \(2(r-a)\) early linear slots.
Exactly \(a\) additional quadratic factors pairing early vectors must occur because terms pairing early and late vectors or unmatched late vectors vanish.
Every such early quadratic value is bounded by \(N^C\max(1,t_{r+1}^{-1})\), regardless of the previous choice of bases; each matched late value is bounded.
The \(a\) small entries cost at most \(t_r^a\).
All determinant permutations, fixed coefficients, sparse probe norms and sums of representation weights give a remaining factor at most \(N^{C'h}\), independently of the gap exponent \(A\).
Consequently one can take \(A\) large enough for the complete restored sum to have modulus at least half the preceding lower bound.
Expand the probes in their coordinates.
Within each site its \(2q\) slots have disjoint supports for every matched choice of probes, so this derivative detects only monomials with \(2q\) distinct coordinates there.
The product of all \(\ell^1\) bounds, the sums of representation weights, and the normalization \(N^{-ql}\) together cost at most \(N^{C''h}\).
This proves the product property claimed for the boxes, including odd \(r\).

<a id="many-power-original-return"></a>
## Returning a product of coefficient boxes to the independent raw columns

Here is a probability consequence of this product property that permits \(l=O(h)\) while keeping the local degree \(d_0=2q\) fixed.
At each node of depth \(i\) choose a box in each of sites \(1,\ldots,i\).
After observing the independent columns at sites \(i+1,\ldots,l\), take the coefficient vector of all monomials on \(d_0\) distinct coordinates per selected box at the first \(i\) sites.
Call this node good if its maximum coordinate exceeds a threshold \(\lambda_i\).
Before any observations all depth \(l\) nodes are good at \(\lambda_l=N^{-Ch}/2\) by the product property.
Let \(D_0\le 2n^{d_0l}+2\) bound the real dimension after separating real and imaginary parts of any such vector.
For a depth \(i-1\) node, condition on the already observed later columns.
If at least \(K/(l+1)\) of its children are good, each such box at site \(i\) supplies a \(d_0\)-distinct coordinate monomial whose coefficient vector over the parent coordinates has Euclidean norm at least \(c\lambda_i\).
These monomials are disjoint since the boxes for a single site are disjoint.
One real unit linear functional in the parent coefficient space sees at least a fixed fraction at scale \(c'\lambda_i/\sqrt{D_0}\).
Indeed a uniform spherical functional has a fixed positive probability of that overlap with any one such vector, by its second and fourth moments.
Fix it before the site-\(i\) draw.
The two-copy and fair-selector interval estimate for a degree \(d_0\) real polynomial now bounds conditional failure by \((K/(l+1))^{-1/2+o(1)}\) at the corresponding constant-fraction width.
This uses only independent original entries at that site and the fixed input laws; e.g. interval thresholds are reduced by the fixed lower bound on the \(d_0\) endpoint half-differences.
If the parent maximum were below \(\lambda_{i-1}=c_0\lambda_i/D_0\), its selected scalar absolute value would lie within that interval by the Euclidean norm bound, choosing \(c_0>0\) sufficiently small.

Write \(\epsilon_i\) for the expected bad fraction of depth \(i\) nodes, averaging over their uniform independent box choices and the later actual column draws.
The fraction of parents with too few good children is at most \(\epsilon_i/(1-1/(l+1))\) in expectation by Markov.
Thus \(\epsilon_{i-1}\le(1-1/(l+1))^{-1}\epsilon_i+(K/(l+1))^{-1/2+o(1)}\).
Starting at \(\epsilon_l=0\), the total multiplicative loss is at most \(e\) and \(\epsilon_0\le C l(K/(l+1))^{-1/2+o(1)}=n^{-1/8+o(1)}\).
The final threshold is at least \(N^{-C h^2}\), since \(D_0\le 2n^{2ql}+2\).
This prices one initial group relative to \(p_{n-r}(M)\); it conditions only in the reverse deterministic order of independent fresh columns.
Using, for instance, 40 disjoint predetermined starting groups makes the all-group loss \(n^{-5+o(1)}\) conditional on their common old matrix, without conditioning later regular updates on a winning ordering.
The adjacent-gap cost from the original principal trims remains \(O(h^3\log N)\).

<a id="regular"></a>
## Fixed orders and the full physical determinant

For a fixed node and a fixed one of the forty groups, its initial comparison uses \(l\le h\) sites, where \(l\) is determined by the common old gap before any new \(Y\) column is revealed.
On the old guards the procedure above gives \(N^{-Ch^2}p_{n-r}(M)\) with group failure \(n^{-1/8+o(1)}\).
All forty initial failures refer only to their own disjoint columns conditional on \(X_0,Y_0,D\), and the all-fail probability is \(n^{-5+o(1)}\) plus the separately charged old exceptions.
At \(r=0\) the old scalar determinant is the initial one.
The old adjacent-ratio comparison after the largest gap gives
\[
 p_{n-r}(M)\ge p_{n-2h}(M)\min(1,t_{2h+1})^{2h}
                   \exp(-C A h^3\log N).
\]
Here \(t_j\) are the ascending old scalar singular values.
This inequality follows by iterating ratios at least \(N^{-Ah}\) on \(r<j\le2h\).
All original norm guards \(\|X\|,\|Y\|\le N^2\) cost \(O(N^{-3})\) by Frobenius Markov and are charged separately if they involve an unexposed column; the initial common guards concern only the old inputs and \(D\).

Use forty predetermined orders, each starting with its group.
In each order test the remaining regular inner ratios under the original \(Y\)-column law before selecting a winning order.
At a regular incoming \(Z_S\) the new determinant ratio is a \(q\)-dimensional Schur determinant of degree at most \(2q\), with highest part \(N^{-q}\det Q(g)\), \(Q\) given by the actual inverse corner.
The invertible node-supported inner detector already established and the finite-corner estimates above meet the hypotheses of [joint-basis polarization](Yin_C_F0363_v4.md#polarization), using \(2q\) disjoint panels of this actual fresh column.
The polynomial degree is fixed and its lower terms may depend on the history.
The small-ratio threshold may be \(N^{-q-3}\); for \(b\) specified compact separated nodes its joint failure is at most \(Cn^{-b/2^{2q+1}}+Ce^{-cn}\).
For each order assign \(2^{2q+2}\) separated nodes to chronological bad ratios, counting only steps at or beyond the node's initial comparison time and with regular incoming determinant.
Iterating the conditional bounds and summing assignments costs a fixed power of \(k\) times \(n^{-2}\), which is summable.
The [separated-tuple area argument](Yin_C_F0363_v4.md#area) therefore gives summable fixed positive deviations for the bad area in that order.
The all-starts-fail area has the same property by integration of its single-node summable bound.
Take the finite union over all forty predetermined orders before using a successful one at each good node.
This preserves the original law even for columns used in another group's unsuccessful initial experiment.
Dividing the resulting determinant of \(Z_I\) by its two volumes costs at most \(N^{Ck}\) on the polynomial guard by their upper norm bounds.
It gives the lower determinant on exactly the starting common exterior of the second filtration.

For the outer filtration expose all of \(Y\), \(X_{JJ}\), \(X_{II}\) before the independent original \(X_{Ji}\).
The normal maps above vanish against future exteriors on both sides by the exact linear increment factorization.
The full left normal floor is \(cN^{-2}\) because its \(J\)-part controls the coefficient of \((Ye_i)^{(0)}\) by the rectangular floor for \(V\), and its \(I\)-part controls the ordinary first-channel site coefficients after the \(\|Y\|\) loss.
The other channels are orthogonal copies of coordinate sites.
The full right floor is \(cN^{-2q}\) by \(W=(Y^q)_{JI}\) and \(\|Y^q\|\le N^{2q}\).
Minimizing over future-normal coefficients preserves these lower bounds for the projected current normals.
For the \(m=p+1\) restored directions the normalized highest Schur coefficient is therefore at least \(cN^{-(2q+3)m}\) in absolute value: the two normal \(m\)-volumes cost \(N^{-(2+2q)m}\) and the raw-coordinate normalization \(N^{-m}\).
The physical quadratic determinant is that of \(F_R(g)^{\mathsf T}\widehat R F_L(g)\) with the actual embedded backward inverse.
The old \(J\)-pencil inverse has rational part
\[
 (I,X_0^{p-1}Y_0^q,\ldots,X_0Y_0^q)^{\mathsf T}
           M^{-1}(I,X_0,\ldots,X_0^{p-1}).
\]
Its auxiliary polynomial inverse has entries \(-X_0^{b-a}\) for \(1\le a\le b\le p-1\), zero elsewhere.
Triangular elimination gives both formulas directly.
As in the [oblique exterior comparison](Yin_C_F0362_v8.md#residues), the embedded inverse residual has rank \(O_{p,q}(k)\); padding the old inputs and telescoping each fixed outside word also costs \(O_{p,q}(k)\) ranks.
This follows by multiplying the residual by the padded old inverse, and uses no full inverse of a future matrix.
Thus the outer pole vectors are precisely the two lists previously verified; nonscalar polynomial kernels stay in the joint basis.
The actual \(2m\) panels of the independent \(X\) column meet the same joint-polarization hypotheses with this outer, fixed-degree kernel family.
Use the threshold \(N^{-(2q+3)m-3}\), the joint bound \(Cn^{-b/2^{2m+1}}+Ce^{-cn}\), and \(2^{2m+2}\) separated nodes.
The chronological assignments again yield summability of fixed bad-area deviations.
All node constants are used on compact patches of the fixed finite tuples and their subsets.
They can exhaust the upper-half-plane tuples away from the real algebraic rank and collision loci and the finite exceptional critical values, up to arbitrarily small measure as in the cited area argument.

<a id="limits"></a>
## Planar ordinary logarithm and the opposite ordering of the powers

Multiplication on the two original filtrations gives the lower bound \(p_{n-2h}(M)\min(1,t_{2h+1})^{2h}\exp[-C(h^3+k)\log N]\) for the full ordinary determinant outside the controlled bad sets, with absolute determinant unchanged by the triangular pivot.
The normalized loss tends to zero.
Use the [old and full principal trims](Yin_C_F0367_v4.md#statement) and the adjacent old singular-value loss in local planar \(L^1\).
The original-real model permits conjugate reflection of the upper-half-plane estimates, with an arbitrarily thin remaining strip at the real axis.
The uniform disk \(L^2\) estimate on the negative part of the ordinary monic characteristic logarithm and on the Brown potential permits the exceptional-area passage by Cauchy–Schwarz as in the [one-short-power argument](Yin_C_F0362_v8.md#residues).
The full trimmed logarithm and the \(O_{p,q}(h_N\log N/N)\) cost of omitted positive parts give the matching upper bound on the polynomial norm guard.
This proves the local planar \(L^1\) limit under every coupling.
Distributional Laplacians give vague and then weak convergence since the limiting Brown measure has mass one.
Subtract the retained logs to obtain almost-sure vanishing of the normalized integrated bottom negative logs, with the same omitted positive error.
Applying this conclusion in the independent-across-sizes coupling and using the second Borel–Cantelli lemma gives the stated series of marginal probabilities.
Finally \(P_{q,p}(Y,X)^{\mathsf T}=P_{p,q}(X,Y)\) preserves the shift \(wI\), determinant and all shifted singular values at every finite size.
Exchange of the two allowed color laws keeps the model and coupling hypotheses; the [fixed Hermitized weak law](Yin_C_F0186_v4.md#statement) identifies also their limiting free shifted singular laws and therefore their free potentials.
This covers \(p<q\).

## Current assessment
[Selected decision](#decision-all-powers-reviewed)

## Assessment history

### Decision all-powers-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:47 |
| status | open |
| reason | Complementary antidiagonal kernels and disjoint coordinate boxes give an initial original-law product for all fixed higher powers; the complete determinant argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All fixed powers](#statement) | Two original real finite-variance Wigner colors, fixed \(p,q\ge2\), arbitrary coupling, ordinary planar potential, Brown limit and integrated bottom-log series. |
| argument | [Physical exterior and augmentation](#argument) | Exact affine inner matrix, rows, columns and exterior identity. |
| support | [Normals and regular residues](#many-power-normals) | Rectangular \(Y^q\) floor, irreducible or branched curves and both regular detectors. |
| support | [Actual integrated kernels](#physical-kernels) | Polynomial identity-channel corrections, top inversion, basis patches and finite second-moment corners. |
| support | [Pure punctured observations](#punctures) | Independent-color rectangles, sparse spectral inverse images and formal small frames. |
| support | [Complementary directions](#many-power-spare-corners) | Two active pure directions or one odd direction with its complementary antidiagonal. |
| support | [Coefficient boxes](#many-power-boxes) | Simultaneous disjoint supports, matched bilinear evaluations, sparse replacements and control of the old bottom perturbation. |
| support | [Reverse independent-column evaluation](#many-power-original-return) | Original two-copy matching at fixed degree and cumulative threshold and probability losses. |
| support | [Two original filtrations](#regular) | Forty initial groups, full regular inner ordering, physical outer norms, stopping and area. |
| support | [Ordinary limits](#limits) | Trimmed inputs, conjugate reflection, bottom-log series and exchanged powers. |
| dependency | [Old and full principal trims](Yin_C_F0367_v4.md#statement) | Original scalar trimmed products and local integrated adjacent loss. |
| dependency | [Finite corner transfer](Yin_C_F0351_v8.md#ratios) | Real two-moment, independent original edges with finite-rank and regularized inverse comparisons. |
| dependency | [Joint determinant polarization](Yin_C_F0363_v4.md#polarization) | Node-supported matrices, fixed dimension and original independent panel laws. |
| dependency | [One short power](Yin_C_F0362_v8.md#statement) | The full stated conclusion for \(\min(p,q)=2\) and its applicable outer determinant comparisons. |
| dependency | [Real sign matching](../audits/literature/MNV16/Yin_U001.md#mnv16-u001) | Fixed-degree real sign interval probability after independent two-copy selection. |

### Decision all-powers-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T19:55 |
| status | proved |
| reason | Complementary Schur residue blocks replace the obstructed mixed area and restore the ordinary full polynomial determinant in local planar mean for every fixed pair of powers. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [All fixed repeated powers](#statement) | Independent real Wigner inputs with two moments, arbitrary dimension coupling, almost-sure local planar potentials, Brown convergence and summable integrated bottom loss. |
| argument | [True physical comparison](#argument) | Power recursions, punctured pure directions, two genuine exposures and the regular terminal comparison. |
| support | [Complementary residue blocks](#many-power-spare-corners) | One or two pure initial directions and the remaining Schur residues at each site. |
| support | [Original fresh columns](#many-power-original-return) | Multiple sites and independent blocks, descending coefficient boxes, and actual raw coordinates. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0370_v9.md#all-powers-terminal-whole-proof) | Full proof including physical corners, multi-site return, all probability exponents and the planar conclusion. |
