---
author: Yin
---

# Independent review of the last singular direction for the negative transpose sign

## Finding

At 2026-12-26T11:11 UTC I completed an initial independent proof review of the [statement](../../claims/Yin_C_F0589_v1.md#statement) and [entire argument](../../claims/Yin_C_F0589_v1.md#argument) in the [candidate dated 2026-12-26T10:54](../../claims/Yin_C_F0589_v1.md#decision-negative-candidate).
I was a separate reviewing agent with no role in developing this proof.
I read the fixed candidate, the indicated Task scope, its input definitions and the fixed mathematical inputs at the uses below.
I received no development discussion, author defense or prior review finding.

**Both conclusions follow under the stated hypotheses.**
I found no mathematical gap requiring repair in this version.
The projected estimate concerns the ordinary inverse corner with right multiplier \(G\) and a bilinear compression.
The centered limit uses \(1/n\) and hence \(q\) times the free logarithm with normalized channel trace.
The constants can depend on the sample and size and are common to the disks and sheets.
The result holds almost surely along the field-invertible sizes, with arbitrary coupling across sizes.
It supplies neither eventual invertibility nor a choice of zero centering, and covers only the indicated signed case of Axis A.

### Initial projections and the two pivots

I used strict expansion on every sheet outside the finite exclusions and the given least active rank \(r\ge2\).
The site gauge preserves the entry hypotheses and acts by similarity on the pencil.
For the pointwise inputs of the signed preparation, using site loss \(\eta/4\) and \(b=1,r\) yields at least \(\eta n/(256qr^3)\) large site blocks in either case.
The packet tolerance can be taken from the channel comparison before fixing the source count.
The passage to simultaneous area estimates is supplied by the signed preparation.
Hermitian symmetry puts the columns of the original Schur correction in \(\mathcal J_0\otimes\mathbb C^q\) and those of its transpose in \(\overline{\mathcal J_0}\otimes\mathbb C^q\).
After restriction, both ranges and the terms involving the newly omitted inputs vanish modulo \(\mathcal E\).
The estimate on \(N+N^{\mathsf T}\) therefore gives the minus sign and the error on the restricted vector in (1).
The ordinary force and recovery arguments retain the original ranges.

The first projection estimates apply with the same signed preparation, allowing the additional counts after its width choice.
The estimate above \(r\) works with the invertible active block because multiplication by that block or its transpose costs bounded factors in the star calculation.
Including the images under all channel matrix units makes \(P_0\) commute with the repeated channel matrices.
Summing the singular terms through \(H_0\) and bounding the rest in operator norm gives both one-sided bounds on \(C_2\).
At index two both leading lines have projected norm \(\lesssim B_\alpha e^{-u}\).
Thus for \(t\le2u+100\alpha n\) the leading term after the two projections costs at most \(B_\alpha^2 e^{100\alpha n+o(n)}\).

In the large gap the two separate site tests apply at \(z_*\), including the nonzero transformed row in the second test.
The weighted complementary minors use only a bounded number of columns of \(G\) after Jacobi's identity.
Their original factors are bordered minors, so there is no repeated channel determinant loss in the height estimates.
The unscaled cofactor families, with \(P_0\) fixed across levels, allow oscillation averaged over pivots.
For a selected regular pivot the deficit \(O(w)\) at \(z_*\) then costs relative area \(O(w/g_0)\) by submean.
The leading row in \(C(I-e_j(y'_j)^{\mathsf T})\) loses a factor \(\lesssim e^{u-t}\).
Together with the index-two bound this gives \(\|P_0 R_j\|\lesssim B_\alpha\), and transposition gives the other bound.

For the determinant of a two-dimensional restriction the pure leading term vanishes.
In the mixed term, replacing \(P y'_j\) by \(P x_j\) costs \(\lesssim B_\alpha^2 e^{d_*-m'}\) because the projected difference uses only \(\Omega\).
The resulting quadratic form uses the symmetric part of the adjugate, which in order two is the adjugate of the symmetric part.
Its contribution is \(\lesssim B_\alpha^3 e^{s_j^*-2m'}\).
The direct skew estimate costs \(\lesssim B_\alpha(1+e^{d_*-m'})\).
The original rate \(m_-\), or the norm estimate at \(t/2\), suffices unless (2) holds at every passing pivot.
In particular \(\Gamma_j=0\) gives \(s_j^*=-\infty\), so that pivot requires no new projection.

In (2) the errors satisfy both \(\varepsilon e^u/\Gamma\le e^{-60\alpha n}\) and \(\varepsilon e^u\le e^{-60\alpha n}\).
For the pair \(x_j,D_j A_1\) the opposite source forces cancel off \(j\) in (1).
With row \(j\) first, the two-row minors using it are the other entries of the second column, whose \(j\)-th entry vanishes.
The volume is therefore at least the norm of the second column, giving residual \(\lesssim\varepsilon B_\alpha^2/\Gamma\) after orthonormalization.
This permits the two-row determinant test with loss \(e^{O(w)}\) in the lower bound at \(z_*\).
On the disk the weighted determinant has upper scale \(e^{O(w)}\Gamma\), since both observations lie in \(\Omega\).
In the pivot transfer \(X^{\mathsf T}A'=A'\) and \(Y^{\mathsf T}A'-A'\) costs \(\lesssim e^{-t+d_*}\) because \(A'\) is supported there.
The product corrections have one controlled source factor and one factor of size \(\lesssim e^u\) before division by \(C_{ii}\).
The total error on \(\Omega\) relative to \(\Gamma\) is at most \(e^{o(n)}B_\alpha(e^{d_*+u-s}+e^{u-s})\), exponentially small.
This verifies both the full-row bounds and the visible entry in (4).

### Common rows, sources and the changing star

For each order \(k\) the coefficients of the minors in two scalar variables have just \(k+1\) columns.
The tests through size \(k+1\) identify the maximum rank at \(z_*\).
Row replacement in a maximizing minor with its submean lower bound controls all the minors simultaneously for every scalar pair on the retained points.
The ratio of consecutive exterior norms transfers the singular bound at \(k_0\) from \(J\).
An appended minor divided by the selected pivot gives the row error with one use of that bound.
When the rank is below \(k_0\), interpolation at the actual rank is exact, including the zero matrix.

The nonprincipal deletion uses the two original ordinary equations separately.
The complementary minor of \(L^{-1}G\) uses two whole active blocks of columns, so its modulus changes from that of the corresponding minor of \(L^{-1}\) by the factor \(|\det G_{\rm act}|^2\), bounded above and away from zero.
For the intermediate order \(j'\), the compression formula for \(S^{-1}\) gives the lower factor \(\prod_{a=R-j'+1}^R s_a(L)\) up to constants.
Each of these factors times \(\max(1,s_a(L)^{-1})\) is at least one, leaving the requisite lower bound of order \(R-j'\).
Bordering gives the upper estimate.
Grouping the Boolean minors preserves disjoint nonempty changes and makes all the required heights comparable.
Choosing the largest \(e_0\) corner controls the weighted difference on the whole cube, including at the other corners' own scales.

The two positive lists have leaf forces \(-d_{vi_0}B\) and \(-\sigma d_{i_0v}B\) after negating the transpose equation.
The separate stretches follow from disjoint leaves and the original force bound, using \(G^{-\mathsf T}\) on the second input.
The discrepancy is bounded by the retained threshold times polynomial factors.
The joint projection bound on the actual source axes gives the common prescription also at zero error.

For (5), restriction first to \(O'\) gives residual at most \(e^{o(m_n)}\varepsilon e^u/\rho_0\) on the retained singular space, off the prescribed sources.
Only one kernel vector at a time is tested when drawing rows.
Before injectivity the conditional failure probability is at most \(2\theta_0\), so the probability of insufficient rank is at most \(2^{m_0}(2\theta_0)^{m_0/2}=o(1)\).
The accepted row distances give the inverse bound by the determinant.
The discarded norm is at most \(\rho_0\), and the observed rows are in \(\Omega\).
The row inequality then bounds the minimum norm lift through \([N_J B_0,\rho_0 I]\).
Replacement in a largest full-row minor costs at most one per coefficient, so (6) introduces no inverse power of \(\rho_0\).
For each of the finitely many minor choices, Cramer's rule gives a polynomial vector divided by a scalar polynomial after clearing \(\beta_i,\beta_j\), since \(\rho_0\) and the site data are fixed on the disk.
Since \(I\subseteq J\) and \(\rho_0/\Gamma\) is exponentially small, (7) follows.

### The two differentiations and the common source kernel

With the extra borders present before the first elimination, the two extra lifts have ordinary parts \(-z,-z'\) at the scalar deletion.
The two adjoining minors use the same ordering of the pivot, giving \(q_j/p_0=(b_j^\circ)^{\mathsf T}(x-y)\).
The weighted differential on a variation \(W_0\) is
\[
  \beta^2(-z'^{\mathsf T}W_0x+y^{\mathsf T}W_0z).
\]
The factor \(\beta^2\) clears both scalar pivot denominators.
I checked the resolvent orders with the unequal auxiliary row and column lists.
Using the alternative's changing row lift for the row variation and its changing column lift for the column variation gives \(\vartheta u_0 U-v_0^{\mathsf T}V\) and the contractions of \(H_2\) with \(\pi_p U\) and \(-H_1\) with \(\pi_p V\).
The sign of \(V\) matters for the later leaf sum.

The square-free quadratic vector for (9) comes from the alternative alone.
The Schur difference inside the polynomial is kept unreduced, so the two first variations are the stated ones.
The eight additional linear lists can depend on both members.
They enter the linear map of the derivative theorem, while only its excluded forms and the alternative's \(p_1+1\) coefficient maps constrain the groups in advance.
The bound \((D_2+p_1)a_2\) follows.
The possible further deletions are common to all sources and observed corners.
For positive error the quotient \(|\vartheta-1|/\zeta\) at the alternative is at most \(C n\) when the error is below one and at most two otherwise.
Here \(|\vartheta-1|\le C n u_n\) and \(u_n\) is bounded by the alternative's own error.
At zero error the two targets agree exactly.
This gives (9) without an inverse norm in its error.

For (12) the restriction of \([X_1,Y_1]\) to \(O'\) above \(\rho\) has residual bounded by \(C n^4 e^{-m_n}\) after normalization.
The discarded piece changes the augmented map by a triangular left factor with off-diagonal block \((T-T')/\rho\) of bounded norm on the unit ball.
Each projected volume coordinate is homogeneous in the observed isometry entries because the selected bottom rows fix the constant factors.
Thus one coordinate of maximal coefficient norm suffices for the site lower bound on the full volume.
Differentiating \(F(w)\wedge\widehat T(w)(\lambda,\mu)=0\) and dividing by the volume at the site bounds the distance to the augmented range by
\[
 e^{o(n)}\big(\delta+\rho(\|\lambda\|+\|\mu\|)\big).
\]
The projection of this range onto the first coordinates has dimension at most \(2r\).
Varying a single row gives the singular value estimate.
The joint projection bound makes the inverse on \(\Pi[B_0,e_i]\) bounded.
After dropping the pivot, the map \(V_b\) in the proof sends the two lists to \(I\) and \(-I\) up to the stated error.
Its rows therefore test multiples of every coordinate vector by \(\lambda_\nu-\mu_\nu\) against the same space of dimension at most \(2r\).
There are at least \(2r+1\) such coordinates.
This proves the coefficient estimate with the same loss.

The first use at \(\rho_0\) leaves either small or comparable coefficient norms.
For (13), normalizing \(3h_0\) right directions of one list costs the reciprocal of its singular value at that index.
In the middle range the two restricted lists meet the separate stretch and norm tests on \(h_0\) directions, so the one-column prescription yields the factor \(\varepsilon\) when positive.
In the other two ranges the small list is negligible against the single-frame determinant bound, after scaling the larger list in the upper range.
The top \(r\) rows of \(G^{\mathsf T}\) act invertibly on the active entries since \(G\) preserves the active space.
At \(\varepsilon=0\) (13) is immediate.
After discarding the two sets of large directions, (10) and (13) absorb the new truncation term in (12).
Selecting columns by the same coefficient-minor argument keeps this second volume test at bounded width before varying the site.
Restoring the discarded dimensions costs at most \(6h_0+2r+1\) in the singular index, giving \(2r+1+6h_0+2r+1=k_0\).

For (14) the common kernel of the two active observations and \(P(\cdot,0)\) has codimension at most \(2r+1\) and is fixed before \(p\) varies.
On it (16) gives (10) without any term in \(\|P\|\).
For the observed derivative use the fixed combination \(b\) from the zero corner throughout the cube.
The products have two central factors of degree at most \(R-1\) and one affine observation, giving weighted degree \(4(R-1)+1\).
Killing the linear part of this Schur matrix and the two observations at the minimizing site uses at most \(D_1a_1+2r^2\) common restrictions including the excluded forms.
An equal matrix unit then gives (17).
For \(j=1,2\), summing failures over \(2(M_j+1)\) groups loses at most twice the individual site fraction if at least half the groups must pass.
At each remaining site one passing group then avoids all \(M_j\) possible coordinate deletions.

The pivot coordinate of (17) controls \(c_\nu^{(1)}+c_\nu^{(2)}\).
The difference \(x-y\) on \(\Omega\) absorbs the possible cost \(1/e_0\) of the separate coefficients.
Using (11) and the visible entry in (7) now gives \(|\lambda_\nu|\Gamma\lesssim B_\alpha\delta\).
Only at this point can one use
\[
 (|\lambda_\nu|+|\mu_\nu|)\rho_0
 \lesssim B_\alpha\delta(1+\Gamma^{-1})\rho_0\lesssim\delta .
\]
This follows from the two exponential margins for \(\varepsilon e^u\) and the corresponding ones for \(e_0\).
The row inequality transfers the singular bound in (11) to \(K_J\).
Using (4) on \(K A'=\lambda_\nu D_i A'+(\mu_\nu-\lambda_\nu)R_0^{\mathsf T}A'\) and then (6) on \(J\) gives \(\|K_J b\|\lesssim B_\alpha\delta\).
Row interpolation gives the same bound on \(\|K_\Omega b\|\).
Together with the last two terms of (16) this yields (14) for arbitrary \(P\), with exceptional sites allowed to depend on \(P\).

### Marked observations, recovery and limits

In (19) the normalized functionals can have arbitrarily large norm.
Using the sum of squared pairings gives the required strong and weak polynomial tests in \(O(n)\) real variables at each fixed stage, without bounding those variables.
The weak fraction in the word proof can be chosen before the dimensions.
Sampling controls all directions of a passing pair since each has the same admissible menu vector.
If \(\|H_v^{-1}v_*\|>e^{5g_0}\), normalizing the largest pairing row gives modulus at most \((\dim E)e^{-4g_0}\) on every passing direction at this leaf.
The failure count and incidence bound therefore retain a fixed positive fraction of leaves.
Oscillation applies to the adjugate times the numerator and to the determinant times the denominator, allowing fixed bases on the smaller disks.
It gives the required estimate for the single functional, including the trivial zero case.

The volume normalization in (20) costs at most \(e^{g_0}\) off the stated area and center exceptions by averaged oscillation.
With (14) the common scale \(B_\alpha e^{o(n)}\) thus suffices for (19).
Subtracting the augmented combination gives the upper bound from (9) independently of \(\ell\).
After removing \(B\), the sign \(-B^{\mathsf T}=\sigma B\) gives the two weights in the claim.
Transferring the alternatives separately on annulus mass at least \(1/2\) allows different passing sets.
The equality \(\vartheta d_1=\sigma d_2\) produces the distinguished sum.
Two positions per pool leaf suffice elsewhere, with all assignments covered by menus fixed from the candidates.
A common rescaling of the leaf functions cancels in the recovered distance because the sampling exponent is unrestricted.

At the zero corner, contracting with \(c_*\) cancels \(R_0^{\mathsf T}b\) exactly and gives (21) after division by \(\beta(0)^3\).
The residual of the full \(W\) is \(\lesssim B_\alpha e_0\) by the two original force identities and \(e^{-t}\le e_0\).
The recovery inequality applies to \(W\) before estimating its projected \(R_0 b\) term.
This order yields (22) with \(e_0/\Gamma\le e^{-s/2-30\alpha n}\) and no factor \(e^u\).
The resulting leading-line rate allows \(m'=s/2-\alpha n\) in the two-dimensional determinant bound.

The single-member tests can depend on the sample.
The exposure freezes the ordinary correction, channel change, enlarged output space and available graph before the retained product.
Fixing the grouping, zero corner and additional source list leaves mass at least \(n^{-(B_1+6)2^{m_1}-m_0-1}\).
The ordered selection applies to the remaining product with its inherited cuts because the member tests only specify an event there.
The choice of \(B_2\) leaves a strict margin after the fine-disk union, and the exponential term absorbs all bipartitions.
The annulus overlap estimate loses only a fixed factor in area.
The unforced corner alone needs the new tests at the variable point.
The growing counts can be fixed before the original stage starts, with bounded enlarged test widths.
The factor \(e^{2m_n}\) enters the interpolation error and the second truncation level.
The triangular comparison is uniform in that level, and the later polynomial tests allow arbitrary coefficients.
Thus no growing exterior order multiplies the later prescription losses.
The dimension cost per coarse disk has exponent \(2/100+2/100+12/100=16/100\) before fixed-stage factors, below \(1/4\).
Integration and summation use \(\sum_n O(n^{1/100-6})<\infty\), requiring only the single-size laws.
Rational span choices with slack, a countable exhaustion and slow passage through the tolerances give the claimed \(o(n)\) removed dimensions.

The principal approximation controls both the inverse and its exterior square, as required for the skew and determinant tests separately.
Further compression can only decrease the directional tests.
For the final enlarged space \(E_0\) the two cutoff inclusions hold with \(X=E_0,\ Y=\bar E_0\).
The rank-one leading term leaves \(\log^+s_2^\downarrow(C_0)=o(n)\) in area.
Consequently \(0\le J_r(C_0)-J_1(C_0)\le (r-1)\log^+s_2^\downarrow(C_0)\) permits the original scalar in the cutoff comparison.
For the complementary columns \(U_c\) of the chosen unitary the ordinary inverse corner is \(U_c^*M^{-1}G\bar U_c\).
It has the same signed tests as its zero-padded version and singular values comparable to those of \(C_0\) on the compact patches.
The diagonal bound on ordinary sites and \(\mathbb P(\|W_j^\circ\|_{\rm HS}>n^2)=O(n^{-3})\) give a polynomial bound on the ordinary block.
Thus the numerical comparison gives \(\log^+s_1^\downarrow(C_0)+\log\rho'=o(n)\).
Clearing the same denominator in both nonzero families of order at most \(2\dim E_0+1\) gives \(\log\rho'=a_n+o(n)\) in area with a common scalar.
The centering sign is \(c_n=b_n'+a_n/n\).
The fixed exponent bound on the degree-\(O(n)\) determinant upgrades the convergence in area to every finite local \(L^v\), \(v\ge1\), with maximum absolute error over the sheets.

### Sources and limits of the finding

I found the fixed mathematical inputs sufficient at the indicated uses, including the complementary-minor identity with its calculation and source locator in the inverse-power argument.
I found no missing substantive external input in this proof.
I checked the interfaces and the cited calculations used here, accepting the fixed input results at those scopes.
I did not re-audit the complete proofs of the input Claims or their underlying literature.
This finding concerns the fixed Claim and carries no Task completion assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Claim](../../claims/Yin_C_F0589_v1.md#statement) | Signed hypotheses, projected rank-two test and centered limit on field-invertible sizes. |
| [Finding](#finding) | [Proof](../../claims/Yin_C_F0589_v1.md#argument) | Complete proof from the ordinary equations through the comparison in every finite local norm. |
| [Finding](#finding) | [Projected inverse](../../claims/Yin_C_F0589_v1.md#reduction) | Gap split, weighted cofactors and both directional bounds. |
| [Finding](#finding) | [Pivot change](../../claims/Yin_C_F0589_v1.md#pivot) | Volume test and transfer on the restricted rows in (4). |
| [Finding](#finding) | [Rows](../../claims/Yin_C_F0589_v1.md#rows) | Coefficient ranks, consecutive minors and interpolation. |
| [Finding](#finding) | [Primary cube](../../claims/Yin_C_F0589_v1.md#cube) | Nonprincipal orders, grouping, common forces and prescriptions. |
| [Finding](#finding) | [Extra sources](../../claims/Yin_C_F0589_v1.md#interpolation) | Sampling and lift through (7). |
| [Finding](#finding) | [Auxiliary derivative](../../claims/Yin_C_F0589_v1.md#observation) | Augmented Schur minors and common comparison (9). |
| [Finding](#finding) | [Source estimates](../../claims/Yin_C_F0589_v1.md#source) | Volume bounds, truncation and rank restoration in (10)–(13). |
| [Finding](#finding) | [Functional inequality](../../claims/Yin_C_F0589_v1.md#distance) | Common source kernel, observed derivative and (14)–(18). |
| [Finding](#finding) | [Marked test](../../claims/Yin_C_F0589_v1.md#marked) | Functional normalization, sampling and fixed bases. |
| [Finding](#finding) | [Analytic directions](../../claims/Yin_C_F0589_v1.md#analytic) | Oscillation, transfer and separate pool entries. |
| [Finding](#finding) | [Column recovery](../../claims/Yin_C_F0589_v1.md#recovery) | Contraction and the full residual before projection. |
| [Finding](#finding) | [Widths](../../claims/Yin_C_F0589_v1.md#choices) | Test counts, deletions and uniformity of losses. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0589_v1.md#selection) | Conditioning, event costs and the area and dimension bounds. |
| [Finding](#finding) | [Area limit](../../claims/Yin_C_F0589_v1.md#area) | Summation, exhaustion and the two principal approximation errors. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_F0589_v1.md#comparison) | Numerical comparison and common scalar in all local norms. |
| [Finding](#finding) | [F0012 v4 Axis A](../../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Contract scope and coupling quantifier only. |
| [Finding](#finding) | [Array definitions](../../tasks/Yin_T_F0013_v2.md#input-model) | Within-size independence, normalization, Lindeberg condition and truncated diagonals. |
| [Finding](#finding) | [Strict expansion](../../claims/Yin_C_F0424_v1.md#statement) | Numerical hypotheses on the tuple and its transpose. |
| [Finding](#finding) | [Field convention](../../claims/Yin_C_F0493_v1.md#statement) | Expansion on the regular sheets outside finite exclusions. |
| [Finding](#finding) | [Many columns](../../claims/Yin_C_F0583_v1.md#statement) | Pointwise input of the signed preparation for one and \(r\) copies. |
| [Finding](#finding) | [Channel comparison](../../claims/Yin_C_F0584_v1.md#statement) | Pointwise conclusion used in the signed preparation. |
| [Finding](#finding) | [Site gauge](../../claims/Yin_C_F0584_v1.md#phase) | Deterministic choice and preservation of mean signed proximity. |
| [Finding](#finding) | [Signed preparation](../../claims/Yin_C_F0586_v1.md#statement) | Ranges, level-independent error, retained increments and enlarged tests. |
| [Finding](#finding) | [Channel fit](../../claims/Yin_C_F0586_v1.md#field) | Active space, transpose sign and bounded denominator formulas. |
| [Finding](#finding) | [Prescriptions](../../claims/Yin_C_F0586_v1.md#test) | One-column independent values and common or weighted paired values. |
| [Finding](#finding) | [Stage order](../../claims/Yin_C_F0586_v1.md#schedule) | Subsequent original counts and deterministic prescription losses. |
| [Finding](#finding) | [Source selection](../../claims/Yin_C_F0586_v1.md#sites) | Joint projection, exposure, common cube probability and disjoint groups. |
| [Finding](#finding) | [First projections](../../claims/Yin_C_F0587_v1.md#statement) | Equations (1) and (4) in the negative-sign setting. |
| [Finding](#finding) | [Higher indices](../../claims/Yin_C_F0587_v1.md#argument) | Projection and tail inputs above the least rank. |
| [Finding](#finding) | [Compatible choices](../../claims/Yin_C_F0587_v1.md#choices) | Stage order and bounded uses of subsequent tests. |
| [Finding](#finding) | [Three sites](../../claims/Yin_C_F0587_v1.md#trial) | Member designations and the product off the fixed stars. |
| [Finding](#finding) | [Changed heights](../../claims/Yin_C_F0587_v1.md#heights) | Channel multipliers and complementary minors in the two orders. |
| [Finding](#finding) | [Positive lifts](../../claims/Yin_C_F0587_v1.md#derivative) | Stretches, ranges and common source discrepancy. |
| [Finding](#finding) | [Cutoff one](../../claims/Yin_C_F0587_v1.md#comparison) | Contribution of the terms from the second index onward. |
| [Finding](#finding) | [Original sets](../../claims/Yin_C_F0502_v1.md#ordinary) | Initial exposure and ordinary erasure. |
| [Finding](#finding) | [Tail](../../claims/Yin_C_F0502_v1.md#statement) | Range and measurability assumptions and logarithmic cutoff. |
| [Finding](#finding) | [Principal change](../../claims/Yin_C_F0509_v1.md#ordinary) | Field invertibility and approximation at each size. |
| [Finding](#finding) | [Original projections](../../claims/Yin_C_F0540_v1.md#ordinary) | Higher-index estimate with the active-block calculation. |
| [Finding](#finding) | [Active block](../../claims/Yin_C_F0571_v1.md#argument) | Bounded invertible block in place of the identity in the higher-index calculation. |
| [Finding](#finding) | [Cutoff comparison](../../claims/Yin_C_F0540_v1.md#statement) | Ordinary inclusions, normalized trace and common scalar. |
| [Finding](#finding) | [Enlarged visibility](../../claims/Yin_C_F0545_v1.md#visibility) | Isometries modulo the enlarged space at the fixed degrees. |
| [Finding](#finding) | [Ordinary visibility](../../claims/Yin_C_F0539_v1.md#statement) | Homogeneous polynomials in the two separate orientations. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_F0524_v1.md#heights) | Area rate and approximation of log singular values. |
| [Finding](#finding) | [Borel selection](../../claims/Yin_C_F0546_v1.md#argument) | Rational spans and relaxed tolerances. |
| [Finding](#finding) | [Cofactor estimates](../../claims/Yin_C_F0546_v1.md#pivots) | Leading-row reduction and rank-two expansion. |
| [Finding](#finding) | [Transport](../../claims/Yin_C_F0546_v1.md#second) | Two-sided pivot identity and source adjustment. |
| [Finding](#finding) | [Principal approximation](../../claims/Yin_C_F0546_v1.md#finish) | First two exterior powers and summation over disks. |
| [Finding](#finding) | [Inverse powers](../../claims/Yin_C_F0506_v1.md#inverse) | Jacobi's identity, including complementary row and column order. |
| [Finding](#finding) | [Bordered minors](../../claims/Yin_C_F0504_v1.md#heights) | Polynomial realization at unequal index sets. |
| [Finding](#finding) | [Log oscillation](../../claims/Yin_C_F0500_v1.md#oscillation) | Normed functions on the grids and comparison of basis functions. |
| [Finding](#finding) | [Nonprincipal deletion](../../claims/Yin_C_F0579_v1.md#different) | Full height at ordered distinct triples without equality of the orientations. |
| [Finding](#finding) | [Subsequent cube](../../claims/Yin_C_F0579_v1.md#trial) | Fixed auxiliary stars and the remaining product. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_F0572_v1.md#heights) | All intermediate minor orders and disjoint changes. |
| [Finding](#finding) | [Increments](../../claims/Yin_C_F0441_v1.md#statement) | Mark law, cut properties, conjugacy and sizes. |
| [Finding](#finding) | [Force and recovery](../../claims/Yin_C_F0523_v1.md#statement) | Original source stretch, common axes and inequality (2). |
| [Finding](#finding) | [Ordered marks](../../claims/Yin_C_F0523_v1.md#selection) | Two alternatives at an equal label and common leaf pool. |
| [Finding](#finding) | [Schur differential](../../claims/Yin_C_F0576_v1.md#columns) | Remaining lifts and polynomial extension of the weighted differential. |
| [Finding](#finding) | [Volume derivative](../../claims/Yin_C_F0576_v1.md#volume) | Exterior distance and degree-controlled derivative estimate. |
| [Finding](#finding) | [Boolean derivative](../../claims/Yin_C_F0570_v1.md#statement) | Common exclusions, subsequent deletions and both degree counts. |
| [Finding](#finding) | [Resolvent orders](../../claims/Yin_C_F0570_v1.md#response) | Unreduced quadratic difference with different row and column arguments. |
| [Finding](#finding) | [Reference site](../../claims/Yin_C_F0585_v1.md#argument) | Subtraction at the minimizing site before prescribing a second observation. |
| [Finding](#finding) | [Fractions](../../claims/Yin_C_F0585_v1.md#fractions) | Mark and failure fractions chosen before the widths. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0585_v1.md#analytic) | Per-site volume on the larger fine disks. |
| [Finding](#finding) | [Marked observations](../../claims/Yin_C_F0522_v1.md#statement) | Graph, menu and polynomial requirements in the variant. |
| [Finding](#finding) | [Failure count](../../claims/Yin_C_F0522_v1.md#count) | Strong and weak tests and the incidence bound. |
| [Finding](#finding) | [Word estimate](../../claims/Yin_C_F0498_v1.md#words) | Arbitrary real variables and width-independent weak fraction. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_F0499_v1.md#statement) | Several directions per center with a common admissible vector. |
| [Finding](#finding) | [Bases](../../claims/Yin_C_F0522_v1.md#bases) | Control of the inverse on the specified functional. |
| [Finding](#finding) | [Fixed leaves](../../claims/Yin_C_F0522_v1.md#fixed) | Choice of basis tuples, dimensions and errors. |
| [Finding](#finding) | [Annuli](../../claims/Yin_C_F0492_v1.md#statement) | Transfer of polynomial inequalities on separate positive-mass sets. |
| [Finding](#finding) | [Disk tests](../../claims/Yin_C_F0571_v1.md#disk) | Measurable failure with exponent and area slack. |
| [Finding](#finding) | [Fine grid](../../claims/Yin_C_F0582_v1.md#fine) | Annulus overlap and simultaneous regular labels. |
| [Finding](#finding) | [Signed comparison](../../claims/Yin_C_F0544_v1.md#statement) | Rank-two tests, numerical comparison at cutoff one and nonzero minor families. |
| [Finding](#finding) | [Minor degrees](../../claims/Yin_C_F0560_v1.md#minors) | Variable channel denominator and scalar centering sign. |
| [Finding](#finding) | [Norm estimates](../../claims/Yin_C_F0506_v1.md#statement) | Uniform centering on all sheets for the two low-degree families. |
| [Finding](#finding) | [Local norms](../../claims/Yin_C_F0506_v1.md#limit) | Fixed exponent criterion for the centered determinant. |
