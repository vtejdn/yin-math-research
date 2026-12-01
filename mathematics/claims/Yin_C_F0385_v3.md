---
author: Yin
---

# Ordinary bulk determinants for Hermitian Wigner pencils without a positive coefficient frame

<a id="statement"></a>
## A low-space test and a finite coefficient test

Let \(D,A_1,\ldots,A_g\) be fixed Hermitian \(q\)-square matrices and put \(L_N=D\otimes I_N+\sum A_j\otimes W_{j,N}\), \(L=D\otimes1+\sum A_j\otimes s_j\) on the original independent two-moment Hermitian Wigner inputs and independent standard semicirculars of the [positive-frame comparison](Yin_C_F0385_v1.md#statement).
Keep all genuine independent centered real diagonal laws with finite second moments, including identically zero laws.
Fix a real \(E\).
Use one of these two support conventions:

* All the coefficient matrices and original matrices are real symmetric, and \(J\) denotes any subset of input colors.
  The auxiliary test directions and test matrices below are real.
* \(J\) is a subset of colors whose upper entries have positive definite real covariance in the plane; every other color may have any admissible complex upper law.
  The auxiliary directions are complex and the test matrices are Hermitian.

Assume the following three properties.

1. With \(\mathcal S(B)=\sum A_i B A_i\), the zero-height Dyson equation \(M=(D-EI-\mathcal S(M))^{-1}\) has a solution \(M_0\) with \(\Im M_0>0\) such that \(B\mapsto B-M_0\mathcal S(B)M_0\) is invertible on the full complex coefficient-matrix space.
2. There is \(d>0\) such that for every eligible unit direction \(e\),
\[
         (L-E)^2+\left(\sum_{j\in J}A_j ee^* A_j\right)\otimes1
                        \ \ge\ d I.                                  \tag{1}
\]
3. With \(G=(L-E)^{-1}\) in the free affiliated algebra, for every nonzero symmetric or Hermitian auxiliary test \(C\) in its respective branch, some \(j,k\in J\) gives a nonscalar entry
\[
                        \operatorname{Tr}_q(C^\mathsf T A_j G A_k).
                                                                        \tag{2}
\]
A sufficient finite-dimensional test for this last hypothesis is described [below](#coefficients).

Under just the original second moments, the free value \(u=(\operatorname{tr}_q\otimes\tau)\log|L-E|\) is finite and a deterministic infinite dyadic subsequence has \((qN)^{-1}\log|\det(L_N-E)|\to u\) almost surely for each coupling across dimensions.
Both the dyadic and the full almost-sure limsup equal \(u\) under every coupling.
If the upper inputs also have a common finite absolute moment of some \(s>2\), the same convergence holds in probability through all dimensions and almost surely along the whole dyadic sequence under each coupling.
The determinant is ordinary with \(\log0=-\infty\), and the statements concern each prescribed energy separately.
The coefficient frame \(\chi_A\) is permitted to vanish.
The [quadratic example](#star) below has this degeneracy at every \(q=k+1\ge3\), including an entire explicit interval in its free spectrum.

<a id="argument"></a>
<a id="low"></a>
## The bounded core on a whole range of physical prefixes

Condition 1 gives the physical Dyson root near the fixed energy: the implicit function theorem preserves the strict imaginary-part margin and identifies its positive-height continuation uniquely by the [positive-height Dyson uniqueness](Yin_C_F0119_v1.md#resolvent-existence-and-pointwise-uniqueness).
The continuation is uniform for nearby coefficient scales and upper variances.
In particular \(\mathcal S(\Im M_0)>0\) follows directly from \(\Im(-M_0^{-1})=M_0^{-*}(\Im M_0)M_0^{-1}\).
The free low count is at most \(Ct\) in normalized trace for \(|L-E|\le t\), by the bounded physical imaginary part, and \(G\) exists as an affiliated inverse.
This gives finite free log and meets the isolated positive root hypotheses of the [coarse physical resolvent comparison](Yin_C_F0374_v4.md#statement).

Write \(S_e=\sum_{j\in J}A_j ee^*A_j\).
On any matrix core with \((L^R-E)^2+S_e\ge dI/2\), a unit vector with core residual at most \(\sqrt d/2\) has \(\langle f,S_e f\rangle\ge d/4\).
The fixed-margin core event holds simultaneously on the relevant principal prefixes for a sufficiently large fixed bounded raw truncation \(R\).
Here and below \(S_e\) at matrix size denotes \(S_e\otimes I\).
Take the unconditionally centered clipped edge variables at \(R\), zero their noise diagonals, and use their actual positive standard deviations.
The tuple of individually variance-standardized bounded complex Wigner matrices converges strongly to the standard semicircular tuple by the [whole-edge bounded source application](Yin_C_F0376_v14.md#bounded-core).
The [independent-size and matrix-norm comparison](Yin_C_F0380_v9.md#argument) implies summability over native dimensions \(m\) of the marginal failures of each fixed spectral or norm margin with slack.
Indeed fixed-polynomial norm convergence on the independent-size product makes the margin failures eventually absent there, and independence of those events implies summability of their marginal probabilities.
A large scalar shift of the positive polynomial gives its fixed lower spectral bound from matrix norm convergence.
For (1) use a finite sufficiently fine net of \(e\) and a finite mesh of the common prefix scale \(\sqrt{m/N}\) on a small compact interval about one.
The free matrices vary in norm under these coefficient changes and the actual uniform generator norm guard controls the difference to the tested mesh.
The fixed clipped color variances differ from one by an arbitrarily small amount when \(R\) is large and do not change the required margin.
Thus for all native \(m\) in this interval there are fixed summable marginal upper bounds, uniformly on the mesh and with slack.
Summing those probabilities over the distinct prefix sizes \(m\in[(1-2\beta)N,N]\) tends to zero for each fixed sufficiently small \(\beta<1/4\).
For dyadic targets their total over all such ranges is finite, since each native \(m\) occurs only boundedly often.
This avoids any unproved concentration claim for the least singular value of the nonconvex squared polynomial at all prefixes.

For the conditional-small fixed core used in a tail coupling, generate its raw coordinate by using an original iid value if below the tail cutoff and resampling otherwise from the conditional-small law.
The resulting complete conditional-small array is independent of every tail flag, and clipping this array to fixed \(R\) and centering differs from the original fixed-\(R\) core on the full matrix by expected squared *unnormalized* Hilbert--Schmidt error \(O_R(N\sum_j p_j)\), where \(p_j\) is the upper cutoff flag probability in color \(j\).
At an unchanged coordinate the uncentered values coincide; centering cannot increase the squared expectation.
A single such full-array comparison controls all prefix restrictions.
For a fixed surplus moment at the common raw cutoff \(\sqrt{n_0}/\log^5(N+3)\) this error decays by a power; for bare second moments the favorable dyadic selection below gives \(N\sum_j p_j\to0\).
So the same fixed core norm and lower margins hold on the conditional-small comparison in the stated respective modes.

<a id="original"></a>
## Transferring this margin to genuine low vectors

We specify the required local and tail inputs, because (1) need not hold on unrestricted finite vectors for the original unbounded colors.
In the surplus regime choose \(\max(0,(4-s)/2)<\delta<\lambda<1\), \(\eta=C_0N^{-1+\delta}\), \(b=\lceil N^\lambda\rceil\), \(H=\lceil\log^2(N+3)\rceil,\ n=N-4H,\ n_0=n-b\).
The [original compressed positive-bulk comparison](Yin_C_F0374_v4.md#compression) applies on each native prefix after the deterministic variance normalization: the drift differs by \(o(1)\), and a common raw cutoff based on \(n_0\) differs from its native cutoff by only a \(1+o(1)\) factor.
All strict cutoff and exponent margins of that proof are therefore preserved as in the [common reference construction](Yin_C_F0376_v8.md#tail-energy).
Only one full-array slow-diagonal exception needs to be paid before the union of the arbitrary-polynomial local failures over the prefixes.
On the independent bounded upper base the genuine flagged endpoint compression \(R_S\) has \(\|R_S\|\le C,\ \Im R_S\ge cI\), and the same bounds on \(S\cup\{i\}\) bound every required site map.
For a mark replacement \(E_S V E_S^*\) of arbitrary true Hermitian amplitudes let \(Q=(R_S^{-1}+V)^{-1}\); then \(V Q V=V-R_S^{-1}+R_S^{-1}Q R_S^{-1}\).
The right-hand side has bounded imaginary part uniformly in its amplitudes.
Combined with \(P_\eta=\mathbf1_{[-\eta,\eta]}(L_N-E)\le2\eta\,\Im(L_N-E-i\eta)^{-1}\), this gives \(\|(L_N-L^0)P_\eta\|\le C\sqrt\eta\) for the corresponding conditional reference \(L^0\).
This [weighted identity](Yin_C_F0376_v8.md#tail-energy) only involves the Hermitian endpoint replacement and the compressed resolvents.
The actual single-site squared mass of every such unit vector is at most \(C\eta\); uniformly for \(\eta\le t\le1\) the true low count is at most \(CNt\).
The conditional base with flags removed or filled differs in the flagged small values only by its bounded edge cutoff times the bounded maximal flagged degree, which is \(o(1)\) at this surplus.
The centered middle before flags, between fixed \(R\) and the upper cutoff, has norm \(O(\sqrt{v_R})+o(1)\) on the prescribed probability and dyadic guards, where \(v_R=\max_j\mathbb E|\xi_j|^2{\bf1}_{|\xi_j|>R}\).
The [independent-copy even-moment comparison](Yin_C_F0376_v6.md#core-gap) uses the small normalized upper cutoff times the square root of the trace moment order and is valid for arbitrary complex phases by bounding absolute edge moments; real and imaginary parts need not be independent.
The conditional raw means cost \(o(1)\) in norm, and the original diagonal costs an arbitrarily small fixed tolerance outside a single vanishing and dyadically summable failure.
Consequently all true \(\eta\)-low directions have residual less than \(\sqrt d/2\) in the fixed core, choosing \(R\) large with respect to the fixed free margin.

For bare variance fix a small positive physical height \(\eta\) and \(\beta=\sqrt\eta\), with the precise order of choices as specified below, \(H\) fixed, \(b=\lfloor\beta N\rfloor,\ n=N-4H,\ n_0=n-b\).
At \(T_N=\sqrt N/(C_*\sqrt{\log(N+3)})\) the [favorable dyadic sample](Yin_C_F0376_v10.md#sizes) for the finitely many original upper magnitudes gives \(N\sum p_j(T_N)\to0\) and \(\sqrt N\sum \mathbb E[|\xi_j|{\bf1}_{|\xi_j|>T_N}]\to0\) along a deterministic infinite sequence.
Keep the independent conditional-small alternative and sample each true flagged edge with its genuine conjugate reflection.
There are \(o(N)\) flagged endpoints on this sequence with probability tending to one.
Choose the fixed \(R,C_*\) sufficiently large and the allowed true diagonal size sufficiently small that the independent full base \(L^0\) differs from the centered fixed-\(R\) core by at most \(c_1\eta^2\) in norm simultaneously on its principal prefixes.
For the centered middle the independent-copy GOE moment bound gives \(C(\sqrt{v_R}+C_*^{-1})\) at fixed \(\eta\).
The conditional raw means cost \(o(1)\) on these sizes.
The [conditional bounded-site argument](Yin_C_F0376_v10.md#fixed-sites) applies here with the present \(q,A_j,D-E\).
For precision its fixed-height partial trace on the complementary minor converges in probability to the nearby positive Dyson root by bounded original centered tree moments; changing an upper-row group costs fixed rank and gives exponential concentration at fixed height.
The conditional mean of a site quadratic on a selected set \(S\) of \(o(N)\) endpoints is the covariance of the partial diagonal trace over its complement.
Condition 1, the implicit function and \(\mathcal S(\Im M_0)>0\) give its imaginary part a uniform strictly positive margin under the small clip-variance and prefix-scale changes.
For a unit vector on \(q|S|\) coordinates the four positive parts of the real and imaginary minor resolvent forms are squared norms of bounded independent cross-entry linear maps with Lipschitz bound \(C_R/\sqrt{N\eta}\) at fixed height.
The bounded-product convex comparison and a real net of size \(\exp(O(q|S|))\) consequently allow all these forms and the sets \(S\cup\{i\}\), conditional on the independent endpoint geometry, with exponentially small fixed-height errors.
The original complex upper variables are treated as whole bounded vectors with their conjugate reflections, giving the same covariance and Lipschitz constants.
The Schur inverse then gives \(\|R_S\|\le C,\ \Im R_S\ge cI\).
The full \(O(\eta^2)\) norm comparison transfers the fixed-height compression from the bounded core to its base; the preceding weighted identity transfers it to the actual original low vectors.
Use the finite dyadic height list \(\eta,2\eta,\ldots\) up to a fixed small constant to bound the true low counts \(CNt\) for \(\eta\le t\le1\), with \(C\) uniform as the chosen precision decreases, as in the [fixed-precision true comparison](Yin_C_F0376_v10.md#true).
The endpoint argument uses only the fixed channel dimension, bounded coefficients, a stable positive root and positive self-energy; it uses no property of an alternating matrix or of a full coefficient frame.

In both schedules on the old guards we have, for every true low unit vector \(f\) and all eligible \(e\),
\[
             \sum_{j\in J}\| (e^*A_j\otimes I)f\|^2
                           =\langle f,S_e f\rangle \ge d/4 .
\]
This holds simultaneously on the whole low space by the residual and fixed-core comparisons.
It is the new-channel covariance estimate needed below.
For each restricted old \(a\)-dimensional low frame the formal active input map at that \(e\) has all \(a\) singular values bounded below.
The true real support in the complex branch is full on the active planes; in the real branch all tested finite matrices, vectors and old eigenframes are real.


<a id="coefficients"></a>
## Finite evaluations and full physical Schur tests

One may certify (2) by finitely many scalar or matrix substitutions at which \(D-E+\sum A_j\otimes T_j\) is invertible.
For example it suffices that the only test \(C\) for which all observed contractions in (2) on every chosen tuple are scalar, with the same scalar for each fixed \(j,k\) across tuples, is zero.
An equality to a scalar at the free semicirculars is a rational identity in their [affiliated scalar free field](../audits/literature/MSY23/Yin_U001.md#msy23-u001), and it holds at every tuple where this displayed inverse is defined.
Its matrix inverse is over the scalar free field: since it is invertible in the free affiliated realization, its formal inner rank must be full; a factorization through a smaller size would still have deficient trace rank after evaluation.
This gives the finite sufficient test even when the compared values have no common commutative diagonalization.
If it is verified using a continuum of scalar tests, a finite subset suffices by finite dimensionality of the unknowns \(C\) and the separate constant values.
For (1), uniformity follows from compactness if the positive polynomial there is invertible at every eligible direction.
Its free invertibility, uniformly for the finite-dimensional direction coordinates, can also be expressed by the [positive-gap first-order Dyson test](Yin_C_F0380_v8.md#exterior) for a word-chain linearization of that polynomial.
The original problem imposes no claim that the tests hold for every matrix pencil.

At a full or top inverse \(G_N\) of the terminal old shifted matrix, with at most \(2H\) signed eigenvectors excluded, the same actual raw panel formulas apply.
On a pair of different equal deterministic panels test the bilinear matched matrix
\[
  \tfrac12\bigl(\mathcal Z(c)^*G_N\mathcal Z(d)
                       +\mathcal Z(d)^*G_N\mathcal Z(c)\bigr),
   \qquad \mathcal Z(c)_i=\sum_j A_j c_{j,i}.
\]
The two probe inputs are on the true supports of colors \(J\).
For a nonzero test \(C\), the nonscalar free entry (2) has a nonzero compression between these two panels, by freeness of the old scalar input algebra from equal site projections and the [distinct-panel argument](Yin_C_F0385_v1.md#panels).
As the native energy and variance scale move in a sufficiently small compact neighborhood of the original values, the free raw inverse varies continuously in measure by the uniform \(O(\epsilon)\) trace count at zero, polynomial dependence at fixed regularization and the \(t^2/\epsilon^3\) inverse error off the \(\epsilon\)-window.
It follows by compactness over \(C\) and a small common parameter range that one raw corner retains a fixed positive singular-size and singular-count margin at each unit test.
At finite regularization height the true bounded tests converge with exponentially small fixed-tolerance deviations by bounded-row rank concentration and the usual fixed truncation in normalized Hilbert--Schmidt norm.
On the size schedules above the actual top inverse and the bounded signed regularization differ by \(O(\epsilon N+H)\) in rank and arbitrarily small norm off that space; choose \(\epsilon\) and then the regularization height below the prescribed margins.
These estimates apply simultaneously to the actual deterministic prefixes.
Project off the finite list of rank ranges and any additional allowed \(o(N)\) real linear constraints below.
For each nonzero real symmetric functional the real raw panel test detects the actual real matrix norm.
For every Hermitian functional in the planar branch one selectable complex phase on the left detects the full complex raw corner norm by the real pairing.
Thus the balanced convex hull of bounded genuine matched evaluations contains a fixed ball in the full respective auxiliary symmetric or Hermitian space.
In particular it gives the exact two late targets \(I_q-e_1e_1^*\) and \(I_q\).

<a id="return"></a>
## Ordinary determinant at the prescribed bulk energy

For clarity apply the [physical \(q+q\) projected volume inequality](Yin_C_F0366_v1.md#statement) for the two principal products at the prefix \(n\), with final deficits \(H,2H\).
Start at \(n_0\) with corresponding deficits \(qb+H,qb+2H\).
They remove all values below \(\eta\) by the true low count since \(N\eta=o(b)\) in the surplus case and \(CN\eta<qb\) at sufficiently small fixed \(\eta,\ b\sim\sqrt\eta\,N\) in the bare case.
The retained singular integral from \(\eta\) to a fixed small lower clip has normalized log excess \(O(d_0)\) by the uniform linear count bound.
The padded principal matrix differs from the original full one by rank \(O_q(b+H)\); compare the bounded upper and lower clips first and remove the upper clip using the original positive-log tail and domination of the descending singular values of a compression by those of the full matrix.
This gives the initial retained logs up to arbitrary fixed accuracy in the bare regime, and the original free limit in the surplus regime.

At a step with old deficit \(d'\ge H\gg q\), if at least \(d'/2\) of the old bottom singular values are below \(\eta\), both projections of ranks \(d'-q\) and \(d'\) in the volume inequality retain at least \(d'/3\) true low directions.
On these directions the preceding uniform covariance bound and [supported original projection estimate](Yin_C_F0367_v7.md#support) give, at each fixed unit new \(e\), a normalized projected floor \(c\sqrt{d'/N}\) except with \(Ce^{-cd'}\).
Other colors can be conditioned on as independent shifts for this lower test.
The whole projected raw three or higher-dimensional border has expected squared Hilbert--Schmidt norm \(O_q(d'/N)\) conditional on the old matrix by independence, centering and bounded second covariance.
A sufficiently fine \(e^{-t d'}\)-net at the Markov upper cutoff \(C e^{t d'}\sqrt{d'/N}\) gives the same floor on all unit new directions with \(Ce^{-c'd'}\) failure for fixed small \(t>0\).
The right and left true borders may be identical adjoints.
This step costs at most \(C_q+q\log(N/d')\) in log.
Otherwise at least the first \(2q\) among the next old singular values after its retained product are \(\ge\eta\); principal contraction alone gives the required \(2q\)-gain in retained index at cost \(2q\log^+(1/\eta)\).
The deficit drops by \(q\) per site.
The total failure costs \(O(e^{-cH})\), with total log loss
\[
            O_q\big(b(1+\log(N/b)+|\log\eta|)+H\log N\big).
\]
In the surplus case this is \(o(N)\); at bare variance its fraction is arbitrarily small when \(\eta\downarrow0,\ b/N\sim\sqrt\eta\).
The two endpoint upper comparisons use the \(n=N-4H\) prefix and fixed clipping as before.
Subtracting the endpoint products controls the adjacent loss \((H/N)\log^- t_{2H+1}(L_n-E)\) in the same precision and probability modes.

For the last \(4H\) sites take the largest old signed gap at \(r\le2H\) as in the [arbitrary-channel terminal](Yin_C_F0385_v1.md#terminal), using the singly paid polynomial full-norm guard.
If \(r>0\) its bottom singular space is contained in the true \(\eta\)-low space.
Each deleted physical site costs at most \(C\eta\) in a true unit low vector's squared mass.
Consequently removal of \(O_q((HK)^2)\) early or late supports leaves a fixed positive margin for the pure first new channel's active linear observation from (1), provided that \(C_q(HK)^2\eta\) is small.
Choose the same true unit formal observations on the permitted support, maximizing or successively growing the initial old volume by a fixed factor.
The exact full symmetric or Hermitian targets above recover one old coordinate per genuine initial added site with two early slots and \(q-1\) matched pairs, and recover the regular \(q\)-channel ratios by \(q\) matched pairs.
These are exactly the deterministic hypotheses of the [signed-gap and disjoint-box proof](Yin_C_F0385_v1.md#terminal).
The polynomial widths, adjusted fixed channel constants and chronological [reverse coefficient comparison](Yin_C_F0385_v1.md#return) then apply on original independent edge arrays.
They use \(O_q(H)\) terminal sites, \(O_q((HK)^2)\) removed labels, and failure
\[
       O_q\big(H(K/(2H+1))^{-1/2+o(1)}\big)
\]
besides the separately paid true old guards and initial trim failures.
An inactive color can be fixed in a fresh edge group or included in its supported vector; the constructed top coefficients use only the active set.
No density of any raw law is required.

At bare variance first prescribe the desired log and probability tolerances, choose fixed clips, then large \(H\) for the large-projection failure and large fixed \(K\) for the terminal matching failure.
Choose \(\eta\) small after these numbers to pay the support deletions and the \(O(\sqrt\eta(1+|\log\eta|))\) normalized trim cost, and only then choose the fixed large \(R,C_*\), the diagonal tolerance and the deterministic favorable target sizes.
The strict constants in (1), Condition 1 and (2) were fixed before this schedule.
This gives arbitrarily large dyadic sizes with each prescribed marginal lower-deviation bound.
Choosing \(1/k,2^{-k}\) as successive log and probability tolerances yields the common almost-sure witnessing subsequence under every coupling.
At positive surplus use the above \(\delta,\lambda,H,\eta\) and \(K=\lfloor N^\kappa\rfloor\) with \(0<2\kappa<1-\delta\); the removed squared mass is \(o(1)\), and \(N^{-\kappa/2+o(1)}\) terminal failure is dyadically summable.
The largest-gap log and initial or regular ratios add only \(O_q(H^3\log N/N)\) beyond the adjacent term.
The [original affine upper bound](../ledger/Yin_L_F0061_v2.md#upper-limit) gives the opposite inequality under each coupling and finishes both regimes.

<a id="star"></a>
## A fixed star pencil with no positive frame

Let \(k\ge2,\ q=k+1\), let \(J_0\) be any fixed real invertible symmetric \(k\)-square matrix with eigenvalues \(\mu_1,\ldots,\mu_k\), and let \(a\in\mathbb R\).
Take the physical Hermitian pencil at zero
\[
            T=\begin{pmatrix}J_0\otimes I& X_{:}\\
                                    X_{:}^*&a I\end{pmatrix},
               \qquad X_{:}=(X_1,\ldots,X_k)^{\mathsf T}_{\rm block},
\]
on \(k\) independent original Wigner colors, either all real or all with full upper planes; take all these colors as active.
The original real diagonals are arbitrary.
Its coefficients are \(A_i=E_{i,q}+E_{q,i}\).
For any nonzero real linear combination the two nonzero column or row directions are independent, giving rank two; none is positive definite or of rank one.
Taking both tested channel vectors supported in the \(k\)-dimensional top space makes every scalar \(f^*A_i e\) vanish, hence \(\chi_A=0\).
Schur elimination has scalar complement
\[
            a-\sum_{i,j=1}^k(J_0^{-1})_{ij} X_i X_j .
\]
Thus \(q^{-1}\log|\det J_0|\) is the normalized constant contribution at each finite and free size, with the extra scalar log divided by \(q\).

All three conditions hold if the following scalar equation has a solution \(b\in\mathbb C\) of strictly positive imaginary part:
\[
                       a=\frac1b+\sum_{i=1}^k\frac1{\mu_i-b}.        \tag{3}
\]
Indeed \(M_0=\operatorname{diag}(P,b),\ P=(J_0-bI)^{-1}\), has strictly positive imaginary part and satisfies the zero-height Dyson equation.
For \(W=\left(\begin{smallmatrix}U&x\\y^\mathsf T&z\end{smallmatrix}\right)\) the covariance is \(\mathcal S(W)=\left(\begin{smallmatrix}zI&y\\ x^\mathsf T&\operatorname{Tr}U\end{smallmatrix}\right)\).
The imaginary part of (3) gives \(\sum_i|b/(\mu_i-b)|^2=1\), with each summand strictly less than one.
After diagonalizing the real symmetric \(J_0\), the off-diagonal directions in \(W=M_0\mathcal S(W)M_0\) therefore vanish since \(1-(b/(\mu_i-b))^2\ne0\).
The diagonal directions require \(U=zP^2,\ z=b^2\operatorname{Tr}U\).
The sum \(\sum_i(b/(\mu_i-b))^2\) cannot be one: equality with the sum of the moduli squared would require each square to be nonnegative real, whereas \(\Im(b/(\mu_i-b))=\mu_i\Im b/|\mu_i-b|^2\ne0\).
Hence all diagonal directions are zero too and the derivative is invertible.

For (1), if free unit vectors \(f\) had residual tending to zero, their top components would be \(-J_0^{-1}s_{:} f_q+o(1)\) with \(\|f_q\|\) bounded below, since the free generators are bounded.
For a unit auxiliary \(e\) the tested squared mass is \(\sum_i\|\bar e_q f_i+\bar e_i f_q\|^2\).
When \(|e_q|\) is sufficiently small, the \(f_q\)-mass gives a lower bound uniformly.
Otherwise vanishing of this mass and the graph equations would make each shifted \(s_i\) nearly kill \(f_q\), with fixed or varying bounded complex scalar shifts determined by \(J_0\) and \(e\).
The imaginary part of any scalar shift can only increase the squared norm for a selfadjoint generator.
Two free standard semicirculars have a [uniform positive stacked gap under real shifts](Yin_C_F0376_v5.md#spread): rotate two real shifts into a single direction by orthogonal invariance, and the orthogonal creation ranges give a fixed lower bound for one residual when the other is small.
This contradiction proves (1), uniformly in \(e\).

For (2) the top pivot contributes \((J_0^{-1})_{ij}C_{qq}\) to the \(ij\) raw entry.
At commuting scalar old inputs put \(y=J_0^{-1}x\).
The remainder has numerator
\[
        c_{ij}-c_{iq}y_j-c_{qj}y_i+c_{qq}y_i y_j
\]
over \(a-y^\mathsf T J_0y\), from the inverse graph observations \(g_1,\ldots,g_k,-\sum_i y_i g_i\).
If this were constant in \(y\) for every \(i,j\), at \(i=j\) its numerator depends only on \(y_i\) whereas the quadratic denominator genuinely depends on other variables since \(J_0\) is nonsingular and \(k\ge2\).
Thus its numerator is identically zero, implying \(c_{qq}=c_{ii}=0\) and \(c_{iq}+c_{qi}=0\) for every \(i\).
For \(i\ne j\) the remaining affine numerator cannot be a nonzero constant times the quadratic denominator; its independent \(y_i,y_j\) coefficients force \(c_{iq}=c_{qj}=c_{ij}=0\).
Hence \(C=0\), also for a Hermitian test with complex off-diagonal entries.
All scalar tests here can be made at real \(y\) off the vanishing denominator; their open set suffices for the polynomial identity.
This completes the true ordinary comparison for (3).

For \(J_0=I_k\), equation (3) is \(a b^2+(k-1-a)b+1=0\).
For every \(a\in((\sqrt k-1)^2,(\sqrt k+1)^2)\) it has precisely one root of positive imaginary part.
The free scalar \(\sum_i s_i^2\) has free Poisson law with parameter \(k\): each squared standard semicircular has free cumulants all one by the even noncrossing pairings, and the free cumulants add over the \(k\) inputs.
Equivalently its Cauchy transform is given by (3) with \(J_0=I\) on this interval.
For every such fixed \(a\), including points in the interior of this free law, the original finite-variance sum of squares and its star pencil therefore satisfy the ordinary conclusions with their respective normalizations.
The proof of the positive-bulk criterion at (3) leaves the zero-imaginary-part boundary of this scalar test to other arguments.


## Current assessment
[Selected decision](#decision-singular-frame-bulk-reviewed)

## Assessment history

### Decision singular-frame-bulk-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:26 |
| status | open |
| reason | A free squared-polynomial margin tests only physical low vectors, while finite raw Schur observations close the original terminal without coefficient transitivity. The star family provides zero-frame examples in an explicit spectral bulk. Independent whole-proof review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Positive bulk with possible zero frame](#statement) | Fixed Hermitian pencils, true real or active-plane input supports, three explicit hypotheses, only variance at the limsup and the separate surplus probability modes. |
| argument | [Fixed-core lower edge on all prefixes](#argument) | Stable root, compact channel net and summable native-size strong-convergence margins, including the conditional-small coupling. |
| support | [Original low-vector test](#original) | Genuine flagged anisotropic diagonal and off-diagonal inputs, weighted compression, actual channel variance and the two schedules. |
| support | [Coefficient-level physical Schur tests](#coefficients) | Finite scalar or matrix witness, rational evaluation, positive physical panel ranks and exact terminal targets. |
| support | [Original principal and terminal products](#return) | Deficit-dependent trim costs, total erased mass, signed gap, independent original-coordinate return and coupling conclusions. |
| support | [Zero-frame quadratic family](#star) | Arbitrary fixed invertible real symmetric top pivot, positive scalar root test, transverse graph, raw rank visibility and the free-Poisson interior. |
| dependency | [Coarse original positive bulk](Yin_C_F0374_v4.md#statement) | Stable true Hermitian resolvents for every fixed upper moment above two. |
| dependency | [Finite-precision endpoint sampling](Yin_C_F0376_v10.md#fixed-sites) | Conditional positive compressed resolvents at all independent sublinear flagged sets and physical prefixes. |
| dependency | [Weighted marked energy](Yin_C_F0376_v8.md#tail-energy) | Actual update tested only on its true low spectral space with no amplitude cutoff after marking. |
| dependency | [Complex Wigner fixed-gap transfer](Yin_C_F0380_v9.md#argument) | Fixed bounded genuine matrices, matrix norms, independent-size marginal summability and original-coupling consequences. |
| dependency | [Physical Schur panels](Yin_C_F0385_v1.md#panels) | Signed inverse regularization, nonscalar free raw corners and exact bounded physical targets. |
| dependency | [Arbitrary-channel terminal](Yin_C_F0385_v1.md#terminal) | Initial one-coordinate-per-site physical enlargement, ordered mixed constraints and real original support. |
| dependency | [Shifted pair gap](Yin_C_F0376_v5.md#spread) | Uniform lower bound for two free semicircular directions at arbitrary real shifts in the star application. |

### Decision singular-frame-bulk-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T22:31 |
| status | proved |
| reason | Stable bulk density, a gap on the actual low-vector observables and independent auxiliary Schur kernels give the ordinary comparison even when the global coefficient frame is degenerate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Degenerate-frame criterion](#statement) | The three stated bulk and physical conditions, bare second moments on favorable sizes and the surplus-moment strengthening. |
| argument | [True reference and transfer](#argument) | Stable branch, bounded and native comparisons in the actual moments. |
| support | [Star pencils](#star) | Explicit degenerate-frame square-sum and quadratic-form applications, including the open Marchenko-Pastur bulk. |
| review | [Independent whole-proof review](../audits/reviews/Yin_R_F0389_v3.md#degenerate-frame-bulk) | All three inputs, all moment regimes, true physical terminal and the explicit bulk examples. |
