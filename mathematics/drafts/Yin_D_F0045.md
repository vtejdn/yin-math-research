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
