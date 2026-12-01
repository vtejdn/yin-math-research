---
author: Yin
---

# Ordinary planar determinant limit for the quartic with two repeated Wigner colors

<a id="quartic-terminal-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T18:42 UTC a separately assigned reviewer for Yin checked the [fixed terminal theorem](../../claims/Yin_C_F0362_v7.md#statement) for \(P=1+x^2y^2+yx\).
I independently reviewed the [two principal trims](Yin_R_F0375_v3.md#quartic-trims-whole-proof) and had read the pre-existing fixed augmented exterior identity cited by that input.
I did not develop this terminal proof, consult its working draft, or receive its development discussion, author explanations or a previous verdict on this terminal version.
I checked the new starting-group comparison and the return to the physical determinant directly rather than accepting a terminal result for a different polynomial.
I find the stated all-dimension almost-sure planar limit and the marginal bottom-log series supported for the two specified real finite-variance Wigner inputs.

### Directional estimates after coordinate deletion

A unit left or right near-vector of the old scalar matrix has a real or imaginary component of norm at least \(1/\sqrt2\).
Testing the normalized component with the real polynomial \((P-w)(P-\bar w)\), or its transpose, amplifies the \(N^{-20}\) residual by at most \(O(N^8)\).
Its fixed highest-degree word is nonzero.
The old sparse-vector theorem therefore gives the stated polylogarithmic lower mass after deletion of \(b_N+O(1)\) coordinates, where \(b_N=\lfloor n/\log^2N\rfloor\).

The punctured left bound for \(B=X^2\) uses the independent \(Y\) rectangles from the fixed trim proof.
For \(B=Y\) on the right, fixing \(Y\) leaves the different color \(X\) free.
Its quadratic term is \(X^2Y^2f\), and output projection to the last panel removes the reflected reverse path in the two-rectangle difference.
For a right near-vector at nonreal \(w\), the numerical-range inequality \( |\operatorname{Im}\langle f,P f\rangle|\le K^2\|Y^2f\|+K\sqrt{\|Y^2f\|}\) gives \(\|Y^2 f\|\ge cN^{-4}\); on the left the same test uses \(\|X^2 f\|\).
These bounds are required only on the overall polynomial norm guard, which is not imposed on the independent test rectangles.

A violation of the punctured direction bound requires \(|\lambda|\le N^5\) by the lower mass outside the deleted set and \(\|B\|\le N^4\).
The mesh-rounded spectral projection and the image of the deleted coordinate space under the inverse on its orthogonal complement account for the whole candidate vector up to \(2N^{-30}\delta^{-2}\).
This space depends only on the conditioned color, deleted set and center.
The real-center count for \(Y\), or the two real windows for \(X^2\), gives slice rank \(O(n/\log^2 N)\).
Adding the erased coordinates, taking the \(N^{-20}\)-net, summing over the \(N^{-40}\) center mesh, and summing over all subsets of at most \(b_N+O(1)\) coordinates still gives \(\exp(o(n))\) tests.
Their forced residual is \(O(N^{-12})\), smaller than the applicable width \(cN^{-5}\), also on the adjoint branch after rounding.
This proves the required uniform punctured gap at each prescribed node on compact nonreal sets, with old exceptions summable under the original laws.

For a two-dimensional tested subspace, the symmetric physical coefficient matrix \(A\) of the area has rank at most four.
Deleting the four largest diagonal entries costs no more in its remaining diagonal Frobenius norm than the original off-diagonal Frobenius norm, by approximation of the diagonal by this rank-four matrix.
The two surviving row functionals form a matrix \(U\) of least singular value at least \(\kappa\) by sparse exclusion for all complex combinations in that subspace.
With \(S\) its right inverse and \(W\) the corresponding \(B\)-transformed rows, polarization against \(Se_1,Se_2\) bounds \(W\) on \(\ker U\) by \(C\epsilon/\kappa\).
Testing \(\det(c,WSc)\) at \(e_1,e_2,e_1+e_2\) bounds \(WS-\lambda I\) by \(C\epsilon/\kappa^2\).
The resulting estimate on \(W-\lambda U\) contradicts the punctured bound unless the original off-diagonal Frobenius norm is at least \(c\kappa^2 N^{-30}\).
This gives a large off-diagonal coefficient on every permitted complement, so greedy endpoint deletion produces order \(n/\log^2N\) disjoint coefficients.
The argument controls the modulus for the conjugated left-frame rows as well, since the sampled vector and \(B\) are real.

### Original draws and the parity of the initial gap

For each degree \(d=2,4\), take a common real or imaginary component for at least half the disjoint top monomials and represent every original independent raw entry by independent endpoint copies and a fair selector.
A fixed positive fraction of the disjoint \(d\)-sets have every half-difference bounded away from zero except with exponentially small failure.
After reduction by the sign square relations, the coefficient on a surviving \(d\)-set has no contribution from terms of lower degree or terms with repeated indices.
After rescaling, the second inequality in the [inspected Theorem 1.6 of Meka, Nguyen and Vu](../literature/MNV16/Yin_U001.md#matching-rank) thus gives \(n^{-1/2+o(1)}\) at the claimed inverse-polynomial scale, uniformly in the lower coefficients.
This uses the real multilinear fair-sign theorem after conditioning; the original strict upper law itself may be discrete, continuous, asymmetric or unbounded with finite variance.

In the augmented principal matrix \(Z_S\) the two physical columns and rows of the next \(Y\)-column are respectively \([Bg,g]\) and \([-g^{\mathsf T};g^{\mathsf T}Y_0]\); the omitted diagonal block \(D\) is already known.
At each complete site of the first \(\lfloor r/2\rfloor\), both chosen two-dimensional frame projections can be taken perpendicular to previously revealed columns on their own side.
A union bound gives both areas at the required \(N^{-C}\) scale including the normalization \(1/N\).
The Gram--Schmidt products and polynomial upper bounds give the projected least singular bounds \(N^{-Ch}\).
No independence between those left and right tests is used.

Setting the last \(r\) old singular values to zero leaves an exact product of the leading old singular values and the two volumes on the complementary spaces.
For even \(r\) both bottom-to-border maps are square and nonsingular.
For odd \(r\) they each miss exactly one dimension in their old bottom frame; solving the top and bottom equations leaves precisely the two stated physical null lines.
On their complements one first solves the injective \(L_b\) block, then the top \(T\) block, then the surjective \(R_b\) block in its complementary coordinates.
There is just one \(T^{-1}\) and the inverse bound is \(N^{Ch}(1+t_{r+1}^{-1})\).
Perturbation by the true bottom block of norm \(t_r\) changes the product of those positive singular values by a factor at least \(1/2\), since even \(O(n+2k)\) individual relative errors of size \(N^{-(A-C)h}\) are negligible.
On the odd branch \(s'_1\le t_r\), the next singular value obeys the corresponding reciprocal bound, and the two true lowest vectors remain within \(O(N^{-(A-C)h})\) of the old physical lines up to phases.

### The odd final site

Schur elimination off the lowest singular pair in the enlarged matrix gives the normalized homogeneous degree-four term \(s'_1\det Q-x\operatorname{adj}(Q)y\), with the factor \(N^{-2}\) in raw coordinates.
The inverse on the complementary singular space has a rank-one residual; the old principal matrix padded by identity differs from the enlarged one by rank \(O(k)\).
At regular old nodes this proves the required \(O(k)\) physical kernel comparison without inverting the lowest enlarged singular value.
At the commuting specialization \(xy=t,\ t^2+t+1=w\), the four old kernel residues after clearing their common derivative are \(-x^2,-1,tx,t/x\).
For a nonreal node \(t(2t+1)\ne0\); the four monomials are independent and the other distinct nodes and their conjugates have no pole there.
This gives the joint kernel basis modulo scalars, and the bounded corner-approximation and rank slack apply on distinct physical panels at their original finite-second-moment scope.

The symmetric product of the two residual physical lines has rank at most two and Frobenius norm bounded below on all allowed punctures.
Deleting its two largest diagonal entries therefore leaves an off-diagonal pair \(i,j\) of size at least \(c\kappa^2/n\).
In the polarization in \(e_i,e_j,c,d\), the two late unit vectors can be chosen real in two other distinct panels.
The linear functionals \(x,y\), all the early-to-late mixed \(Q\) entries, the forbidden coordinate axes and the low-rank error ranges can be removed within the available corner rank.
The second term then contains only the linear functional on \(Q(c,d)\) from early \(x,y\).
In the coefficient multiplying the adjugate entry pairing \(x_2,y_1\) its modulus contains the chosen symmetric component \(|\bar u'_i v'_j+\bar u'_jv'_i|\).
Using the real part on the joint real/imaginary kernel family preserves the required coefficient norm.
Its corner still has singular values above \(c\kappa^2/n\) after the constraints, allowing the prescribed late vectors to be chosen.
For the first term only the early-early and late-late pairing remains.
The former costs \(N^C/s'_2\), while the latter is bounded by the bounded approximants because the error ranges were removed.
Hence \(N^Cs'_1/s'_2\) controls all contamination; the old gap dominates this error.
There is no use of a bound on \(s'_1/(s'_2)^2\).
Expansion against the disjoint late supports loses at most \(n\), giving a normalized squarefree coefficient of size \(c\kappa^2/(n^2N^2)\).
The proof survives repeated deletion up to the allowed budget and gives a genuine degree-four matching for the actual last column.
The phase and the product used for normalization are fixed before that draw.

### Ordering, final exterior and laws of the panels

The selected \(r\le2h_n\) is determined from the old matrix at the node.
Each starting comparison uses at most \(\lceil r/2\rceil\le h_N\) columns, so the eight fixed initial groups are disjoint.
Conditional on the old principal data and \(D\), their fresh \(Y\) columns are independent and each group costs \(n^{-1/2+o(1)}\), with the polynomial raw norm exceptions paid separately or within the groups.
Their all-failure bound \(n^{-4+o(1)}\) is summable; the old corner and punctured-direction exceptions are common and are not raised to the eighth power.
The remaining singular-value ratios after the last large gap cost \(O(h^3\log N)\) before normalization.
The proof of subsequent success is carried out for each of the eight entire deterministic orders, without conditioning on a successful group.
At a regular \(Y\)-augmentation, the four independent panels acting on the two-dimensional Schur ratio give exponent \(d/32\) at \(d\) assigned nodes through the four-kernel joint test.
The \(64\)-node chronological assignment costs \(O(k^{64}n^{-2})\) on a compact patch.
A first outgoing zero following a good start counts as an ordinary failed transition.
The area passage and a finite union of the eight original-law orders permit the eventual order to be selected after all these estimates; a failed trial never changes the law of any future column.

Eliminating the identity block of \(Z_I\) yields the top-left \(M+BV V^{\mathsf T}\), the top-right \(V\), and lower-left \(V^{\mathsf T}Y_0+D V^{\mathsf T}=W^{\mathsf T}\).
The determinant modulus is thus the left and right column volumes times the corrected oblique compression, rather than a compression of \(M\) alone.
The rectangular original-law bound gives the \(V\) floor.
For \(W\), projection off \(\operatorname{ran}V\) gives the independent old \(Y_0\) rectangle test on that range; its macroscopic covariance lower bound survives removing the diagonal correction and the \(k=o(n)\) output dimensions.
The net costs \(O(k\log N)=o(n)\).
The [fixed augmented-exterior identity and rectangular checks](../../ledger/Yin_L_F0070_v1.md#quartic) have precisely these inputs and the two volume upper bounds are polynomial per site.

In the separate physical restoration filtration, all \(Y,X_{JJ},X_{II}\) precede the \(X_{Ji}\) draws.
Expanding the increment of \(K_w\) gives the displayed \(F_L,F_R\) map; the future left and right normals kill every still-unrevealed cross increment.
The resulting compression has the same corrected scalar block controlled by \(Z_I\).
The \(V,W\) floors and the polynomial norm bounds on \(Y,Y^2\) give current three-volume product at least \(cN^{-18}\), and normalizing the raw \(X\)-column gives another \(N^{-3}\) in the leading coefficient.
The inverse of the uncompressed old pencil has the bottom-right polynomial term \(-I\).
The three row and column residue evaluations on \(xy=t\) span by the respective powers \(0,1,2\) and \(1,0,-1\) at three nonzero distinct values of \(y\).
Their two invertible evaluation arrays give an invertible node-supported matrix on summing the derivative-normalized residues.
The six true panels are independent before any guard on the current column is imposed.
The rank comparison, generically compact joint-basis patches and projected two-panel tests therefore give the conditional exponent \(d/128\), with \(256\) prescribed nodes and a summable chronological cost.
The two filtrations are combined by their separate bad-area estimates; independence between these whole filtrations is unnecessary.

After division by \(N\) the deterministic log costs vanish.
The applicable old and full principal trims and the adjacent loss are exactly those of the independently reviewed quartic theorem on the original blocks and at the original normalization.
Disk \(L^2\) control of the negative parts of the monic and Brown logarithms, together with the upper trim, handles the parameters of vanishing bad area.
The local planar limit gives convergence of the distributional Laplacians and then weak convergence since the limiting Brown measure has full mass.
The independent-size coupling and second Borel--Cantelli applied to the integrated bottom loss give the stated summability of its fixed positive marginal deviations.
The argument establishes no prescribed-point ordinary determinant limit and makes no conclusion for general complex Hermitian input laws.

The exact external antichain-rank inequality was used from its inspected statement at degree two or four; its original source proof and other previously established external inputs were not re-audited.
The remaining algebraic and probabilistic interfaces above were checked on the actual polynomial and actual laws.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#quartic-terminal-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#quartic-terminal-whole-proof) | [Quartic Brown limit](../../claims/Yin_C_F0362_v7.md#statement) | All stated convergence, marginal probabilities, admissible real laws and cross-size couplings. |
| [Whole-proof finding](#quartic-terminal-whole-proof) | [Original principal block](../../claims/Yin_C_F0362_v7.md#old) | Complete terminal comparison at the input-restricted old matrix and its two physical observations. |
| [Whole-proof finding](#quartic-terminal-whole-proof) | [Punctured directions](../../claims/Yin_C_F0362_v7.md#quartic-punctured-direction) | Real two-rectangle tests in the correct free color, arbitrary complex center, growing deletion sets and slice entropy. |
| [Whole-proof finding](#quartic-terminal-whole-proof) | [Common-pair coefficients](../../claims/Yin_C_F0362_v7.md#quartic-common-pair) | Rank-four diagonal removal, right inverse, polarization and the coefficient bound on every admissible complement. |
| [Whole-proof finding](#quartic-terminal-whole-proof) | [Disjoint coefficients](../../claims/Yin_C_F0362_v7.md#quartic-screening) | Two original copies, real sign selector, squarefree top-degree rank and conditional complete-site areas. |
| [Whole-proof finding](#quartic-terminal-whole-proof) | [Even gap and odd residual space](../../claims/Yin_C_F0362_v7.md#quartic-gap) | Pseudodeterminant, SVD perturbation, one inverse loss and the true degree-four Schur coefficient. |
| [Whole-proof finding](#quartic-terminal-whole-proof) | [Odd final column](../../claims/Yin_C_F0362_v7.md#quartic-odd-matching) | Early symmetric pair, late real corners, rank corrections, error \(s'_1/s'_2\) and disjoint four-site coefficients. |
| [Whole-proof finding](#quartic-terminal-whole-proof) | [Orders and original-law restoration](../../claims/Yin_C_F0362_v7.md#quartic-orders) | Independent initial paths, unconditioned continuation for each order, corrected oblique exterior, and four- and six-panel integration. |
| [Whole-proof finding](#quartic-terminal-whole-proof) | [Quartic principal trims](../../claims/Yin_C_F0367_v3.md#statement) | Same polynomial, normalization, entry laws, near-full original minors and disc-integrated adjacent loss. |
| [Whole-proof finding](#quartic-terminal-whole-proof) | [MNV16 theorem](../literature/MNV16/Yin_U001.md#mnv16-u001) | Degree and matching-rank thresholds for a real multilinear polynomial on independent fair signs. |
| [Whole-proof finding](#quartic-terminal-whole-proof) | [Augmented determinant formula](../../ledger/Yin_L_F0070_v1.md#quartic) | The \(BV V^{\mathsf T}\) correction, two distinct exterior spaces, normal volumes and rectangular estimates. |
| [Whole-proof finding](#quartic-terminal-whole-proof) | [General real-law two-copy representation](../../claims/Yin_C_F0194_v3.md#two-copy-matching) | Conditional coefficient survival and original-law transfer after threshold scaling. |
| [Whole-proof finding](#quartic-terminal-whole-proof) | [Sparse polynomial vectors](../../claims/Yin_C_F0186_v42.md#word-spread) | Fixed degree-eight polynomial in the true minor, including growing punctures. |
| [Whole-proof finding](#quartic-terminal-whole-proof) | [Rational kernel patches](../../claims/Yin_C_F0363_v4.md#patches) | Full real/imaginary joint basis, compactness and physical-corner rank slack. |
| [Whole-proof finding](#quartic-terminal-whole-proof) | [Actual product resampling](../../claims/Yin_C_F0363_v3.md#statement) | Four or six deterministic panels in the appropriate fresh color conditional on the correct history. |
| [Whole-proof finding](#quartic-terminal-whole-proof) | [Joint determinant polarization](../../claims/Yin_C_F0363_v4.md#polarization) | Node-supported invertible detector in the physical restored kernel. |
