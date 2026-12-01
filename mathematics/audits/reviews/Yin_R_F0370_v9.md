---
author: Yin
---

# Ordinary planar Brown limits for the two-power Wigner family

<a id="all-powers-terminal-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T19:53 UTC a separately assigned reviewer for Yin checked the [fixed ninth version](../../claims/Yin_C_F0362_v9.md#statement).
I independently reviewed the preceding one-short-power terminal proof and the [deterministic mixed-area obstruction](../../claims/Yin_C_F0377_v1.md#statement), but did not develop or receive the new many-site antidiagonal proof and did not consult its working draft or author explanations.
I find the stated ordinary local planar log convergence, weak Brown convergence and fixed positive marginal integrated bottom-log series supported for each fixed \(p,q\ge2\) and the original real two-moment law under any cross-size coupling.
The following reconstructs the new \(p\ge q\ge3\) initial comparison and its interfaces with the previously established trims, physical corners and terminal area argument.

### Original exterior and the two regular detectors

In the root and \(p-1\) auxiliary channels the new \(X\) increment gives \(Y\Delta X\), successive \(\Delta X\)'s and \(\Delta X Y^q\), using the one original column and its transpose.
Orthogonality to all site normals forces support on \(J\), with first left channel orthogonal to \(V\) and first right channel orthogonal to \(W=(Y^q)_{JI}\).
This kills the \(VU^\mathsf T\) and \(UW^\mathsf T\) contributions and leaves the stated compressed scalar old matrix plus \(X_0^p((Y^q)_{JJ}-Y_0^q)\).
For the inner augmentation, iterating the old \(J\)-row of \(Y\) gives \((Y^i)_{JJ}f=Y_0^if+\sum_{j=1}^{i-1}Y_0^{i-1-j}Vs_j\) with \(s_j=(Y^j)_{IJ}f\).
The \(I\)-row gives exactly the submitted recursion for \(s_i\) after inserting \(z_j=Vs_j\).
Hence its last, sign-reversed constraint is \(-W^\mathsf Tf\); the top is the previous scalar correction plus \(V\lambda\).
The identity pivots introduce no determinant modulus.
The two full-rank borders then give the product of \(\operatorname{vol}(V),\operatorname{vol}(W)\) with the desired oblique exterior determinant.

For \(W\) I checked the separate recurrence \(W=\sum_{a=0}^{q-1}Y_0^aV H_{q-1-a}\), including the top coefficient \(H_0=I\).
For a unit real coefficient array the sum of squares of its scalar polynomials is uniformly positive on one of finitely many fixed intervals by Vandermonde inversion and a derivative bound independent of \(k\).
After freezing \(Y_0\) the stacked independent raw columns therefore give a linear map with order \(n\) singular values at least \(c/\sqrt N\), since the map times its transpose is \(N^{-1}\sum_j f_j(Y_0)^2\).
The finite-variance projection bound, the \(O_q(k\log N)=o(n)\) net entropy, and the separately paid polynomial norm guard prove the rectangular floor.
Only after this uniform floor is proved does one insert the \(V\)-dependent coefficients \(H_j\).
The real operator's bound extends unchanged to complex input vectors.

Elimination of the old scalar top and the old auxiliary identities yields \(Y_0^{i-1}M^{-1}B Y_0^{q-1-j}-\mathbf1_{j\le i-2}Y_0^{i-2-j}\) and \(Y_0^{i-1}M^{-1}\) in the \(\lambda\)-column.
In particular the identity-channel contribution has the minus sign from the two negative \(z_j\) couplings and the Schur subtraction.
For one-site polarization the ordinary transpose symmetrization is correct; cross-site polarizations may use both ordered unsymmetrized kernels.
Removing a scalar bottom frame from the old inverse or inserting previous site rows and columns causes the indicated \(O_{p,q}(k)\) rank changes.
The bounded approximants in the [finite-corner transfer](../../claims/Yin_C_F0351_v8.md#ratios) account also for the fixed polynomial terms.
The nonscalar joint basis of real and imaginary transpose-symmetrized kernels on two distinct deterministic panels has bounded approximants with a uniform lower singular count on each compact patch after these rank changes.
The fixed finite additions and later sublinear deletion budgets fit within a fixed positive fraction of that count.

For \(p>q\) the Laurent change to \(t=xy\) gives \(x^{p-q}=(w-1-t)/t^q\), with simple zero at \(t=w-1\), so Eisenstein proves irreducibility (including the linear-in-\(x\) case).
The original polynomial is primitive in both variables, and its degrees \(q,p\) show \(y\notin\mathbb C(x)\) and \(x\notin\mathbb C(y)\).
The outer residue lists and inner residue lists in the Claim are each linearly independent: a nonzero outer relation with \(y^q\) forces \(y\) rational in \(x\), and a corresponding inner relation with \(x^p\) forces \(x\) rational in \(y\).
At \(p=q\) the lists give distinct Laurent powers on a nonzero smooth branch \(xy=t\).
For either orientation the two evaluation determinants are simultaneously nonzero somewhere on the relevant product curve.
The scaled residues there give an invertible matrix at the chosen node while other nodes, conjugates and scalar identities have zero residues.
This gives a regular-step detector without requiring independent per-entry kernels.
All fixed-polynomial terms remain in the physical corner tests.

### Punctures and the special complementary antidiagonals

At each nonreal scalar near-vector, rounding a normalized test polynomial of degree at most \(q-1\) (right) or \(p\) (left) to the \(N^{-40D}\) mesh costs \(o(N^{-30D})\).
The low spectral subspace for the rounded polynomial has rank \(O_{p,q}(n/\log^2 N)\).
Its complementary inverse costs at most \(N^{4D}\), and its image of the erased coordinate subspace accounts for all possible lost directions with an \(O(N^{-26D})\) error.
The unit net and support entropy are \(o(n)\).
The conditional rectangle tests use the still independent opposite color, with width \(c\|Y_0^qf_0\|\) or \(c\|X_0^pf_0\|\), preserved by the norm and residual exponents.
All mesh, support and shift unions are made before charging the original full norm exception.
Thus the pure observation norm bound persists after all erasures used in the coefficient construction.

For \(s=1,2\), the actual early column and row observations, as formal polynomials in the *same* raw column, are complex-linear after using a transpose for the appropriate row observations, while conjugations of old frame coefficients stay fixed.
Normalized complex output and input tests reduce to precisely a normalized near-vector and a normalized combination of the selected pure powers.
A standard circular Gaussian on the allowed physical coordinates then yields covariance at least \(N^{-60D}I\) for each fixed input direction.
The exponent \(2s\) in its centered small-ball bound exceeds the projective-net exponent \(2s-2\).
A polynomial norm guard for the formal observation and sufficiently small inverse-power radius give both left and right floors for one common bounded formal vector, by a union bound.
The subsequent argument uses only the deterministic coefficients these formal probes reveal.

The spare direction for \(s=2\) uses the \(x^p y^k\) columns with \(j+k=q\).
There are precisely \(q-2\) entries between the unused rows \(2,\ldots,q-1\) and unused columns \(k=1,\ldots,q-2\); the \(1\) and \(x^p\) columns and the first two pure rows stay active.
For \(s=1\) the condition \(j+k=q-1\) gives all \(q-1\) entries between the unused rows and all the \(x^py^k\) columns.
In the irreducible case any linear relation on residues is a sum \(A(y)+x^p B(y)\), so each coefficient of \(B\) vanishes independently.
For equal powers, \(j+k=q-1\) gives the distinctive Laurent exponent \(-1\), whereas \(j+k=q\) has exponent zero shared with a pure constant.
On two distinct simple roots of \(t^q+t=w-1\), the coefficients \(t^q\) are different, so subtracting the two constant-mode equations isolates the indicated antidiagonal.
The excluded branch collisions and critical levels are planar null.
I checked the real detector step: if a complex coefficient vector maps to the real \(H_s\) at the node and zero in its conjugate coordinates, the conjugated vector maps to zero at the node and \(H_s\) at the conjugate, so their sum is real and gives the required real-and-imaginary observations.
No deterministic control of the obstructed full mixed linear wedge is inferred.

### Simultaneous disjoint boxes and original independent columns

At a positive gap all selected \(r\) bottom values belong to the scalar block, below one.
The old identities and scalar top can be eliminated, with a single bounded-by-\(\max(1,t_{r+1}^{-1})\) inverse, leaving an \((r+ql)\)-dimensional determinant and prefactor \(p_{n-r}(M)\), \(l=\lceil r/2\rceil\).
The multidegree in each site is at most \(2q\), counting the \(q\) new rows and \(q\) new columns of the original affine matrix.
Its simultaneously highest multidegree is unaffected by the internal fixed corner and costs \(N^{-ql}\) in passing from formal raw coordinates to the physical columns.
For \(s_j=2\) or the last odd \(s_j=1\), \(\sum s_j=r\), as required for the bottom rows and columns to be filled.

At each alternative the successive maximum-volume bases span the entire current image of \((L_j,R_j)\) over the complex formal coordinates.
Each contains at most \(2qr\) coordinates.
A vector supported on the final common complement has image in every previously reserved span for that site; Cramer's rule bounds its representation coefficients by its original \(\ell^1\) norm.
The \(O_q(h^2K)\) early coordinates are within the pure puncture budget.
The common witness at each site grows both projected active volumes against the previous same-side active directions, so its early linear observations can be copied to each of the \(2s_j\) disjoint early slots for all alternatives.
This gives the same two \(r\)-by-\(r\) active determinants regardless of which alternatives are chosen.

At each late matched pair, linear constraints remove all bottom observations, both orientations of the mixed kernels with every earlier early or late vector, and the physical ranks needed for the bounded same-site quadratic approximants.
The constraints involving complex early probes are split into real and imaginary parts on real late panels.
The \(O_q(hK)\) such linear constraints per panel, all deleted coordinates and rank errors leave the projected positive-fraction corner count intact.
The support function of the balanced convex hull of its real evaluation vectors is the supremum of the corresponding bilinear form on allowed real unit pairs; each real unit basis combination still has a uniform operator lower bound.
This hull therefore contains a fixed ball, and a bounded finite combination of matched evaluations realizes the required \(H_{s_j}\) in these same actual quadratic entries.
Free choices of the two members from different terms of that representation are unnecessary.
Sparse replacement of the first member preserves its complete finite measurement list, including its values with the current second member; replacement of the second uses the newly sparse first.
Thus all previous zeros and actual same-site matrix values survive, without preserving all of the rank-error projection constraints themselves.
The two disjoint panels and subsequent removal of earlier supports cost \(O_q((hK)^2)=o(n/\log^2 N)\) coordinates in all, since \(K=\lfloor n^{1/4}\rfloor\).

I expanded the simultaneously highest polarization at zero bottom block.
There are exactly \(2r\) early linear slots; every one must be used because the late linear observations vanish.
The remaining slots pair only with their designated partners.
Upon summing over each matched representation, its matrix is the nonsingular antidiagonal on precisely the inactive directions, so no unwanted mixed early column can displace an active one.
The coefficient is the two active determinants times the complementary antidiagonal determinants, with an overall sign and nonzero fixed-per-site factorial multiplicities from the equal linear observations and matched matrices.
Its modulus is at least \(N^{-C l}\).
Restoring \(a\ge1\) bottom entries eliminates \(2a\) linear occurrences and forces exactly \(a\) early--early quadratic factors; an early--late or unmatched late pair is zero.
The possibly large old inverse therefore costs at most \(\max(1,t_{r+1}^{-1})^a\), paired with \(t_r^a\), instead of an unpaired inverse norm on all late factors.
All remaining products of the sparse norms, representation weights and \(O(h)\)-order determinant permutations cost at most \(N^{C'h}\); for the permutations \(\log(h!)=O(h\log h)\).
The selected \(N^{-Ah}\) ratio with fixed large \(A\) controls all these errors.
Disjoint support within each site detects only squarefree top monomials; the bounded representation sums and \(\ell^1\) norms, together with the original \(N^{-ql}\), prove the needed product of boxes at threshold \(N^{-C h}\).

For the reverse evaluation, a good child supplies a distinct-site-coordinate monomial of degree \(2q\) with parent coefficient vector of Euclidean norm at least \(c\lambda_i\).
At least \(K/(l+1)\) good children give that many disjoint such monomials at the current site.
Uniform spherical second and fourth moments select one real linear functional retaining a constant fraction at threshold \(c\lambda_i/\sqrt{D_0}\), with \(D_0\le2n^{2ql}+2\).
This choice depends only on the already observed later sites and box indices.
On applying it the actual polynomial is real of degree at most \(2q\).
The two original copies and fair selectors preserve a fixed fraction of separated top coefficients in a disjoint matching, and the inspected real-sign interval theorem gives failure \((K/(l+1))^{-1/2+o(1)}\); the other lower coefficients are arbitrary.
If the parent maximum were below \(c_0\lambda_i/D_0\) then its selected real evaluation would be within the forbidden interval by Cauchy--Schwarz.
Averaging over uniform boxes, too few good children costs at most \((1-1/(l+1))^{-1}\epsilon_i\), and this factor iterated \(l\) times is at most \(e\).
Thus the single full group failure is \(n^{-1/8+o(1)}\) while the final threshold is \(N^{-C h^2}\), since \(\log D_0=O_q(h\log N)\).
This step takes no union over all full box choices and does not replace any reflected raw coordinate by an independent one.

### Success on a group and the planar limit

For a fixed node and old guards, the 40 initial group events use only disjoint original \(Y_{Ji}\) columns after fixing \(X_0,Y_0,D\); the index \(r\) came from the common old block.
All failing costs \(n^{-5+o(1)}\), with separate old errors, and \(r=0\) needs no such sampling.
The gaps beyond the selected one give the stated \(O(h^3\log N)\) cost and adjacent factor.
Each of the predetermined full orders tests subsequent \(q\)-direction regular ratios without conditioning on winning a comparison, and only at regular incoming determinants after that node's specified start.
The \(2q\) panels are independent before the current original-column draw, and the highest-degree multiplier is \(N^{-q}\).
At \(2^{2q+2}\) separated nodes the joint exponent leaves \(n^{-2}\) after summing powers of the polylogarithmic \(k\).
The finite union over orders and the separate integrated all-fail bound are summable for positive bad-area deviations.
The two true volumes are divided only when joining the inner determinant to the initial outer exterior, at logarithmic cost \(O_{p,q}(k\log N)\).

The second filtration exposes all \(Y,X_{JJ},X_{II}\) before the actual cross columns \(X_{Ji}\).
The outer directional floors \(cN^{-2}\) and \(cN^{-2q}\) follow from \(V,W\) and their polynomial norms, also after minimizing over future normals.
The corresponding two normal volumes and the physical normalization give the multiplier \(cN^{-(2q+3)(p+1)}\).
I read the outer inverse as a block column in the stated order, with blocks \(X_0^{p-j}Y_0^q\) for the backward root path and upper auxiliary inverse entries \(-X_0^{b-a}\).
The regular joint detector, its nonscalar polynomial kernels, \(O_{p,q}(k)\) rank discrepancies and the \(2(p+1)\) actual independent panels again give a summable assignment cost at \(2^{2(p+1)+2}\) nodes.
The two filtrations are joined only by the determinant identity and their separate bad-area bounds.

On each compact, after division by \(N\) the deterministic losses vanish; the old and full principal trims and the weighted adjacent factor have the independently established local \(L^1\) limits.
The bad sets include the reflected patches, thin real strip and negligible collision and rank loci.
On their small area the negative parts of the ordinary monic logarithm and Brown potential have bounded disk \(L^2\) norms; the upper retained log supplies the complementary side.
This gives the stated ordinary local \(L^1\) convergence in each coupling.
Distributional Laplacians and unit limiting mass give weak Brown convergence on one event.
The integrated bottom negative logs then vanish almost surely up to \(O_{p,q}(h_N\log N/N)\) of positive omitted contributions.
Applying this in the independent-size coupling yields the stated marginal series by the second Borel--Cantelli lemma.
Ordinary transpose at the unchanged \(w\) exchanges the two colors without changing their admissible marginal laws, and identical shifted finite singular laws identify the free potentials by the fixed Hermitized weak law.
No uniform-in-the-powers statement, prescribed-point ordinary log or complex Wigner extension has been inferred.
I did not re-audit the external sign-matching theorem or reproduce the prior fixed area and principal-trim results from their original sources.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#all-powers-terminal-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#all-powers-terminal-whole-proof) | [Two-power family](../../claims/Yin_C_F0362_v9.md#statement) | All fixed powers, real two-moment original laws and all convergence, series and coupling quantifiers. |
| [Whole-proof finding](#all-powers-terminal-whole-proof) | [Original exterior and augmentation](../../claims/Yin_C_F0362_v9.md#argument) | Exact recurrence, signs, identity channels, exterior determinant and true upper columns. |
| [Whole-proof finding](#all-powers-terminal-whole-proof) | [Normals and regular detectors](../../claims/Yin_C_F0362_v9.md#many-power-normals) | Rectangular floor for \(Y^q\), irreducibility and simultaneous evaluation lists. |
| [Whole-proof finding](#all-powers-terminal-whole-proof) | [Physical kernels](../../claims/Yin_C_F0362_v9.md#physical-kernels) | Polynomial corrections, transposes, unsymmetrized mixed probes, rank and finite corner transfer. |
| [Whole-proof finding](#all-powers-terminal-whole-proof) | [Punctured directions](../../claims/Yin_C_F0362_v9.md#punctures) | Deleted supports, frozen opposite-color rectangles and a shared complex formal probe. |
| [Whole-proof finding](#all-powers-terminal-whole-proof) | [Complementary matrices](../../claims/Yin_C_F0362_v9.md#many-power-spare-corners) | Both antidiagonals, two branches at equal powers, conjugate separation and real-image repair. |
| [Whole-proof finding](#all-powers-terminal-whole-proof) | [Many-site boxes](../../claims/Yin_C_F0362_v9.md#many-power-boxes) | Full observations, measured sparse replacements, matched pair expansion, bottom perturbation and squarefree coefficients. |
| [Whole-proof finding](#all-powers-terminal-whole-proof) | [Original-column return](../../claims/Yin_C_F0362_v9.md#many-power-original-return) | Reverse exposure, functional selection, bad-fraction recursion and dimension-dependent threshold. |
| [Whole-proof finding](#all-powers-terminal-whole-proof) | [Fixed orders](../../claims/Yin_C_F0362_v9.md#regular) | Conditional independence, 40 orders, separate original outer filtration, area and normal costs. |
| [Whole-proof finding](#all-powers-terminal-whole-proof) | [Ordinary limits](../../claims/Yin_C_F0362_v9.md#limits) | Bad-area control, local \(L^1\), Laplacians, marginal series and transpose. |
| [Whole-proof finding](#all-powers-terminal-whole-proof) | [Principal trims](../../claims/Yin_C_F0367_v4.md#statement) | Original whole and near-full matrices, both retained logs and adjacent loss. |
| [Whole-proof finding](#all-powers-terminal-whole-proof) | [Finite corners](../../claims/Yin_C_F0351_v8.md#ratios) | Finite-variance original inputs and bounded approximants with prescribed small fractional rank errors. |
| [Whole-proof finding](#all-powers-terminal-whole-proof) | [Joint polarization](../../claims/Yin_C_F0363_v4.md#polarization) | Real coefficient image, genuine products of current panels and chronological bounds. |
| [Whole-proof finding](#all-powers-terminal-whole-proof) | [Previously reviewed one-short-power theorem](../../claims/Yin_C_F0362_v8.md#statement) | Full result for \(\min(p,q)=2\) and the outer scalar-exterior interface. |
| [Whole-proof finding](#all-powers-terminal-whole-proof) | [Sign matching](../literature/MNV16/Yin_U001.md#mnv16-u001) | Degree \(2q\) sign-polynomial interval bound after original independent endpoint sampling. |
