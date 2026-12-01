---
author: Yin
---

# Brown convergence for the commutator cubic of two sign Wigner matrices

The four-channel [cyclic realization and physical residue test](../ledger/Yin_L_F0070_v4.md#cyclic) and the [principal trims](Yin_C_F0367_v2.md#statement) concern \(P(x,y)=[x,y]x\).
Here a two-channel exterior with one fresh color joins the principal trims to an ordinary determinant comparison.
The earlier [fixed-power result](Yin_C_F0362_v4.md#statement) concerned \(1+x^qy+yx\) and retains its own hypotheses and review.

<a id="statement"></a>
## Sign model and claimed limits

For each \(N\) let \(X_N,Y_N\) be independent real symmetric matrices with zero diagonal and independent strict upper entries, each an equiprobable sign divided by \(\sqrt N\).
Allow every coupling of these within-size laws across \(N\).
Let \(P_N=[X_N,Y_N]X_N\), let \(p=[s_1,s_2]s_1\) for two free centered variance-one semicirculars, and write \(u(w)=\tau\log|p-w|\).
Let \(s_{N,1}(w)\le\cdots\le s_{N,N}(w)\) be the singular values of \(P_N-wI\) and \(h_N=\lceil\log(N+3)\log\log(N+3)\rceil\).
The proposed conclusions for each such coupling are
\[
 N^{-1}\log|\det(P_N-wI)|\longrightarrow u(w)
 \quad\text{almost surely in local planar }L^1,
 \qquad
 \mu_{P_N}\Longrightarrow\mu_p^{\rm Br}\quad\text{almost surely}.
\]
In the weak conclusion the same event works for all bounded continuous real functions on the plane.
For each fixed \(R,\varepsilon>0\) the corresponding one-size marginals satisfy
\[
 \sum_{N>h_N}\Pr\left\{N^{-1}\int_{|w|\le R}
   \sum_{j=1}^{h_N}\log^-s_{N,j}(w)\,dA(w)>\varepsilon\right\}<\infty .
\]
This is a planar result for one polynomial under the stated sign laws.
The [full finite-variance task](../tasks/Yin_T_F0012_v3.md#contract) includes arbitrary fixed scalar polynomials and arbitrary admissible Hermitian entry laws.

<a id="commutator-exterior"></a>
## An exterior compression with one extra deleted direction per site

For \(w\ne0\), write \(C=[X,Y]\) for the full input matrices and consider the two-channel matrix
\[
 K_w=\begin{pmatrix} C &-wI\\ I&-X\end{pmatrix}.
\]
Eliminating the identity pivot gives \(|\det K_w|=|\det(CX-wI)|\) without requiring \(X\) invertible.
Fix \(Y\) and let \(I_0\) be the omitted sites with complement \(J_0\).
Write \(X_0=X_{J_0J_0},Y_0=Y_{J_0J_0},U=X_{J_0I_0},V=Y_{J_0I_0}\), and \(C_0=[X_0,Y_0]\).
The first old diagonal block of \(K_w\) is \(C_0+UV^{\mathsf T}-VU^{\mathsf T}\).
Removing both site coordinates at each omitted site and the vector \((Ye_i,0)\) leaves the space with isometric frame \(\operatorname{diag}(Q,I_{|J_0|})\) in the old coordinates, where \(Q\) frames \((\operatorname{ran}V)^\perp\).
Since \(Q^{\mathsf T}V=0\), the compression is exactly
\[
 \begin{pmatrix}
 Q^{\mathsf T}C_0Q &-wQ^{\mathsf T}\\
 Q &-X_0
 \end{pmatrix}
 =\operatorname{diag}(Q,I)^*
   \begin{pmatrix}C_0&-wI\\ I&-X_0\end{pmatrix}
   \operatorname{diag}(Q,I).
\]
This removes one additional first-channel direction per independent column of \(V\) when the columns have full rank.
For the near-kernel tests, if a right residual of \(K_w\) at \((f,g)\) is \((e_1,e_2)\), then \((XC-w)f=Xe_1-we_2\).
If a left residual at \((f,g)\) is \((e_1,e_2)\), then \((XC+\bar w)f=-e_2-Xe_1\).
Thus each tested physical first component satisfies a scalar near-eigenvector equation for \(XC\), at \(w\) on the right and \(-\bar w\) on the left.
These calculations identify the original-law exterior and the two scalar equations for the first overlap step.

<a id="one-color-cubic-detector"></a>
## A three-direction detector on the same exterior

Put \(F(a)=[(a,0),(Ya,0),(0,a)]\) and \(B=E_{12}-E_{21}-E_{33}\).
Replacing \(X\) by \(X+e_i a^{\mathsf T}+a e_i^{\mathsf T}\), for a cross column \(a\) padded by zero outside \(J_0\), changes \(K_w\) exactly by
\[
               F(e_i)BF(a)^{\mathsf T}+F(a)BF(e_i)^{\mathsf T}.
\]
The four terms in the first block are \(e_i(Ya)^{\mathsf T}-(Ye_i)a^{\mathsf T}+a(Ye_i)^{\mathsf T}-(Ya)e_i^{\mathsf T}\), and the other change is the negative of the symmetric update in the second diagonal block.
For a regular incoming compression with embedded inverse \(\widehat R\), the highest-degree term in its three-dimensional Schur ratio is therefore
\[
 -\det(H^{\mathsf T}F(e_i))^2\det(F(a)^{\mathsf T}\widehat R F(a)),
\]
where \(H\) is the isometry of the three restored directions and \((\det B)^2=1\).
In particular there is one genuinely independent fresh color when \(Y,X_{J_0J_0},X_{I_0I_0}\) are already exposed.

Here is an invertible detector for the kernels of this particular exterior.
Write \(R=(CX-w)^{-1}\).
Solving \(K_w(f,g)=(b,d)\) gives \(g=R(b-Cd), f=d+Xg\), so the inverse used in the uncompressed kernel has blocks
\[
                  K_w^{-1}=\begin{pmatrix}XR&I-XRC\\R&-RC\end{pmatrix}.
\]
Use the nine physical kernels of \(F(a)^{\mathsf T}K_w^{-1}F(a)\), symmetrizing each physical entry by transpose without complex conjugation.
For the left or right occurrence of \(F\) this inserts factors \(I,Y\) on the first channel and \(I\) on the second.
Thus each entry is a sum of fixed words and words on either side of the one inverse \(R\).

Let \(X_*=\operatorname{diag}(1,-1)\), \(Y_*=(E_{12}+E_{21})/2\), \(Y_d=Y_*+dI\), and use the two evaluations \((sX_*,sY_d)\) for \(d=1,-1\).
Set \(u=(1,-1)^{\mathsf T}, v=(1,1)^{\mathsf T}\).
The commutator \(C_*=[X_*,Y_d]\) is independent of \(d\), and \(C_*X_*=-2Y_*\) has eigenvalue \(1\) on \(u\) and \(-1\) on \(v\).
Moreover \(X_*u=v,\ u^{\mathsf T}C_*=v^{\mathsf T}\), and \(Y_du=(d-1/2)u,\ Y_dv=(d+1/2)v\).
At \(s_0^3=w\ne0\) the residue of \(R\) in \(s\) is \(uu^{\mathsf T}/(6s_0^2)\).
The residue of the kernel entry \(ij\) before symmetrization is \(r_i l_j^{\mathsf T}/(6s_0^2)\), with
\[
 r=(s_0v,s_0^2(d+1/2)v,u),\qquad
 l=(u,s_0(d-1/2)u,-s_0^2v).
\]
Pair its physical block with \(X_*\) by trace.
This functional kills physical scalar matrices, is unchanged by transpose symmetrization, and has \(u^{\mathsf T}X_*v=2\), \(u^{\mathsf T}X_*u=v^{\mathsf T}X_*v=0\).
Equivalently both evaluations and the test can be rotated by the real Hadamard basis, in which the test is symmetric with zero diagonal.
Averaging the two residue pairings over \(d=\pm1\) yields the auxiliary matrix
\[
 \frac{1}{3s_0^2}\operatorname{diag}(s_0,s_0^2,1)
 \begin{pmatrix}1&-1/2&0\\1/2&3/4&0\\0&0&-1\end{pmatrix}
 \operatorname{diag}(1,s_0,s_0^2).                              \tag{1}
\]
The middle determinant equals \(-1\), and the \((1,1)\) entry of the full matrix is \(1/(3s_0)\).
At the same \(s_0\) every other parameter \(w'\ne\pm w\) has zero residue, as does each polynomial term in the inverse.
Excluding equal and opposite nodes in the whole list, including conjugates, therefore isolates one invertible matrix at each node in the joint quotient modulo scalar physical kernels.
This follows by applying the two evaluations to any formal relation and then taking the trace pairings, residues and average; annihilator duality gives membership in the coefficient image.
For the subsequent first-channel deletions its \((1,1)\) entry gives the same single-node detection for \(\operatorname{sym}(XR)\).
These two claims use the actual one-color kernel array for this exterior.

<a id="cubic-initial-flags"></a>
## Starting the determinant comparison in the first physical channel

Use the independent zero-diagonal fair sign laws in the statement and the [principal-trim argument](Yin_C_F0367_v2.md#argument) for this same cubic.
Use \(k=2\lfloor\log^3(N+3)/2\rfloor,\ n=N-k,\ h=h_n\), and put \(K_0=\left(\begin{smallmatrix}C_0&-wI\\I&-X_0\end{smallmatrix}\right)\), a \(2n\)-dimensional matrix.
Write \(t_a\) for its singular values in increasing order.
The [principal trims](Yin_C_F0367_v2.md#argument) transfer to \(N^{-1}\log p_{2n-j}(K_0)\), \(j=h,2h\), with limit \(u(w)\), and \((h/N)\log^-t_{2h+1}\) tends to zero in local planar \(L^1\).
Indeed, subtracting \(C_0\) times the second row from the first and then adding the first column times \(X_0\) to the second gives, after exchanging the two block rows, \(\operatorname{diag}(I,C_0X_0-w)\).
All factors and their inverses have polynomial norm on bounded disks.
Consequently each omitted singular value changes by a factor between \(N^{-c}\) and \(N^c\), the absolute determinant is unchanged, and the added unit values cost at most \(O(j\log N)\) in the unnormalized retained log.
These comparisons extend across the finite spectra by continuity of singular products.

Work first on a bounded compact spectral region off both axes.
Choose \(D_0=12\) distinct upper-half-plane nodes a fixed distance apart and away from the real axis.
For each node let \(r\) be the largest \(1\le r\le2h\) with \(t_r<N^{-Ah}t_{r+1}\), taking \(r=0\) if there is none.
Take \(B=1000\) and \(A=10(B+2)\) for this flag argument.
When \(r>0\), every unit vector in the corresponding bottom \(r\)-dimensional singular frame has residual at most \(N^5N^{-Ah}\) for sufficiently large \(N\), by the deterministic sign norm guard.
Its first physical component \(f\) has norm between \(N^{-5}\) and one.
For the right frame this follows from \(C_0f-wg=e_1\) and \(|w|\) bounded below, and for the left frame it follows from \(-C_0 f+g=e_1\).
The equations of the exterior give residual at most \(N^8N^{-Ah}\) for \(f\) at \(M=X_0C_0\), at \(\lambda=w\) on the right or \(\lambda=-\bar w\) on the left.

Here is how the [several-node sparse-vector and overlap argument](Yin_C_F0186_v42.md#initial-overlap) applies to these projected components.
For any \(d\le D_0\) nodes on the same side, the \(2d\) points \(\lambda_j,\bar\lambda_j\) are separated.
Use the real polynomial \(\prod_{j=1}^d(M-\lambda_j)(M-\bar\lambda_j)\); the top word \((x^2y)^{2d}\) has coefficient one, and \(\|M\|\le N^7\).
For any real unit coefficients \(a_j\), choose \(j\) with \(|a_j|\ge1/\sqrt d\).
The Lagrange polynomial of degree \(2d-1\) that isolates \(\lambda_j\) has norm at most \(cN^{7(2d-1)}\) at \(M\).
Applying it to \(\sum a_j{\rm Re}\, f_j\) gives \(a_j f_j/2\) up to \(cN^{7(2d-1)+8}N^{-Ah}\), also when these physical components have unrelated phases.
Their sum therefore has norm at least \(c'N^{-5-7(2d-1)}\).
After normalizing, the residual of that sum for the displayed real polynomial tends to zero by the same factorization and the superpolynomial gap.
The [fixed-degree sparse near-vector bound](Yin_C_F0186_v42.md#word-spread) then gives the same lower norm after deleting at most \(c'n/\log K_*\) coordinates, up to \(K_*^{-c}\), where \(K_*=C\log^3(N+2)\).
Its failure for a prescribed tuple has probability \(O(N^{-J})\) for any prescribed fixed \(J\), including all its finitely many subsets.
Disjoint bases of \(d\) physical rows as in the overlap argument give conditional probability \(C(n/\log K_*)^{-d/2}\) that all the products with a single fresh raw column of \(V\) have modulus at most \(N^{-B}\).
The basis extraction costs another \(O(\sqrt n)\) in inverse singular value, so \(B\) above dominates \(5+7(2D_0-1)\) and that cost.

Before each of the first \(r\) successive columns of \(V\), choose a unit direction in each bottom frame perpendicular in frame coordinates to all its preceding projected columns.
Its first physical component is precisely the \(f\) tested above because the raw deletion vector is supported in the first channel.
The left and right tests may use the same raw sign column, independent of the old block and previous columns.
Selecting the more frequent side among the nodes assigned a failure at each stage and taking the union over at most \((4h)^{D_0}\) assignments gives a summable bound \(C(4h)^{D_0}(n/\log K_*)^{-D_0/4}+O(N^{-J})\).
The successful projected volumes on either side are at least \(N^{-(B+2)r}\) after normalizing the raw deletion flag, since its column norms do not exceed \(N^2\).
The [complementary exterior-power estimate](Yin_C_F0351_v1.md#adaptive-gap) is for an arbitrary matrix, so it applies to \(K_0\) and this common first-channel flag.
The next compound singular value is at most \(N^{-Ah}\) times the leading value and \(A>4(B+2)\).
The adjacent gap ratios from \(r+1\) through \(2h\) cost \(O(h^3\log N)\) in the log.
The same adjacent comparison applies from the full old determinant when \(r=0\).
Thus the determinant at the end of the first \(r\) deletions is bounded below by
\[
 e^{-c h^3\log N}p_{2n-2h}(K_0)\min(1,t_{2h+1})^{2h}
                                                               \tag{2}
\]
outside sets whose fixed positive area-deviation probabilities are summable, by separated-tuple integration for the \(D_0\) initial tests.
Here and in the remaining flags the original finitely many roots may be discarded in planar statements.

<a id="cubic-terminal-tests"></a>
## The remaining deletions and three-direction restorations

For \(r\le j<k\), expose the next independent column of \(V\) in the first-channel deletion flag without conditioning on the unexposed columns.
At a regular incoming compression its embedded inverse differs from \(K_0^{-1}\) by rank at most \(j\), since the range of its inverse residual is perpendicular to the retained subspace.
The next determinant ratio is the first-channel quadratic form in the raw fresh column divided by its squared length after projection off the previous flag.
This follows from the complementary cofactor identity in an orthonormal completion of the flag.
Consequently it uses \(\operatorname{sym}(X_0R)\) up to rank \(O(k)\); the full rank of \(V\) and the uniform normal geometry are ensured by the [rectangular lower bound](Yin_C_F0351_v8.md#cross-block).
Charge that guard separately from the fresh draws.
The first entry of (1) detects every single node of this quadratic form.
The resulting joint two-panel estimate and its physical-corner hypotheses are verified below together with the corresponding six-panel estimate.

At the end of all \(k\) deletions the determinant is exactly the first exterior determinant by the displayed compression identity.
For restoration use a separate filtration that first reveals \(Y,X_{J_0J_0},X_{I_0I_0}\) and then one column \(a=X_{J_0 i}\) at a time.
Unrevealed column increments vanish on the incoming compressed space by their exact \(F(e_i)\) factors.
If \(\sigma_{\min}(V)\ge c>0\), the whole map of the \(3k\) normals has least singular value at least \(c'(1+\|Y\|)^{-1}\).
In its first coordinate the \(J_0\)-part controls the coefficient of \(Ye_i\), and the \(I_0\)-part then controls the coefficient of \(e_i\); the second coordinate controls its own site vector exactly.
Minimizing over the future normal coefficients proves the same floor for the current three columns after projecting off the future normals.
Hence \(|\det(H^{\mathsf T}F(e_i))|^2\ge cN^{-12}\) on the polynomial guard, and \(a=g/\sqrt N\) costs \(N^{-3}\) in degree six.
The rank discrepancy between the full current \(K_w\) and \(K_0\) padded by an identity on the omitted channels is \(O(k)\), by telescoping the products and using the \(O(k)\) input rank changes.
The incoming embedded inverse has residual \(I-K_w\widehat R\) of rank at most its codimension \(3k\).
Multiplication by the padded old inverse then bounds its discrepancy from \(\widehat R\) by rank \(O(k)\) without assuming the full current pencil invertible.
Replacing the outside \(Y\) factors in \(F(g)\) by their padded old blocks has the same rank cost.
Each symmetrized quadratic kernel therefore differs by rank \(O(k)\) from the corresponding fixed \(K_0^{-1}\) kernel in (1).

For clarity, the following are the hypotheses used in transferring (1) to the random panels.
Take a prescribed finite tuple of upper-half-plane parameters and their conjugates, excluding equal and opposite nodes.
The entries of \(R\) are regular formal series at the origin since \(w\ne0\); their coefficients are rational in the real and imaginary parameters.
All the remaining factors in the kernels are fixed words in \(X,Y\), including the polynomial terms from \(I-XRC\).
The [finite-coefficient-minor construction](Yin_C_F0363_v4.md#patches) therefore selects a real basis for all symmetrized kernels modulo scalars on compact patches off a proper algebraic set, with uniformly bounded coordinates.
Choose patches for each of the finitely many subsets needed in the tests.
Equation (1) and the [joint coefficient identity](Yin_C_F0363_v4.md#quotient) supply a node-supported invertible direction and bounded detector coordinates there; a local cube-root branch suffices in (1).
This argument uses the full joint basis and does not assume the nine kernels at a single node independent.
For first-channel deletions alone the same construction takes the subfamily \(\operatorname{sym}(XR)\), using the nonzero \((1,1)\) detection.

Split \(J_0\) into the required equal asymptotic panels, six for a restoration or two for a deletion.
Every nonzero real unit combination of the selected basis is nonscalar at the free semicirculars, by their free-field evaluation, so a specified distinct free coordinate corner is nonzero by the [free-corner calculation](Yin_C_F0351_v9.md#kernels).
All denominators are \(CX-w\) or its transpose, nonzero free polynomials, with no free singular atom at zero.
Continuity in measure and compactness give a positive fraction above a positive threshold uniformly over the unit coefficients and the compact patch.
The [finite physical-corner transfer](Yin_C_F0351_v6.md#physical-corners) clips and regularizes these inverses and telescopes the fixed exterior word factors, retaining that positive fraction outside an exponentially small old-block error for prescribed tuples.
The two inputs have the canonical sign law rescaled by \(\sqrt{n/N}\to1\), so the same free limit and the same bounded-word, rank-concentration and cutoff comparisons apply.
The \(O(k)\) perturbation ranks fit within this fraction.
The [projected two-panel estimate](Yin_C_F0351_v6.md#border-tests) removes their ranges, the earlier panel-image spans and the allowed small fraction of deleted output coordinates before the first of the tested draws.
Subsequent actual raw entries on the two panels are independent signs at a deletion, and at a restoration the actual six sign panels of the new \(X\) column have product law conditional on the specified past.
All lower-degree terms and normalization factors are measurable coefficients in that same history.
Thus the [polarization and joint-quotient argument](Yin_C_F0363_v4.md#polarization), using the [actual product-panel theorem](Yin_C_F0363_v3.md#statement), gives joint small-ratio bounds \(C n^{-d/128}+Ce^{-cn}\) on \(d\) prescribed restoration nodes at threshold \(N^{-20}\).
The threshold is smaller than the leading raw coefficient, at least \(cN^{-15}\).
For each later deletion the identical degree-two argument gives \(Cn^{-d/8}+Ce^{-cn}\) at threshold \(N^{-7}\), since the raw column has squared norm \(n\), the projected denominator is at most \(n\), and the first-channel detector is nonzero.
More explicitly, after \(b\) panel pairs use the polarized three-dimensional determinant with the remaining \(3-b\) arguments set to the detector (1).
The initial value is a nonzero constant multiple of its determinant, bounded below on the selected compact patch.
When the last pair is kept together, evaluation of its coefficient functional at (1) is the preceding polarized quantity.
Every term pairing the last panel to an earlier panel has coefficient vector in the span of images of those previously drawn vectors under the corresponding kernels, a fixed-dimensional subspace known before the penultimate draw.
Projecting it off in the two-panel test, the node-supported detector lower-bounds the joint basis coefficient norm on the subset where the preceding polarized quantities exceed a fixed threshold.
The complement pays its preceding smallness probability before the new pair is drawn.
Induction over the three pairs and summation over the finitely many node subsets give \(O(n^{-d/2})+O(e^{-cn})\) for joint smallness of the full six-panel difference.
The six genuine product resamplings take its \(64\)-th root; the degree-six term survives and every lower degree vanishes, giving \(d/128\).
The one-pair deletion test takes a fourth root and gives \(d/8\).
Test a single transition only when its incoming determinant is nonzero.
A first outgoing zero following a good start then counts as an ordinary bad transition.

For each filtration separately assign \(D=256\) generic separated nodes to chronological bad steps.
The product of the conditional bounds, summed over assignments, is at most \(C k^{256}n^{-2}\) plus summable guard errors, uniformly on the compact patches.
At each assigned step the set of assigned bad nodes must pass its conditional test given all earlier draws; multiply these uniform bounds by conditioning successively, starting with the last assigned step.
For each fixed tuple, the old-block events are independent of the current fresh column at the corresponding stage and are charged outside the chronological product.
The rectangular exception is charged once in the restoration filtration, where all of \(Y\) is already visible; for deletions only the current column is tested, and any global rectangular failure is added after these tests.
The [tuple-patch area argument](Yin_C_F0363_v4.md#area) applies since the discarded equal/opposite coincidences and algebraic rank-drop sets have ambient product measure zero.
For any fixed area tolerance remove thin strips at the axes, choose the separation for the tested area, and exhaust the remaining parameter tuples by compact patches up to smaller discarded product measure than the lower bound for tuples in a bad set.
Reflection is valid for real matrices.
Combining the two filtrations with (2) gives, apart from sets whose positive area-deviation probabilities are summable,
\[
 |\det(P_N-w)|\ge
 e^{-c(h^3+k)\log N}p_{2n-2h}(K_0)\min(1,t_{2h+1})^{2h}.
                                                               \tag{3}
\]
The normalized deterministic logarithmic loss tends to zero.
With the old-minor trims transferred above and the corresponding full-size upper trim, the [exceptional-area and logarithmic-potential passage](Yin_C_F0363_v4.md#area) yields a candidate proof of almost-sure local planar \(L^1\) convergence of \(N^{-1}\log|\det(P_N-w)|\) to \(u(w)\) and hence weak convergence to the Brown measure for this sign cubic under each permitted coupling.
In particular the negative parts of the ordinary and limiting potentials have uniformly bounded disk \(L^2\) norms by Jensen for the logarithmic kernel; this controls their contribution on sets of vanishing area.
The independent-across-dimensions coupling and the second Borel--Cantelli lemma then give summability of fixed positive deviations of the normalized, disk-integrated bottom-\(h_N\) negative-log sum, since that sum tends almost surely to zero by the ordinary and trimmed limits.
The principal trims and the ordinary-determinant restoration have separate proof obligations.

## Current assessment
[Selected decision](#decision-commutator-terminal-reviewed)

## Assessment history

### Decision commutator-terminal-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-01T17:45 |
| status | open |
| reason | The two-channel exterior, three-direction detector, original-law first-channel flag and conditional six-panel restoration give a candidate complete argument for the specified sign cubic. Independent examination of this chain is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sign model and claimed limits](#statement) | Two independent zero-diagonal real sign Wigner matrices, arbitrary cross-size couplings, local planar logarithms, weak Brown convergence and the bottom-log deviation series. |
| argument | [Two-channel exterior](#commutator-exterior) | Exact compression, physical graph equations, initial overlaps, restoration and passage to the Brown limit in the ensuing sections. |
| support | [One-color detector](#one-color-cubic-detector) | Actual fresh-column variation, polynomial inverse terms and a node-supported invertible residue for its three directions. |
| support | [Initial deletions](#cubic-initial-flags) | Gaps of arbitrary parity, projected first components, interpolation, common-column overlaps and comparison with the old trimmed product. |
| support | [Terminal tests](#cubic-terminal-tests) | Physical-corner transfer, six independent panels, quantifiers of the chronological probability and integration arguments, and the final determinant lower bound. |
| support | [Scalar principal trims](Yin_C_F0367_v2.md#argument) | The two retained logarithms and the adjacent loss for the original commutator cubic on both the full and prescribed near-full principal blocks. |

### Decision commutator-terminal-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-01T17:54 |
| status | proved |
| reason | Compatible principal trims, the first-channel deletion flag and the three-direction Schur restoration yield the untrimmed planar logarithm and Brown limit for the original zero-diagonal sign cubic. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Sign commutator cubic](#statement) | Two zero-diagonal real sign colors, arbitrary cross-size coupling, ordinary planar potentials, Brown measures and bottom-log deviations. |
| argument | [Full determinant restoration](#commutator-exterior) | Two-channel exterior, three-direction residue, original-law deletions, independent-panel restoration and area estimates. |
| dependency | [Principal trims](Yin_C_F0367_v2.md#statement) | The two trimmed products and adjacent singular-value loss in the same model. |
| review | [Independent terminal whole-proof review](../audits/reviews/Yin_R_F0370_v5.md#commutator-terminal-whole-proof) | Full cubic restoration, compatibility with the principal trims, error summability and the precise spectral conclusions. |
