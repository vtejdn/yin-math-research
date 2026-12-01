---
author: Yin
---

# Square Wigner determinant limits when the two minimum channel image dimensions sum to more than the channel count

<a id="statement"></a>
## A dimension condition below the positive frame threshold

Let \(D,A_1,\ldots,A_g\) be fixed complex \(q\)-square matrices and \(L_N=D+\sum A_j W_{j,N}\) with the original independent Hermitian Wigner colors, fixed centered upper laws of second absolute moment one, finite-second-moment independent real diagonals and arbitrary size coupling.
Write
\[
 r=\min_{e\ne0}\dim_{\mathbb C}\operatorname{span}_j A_je,\qquad
 s=\min_{f\ne0}\dim_{\mathbb C}\operatorname{span}_j A_j^*f .
\]
Assume \(r+s>q\) and assume \(D+\sum t_i A_i\) is invertible for at least one real vector \(t\). No bounded inverse at the free evaluation or stable positive zero-height Dyson root is required.

Suppose either all coefficients including the drift are real symmetric and all upper laws are real, or at least one \(h\) with \(A_h\ne0\) has a genuinely planar or oblique-line upper law as in the [ordered-support theorem](Yin_C_F0385_v5.md#statement).
In the latter case the other original laws may be arbitrary and the coefficients and drift need not be Hermitian.
Then
\[
  (qN)^{-1}\log|\det L_N|\longrightarrow
        (\operatorname{tr}_q\otimes\tau)\log|D+\sum A_i s_i|>-\infty
\]
in probability through all dimensions and almost surely along the entire dyadic sequence under each coupling. Its full almost-sure limsup equals the same value.
The prescribed center is included in the drift under the stated model conditions.
In particular when \(q\ge3\), all the real symmetric coefficients spanning the symmetric matrices with first diagonal entry zero give a zero coefficient frame but satisfy the theorem for every real symmetric drift and arbitrary real two-moment inputs.

<a id="argument"></a>
## Regularizing the rows of complex Wigner matrices at bare variance

For each fixed \(\delta>0\), outside summable probabilities one can delete at most \(\delta N\) physical **output** sites so that all remaining row operators of each original color have norms at most \(C_{\delta,g}\), keeping every input column.
We give the reduction carefully for the two correlated reflections of a Wigner entry.
The external input is [Rebrova and Vershynin, Theorem 1.1, author manuscript p. 2](../audits/literature/RV18/readme.md#local-regularization). It concerns iid real square matrices, rather than a Wigner matrix.

Pad to the next dyadic dimension \(n\in[N,2N)\) with independent entries of the same original laws and use raw normalization \(1/\sqrt n\) until the final compression, which costs at most a factor \(\sqrt2\).
Divide into contiguous halves repeatedly. At level \(l=0,1,\ldots\), every parent of size \(2m=n2^{-l}\) has a strictly off-diagonal \(m\)-square upper cross rectangle. Its real part separately has iid centered entries, as does its imaginary part.
For either component of positive variance use the cited theorem after scaling, with \(\varepsilon_l=c_\delta/(l+1)^2\le1/6\); a zero component is omitted.
For every such rectangle simultaneously down to \(m\ge \log^4(n+3)\), the theorem's failure bound \(7e^{-\varepsilon_l m/12}\), even summed over \(O(n)\) rectangles, is summable in \(n\) and in \(N\).
On success omit both physical index sets of its exceptional submatrix: its row indices are in the first half, its column indices in the second.
On the remaining physical output rows the original Hermitian block and the Hermitian doubling of the regularized rectangle agree, including the reflected entries.
The within-entry dependence between real and imaginary parts does not affect the union bound.
Level \(l\) is block diagonal across the parents, so its restricted norm is at most \(C\varepsilon_l^{-1/2}\log(1/\varepsilon_l)\,2^{-l/2}\), whose sum over all levels is finite.
The total omitted positions use \(O(gn\sum_l\varepsilon_l)\) indices plus \(O(gn/\log^4 n)\) for integer rounding.

The unsplit diagonal leaves have size at most \(m_0=4\lceil\log^4(n+3)\rceil\).
In them erase from the output both endpoints of every raw upper entry larger in modulus than \(\sqrt n/m_0^2\).
The expected count of these independent marked sites (unordered edges) is \(O_g(m_0^5)\) by the second moments; a binomial or independent-indicator upper bound makes the probability of exceeding any fixed positive fraction of \(n\) summable.
The remaining leaf rows are restrictions of a Hermitian matrix of norm at most \(1/m_0\) by the complete row-sum bound after setting the large entries to zero.
Also delete the positions of raw diagonals exceeding \(\sqrt n\), whose expected count is \(O_g(1)\) with the same indicator bound; all other normalized diagonals have norm at most one.
Choose \(c_\delta\) sufficiently small accounting for the padding and all colors. This proves the claimed row regularization. On a principal prefix \(m\ge N/2\) at the common \(N^{-1/2}\) scale, compressing rows and columns preserves the norm and loses at most \(2\delta m\) rows.
A left range restriction works for each color and its adjoint because each color itself is Hermitian.
Thus it works for both \(L_m\) and \(L_m^*\) with fixed deterministic channel constants.
Only the existence of this row set is used, not independence of the selected rows from any input.

<a id="mixed-domain"></a>
## Tall tests with exceptional physical input sites

The case \(r=q\) or \(s=q\) is the positive frame case, since a zero coefficient pairing on complex unit vectors would force both minima below \(q\).
Assume otherwise, and first consider testing \(L_m^*\) on old **left** vectors.
Put \(d=q-r\), so \(s>d\). There are fixed \(\delta_0,c_0>0\) such that, on dyadically summable and in fact vanishing all-size failure probabilities, the following holds simultaneously on all prefixes \(N/2\le m\le N\).
For every \(d\)-dimensional complex channel plane \(E\), every input set \(S\) and output set \(R\) of at most \(\delta_0 m\) physical sites each, \(L_m^*\) on all input vectors \(v\) with \(v_i\in E\) for \(i\notin S\) has
\[
                     \|(L_m^*v)_{R^c}\|\ge c_0\|v\| .                         \tag{1}
\]
On \(S\) the input uses the entire \(q\)-space.
The analogous assertion for \(L_m\) uses \(d'=q-s<r\).
Here and below channel drift is fixed; this uniform statement about moving planes does not assert uniformity over unbounded varying shifts.

We detail the adaptation of the [whole-column tall rectangle bound](Yin_C_F0385_v8.md#projection).
Fix \(E,S\), choose orthonormal coordinates in the physical block input space \(E\) or \(\mathbb C^q\), and partition the \(m\) input sites into a large fixed number \(M_0\) of nearly equal small blocks.
Test one block \(J\); its complement is \(I\).
For every unit vector supported on \(J\), the formal one-row covariance \(\sum_{j,c}A_c^* v_jv_j^*A_c\) has at least \(s\) eigenvalues uniformly above zero.
Indeed the \(s\)-th eigenvalue of \(\sum_c A_c^*u u^*A_c\) has a positive minimum over unit \(u\). Every compression to the orthogonal complement of any \(s-1\) dimensional space has at least that much trace. Averaging over \(u=v_j/\|v_j\|\) with weights \(\|v_j\|^2\) preserves the trace inequality and gives the asserted eigenvalue bound after division by \(q-s+1\).
Each undeleted output row of \(I\) uses a disjoint set of raw cross pairs.
Project away the columns on \(I\), known after revealing the \(I\)-by-\(I\) old matrix; the drift \(D^*\otimes I\) has zero cross block.
The range projected away has dimension at most \(dm+q|S|\).
This remains true on any deterministic extra removal of at most \(\delta_1 m\) rows for large row energies and the requested output deletions.
At least \(s(m-|J|-\delta_1m)-dm-q|S|\ge c m\) large complex singular directions survive for small \(\delta_1,|S|/m,1/M_0\).
The real support restriction and old-to-new orientation argument in the [rectangle proof](Yin_C_F0385_v8.md#projection) therefore give exponentially small failure for a fixed unit vector on \(J\) at a constant output norm.
This argument treats conjugation and each one-dimensional raw line physically.

The sum of row energies of the random cross block after excluding at most \(\delta_1m/2\) high-energy output rows is \(O(|J|)\) except with exponential failure, by the independent-row Markov and indicator bounds used there, with at most \(q\) input coordinates per site.
Use the [unbiased grid rounding](Yin_C_F0385_v8.md#rounding) in at most \(q|J|\) complex coordinates to pass to all unit block inputs.
One can first take the preliminary dimension slack in the displayed rank bound, next take the row-deletion entropies sufficiently small relative to the fixed-vector exponent, and then take \(M_0\) sufficiently large for the grid entropy (with its now fixed rounding mesh).
The union over exceptional *input* sets \(S\) can be taken with a still smaller entropy, also relative to the high-row-count exponent.
As in the tall proof, high-energy rows are paid by their separate independent-indicator bound for each fixed input set and block; they are not paid once for each prospective output set.
A unit global input has norm at least \(1/\sqrt{M_0}\) on one tested block.
The conditional projection eliminates all remaining columns regardless of that input's values there, giving (1).

For uniformity in \(E\), take a polynomial-cardinality \(N^{-4}\)-net of orthonormal \(q\)-by-\(d\) frames (fixed dimensions). The full physical matrix, hence all common-scale prefixes, has norm \(O(N^2)\) outside an \(O(N^{-3})\) event by its Frobenius second moment.
Changing the frame costs only \(O(N^{-2})\) in the image of a unit vector, leaving the full inputs on \(S\) unchanged.
The at most \(N\) prefixes, \(M_0\) blocks and the polynomial plane net do not exhaust the exponential margin in the rectangle tests.
This proves the two-sided mixed-domain assertion.

<a id="low"></a>
## Uniform observations on all truly low vectors

Use the row regularization for a fraction so small that its restricted row set is admissible in (1) on every indicated prefix.
For every complex unit \(e\), \(K_e=\sum_i A_i e e^* A_i^*\) has its \(r\)-th eigenvalue uniformly positive by compactness.
Take \(E\) orthogonal to its first \(r\) eigenvectors.
If a unit left low vector \(v\) has
\[
       \sum_j\big\|(I_{S^c}\otimes (A_je)^*)v\big\|^2 < b_0^2 ,
\]
where the displayed observation is read sitewise on \(S^c\), the component \(u_i=P_{E^\perp}v_i\) on \(i\notin S\) (and zero on \(S\)) has norm \(O(b_0)\).
Thus \(v-u\) is in the domain of (1). At the regularized rows,
\[
 c_0\|v-u\|\le\|(L_m^*(v-u))_{R^c}\|
          \le\|L_m^*v\|+C\|u\|.
\]
Choosing fixed sufficiently small \(\eta_0,b_0>0\) rules this out for every \(v\) with \(\|L_m^*v\|\le\eta_0\).
The right low vectors satisfy the same statement with the adjoint coefficients.
The resulting fixed observation margins, even after deleting \(\delta_0m\) input sites, depend only on the current old matrix and are simultaneous on its low space.
Their high-probability proof across prefixes does not condition a fresh column on any future good event.

<a id="trim"></a>
## Initial and terminal ordinary logarithms at bare variance

The scalar nonsingular substitution makes the affine matrix full over the free field, an assertion invariant under any nonzero common scaling of the variable coefficients.
The [free small-singular-value bound](Yin_C_F0195_v2.md#argument) gives constants \(C,\kappa>0\) with free \([0,t]\) mass at most \(Ct^\kappa\), uniformly at scales \(c\in[1/2,1]\) of the noise coefficients: divide by \(c\), moving only the drift through the compact semialgebraic set \(\{D/c\}\).
This use is solely its free Dyson and semialgebraic argument, not its third-moment empirical rate.
Thus the free logarithm is finite and continuous as this scale tends to one by fixed clipping and the uniform free tail.
For every fixed \(\eta\in(0,\eta_0)\) take \(\beta=\eta^{\kappa/2}\), reducing \(\eta\) as needed, \(H=\lceil\log^2(N+3)\rceil\), \(n=N-4H,\ b=\lfloor\beta N\rfloor,\ n_0=n-b\).
At \(n_0\) the native fixed-clip weak comparisons at scale \(\sqrt{n_0/N}\to\sqrt{1-\beta}\) give less than \(qb\) singular values below \(\eta\) with probability tending to one and almost surely eventually along dyadics.
Use a continuous majorant at \(2\eta\) and \(C(2\eta)^\kappa\ll\beta\) for sufficiently small \(\eta\).
The [finite-variance weak law and positive-log tail control](Yin_C_F0186_v4.md#statement) apply to the native prefix marginals; multiplying by the deterministic scale and perturbing the divided drift by \(o(1)\) preserves the fixed clipped comparisons.
In the almost-sure assertion the prefix can also be taken on the dyadics with its actual inherited joint distribution, since the native prefix sizes \(n_0\) are distinct eventually and the fixed-law theorem allows arbitrary couplings.
It follows by discarding \(qb+H\) or \(qb+2H\) bottom values that each starting top product, in log divided by \(qN\), is within \(O(\beta(1+|\log\eta|)+\eta^\kappa)\) of \((n_0/N)\) times its native free log in the limiting comparison. The removed values contribute at most the deficit times the clipped log magnitude: if some exceed one, their positive logs in this bottom fraction are bounded by a fixed constant since a fixed bulk quantile is bounded.

Run the paired \(q\)-row and \(q\)-column [principal-volume chain](Yin_C_F0385_v3.md#return) for these \(b\) sites.
At deficit \(d_i\ge H\), if fewer than \(d_i/2\) old singular values lie below \(\eta\), the next \(2q\) old-compression gains cost at most \(2q|\log\eta|\).
Otherwise both projected old frames have a low subspace of rank at least \(d_i/2-q\) on which the uniform margins from (1) hold for every new channel direction (here no input deletion is needed).
The genuine supported-coordinate distance test for each new channel and the fixed-dimensional net give conditional cost at most \(C e^{-c d_i}\) and projected volume floor \((c\sqrt{d_i/N})^q\) on each side.
The whole projected border's squared norm has conditional expectation \(O(d_i/N)\), giving the same exponential-net upper cutoff as in the [positive-frame chain](Yin_C_F0385_v1.md#trim).
Only the old low observation is used when conditioning on fresh rows.
Aggregating the two kinds of steps thus costs at most \(C b(1+|\log\eta|+\log(N/b))+O(H\log N)\) in logarithm.
The terminal principal products at deficits \(H,2H\) have matching fixed-clipping upper bounds up to the vanishing-in-\(\eta\) error; their difference controls the adjacent loss just as in that proof.

For completeness the Schur detection uses only irreducibility here.
Normalize generators to \(M^{-1}A_j\) at the specified invertible scalar substitution \(M\).
A nonzero proper invariant space would have dimension at least \(r\). Its orthogonal complement, invariant for the adjoint tuple, would have dimension at least \(s\), since left multiplication by the fixed inverse does not change the respective minimum image dimensions.
This contradicts \(r+s>q\).
The (finite-dimensional Burnside) generated algebra is the full matrix algebra and the nonempty words span it.
This is the usual complex irreducible matrix algebra theorem; equivalently the minimal-rank compression proof applies after noting irreducibility makes the unital *algebra* transitive on each nonzero vector.
The same reasoning applies to the reflected tuples.
In isolating \(\operatorname{Tr}(C^*A_j U M^{-1}A_k)\) for all \(U,j,k\), one no longer needs an invertible combination of the \(A_j\) alone: \(A_k C^* A_j=0\) implies \(C=0\) because the joint output spans the auxiliary space and the common kernel is zero.
In the real symmetric branch use the [single real-field test](Yin_C_F0385_v1.md#algebra); with one nonstandard nonzero coefficient use the [ideal generated by that letter](Yin_C_F0385_v5.md#ideal).
In its equivalent branch the fixed Hermitian left normalization preserves all image dimensions and all gaps needed by the preceding argument when applied to the transformed pencil. The determinant offset is constant.

The actual true-panel tests and fixed-height old rank deletions therefore realize the initial and regular targets in the appropriate exact output space, as in those proofs.
The initial low-vector mass on the complement of all their \(O_q((H N^{1/8})^2)=o(N)\) exclusions is supplied by (1), so both old true frames give the early active volume without a local law or a site mass estimate.
The original terminal comparison has \(O(H)\) sites, width costs \(O(H^3\log N)=o(N)\) in total log, and failure \(O(e^{-cH}+H N^{-1/16+o(1)})\) besides the fixed-height old guards, with summable dyadic costs.
Use clipped old counts at fixed tolerances, whose convergence for the terminal \(N-O(H)\) prefixes follows by the same fixed-rank concentration and bounded approximations as in the [supported terminal comparison](Yin_C_F0385_v5.md#return).
For each fixed \(\eta\) this gives the ordinary lower bound up to the preceding vanishing-in-\(\eta\) error, in probability and almost surely along all dyadics. Taking a countable decreasing sequence of such \(\eta\) and using the pathwise upper bound proves all asserted modes.

<a id="example"></a>
## A real symmetric family failing the full frame at a coordinate direction

Take a basis of the real symmetric \(q\)-square matrices with entry \((1,1)\) zero.
At \(e=e_1\) the output span has dimension \(q-1\). If the last \(q-1\) components of \(e\) do not all vanish, their images under the unrestricted lower symmetric block span the whole lower \((q-1)\)-space (the symmetric matrix units already suffice over \(\mathbb C\)).
A first-row coupling can then reach a nonzero first component and compensating lower components are available from that lower block.
Thus \(r=s=q-1\), and \(r+s>q\) for \(q\ge3\), although the full coefficient frame vanishes.
The coefficient space includes an invertible matrix (exchange the first two channels and use the identity on the others), so every fixed real symmetric drift admits an invertible scalar substitution after a sufficiently large multiple of that matrix.
The result holds for the original finite-variance real laws at any fixed real energy, including free spectral points where applicable.

## Current assessment
[Selected decision](#decision-image-sum-reviewed)

## Assessment history

### Decision image-sum-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:08 |
| status | open |
| reason | Tall cross rectangles on channel complements and a row-regularized norm control supply uniform observations on truly low singular vectors without a stable bulk Dyson root. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Square pencil under two image-dimension bounds](#statement) | Both original input branches, scalar-substitution hypothesis, bare second moments and arbitrary couplings. |
| argument | [Physical row norm regularization](#argument) | Author theorem only on iid real cross rectangles, dyadic decomposition, small leaves and both reflected endpoints. |
| support | [Variable old channel domains](#mixed-domain) | Exceptional physical input sites, adaptive row erasures and uniform channel planes. |
| support | [True left and right low vectors](#low) | Fixed norm and rectangular margins on the same permitted row set, including deletion of initial witness sites. |
| support | [Full ordinary lower comparison](#trim) | Fixed-height starting trim, two projected border chains, irreducible word algebra and true terminal. |
| support | [Zero-frame example](#example) | Missing diagonal direction with \(r=s=q-1\), all fixed real energies and all real original variance-only laws. |

### Decision image-sum-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T23:14 |
| status | proved |
| reason | Row norm control on the original finite-variance arrays and tall projections on the channel complements supply the two original low-space margins under the stated dimension sum. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Original conditional statement and scope](#statement) | Both stated support branches, r+s>q and an invertible scalar substitution, allowing zero global frame and arbitrary size coupling. |
| argument | [Physical comparison](#argument) | Both stated support branches, r+s>q and an invertible scalar substitution, allowing zero global frame and arbitrary size coupling. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0389_v9.md#image-sum) | Both stated support branches, r+s>q and an invertible scalar substitution, allowing zero global frame and arbitrary size coupling. |
