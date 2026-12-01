---
author: Yin
---

# Joint observations and arithmetic structure in a discrete Schur border

This continuing branch of [F0012](../tasks/Yin_T_F0012_v3.md#contract) asks whether the actual Schur-border coefficients admit a large joint least common denominator.
It complements the [matrix-evaluation and covariance tests](../ledger/Yin_L_F0070_v3.md#continuation).
The sufficient implication below is conditional; no required LCD estimate for a general Wigner polynomial has been proved.

<a id="cubic-physical-columns"></a>
## The actual columns in the commutator-cubic test

Use the [four-channel realization](../ledger/Yin_L_F0070_v4.md#cyclic) of \(P=[x,y]x\), and condition on the old principal blocks of both colors.
For one newly added site let \(a,b\) be its two independent normalized sign columns, each with covariance \(I/N\).
Write old-measurable frames of the tested left and right near-kernels as \(U=(U_1,U_2,U_3,U_4)^{\mathsf T}\) and \(V=(V_1,V_2,V_3,V_4)^{\mathsf T}\), with physical block rows.
The incoming and outgoing border maps are \(F=A\otimes a+B\otimes b\) and \(G=A\otimes a^{\mathsf T}+B\otimes b^{\mathsf T}\).
Their projected observations are exactly
\[
 U^*F=
 \bigl(U_4^*a,\ U_1^*a,\ -U_1^*b,\ U_3^*a+U_2^*b\bigr),
\]
and
\[
 GV=\begin{pmatrix}
 a^{\mathsf T}V_2-b^{\mathsf T}V_3\\
 b^{\mathsf T}V_4\\
 a^{\mathsf T}V_4\\
 a^{\mathsf T}V_1
 \end{pmatrix}.
\]
The common signs in these expressions must remain common throughout any covariance or small-ball calculation.
For a fixed proposed selection, stack the corresponding real and imaginary linear coefficients into a real matrix \(J(U,V)\).
The covariance of that stacked real observation is exactly \(N^{-1}J(U,V)J(U,V)^{\mathsf T}\).
Repeated observations or realification dependencies require an actual quotient or a smaller selection.

The [new invertible residue detector](../ledger/Yin_L_F0070_v4.md#schur) controls algebraic combinations of the ensuing resolvent kernels, not the least eigenvalue of this realized covariance.
For the original four-channel joint test, a bound on the nonzero covariance eigenvalues remains to be established for the chosen directions and the actual exposure.
Only old-measurable spaces can be tested directly with the existing oversampling estimate.
After a new compression, establish the new measurability and independence before reusing it; the displayed formulas alone give neither that induction nor the initial principal trims.

<a id="cubic-selected-trims"></a>
## Three directions on each side of the commutator cubic

The [fixed trim argument](../claims/Yin_C_F0367_v2.md#argument) selects incoming columns \(1,2,3\) and outgoing rows \(2,3,4\) and uses the resulting product gain to reach two polylogarithmic principal trims.
Its [statement and current decision](../claims/Yin_C_F0367_v2.md#statement) specify the sign laws, parameter scope and review status.
The terminal problem below uses these scalar trims and an exterior with different left and right channel equations.

<a id="commutator-exterior"></a>
## Current boundary of the commutator-cubic calculation

The [one-direction exterior compression](../claims/Yin_C_F0362_v5.md#commutator-exterior) holds on the actual principal block of the two-channel pencil at every nonzero parameter.

<a id="one-color-cubic-detector"></a>
The corresponding [three-direction residue calculation](../claims/Yin_C_F0362_v5.md#one-color-cubic-detector) fixes one color and uses one actual fresh column of the other color.
It is a different observation from the original four-channel joint two-color kernel.

<a id="cubic-initial-flags"></a>
The [initial flag argument](../claims/Yin_C_F0362_v5.md#cubic-initial-flags) tests the two required orientations through near-eigenvectors of \(X[X,Y]\).

<a id="cubic-terminal-tests"></a>
The [six-panel argument](../claims/Yin_C_F0362_v5.md#cubic-terminal-tests) gives the [reviewed Brown limit](../claims/Yin_C_F0362_v5.md#decision-commutator-terminal-reviewed) for zero-diagonal fair signs.
The deterministic analysis of the four-channel near-kernels uses self-adjointness, skew-adjointness and a polynomial norm guard, which also make sense beyond the sign model.
An extension to arbitrary entry laws would require the projected-column and corner estimates in the actual coordinate space of each law, preserving its conditional exposure and norm exceptions.
For a general polynomial the existence of either the three selected directions or this one-color exterior remains to be determined.

<a id="cubic-real-variance"></a>
## Original real upper and diagonal laws in the commutator cubic

The [real finite-variance proof](../claims/Yin_C_F0362_v6.md#argument) separates the two full-matrix guards, fresh strict upper columns and already exposed diagonals.
It uses the [two-moment principal trims](../claims/Yin_C_F0362_v6.md#trims) and the [general real-law two- and six-panel bounds](../claims/Yin_C_F0362_v6.md#panels) for possibly different fixed laws in the two colors.
The [statement and assessment](../claims/Yin_C_F0362_v6.md#statement) give its current scope.
The actual conditional resampling uses one real column per color during its own filtration.

<a id="quartic-direction-test"></a>
## The two physical pairs in the repeated-color quartic

For the [quartic border](../ledger/Yin_L_F0070_v1.md#quartic) put \(P_4=I+X^2Y^2+YX\) with real symmetric inputs, and let \(K=\max(1,\|X\|,\|Y\|)\).
For a unit vector \(u\) with \(\|(P_4-w)u\|\le\delta\) or \(\|(P_4-w)^*u\|\le\delta\), one has \(|{\rm Im}\langle u,P_4u\rangle|\ge |{\rm Im}\,w|-\delta\).
Put \(a=\langle u,Yu\rangle\in[-K,K]\); it minimizes \(\|(Y-\lambda)u\|\) over all complex \(\lambda\).
One has \(\|(Y^2-a^2)u\|\le2K\|(Y-a)u\|\).
The reference scalar \(1+a^2\langle u,X^2u\rangle+a\langle u,Xu\rangle\) is real.
Using selfadjointness of \(Y\) in the \(YX\) term gives
\[
        \inf_{\lambda\in\mathbb C}\|(Y-\lambda)u\|
        \ \ge\ \frac{|{\rm Im}\,w|-\delta}{2K^3+K}.
\]
Consequently for a fixed unit auxiliary direction \((\alpha,\beta)\) and on a compact nonreal region, \(\|(\alpha+\beta Y)u\|\ge cK^{-4}\) whenever \(\delta\) is sufficiently small.
Indeed apply the gap at \(-\alpha/\beta\) when \(|\beta|\ge1/(4K)\) and the triangle inequality otherwise.
This is a directional estimate for a unit vector and fixed coefficients in the first physical pair.
It does not bound \(\|(I-\pi_S)Y u\|\) for an entire random near-kernel \(S\) containing \(u\).

On the \(X^2\) side there is an obstruction on an open set of nonreal parameters.
Take \(X=\operatorname{diag}(1,-1)\), \(Y=aI+b(E_{12}+E_{21})\) with real \(a,b\), and set \(u_0=a^2,\ v_0=b^2\).
Now \(X^2=I\) on the whole space and the two roots of \(P_4\), when nonreal, are
\[
            1+u_0+v_0\ \pm i\sqrt{v_0-u_0-4u_0v_0}.
\]
Indeed the traceless part is \(2ab(E_{12}+E_{21})+aX+b(E_{12}+E_{21})X\); the three summands anticommute pairwise and its square is \((4a^2b^2+a^2-b^2)I\).
The map \((u_0,v_0)\mapsto(1+u_0+v_0,v_0-u_0-4u_0v_0)\) has Jacobian \(2+4v_0-4u_0\), nonzero at \((1/16,1)\) where the second component is \(11/16\).
Thus the bounded two-parameter family near this point realizes an open set of upper-half-plane eigenvalues with \(X^2 u=u\) for the corresponding eigenvectors.
For a zero-diagonal realization replace each input \(M\) by \(\left(\begin{smallmatrix}0&M\\M&0\end{smallmatrix}\right)\); both \(X^2Y^2\) and \(YX\) then acquire two identical diagonal copies.
The selected \(X^2\) gap fails on these bounded deterministic old blocks even after discarding a planar null set.
A proof for actual Wigner inputs must exclude such aligned directions probabilistically or change the selected border.
The example makes no assertion about the probability of these blocks or the Brown limit.

<a id="quartic-two-rectangles"></a>
## Two real rectangles and the five-channel principal trims

In the [two-rectangle test](../claims/Yin_C_F0367_v3.md#quartic-two-rectangles), the reverse product of a symmetric rectangle pair is supported on the starting sites.
Projecting off their \(X^2\)-image leaves a growing number of independent output directions.
This excludes the aligned old near-vector under the real two-moment Wigner laws outside summable exceptions.
The [five-channel pencil](../claims/Yin_C_F0367_v3.md#five-channels) needs a bound for one physical vector and each fixed auxiliary direction in the paired-volume theorem.
The deterministic \(Y\) test and the probabilistic \(X^2\) test supply three incoming and three outgoing channels, a net gain of one retained singular value per site.
The [fixed principal-trim proof](../claims/Yin_C_F0367_v3.md#statement) treats the full and near-full principal blocks at the two polylogarithmic truncations.
The [remaining augmented determinant](../ledger/Yin_L_F0070_v1.md#quartic) contains the dependent pairs from each column of \(V\) and its \(Y_0\) or \(X_0^2\) image.
The fixed-direction min--max estimate alone does not bound the adaptive leading overlap determinant on a terminal singular flag.

<a id="quartic-one-sided-area"></a>
## One fresh column gives a two-direction overlap with fixed positive probability

Fix an old principal block in the [quartic model](../claims/Yin_C_F0367_v3.md#statement) and a prescribed compact nonreal node.
On the left of the [augmented matrix](../ledger/Yin_L_F0070_v1.md#quartic) the tested pair is \(g,X^2g\); on the right it is \(g,Yg\).
In this paragraph \(B=X^2\) or \(Y\) refers to the corresponding **old** matrix; \(g\) is one independent raw real column subsequently drawn.
Take any complex two-dimensional subspace \(S\) of the matching old bottom singular frame whose entire unit sphere has residual at most \(N^{-20}\).
The [two directional estimates](../claims/Yin_C_F0367_v3.md#five-channels) give \(\inf_\lambda\|(B-\lambda)x\|\ge\rho\) there with \(\rho=N^{-30}\), for all large \(N\) outside the stated old-block exceptions.
For every set \(T\) of at most four coordinates let \(\pi_{T^c}\) remove those coordinates.
The [fixed-degree sparse near-vector bound](../claims/Yin_C_F0186_v42.md#word-spread) gives \(\|\pi_{T^c}x\|\ge\kappa=(C\log^3 N)^{-C'}\) for each unit \(x\in S\), outside further \(O(N^{-J})\) exceptions for any prescribed fixed \(J\).
Indeed a real or imaginary part of \(x\) has norm at least \(1/\sqrt2\); it is a near-vector of the real polynomial \((P_4-w)(P_4-\bar w)\) or its transpose, whose degree-eight highest word has coefficient one.
The polynomial norm guard \(O(N^8)\) times \(N^{-20}\) still tends to zero.
Both properties are simultaneous for all choices of \(S\) at that old block and node.

Choose an orthonormal eigenbasis \(u,v\) of \(\pi_S B|_S\), with real eigenvalues \(\lambda_u,\lambda_v\).
Put \(e=(B-\lambda_v)v\perp S\), so \(\|e\|\ge\rho\).
For real \(g\) the modulus of the projected two-column determinant in this basis is \(|g^{\mathsf T}A g|\), where
\[
 A=\operatorname{sym}\{u(Bv)^{\mathsf T}-v(Bu)^{\mathsf T}\}.
\]
The matrix is complex symmetric under ordinary transpose and has rank at most four.
For \(q=e/\|e\|\), \(A\bar q=\{u\|e\|-v\,q^*(Bu)\}/2\) belongs to \(S\) with norm at least \(\rho/2\).
Let \(T\) index the four largest diagonal entries of \(A\) in absolute value.
Since the diagonal matrix differs from the rank-four matrix \(A\) by \(\operatorname{off}(A)\), its Frobenius tail off \(T\) is at most \(\|\operatorname{off}(A)\|_{\rm HS}\) by best rank-four approximation.
It follows that \(\|\pi_{T^c}A\|_{\rm HS}\le2\|\operatorname{off}(A)\|_{\rm HS}\).
Testing on \(\bar q\) and using the sparse-vector bound for \(A\bar q\) gives \(\|\operatorname{off}(A)\|_{\rm HS}\ge\kappa\rho/4\).
For some distinct \(i,j\) the coefficient \(2A_{ij}\) therefore has magnitude at least \(\kappa\rho/(2n)\), where \(n\) is the old physical dimension.

Condition on all coordinates of \(g\) other than these two.
For independent copies \(g'_i,g'_j\), the four-point alternating difference of the quadratic form is \(2A_{ij}(g_i-g'_i)(g_j-g'_j)\).
The coordinates have a fixed nonconstant real law, so there are \(c_0,p>0\) with \(\Pr\{|g_i-g'_i|\ge c_0\}\ge p\).
With probability at least \(p^2\) the four-point difference has size at least \(c_0^2|2A_{ij}|\).
At least one of its four evaluations then differs from any fixed target by at least \(c_0^2|2A_{ij}|/4\).
By identical marginals, the conditional probability of this deviation in the original draw is at least \(p^2/4\).
This yields a polynomial lower bound with fixed positive success probability for one side of the projected two-column volume, even with arbitrary background-measurable \(S\); the normalized column divides the area by \(N\).
It also exhibits a coefficient of the actual sign-cube polynomial that survives reduction of diagonal squares.
Joint left and right success and a summable multishift failure estimate require further analysis because the two sides use the same raw coordinates.

<a id="quartic-punctured-direction"></a>
## Removing finitely many coordinates from the directional tests

The following strengthening applies on the left with \(B=X^2\) and on the right with \(B=Y\), as required by the augmented matrix.
Prescribe a compact nonreal node and any fixed integer \(L\).
In addition to the old events above, outside summable old-block exceptions one has
\[
        \|\pi_{T^c}(B-\lambda)f\|\ge N^{-30}                     \tag{6}
\]
for every \(|T|\le L\), every complex \(\lambda\), and every unit vector \(f\) in the corresponding singular frame with residual \(\le N^{-20}\).
The failure rates are uniform on the compact set for each prescribed node.
From the sparse near-vector argument just used, simultaneously over \(T\), \(\|\pi_{T^c}f\|\ge\kappa=(C\log^3 N)^{-C'}\) for large \(N\).
Thus on the full polynomial norm guard a violation of (6) requires \(|\lambda|\le N^5\).

On the left condition on \(X\) and use the fixed-vector estimate for \(P_4^*\) in the [two-rectangle proof](../claims/Yin_C_F0367_v3.md#quartic-two-rectangles).
On the right condition instead on \(Y\); the quadratic term in the independent color \(X\) is \(X^2 Y^2f\).
Choose a real or imaginary part of \(Y^2 f\) of norm at least \(\|Y^2f\|/\sqrt2\); the same adjacent two-rectangle difference followed by projection onto its final sites gives an exponentially small probability at width \(c\|Y^2 f\|\) for each fixed input vector and target.
The numerical-range bound \(|{\rm Im}\langle f,P_4 f\rangle|\le K^2 t+K\sqrt t\), now with \(t=\|Y^2 f\|\), gives \(t\ge cN^{-4}\) for a right near-vector on the guard.
Its left counterpart with \(t=\|X^2 f\|\) is the corresponding step of the fixed proof.

Take a complex \(N^{-40}\)-mesh for \(\lambda\) in that polynomial disk, and let \(\lambda_0\) be a nearest mesh point.
Set \(\delta=N^{-\gamma}\) with \(\gamma\) from the thin-slice estimate and \(E=\mathbf 1_{\{|B-\lambda_0|\le\delta^2\}}\).
For \(B=X^2\), the rank of \(E\) is \(O(n/\log^2 N)\) by the two real \(X\)-windows; for \(B=Y\) one \(Y\)-window suffices.
For a violation of (6) the vector \((B-\lambda_0)f\) differs from its \(T\)-supported projection by at most \(2N^{-30}\).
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
## Both two-column areas from the same raw column

On these old-block events the following single-draw estimate works simultaneously for the left and the right frames.
For either choice let \(u,v\) be an orthonormal basis of any two-dimensional tested subspace, and let \(A=\operatorname{sym}(u(Bv)^{\mathsf T}-v(Bu)^{\mathsf T})\) as above.
Fix any \(T\) of bounded size and write \(J=T^c\).
The off-diagonal entries of \(A_{JJ}\) have Frobenius norm at least \(c\kappa^2 N^{-30}\), uniformly over all such choices when (6) and the sparse bound include four further removed coordinates.
To prove this, remove also the four largest diagonal entries of \(A_{JJ}\), leaving \(J'\).
The rank-four approximation calculation above gives \(\epsilon=\|A_{J'J'}\|\le2\|\operatorname{off}(A_{JJ})\|_{\rm HS}\).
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
Its first row and (6) imply \(\epsilon\ge c\kappa^2 N^{-30}\), as required.
Some off-diagonal coefficient on the complement of any such \(T\) thus has absolute value at least \(c\kappa^2N^{-30}/n\).

Let \(D_1(g),D_2(g)\) be the two quadratic forms from any old-measurable tested left and right frames at the node.
Combine their scalar linear factors into row feature vectors \(h_i\in\mathbb C^8\), containing the entries at \(i\) of \(u,v,Bu,Bv\) for each side.
Both quadratic forms are ordinary quadratics of \(\sum_i g_i h_i\), taking the simultaneous conjugates of the area determinants when the coordinates of \(g\) are real.
Choose four disjoint bases in succession, each of maximal volume for the span of the feature rows that remain at the time it is chosen, and remove its rows.
Every row remaining at the end is a linear combination of each earlier basis with coefficients of absolute value at most one by the single-row replacement formula; each basis has size at most eight.
The punctured bounds ensure both forms on the final remainder have an off-diagonal coefficient of size at least \(\eta=c\kappa^2N^{-30}/n\), since at most 32 rows have been removed.
Select the endpoints of one such coefficient for each form, at most four indices in total.
On these variables the product of the two quadratics has some coefficient of magnitude at least \(c'\eta^2\).
Indeed the coefficient norm of the product of two unit-coefficient-norm complex polynomials in at most four variables and of degree at most two each has positive minimum by compactness and absence of zero divisors.
A fixed grid with five real points per variable norms quartics in this fixed dimension by interpolation.
It follows that there is a feature vector \(h\) given by a bounded combination of the selected rows on which the product has magnitude at least \(c''\eta^2\).
Represent this same \(h\) in each of the four removed bases.
The representing coefficients have bounded magnitude and their four supports are disjoint.
By homogeneity the coefficient of \(t_1t_2t_3t_4\) in the product evaluated on \(\sum_{a=1}^4t_a h\) equals \(4!\,D_1(h)D_2(h)\), with \(D_j(h)\) here denoting the quadratic on feature space.
Expanding using the four disjoint supports shows that some degree-four coefficient with four distinct physical indices in \(D_1(g)D_2(g)\) has magnitude at least \(c'''\eta^2\).
Only boundedly many terms occur in this expansion.
This step accounts for cancellations between pairings and requires no independence between the two areas.

Condition on all other coordinates and alternate over independent copies at the four selected indices.
Since the degree is at most four, the alternating difference is exactly this coefficient times the four scalar differences.
Each difference has magnitude at least a fixed \(c_0>0\) with probability at least \(p>0\) for the original nonconstant real law.
The sixteen evaluations and identical marginals give a conditional probability at least \(p^4/16\) that the original product has magnitude at least \(c_0^4 c'''\eta^2/16\).
Intersecting with the polynomial upper bound on the raw norm costs \(O(N^{-3})\) under the original draw.
There both areas separately exceed an inverse power of \(N\) when the product succeeds, because each area is at most a fixed power of \(N\).
The same applies after the \(N^{-1/2}\) physical column normalization, at the cost of \(N^{-1}\) in each area.
Thus adaptive, old-measurable two-dimensional subspaces on both sides can gain two directions from the same actual column with a conditional success probability bounded below independently of size.
The augmented terminal determinant must still handle a possible last single direction and the later columns using their actual post-selection laws.

<a id="quartic-screening"></a>
## Independent starting groups and the terminal quartic proof

The [ordinary-law matching argument](../claims/Yin_C_F0362_v7.md#quartic-screening) increases the punctured coordinate count to order \(n/\log^2 N\).
The resulting many disjoint top-degree coefficients give failure \(n^{-1/2+o(1)}\) for one prescribed original-law test.
This estimate permits eight predetermined starting groups of \(h_N+1\) columns, so the subsequent actual-column law can be analyzed once per fixed ordering.

<a id="quartic-gap"></a>
At an odd initial gap the [truncated and actual augmented matrices](../claims/Yin_C_F0362_v7.md#quartic-gap) share a well-separated bottom line after the first \((r-1)/2\) site additions up to the quantified singular-vector perturbation.
The complementary inverse contains one power of \(1/t_{r+1}\) and the true \(s'_1\det Q\) term survives in the last degree-four polynomial.

<a id="quartic-odd-matching"></a>
The [four distinct-coordinate test](../claims/Yin_C_F0362_v7.md#quartic-odd-matching) keeps the late-to-late kernel bounded after projecting off the rank errors and all early-to-late mixed terms.
This reduces contamination to a multiple of \(s'_1/s'_2\) and supplies top-degree matchings at the odd site.

<a id="quartic-orders"></a>
The [two actual filtrations and area comparison](../claims/Yin_C_F0362_v7.md#quartic-orders) control regular increments of the augmented matrix and then restore the physical sites with the independent columns of the other color.
The [full fixed quartic statement and assessment](../claims/Yin_C_F0362_v7.md#statement) give the model, quantifiers and examination status.
The low-degree finite-feature argument above can also be used for one-step common positive probability when a growing matching has not been established.

<a id="two-powers"></a>
## Two powers beyond the quartic

The [principal-trim proof for \(1+x^p y^q+yx\)](../claims/Yin_C_F0367_v4.md#statement) selects \(p+2\) incoming and \(q+2\) outgoing directions from \(p+q+1\) physical channels.
The [terminal calculation when one power is two](../claims/Yin_C_F0362_v8.md#statement) retains the two-row augmentation for \(q=2\), with \(X_0^p\) in place of \(X_0^2\).
It reaches \(p=2\) by ordinary transpose with exchanged real colors.
Thus \(1+x^2y^3+yx\) is included in the proposed family with the same shift \(w\) and original color laws.

<a id="two-high-powers-exterior"></a>
## The first new exterior when both powers exceed two

For general \(q\ge3\), freezing \(Y\) in the \(p\)-channel pencil with final block \(XY^q\) again gives the exterior first-channel spaces perpendicular to \(V=Y_{JI}\) on the left and \(W=(Y^q)_{JI}\) on the right.
The acyclic auxiliary pivot still eliminates, but its correction to \(M=P_{p,q}(X_0,Y_0)-wI\) is \(B((Y^q)_{JJ}-Y_0^q)\) with \(B=X_0^p\).
For \(q=3\) and \(D=Y_{II}\),
\[
   (Y^3)_{JJ}-Y_0^3=Y_0VV^{\mathsf T}+VV^{\mathsf T}Y_0+VDV^{\mathsf T},
   \qquad
   W=Y_0^2V+Y_0VD+V(V^{\mathsf T}V+D^2).
\]
Introduce one additional old physical channel of dimension \(n=|J|\) and three scalar auxiliary coordinates per omitted site.
The following matrix, conditioned on \(X_0,Y_0,D\), is affine in the independent cross columns of \(V\):
\[
 \begin{pmatrix}
 M&0&BY_0V&BV&V\\
 0&I&-V&0&0\\
 -V^{\mathsf T}&0&I&0&0\\
 -V^{\mathsf T}Y_0&0&-D&I&0\\
 V^{\mathsf T}Y_0^2&V^{\mathsf T}&0&D&0
 \end{pmatrix}.
\]
Indeed for the first-channel variable \(f\) the third and fourth row equations give \(s_1=V^{\mathsf T}f,\ s_2=V^{\mathsf T}Y_0f+Ds_1\).
The second row gives \(z=V s_1\).
The first row thus produces \(Mf+B(Y_0Vs_1+Vs_2)\) plus the \(V\)-border and the final row gives \(V^{\mathsf T}Y_0^2 f+V^{\mathsf T}z+Ds_2=W^{\mathsf T}f\).
These eliminations use identity pivots only.
As a result the absolute determinant equals the desired oblique compressed determinant times \(\operatorname{vol}(V)\operatorname{vol}(W)\) whenever both border matrices have full column rank.
The old augmented block before adding sites is \(\operatorname{diag}(M,I)\); its subunit singular vectors lie in the first physical channel.

The actual left observations at the initial frame thus use \(BY_0g,Bg,g\) and the right observations use \(-g,-Y_0g,Y_0^2g\), for the same real fresh column \(g\).
The mixed left term tests \(Y_0X_0^p f\) at the adjoint near-vector, whereas the two-power principal trim used only polynomials in the separately frozen color there.
Moreover a gap \(r\) now has two possible nonzero remainders modulo three.
The two-row odd-gap comparison does not address these mixed three-direction volumes or both possible residual modes.
This identifies a different augmented problem even after the scalar principal trims are established.

For larger \(q\) the same block path identity gives a linear augmentation at the cost of \(q-2\) old identity channels.
Set \(s_j=(Y^j)_{IJ}f\), \(z_j=V s_j\) for \(1\le j\le q-2\), and \(s_0=0\).
Then
\[
 s_i= V^{\mathsf T}Y_0^{i-1}f+D s_{i-1}
       +\sum_{j=1}^{i-2}V^{\mathsf T}Y_0^{i-2-j}z_j,
 \qquad 1\le i\le q .
\]
This follows by unrolling the \(J\)-row recurrence starting with \((f,0)\).
Use \(s_1,\ldots,s_{q-1}\) as auxiliary unknowns and prescribe \(s_q=0\) as the final border row.
The top correction is \(\sum_{j=1}^{q-1}B Y_0^{q-1-j}V s_j\); adjoining the final \(V\)-column supplies the bordered determinant.
The equations \(z_j=V s_j\) keep every block affine in \(V\) and all auxiliary eliminations have unit determinant up to sign.
The number of auxiliary coordinates added per site has risen to \(q\); neither their original-law initial matching nor a full terminal result for \(\min(p,q)\ge3\) follows from this identity.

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
Each interval contains \(c n\) eigenvalues of \(Y_0\) except with exponentially small failure by the [one-color weak law and row concentration](../claims/Yin_C_F0367_v1.md#thin-spaces).
The raw input map has singular values \(N^{-1/2}(\sum_j|f_j(\lambda)|^2)^{1/2}\) indexed by eigenvalues \(\lambda\) of \(Y_0\).
The [independent-coordinate projection estimate](../claims/Yin_C_F0186_v41.md#flattening) then bounds \(\|\sum_j f_j(Y_0)v_j\|\ge c'\) outside \(Ce^{-cn}\) conditionally on that old block.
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

For the outer \(p\)-channel pencil with final block \(XY^q\) the actual left and right physical normals are those of the [short-power terminal proof](../claims/Yin_C_F0362_v8.md#exterior), with \(Y^q\) replacing \(Y^2\) in the extra right normal.
The scalar pole gives the two vectors with entries \(\{y,1,x,\ldots,x^{p-1}\}\) and \(\{1,y^q,xy^q,\ldots,x^{p-1}y^q\}\).
For \(p>q\), a nontrivial relation in the second list implies \(y^q\in\mathbb C(x)\), hence \(y=(w-1-x^p y^q)/x\in\mathbb C(x)\); the first list is independent by the same nonrationality of \(y\).
For \(p=q\) both lists become distinct Laurent powers of \(x\) on the chosen branch.
For the regular \(q\)-row augmented updates above the row and column residue lists, up to signs and permutation, are \(\{1,y,\ldots,y^{q-1}\}\) and \(\{1,x^p,x^p y,\ldots,x^p y^{q-2}\}\).
The explicit old identity channels contribute polynomial terms and no poles.
For \(p>q\) a relation in the second list would give \(x^p\in\mathbb C(y)\) and hence \(x=(w-1-x^py^q)/y\in\mathbb C(y)\).
For \(p=q\), the second list consists of the powers \(0,-q,\ldots,-2\) of \(y\) on the chosen branch.
In both cases the corresponding lists give simultaneous invertible evaluation matrices by choosing points on the same smooth analytic branch, as in the [node-supported detector](../claims/Yin_C_F0362_v8.md#residues).
Summing the scaled residues and isolating distinct nodes supplies the requisite invertible **regular-step** direction in each coefficient image.
This does not give independent coefficients for all entries of the \(q\)-by-\(q\) array: in the commuting residue alone, several products \(x^p y^{i+j}\) already coincide.
The mixed initial projected columns, partly filled \(q\)-direction sites and their actual residual Schur coefficients remain open for \(p,q\ge3\).

For a fixed projection test there is a stronger algebraic fact even without that entrywise independence.
Write \(r,l\) for the \(q\)-dimensional augmented residue column and row above and take fixed maps \(A:\mathbb C^q\to\mathbb C^b,\ D:\mathbb C^b\to\mathbb C^q\) of rank \(b\le q\).
The \(b\) functions in \(A r\) are independent on the chosen branch, as are the \(b\) functions in \(lD\), by their respective full-list independence.
There exist \(b\) simultaneous evaluation points making both \(b\)-by-\(b\) evaluation matrices invertible.
For their sum of residue matrices \(H\), this means \(\det(AHD)\ne0\).
In particular, in a formal partially filled border \(\left(\begin{smallmatrix}0&L\\R&H\end{smallmatrix}\right)\), if the \(s\) rows of \(L\) and \(s\) columns of \(R\) have rank \(s\), its remaining auxiliary determinant needs just the compression from \(\ker L\) to \((\operatorname{ran}R)^\perp\) of dimension \(q-s\).
The algebraic residue span can detect this one fixed compression.
Transferring that observation to the physical mixed column tests, with their actual shared draw and error terms from the \(s\) small singular values, is a further probabilistic and quantitative problem.

<a id="many-power-initial-volume"></a>
## Distinct-coordinate coefficients for a full initial site

There is a way to test a complete \(q\)-direction initial site using the single original real column.
It requires a punctured directional estimate on each tested frame, and it gives the original-law failure exponent of the two-direction argument for every fixed \(q\).
In the augmentation above the right side already meets this requirement for every \(p,q\ge2\).

Write \(d=p+q,\ D=d+5,\ b_N=\lfloor n/\log^2N\rfloor\) and work on a fixed compact nonreal region with \(n\sim N\).
For every normalized complex polynomial \(F\) of degree at most \(q-1\) (Euclidean coefficient norm one), every \(|T|\le b_N\), and every unit right scalar vector \(f\) with residual at most \(N^{-12D}\), the original old block satisfies
\[
                    \|\pi_{T^c}F(Y_0)f\|\ge N^{-30D}
                    \tag{5}
\]
outside a summable exception, uniformly in the chosen shift there.
In fact, use a coefficient mesh \(N^{-40D}\) on the normalized sphere and let \(F_0\) be the nearest mesh point.
On the guard \(\|Y_0\|\le N^2\), its substitution changes the tested vector by \(o(N^{-30D})\).
By the [polynomial sublevel interpolation and real-center counts](../claims/Yin_C_F0367_v4.md#directions), the spectral projection \(E=\mathbf 1_{\{|F_0(Y_0)|\le N^{-4D}\}}\) has rank \(O_d(n/\log^2N)\) uniformly over the mesh.
On its complement use the spectral inverse of \(F_0(Y_0)\), whose norm is at most \(N^{4D}\).
If (5) fails, \(f\) lies within \(2N^{-26D}\) of
\[
 \operatorname{ran}E+
 (F_0(Y_0)|_{E^\perp})^{-1}(I-E)\mathbb C^T .
\]
This space is determined before drawing \(X_0\) and has dimension at most \(\operatorname{rank}E+|T|\).
The union over \(T\) costs \(\exp(O(n\log\log N/\log^2N))\), the polynomial mesh costs a power of \(N\), and the \(N^{-12D}\)-nets of the normalized vectors in these spaces cost \(\exp(O_d(n/\log N))\).
As in the [independent-color rectangles](../claims/Yin_C_F0367_v4.md#rectangles), the assumed scalar residual forces \(\|Y_0^q f\|\ge N^{-3D}\) on the separate original norm guard.
Its nearby unit net vector keeps at least half that width, whereas its scalar residual at a nearby shift is \(O_d(N^{-12D+2d})\).
The exponential conditional failure for a fixed vector absorbs the described nets, a polynomial mesh for the shift, and the prescribed near-full minors.
The low-count and full norm exceptions are added at their original marginal probabilities.
The same argument with the roles exchanged gives the punctured estimate for normalized pure polynomials of \(X_0\) of degree at most \(p\) on the left.

Here is the deterministic transfer from (5) to coefficients.
For a selected \(q\)-dimensional old test frame let \(A(g)\) be its \(q\)-by-\(q\) projected border matrix, linear over \(\mathbb C\) in a formal column \(g\in\mathbb C^n\).
Conjugates of the fixed frame entries are absorbed in the coefficients.
Assume its coordinate matrix norms are bounded by \(N^C\), and, for every \(|T|\le b_N\), unit \(v,d_0\in\mathbb C^q\), suppose that the linear form \(v^*A(\cdot)d_0\) has coefficient norm at least \(N^{-C}\) outside \(T\).
The right physical observations \(g^{\mathsf T}Y_0^j f\), \(0\le j<q\), have precisely this property by (5), also after choosing any \(q\)-frame predictably inside the old scalar bottom space.
On the left the required lists are \(f,X_0^p f,Y_0X_0^p f,\ldots,Y_0^{q-2}X_0^p f\).

Fix an already punctured set of size at most \(b_N-q^3\).
Among the vectorized \(q^2\)-entry coordinate matrices outside it, choose a basis maximizing the absolute determinant in orthonormal coordinates on their span.
Delete the chosen indices and repeat \(q\) times, allowing the dimension of successive spans to drop.
These \(q\) bases are disjoint, and the remaining set \(J'\) has suffered at most \(b_N\) deletions in total.
For each fixed unit \(d_0\), \(A(g)d_0\) with standard circular complex Gaussian \(g\) on \(J'\) is a complex Gaussian vector whose covariance has least eigenvalue at least \(N^{-2C}\).
Its density gives \(\Pr(\|A(g)d_0\|\le 2t)\le C_q (N^Ct)^{2q}\).
With probability at least \(3/4\) the vector \(g\) has norm at most \(2\sqrt n\) and then \(\|A(g)\|\le N^{C_1}\), increasing \(C_1\) in terms of \(C,q\).
Unit complex directions modulo phase have a net of size \(O_q((N^{C_1}/t)^{2q-2})\) at mesh \(t/(2N^{C_1})\).
Indeed choose the largest coordinate as positive real and use the other \(q-1\) complex coordinates divided by this one as a bounded chart followed by normalization.
Taking \(t=N^{-C_2}\) with \(2C_2>2qC+(2q-2)C_1+2\) makes the small-ball union less than \(1/4\).
There exists a single formal \(g\) on \(J'\) with \(\|g\|\le2\sqrt n\) and \(|\det A(g)|\ge t^q\).

Every coordinate matrix on \(J'\) expands in each of the \(q\) previous bases with coefficients of modulus at most one by the maximal determinant and Cramer's rule.
In each basis \(j\) realize the same matrix \(A(g)\) as \(A(z_j)\), with \(z_j\) supported on that basis and maximum coordinate at most \(\|g\|_1\le 2n\).
The coefficient of \(t_1\cdots t_q\) in \(\det A(\sum_jt_j z_j)\) equals \(q!\det A(g)\).
Disjoint supports and the degree \(q\) show that only \(q\)-distinct-coordinate monomials of the original polynomial contribute to this coefficient.
There are at most \((q^2)^q\) terms, with each coordinate product of size at most \((2n)^q\).
Consequently one such coefficient outside the original puncture has magnitude at least \(N^{-C_3}\), for constants depending on the fixed data.
The complex Gaussian vector and the \(z_j\) were only tests of deterministic polynomial coefficients.

Greedy deletion therefore produces \(c_q n/\log^2N\) disjoint coefficients, before exposing the new physical column.
The [two-copy sign selection and interval estimate](../claims/Yin_C_F0362_v7.md#quartic-screening) applies without change in quantifiers at this fixed degree \(q\): one real projection retains a positive fraction, and each set survives the independent endpoint differences with fixed positive probability.
Restoring the column normalization \(N^{-q/2}\), the true projected absolute determinant exceeds \(N^{-C_4}\) outside conditional \(n^{-1/2+o(1)}\) failure.
If both old frames meet the punctured bound then a union bound gives both gains on the very same new column.
Thus full \(q\)-direction steps of the initial gap have an unconditional usable right estimate and a precise missing mixed left estimate when \(q\ge3\).
This transfer does not supply the partial final site at remainders \(1,\ldots,q-1\).

<a id="cubic-cubic-mixed-obstruction"></a>
## A mixed alignment compatible with both pure-power guards

For \(p=q=3\) the left mixed initial-site estimate can fail on a bounded deterministic real symmetric pair, even when both singular kernels are simple and the punctured pure-power tests hold on both complete near-kernels.
The shifts in this construction include a planar open set.
It isolates the extra probabilistic input required by the displayed augmentation.

Work first over \(\mathbb C^4\).
Take \(X=\operatorname{diag}(-2,-1,1,2)\), \(a=(1,1,1,1)^{\mathsf T}/2\) and \(e=X^3a\).
For real \(\tau,b\) near \(0,1\) set
\[
 g_1=(-1/6,1/3,-1/3,1/6)^{\mathsf T},\qquad
 g_2=(1/6,-4/3,4/3,-1/6)^{\mathsf T},\qquad
 g=g_1+(\tau+ib)g_2,\qquad z=\|g\|^2+\tau+ib .
\]
Then \(a^*g=e^*a=e^*Xg=0\), \(e^*g=1\), and \(a^*Xg=\tau+ib\).
Let \(U=[e,a,g]\) and \(V=[a,g,za-Xg]\).
The columns of \(U\) are independent since \(a\) is even under reversal and the odd vectors \(e,g\) are independent at this parameter and nearby.
For the Hermitian completion observe that the off-diagonal pairings of \(U^*V\) in positions \(12,13,23\) are \(1,0,\|g\|^2\), with the corresponding conjugate transposes identical, and its diagonal entries are \(0,0,-g^*Xg\).
Using \(L=V(U^*U)^{-1}U^*\) and \(R=I-U(U^*U)^{-1}U^*\), put
\[
                               Y=L+L^*R+R .
\]
Indeed \(L(I-R)=L\), and the compression of \(L\) to \(\operatorname{ran}U\) is Hermitian since \(U^*V\) is.
It follows from the two complementary blocks that \(Y=Y^*\) and \(YU=V\).
Thus \(Y X^3a=a,\ Ya=g,\ Yg=za-Xg\), giving
\[
          (Y^3X^3+XY)a=za,\qquad (YX^3-I)a=0 .
\]
For \(K=X^3Y^3+YX\) this identifies the left kernel at \(w=1+\bar z\) for the polynomial \(I+K\).

Here are exact nonvanishing certificates for the corresponding right kernel on this same block.
At \((\tau,b)=(0,1)\) the entries belong to \(\mathbb Q(i)\) and \(z=35/9+i\).
Reduce the displayed formulas modulo \(101\), with \(i\mapsto10\); to take a conjugate, first change \(i\) to \(-i\) in the rational formula.
The denominators in \(Y\) are invertible under this evaluation.
The matrices \(Y\) and \(K-\bar zI\) reduce respectively to
\[
 \begin{pmatrix}80&25&48&52\\55&76&93&53\\98&59&76&96\\100&2&25&72\end{pmatrix},
 \qquad
 \begin{pmatrix}70&45&94&8\\7&2&55&11\\26&69&74&76\\99&86&80&6\end{pmatrix}.
\]
The first column \(h\) of \(\operatorname{adj}(K-\bar zI)\) reduces to \((24,69,16,85)^{\mathsf T}\), so the kernel has dimension one and this column is an actual right kernel vector.
The determinants with columns \([a,Xa,X^2a,X^3a]\) and \([h,Yh,Y^2h,Y^3h]\) reduce to \(55\) and \(57\), respectively.
For the conjugate block \(\det(\bar K-\bar zI)\) reduces to \(42\); one can use \(Y^{\mathsf T}\) for \(\bar Y\) in this computation.
Thus, after replacing each Hermitian matrix by its realification \(\left(\begin{smallmatrix}\Re H&-\Im H\\\Im H&\Re H\end{smallmatrix}\right)\), the decomposition into the original four-dimensional sector and its conjugate leaves precisely these left and right kernels at the specified shift.
Their pure-power estimates of degrees through three are strict by the two Krylov determinants, whereas the left mixed test has an exact null direction with coefficients proportional to \((-1,0,1)\) on \(a,X^3a,YX^3a\).
All nonvanishing determinants remain nonzero in a neighborhood of \((0,1)\).
Since \(\partial_\tau\Re z=1+2g_1^{\mathsf T}g_2=-8/9\) there and \(\Im z=b\), the real inverse function theorem gives an open set of shifts, with uniform positive bounds on a smaller compact neighborhood.

To keep both near-kernels spread in arbitrarily large dimension, put \(n=8k\) and embed \(\mathbb R^8\) isometrically by \(Jv=v\otimes\mathbf1_k/\sqrt k\).
Use \(JX_{\mathbb R}J^{\mathsf T}\) and \(JY_{\mathbb R}J^{\mathsf T}\) as the physical pair.
On the orthogonal complement the polynomial is the identity; at the chosen shifts its lower singular bound is \(|1-w|\).
On the embedded block the second ascending singular value stays bounded below on the smaller neighborhood.
Every unit vector with residual \(\delta\) is therefore within \(O(\delta)\) of the corresponding unit kernel line, up to phase.
Deleting a physical set \(T\) costs at most \(|T|\|v\|^2/k\) in squared norm for \(Jv\).
In particular normalized pure polynomials of degrees at most three retain a constant norm on each required side after any \(\lfloor n/\log^2 n\rfloor\) erasures and sufficiently small residual.
The left mixed relation survives identically on the same pair.
Taking three orthogonal copies of the eight-dimensional block before the flat embedding makes the entire left and right kernels at the shift three-dimensional.
The same lower bound for each normalized pure polynomial holds on every unit vector in the corresponding three-dimensional kernel, since the three squared norms add on orthogonal blocks.
The previous flat embedding and the spectral gap on the kernel complement again give the punctured near-vector bounds in the large physical system.
For every left kernel vector \(u\) one has \(YX^3u=u\).
In any basis of the three-dimensional left kernel the projected columns \(X^3Yg\) and \(g\) therefore agree for every real fresh column \(g\), by adjunction.
The actual left three-column determinant is identically zero despite the two full pure-power guards.
This construction has deterministic dependent entries and supplies no probability estimate for independent Wigner arrays.

<a id="many-power-spare-corners"></a>
## Two pure directions and a complementary Schur corner

For the mixed obstruction above the two pure incoming columns \(I,B=X_0^p\) and two pure outgoing rows \(I,Y_0\) still suffice at the algebraic level if the remaining \(q-2\) directions of each site are tested through the old top inverse.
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
This structured direction has zeros on the active rows and columns, which will isolate their pure overlaps even if all the omitted mixed linear columns align.

<a id="many-power-boxes"></a>
## A projected initial comparison with many original columns

For a fixed regular old node let \(r\le2h\) be the largest gap \(t_r<N^{-Ah}t_{r+1}\) and put \(l=\lceil r/2\rceil\).
Take \(l\) sites in specified order with \(s_j=2\) except \(s_l=1\) if \(r\) is odd, so \(\sum_j s_j=r\).
At \(r=0\) the old determinant already supplies the initial product.
Use the affine \(q\)-coordinate augmentation above, with old block \(\operatorname{diag}(M,I,\ldots,I)\); all \(q-2\) extra old identity channels have size \(n\).
Suppose the singular gap is below one on the bottom side, so its \(r\) singular vectors are scalar physical vectors.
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
This is the [finite-corner transfer](../claims/Yin_C_F0351_v8.md#ratios) and [basis-patch formulation](../claims/Yin_C_F0363_v4.md#patches) for the explicit rational kernels of the augmentation; below it is used only at its fixed-node, fixed-degree scope.
Inter-site **unsymmetrized** kernels need no lower bound; their linear measurements against earlier probes can simply be set to zero.
The deterministic construction now shows exactly how this input and the original punctured pure guards suffice.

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
This follows also by Carathéodory after scaling by the ball radius.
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

Restoring \(S_r\), a terms group containing \(a\ge1\) old bottom entries has only \(2(r-a)\) early linear slots.
Exactly \(a\) additional early–early quadratic factors must occur: mixed early–late and unmatched late–late factors vanish.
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
Using, for instance, 40 disjoint predetermined starting groups would make this group loss \(n^{-5+o(1)}\) conditional on their common old matrix, without conditioning later regular updates on a winning ordering.
The adjacent-gap cost from the original principal trims remains \(O(h^3\log N)\).
The complete fixed-power application still needs the explicit joint kernel/finite-corner check for the affine augmented pencil and both filtrations of the final restoration.

<a id="mixed-real-pseudovariance"></a>
## Transpose kernels when a fresh color has only one real direction

The [all-input principal result](../claims/Yin_C_F0367_v7.md#statement) already covers every complex upper law with finite second moments, including any fixed phase line.
For the [ordinary terminal construction](../claims/Yin_C_F0362_v12.md#statement), when the fresh upper law is real or purely imaginary its physical column can instead be written \(g=e^{i\theta}r\) on taking all omitted sites last, with one original real scalar per site.
The same-site sesquilinear quadratic entries then become \(r^{\mathsf T}K r\), so their actual symmetric kernel is \((K+K^{\mathsf T})/2\).
In particular finite \(\bar X,\bar Y\), as well as \(X,Y\), occur in its real and imaginary parts; they are not additional independently sampled old colors.

Suppose \(\rho_c=\mathbb E\xi_c^2\) is real for both colors.
For a color with \(-1<\rho_c<1\), the real and imaginary centered components have zero real covariance and strictly positive variances.
On the original strict upper edges take the real symmetric matrix with its real component and the Hermitian pure-imaginary matrix with its imaginary component, normalized by their respective standard deviations.
They have a joint independent-standard-semicircular limit, jointly with the normally independent other colors and the deterministic coordinate projections used by the physical corners.
In fact in the bounded centered trace expansion the only leading tree walks traverse each edge twice in opposite directions.
The two same-component contractions give unit variance, and cross-component contractions vanish in either orientation by the zero real covariance.
Independence is needed only between different unordered edges and different original colors.
With a finite raw cutoff taken on the whole complex entry, any nonzero centering/covariance perturbation at this cutoff tends to zero as the cutoff grows; equivalently whiten the bounded two-component raw vector at each fixed cutoff before the tree comparison.
The normalized Hilbert--Schmidt error tends to zero with cutoff for the normalized original tuple, and finite-rank row-group concentration continues to hold even though its two components at one edge are dependent.
The [fixed-coordinate finite comparison](../claims/Yin_C_F0351_v6.md#physical-corners) therefore applies to this joint tuple, including compact real coefficient bases and a finite number of rational inverse kernels and their adjoints.
Putting all the actual diagonal noise into the symmetric real component and zero into the imaginary one changes none of its limiting tree contractions.
In these old variables \((x,\tilde x)\) for \(X,\bar X\) is an invertible linear change of two free standard semicirculars if \(|\rho_x|<1\); equivalently they have scalar semicircular covariance \(\left(\begin{smallmatrix}1&\rho_x\\\rho_x&1\end{smallmatrix}\right)\).
The same holds for \(Y\).
This argument with two independent scalar semicircular axes does not follow from a nonreal \(\rho_c\): the opposite edge orientations then give conjugate mixed contractions.

For \(\rho_c=1\) the upper law is real and \(\bar X=X\) holds exactly, including its original real diagonal.
For \(\rho_c=-1\) the upper is purely imaginary; with zero diagonal \(\bar X=-X\) holds exactly.
For the latter type impose zero diagonal in this calculation.
With an arbitrary real diagonal the equality is only \(\bar X=-X+2\operatorname{diag}X\).
The small normalized diagonals in the limiting tree law do not imply the exact finite kernel identities needed in the terminal coefficient boxes.

For a fresh one-dimensional real or imaginary law the scalar kernel real and imaginary parts are respectively
\[
     (K+K^{\mathsf T}+\bar K+K^*)/4,\qquad
     (K+K^{\mathsf T}-\bar K-K^*)/(4i).
\]
They are real symmetric matrices expressed in the exact tuple \(X,\tilde X,Y,\tilde Y\).
At commuting points the four terms have their respective poles at level \(w\) in \((x,y)\), level \(w\) in \((\tilde x,\tilde y)\), level \(\bar w\) in \((\tilde x,\tilde y)\), and level \(\bar w\) in \((x,y)\).
If one of the two colors has \(-1<\rho_c<1\), its partner variable \(\tilde x\) or \(\tilde y\) can be specified freely in the formal semicircular free field, independent of \(x,y\).
For a generic original point on a chosen simple level, varying this partner avoids the finitely many forbidden partner levels at the whole tested node tuple.
Indeed the polynomial in that companion variable has nonzero top coefficient except at finitely many values of the other variable; vertical or horizontal components at one of these exceptional coordinates require an exceptional fixed level, which may be excluded.
The original residue then survives with its known fixed factor, and its conjugate and transpose partners have zero residue.
This recovers the inner complementary and regular directions and the outer detector of [the polynomial-factor](../claims/Yin_C_F0362_v10.md#spare) and [generic coefficient-array](../claims/Yin_C_F0362_v11.md#inner-image) calculations.
Outer evaluation points can be perturbed slightly from the finite data \(x_i=i\) along their smooth branches, preserving their nonzero determinant.

If both laws are on the real or purely imaginary axis with the exact diagonal conventions above, put \(\tilde x=\epsilon_x x,\ \tilde y=\epsilon_y y,\ \epsilon_c\in\{1,-1\}\).
The fully real case has already been treated.
For a nontrivial sign flip suppose the commuting polynomial \(P^{\rm com}(x,y)\) differs from its sign transform \(P_\epsilon(x,y)\).
Only finitely many levels \(w\) can then have \(P^{\rm com}-w\) and \(P_\epsilon-w\) sharing an irreducible plane-curve component: it must divide the fixed nonzero polynomial \(P^{\rm com}-P_\epsilon\), and each of that polynomial's finitely many irreducible factors can divide at most one \(P^{\rm com}-w\).
To handle a different node \(v\), the resultant in \(x\) of \(P^{\rm com}-u\) and \(P_\epsilon-v\), over the independent formal parameters \(u,v\) and \(y\), is nonzero.
Indeed a root of the first polynomial is algebraic over \(\mathbb C(y,u)\), while \(v\) is algebraically independent.
A nonzero coefficient in \(y\) therefore cuts out a proper algebraic bad locus in \((u,v)\); horizontal factors invisible in this elimination can arise only at finitely many levels where a top coefficient in \(x\) vanishes identically on such a component.
The bad locus also remains a real null set when \(v=\bar u\), since the polynomials in \(u,\bar u\) are linearly independent as functions of the real and imaginary coordinates.
Analogous eliminations handle distinct or conjugated members of a separated parameter tuple.
Away from these loci, generic original simple residues avoid every partner pole on the sign-flipped curve.
For the outer proof, on each of the finitely many chosen smooth branches one can make a sufficiently small independent perturbation of \(x_i\) to avoid the finitely many intersections, keeping the divided-difference determinant nonzero.
The sign-breaking condition itself is open on rectangular arrays and intersects the known nonempty generic set since at least one nonconstant coefficient changes under any nontrivial sign flip.
For factors whose commuting polynomial is invariant under the sign flip, coincident transpose residues may cancel: e.g. simultaneous minus signs at two cubic powers preserve the level and the term \(x^3 y^{q-1}\) is odd at \(q=3\).
No general terminal conclusion for this invariant case follows from pole separation.

The fresh planar colors still use the [two-dimensional Schur and physical-site matching theorem](../claims/Yin_C_F0363_v5.md#statement); the one-dimensional fresh colors use the original real Fourier and fair-selector estimates on their recovered actual symmetric kernels.
The old finite-input dependencies in this reasoning are genuine identities when the one-dimensional axes obey the exact diagonal conventions.
The physical norm floors and pure-direction input estimates use only the principal theorem's full support-space result.
For \(g=e^{i\theta}r\), the early linear observations have constant phases on the left and right and the quadratic forms above have no such phase, so the real formal and disjoint-box comparisons keep their thresholds.
For a mixed pair the upper- and lower-half-plane arguments must be made separately or transferred via conjugation of the original laws.
This mixed-axis argument still needs independent full-chain review; a nonzero diagonal on the pure-imaginary color, arbitrary one-dimensional phases and a nonreal companion pseudo-variance remain beyond the scope just established.

<a id="mixed-background-corners"></a>
## An arbitrary planar partner beside a real or purely imaginary axis

The full two-dimensional companion need not have real pseudo-variance if the other color has a standard signed axis and its exact finite relation \(\bar X=\pm X\).
In this paragraph \(X\) is real symmetric with any original real diagonal, or pure-imaginary Hermitian with zero diagonal, and \(Y\) has any positive definite real covariance \(Q\) on its upper entries with arbitrary original real diagonal.
The colors are independent.
The point needing a new check is the finite-corner lower count for nonscalar real symmetric rational kernels in the exact variables \(X,Y,\tilde Y=\bar Y\), seen by an incoming column of the signed-line color.
The ordinary two-dimensional fresh column uses only the already verified Hermitian parts.

For comparison of old moments only, split \(Q=Q_0+qI_2\) with \(q>0,\ Q_0\ge0\).
Use a Hermitian Gaussian residual \(D_N\) formed from independent planar upper vectors of covariance \(Q_0\), and add an independent circular Hermitian Gaussian color \(G\) with matching covariance \(qI_2\).
Take \(D_N,\bar D_N\) as two background matrices; they can be arbitrarily correlated and need not form a scalar free pair.
Their operator norms have bounded moments and a fixed norm cutoff with exponentially small failure, by fixed sphere nets for the centered Gaussian Hermitian quadratic forms on the complex unit sphere.
At each unit vector the quadratic variance is \(O(1/N)\) regardless of the within-edge covariance.
The diagonal can be set to zero here; original diagonals have negligible normalized size at the fixed-moment transfers, with the finite signed-axis identity imposed exactly on the original samples.
The single signed-line color \(X\) can be replaced in these moment tests by an independent normalized GOE or pure-imaginary skew Gaussian as appropriate; continue to put its formal partner equal to \(\pm X\).
The centered joint moment expansion with any fixed deterministic *diagonal* panel projections has the same limit for these Gaussian comparisons and for the original arrays.
Indeed leading walks are trees traversed once each way per edge, using exactly the original real covariance, with the correct upper or lower orientation in each mixed contraction.
At bounded raw truncation first match the components' actual centered covariance by an invertible linear correction on their support, tending to the identity as the cutoff grows.
The original two-moment normalized Hilbert--Schmidt truncations, spectral clipping, and upper-row-group concentration then transfer the usual fixed-polynomial singular tests.
There is no assertion that the oriented residual \(D_N,\bar D_N\) is asymptotically free from those panels.

Take any subsequence and pass further to convergent joint moments of the two uniformly bounded Gaussian backgrounds and the needed deterministic panel matrix units.
The equal-sized panels have matrix units by identifying their physical coordinates in any order; at most a fixed number of leftover sites are negligible in normalized trace.
These nondiagonal matrix units are needed only on the Gaussian side, while the singular counts on the original side use diagonal panel projections.
One may first use a fixed high operator truncation of the Gaussian background and discard the exponentially rare complement.
The positive trace limit gives a bounded tracial representation \(\mathcal A\), after removing the null part of its trace, containing these matrix units and the two backgrounds.
The Gaussian noise \(G,\bar G\) tends jointly to two free standard semicirculars after rescaling, freely from the whole background; \(X\) contributes another such independent variable.
Here is a direct mixed-moment reason.
Write \(G\) and its conjugate as fixed orthogonal combinations of an independent real symmetric and pure-imaginary skew Gaussian of the same variance.
The signed color contributes another independent Gaussian Hermitian variable of one of these two types.
Use GOE diagonal variance two in the symmetric auxiliary Gaussian or zero as above; their difference is negligible in normalized moments.
For each normalized species the covariance is \(N^{-1}(\delta_{il}\delta_{jk}+\epsilon\,\delta_{ik}\delta_{jl})\) for suitable \(\epsilon=1\) or \(-1\).
Conditional on bounded deterministic backgrounds, Gaussian integration by parts on a normalized trace word pairs the first Gaussian with each occurrence of its species.
The first covariance term splits the trace into the two normalized traces of the segments, and the second is \(N^{-1}\) times a normalized trace of a transposed segment times the other segment.
The latter is \(O(1/N)\) at each fixed degree by Gaussian norm moments.
Conditional fluctuations of the split traces can be dropped: the sum of squared derivatives of each normalized trace word has expectation \(O(1/N^2)\), since each differentiated raw Gaussian contributes \(1/(N\sqrt N)\) times an entry of a remaining matrix product of expected squared Frobenius norm \(O(N)\).
The Gaussian Poincaré inequality gives that variance bound, with constants uniform over bounded backgrounds.
Iterating the leading split is the scalar free Wick recursion relative to the background traces.
Consequently conditionally expected trace words equal their free Wick expressions in *sample background traces* up to \(o(1)\).
In passing to a limit of the background one can choose its tracial limit with deterministic trace words: its own Gaussian normalized trace words with fixed matrix units have the same \(O(1/N^2)\) variance by the derivative estimate, or take an almost-sure convergent subsequence of those concentrated words.
Thus the limiting three primitive Hermitian variables can be written
\[
                x=s_0,\qquad y=d_1+\sigma s_1,\qquad
                   \tilde y=d_2+\sigma s_2 ,
\]
with \(\sigma=\sqrt{2q}>0\), \(d_1,d_2\in\mathcal A\) bounded selfadjoints, and three standard semicirculars free from \(\mathcal A\) and each other.
This only models the old tuple's tracial limit.
The \(Y\)-column in its actual filtration remains the original possibly atomic, anisotropic complex sample.

The finite tracial [full affine pencil estimate under arbitrary semicircular shifts](../claims/Yin_C_F0352_v1.md#statement) now gives a nonzero corner for every nonconstant Hermitian rational kernel \(R(x,y,\tilde y)\) of the real signed-line basis, regular as a formal expression at the origin.
To prove the corner assertion, take \(m\) equal-panel matrix units \(e_{ij}\), put \(\mathcal B=e_{11}\mathcal A e_{11}\) with its normalized trace, and express matrices by entries \(e_{1i}Z e_{j1}\).
The blocks of one scalar semicircular free from \(\mathcal A\) have a standard Hermitian Gaussian moment description over \(\mathcal B\).
Indeed a pair of blocks \(e_{1i}s e_{j1},e_{1k}s e_{l1}\) evaluated with \(b\in\mathcal B\) between them contracts to \(\delta_{il}\delta_{jk}\tau_\mathcal B(b)e_{11}/m\), and repeated pairings obey the same recursion.
Thus the \(m\) diagonal entries and the \(m(m-1)\) appropriately rescaled Hermitian real and imaginary parts of the upper entries are a scalar semicircular family free from \(\mathcal B\).
The three primitive variables give independent such families.
Their fixed positive scales stay bounded away from zero at this fixed \(m\).
Each entry of the three shifted variables now has exactly the form of these free semicircular axes plus not necessarily commuting Hermitian background coordinates, after expressing upper block entries by their Hermitian real and imaginary parts.

Formally substitute full generic Hermitian \(m\)-by-\(m\) matrices in the three variables of \(R\).
For any \(i\ne j\) the resulting scalar \((i,j)\) entry is a nonzero free rational expression in those \(3m^2\) selfadjoint block variables.
To verify nonvanishing, evaluate at zero background on actual scalar semicirculars free from the matrix units: the [distinct free-panel criterion](../claims/Yin_C_F0351_v9.md#kernels) gives a nonzero corner because \(R\) is nonscalar, and the preceding block Wick rule realizes this evaluation on precisely the generic variables just used.
Every denominator remains nonzero in the corresponding full matrix sense by its evaluation at that same unshifted free system.
A nonzero scalar rational expression with these full denominators has a full scalar-coefficient affine realization and full augmented Schur realization over the free field, by linearizing its finite expression; equivalently use the full-linear evaluation criterion.
Apply C0352v1 to the full linear pencils at the actual shifted \(3m^2\) block coordinates of \(\mathcal B\).
They remain invertible in the affiliated algebra, so their scalar Schur expression, the desired \((i,j)\) entry, is nonzero (in fact invertible in that corner).
All rational zero relations in the three primitive formal variables hold exactly on the original finite tuple wherever regular.

For a fixed compact parameter patch and its real unit coefficient sphere this gives a uniform positive-fraction singular lower margin for the bounded approximants, even across unknown background subsequential models.
Otherwise take a contrary subsequence with the parameters and unit coefficients converging and the candidate corner tending to zero in singular measure.
Extract a background model as above.
All denominators are adjoints, conjugates or ordinary transposes of the original \(P(X,Y)-w\) for a member of the finite tuple.
Their singular laws have the usual unbarred free limit for that member or its conjugate, without a zero atom and uniformly in compact parameters by continuity in measure.
Hence a fixed small regularizing cutoff costs arbitrarily small rank in every compared model; fixed bounded outside-word truncations and regularized polynomial approximation identify the limiting rational corner.
It would vanish there, contrary to the shifted full-pencil argument.
This also permits arbitrarily small fixed fractional error ranks and bounded approximant norms at the eventual positive counts, followed by the usual physical upper-row concentration for old-block exceptions.
The pole and conjugate separation then use the *freely varying formal* companion \(\tilde y\), never an independence assumption on \(D_N,\bar D_N\).
The checked one-real-direction and true planar border tests give the same conditional determinant comparisons as in the real-pseudo-variance construction.
This local argument does not assert an independent scalar free partner for the full input itself at nonreal pseudo-variance.

<a id="one-oblique-line"></a>
## One oblique line and a companion with real pseudo-variance

Suppose the first original upper law is \(e^{i\theta}\eta\) for a centered real variable \(\eta\) of variance one and \(\sin(2\theta)\ne0\).
Take the second color to be either a real line with arbitrary real diagonal, a purely imaginary line with zero diagonal, or a full plane with real pseudo-variance and arbitrary real diagonal.
The first color allows its original arbitrary real diagonal \(D_X\), already divided by \(\sqrt N\).
With \(T\) the normalized strictly upper array of \(\eta\)'s plus \(D_X/(2\cos\theta)\), the two exact finite variables are
\[
 X=e^{i\theta}T+e^{-i\theta}T^*,\qquad
 \widetilde X=\bar X=e^{-i\theta}T+e^{i\theta}T^* .
\]
The two-by-two complex change of coordinates has determinant \(2i\sin(2\theta)\).
The equalities use the reality of the finite upper entries of \(T\).
The comparison below uses an auxiliary complex Gaussian triangle only to compute old tracial limits.
For the other color use one Hermitian axis with \(\widetilde Y=\pm Y\) or the invertible real-linear combination of two Hermitian axes in the [real-pseudo-variance construction](../claims/Yin_C_F0362_v13.md#joint).

Fix \(m\) consecutive panels of equal size in the induced order of the old indices, leaving at most \(m-1\) indices aside.
The normalized traces of fixed words with only the diagonal panel projections inserted have the same limits as those for a circular complex Gaussian strict upper \(T\) with entry variance \(1/N\) and an independent GUE for each of the other standardized Hermitian axes.
Indeed every leading tree walk traverses an edge once in each direction and strict upper triangularity enforces the same ordered index inequalities.
The variance-one contraction on an admissible triangular edge is unchanged by circularization.
For the other original axes different-component contractions vanish in either orientation, even when the real and imaginary parts on the same original upper edge are dependent.
The finite diagonal loops cost a free index.
For variables with only two moments, first use a fixed centered truncated vector of upper coordinates, correcting its covariance on its support, and then use normalized Hilbert--Schmidt truncation and spectral clipping.
The original Hermitian variables and their transposes are tight in singular measure, and \(T\) is a fixed linear combination of them, so polynomial comparisons in singular measure have the same truncation justification.
Changing an entire independent upper-row group changes all the original variables and their partners by bounded rank per variable.
The resulting exponential row concentration for bounded-variation singular tests works with these specified panels.

Put \(N'=mk\) on the Gaussian side after the bounded index deletion and use the panel size \(k\) for a normalized block trace.
The \(m\) diagonal triangular blocks have the individual limiting laws of \(m^{-1/2}\) times a zero-diagonal DT-operator with unit-variance upper Gaussian normalization.
The strict upper off-diagonal blocks of the triangle are independent full complex Gaussian \(k\)-by-\(k\) matrices of entry variance \(1/N\).
The blocks of the other GUE axes give independent Hermitian diagonal blocks and full complex upper blocks with their actual adjoints below.
All these full blocks are independent of the diagonal triangular blocks.
The diagonal triangular blocks can be represented by *freely independent copies* \(T_1,\ldots,T_m\) for the trace tests with diagonal panel projections.
To see this, expand the panel trace as closed walks in the block labels.
Condition on all diagonal triangular blocks and pair the remaining independent full Gaussian species by integration by parts.
The leading contractions of an off-diagonal block \(Z_{ij}\) pair it with \(Z_{ij}^*\) and split a closed walk into two closed walks starting in panels \(j\) and \(i\), with coefficient \(k/N\).
A GUE diagonal block has the same splitting rule on its own index, retaining both complementary segments there.
The variance of each normalized trace produced in the splitting is \(O(k^{-2})\) by Gaussian Poincaré and the squared Frobenius gradient estimate for fixed words.
The participating Gaussian operator norms have uniformly bounded moments, including each triangular block by a bilinear sphere net applied to the independent upper Gaussian entries.
One may therefore perform the finitely many splittings under a fixed large norm cutoff or directly in expectation by Cauchy--Schwarz.
After every full Gaussian has been removed, each closed walk uses only triangular diagonal blocks, hence only \(T_j,T_j^*\) for the single panel where it starts.
The remaining products of marginal trace words have deterministic limits by the same variance estimate or independence between distinct diagonal panels.
The free product of the \(m\) marginal DT laws and the normalized free semicircular and circular full-block variables satisfies exactly these tested recursions.
This identifies all the colored trace data used for compressed singular counts, which insert diagonal projections only.

In this particular representation the tuple of real and imaginary parts of the independent \(T_j\)'s, together with the independent real coordinates of the full blocks, generates an affiliated copy of its scalar free field.
For each DT pair use the [scalar Fisher estimate of Aagaard](../audits/literature/Aag04/readme.md#scalar-dt-fisher).
For \(A_j=(\sqrt2\Re T_j,\sqrt2\Im T_j)\) and an independent standard free semicircular pair \(S_j\), its rescaled estimate is
\[
                   \lim_{t\downarrow0}t\,\Phi^*(A_j+\sqrt t S_j)=0 .
\]
The positive fixed panel scaling is absorbed by replacing \(t\) by its fixed scalar multiple.
For each positive-variance semicircular component the same limit follows from its finite positive limiting variance.
Choose all perturbing semicirculars freely from the whole tuple and one another.
Since the perturbed families are then free, [free additivity of scalar Fisher information](../audits/literature/Voi98/Yin_U006.md) sums those estimates at the same \(t\).
Thus the complete \(d\)-component bounded selfadjoint tuple has \(\delta^\star=d\) and \(\Delta=d\) by the dimension inequalities on pp. 5–6 of [MSY23](../literature/pdf/MSY23.pdf).
The [full-linear free-field criterion](../audits/literature/MSY23/Yin_U001.md#msy23-u001) gives injective evaluation of its scalar free field.
This uses Aagaard over the scalar algebra for the individually free copies in the chosen block realization.

Let \(R\) be any selfadjoint nonscalar member of the real basis of generic Schur kernels modulo scalars, expressed in \(T,T^*\) and the other full Hermitian axes.
Its denominators are regular at the origin on a parameter patch excluding the scalar zero levels, so its nc power series at zero has a nonzero nonempty word.
In an upper corner \(i<j\) choose a nonzero word containing \(T\) or a full Hermitian letter.
If the first word contains only \(T^*\), use its adjoint word and the conjugate coefficient.
For a lower corner interchange \(T,T^*\).
Substitute the upper triangular generic block matrix and its adjoint, and one or two full generic Hermitian block matrices for the companion axes.
Keep the chosen word in diagonal panel \(i\) until a chosen permitted letter, cross once there to \(j\), then keep the suffix in panel \(j\).
The decorated monomial is unique.
Its letter labels recover the original word, and the crossing generator and the two different diagonal alphabets recover the crossing slot.
At this stage each diagonal triangle is written in the two complex letters \(T_i,T_i^*\), and each strict upper full block in its own letter and adjoint, an invertible linear change from the independent real formal coordinates.
Therefore that scalar corner rational expression is nonzero in their free field, and so is its actual affiliated evaluation.
The denominators for its block construction are full at zero, even when matrix elimination is performed by a scalar linearization of the entire rational expression.
This gives a positive-fraction lower singular margin in every required pair of disjoint consecutive equal-sized panels, by compactness, regularized polynomial approximation and the atomless free singular laws of the individual old denominators as in the [mixed-background corner argument](#mixed-background-corners).
For larger consecutive panels pass to a common equal-interval refinement, or choose the actual panels equal in each fixed construction.
No arbitrary mixing of the old physical order is required for the fair-selector and disjoint-box steps, which need a fixed finite collection of disjoint rows and columns of positive fraction.

The invertible change \((T,T^*)\leftrightarrow(x,\widetilde x)\) also permits an independent *formal* choice of \(\widetilde x\) at the simple commuting residual tests.
Thus the four denominators in the [physical one-dimensional kernel](../claims/Yin_C_F0362_v13.md#poles) separate at the required generic levels, even if the second color is also supported on a line.
The fresh oblique column is \(g=e^{i\theta}r\) on the omitted highest sites.
Its quadratic Schur statistics are exactly \(r^{\mathsf T}K r\), while its left and right linear observations acquire only fixed unit complex factors.
Consequently one uses one real selector per physical block for this column and uses the existing real or planar original-column law for the other color.
The transpose-and-swap direction conjugates the line angle and preserves the stated companion classes.
The [two principal trims](../claims/Yin_C_F0367_v7.md#statement) already apply to all these original two-moment inputs.
This supplies a candidate terminal comparison for the two ordered polynomial families.
Two arbitrary triangular colors share their physical nest, and after the full Gaussians have been integrated out a single diagonal panel can contain both of those triangular colors in the same trace.
The one-variable DT calculation above does not evaluate that joint rational algebra.

<a id="oblique-arbitrary-plane"></a>
## A full planar color with nonreal pseudo-variance beside the oblique line

The preceding conclusion also admits any genuinely two-dimensional companion.
Here is the additional joint-model argument.
Let \(Q\) be its real upper covariance and put \(Q=Q_0+qI_2\) for some \(q>0\) with \(Q_0\ge0\).
In a diagonal panel represent the companion and its conjugate by a residual Gaussian Hermitian pair with covariance \(Q_0\), plus an independent circular Hermitian Gaussian and its conjugate, at the common panel scale.
For each fixed panel size take a tracial subsequential limit of its joint background \((T_i,D_i,\widetilde D_i)\), including the triangular variable of the oblique color and the two residual Hermitian matrices of the companion.
Their limiting operator norms are bounded by the Gaussian bilinear or Hermitian sphere-net bound, and normalized moments concentrate by Gaussian Poincaré at each fixed degree.
The marginal law of \(T_i\) is the same scaled quasinilpotent DT law as above, even though its joint tracial law with \(D_i,\widetilde D_i\) may reflect the common physical order inside the panel.
Now take the tracial free product of these whole panel backgrounds, one factor for each \(i\).
In particular the \(T_i\)'s from different panels are freely independent.
Adjoin free standard semicirculars independently of that whole tracial algebra.

On each panel the circular Hermitian Gaussian and its conjugate give two independent *limiting* semicircular increments, both of positive scale \(\sqrt{2q/m}\).
Indeed they are orthogonal combinations of independent real symmetric and pure-imaginary skew Gaussian Hermitian matrices of equal variance.
The transpose covariance contracts a normalized trace with an \(O(1/k)\) error at panel size \(k\), whereas the opposite orientation gives the scalar Wick split with the indicated covariance.
For an upper off-diagonal panel pair \(i<j\) the two full complex blocks of \(Y,\widetilde Y\) have opposite-direction covariance
\[
 {1\over m}\begin{pmatrix}1&\rho\\\bar\rho&1\end{pmatrix},
                  \qquad \rho=\mathbb E\xi_Y^2,\quad |\rho|<1 .
\]
Thus in the limiting closed-walk tests their upper blocks are an invertible complex linear combination of two independent circulars, with adjoints below.
In finite Gaussian matrices the two upper blocks are correlated across the same \((a,b)\), including same-orientation contractions.
Such a contraction includes an extra transposed segment and costs \(O(1/k)\) in normalized trace, by the same conditional Wick formula as above or by writing their real and imaginary arrays as two independent rectangular real Gaussians after a real covariance square root.
Their opposite contractions are exactly those displayed.
The strict upper off-diagonal blocks of the oblique triangle supply additional independent circulars.
The full-block splittings with diagonal panel projections again leave products of closed background words lying each in one single panel.
Such a word may now contain the three members of that same panel background together, precisely as in the actual trace sample.
Consequently the free product of the *whole* marginal panel backgrounds reproduces every such test after integration of the full blocks.

Write \(U\) for the real and imaginary parts of all \(T_i\), with nonzero fixed normalizations.
The remaining generic selfadjoint block variables, after invertible real changes on each nondegenerate support, have coordinates \(V_j=d_j+\sigma_js_j\) with \(\sigma_j>0\), \(d_j\) in the joint background, and \(s_j\) the independent freely added semicirculars.
In the full free-product standard tracial representation let \(P_\Omega\) be its vacuum projection and \(R_j\) the [right creation operators](../claims/Yin_C_F0352_v1.md#dual).
They commute with every background entry and satisfy \([V_i,R_j]=\sigma_j\delta_{ij}P_\Omega\).
For a finite-rank cycle \(\sum_i[F_i,U_i]+\sum_j[H_j,V_j]=0\), test by \(b'R_jc'\) for arbitrary two operators in the commutant of this entire free product and take the ordinary operator trace.
The [bounded dual trace argument](../audits/literature/MSY23/Yin_U005.md#definition-61-and-proposition-62-the-dual-system-route) gives \(\sigma_j\langle(c')^*\Omega,H_j b'\Omega\rangle=0\).
The commutant has cyclic vector \(\Omega\), whence \(H_j=0\) for every \(j\).
Every full square affine pencil of \(U\) is injective before extending its tracial algebra, by the DT Fisher argument already given.
Its zero-kernel spectral projection stays zero under the faithful trace-preserving inclusion into the full free product.
Applying [MSY23, Theorem 3.1](../audits/literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) in that larger finite tracial algebra gives \(\Delta(U)=\#U\) *there*, so the remaining finite-rank cycle \(\sum_i[F_i,U_i]=0\) also vanishes.
This proves maximal \(\Delta\), and hence injective scalar free-field evaluation, for the full selected block tuple.
The argument does not assume the residual companion is free of a triangular variable in its own panel.

The one-crossing power-series coefficient now applies with two full formal Hermitian letters for \(Y,\widetilde Y\).
All compact-patch margins and true physical restorations follow as in the preceding section, with the original planar companion using one selector per independent whole-site endpoint pair.
This extends the first oblique-line argument to its arbitrary full-plane partner under finite second moments, including nonreal pseudo-variance and dependent coordinates inside one raw upper entry.
Two oblique lines would leave two distinguished triangular variables together inside *each* panel background and supply no two-dimensional semicircular increment for the second one.
For instance two independent upper Gaussian triangles in the same ordered \(N\)-site nest satisfy \(\lim\tau_N(T_1^*T_1T_2^*T_2)=1/3\), because the two independent covariance expectations at site \(a\) are both \((a-1)/N\).
Each individual second moment tends to \(1/2\), so their joint scalar freeness would instead give \(1/4\).
The rational corner criterion for that joint tuple remains unresolved.

<a id="two-oblique-split-kernels"></a>
## Separating the two actual Schur summands on interlaced physical panels

The actual one-dimensional-border kernels do not require a joint free field on the two triangular colors.
Take both strict upper laws on oblique lines \(e^{i\theta_c}\mathbb R\), \(\sin(2\theta_c)\ne0\), with arbitrary real finite-second-moment diagonals.
Each Hermitian real linear combination of entries of the genuine symmetric Schur kernels has the form
\[
        H=f(X,Y)+g(\overline X,\overline Y).
\]
Here \(f,g\) are separately selfadjoint rational expressions, with real coefficient coordinates of the chosen linear combination, at the selected nodes and their complex conjugates.
Indeed group \(K,K^*\) in the unbarred variables and \(K^{\mathsf T},\bar K\) in the barred ones in each of the two [physical symmetric arrays](../claims/Yin_C_F0362_v13.md#poles).
There is no product mixing a barred and an unbarred letter in either summand.
Each denominator belongs to one semicircular tuple and is invertible in its affiliated algebra, from the usual atomless singular law for that individual old polynomial.

Use the panel label \(\lambda_a=a\bmod m\) in the induced increasing order of the old indices, with \(m\ge2\) fixed.
The continuous physical coordinate \(u\in[0,1]\) has independent uniform label \(\lambda\in\{1,\ldots,m\}\) in each limiting vertex variable.
In fact, for any fixed tree walk the scaled indices of its vertices with prescribed labels converge jointly in their Riemann sums to product Lebesgue measure times the corresponding product \(m^{-1}\) weights.
Distinctness constraints cost a vanishing fraction, and the ordering comparisons have boundary in finitely many null hyperplanes.
Truncation for two-moment inputs, opposite orientation on each leading edge and upper-row-group concentration are as in the preceding old-variable comparison.

The following explicit Hilbert-space representation realizes the colored trace moments.
For paths of length \(n\), use \(L^2\) of \(n+1\) continuous coordinates and their independent finite labels, with product probability measure and orthogonal summands indexed by the color sequence \(c_1,\ldots,c_n\).
The vector \(\Omega\) is the constant on length zero.
Let the left diagonal algebra multiply at the first vertex.
For original or conjugate sign \(\epsilon=1,-1\), left creation of color \(c\) prepends a vertex and that color, multiplying the lifted old path by
\[
                  k_{c,\epsilon}(u_0,u_1)
                    =e^{i\epsilon\theta_c\operatorname{sgn}(u_1-u_0)}.
\]
The Hermitian variables are these creations plus their adjoints.
Contracting a creation-annihilation pair across an intervening diagonal multiplies the integrand at \((v,u)\) by \(\bar k_{c,\epsilon}(v,u)k_{c,\epsilon'}(v,u)\), matching the raw opposite-direction covariance at the ordered pair \((u,v)\).
The noncrossing path recursion reproduces all leading colored trees with diagonal insertions and the finite tracial vacuum state.
The cyclic tracial representation is understood with its faithful trace quotient.
For each fixed sign the covariance against any slow diagonal \(b\in B=L^\infty[0,1]\) is \(\delta_{cd}\tau(b)\), so each individual original or conjugate tuple has the scalar free semicircular law freely from \(B\).
This last assertion follows directly by scalar Wick splitting with interposed \(B\) factors.
The algebra generated by the slow time and the joint old tuple sends \(\Omega\) into vectors independent of *all* the fast labels, as seen on words and then by \(L^2\) closure.

Let \(e_i\) be the diagonal fast label projection at \(i\).
If \(e_iH e_j=0\) in the affiliated algebra for one fixed \(i\ne j\), simultaneous permutations of the labels, fixing all old variables, give the equality for all ordered distinct pairs.
Thus \(H\) commutes with every \(e_i\) in the affiliated algebra.
The bounded transform \(a=(H-i)^{-1}\) is in the old algebra and also commutes with these projections.
Right multiplication by a diagonal function is multiplication at the *last* vertex on path space: this operator commutes with every left creation, its adjoint and the left diagonal algebra, and agrees with left multiplication on \(\Omega\).
On length \(n\ge1\) the squared \(L^2\)-norm of \([e_i,a]\Omega\) is \(2m^{-1}(1-m^{-1})\) times the squared norm of that length component of \(a\Omega\).
Indeed its fast initial and final labels are independent, and that component has no label dependence.
The zero commutator forces \(a\Omega\) to have length zero and depend only on slow time.
The trace-preserving conditional expectation onto \(B\) is the \(L^2\) projection onto these vectors.
Faithfulness gives \(a\in B\) and hence \(h=H\in\mathcal U(B)\).

In fact \(h\) must be a scalar.
For each \(M\) with \(p=\mathbf1_{[-M,M]}(h)\ne0\), put \(F=p f p,\ G=p g p\) in the corner's affiliated algebra.
Since each separate tuple algebra is scalar free from \(B\), the \(pBp\)-conditional expectations of \(e^{itF}\) and \(e^{-itG}\) are scalars times \(p\).
For a bounded spectral truncation of \(f\), the conditional moments of \(p f p\) are scalars times \(p\) by the scalar free moment expansion, since every intervening \(B\) letter is \(p\).
Continuous approximation gives this property for the bounded exponential.
Let the spectral truncation tend to infinity in measure: the selfadjoint compressions converge in measure, hence their bounded continuous exponential functions converge in \(L^2\) at each fixed \(t\).
The same applies to \(g\).
Now \(F+G=p h p\) is bounded.
The bounded-perturbation Duhamel identity gives in the strong topology as \(t\to0\)
\[
       {e^{it F}-e^{-itG}\over it}
          ={1\over t}\int_0^t e^{i(t-u)F}(p h p)e^{-iuG}\,du
             \longrightarrow p h p .
\]
The integrand is uniformly bounded and the convergence therefore also holds against the trace in \(L^2\).
Applying the conditional expectation gives \(p h p\) a scalar multiple of \(p\).
The increasing nonzero cuts have compatible scalar values, so \(h\) itself is scalar.

It remains to identify the intersection of the two ordinary semicircular tuple algebras.
For each fixed sign, the normalized free Wick word of color sequence \(\boldsymbol c\) applied to \(\Omega\) is precisely
\[
           \prod_{a=1}^n k_{c_a,\epsilon}(u_{a-1},u_a)
\]
in the length-\(n\) summand of that color sequence.
Subtracting the leading matched annihilation in the usual semicircular Wick recursion gives this identity, since each matched same-sign letter has conditional second moment one.
These vectors give one orthonormal basis for each separately generated algebra in its \(L^2\) closure, by cyclicity and the triangular Wick change of basis.
For every nonempty color sequence the ratio of the two basis functions is nonconstant.
Any one edge's sign in the adjacent comparison pattern can be flipped while keeping all other signs prescribed: both orientations of a path have a nonempty open subset of \((0,1)^{n+1}\) realizing each pattern, by ordering the vertices in a linear extension of its directed path.
Such a flip multiplies the ratio by \(e^{\pm4i\theta_c}\ne1\).
Comparison of the orthogonal lengths and color labels gives intersection consisting just of constants.
The conclusion for an affiliated selfadjoint element in both algebras follows by applying it to its bounded resolvent.
Since \(f+g=h\) is scalar, the same affiliated operator \(f=h-g\) belongs to that intersection; both summands are scalar.
Their individual scalar evaluations are scalar formal identities because each single free semicircular tuple faithfully realizes its free field.
Every nonscalar formal Hermitian combination therefore has a nonzero actual fast-label corner on *each* distinct ordered pair.

This proves the old singular margin by the same compactness and individual-denominator regularizations as in the signed-axis proof.
The exact finite zero identities required in recovering the basis concern each scalar formal summand separately and thus hold on the corresponding finite tuple wherever regular.
The formal barred coordinates are freely selectable for the commuting pole test; this is justified here for the split expressions solely by the intersection argument, without an assertion of injective evaluation for general mixed rational expressions.
Both oblique fresh columns have their actual one-dimensional phases and use their real-coordinate selectors as already checked.
Their diagonal noises do not affect the exact split into original and conjugate variables.
Thus for the two factorized and ordered-coefficient polynomial families the two-oblique terminal condition reduces to the independently checkable split-kernel argument above, even though joint scalar freeness of two triangles fails.

<a id="odd-factors-imaginary-axes"></a>
## Odd real factors on two purely imaginary zero-diagonal inputs

Take \(P=1+F(x)G(y)+yx\) with \(F,G\) odd real polynomials of exact odd degrees \(p,q\ge3\).
Assume both original centered upper laws are purely imaginary, both real diagonals zero and only second moments finite as in the other original-law comparisons.
The exact finite partners are \(-X,-Y\).
The scalar level polynomial \(\Phi=F(x)G(y)+xy+1-w\) is invariant under \((x,y)\mapsto(-x,-y)\), so the unbarred and transposed terms have the same commuting pole.
The original real symmetric kernel on its actual supported column \(g=i r\) averages those two terms.
At each simple commuting pole the numerator that survives is therefore the part invariant under simultaneous reversal.
There is no sign change from differentiating a single term: both scalar denominator polynomials are identically \(\Phi(x,y)\) before the derivative used in the residue.
The conjugate levels remain separate at nonreal nodes, including when several generic nodes are used.

Use the [actual inner graph and column basis](../claims/Yin_C_F0362_v10.md#inner).
Its pure column has numerators \(y^j\), \(0\le j<q\); its other columns have numerators \(F(x)y^{j+k}\), \(0\le k<q-1\).
After averaging the first type survives for even \(j\), the second for odd \(j+k\).
The triangular basis change from \(T_j(y)\) to the monomials is allowed for transpose as well since it has real constant coefficients.
For each fixed generic \(y\) the all-\(p\)-roots argument gives the vanishing of the separate even pure column polynomial and odd antidiagonal polynomial in any relation, by the degree-one identity \(G(y)A(y)+(w-1-xy)B_1(y)=0\) at \(p\) distinct roots.
Thus each even pure-column unit and each odd antidiagonal is available at one node alone in the real image after taking the conjugate-level pair, with the original fixed normalization.

For two active directions use rows \(0,1\), columns \(1,F(x)\) and spare antidiagonal \(j+k=q\).
This only fills the rows \(2,\ldots,q-1\) and columns \(k=1,\ldots,q-2\), with an invertible complementary matrix.
For one active direction use the pure column and the *last* row \(j=q-1\).
Use \(j+k=q-2\), also odd, to fill exactly the rows \(0,\ldots,q-2\) and all the remaining columns.
Adding the available even pure-column unit at \(j=q-1\) gives a node-supported invertible regular inner target.
The old punctured pure-polynomial estimate is uniform over all normalized row polynomials of degree at most \(q-1\), including the newly chosen last monomial.
It gives the required single active linear observation with the same polynomial width, against the pure incoming column.
The two-direction observations remain those of the original power-factor calculation.

For the [outer residue graph](../claims/Yin_C_F0362_v10.md#outer) its row functions, after division by fixed signs, are \(1,x^aG(y)\ (0\le a<p)\) and its column functions are \(y,x^b\ (0\le b<p)\).
With \(p=2k+1\), reversal projects each rank-one evaluation onto two blocks of size \(k+1\).
The even block has rows \(1,x^{2a+1}G(y)\ (0\le a<k)\) and columns \(x^{2b}\ (0\le b\le k)\).
The odd block has rows \(x^{2a}G(y)\ (0\le a\le k)\) and columns \(y,x^{2b+1}\ (0\le b<k)\).
All four lists are separately independent on any irreducible curve component of \(\Phi=0\) at a generic \(w\).
Indeed a vertical component is impossible except at \(x=0,w=1\): a fixed \(x\) giving an identically zero polynomial in \(y\) must first annihilate its leading coefficient \(F(x)\), then its linear coefficient \(x\).
The same holds for horizontal components by exchange of the indeterminates.
Thus \(x\) is nonconstant and \(G(y)\) is not identically zero on the component.
The even columns and odd rows are independent by these facts.
Dependence of the odd columns would give \(y=H(x)\) for an odd polynomial of degree at most \(p-2\).
If \(H\ne0\), the degree \(p+q\deg H\) of \(F(x)G(H(x))\) strictly exceeds \(1+\deg H\); \(H=0\) is excluded by nonconstancy.
Dependence of the even rows would force \(G(y) H(x)=1\) with \(H\) an odd polynomial of degree at most \(p-2\), after dividing by a nonzero constant.
The coefficient of the constant term in this relation cannot vanish, by nonvanishing of \(G(y)\) and nonconstancy of \(x\).
The level gives \(y=((w-1)H(x)-F(x))/(xH(x))\), a rational function growing at infinity because \(\deg F-\deg H-1\ge1\).
But \(G(y)=1/H(x)\) tends to zero there, whereas the nonconstant polynomial \(G\) at that rational \(y\) grows.
This proves the remaining independence.

Choose \(k+1\) generic points on one irreducible component at which all four evaluation matrices are invertible simultaneously.
For any independent list its evaluation determinant is nonzero at some such tuple by induction on its length.
The product of the four determinants is nonzero on the irreducible power of the curve, so one may also exclude the finitely many singular or nongeneric residue points.
Squarefreeness at the generic level follows from the same degree-\(p\) discriminant at a fixed generic \(y_*\) as for the original all-roots calculation.
Absorb the nonzero derivatives in the commuting residue weights and sum the \(k+1\) two-block evaluations.
Within each parity block the result is the corresponding row evaluation matrix times its column evaluation matrix transpose, with nonzero determinant.
The resulting outer target is invertible and supported at the single nonconjugate node.

The real Hermitian representation of the old signed probability model uses the ordinary free semicircular axes with the two exact finite signs, exactly as in the [signed-axis comparison](../claims/Yin_C_F0362_v13.md#joint).
Formal identities modulo scalars therefore lift to the finite kernels.
The preceding inner and outer targets restore the residue input lost when \(P^{\rm com}\) is invariant, so the existing consecutive-site initial and regular estimates apply with the new one-direction row.
The flipped half-plane has the same proof at its conjugate nodes.
This gives a candidate original ordinary limit for all such odd factors in the invariant class, with the usual locally integrated bottom series.
For two even factors with both degrees even, the same invariant residue has unequal row and column dimensions in its two regular parity blocks.
For example the inner regular image has \(q/2\) even rows and \(q/2+1\) even columns.
This obstruction is to that commuting specialisation, and leaves the full even-degree question open.

<a id="three-by-three-pole-separation"></a>
## Separating coincident commuting poles by three-dimensional evaluations

Take again \(P=1+F(X)G(Y)+YX\) with both purely imaginary upper laws and zero real diagonals.
When simultaneous negation fails to preserve its commuting polynomial the [existing sign-breaking theorem](../claims/Yin_C_F0362_v13.md#poles) applies.
When it does preserve that polynomial, \(F(-x)G(-y)=F(x)G(y)\) forces \(F(-x)=\epsilon F(x),\,G(-y)=\epsilon G(y)\) for one common \(\epsilon=\pm1\), by separation of the two variables.
Thus the formal polynomial itself is invariant under simultaneous negation.
Although it agrees with its reverse on scalar inputs, its true formal transpose partner at general matrix substitutions has polynomial \(P^{\rm rev}=1+G(Y)F(X)+XY\).
The following separation recovers every original commuting residue, including those annihilated by direct evaluation at a scalar point.

On all complex \(3\)-by-\(3\) matrices \(X,Y\), write \(F=F(X)\), \(G=G(Y)\), \(C=FG+YX\) and \(C'=GF+XY\).
Cyclicity, \(XF=FX\) and \(YG=GY\) give \(\operatorname{Tr}C=\operatorname{Tr}C'\) and \(\operatorname{Tr}C^2=\operatorname{Tr}(C')^2\).
For the mixed traces in the latter identity, \(\operatorname{Tr}(FGYX)=\operatorname{Tr}((XF)(YG))=\operatorname{Tr}(GFXY)\).
Newton's cubic identity then gives
\[
 D(X,Y)=\det(P-wI)-\det(P^{\rm rev}-wI)
   =\tfrac13\operatorname{Tr}(C^3-(C')^3),
\]
independently of \(w\).
The two cyclic mixed terms in the last expression after division by three are
\[
 \operatorname{Tr}\big[(XF)G F(YG)-(XF)(YG)F G\big],
 \qquad
 \operatorname{Tr}\big[(XF)(YG)X Y-(XF)Y X(YG)\big].
\]
For diagonal \(X=\operatorname{diag}(x_i)\) and \(Y=U\operatorname{diag}(y_i)U^{-1}\), take
\[
                 U=\begin{pmatrix}1&1&0\\0&1&1\\1&0&1\end{pmatrix}.
\]
For diagonal lists \(d,e,g,h\) let \(D_1,D_2\) be the corresponding first two diagonal matrices and \(G_1,G_2\) the last two after conjugation by \(U\).
The functional \(\operatorname{Tr}(D_1G_1D_2G_2-D_1G_2D_2G_1)\) alternates separately in the \(d,e\) and \(g,h\) pairs by cyclicity and vanishes if any of the four is constant.
Each space of diagonal lists modulo constants is two-dimensional.
The functional therefore equals a constant times \(\det[1,d,e]\det[1,g,h]\), with the lists as columns in the three site labels.
Put \(d=g=(1,0,0)\), \(e=h=(0,1,0)\).
Then \((G_1)_{12}=-1/2,\ (G_1)_{21}=0,\ (G_2)_{21}=1/2\), giving the constant \(-1/4\).
Hence \(D\) at this specialization equals \(-1/4\) times
\[
 \det[1,xF,F]\det[1,G,yG]
       +\det[1,xF,x]\det[1,yG,y] .
\]
The first product has a nonzero homogeneous part of degree \(2p+1\) in the \(x_i\), since \(p\ge2\) and the monomial powers \(0,p+1,p\) are distinct.
The \(y\) determinant is nonzero by the distinct degrees \(0,q,q+1\).
The second product has \(x\)-degree at most \(p+2<2p+1\).
Consequently \(D\) is a nonzero polynomial in the \(18\) free matrix entries.

For generic fixed \(w\), \(D\) and \(J_w(X,Y)=\det(P(X,Y)-wI)\) have no common nonconstant factor.
Indeed every irreducible factor of the fixed \(D\) can divide \(J_w\) for at most three distinct \(w\), since the coefficient of \(w^3\) in \(J_w\) is the nonzero constant \(-1\).
Otherwise four values would force every coefficient to vanish modulo that factor by scalar interpolation.
On the hypersurface \(J_w=0\), the second determinant is \(-D\).
Its nonvanishing locus is dense on *each* component in the ordinary complex topology, by the algebraic zero-set property on an irreducible complex hypersurface.
At each simple commuting residue point \((x_1,y_1)\) used in the original estimates, start with both matrices diagonal, adding two arbitrary scalar pairs whose values at the finite lists of tested and conjugate levels avoid every pole.
Here \(w\) is a simple eigenvalue of \(P\) and its first scalar branch has nonzero level gradient.
The resulting hypersurface is smooth there, and one may approach within it by points with \(D\ne0\), still avoiding every other distinct node or conjugate level by continuity.
For a formal relation of symmetric kernels multiply it at these finite matrix substitutions by \(J_w\).
It is a rational matrix identity, initially where the finite denominators are invertible, hence continues after cancellation wherever its resulting denominators are nonzero.
The single inverse \( (P-wI)^{-1}\) in each term at this node is replaced by its adjugate.
All polynomial terms, other-node terms and the ordinary transpose partner vanish on \(J_w=0,\ D\ne0\) after multiplication by \(J_w\).
Taking the \((1,1)\)-entry and the limit to the diagonal gives the original scalar pole numerator times the two nonzero complementary eigenvalue factors.
This recovers the *unaveraged* original residue at every desired simple branch.
Only rational formal identities were evaluated at these possibly non-Hermitian \(3\)-by-\(3\) tests; the raw random arrays remain Hermitian throughout the old-law comparison.
The exact signed substitutions keep the old finite zero identities, and the same target images and terminal proof as in the two-independent-formal-partner case now apply for all degrees of \(F,G\).
The preceding scalar parity obstruction is thus confined to dimension one.

For an ordered real array \(P_c\) in the specified open family, the same method applies whenever the generic \(3\)-by-\(3\) characteristic polynomials of \(P_c(X,Y)\) and its signed reverse have nonzero resultant in their spectral variable.
In fact this resultant is a fixed nonzero polynomial in \(X,Y\); outside its zero set the two spectra are disjoint.
For generic \(w\) repeat the same factor avoidance with this resultant in place of \(D\).
In the jointly even slice \(c_{ab}=0\) for odd \(a+b\) and \(p,q\) of the same parity, nonvanishing is a nonempty relative Zariski open condition by the pure-power example just proved.
It meets the two original coefficient tests.
When \(p\ge q\), keep \(B_q=x^p,\ B_0=B_1=0\) and perturb \(B_b=\epsilon x^b\) for \(2\le b<q\).
Then \(1,B_2,\ldots,B_q\) are independent and their span omits \(x=B_1+x\).
The open second test and the resultant remain nonzero for small nonzero \(\epsilon\), since both hold at the monomial point.
For \(p<q\) apply the prescribed transpose-and-swap reduction.

<a id="one-signed-arbitrary-diagonal"></a>
## One pure-imaginary color with an arbitrary real diagonal beside a distinguishable color

For the factorized \(1+F(x)G(y)+yx\) family the exact sign convention on the purely imaginary strict-upper law can be removed when its companion is oblique or genuinely planar.
Write \(v\) for the signed color and \(u\) for the other color, with no restriction on which argument they occupy.
Only the old tracial comparison discards both normalized original real diagonals in Hilbert--Schmidt norm; every actual finite border keeps them.
In that limiting model \(\widetilde v=-v\), while \(u,\widetilde u\) are distinguishable in the following sense.
Use the fast-label path model of the [two-oblique argument](#two-oblique-split-kernels).
For an oblique color keep its opposite phase functions.
For a genuinely planar color choose normalized real-coordinate functions in a two-dimensional complex Hilbert space: take a centered random upper value \(\xi\) in its \(L^2\) space and its conjugate, with both of norm one.
At each oriented edge use the vector \(\xi\) for the original positive orientation and \(\bar\xi\) for the conjugate, interchanging them at negative orientation.
Their Gram entry changes between \(\rho\) and \(\bar\rho\) under an orientation change, with \(|\rho|<1\), exactly as required in the leading raw tree moment.
Separate colors use orthogonal Hilbert spaces, and each Wick-word path now carries the tensor product of its letter vectors.
The signed color contributes the constant ratio \(-1\) at either orientation.
On the other color an oblique letter has the nonconstant ratio from the two-oblique calculation, and if the color is planar the two unit vectors are noncollinear on every orientation chamber because \(|\rho|<1\).
In a word containing such a color the two opposite Wick vectors are not proportional: for the planar case their pointwise tensor inner product has magnitude at most \(|\rho|<1\) at unit norms.
For words containing signed letters alone the two vectors agree up to the predictable sign.
Consequently the intersection of the two individual semicircular tuple algebras is \(W^*(v)\), by the same orthogonal Wick expansion.
The fast-panel commutator and bounded-perturbation compression still show that any real Hermitian kernel combination with a vanishing corner has scalar total sum.
Its two separate affiliated summands then both belong to \(\mathcal U(W^*(v))\).

For a summand \(f(v,u)\) with this property, adjoin an independent free semicircular \(u'\) to the pair.
The trace-preserving isomorphism taking \((v,u)\) to \((v,u')\) fixes \(W^*(v)\) and its affiliated algebra pointwise.
Hence \(f(v,u)=f(v,u')\) in the affiliated algebra of the enlarged free semicircular triple and thus in its formal free field.
Evaluate \(u'\) at a generic real scalar \(t\), away from any identically zero denominator after the substitution.
The actual denominators are individual polynomial factors \(P-w\) or their reversals with real coefficients at a nonreal level, so the resulting univariate denominator is not the zero polynomial.
This proves the formal identity \(f(v,u)=r(v)\) for a one-variable rational function.
The same applies separately to the barred summand.
The following argument shows that \(r\) is scalar for the *actual* inner and outer kernels.

At each nonconjugate or conjugate level consider the commuting specialization of this one summand, with its appropriate word reversal for adjoint terms.
Its only pole there can be written with denominator \(\Phi=F(x)G(y)+xy+1-w\).
Choose a generic \(w\) for which \(\Phi\) is squarefree and has no horizontal or vertical component, as in the original all-root calculation.
The univariate \(r(v)\) has at most finitely many poles, so it is regular on a dense part of *each* component of this bivariate level.
Other tested levels and their conjugates are distinct.
The numerator at \(w\) therefore vanishes on each component, hence it is divisible as a polynomial by \(\Phi\).
For the inner entries the numerator is \(A(y)+F(x)B_1(y)\), and reducing it using \(F(x)G(y)=w-1-xy\) at all \(p\) distinct generic roots in \(x\) gives \(A=B_1=0\).
Before the real constant column basis change the inner entries are based on \(y^j T_k(y)\) with \(T_k(y)=(G(y)-G_{\le k}(y))/y^{k+1}\) and \(0\le j<q\).
Their exact auxiliary polynomial correction is
\[
        -\operatorname{pol}_{\infty}\big(y^j T_k(y)/G(y)\big)
               =-\mathbf1_{j\ge k+1}y^{j-k-1},
\]
where \(\operatorname{pol}_{\infty}\) is the polynomial part at infinity.
The equality follows since \(j\le q-1\) and \(\deg G_{\le k}\le k\).
Thus the sum of all inner polynomial corrections at a level is \(-\operatorname{pol}_{\infty}(B_1/G)=0\), including after the constant real basis changes and in the commutative adjoint.

For the outer entries use the actual rows \(1,x^aG(y)\ (0\le a<p)\) and columns \(y,T_b(x)\ (0\le b<p)\), where \(T_b=(F-F_{\le b})/x^{b+1}\) form a basis for degree at most \(p-1\).
Their numerator at a level has the form
\[
      N=c y+E(x)+G(y)y C(x)+G(y) D(x),\qquad
      \deg E,\deg C\le p-1,\quad \deg D\le2p-2 .
\]
If \(N=\Phi Q\), then \(\deg_y Q\le1\), so \(Q=A(x)y+B(x)\).
Comparing the coefficient of \(y^{q+1}\), using \(q\ge2\), gives \(C=F A\), whence \(A=C=0\) by \(\deg C<p\).
The coefficient of \(y^q\) gives \(D=F B\), after which the coefficient of \(y\) gives \(c=x B(x)\).
Thus \(B=0\), \(c=D=E=0\).
For the true triangular inverse the only polynomial correction is in the \(x^aG\)-row and \(T_b\)-column, equaling \(-\mathbf1_{a\ge b+1}x^{a-b-1}\).
Indeed the first two normal rows use the root coordinate, and in the auxiliary coordinates the \((a,b+1)\) entry of the lower triangular pivot inverse has exactly this value.
Equivalently this correction is \(-\operatorname{pol}_\infty(x^aT_b(x)/F(x))\), since \(a\le p-1\).
Its sum is therefore \(-\operatorname{pol}_\infty(D/F)=0\), also for the commutative evaluation of the adjoint.

Consequently for each summand the scalar restriction \(r(v)\) is constant: all inverse numerators and all true auxiliary polynomial corrections cancel in its commuting specialization, up to any explicitly included scalar.
The free-field duplication identity then makes the *entire* unbarred or barred summand a scalar formal identity separately.
It follows that every limiting zero relation still has its exact finite scalar value on the original independently evaluated barred and unbarred pairs, even when \(\bar V=-V+2\operatorname{diag}V\) on the true array.
This repairs the missing finite relation without any rate requirement on the random diagonal.
For the factorized family with exactly one pure-imaginary and one oblique or genuinely planar upper law, the pole and terminal steps thus have the same inputs as for two independent formal pairs.
This calculation does not yet remove arbitrary nonzero diagonals when both upper laws are standard axes, nor does it establish this univariate cancellation for general ordered nonfactorized arrays.

<a id="radial-original-diagonals"></a>
## Returning both original real diagonals by a central radial variable

The [fixed radial proof](../claims/Yin_C_F0362_v18.md#argument) separates the unbarred and conjugate denominator groups after substituting \(tX,tY\) on generic matrix directions of arbitrarily large dimension.
The [three-dimensional same-level witness](#three-by-three-pole-separation) serves when simultaneous reversal preserves the commuting polynomial, and scalar directions suffice for a broken sign or a freely variable formal companion.
The exact auxiliary inverse corrections cancel the polynomial growth of the true inner and outer kernels at large \(|t|\).
The outer \(Y\) column at the last relevant power may be only bounded, which suffices since a polynomial bounded at radial infinity equals its value at zero.
This gives exact finite descent of each signed-limit relation separately on the original raw arrays.
The resulting statement covers the arbitrary two-moment inputs for all factorized \(1+F(x)G(y)+yx\), and a uniform nonempty coefficient-open ordered family with the more inclusive model-specific resultant condition of [the fixed claim](../claims/Yin_C_F0362_v18.md#statement).

<a id="ordered-without-extra-tests"></a>
## Removing the sufficient coefficient conditions on the rectangle

The [fixed all-array candidate](../claims/Yin_C_F0362_v19.md#statement) resolves the remaining coefficient checks of that comparison for \(c_{pq}\ne0\).
At a generic fixed real \(x_*\), the \(q\) Lagrange weights on the \(y\)-roots give precisely \(\delta_{\ell j}\) on \(y^\ell T_j\).
They give a complementary identity for the active row \(1\) and pure column \(1-B_q(X)/B_q(x_*)\), and one genuine site per small old dimension then suffices.
The outer evaluations span simultaneously because their rows span on the union of the level components, while their columns span on each component separately.
For invariant signs, a common monic divisor of the two three-dimensional characteristic polynomials would select a permutation-invariant subset of three distinct generic commuting diagonal values, forcing the entire polynomial.
The explicit second- or third-trace difference in every coefficient rank excludes that possibility.
The fixed proof includes the changed group size and the transfer back to the original real or complex entries.

<a id="ordered-complex-coefficients"></a>
## Complex ordered coefficients and a nonzero reversed coefficient

For complex \(c_{ab}\) with \(c_{pq}\ne0\) the actual graph on the adjoint side of the [principal trim](../claims/Yin_C_F0367_v7.md#rectangle) replaces \(B_b(X)\) by \(\bar B_b(X)=\sum_a\bar c_{ab}X^a\).
In particular the adjoint scalar map, after freezing \(X\), has action \(f+\sum_b Y^b\bar B_b(X)f+XYf\).
The right map retains \(G_a(Y)\) before the \(X^a\)'s.
The true consecutive-rectangle proof uses the entire complex vector \(\bar B_b(X)f\) or \(G_a(Y)f\), and its affine branch uses all complex \(\lambda\) in the two-interval floor for the frozen Hermitian input plus \(\lambda I\).
The normalized coefficient mesh and punctured estimates there already include complex polynomials.
The triangular principal pivot uses the actual \(c_{ab}\) in its row equations.
Adjoint back substitution gives \(X^j g\) in the \(u_j\) locations and \(\bar B_q(X)g\) in \(v_q\).
In the forward auxiliary-column combination \(v_{q-1}-(c_{p,q-1}/c_{pq})v_q\) the unwanted \(X\)-entry cancels before testing the old left frame.
Writing left tests as conjugate coefficient vectors turns this ratio and \(c_{pq}\) into their complex conjugates in the adjoint map, without changing their singular floors.
The incoming two \(Y\) tests give \(g,\bar B_q(X)g\) and the outgoing two \(X\) tests give \(f,G_p(Y)f\).
All graph residuals and the gains in the two initial trimmed products use norms and absolute values, with both constant change of basis and inverse bounded for fixed \(c\).

In the actual terminal outer pencil take the additional right normal vector on an input \(b\) to be \(e_0\otimes G_p(Y)^*b\).
Its adjoint row is then \(b^*G_p(Y)\), exactly the row entering \((\Delta X)G_p(Y)\).
With \(V=Y_{JI}\) put \(W=(G_p(Y)^*)_{JI}\).
The principal terms \(VU^*,UW^*\) are killed on the expected left and right, and the final augmentation row is \(-W^*f=-(G_p(Y))_{IJ}f\).
The old Krylov lower bound uses the degree-\(q\) coefficient \(\bar c_{pq}\ne0\) in \(G_p(Y)^*\).
The algebraic inner final-row division and all actual rational kernels therefore still use the original \(c_{ab}\), including the triangular inverse corrections in the radial proof.
The fixed column change producing the active \(I-B_q(X)/B_q(x_*)\) can be complex.
It is a constant change of the complete outgoing column basis and becomes a real invertible linear change upon recording real and imaginary parts; its left pure test is the adjoint polynomial when expressed on a left frame.
On real inputs the physical quadratic is complex-bilinear after polarization of the original real coordinates, so the two real coefficient lists transform by that same realification.
For raw complex planes use the Hermitian parts of the transformed *actual* complex entry.

The four denominator groups of the Schur comparison are now \(P_c-w\) (original), \(P_c^{\rm rev}(\widetilde x,\widetilde y)-w\) (ordinary transpose), \(P_{\bar c}(\widetilde x,\widetilde y)-\bar w\) (entrywise conjugate), and \(P_{\bar c}^{\rm rev}(x,y)-\bar w\) (adjoint).
The last pair carries the conjugate coefficients as well as the conjugate level.
On commuting scalar specializations \(\Phi_w^c=P_c^{\rm com}-w\) and \(\Phi_v^{\bar c}=P_{\bar c}^{\rm com}-v\) can be made generically disjoint in curve components for *independent* \(w,v\).
Indeed fixing a generic \(w\) gives finitely many components, each appearing in at most one level \(v\) of the other polynomial.
Equivalently take a fixed generic real \(x_*\) with \(B_q^c(x_*),B_q^{\bar c}(x_*)\ne0\); the resultant in \(y\) of these two level polynomials at \(x_*\) is nonzero as a polynomial of independent \(w,v\), since fixing \(w\) leaves finitely many \(y\) values and corresponding \(v\)'s.
To exclude common *arbitrary* components, also use the resultant in \(y\) before specializing \(x\): a nonvertical shared component forces it to vanish identically in \(x\), hence at the selected \(x_*\).
Vertical components exist only at the already excluded finite levels.
Putting \(v=\bar w\), or using distinct separated nodes and conjugates, therefore excludes only a proper real null locus.
At the fixed \(x_*\) this same resultant ensures that **all** the \(q\) roots used in the inner interpolation avoid the unwanted conjugate level.
The regular inner and outer targets use generic simple points outside the remaining finite intersections.
The root in \(t\) for the radial descent has identical same-level ordinary transpose coefficients \(c\) in the nonconjugate pair and \(\bar c\) in the conjugate pair.
The determinant separation, signed trace-square/cubic tests and permutation-invariant divisor argument are over \(\mathbb C\); the positive projection trace in the single-flip test is multiplied by the nonzero possibly complex \(c_{pq}\).
For different/conjugate levels the same nonzero resultant over independent spectral parameters still yields a proper real null locus.
The fixed exceptional origin levels \(P_c(0,0)\), \(P_{\bar c}(0,0)\) are removed when they arise.
No reflection of the old probability law is used to transfer the proof between the two half-planes.
For exchanging the bidegrees the exact identity \(P_{c^{\mathsf T}}(\bar Y,\bar X)^{\mathsf T}=P_c(X,Y)\) uses ordinary transpose, so no coefficients are conjugated in this argument swap.
Finally a nonzero complex coefficient \(d\) at \(YX\) reduces to coefficient one by dividing the full scalar polynomial and spectral variable by \(d\).
The normalized log shifts by \(\log|d|\), Brown measure pushes forward by multiplication by \(d\), and the disk-integrated bottom series gains only \(O_{d,R}(h_N/N)\) plus its fixed planar area rescaling.

<a id="ordered-one-power"></a>
## The ordered family linear in one color

Take \(p\ge2,\ q=1\) with \(c_{p1}\ne0\) and normalized \(YX\) coefficient one.
The case \(p=1,\ q\ge2\) follows by ordinary transpose and interchange of the two colors.
Write \(P=1+B_0(X)+B_1(X)Y+YX\), \(G_a(Y)=c_{a0}+c_{a1}Y\).
In the left fixed-vector test, conditioning on \(X\) leaves the affine part \(Y\bar B_1(X)g+XYg\).
The consecutive-interval real-domain restriction and projection off the reflected return in the [true complex rectangle calculation](../claims/Yin_C_F0367_v7.md#rectangle) already prove its exponential small-ball estimate without a higher-degree branch.
On the right condition on \(Y\); the higher \(X\)-rectangles or the corresponding affine branch work unchanged.
The resulting spectral meshes and punctured estimates allow degree \(p\) on the left and degree one on the right, with the same original conditional inputs.

The principal physical pencil has variables \(f,v_1,t,u_1,\ldots,u_{p-1}\), with \(v_1=Yf,\ t=Xf\); its old scalar factor is \(P-w\).
On the incoming side use the \(p\) pure columns \(u_1,\ldots,u_{p-1},v_1\), the additional \(t\), and the ordinary root \(f\).
After subtracting \((c_{p0}/c_{p1})v_1\) from \(f\) the extra \(X\)-coefficient \(c_{p0}\) from \(Xg_p\) disappears, but the \(Xf\) in the \(t\)-equation still contributes \(Yg\) in the old left observation.
Measured on the left frame, the \(Y\)-color part of the last two columns is the pair \(\bar B_1(X)g,g\) and there is no \(Y\) occurrence in the \(p\) pure columns.
If the Euclidean norm of the last two auxiliary coefficients exceeds \(N^{-A}\), the two-moment pure polynomial floor on the left supplies a polynomial lower bound from this \(Y\) observation, since \(B_1\) has exact degree \(p\).
Otherwise the pure \(X\) columns have coefficient norm bounded below, with powers \(1,X,\ldots,X^{p-2},\bar c_{p1}X^{p-1}\).
The residual real-coordinate leakage \(O_P(N^{-A+2})\) from that last \(Yg\) is smaller than the pure floor on the actual \(\|Y\|\le N^2\) guard on taking \(A\) large once.
The raw \(X\) and \(Y\) columns are independent, and one tests their supported directions by the same real singular projection mechanism.
The outgoing three rows \(v_1,u_{p-1},t\) give the pure tests \(f,G_p(Y)f,f\), the first in the \(Y\)-color and the last two in the \(X\)-color.
These three and the \(p+2\) incoming directions give the same three surplus directions over the physical pencil size \(p+2\), with polynomial-floor constants changed only at this fixed \(p\).
The initial and ending principal trims therefore retain precisely the previous schedules.

Here \(W=(G_p(Y)^*)_{JI}=\bar c_{p1} V\), since \(G_p(Y)=c_{p0}+c_{p1}Y\).
The compressed left and right root spaces are both \(V^\perp\), while \((G_a(Y))_{JJ}=G_a(Y_0)\), so the genuine inner augmentation reduces after a constant last-row rescaling to
\[
                 Z_S=\begin{pmatrix}M&V_S\\-V_S^*&0\end{pmatrix}.
\]
Its determinant at the full omitted set is the scalar compressed determinant times \(\operatorname{vol}(V)^2\); the original exterior using \(W\) has only the extra fixed factor \(|c_{p1}|^{|I|}\).
At each of the \(r\) initial sites there are two early slots and no late quadratic pairs.
Both original active linear features are identity, so the punctured scalar frame on the common remaining sites provides the two simultaneous original polynomial-width tests.
When the signed bottom is restored, each bottom entry again requires one early--early quadratic and the top inverse cost is covered by its adjacent gap.
For regular inner steps the sole quadratic kernel is \(M^{-1}\); at a generic commuting level its nonzero simple pole supplies an invertible one-by-one direction supported on that node alone.
Indeed \(B_1(x)+x\) has exact degree \(p\ge2\), so a fixed generic \(x\) leaves a nonconstant linear polynomial in \(y\).
The supported Fourier and reverse-column selector estimates are then the existing degree-two case, including a single selector for a whole planar block.
The rectangular floor for \(V\) and \(W=\bar c_{p1}V\) is just the original one-color rectangular input.

The regular outer rows \(1,U_1,\ldots,U_p\) use the same triangular graph and the outer columns are \(y,1,x,\ldots,x^{p-1}\).
Their [componentwise nondegeneracy](../claims/Yin_C_F0362_v19.md#outer) holds for \(q=1\) as well.
The generic level is squarefree in \(y\), with no vertical or horizontal component except at finitely many levels.
Positive-degree polynomial substitution \(y=A(x)\) would give the unique highest degree \(p+\deg A>1+\deg A\), and \(G_p(y)\) is a nonconstant linear polynomial.
The unchanged two evaluation lists thus yield the full outer target.
The actual outer \(t\)-radial inverse terms remain bounded because \(\deg D'_j\le\max(2,j)\) at \(q=1\): the \(j=1\), \(X^b\) column correction has exponent \(b-p\le-1\), and the \(Y\) column leading term is \(X^{-1}Y=O(1)\).
All other \(j\) use the old bounds, and the inner \(M^{-1}\) decays.
In the signed-invariant two-axis trace test the interior coefficient array has rank one, with a genuine linear \(G\).
The determinant \(\det[1,G,yG]\) still has independent degrees \(0,1,2\), and the undesired two-\(YX\) terms have \(X\)-degree at most \(p+2<2p+1\).
The mixed-sign projection trace remains nonzero by the same noncommuting rank-one projection test.
Hence the original finite diagonal descent is still available.
This argument leaves the case \(p=q=1\) for separate analysis, where the \(YX\) word has the same total degree as the top ordered word.

<a id="quadratic-coalescent-diagonal"></a>
## The first surviving true-diagonal coefficient at a coalescent quadratic

The [fixed ordinary quadratic analysis](../claims/Yin_C_F0362_v21.md#statement) retains one case up to ordinary transpose and interchange.
Take \(P=\kappa+\beta X+[Y,X]\), \(\operatorname{Re}\beta\ne0\), \(X\) real symmetric and \(Y=Y_0+\delta D\) with \(Y_0\) purely imaginary Hermitian and zero diagonal, \(\delta=N^{-1/2}\), and \(D\) the *raw* centered real diagonal of finite positive variance.
It is independent of \(X,Y_0\).
In this paragraph the names stand for the unperturbed old physical restrictions, at the common ambient normalization.
Write \(M=P-w\), \(R=M^{-1}\).
At regular nodes \(M^{\mathsf T}=M-2\delta[D,X]\), so \(R-R^{\mathsf T}=-2\delta R[D,X]R^{\mathsf T}\), and \(Y^{\mathsf T}=-Y+2\delta D\).
The outer same-site kernels for a fresh real \(X\) column are the ordinary transpose symmetrizations \(S_{ij}\) of
\[
                    \binom I{\beta-Y}R(\,Y,\ I\,).
\]
Taking the trace-free linear combination of entries directly gives the exact additional kernel
\[
 H_{D,w}^{(N)}=(S_{22}-\beta S_{12}-S_{11})/\delta
       =\{Y,R[D,X]R^{\mathsf T}\}-\{D,R^{\mathsf T}\},
                \qquad \{a,b\}=ab+ba .
\]
Indeed subtracting the first two symmetrizations from the last leaves \(-(\{Y,R-R^{\mathsf T}\}+2\delta\{D,R^{\mathsf T}\})/2\) before the division.
The rescaling does not enlarge the *rank* of any of the \(O(k)\) corrections between this unperturbed old inverse and the padded or bottom-trimmed physical kernel.

The old limit has ordinary free semicircular axes \(x,y\), with the original imaginary-axis sign encoded by \(\widetilde y=-y\).
The scaled physical diagonal tends in its own marginal to a real variable \(D\) of its given law, free from the ordinary semicircular pair, with the classical joint law of \(D\) and the fast residue-class label given by their tensor product.
Indeed fixed bounded truncations of the raw diagonal and the strict-upper coordinates have the usual opposite-orientation doubled tree expansion; the distinct physical vertices carry independent original diagonal values and equidistributed deterministic labels.
For unbounded \(D\) remove a fixed small fraction of its sites by a large fixed cutoff, returning the original diagonal in singular measure.
The ordinary normalized perturbation \(\delta D\) tends to zero in normalized mean-square Hilbert--Schmidt norm even on the full array.
The explicit formula above therefore gives the following normalized limiting list of outer old operators:
\[
                   R,\quad [R,y]/2,\quad
        \beta[R,y]/2-yRy,\quad
        K_{D,w}=\{y,R[D,x]R\}-\{D,R\},                 \tag{1}
\]
where \(R=(\kappa+\beta x+[y,x]-w)^{-1}\).
The first three are the limits of \(S_{12},S_{11},S_{21}\), respectively.
They and their adjoints are affiliated with the semicircular algebra \(A\); the last entry is linear in the centered independent diagonal \(D\).
The true normalized list has ordinary bounded approximations after any required small fixed fractional rank loss by clipping the outside variables and regularizing the individual denominators.
In particular one uses the displayed finite identity to approximate the fourth kernel and never divides a fixed-height approximation error by \(\delta\).

Here is a test of a vanishing corner of a Hermitian real linear combination of (1) at distinct separated nodes.
Use \(m\ge2\) equally spaced residue-class panels and put \(B=W^*(D)\).
The old tracial comparison above is the scalar free product of \(A\) and \(B\bar\otimes\ell^\infty_m\), with the old entries belonging to \(A*B\).
If the corner of the combination on one ordered distinct pair vanishes, symmetry of the fast labels gives all such corners zero.
Its bounded resolvent then commutes with the fast label projections.
Within the old algebra \(A*B\) any such bounded element lies in \(B\).
To see this on the reduced free-product Hilbert space, an old word containing a centered \(A\)-letter lies in a subspace consisting of \(L^2(B)\) on its two ends and alternating prescribed centered internal spaces starting and ending in \(L^2(A)\ominus\mathbb C\).
In the enlarged free product the two end spaces become \(L^2(B)\otimes L^2(\ell^\infty_m)\).
The original word is constant in both end-label variables; multiplying by a label projection at the left or at the right multiplies precisely that end variable.
The squared norm of the resulting commutator on the sum of all subspaces with an \(A\)-letter is \(2m^{-1}(1-m^{-1})\) times the squared norm there, even when either end factor is initially the identity.
The remaining subspace is \(L^2(B)\), so the assertion follows by tracial projection and faithfulness.
Consequently the full affiliated Hermitian combination belongs to \(\mathcal U(B)\).

Adjoin another free copy \(A'\) of the semicircular pair, so that \(D\) is free from \(A*A'\).
Replacing all unbarred old variables and their signed partners in the combination by their copies leaves its value unchanged because it is a function of \(D\) alone.
Subtract these two expressions; the result is
\[
  F(A)-F(A')+\sum_i a_i(A)D b_i(A)-\sum_i a_i(A')D b_i(A')=0 .
\]
Here \(F\) contains the first three kinds of tests and their adjoints, and all coefficients of \(D\) are scalar free-field functions of the appropriate semicircular pair.
Multiply on the left by a bounded injective \((1+\sum a_i a_i^*+\sum F F^*)^{-1/2}\) in \(A*A'\) and on the right by a bounded injective \((1+\sum b_i^*b_i)^{-1/2}\), with both copies included.
The outside coefficients and the pure term are now bounded and each term involving \(D\) is in \(L^2\).
Conditional expectation onto \(A*A'\) kills every such term, since \(D\) is centered and free of it.
For bounded coefficients,
\[
     \left\|\sum a_i D b_i\right\|_2^2
        =\operatorname{Var}(D)\sum_{i,j}
               \tau(a_i^*a_j)\tau(b_j b_i^*) .
\]
This follows by one centered free pair contraction, and its right side is the squared coarse tensor norm times the nonzero variance.
After undoing the injective left and right multipliers in the affiliated algebra, \(F(A)=F(A')\) and the two *algebraic* tensors of the fourth-direction coefficients agree, with independent formal variables in the two free copies.
The bounded coefficient tensor embeds in its algebraic affiliated extension by ordinary vector-space injectivity, and the faithful free-field representation preserves finite tensor identities over \(\mathbb C\).

For (1)'s last kernel evaluate its two tensor factors at independent commuting points \((x_L,y_L)\) and \((x_R,y_R)\).
Its scalar tensor function is
\[
       (y_L+y_R)(x_R-x_L)r_Lr_R-r_L-r_R,\qquad
             r_j=(\kappa+\beta x_j-w)^{-1}.
\]
At \(x_L=(w-\kappa)/\beta\), the numerator of its simple pole (after division by \(r_L\)) is \((y_L+y_R)/\beta-1\), generically nonzero.
The copied tensor uses independent input variables and has no such pole; neither do the other nodes or the adjoint nodes after their proper real collision exclusions, including \((w-\kappa)/\beta=(\bar w'-\bar\kappa)/\bar\beta\).
Thus both real and imaginary coefficients of the normalized fourth entry vanish at every selected node.

The pure relation \(F(A)=F(A')\) makes that affiliated function scalar, by the intersection of two freely independent tracial algebras (or by independent substitution in the free field).
In a commuting evaluation of the first three tests the numerators at a single original pole are \(1,0,-y^2\).
Varying \(y\) therefore kills the first and third coefficients.
For the remaining commutator, evaluate \(x\) on a diagonal two-by-two matrix with distinct indeterminates and \(y=sY_1\) with a nonzero \(12\)-entry.
The first coefficient in \(s\) of \([R,y]\) there is \((r(x_1)-r(x_2))(Y_1)_{12}\).
Its simple pole at the first chosen original node isolates its coefficient from all the other and conjugate nodes.
This proves joint independence modulo scalars on every needed ordered physical persisting corner for the real and imaginary parts of the whole normalized list.
Compactness, rank-bounded original upper-row concentration including the raw diagonals, and fixed-height polynomial approximation give the uniform original lower singular margins and bounded approximants.

The genuine fourth unscaled matrix entry is \(S_{22}=\beta S_{12}+S_{11}+\delta H_{D,w}^{(N)}\).
When constructing a node-supported regular detector choose zero response on the normalized fourth coordinate and set the first three \((S_{12},S_{11},S_{21})=(1,0,-1)\) at that node, zero elsewhere, with the independently available real/imaginary companions.
This gives the exact invertible original target \(\left(\begin{smallmatrix}0&1\\-1&\beta\end{smallmatrix}\right)\), uniformly bounded in both the coefficient and detector directions at every \(N\).
For the inner one-dimensional regular row the symmetric \(R\)-entry alone has independent original and conjugate node margins by its nonzero simple commuting residue; the initial inner direction is purely linear.
The [unchanged physical estimates of the quadratic theorem](../claims/Yin_C_F0362_v21.md#return) now handle the genuine finite diagonal in the only remaining coalescent branch.

<a id="one-sided-shifted-product"></a>
## The product of two independently shifted Wigner colors

For \(P=(Y+s)(X+t)=VU\), \(U=X+tI,\ V=Y+sI\), take the genuine cyclic pencil
\[
 L_w=\begin{pmatrix}U&I\\wI&V\end{pmatrix}.
\]
Exchanging its two block columns gives a unit root pivot and scalar complement \(w-VU\).
Thus finite and free ordinary logs at physical normalization \(1/N\) coincide with those of the product minus \(wI\), up to a constant determinant of modulus one.
Work on compact node patches away from \(w=0\); the removed disk can be handled by the usual planar area and log bounds.
For \(R=(VU-w)^{-1}\), ordinary elimination gives
\[
       G_{11}=RV,\quad G_{12}=-R,\quad
       G_{21}=-w(UV-w)^{-1},\quad G_{22}=UR .
\]
Both diagonal entries are invariant under reversal as rational functions of \(x,y\), by the two cyclic inverse identities.
The physical edge maps are diagonal with the two independent raw color columns, and before the fixed spectral gauge the return uses their genuine adjoints.

On the original polynomial norm guard, a unit near-right-kernel vector \((f_1,f_2)\) with inverse-polynomially small residual satisfies \(f_2=-Uf_1+O(\mathrm{res})\) and \(wf_1=-Vf_2+O(\mathrm{res})\).
Both channel norms are at least \(cN^{-2}\) on the compact patch; the adjoint equations give the analogous bound for a near-left-kernel vector.
Each constituent channel also has an inverse-polynomial floor *outside sparse physical sets*, on either singular frame.
To check the first channel, divide through by its norm, use the two graph equations, and suppose the resulting \(u\) is concentrated to polynomial accuracy on a set of at most \(N/\log^2N\) old sites.
Take a polynomial mesh of all such unit sparse complex vectors; together with the location choices its size is \(\exp(O(N/\log N))\).
Freeze \(X\) and note that \(v=(X+t)u\) is fixed on each mesh vector. For an adjoint test use \(X+\bar t\).
Any near-solution of \((Y+s)v=wu+o(1)\) requires \(\|v\|\gtrsim N^{-2}\) on the original norm guard, since \(|w|\) is fixed away from zero.
For each fixed deterministic \(v\ne0\) and target the probability that \(Yv\) is within a sufficiently small fixed multiple of \(\|v\|\) of that target is \(O(e^{-cN})\).
Indeed choose one of two complementary half-site sets carrying a fixed fraction of \(\|v\|\), expose all variables except the cross rectangle, and restrict to the other half of the rows.
The independent rows of the remaining true rectangular difference have variance \(2\|v_I\|^2/N\) and uniformly integrable normalized squared norms by bounded truncation and the bounded fourth-moment calculation for independent sums.
The independent copy and a row small-ball bound then give an exponential lower tail even after any translation, using the same fixed-accuracy rectangle estimate for the actual upper or conjugate positions.
This beats the sparse mesh; the polynomial residual and sparse-approximation thresholds may be chosen successively to absorb the two \(O(N^2)\) operator losses and the first channel norm.
The second channel follows after interchanging the two colors and reversing the scalar product.
The adjoint test changes the order and conjugates the shifts, and obeys the same two independent-color argument.
This provides both whole-space floors and simultaneous punctures for all the \(O((hK)^2)\) labels used below.

The two long singular-product trims of \(L_w\) use the \(2+2\) reflected borders.
For any unit new auxiliary direction \(e\) on an old low subframe, the formal input map has squared adjoint norm
\(|e_1|^2\|f_1\|^2+|e_2|^2\|f_2\|^2\) on every unit old combination, hence an inverse-polynomial floor.
The original real supported projection transfer, finite-dimensional channel nets, norm guards and high-deficit alternative of using the old moderate values give a gain of four retained values on adding two coordinates.
The initial \(N/\log^3N\) prefix comparison uses the polynomial small singular counts for a compact full affine pencil and its two-moment finite initialization, as in the [original trim assembly](../claims/Yin_C_F0367_v5.md#assembly); the unit swap pivot keeps the formal polynomial full even at \(w=0\).
The scalar/pencil trimmed values differ only by \(O(h\log N/N)\) at the \(h,2h\) endpoints via the finite unit-pivot polynomial multipliers and the omitted-factor inequality.

Except when both input upper lines are purely imaginary and \(s=t=0\), there are two separate node-supported tests for the terminal, using a same-color bilinear pair on each of the two channels.
For the first one use only two \(X\) probes on different panels, giving a multiple of \(E_{11}\) by the actual matrix \(G_{11}\); use only two \(Y\) probes for \(E_{22}\) from \(G_{22}\).
At commuting points \(uv=w\ne0\) both numerators are nonzero and the unwanted distinct or conjugate node levels are excluded as in the complex-coefficient proof.
For two standard axes a nonidentity sign always changes the commuting product except when both signs are minus and both shifts vanish.
Real inputs with two positive signs have exact same-variable transpose and both palindrome terms coincide.
A distinguishable color with an independently variable formal companion always changes the top commuting product along suitable radial slopes.
Every true signed relation that needs restoration of a genuine diagonal is consequently separately scalar by the [radial separation proof](../claims/Yin_C_F0362_v18.md#finite-identities), applied to the two scalar diagonal observations.
Their radial sizes are \(O(1/|u|)\) at the large central radial parameter \(u\), since the top physical product is invertible at a generic direction.
Thus each single-color matched scalar has independent positive-fraction panel margins across all nodes and conjugates, sufficient for its own two-panel estimate, and the prescribed diagonal targets are uniformly available.
There is no need to identify the joint zero relations involving the mixed \(G_{12},G_{21}\) kernels.

For the simultaneous initial group use one active channel \(e_1\) at \(r\le2h\) actual sites in each of forty predetermined groups, with the two early linear slots in color \(X\).
The first-component puncture on both old SVD frames and a single supported formal probe at each site give both projected old volumes of modulus at least \(N^{-Cr}\).
One late pair at that site uses only the \(Y\) color to prescribe \(E_{22}\).
Kill the true ordered mixed entries from both raw colors against the earlier probes and retain them exactly through maximum-volume sparsification.
The signed-gap suppression, per-site degree four, \(N^{-2}\) raw normalization and the original reverse coefficient experiment give the same conditional \(N^{-1/8+o(1)}\) failure per group and \(N^{-Ch^2}\) initial width.
Pre-expose the links and diagonals among all omitted sites before testing their original-to-old columns.

At a regular site with degree-four determinant choose two separate \(X\) panels and two \(Y\) panels, fixing the inactive color on each panel.
After the four differences the term which pairs the two \(X\) panels together and the two \(Y\) panels together is the product of their matched \(G_{11}\) and \(G_{22}\) real bilinear scalars at that node.
All the other pairings contain the last \(Y\) vector against an image of one of the previously exposed \(X\) vectors under a true ordered cross matrix, hence can be annihilated in the last-panel output by projecting off the span of these finitely many already fixed vectors.
The projected Fourier induction in the [physical multi-node polarization proof](../claims/Yin_C_F0363_v4.md#polarization) now needs the single-color coefficient margins only for the current matched diagonal entry.
Earlier differences use the functions of each genuine supported site and one actual reflected coordinate; no replacement of the physical matrix by independent non-Hermitian edges is involved.
With a fixed sufficiently large number of separated nodes this gives the same summable good-area comparison for all regular prefixes in each of the prescribed orders.

<a id="one-sided-pure-imaginary"></a>
## The unshifted product with two purely imaginary upper laws

For \(s=t=0\) with both strict-upper colors purely imaginary, left multiply the cyclic pencil by \(\operatorname{diag}(1,-1/w)\) and use
\[
    T_w=\begin{pmatrix}X&I\\-I&-Y/w\end{pmatrix}.
\]
This shifts the full normalized log by \(-\log|w|\) for the pencil and its free comparison equally.
At each near-full principal prefix with \(j=O(h)\) singular values omitted, this fixed channel change differs from the full determinant factor by at most \(O_w(j)\) in the top log; the triangular scalar pivot remains exact.
The off-diagonal physical borders of \(T_w\) are negatives of ordinary transposes, even when genuine real diagonal noise is present, because the two original strict-upper entries are purely imaginary.

If both real diagonals vanish, \(T_w^\mathsf T=-T_w\) identically for each prefix.
Its singular values have even multiplicity and it has a unitary skew-Takagi congruence with \(2\)-by-\(2\) singular pairs: on a positive \(s^2\)-eigenspace of \(T^*T\), the map \(v\mapsto \overline{Tv}/s\) is antiunitary with square \(-I\), using \(\bar T=-T^*\); a zero space is even since a complex skew matrix has even rank and dimension \(2n\).
Hence the largest strict old gap has even bottom dimension \(r\).
Use \(l=r/2\) initial sites with both new channels active and no late slots.
In the left Takagi pairing \(V^\mathsf T\mathcal Z(g)\) its two columns use independently \(g_x,g_y\) and the two old physical components.
After the four disjoint bases per site and alternative are reserved, the punctures on each component of *every* low unit combination allow successive scalar perpendicular tests in these two colors, giving a square old volume at least \(N^{-Cr}\).
The returning data are exact negative transposes, so the zero-bottom polarized coefficient with four early slots per site is the square of this determinant up to a fixed nonzero factor.
The nonzero small skew bottom can either be put into its independent \(2\)-by-\(2\) canonical blocks or permuted by one fixed row-unitary into its singular diagonal after choosing the gap.
Restoring each used small entry still forces an additional early--early quadratic covered by the same gap bound.
For a regular principal addition the true \(2\)-square Schur correction is skew.
Its determinant is the square of its \(12\)-entry, whose top part is a single bilinear test of the two independent physical color columns with raw kernel \(G_{12}\).
At commuting points it is \(w/(xy-w)\), using this gauge.
The original and conjugate node families are separated by distinct \(w,\bar w'\); both true axes change sign on conjugation and the commuting product does not.
The two-panel Fourier comparison thus works directly for that scalar off-diagonal entry, with its threshold squared for the true determinant.

If at least one original diagonal has positive variance, write \(D_x,D_y\) for the two independent raw real diagonal arrays and \(\delta=N^{-1/2}\).
The gauge yields exactly
\[
       T_w+T_w^\mathsf T=2\delta D'_w,\qquad
       D'_w=\operatorname{diag}(D_x,-D_y/w).
\]
Thus for \(G=T_w^{-1}\) one has \(G+G^\mathsf T=2\delta G D'_w G^\mathsf T\).
The same-color physical matched kernel on each channel is, up to its fixed nonzero phase factors, \(\delta\) times the \(ii\) entry of \(G D'_w G^\mathsf T\).
In the signed zero-diagonal tracial limit the latter is \(-\sum_j m_j G_{ij}D_jG_{ji}\), \(m_1=1,\ m_2=-1/w\).
The centered independent raw diagonals commute with the fast label algebra and are jointly free from the two ordinary semicircular axes by the original colored tree limit.
Repeating the [duplicated coarse tensor argument](#quadratic-coalescent-diagonal) separates every raw diagonal of positive variance: the two-color \(L^2\) contraction has the diagonal covariance matrix of their independent original centered laws.
For a fixed \(i\) and any such \(j\), the tensor coefficient is \(-m_j G_{ij,L}G_{ji,R}\) at two independent formal semicircular-point copies.
The four commuting entries of the free inverse are
\[
             \frac1{w-xy}\begin{pmatrix}-y&-w\\ w&w x\end{pmatrix}.
\]
Each \(G_{ij,L}\) has a nonzero simple pole at any generic \(x_Ly_L=w\ne0\), while \(G_{ji,R}\) can be kept nonzero away from its own pole.
Independent copied variables and other or conjugate selected nodes have zero original residue there.
This proves full real/imaginary node independence for the normalized same-color kernel in each separate physical channel, with the true fixed-rank corrections and fixed-height comparison treated before dropping their scaled error ranges.
The singular-volume construction can now prescribe initial \(E_{22}\) with coefficient of order \(\delta\), and each regular same-color matched entry at that same scale.
For \(r=O(h)\) initial sites the extra \(\delta^r\) loss is \(N^{-O(h)}\), within the gap and coefficient budgets; enlarge the fixed gap exponent before the tests.
In the regular four-panel test there are exactly two same-color matched pairs. Dividing the final differenced determinant by \(\delta^2\) makes their desired product the product of the two normalized scalars, while the nuisance terms still lie in the same fixed-dimensional spans of the true cross images.
Those are projected away before the output small-ball test, independently of their amplitudes.
Equivalently the two original one-pair width thresholds each acquire the one extra factor \(\delta\).
The Fourier probabilities and the summability in the number of nodes are unchanged at the correspondingly smaller inverse-polynomial determinant threshold.

<a id="two-triangular-square"></a>
## Two overlapping factors with a genuine square term

Take \(U=X+t\), \(V=dY+eX+s\) with complex \(d\ne0,e,s,t\).
Up to adding a scalar this realizes every \(\kappa+\beta x+\gamma y+d\,yx+e x^2\) by choosing \(t=\gamma/d,\ s=\beta-et\).
The cyclic pencil and its physical pivot are those of the independent shifted-factor proof, but the original \(x\)-coordinate now enters both channel positions with coefficients \(1,e\) and its returning edge uses the same coefficients on the conjugated raw coordinate.
The \(y\)-coordinate still enters only position two with coefficient \(d\).
The triangular map with diagonal \(1,d\) gives the two-channel singular floor for every new unit direction from the two old component norms, with the old and returning lists treated separately.
In particular no Hermiticity of \(V\) for complex \(d,e,s\) is used.
The first old component on either singular frame obeys \(VUu\approx wu\), or \(V^*U^*u\approx\bar w u\).
Freezing \(X\) makes the entire \(eX+s\) term an already observed shift in the independent \(Y\) cross-rectangle test, so the first-channel puncture on both frames is unchanged.
For other cyclic components the projected frozen-factor estimate of the several-color proof applies with the same independent last color.

In the initial coupling one \(x\) probe gives the first-column observations on both old frames; the nonzero second-column value of that same probe is harmless because each late \(y\)-matched matrix is supported on \(E_{22}\).
The old diagonal entries are \(G_{11}=(VU-w)^{-1}V,\ G_{22}=U(VU-w)^{-1}\), still invariant under formal reversal of the words since \(U,V\) are affine scalar forms.
For the regular determinant assign the first pair to \(x\), the second to \(y\).
The first pair may yield a full two-square matched matrix, but pairing the second with itself gives only \(E_{22}\) and forces the \((1,1)\) entry of the first.
All crossed pairings into the last \(y\) panel have their coefficient vectors in the images of one of the first two fixed \(x\) probes, determined before the third draw.
The normalized separated-node induction therefore needs only the indicated \(G_{11},G_{22}\), with the latter multiplied by \(d^2\), and every physical color remains sampled at its true law.

At commuting arguments the product is \(F(x,y)=(x+t)(dy+ex+s)\).
With one negative sign among its two inputs the \(xy\) coefficient changes.
With both signs negative, invariance requires \(dt=0,\ et+s=0\), hence \(s=t=0\).
If both standard signs are positive, reversal of each palindromic \(G_{ii}\) gives the same matrix exactly on the original real arrays.
With any nonstandard letter vary its copied input slope independently; both variables participate in \(F\) because \(d\ne0\).
Apart from simultaneous negation at zero shifts, the same genuine scalar margin and radial separation proof as for the independent factors thus applies, with arbitrary original diagonals.

In that coincident case both original upper colors are imaginary and we use \(T=\left(\begin{smallmatrix}X&I\\-I&-(dY+eX)/w\end{smallmatrix}\right)\), including its exact true strict-upper skew reflection.
If both genuine diagonals vanish, \(T^\mathsf T=-T\).
In an even bottom gap assign both active columns at each of \(r/2\) sites.
Choose \(g_x\) for the first old-frame perpendicular observation, then \(g_y\) for the second using its nonzero \(d\) times the second puncture; the already chosen \(e g_x\) is a fixed translation.
A one-dimensional real Gaussian projection against that known shift gives a unit-size witness before the common norm normalization.
The old active volume and its negative transpose therefore have the same polynomial squared bound as for two independent factors.
At a regular site the two-square Schur correction is skew; its \(12\)-entry has an additional \(x\)-\(x\) term and the desired \(x\)-\(y\) term proportional to \(dG_{12}\).
On two separate panels vary only \(x\) and then only \(y\), keeping the inactive independent colors fixed.
The \(x\)-\(x\) part vanishes under the second difference and the commuting target \(G_{12}=w/(xv-w)\) with \(v=dy+ex\) separates every selected original and conjugate node.

If at least one raw diagonal has positive variance, set \(\delta=N^{-1/2}\).
Then \(T+T^{\mathsf T}=2\delta\operatorname{diag}(D_x,-(dD_y+eD_x)/w)\).
For \(G=T^{-1}\), its symmetric part divided by \(\delta\) is \(G\operatorname{diag}(D_x,-(dD_y+eD_x)/w)G^{\mathsf T}\), without an inverse power of \(\delta\) after this identity is used.
In the signed zero-diagonal free limit, replacing \(G^{\mathsf T}\) by \(-G\), the coefficient tensors of \(D_x,D_y\) in channel \(i\) are
\[
 -G_{i1,L}G_{1i,R}+(e/w)G_{i2,L}G_{2i,R},
 \qquad(d/w)G_{i2,L}G_{2i,R}.
\]
At independent commuting pairs \((x_L,v_L),(x_R,v_R)\) the common denominator is \((w-x_L v_L)(w-x_R v_R)\).
The respective numerator lists in channels 1 and 2 are
\[
 (-v_L v_R-ew,\ -dw),\qquad (w^2+ew x_Lx_R,\ dw x_Lx_R).
\]
The two commuting coordinates are independently prescribable as \(d\ne0\).
Every listed numerator is generically nonzero on the left pole \(x_L v_L=w\ne0\), including either \(D_x\) numerator even when \(e\ne0\).
The independent original centered raw diagonal laws have diagonal covariance, so each positive-variance component alone can be tested using the two copied free algebras and their coarse tensor contraction.
Thus each needed normalized scalar has full joint real and imaginary node margins, without separating unobserved hypothetical copies of \(D_x\) in channels 1 and 2.
The initial pure \(y\) target costs \(\delta^r\) on the old gap; in the four-panel regular estimate the two demanded diagonal entries cost \(\delta^2\), while all cross nuisance images remain projected away at any amplitude.
This proves the same original full Brown and integrated bottom result for the whole two-factor triangular quadratic with a square term; the mixed \(xy\) or opposite square placements follow by transposition and interchange of colors.

<a id="ordered-full-quadratic"></a>
## Two square terms and both mixed words on general original colors

Let \(M=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\), \(Z=(x,y)\), and \(P=Z MZ^{\mathsf T}+\ell(x,y)\) with complex affine \(\ell=\kappa+\beta x+\gamma y\).
Take \(\det M\ne0,\ b\ne c,\ b+c\ne0\).
The [already proved real binary result](../claims/Yin_C_F0351_v12.md#statement) covers real coefficients with real original entries even without the last condition.
The following route works with all original complex Hermitian upper supports and arbitrary complex coefficients satisfying those three displayed tests.
Use the three-channel pencil with root row \((\ell-w,X,Y)\), first column its same physical entries, and auxiliary two-by-two block \(-M^{-1}\).
The Schur complement is precisely \(P-w\), and the fixed pivot has determinant \(\det(-M^{-1})\) per site at both finite and free levels.
With \(R=(P-w)^{-1}\), \(v_i=(MZ^{\mathsf T})_i,\ u_i=(ZM)_i\), its inverse has \(G_{00}=R,\ G_{i0}=v_iR,\ G_{0i}=Ru_i,\ G_{ij}=-M_{ij}+v_iRu_j\).
On a near-null graph the two auxiliary components are \(M(Xu,Yu)^{\mathsf T}\), up to a constant times the pencil residual, and on the left they use \(M^*\) instead.

The two genuine physical coefficients are \(\beta E_{00}+E_{01}+E_{10}\) and \(\gamma E_{00}+E_{02}+E_{20}\).
At a root channel \(u\) of each pencil frame and a tested new direction \(e\), smallness of both raw observations with \(e_0\) not polynomially tiny forces both auxiliary components to be scalar multiples of \(u\) to polynomial accuracy.
Invertibility of \(M\), or of \(M^*\) for the other frame, forces \(Xu,Yu\) simultaneously scalar multiples.
With \(e_0\) tiny the other \(e\)-components and \(\|u\|\ge cN^{-2}\) directly preclude this.
To rule out simultaneous approximate scalar eigenvectors, freeze \(X\) and its sufficiently thin real spectral windows.
The scalar uniform-center count in [the real trim](../claims/Yin_C_F0351_v12.md#real-trim) has the same proof at any complex Hermitian upper law: its conditional scalar finite comparison and input removal cover complex upper pairs, and the final frozen \((Y-\lambda)v\) test uses the [genuine translated rectangle](../claims/Yin_C_F0367_v7.md#support) for each fixed complex \(v\).
At scale \(t=N^{-\sigma}\) with \(\sigma>0\) small, the \(X\)-windows have rank \(O(Nt)\) on polynomially many centers with exponentially accurate counts; fine nets have entropy \(O(Nt\log N)=o(N)\).
The second-center mesh extends to \([-N^2,N^2]\) on the polynomial norm guard; Rayleigh quotients are real and a complex approximate scalar can be replaced by its real part for a Hermitian observable.
Thus no true unit vector has both centered residuals of norm \(\le N^{-3}\) there simultaneously.
These estimates give the full \(3+3\) principal gains on both true old singular spaces, with native full free polynomial \(P(\rho x,\rho y)-w\).

For the early scalar root punctures take a net of exactly sparse complex vectors \(u\), supported on \(T\) of size at most \(N/\log^2 N\).
Choose a nonzero quadratic word \(X_{i_2}X_{i_1}\) and two disjoint macroscopic sets \(I,J\) off \(T\).
Apply two Cartesian differences on the genuine \(T\)-to-\(I\) rectangle of color \(i_1\) and the \(I\)-to-\(J\) rectangle of color \(i_2\), with all other original entries fixed.
The only length-two path from \(T\) to \(J\) using both rectangles follows them in the specified order; this is true also for a repeated color, since the two physical cross rectangles are disjoint.
All lower-degree and other top words disappear, leaving the product of the two independent rectangular differences times the fixed nonzero word coefficient.
For each fixed vector, consecutive independent translated real-support row estimates give positive output norm outside \(Ce^{-cN}\); two Cauchy--Schwarz steps give the same exponential type for the original sparse residual.
The transpose-adjoint polynomial has its own nonzero top word, so the same test works on the other singular frame.
The polynomial norm guard allows passing to a polynomial mesh over all sparse coordinates, of total entropy \(O(N/\log N)\), and to the desired polynomial puncture and residual widths.

Use the first auxiliary channel for the one active initial column, whose pure \(x\) observation is exactly the root vector on either side.
All pure \(y\)-\(y\) pairs are supported on the root and second auxiliary channels.
On this complement their two-square kernel is
\[
 \begin{pmatrix}
 -M_{22}+(\gamma+v_2)R(\gamma+u_2)&(\gamma+v_2)R\\
 R(\gamma+u_2)&R
 \end{pmatrix},
\]
up to the physical transpose symmetrization on a chosen real fresh support phase.
At a commuting point on the level \(P^{\rm com}(x,y)=w\) the rank-one residue is the outer product \((\gamma+v_2,1)^{\mathsf T}(\gamma+u_2,1)\).
Each affine first entry has a nonzero linear part because the relevant row and column of \(M\) are nonzero.
At a generic \(w\) the entire degree-two level, which is squarefree and not contained in any one line, makes each of the two first entries nonconstant.
There exist two level points on which *both* entries have different values: if two different first entries had the same second entry, a third point with different second entry must differ in at least one of the first entries.
They can be chosen at smooth regular points and off complex-conjugate or other node levels, discarding proper real algebraic exceptional sets of tuples.
The sum of their two residue matrices is invertible, since its determinant is the product of the two nonzero differences.
This gives an invertible complementary \(2\)-square even for complex coefficients and a shuffled physical transpose.
The scalar pure \(x\)-\(x\) test needed to complete the \(3\)-square regular determinant is only \(G_{00}=R\): in the new active first auxiliary entry, \(A_x e_1=e_0\).

Here is the signed-field separation for both kinds of tests.
If the signs of \(x,y\) differ, the coefficient \(b+c\) of \(xy\) in the commuting leading symbol changes sign, so suitable scalar slopes distinguish the two denominators.
If the signs agree, the leading homogeneous quadratic is unchanged under signing, while its order reverses in the transpose group.
Writing \(Q=ax^2+bxy+cyx+dy^2\), the traces of \(Q\) and \(Q^{\rm rev}\), and of their second powers, are equal by cyclic word rotation.
At degree six the only two exchanged binary cyclic words are the classes of \(x^2 y x y^2\) and \(x^2 y^2 x y\).
Expanding the cube gives
\[
 \operatorname{Tr}(Q^3-(Q^{\rm rev})^3)
 =3(c-b)(ad-bc)\operatorname{Tr}(X^2 YX Y^2-X^2Y^2XY).
\]
For \(X=\operatorname{diag}(1,2,3)\), \(Y\) the forward cyclic permutation of three coordinates, the last trace is the nonzero alternating Vandermonde up to sign.
In dimension three the two monic characteristic polynomials therefore agree in their quadratic and linear coefficients and differ in their constant terms, so they have no common root.
The same certified open set can be intersected with invertibility of both leading quadratic matrices, since a generic scalar evaluation of the nonconstant quadratic symbol is nonzero.
At generic large radial parameter the finite affine and constant additions do not change this separation of leading spectra.
Repeated blocks, admissibly independent companion slopes for nonstandard colors and the disjoint radial polynomial argument therefore split any putative scalar panel relation into an ordinary and a signed-transpose relation, after generic node exclusions.
All the true \(2\)-square entries are \(O(1)\) on a radial line with invertible quadratic leading form, and \(R=O(t^{-2})\).
Consequently each separate summand of that relation is constant in the radial parameter and hence equal to its own zero radial value, a scalar matrix for every generic finite tuple.
This descends to formal scalar identities and the same exact finite identities on the true arrays, including original real diagonals on imaginary colors, as in [the finite radial descent](../claims/Yin_C_F0362_v18.md#finite-identities).
Commuting residues of the unbarred identity now give the node-supported nonsingular complementary matrices and scalar \(R\) detector.

For an initial group after the separated bottom gap the \(x\)-early pair and two \(y\)-late pairs give the product of the strict old left and right active volumes and the determinant of the prescribed complementary matrix.
Each late pair is carried by genuine \(y\) probes only and reproduces the full complementary matrix at bounded convex weight, with both ordered mixed comparisons against all earlier probes zero.
The other \(x\) components of the early pair enter no complementary determinant at zero bottom.
At a regular site reserve four \(y\) panels then two \(x\) panels.
The first four differences test the determinant of just that \(2\)-square output by the [joint quotient polarization](../claims/Yin_C_F0363_v4.md#polarization), before the last two independent \(x\)-differences.
If these last two pair together, the previous \(y\) slots have no active row or column, so the only entry of the \(x\)-pair that survives is its scalar \(G_{00}\); if they pair crosswise, project off the images of one of the earlier \(y\) probes as in [the labeled four-panel estimate](../claims/Yin_C_F0362_v23.md#four-panels).
At the level of fully polarized difference the simultaneous cost remains \(O(n^{-D/2})\) over \(D\) nodes: use the first four \(y\) draws' weak-node subset and then the two-panel \(x\) cost on the other nodes.
Six Cartesian Cauchy--Schwarz steps give \(O(n^{-D/128})\) under the original data.
The genuine three-channel old gap, six distinct physical sites per group, forty original starts and \(256\)-node area union give the usual summable ordinary lower comparison.
The original matching and planar terminal proof then gives the one-sided unshifted product as well; this remains a candidate pending independent verification of the full one-sided construction.

## A conditional multi-panel estimate

First fix an old block.
Let \(F\) take values in \(\mathbb R^s\), have total polynomial degree at most a fixed \(d\ge2\), and depend on \(d\) actual independent panels of fair signs.
The old coefficients and target \(u\) are fixed in this conditioning.
Difference \(F\) between independent copies of each of the first \(d-1\) panels, leaving the last panel unchanged.
The resulting alternating sum is
\[
 \Delta F=A(\eta)\epsilon+b(\eta),
\]
where \(\eta\) contains all the exposed pairs and \(\epsilon\) is the last independent sign panel.
Every surviving monomial used at least one variable from each differenced panel, so it has degree at most one in the last panel.
Repeated Cauchy--Schwarz on the indicators of the original sublevel events gives
\[
 p^{2^{d-1}}\le
 \Pr\{\|A(\eta)\epsilon+b(\eta)\|_\infty\le2^{d-1}\delta\},
 \qquad p=\Pr\{\|F-u\|_\infty\le\delta\}.                 \tag{1}
\]
The target cancels after the first difference.

Suppose, outside an event of probability \(\eta_0\) in the paired panels,
\[
 AA^{\mathsf T}\succeq\lambda^2I_s,\qquad
 \operatorname{LCD}_{\alpha,\gamma}(\operatorname{ran}A^{\mathsf T})\ge D.
 \tag{2}
\]
Assume the last panel has more than \(s\) coordinates.
The LCD and concentration conventions are those in [RV09](../audits/literature/RV09/Yin_U001.md#concentration-and-lcd).
Whiten with \((AA^{\mathsf T})^{-1/2}\); the resulting matrix has orthonormal rows and identifies projection onto \(\operatorname{ran}A^{\mathsf T}\).
The infinity ball in (1) is contained in a Euclidean ball of radius \(2^{d-1}\sqrt{s}\delta/\lambda\) after whitening.
Increase the radius to meet the threshold in [Theorem 4.2](../audits/literature/RV09/Yin_U001.md#distance-to-subspace), and enclose closed events in a larger open ball.
For fixed \(s,d,\gamma\), (1) gives
\[
 p\le
 \left[C_{s,d,\gamma}(\delta/\lambda+D^{-1})^s+
       C_s e^{-c\alpha^2}+\eta_0\right]^{1/2^{d-1}}.       \tag{3}
\]
This uses the source only at its inspected statement and normalization scope.

For \(n^q\) tests, choose \(\lambda\ge n^{-a}\), \(D\ge n^L\), and \(\delta=n^{-a-L}\).
If the other two terms in (3) are \(O(n^{-H})\), the union is summable whenever
\[
              \min(Ls,H)>(q+1)2^{d-1}.                  \tag{4}
\]
Any exception already present in the old-block conditioning needs its own summable marginal bound.
Increasing the number of nodes does not establish (2); it can expose exact linear dependencies instead.
Likewise the degree \(d\) must remain fixed in this argument: substituting a growing restoration-block degree changes the decoupling exponent in (4).

## Actual missing input

At a symmetric Wigner border, condition on the old principal block before exposing the cross edges.
The second occurrence of an edge is the same sign; keep it in the polynomial before differencing.
A decoupled linear form with independent replacement coordinates is useful only if it arises by (1) from the actual original-law statistic.

The unproved interface is (2) for the joint coefficient matrix associated with a chosen finite set of spectral nodes and legal Schur observations, together with an exceptional probability strong enough for (4).
A coefficient-algebra detector supplies an algebraic direction but not a large LCD of its realized physical row space.
The [irreducible sign example](../ledger/Yin_L_F0070_v3.md#density-obstructions) and the [projected-area cancellation](../ledger/Yin_L_F0069_v2.md#sign-obstruction) prevent replacing this obligation by a coefficient Gram or Frobenius energy statement.

Before attempting a new arithmetic theorem, test whether the [existing oversampled subspace estimate](../claims/Yin_C_F0196_v5.md#restricted-small-ball) fits the actual exposure.
When it does, only its joint transverse covariance and subsequent volume comparison need new work.
If it does not, identify a specific realization and coefficient row space in (2), and search for its arithmetic obstruction before allocating a general inverse Littlewood--Offord argument.

The inequality (3) was developed by a research delegate and checked in the main-agent assembly on 19 November 2026.
It is retained as a conditional research calculation, without independent review or adoption of an original-law small-singular-value theorem.
