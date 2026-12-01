---
author: Yin
---

# Genuine rectangular projection with arbitrary Hermitian inputs and ordinary determinants of multi-color products with planar upper laws

<a id="statement"></a>
## Prescribed inputs and ordinary limits

Use the [original Hermitian model](../tasks/Yin_T_F0013_v1.md#input-model) with fixed centered unit-variance complex upper laws, finite second moments, fixed centered real independent diagonal laws of finite second moment and arbitrary cross-size coupling.
Let \(Y\) be independent of all the background colors \(W\).
Let \(U_\nu(W)\) and \(V_\nu(W)\) be fixed complex noncommutative polynomial columns of size \(m\)-by-one and rows of size one-by-\(q\), for \(1\le\nu\le d\), and assume the columns \(U_\nu\) are linearly independent over the complex scalars as formal polynomial columns.
For a frozen shift \(D\) set \(L=D+\sum_\nu U_\nu Y V_\nu\).
There are fixed \(\delta,b,c,C>0\) such that, outside original background events of probability \(C e^{-cN}\) for all sufficiently large \(N\), each test satisfying
\[
  w\in\mathbb C^{qN},\qquad \Gamma(w)=\max_\nu\|V_\nu w\|>0,\qquad
  \operatorname{codim}_{\mathbb C}\operatorname{ran}\Pi\le\delta N
\]
obeys
\[
 \Pr\bigl\{\|\Pi L w-h\|\le b\,\Gamma(w)
      \bigm| W,\operatorname{diag}Y\bigr\}\le C e^{-cN}.
 \tag{1}
\]
Here \(\Pi\) is orthogonal, any target \(h\) and shift \(D\) of compatible dimensions are allowed, and all test data may depend measurably on the condition but are fixed before sampling the true strict-upper entries of \(Y\).
The estimate also holds after revealing all entries outside a genuine test rectangle chosen from the displayed data as below.
The original real pairs \((\Re Y_{ij},\Im Y_{ij})\) may have any one- or two-dimensional covariance support, including the imaginary axis and oblique lines; a true zero diagonal is allowed.
No moment above two is used in (1).

In particular, every matrix polynomial of degree at most one in the designated color admits this test after a finite coefficient computation.
Index its coefficients of words containing \(Y\) by \((i,\alpha),(\beta,j)\), writing such a word as \(\alpha Y\beta\) in its entry \((i,j)\), and let \(A\) be this finite coefficient matrix.
If \(A\ne0\), factor it as \(A=EB\) of rank \(d\) with \(E\) of full column rank.
Take the corresponding left columns \(U_\nu\) from \(E\) and right rows \(V_\nu\) from \(B\).
Then (1) holds at each positive \(\Gamma(w)\); if \(\Gamma(w)=0\), the designated color contributes zero on this \(w\).
If \(A=0\) the polynomial is independent of \(Y\).

<a id="planar-product"></a>
For the application keep the [real affine \(h\), independent left factor and sandwich coefficients](Yin_C_F0387_v1.md#application):
\[
 B=h(X,Z_1,\ldots,Z_k)+XY+YX+\sum_{\ell=1}^k\alpha_\ell Z_\ell Y Z_\ell,
                  \qquad P_N=(c_0+T)B ,
\]
where \(k\ge1,\ \alpha_\ell\in\mathbb R\setminus\{0\},\ c_0\in\mathbb R\) and \(h\) is any real affine polynomial in its listed arguments.
Suppose each original strict-upper law of the independent \(T,X,Y,Z_1,\ldots,Z_k\) has finite fourth absolute moment and positive definite real covariance in \(\mathbb C\); correlations between its two real components and purely atomic such laws are allowed.
All true diagonals retain just their second moments and may vanish.
For each stipulated complex \(\omega\), \(N^{-1}\log|\det(P_N-\omega)|\) converges to the finite \(\tau\log|P_{\rm f}-\omega|\) in probability through all dimensions and almost surely along the whole dyadic sequence under each coupling.
Its full almost-sure limsup equals this same number.
The [real-input ordinary theorem](Yin_C_F0387_v1.md#application) retains its own law class.
For example \(T(XY+YX+Z_1YZ_1-Z_2YZ_2)\) may use five independent original colors with strict-upper laws uniform on \(\{1,i,-1,-i\}\) and zero diagonals.

<a id="argument"></a>
<a id="rectangle"></a>
## A rectangle on which the reflected term vanishes

At the free semicircular tuple the scalar-coefficient combinations \(\sum\theta_\nu U_\nu\) are nonzero for every nonzero complex coefficient vector, by faithfulness of formal polynomial evaluations.
The compact complex unit sphere and a uniform free operator norm bound therefore give a fixed positive mass above a fixed positive singular threshold for all such unit combinations.
The [large-rank proof](Yin_C_F0387_v1.md#large-rank) is valid with the complex sphere and the original Hermitian weak polynomial law: truncate each individual \(U_\nu\) on its high singular range with arbitrarily small fractional rank cost, take a fixed coefficient net on the bounded truncations, and restore the ranges by rank perturbation.
Changing an independent upper-row group has bounded rank effect for each fixed polynomial in the true Hermitian arrays.
One obtains at least \(c_0'N\) singular values above \(b_0>0\) for *all* complex unit combinations on a single original background event of probability \(1-C e^{-cN}\).

Normalize \(v_\nu=V_\nu w/\Gamma(w)\), and choose \(\nu_*\) with \(\|v_{\nu_*}\|=1\).
Partition the physical sites into \(B_0\) fixed intervals of size at most \(N/B_0+1\), where \(d/B_0<c_0'/8\).
One such interval \(S\) has \(\|(v_{\nu_*})_S\|\ge B_0^{-1/2}\).
Let \(a\) be the unit normalization of that restriction, and put \(\theta_\nu=a^*(v_\nu)_S\).
Intersect the large left singular range of \(\sum\theta_\nu U_\nu\) with \(\operatorname{ran}\Pi\) and the constraints \((U_\nu^*u)_S=0\) for every \(\nu\).
Since \(\|\theta\|_2\ge B_0^{-1/2}\) and at most \(d|S|+\delta N\) complex dimensions were removed, the result has at least \(c_1N\) dimensions and
\[
 \big\|\sum_\nu\overline{\theta_\nu} U_\nu^*u\big\|
                        \ge b_0 B_0^{-1/2}\|u\|
\]
throughout it.
Condition additionally on the whole middle entries outside the rectangle of unordered edges joining \(S\) to its complement.
Fix any permitted unit real direction \(p\in\mathbb C\) of the upper-coordinate support.
Test the formal complexification of scalar coefficients in direction \(p\); the adjoint coefficient for \(\{i,s\}\), \(i\notin S,\ s\in S\), equals
\[
       N^{-1/2}\rho_{is}
          \sum_\nu (U_\nu^*u)_i\overline{(v_\nu)_s},
           \qquad |\rho_{is}|=1 .
\]
Indeed the other reflected orientation would contain \((U_\nu^*u)_s=0\), and the surviving phase is \(p\) or \(\bar p\) up to conjugation.
Its Euclidean norm over the true cross edges is the Frobenius norm without phases divided by \(\sqrt N\).
Contract the latter matrix in its \(s\)-index against \(a\) to get precisely the preceding lower bound; its \(S\)-output already vanishes.
The formal map has at least \(c_1N\) complex singular values above \(b_1/\sqrt N\).
Restricting the scalar inputs to their real line preserves at least \(c_2N\) real singular values above \(b_2/\sqrt N\): the real part of its right singular projection onto a rank \(s\) such range is a positive real contraction of trace \(s\) and rank at most \(2s\).
The actual total real support of the independent block law contains those real scalar directions.
The [original supported translated norm inequality](Yin_C_F0367_v7.md#support) proves (1), with the entire revealed complement, reflected diagonal and arbitrary frozen shifts.
This argument extends the one-rectangle construction there from its two affine terms to any number of dependent appearances and general rectangular complex features.

<a id="native"></a>
## The complex ordinary setup and both true low spaces

Use the [finite auxiliary pencil and determinant identities](Yin_C_F0387_v1.md#pencil) with \(m=4+2k\) channels and crossing \(\lambda^2/\epsilon=\omega\); at zero remove the last channel and use \(m=3+2k\).
The Hermitian variables have their actual conjugated lower entries.
At a nonreal level the pencil need not be symmetric: its adjoint has the same variable matrices and the conjugated crossing.
Auxiliary elimination uses multiplication of the full blocks in their specified order, valid both at Hermitian matrices and in the free algebra.
It yields the same absolute determinant with unit modulus fixed pivot factors and the same normalization by \(m\).
The fixed bound on all generator norms outside vanishing and dyadically summable failure is proved as for the real fourth-moment arrays.
For the centered core the independent-copy symmetric difference has the whole-edge symmetry \(\xi\mapsto-\xi\), so any odd edge multiplicity in its even trace has zero expectation.
For all other walks the absolute mixed moment of a complex variable and its conjugate is at most \(\mathbb E|\xi|^2\,\|\xi\|_\infty^{s-2}\) at edge multiplicity \(s\ge2\).
Comparison to the even GOE walk sum in the [core proof](Yin_C_F0373_v5.md#core-norm) thus remains an upper bound.
The high-edge matching, largest raw coordinates and real diagonals require precisely the same fourth and second tails.
The [semialgebraic affine counts](Yin_C_F0195_v2.md#statement) already apply to these Hermitian laws and drifts.

For the right low space use the same graph as in the [real-input low-space proof](Yin_C_F0387_v1.md#slice-test).
For the left space use its adjoint graph, with \(\bar\lambda\) in place of \(\lambda\).
At level \(z=\omega\) or \(z=\bar\omega\), respectively, the normalized root \(w\) would satisfy a small residual for \(\Pi B w-z(A|_{\operatorname{ran}\Pi})^{-1}\Pi w\), where \(A=c_0+T,\ \Pi=\mathbf1_{|A|>\eta_0}\); at zero take \(\Pi=I\) and omit the inverse term.
Apply (1) directly to complex \(w,\Pi\) on \(U=(X,I,Z_\ell),\,V=(I,X,\alpha_\ell Z_\ell)^\mathsf T\), for which \(\Gamma(w)\ge\|w\|\).
The background right singular slices of \(\theta_0X+\sum\theta_\ell Z_\ell+bI\) have arbitrarily small fixed fractional rank at a sufficiently small fixed width by the same uniform free no-kernel and true rank concentration argument.
The indicator \(\Pi\), the slices and all sparse-coordinate alternative spaces are measurable before sampling the middle upper values.
The fixed nets and union for these two levels therefore give the punctured root lower bounds and full coefficient lower bounds on both of the respective true small frames.
For the outgoing physical adjoint the unit channel is conjugated and the same real coefficient matrices \(C_\nu\) occur, so the bounds concern the actual two sides.
All incoming planar supports are full and the two-side projected observations each have the same least fixed-dimensional bounds as before on a common good event.
The [two long principal products](Yin_C_F0387_v1.md#return) now apply verbatim with these independently verified left and right floors, giving both trimmed limits and the adjacent loss on the true terminal prefix under the stated fourth-moment schedule.

<a id="ordered"></a>
## Separate row and column sources on the original plane

Work at the true largest old gap \(r\le2H\) and its regular successor sites, with \(H=\lceil\log^2(N+3)\rceil,\ K=\lfloor N^{1/25}\rfloor\) as in the two products.
At any invertible old prefix let \(G\) be its actual inverse; at the initial gap use the inverse from the old top singular spaces.
The physical incoming \(g_{\nu,i}=x_{\nu,i}+iy_{\nu,i}\) and its reflected \(\bar g_{\nu,i}\) are from the same raw site.
In the *formal coefficient test* complexify the real two-dimensional support of that single entry.
There \(g=x+iy\) and \(\tilde g=x-iy\) are independent linear coordinates; prescribing either one with the other zero costs a fixed factor in coefficient norm.
The true sampling law is still one correlated real pair at that color and site.
The old-to-new physical block is \(\mathcal Z(g)\) and the reverse block \(\mathcal Z(\tilde g)^\mathsf T\), with the fixed real symmetric source matrices \(C_j\).

For each used original source \(j\), a row-only probe on a macroscopic panel and column-only probe on a different panel produce the ordered matched matrix \(\mathcal Z(\tilde g)^\mathsf T G\mathcal Z(g)\), with no swapped term.
On the free old operator, a complex linear functional on these matrices corresponds to the contraction in channel indices of \(C_j G C_j\), an affiliated scalar rational expression.
Consider the common annihilator modulo scalar expressions for all of the permitted pure-source matched kernels; complex-linear scalar relations here are tested on the full complex row and column panel vectors.
Each such functional annihilates the matrices \(h_j h_j^\mathsf T\) of the [simple commuting fibers](Yin_C_F0387_v1.md#fiber).
Indeed at any regular commuting tuple \(G\) is the inverse of the same symmetric scalar pencil, even when the physical noncommuting arrays at the prescribed level are not symmetric.
Multiply a scalar relation by its commuting denominator and take the simple zero in \(y\); its residue is the nonzero scalar adjugate multiple of that rank-one matrix.
Rational identities follow from faithful free-field evaluation, so this substitution is legitimate at nonsingular tuples before taking the limit.
No conjugate-center relation is required for these independently prescribed row and column modes.
Accordingly the complex span allowed by the annihilator contains the previous fixed target positive on the complement of the active \(u\) index and zero on this index, and the previous invertible full target, for every \(\omega\).
The explicit vectors are \(h_x=(d_x+y)e_0+e_u,\ h_y=xe_0+e_v+\sum\alpha_\ell\zeta_\ell e_{r_\ell},\ h_{z_\ell}=(d_\ell+\alpha_\ell y\zeta_\ell)e_0+e_{p_\ell}\) and, when present, \(h_t=-\lambda e_a/(c_0+t)\).
Taking \(t=1-c_0\), \((x,\zeta)=(x_0,0),(x_0+1,0),(x_0,e_\ell)\) with \(x_0=1+\sum|\alpha_\ell|\) supplies the complement by \(y,z_\ell,t\); one additional \(x\) square gives the full target.
These scalar calculations permit complex substitutions at nonreal \(\omega\); in each case the chosen \(y\) is the root of the original scalar determinant.

For the transfer to true old panels use [bounded rational-to-physical comparison](Yin_C_F0373_v23.md#zero-residues) in its complex-linear ordered form.
A nonscalar contraction of \(C_j G C_j\) has a nonzero corner between two distinct physical-panel projections free from the old semicircular tuple; truncate the affiliated expression in measure to obtain positive fractional rank above a fixed bound.
At a fixed positive singular regularization all bounded tests converge with those deterministic panels on the actual original Hermitian tuple: the bounded matched two-moment truncation uses the tree expansion, and then the original affine resolvent is recovered by the normalized Hilbert--Schmidt truncation error and fixed-height continuity.
This comparison uses the true input and its matrix adjoint, without a second tuple made from ordinary transpose.
Return from regularized inverse to the true old inverse or truncated top by removing an arbitrarily small fractional rank of small values and taking a sufficiently small norm error on the rest.
The fixed basis and compact dual suite, concentration by independent upper-row groups, and the \(O(H)\) gap omissions give the genuine lower singular surpluses in all the needed ordered corners.
At regular finite inputs each formal scalar relation holds exactly on disjoint site panels.
At the truncated initial inverse it fails by at most \(O(r)\) ranks, including singular original histories: approximate the admissible physical Hermitian inputs by generic Hermitian tuples with invertible pencil, keep the old singular gap and pass to the closed rank bound.
The existence of a scalar real tuple at which the determinant is nonzero ensures this invertible locus is dense.
There are finitely many exact relations in the fixed channel dimension and their exceptional rank ranges can first be removed.
A unit complex dual direction in the remaining quotient has a norm witness on the two actual source panels of some permitted pure color.
Multiplying the row-only probe by an arbitrary complex phase makes its real pairing with that direction positive at the same scale.
Finite-dimensional real convex duality (or complex absolutely convex duality) now represents each target as a bounded weighted sum of ordered actual unit-probe matrices.
These witnesses survive the specified \(o(N)\) real or complex linear constraints and punctures by the positive rank surpluses.

<a id="terminal"></a>
## Two true singular frames and whole physical input sites

Use an old singular decomposition with bottom right and left frames \(V_0,U_0\) and bottom diagonal \(D_r\); the initial top inverse is \(G=V_{\rm top}\Sigma_{\rm top}^{-1}U_{\rm top}^*\).
After the top determinant is divided out in modulus, the two old linear observations are \(U_0^*\mathcal Z(g)\) and \(\mathcal Z(\tilde g)^\mathsf T V_0\), each with factor \(N^{-1/2}\).
The new block is the true preobserved internal block minus \(N^{-1}\mathcal Z(\tilde g)^\mathsf T G\mathcal Z(g)\).
Thus the degree in each new raw group is at most \(2m\), with the factor \(N^{-ml}\) at simultaneous top degree for \(l=r\) new sites.

Use a pure \(x\) column-only early slot for the active \(u\) column of \(U_0^*\mathcal Z(g)\).
Its coefficient on each old vector is exactly that vector's root component.
For the active \(u\) row of the other observation use a separately allocated pure \(x\) row-only slot, with the right old root components.
Both punctured complex frames have a uniform root lower norm after removing up to \(\sqrt N\) whole sites.
Use Gram--Schmidt separately for the two active volumes, selecting unit probes in the respective supported complex directions; the resulting two determinants have moduli at least \(c^r\) each.
Reserve and reproduce the full lists of their observations on disjoint whole-site coordinate bases for each alternative by the maximum-volume procedure of the [original plane-supported early coefficients](Yin_C_F0362_v12.md#boxes).
Each chosen formal pure direction can be expanded into the two real components at its one selected site with bounded norm.
Expansions for different slots use disjoint whole sites, even when those two components in one raw site are dependent.

For each of \(m-1\) late pairs on an initial site use the row-only and column-only marked slots realizing the complementary target in ordered matched sums.
Impose that every unauthorized ordered quadratic between different pairs, or an early and a late slot, vanishes, and that all late-slot old linear observations vanish.
A row-only mode cannot pair with another row-only mode, nor a column-only mode with another column-only mode, in the top bordered determinant.
The dense witnesses survive all these \(O(HK)\) scalar constraints per slot, and sparsification preserves the exact ordered values and matched matrices.
All alternatives reserve \(O((HK)^2)<\sqrt N\) whole sites.
At \(D_r=0\) polarization therefore produces the product of the two active determinants, times the nonzero complementary determinants and fixed combinatorial factors.
Each restored bottom-diagonal use requires one additional early--early quadratic and costs at most \(N^C\max(1,s_{r+1}^{-1})\,s_r\), with all the other coefficient and combinatorial costs \(N^{C'H}\).
The same largest gap \(s_r<N^{-A_*H}s_{r+1}\) and sufficiently large fixed \(A_*\) absorb these terms.
At a regular site there are \(m\) ordered matched pairs for the full target and no active old slot.
The internal links revealed before the terminal enrichment do not occur at top degree.
The terminal parameter schedule and determinant product loss are therefore the [original ones](Yin_C_F0387_v1.md#return).

For each combination of alternatives the complexified sparse witnesses give an actual coefficient tensor on \(2m\) distinct sites per group with norm at least \(N^{-C H}\) on including the physical normalization, by expanding the bounded \((g,\tilde g)\) changes of variable in real component coordinates.
At each site actual raw-vector differences have positive definite real covariance, and at \(2m\) distinct sites they have uniformly integrable squared product norm.
The [two-copy whole-site contraction](Yin_C_F0363_v5.md#matching) at fixed degree thus reaches a fixed fraction of this coefficient size with constant probability.
Applying the [reverse column and fair-selector argument](Yin_C_F0376_v15.md#return) gives \(O(l)(K/(l+1))^{-1/2+o(1)}\) initial failure at width \(N^{-CH^2}\), and \(K^{-1/2+o(1)}\) per regular step at inverse-polynomial width.
Their totals tend to zero and are summable on all dyadic dimensions.
At zero, \(|\mathbb E\xi_T^2|<1\) from positive definite real covariance, so the scalar affine first factor has the [positive mirror-pair ordinary limit](Yin_C_F0186_v15.md#statement) on the same sizes as the other factor.
The original clipped upper bound and the exact physical and free determinant identities yield the asserted two probability modes and full-dimensional limsup at each prescribed center.

## Current assessment
[Selected decision](#decision-rectangular-planar-reviewed)

## Assessment history

### Decision rectangular-planar-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:05 |
| status | open |
| reason | A rectangle kills the true reflected occurrence on a macroscopic output space for every original upper support. Two independently marked plane-coordinate groups construct the ordered terminal for the multi-color product. Independent whole-proof review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original conditional bound and application](#statement) | All finite-variance Hermitian supports for the projection, finite-fourth plane supports for the ordinary determinant, at every prescribed point. |
| argument | [Conditional genuine rectangle](#argument) | Complex word coefficients, macroscopic complex singular range, true one-direction input and its real rank. |
| support | [Ordinary product and law](#planar-product) | Arbitrary fixed k and affine drift, all-size probability and whole-dyadic convergence, arbitrary coupling. |
| support | [Both actual low spaces](#native) | Adjoint fiber and both actual punctured frames on the native original law. |
| support | [Complex ordered old probes](#ordered) | Separated formal row and column modes, one free field, true physical panels, scalar residue and complementary target. |
| support | [Physical coefficients and original law](#terminal) | Left and right active volumes separately, whole-plane two-copy selection and shared-size conclusion. |
| dependency | [Real-input family](Yin_C_F0387_v1.md#statement) | Free column count, pencil and ordinary determinant, real source construction and terminal schedule. |
| dependency | [Original support projection](Yin_C_F0367_v7.md#support) | Real variance on supported lines and full planes, including the original two-term rectangle. |
| dependency | [Uniform affine counts](Yin_C_F0195_v2.md#statement) | Near-full complex Hermitian prefixes at power law heights. |
| dependency | [Even-walk comparison](Yin_C_F0373_v5.md#core-norm) | Upper bound after independent-copy whole-edge symmetrization. |
| dependency | [Old inverse rational corners](Yin_C_F0373_v23.md#zero-residues) | Distinct original panels, exact inverse and old top omissions. |
| dependency | [Whole-plane sparse exposures](Yin_C_F0362_v12.md#boxes) | Formal complexification of genuinely correlated raw real pairs and whole-site allocation. |
| dependency | [Original difference tensor](Yin_C_F0363_v5.md#matching) | Contraction on independent true planar upper entries. |
| dependency | [Reverse independent-column selection](Yin_C_F0376_v15.md#return) | Fixed group degree, original interval bounds and running histories. |
| dependency | [Scalar affine factor](Yin_C_F0186_v15.md#statement) | Positive mirror-pair covariance at the zero-point product. |
| dependency | [Original clipped upper bound](Yin_C_F0186_v4.md#statement) | Pathwise full-dimensional upper comparison. |

### Decision rectangular-planar-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:14 |
| status | proved |
| reason | The disjoint physical rectangles test a genuine complex Wigner edge without canceling its reflection. The subsequent ordered comparison treats the stated independent-factor planar products. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original conditional statement and scope](#statement) | General complex conditional test at its second-moment scope and the original multicolor applications under the stated planar and moment conditions. |
| argument | [Physical comparison](#rectangle) | General complex conditional test at its second-moment scope and the original multicolor applications under the stated planar and moment conditions. |
| support | [Independent product application](#planar-product) | Whole planar colors at their upper fourth moments and actual finite-variance diagonals, with the exact ordinary probability modes. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0390_v2.md#ordered-complex-rectangle) | General complex conditional test at its second-moment scope and the original multicolor applications under the stated planar and moment conditions. |
