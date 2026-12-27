---
author: Yin
---

# Independent review of the diagonal derivative of a kernel projection

## Finding

At 2026-12-27T14:52 UTC I completed the mathematical check for Yin of [C2091 v2 through its initial decision](../../claims/Yin_C_A2091_v2.md#decision-initial), dated 2026-12-27T14:49 UTC.
I worked in a separate agent context and took no part in developing the proof.
I received the fixed submission and review instructions, with no development discussion, author defense or earlier verdict on this claim.
I formed my findings from the statement, argument, [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) and the pertinent mathematical inputs before checking the selected decisions and review coverage of the direct dependencies.

The complete argument establishes (1)–(9) under the stated hypotheses, including the closure assertion on the full lamp space, the uniform conclusion for the bounded velocities and both applications.
The obstruction concerns recovery of the diagonal response in the specified algebra.
The lattice example rules out inferring such recovery even from integer rank with bounded costs.
The existence of a fractional kernel in A0001 remains open.

### Components, fields and the derivative

Right translations preserve each coordinate type and act freely on sites.
The setwise stabilizer of a finite component therefore embeds in a finite permutation group and is trivial in a torsion-free group.
Two sites of one type in that component would give a nonidentity stabilizer, since a translate meeting the component equals it.
Thus each represented type contributes its diagonal exactly once to the root sum for that orbit, giving the ordinary rank.

On the initial range the Gram operator of \(M_w\pi_0\) is at least the identity.
This proves the projection formula and supplies the uniform inverse bound for strong continuity under coordinatewise changes of \(b\).
In a finite set of variables the successive rank-one inverse formulas have no singularities on the box, so a zero event is constant almost everywhere conditional on the outside.
It is then independent of every finite cylinder and hence of itself.
Continuity and full support turn probability one of vanishing into identical vanishing.
At \(b=4\) the matrix \(T\) is \(\pi_0/4\).
If \(T_{ik}\) and \(T_{kj}\) are almost surely nonzero, then \(\partial_{b_k}T_{ij}=-T_{ik}T_{kj}\) excludes identical vanishing of \(T_{ij}\).
Induction along paths and countability give (1), including diagonals by positivity.

The origin characters at inverse group indices give the site multipliers for left convolution.
The right translation covariance identifies expected squared column entries with the corresponding translated row entries, giving the finite faithful trace with \(\mathrm t(1)=n\).
The shift extension is torsion-free when \(G\) is, by projecting a finite-order element to \(G\) and then using the torsion-free lamp subgroup.
The second character and the real Cauchy coordinate determine each other off a null set by the Cayley transform.
Keeping the whole first character \(u\) retains the lamp information lost by passing to \(w\).

Conditionally on the weights the squared row entries sum to \(\pi_{ii}\).
The Cauchy characteristic function gives the scale of any omitted finite sum as the sum of its coefficients, yielding a measurable limit in probability independent of exhaustion.
Uniqueness gives covariance and the affine substitution \(D(t)=D+tZ\) for each fixed \(t\).
The Gram derivative on the range is \(2\pi M_a\pi\), so differentiating the inverse gives the minus sign in (3).
Compression cancels the three terms and minus half the diagonal is \(\sum_j c_{ij}a_j-\pi_{ii}a_i\).
For a tail of weight \(\beta\), the union of the events \(c_{ij}|x_j|>r\) has probability at most \(C\beta/r\).
On truncating each summand separately at that event, symmetry removes the means and the variance sum is bounded by \(Cr\beta\) by integrating \(c_{ij}^2 x^2/(1+x^2)\) up to \(r/c_{ij}\) for positive coefficients.
This gives an error probability \(O(\beta/r)\) at tolerance \(r\), uniformly in the cutoff, and proves the claimed limit by finite approximation.
The relative inverse of \(B\) gives the initial kernel projection, and the bounded velocity and weight are rational in the lamps with denominators nonzero almost everywhere.
Clearing such denominators in the displayed output equation preserves its solutions by injectivity.

### Rank after sparse changes

Conditional on the mask, the two nonnegative coefficients of the independent Cauchy variables at each site sum to one.
Thus every fixed substitution preserves the product law with all background variables.
An individual translated lamp changes on a projection of trace at most \(np\) in the amplified space.
The sum and product inequalities telescope, adjunction preserves rank and the three terms in C417 (8) each cost at most the original rank difference.
For a rank approximant \(R'\), the substitution error of \(R\) is at most \(2\operatorname{rk}(R-R')+\omega_{R'}(p)\).
This proves the asserted closure, including all matrices from the indicated rank closure and the local diagonal correction.
For finite expressions with \(l\) occurrences of the resampled lamps and inverse depth \(d\), the same estimates give the common bound \(nl3^d p\) when the remaining inputs are fixed under resampling.

For \(k_b=k_0\wedge\mathbf1_{[-b,b]}(Z)\), the lost trace is bounded by the trace of the complementary spectral cut, which tends to zero.
The equality \(eZk_b=0\) now involves bounded operators, so on almost every fiber it holds on the entire cut range inside the domain of the sampled diagonal.
For a selected \(j\), removal of the \(y_j\) term gives a fixed selfadjoint diagonal on a common domain since \(0\le C_j\le1\).
The projection \(e\) is fixed under this variation.
Pairing vectors in cut ranges for two good parameters \(s,t\) in both orders therefore gives
\[
 (s-t)\langle C_j^{1/2}v_s,C_j^{1/2}v_t\rangle=0 .
\]
One can take all integer cuts together.
Separability allows only countably many parameters with any nonzero image, and the conditional law gives those parameters zero mass.
Increasing the cuts and intersecting the full-measure events over \(j\) forces \(k_0\) into the common zero set of the selected diagonals.
Each infinite component has a selected site almost surely for every fixed \(p>0\), and (1) eliminates this common zero set there.
The two support traces of \(eZe\) agree, so both supports equal \(e\) and its relative inverse is an inverse in the affiliated corner.

Absorbing the local correction into the lower terms leaves the leading word unchanged.
After substitution, freezing all coefficients and copies of \(e\) costs \(o(1)\) in rank uniformly in \(t\), even for unbounded factors.
The leading coefficient of the frozen polynomial is invertible by the preceding compression argument.
For the monic polynomial the indicated companion column has first coordinate \(v\), and its last equation is exactly the kernel equation.
For finitely many distinct parameters the scalar interpolation polynomials in the companion matrix separate these columns.
Equivalently the map from the direct sum of their kernel summands to the \(k\) copies of the corner is injective on affiliated columns.
Its initial support is the whole direct sum by the relative inverse identities, so the sum of the kernel traces is at most \(k\mathrm t(e)\).
Only countably many parameters have positive kernel trace.
Choosing a regular parameter for each \(p\) suffices because the substitution preserves the rank of the original expression and the freezing error is uniform.
This proves (6) and its degree-one case (5) without a selfadjointness restriction.

### Positive thresholds

In the full infinite part \(e=e_\infty\), freezing \(R\) at \(t=1\) costs at most \(\omega_R(p)\) in small spectral mass.
Intersecting the old small spectral projection with the kernel of the difference loses at most that trace and gives zero intersection with the new projection above \(\delta\) in absolute value.
Additional large spectral cuts of the operators justify the norm comparison on their common domain at arbitrarily small further trace cost.
The same estimate allows bounded selfadjoint truncation of the frozen \(R\).

The maximum positive selected weight in a summable row is attained, and ties can be resolved by a fixed enumeration before revealing the fresh Cauchy variables.
At the chosen site the coefficient \(C\) is diagonal, positive and bounded with \(C_{ii}=h_i\).
The remaining operator \(L\) is selfadjoint on the domain of its real diagonal part.
For \(\operatorname{Im}z\le0\), the operator \(L+zC-\mathrm i\delta\) and its adjoint are bounded below in norm by \(\delta\), giving the inverse bound and holomorphy in the open lower half-plane.
The clockwise contour has vanishing arc integral by the quadratic decay of the density and gives the resolvent entry at \(-\mathrm i\).
For the resulting inverse column, diagonality gives \((\delta+h_i)|v_i|^2\le\langle(C+\delta)v,v\rangle\le |v_i|\).
The scalar spectral majorant thus contributes at most \(2\delta/(\delta+h_i)\) at this root.
Summing gives (7), with the local correction costing at most \(np\) for \(H\).
First choosing \(p\) small and then using dominated convergence at fixed \(p\) yields uniformity.
For \(H_L\), intersection with the spectral cut \(|H-H_L|\le s\) changes the tolerance to \(\delta_L+s\) and loses a trace tending to zero at fixed \(s\) by the root convergence in probability.
Taking the upper limit in \(L\) before \(s\downarrow0\) proves the stated conclusion.

### Least witnesses and the lattice example

The finitely generated subgroup reduction preserves the root trace for the matrix and all smaller matrices over that subgroup.
By C892 (1) the least witness has kernel trace in \((0,1)\) and its kernel misses every proper constant coordinate subspace.
Positive finite components would contribute at least one, and a zero component would force an entire coordinate to vanish by translation.
Hence \(e_\infty=1\), also for a group-ring basis change with group-ring inverse since rank and size are preserved.
Each coordinate map on the kernel is injective, so polar decomposition preserves its dimension on taking the closed image, whose projection is available by relative inversion.
The weighted kernel projection depends only on the fixed background and is admissible in (5).
For an involution the two-site blocks instead yield a finite linear combination of translated local variables with coefficients fixed by the weights.

On the torus the nonzero singular value of the displayed \(B\) is \((|1-z|^2+|1-w|^2)^{1/2}\) almost everywhere.
Its logarithm is bounded above and dominates \(\log|1-z|\), whose normalized integral is zero by the double-angle integral.
Thus \(r=1\) and C2087 (3) with monotonicity gives \(K_N\le4\) for every \(N\).
The two axis limits of the transformed kernel line remain distinct under \(S(1,1)\), precluding a continuous projection representative.
A two-type finite component would give finite Fourier support by translation, while a singleton fixes a whole type at zero or one and faithfulness forces the complementary type to be constant as well.
Both possibilities are excluded.
For the triangular change the determinant vanishes only on \(z=1\), and the second coordinate is nonzero on the kernel line almost everywhere.
The inverse is unbounded, and the image is dense in the second coordinate by restricting first to sets where the inverse is bounded.

### The two different corners

For (9) the rank cost of replacing extreme values of \(d'\) is bounded by the root probability of replacement, which tends to zero.
For the bounded version the closed range test for \(q_0\delta_i\) is the vanishing of its adjoint row on \(\ker L^*\).
Upon varying finitely many phases, the restricted \(L_0\), the finitely many rows and the test row have finite-dimensional joint image on \(V\).
Quotienting by their common kernel therefore preserves the test and reduces it to comparing two finite ranks.
The minors are polynomials in the conjugate phases, whose nonzero instances vanish only on Haar-null sets.
For almost every fixed background the event is consequently independent of every finite cylinder of phases and hence has probability zero or one.
Conditional expectation gives a covariant version of \(J\) fixed under phase changes.

The extra columns \(q_0J\) lie in the closed range almost surely.
At \(i\notin S\), evaluating a kernel pair for one phase at a second good phase produces a nonzero multiple of \(q_0\delta_i\) if \((p_0 f)_i\ne0\), since \(d'_i\ne0\).
If two good phases admitted such pairs, this would contradict the closed range test.
Atomlessness and countability thus justify appending \(((1-J)p_0,0)\) at zero cost.
The two block operations cancel the parts through \(J\) and \(1-J\), leaving the sum of the ranks of \(q_0J\) and \((1-J)p_0\).
These ranks dominate the squared \(L^2(\mathrm t)\) norms of the two contractions, which equal \((1-a)\mathrm t(J)\) and \(a(1-\mathrm t(J))\) by the constant diagonals.
Their sum is at least \(\min(a,1-a)\), the upper bound from the original two supports.

For (8) the diagonal of \(Z\) is independent of \(v\) and almost surely nonzero at every site by conditioning on a selected fresh variable with positive coefficient.
Writing \(U=M_w\), the source map \(U p_0\) identifies the two input summands, while \(qUq_0\) identifies the quotients with inverse \(q_0U^{-1}q\), since \(U\) maps the initial range onto the weighted range.
For \(T=M_v Z\) one has \(qT\pi U p_0=qUq_0 T p_0\) by commutation and \(qUp_0=0\).
Thus (9) gives the precise leading rank.
Compression to the leading initial and final supports followed by the adjoint polar isometry gives a square pencil with invertible leading coefficient.
Its generic full rank is a lower bound for the original frozen pencil.
The rank error tends to zero even with phase-dependent competitors, and the two corner traces supply the reverse bound.

### Source scope

I checked the six selected decisions and the applicable parts of their independent findings [R1332](Yin_R_A1332_v1.md#finding), [R893](Yin_R_A0893_v1.md#finding), [R359](Yin_R_A0359_v1.md#rank-filtrations), [R791](Yin_R_A0791_v1.md#finding), [R849](Yin_R_A0849_v1.md#finding) and [R2054](Yin_R_A2054_v1.md#finding).
The cited interfaces suffice at their recorded scopes.
C837 supplies the support interpretation of dimension, with the direct sum bound above checked directly for affiliated columns.
The phase argument and the contour bound are proved in C2091 itself.
The three comparisons listed below supply no required theorem.
I found no missing mathematical or attribution input for this proof.
I did not re-audit the original article behind the CGK09 overview or unrelated results in the dependencies.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2091_v2.md#statement) | Full hypotheses, projection and convergence calculations, lamp algebra on the full first circles, all conclusions (1)–(9) and applications. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2091_v2.md#argument) | Whole proof, including affiliated cuts, polynomial ranks, uniform estimates, least and integer kernels, conditional phase comparison and quotient maps. |
| [Finding](#finding) | [C1376](../../claims/Yin_C_A1376_v1.md#decision-reviewed-regular-lamp-rank) | Lamp indexing, trace, finite quotient and rank-preserving row and column adjunctions, with the conditional extension checked here. |
| [Finding](#finding) | [C935](../../claims/Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Covariant field convention and summed expected root trace on the enlarged probability spaces. |
| [Finding](#finding) | [C417](../../claims/Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Relative inverse identity (8) and factor three for the rank modulus. |
| [Finding](#finding) | [C837](../../claims/Yin_C_A0837_v1.md#decision-reviewed-projected-volumes) | Projection dimension and the image on affiliated columns used for the companion matrix. |
| [Finding](#finding) | [C892](../../claims/Yin_C_A0892_v1.md#decision-reviewed-minimal-fractional-matrix) | Minimality, kernel trace below one and trivial intersection with proper constant subspaces. |
| [Finding](#finding) | [C2087](../../claims/Yin_C_A2087_v1.md#decision-reviewed-hankel-cost) | Monotonicity, integer endpoint of (3) and circle integral for the lattice input. |
| [Finding](#finding) | [C505](../../claims/Yin_C_A0505_v1.md#statement) | Comparison with membership in the rank closure only. |
| [Finding](#finding) | [CGK09](../literature/CGK09/readme.md#unaudited-discovery-overview) | Motivation from rank-one averaging in Appendix A only. |
| [Finding](#finding) | [C2082](../../claims/Yin_C_A2082_v1.md#which-index-would-suffice) | Comparison with ordinary finite-rank differences and prescribed spectral data only. |
