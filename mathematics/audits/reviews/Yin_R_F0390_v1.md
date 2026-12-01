---
author: Yin
---

# Independent review of the original middle-color projection and the multi-color product

<a id="middle-linear-whole-proof"></a>
## Finding and relationship to prior work

Review performed on 2026-12-01T22:58 UTC for Yin.
I did not develop the v1 rectangular middle-color projection, its application to the multi-color polynomial, the conditional slice argument, or the real and conjugate residue targets.
I previously developed a related F0013 reverse-column comparison in C376v15.
Here that previously accepted input is used at its fixed scope; I checked the actual conditions of its new application and do not give a new independent verdict on its original proof.
Only the fixed C387v1 and its necessary fixed predecessors were used for this review.

Both the projection estimate and the additional ordinary determinant hold at their stated scopes.
The projection uses true real Wigner colors with fixed second moments, a fixed finite set of formally scalar-linearly independent real polynomial columns, and any of the prescribed rows.
On its exponentially likely background event, testing one specified background-measurable complex vector with \(\Gamma>0\), output projection of codimension at most \(\delta N\) and fixed translation gives the exponential bound conditional also on the original middle diagonal.
Each test is fixed before sampling the true strict upper triangle; there is no exponentially likely assertion simultaneous over all vectors selected after that draw.

For the product \(P=(c_0+T)(h(X,Z)+XY+YX+\sum_j\alpha_j Z_j Y Z_j)\), the written theorem takes finitely many independent real Wigner colors with fourth upper moments and second real diagonal moments, nonzero real \(\alpha_j\) and affine real \(h\) in the indicated colors.
At each prescribed complex \(\omega\), its normalized ordinary logarithm converges in probability through all dimensions and almost surely along all dyadics, with the full almost-sure limsup equal to the finite free logarithm under every cross-size coupling.
The theorem gives this fixed-center conclusion separately and does not entail full-sequence almost-sure ordinary convergence.

### A large set of coefficients on the one true strict upper triangle

Every real scalar unit combination of the formal \(U_\nu\)'s is nonzero at the free semicircular tuple by faithful polynomial evaluation.
Its squared \(L^2\) norm has a positive minimum and its operator norm a finite maximum on the coefficient sphere.
This gives uniform positive fractions of singular values above a fixed positive threshold.
A whole original independent row-group change has bounded rank effect on each fixed polynomial column, on each fixed combination, and on the corresponding Hermitian dilation.
The expected weak singular comparisons and bounded differences therefore give exponential bounds for the finite net and for the counts above a fixed individual cap higher than all free norms.
Each capped column has fixed norm, its discrepancy costs arbitrarily small fixed fractional rank, and the rank of the sum of those discrepancies is bounded by the sum of the individual ranks.
A fixed norm net then controls the entire coefficient sphere on the original columns, including a common positive-fraction lower count for an arbitrary later background-dependent unit combination.

For real \(w\), normalize \(v_\nu=V_\nu w\) by \(\Gamma\), choose a unit vector \(a=v_{\nu_*}\), and put \(\theta_\nu=v_\nu^\mathsf T a\).
The coefficient vector has norm at least one.
On a large left singular subspace of \(\sum\theta_\nu U_\nu\), the map \(u\mapsto F a\) has floor \(b_0\), where \(F=\sum_\nu(U_\nu^\mathsf T u)v_\nu^\mathsf T\).
Removing the excluded output projection space, the high singular spaces of the individual columns and all the \(d^2\) conditions \(U_\nu^\mathsf T u\perp v_\mu\) leaves a positive fraction.
On it \(F\) and \(F^\mathsf T\) have orthogonal column spaces, so \(\|F+F^\mathsf T\|_{\rm HS}^2=2\|F\|_{\rm HS}^2\).
Freeze the genuine diagonal of \(Y\).
Its remaining raw independent coefficients against \(u\) are exactly \(N^{-1/2}(F_{ij}+F_{ji})\), \(i<j\).
To discard all diagonal coefficients, take the \(O(\varepsilon N)\) largest coordinates of \(\sum_\nu|(v_\nu)_i|^2\), impose \(P_SU_\nu^\mathsf T u=0\) there, and use the capped individual transpose norms elsewhere.
This gives \(\|\operatorname{diag}F\|^2\le C_dH^2\|u\|^2/(\varepsilon N)\).
Since \(\sum_{i<j}|F_{ij}+F_{ji}|^2=\|F\|_{\rm HS}^2-2\|\operatorname{diag}F\|^2\), the strict-upper map has \(cN\) real singular values at least \(c/\sqrt N\) by min-max.
The original translated projection inequality applies to actual independent entries with their fixed law.
It proves a constant-width ball bound at \(Ce^{-cN}\) conditional on the specified information, even for an identically zero diagonal.

For complex input \(w\), some real or imaginary component attains at least \(\Gamma(w)/\sqrt2\) for the corresponding real row maps.
The conjugation-stable subspace \(\operatorname{ran}\Pi\cap\overline{\operatorname{ran}\Pi}\) loses at most twice the allowed complex codimension, and projection there commutes with taking the chosen component.
Any complex \(Dw\) is part of the frozen translation.
The real proof with this extra rank budget proves the original complex-vector assertion.

### Exact signed pivot and the native-scale estimates

For \(\omega\ne0\) eliminate the two-column negative exchange blocks from the \(4+2k\) channel pencil.
The \(uv\) pivot adds \(XY+YX\) at the root and each pivot \((0,-I;-I,\alpha_jY)\) adds \(\alpha_j Z_jYZ_j\).
This gives \((B,\lambda I;\lambda I,\epsilon A)\), \(A=c_0+T\), with \(\lambda^2/\epsilon=\omega\); swapping columns and pivoting at \(\lambda I\) gives the finite modulus \(|\det(AB-\omega I)|\) because the scaling cancels and \(|\epsilon|=1\).
The free unitriangular elimination contributes the same log, with auxiliary trace \(1/(4+2k)\).
At zero omit the last channel; the principal pencil has \(3+2k\) channels and the remaining ordinary scalar \(A\) is the independent real affine factor already controlled at that exact center and on those same dimensions.

For a real nonzero level the pencil is real symmetric. For a nonreal level the constant crossing is complex and the actual matrix is complex symmetric in ordinary transpose, with real symmetric variable coefficient matrices.
Cutting each strict upper law at \(T_0=\sqrt N/\log^3(N+3)\), centering and taking a real independent symmetrized difference gives the even-walk norm comparison after fixed variance and cutoff rescaling.
The Schatten even-power convexity used for symmetrization and the \(N\) passage from normalized trace to norm are harmless at power \(2\lceil\log^2N\rceil\).
The deterministic mean correction is \(O(\sqrt N T_0^{-3})\).
The expected count of two adjacent edges above \(T_0\) is \(O(N^3T_0^{-8})=O(N^{-1}\log^{24}N)\), dyadically summable.
No edge exceeds raw \(\sqrt N\) except with vanishing and dyadically summable failure by finite fourth moment, using the dyadic tail integral, and the corresponding diagonal uses its second moment.
Thus the full generators and all deterministic prefixes satisfy the required fixed norm on the announced modes.
For a near-full prefix, the drift after dividing by \(\rho=\sqrt{M/N}\) varies on a compact semialgebraic interval of scalar multiples of that drift.
All these affine pencils are full: take commuting values with \(2x+\sum\alpha_j z_j^2\ne0\) and vary \(y\) off the displayed root, also keeping \(c_0+t\ne0\) for the two-factor pencil.
The same is true after scaling the generators by positive \(\rho\).
The third-upper-moment affine count requires only second moments on the diagonal, so the hypotheses here suffice for its polynomial window, including a completely nonselfadjoint constant matrix.
Its fixed-grid bounded differences permit the union over the \(O(N)\) required deterministic prefixes.

### An independent slice, actual graph coordinates and all low directions

In the projection theorem take column list \((X,I,Z_1,\dots,Z_k)\) and row list \((I,X,\alpha_1Z_1,\dots,\alpha_k Z_k)^\mathsf T\).
Their same \(Y\) produces precisely all \(k+2\) occurrences of that matrix in \(B\), with \(\Gamma(w)\ge\|w\|\).
Conditional on the other colors and the raw middle diagonal, the truncated \(A^{-1}\Pi\), \(\Pi=\mathbf1_{|A|>\eta_0}\), is fixed and its discarded rank is small at fixed sufficiently small \(\eta_0\).
The scalar semicircle law and independent-row counts give the required fixed rank margin, also on the true principal prefixes.
On the original small residual, elimination yields \(Bw+\lambda q=O(a_N)\), \(\epsilon A q+\lambda w=O(a_N)\).
The bounded full-generator guard gives lower bounds on both \(\|w\|\) and \(\|q\|\) for an old unit low vector.
Thus the normalized root component has residual \(o(1)\) in \(\Pi Bw-\omega A^{-1}\Pi w\); at zero the test is \(Bw\).
No inverse on the complementary small-eigenvalue space of \(A\) is required.

The small right singular spaces of \(\theta_0X+\sum\theta_j Z_j+bI\) are measurable in the chosen background for a deterministic finite parameter mesh.
Their ranks can be restricted to an arbitrarily small fixed fraction because every unit linear-coefficient expression is a nonzero scalar polynomial, even with complex \(\theta,b\), and the free compact-family small singular masses tend uniformly to zero.
The norm guard allows a fixed mesh; scalar centers outside a fixed disk automatically have a lower floor.
First fix a geometric vector tolerance small relative to the width of the translated middle-color test and the finite operator guards.
Next take the rank fraction so small that the complex sphere nets have entropy less than its exponential probability margin.
Then choose the affine singular window and refine its parameter mesh with slack at this tolerance.
The same union permits all coordinate subspaces on at most \(\sqrt N\) sites.
These candidate vectors are fixed before the strict-upper \(Y\) draw, and the actual \(Y\) norm event is paid separately after their conditional union.
Consequently every root of every genuine low unit vector retains constant norm after the stated small physical deletions.

The exchange rows also give \(f_u=Yw,\ f_v=Xw,\ f_{r_j}=Z_jw,\ f_{p_j}=\alpha_jYZ_jw\) up to the common small error.
Applying each real symmetric coefficient matrix to this graph yields precisely the four types of displayed bilinear observations, including \(\epsilon e_a q\).
If \(e_0\) and all \(\alpha_j e_{r_j}\) are small, smallness of all raw observations makes every remaining coordinate of the unit \(e\) small using the root and last-channel mass.
Otherwise the \(Y\) observation gives small residual of one of the tested affine forms on the root, forcing proximity to one of the already excluded background spaces.
This gives a strict uniform channel margin, first on the actual right low space and on the left by entrywise conjugation of the complex symmetric pencil.
This argument uses neither a positive physical Dyson root nor independence of the repeated \(Y\)'s.

### Original panels at real and nonreal centers

At \(c_0+t\ne0\), eliminate the scalar pivots to the single equation \(y(2x+\sum\alpha_j\zeta_j^2)+h(x,\zeta)=\omega/(c_0+t)\), with the right side zero for the reduced zero pencil.
The displayed fiber points have nonzero derivative in \(y\), hence a rank-one inverse pole because the auxiliary blocks remain invertible and only the single root pivot vanishes.
The root vector with first component one gives the listed same-color residues: \(h_x=(d_x+y)e_0+e_u\), \(h_y=xe_0+e_v+\sum\alpha_j\zeta_j e_{r_j}\), \(h_{z_j}=(d_j+\alpha_j y\zeta_j)e_0+e_{p_j}\) and \(h_t=-\lambda e_a/(c_0+t)\).
There is no \(t\)-variable or last residue in the zero-center pencil.

At a nonreal level, a real functional on complex symmetric output has a complex symmetric matrix \(C\).
The physical scalar kernel is the half-sum of the source inverse expression and its entrywise complex conjugate at the very same old real variables.
This combination is a rational expression in one free family, and a scalar identity therefore holds at all regular matrix substitutions.
Take a generic commuting fiber point as above in complex variables.
The conjugate polynomial denominator corresponds to \(\bar\omega\), which is distinct from \(\omega\), so the residue at the original simple pole gives the complex equation \(h_j^\mathsf T\bar C h_j=0\).
This detects both real directions in every complex multiple of \(h_jh_j^\mathsf T\).
At a real level the two kernels agree and the real equation suffices.
At \((x_0,0),(x_0+1,0),(x_0,e_j)\) the \(y\)-sources span \(e_0,e_v,e_{r_j}\) by real differences and \(\alpha_j\ne0\).
Together with the real \(z_j\)-sources at zero \(\zeta\) and \(e_a\) when present, their squares give a positive complementary matrix on \(e_u^\perp\).
Adding one \(h_xh_x^\mathsf T\) yields an invertible matrix because its \(u\)-coordinate is one, also when the other coordinates are complex.

The single-color raw scalar identities hold on true invertible finite real samples, including the coefficient conjugations when \(\omega\) is nonreal.
At a singular old prefix with a positive separating gap, perturb to nearby invertible real inputs of the same size, possible by the nonzero scalar determinant specialization.
The complementary inverse converges in norm by singular-subspace separation.
Each identity costs only the fixed multiple of \(r\) ranks from subtracting omitted modes of the full inverse, and that rank bound is closed in the limit.
For the Takagi factorization \(U^\mathsf T\mathcal L U=\Sigma\), the truncated inverse really is \(U_{\rm top}\Sigma_{\rm top}^{-1}U_{\rm top}^\mathsf T\).
The formal scalar kernel space is unchanged by the invertible real native dilation of the free generators, up to the nonzero overall inverse scalar.
After projecting away its finitely many rank discrepancies, the remaining functionals have a positive singular surplus between two deterministic panels by the old real-tuple fixed-height comparison.
Their convex hull contains the two needed targets even with the \(o(N)\) auxiliary constraints.
This step first tests bounded regularizations, and exact rank at a singular old matrix uses a deterministic perturbation, not another draw from the original law.

### Genuine ordinary return and probability modes

At \(n_0=n-B_0\), \(B_0=\lceil N^{1-\gamma\beta/2}\rceil\), the initial omissions \(mB_0+j\) exceed the entire count \(CN a_N^\beta\) below the smallest controlled height.
Integration of \(Ct^{\beta-1}\) and the original upper tail leave the finite free log for the two trimmed initial products.
On adding each true physical site the paired volume inequality gains \(2m\) factors and lowers the deficit by \(m\).
The complex-to-real input projection retains a positive fraction of the singular count, and the previously proved uniform channel margin gives width \(c\sqrt{d/N}\) for the original coordinates.
Alternatively the old moderate singular values pay the gain.
The net and conditioned raw norm exceptions sum in the announced modes, and \(B_0\log N=o(N)\).
The endpoint difference between \(H\) and \(2H\) bounds the adjacent logarithm.

Across the last \(4H\) sites the initial \(r\le2H\) and the old frames are measurable before the external columns.
The pure \(x\)-source on active channel \(u\) is exactly the original old root component.
After the actual puncture its real or imaginary part has a constant-sized response, so real tests grow the old active volume.
Two disjoint maximum-volume realified bases reproduce the same entire linear observation.
Late matched pairs give the positive complementary target and have both ordered mixed terms and bottom observations zero as required.
At zero bottom every one of the \(2r\) early slots is used in the two old linear factors.
The original return is an ordinary transpose, so the leading coefficient contains the square of the same complex determinant, whose modulus is its squared volume.
Every restored bottom entry forces another early--early quadratic with the inverse-gap cost bounded by the next singular value; a suitably large \(A_*\) absorbs all \(N^{O(H)}\) factors.
The regular target has full determinant and uses \(m\) independent pairs on the first \(n\) physical sites even after intervening terminal additions.
Old guard failures for the prescribed prefixes can be charged before testing their new columns, and internal omitted-site links already revealed do not enter the top degree.

The actual independent raw vector at each site has one coordinate per allowed color of positive variance.
In a product of the fixed \(2m\) distinct sites, the two-copy tensor test has uniform square-integrability by the integrable product of the squared vector norms, and a real or imaginary scalar projection preserves a fixed share of its coefficient norm.
Conditional fair selectors pick between true endpoint vectors simultaneously for the whole site; no independent copy of a reflected edge is introduced.
The reverse-column estimate thus gives \(O(r)(K/(r+1))^{-1/2+o(1)}\) initial failure and \(K^{-1/2+o(1)}\) at each regular old history, \(K=\lfloor N^{1/25}\rfloor\).
Together with the prefix guards these probabilities go to zero at all sizes and have finite sum on dyadic sizes even after the \(O(H)\) terminal union.
The ordinary normalized remainder is \(O(H^3\log N/N)\) plus the adjacent term.
The original upper bound and the constant-pivot determinant identities give the claimed ordinary log and all-size limsup.
At zero both factors converge on the same entire dyadic sequence, which is essential before adding their ordinary logarithms.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Middle-color whole proof](#middle-linear-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Middle-color whole proof](#middle-linear-whole-proof) | [Exact conditional statement](../../claims/Yin_C_F0387_v1.md#statement) | Original two-moment real colors, conditional projection, arbitrary shift, complex vector and fixed-test quantifiers. |
| [Middle-color whole proof](#middle-linear-whole-proof) | [Prescribed-point application](../../claims/Yin_C_F0387_v1.md#application) | True fourth-upper second-diagonal laws, one repeated middle color, arbitrary affine drift and all prescribed complex nodes separately. |
| [Middle-color whole proof](#middle-linear-whole-proof) | [Macroscopic rank proof](../../claims/Yin_C_F0387_v1.md#argument) | Formal independence, weak singular law and original bounded-rank concentration on coefficient nets. |
| [Middle-color whole proof](#middle-linear-whole-proof) | [Strict upper map](../../claims/Yin_C_F0387_v1.md#strict-upper) | Reflected sums, disjoint old output spaces, diagonal removal and realification of the projected norm. |
| [Middle-color whole proof](#middle-linear-whole-proof) | [Genuine pencil](../../claims/Yin_C_F0387_v1.md#pencil) | Exact root elimination, signs, transpose symmetry, zero factor and fourth-moment norm guard. |
| [Middle-color whole proof](#middle-linear-whole-proof) | [Actual low-space test](../../claims/Yin_C_F0387_v1.md#slice-test) | Conditioning, native counts, measurable small slices, complex coefficient forms and the true punctured root. |
| [Middle-color whole proof](#middle-linear-whole-proof) | [Simple scalar fiber](../../claims/Yin_C_F0387_v1.md#fiber) | Nonreal original/adjoint pole separation in one original tuple, real complementary and invertible complex symmetric targets. |
| [Middle-color whole proof](#middle-linear-whole-proof) | [Actual terminal](../../claims/Yin_C_F0387_v1.md#return) | Paired trims, Takagi old top, one transpose-return volume squared, raw selectors, four terminal guards and size quantifiers. |
| [Middle-color whole proof](#middle-linear-whole-proof) | [Native count](../../claims/Yin_C_F0195_v2.md#statement) | Uniform compact semialgebraic drift with third upper and second diagonal moments. |
| [Middle-color whole proof](#middle-linear-whole-proof) | [True supported projection](../../claims/Yin_C_F0367_v7.md#support) | Original translated small-ball bound after real support restriction. |
| [Middle-color whole proof](#middle-linear-whole-proof) | [Bounded core norm](../../claims/Yin_C_F0373_v5.md#core-norm) | Even GOE comparison on symmetrized capped upper inputs. |
| [Middle-color whole proof](#middle-linear-whole-proof) | [Real zero factor](../../claims/Yin_C_F0353_v2.md#statement) | Free affine scalar ordinary limit, all-size probability and common whole-dyadic convergence. |
| [Middle-color whole proof](#middle-linear-whole-proof) | [True fiber comparison](../../claims/Yin_C_F0373_v23.md#zero-residues) | Scalar kernel quotient, rank-closed singular histories and exact dense matched probes. |
| [Middle-color whole proof](#middle-linear-whole-proof) | [Prior single-middle architecture](../../claims/Yin_C_F0373_v24.md#ordinary-real) | Prior original true-prefix terminal from the real six-channel proof at its established scope. |
| [Middle-color whole proof](#middle-linear-whole-proof) | [Paired projected volumes](../../claims/Yin_C_F0366_v1.md#statement) | Two original projected borders and retained-product gain. |
| [Middle-color whole proof](#middle-linear-whole-proof) | [Original coefficient matching](../../claims/Yin_C_F0376_v15.md#return) | Applicability of the previously accepted reverse-column and whole-site-selector calculation to the fixed new group degree. |
