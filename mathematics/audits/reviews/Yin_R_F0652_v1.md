---
author: Yin
---

# Relative derivatives for repeated types in the Moore–Penrose comparison

<a id="finding"></a>
## Finding on the full argument of Yin_C_F0648_v1

**Verdict.** I found no mathematical gap in (23)–(36), including the example and the stated extensions.
The estimates apply at the initial projected inverse with its own normalization.
Weak Brown convergence follows under the stated choice of tests for each type.
This leaves open the case of arbitrary repetitions without either test and gives no estimate along a finite deformation.

I performed this initial independent review for Yin as a separate agent outside proof development at 2026-12-26T18:57 UTC.
I read the fixed candidate dated 2026-12-26T18:51, the specified Task scope, the cited mathematical inputs and the definitions and estimates needed to check their use.
I received no proof-development discussion, defense or earlier review of this candidate.
I checked the entire candidate argument, including the deduction preceding its argument anchor.
I used the prior mathematical results at their indicated scopes, without a new audit of their full proofs or source chains.
This finding concerns the Claim alone and makes no Task completion decision.

### Matching equations and relative bounds

I used the prescribed lists in the sense of (4), with the coefficients fixed across both cuts and the conditional product law of the unexposed marks intact.
For a restricted list the injectivity from (3) survives composition with the specified isometry.
The exterior order, the Gram matrix and its determinant must all refer to that same list.

Write \(r=s_c\) in (26), or \(r=d_2\) after polarization, and let \(q\) denote the determinant or the homogeneous polynomial of the evaluations.
The two Boolean functions are \(F^r\) and \(F^r q(N)\).
The latter is polynomial in normalized cofactor entries even at singular corners.
Concatenating the small matrices for all pairs changes the fixed number of quadratics and the degree bound.
In the first Boolean estimate the linear terms in the second variables are affine in the first variables, apart from the bounded list of forms supplied by the two factors of the inverse difference.
In the next estimate the differentiated matrices are affine in the first variables and the square-free quadratics of the undifferentiated matrices are independent of the second direction.
Thus the common first codimension is bounded before choosing the first group size.
The second conditions and deletions can then be covered by the second group size.
The column replacement uses only the base data and the two bounds constant on the disk, so clearing denominators still gives finitely many choices of degree \(O(n)\).

All first variations \(\partial_X N_{l\gamma}\) vanish at zero, as does \(\partial_X F\).
Consequently the mixed product rule gives \(\partial_X\partial_Y q(N)\) as the sum of mixed entry derivatives with the first partials of \(q\) evaluated at the base.
The same partials occur in \(\partial_Y q(N)\), even at a rank drop.
Subtracting the mixed derivative from \(-\xi_0\partial_Y q(N)\) therefore cancels the two unspecified responses by (13) entry by entry.
The prescribed zero response removes the reflected term.
Taking the modulus after summation gives (27) with \(M_1+|q(N)|M_0\).
This step requires neither an inverse of \(N\) nor separate bounds on the partial derivatives of \(q\).

The trace observation in (10) allows arbitrary coefficients on the finite list of solutions.
Reusing a probe in different copies, or supporting it on specified channels, only changes the combinations of the masked Gaussian columns.
On the right the width is at most \(s_c^2\max_b m_b\) in the determinant case.
On the left (28) is covered by the last functional in (10) with the same coefficients across all probes.
The selected rows thus give the two simultaneous representations required in (13) and the additional row test (14).
This use of augmented minors does not require the separate full-column comparison (11).

The primary changes have rank at most \(2dH_*\).
A full minor of \(\Delta T_c\), or a polarized coefficient multiplied by \(\Delta^r\), has primary degree at most \(2dH_*r\).
The grouping argument uses just the degree of one entry attaining the maximum over the entire fixed list.
The two height deficits and the determinant maximum at the base consequently give (17) after division by \(|\Delta_s|^r\).
Cauchy–Binet gives \(e^t\le e^{2g}\mathfrak d_c\) at retained points.
For the polynomial list the extra entry \(\tau_n\Delta^r\) gives the same comparison with \(\sigma_p\).
These estimates allow either sign of \(t\).

The partials contribute at most \(r-1\) powers of the determinant in the denominator of the leaf functional.
The two solution factors and the matching column contribute at most three more.
A common denominator \(\Delta^{r+2}\) thus has the required degree.
The primary sites are fixed before the secondary comparison.
Each alternative uses its own second conditions, while the base kernel is common to every changed edge at that center.
The two bounds \(e^{t+7g}\) give \(e^{t+9g}\) after subtraction and division by an edge weight of modulus at least \(1/(3n)\).
The prescribed-coordinate test then costs another \(10g\) in the logarithm.
This fits (16) and gives the tested threshold \(e^{22g}\) after normalization.

### Weights, recovery and adaptive choices

At a fixed level and for a fixed discrete pair the map from the stacked right column to the restricted observation is linear with coefficients linear in \(\Theta\).
The rational filter applies with \(2t_0\) real parameters even when the eventual choice depends on both probe lists.
The tested threshold is below \(e^{40g}e^{-2g}\).
Since \(h_ng\ge n(\log n)^3\), the bound \(\exp((8t_0-h_n/2)g)\) absorbs all individual pairs and tests.

The observation row on \(m_a\) copies stays fixed.
Only the forcing map changes when the solutions in copy \(\delta\) are combined with the coefficients \(\Theta_{l\gamma\delta}\).
The oblique source correction lies in the same omitted Gaussian range.
The quotient recovers both the observation and the output coordinates by the multipliers fixing \(D_a A\) and recovering \(C_{a,k}^{\mathsf T}\).
For each input channel the \(H_n+1\) selected site coordinates meet the subspace of codimension at most \(H_n=h_n+\dim V'\) in a nonzero vector.
The sparse bound \(e^{41g}\) and the projection stretch \(e^{-o(g)}\) therefore bound each forcing column by \(e^{42g}\).
This gives (19) with the same recovery spaces for all weights and without any fresh probe as an omitted column.
Combining the \(H_*\) estimates using (28) costs at most \(e^{g/100}\) in the coefficients and \(H_*h_n\) in codimension, giving both inequalities in (31).

For a nonzero polynomial in the interpolation test let \(r_0\) be the dimension of its coefficient span.
In a maximum-volume basis the coefficient vectors have coordinates bounded by one and include the coordinate vectors.
Every unit row therefore gives a scalar polynomial with some coefficient of modulus at least \(1/\sqrt{r_0}\).
Normalize that coefficient to one and use threshold \(t'\).
Conditioning on all but one variable in the chosen monomial costs at most \(n(t')^{2/d_1}\) when the linear coefficient of that variable has modulus at least \((t')^{(d_1-1)/d_1}\).
Induction on that coefficient supplies the other \((d_1-1)n(t')^{2/d_1}\).
The conjugated left variables are independent circular Gaussians.
At \(t'\le 2\sqrt{r_0} e^{-g}\) the resulting one-test bound is at most \(e^{-g/d_1}\) eventually.
The loss in the union bound is \(\exp(O(n\log n+h_ng+k_n))\), absorbed by the failure bound \(e^{-k_ng/(2d_1)}\).
The mesh error is polynomial in \(n\) times \(e^{-2g}\), leaving least row stretch \(e^{-g}\) and representation cost at most \(\sqrt{k_n r_0}e^g\).

The first interpolation is on (30), before multiplication by the right column.
A maximum-volume basis of the successful values uses at most \(t_0\) individual spaces, giving (32) by adding the rank bounds.
For each possible sum \(E_\circ\) one can fix the singular spaces for a basis of the original coefficient vectors before the probes.
The resulting \(L'\) has dimension at most \(t_0^2H_*h_n\), and the list of such choices still has size \(\exp(O(n\log n))\).
The complement of \(L'\) has a uniform operator bound for every coefficient by basis replacement.

In the second interpolation the missing right group is exactly the group multiplied back into the corresponding summand.
The resulting polynomial has coefficient span in \(L'\) after projection there.
Write \(\Psi\) for the complementary polynomial, so
\[
 P_{E_*}^{\perp}\Phi
 =P_{E_*}^{\perp}Y_{\Theta^\mu(\omega)}F_\omega-P_{E_*}^{\perp}\Psi
\]
because \(E_\circ\subseteq E_*\).
The bounded coefficients of \(\Psi\) control its values on the norm event.
Each successful probe has its own space inside \(E_*\), so (31) bounds the first term at that probe.
The coefficient representations hold for every successful subset of the required size and remain identities after the final projection.
This proves (33) without taking a union bound over the final sums or assuming their independence.

For a fixed area allowance the integrated disk failure bound \(n^{-6}\) survives the polylogarithmic number of tuples.
Integrating their failure counts on each remaining disk leaves at least half successful outside twice the allowance.
The pointwise filter and interpolation exceptions are summable after the area estimate.
The only extra dimensions beyond the common recovery spaces are \(O(k_n n^{16/100})\) up to fixed factors.
This allows the same countable exhaustion over disks and sheets, with a level-independent enlargement of dimension \(o(n)\) and no independence assumption across sizes.

### Consequences and limits

Pairing (33) against the remaining \(w'\) gives the derivative of each row minor divided by \(\mathfrak d_c\).
Right multiplication by the fixed initial \(P_c^{-1}\) gives precisely this factor.
At the isometry the component along the original exterior vector is the ordinary trace in (24).
The different single-column replacements by vectors orthogonal to the column space are mutually orthogonal and orthogonal to the original exterior vector.
Their squared norms sum to the squared Hilbert–Schmidt norm of the transverse component.
The polynomial count of row minors and the fixed number of sublists fit the stated exponents.

For (25) the matrix \(\mathcal S(P_c^{-1}v)\) has rank at most \(m_a\).
Its distance bound in (24) forces \(s_{m_a+1}^\downarrow(\mathcal T_c(u'))\le e^{200g}\).
When \(u'\ne0\), (23) then bounds \(\|\mathcal T_c(u')\|_{\rm HS}\) by \(e^{200g}/\delta_{ac}\), and the zero case is immediate.
Summing in \(\mu\) recovers \(\|P_a b\|^2\) by (3).
Together with (4) on the columns satisfying (5), this gives \(\log^+\|P Z P^{-1}\|=o(n)\) for one block diagonal \(P\) at each retained point.
This \(P\) commutes with the common perturbations, whose total rank is bounded in the fixed comparison.
The normalized log maximum thus tends to zero in area.
The centered local bounds in the prescribed-column argument give the required local \(L^1\) conclusion.
Removing auxiliary randomness preserves the original weak convergence event with eigenvalue weights \(1/(mn)\) and normalized free channel trace.

In (34) the exceptional strict uppers have variance \(1/n\), total Lindeberg contribution \(O(k/n)\) and summable probability of any nonzero value there.
On \(S_0\) the sole nonzero block of the denominator is the upper right \(I/D_n'\), so its inverse in the Moore–Penrose sense has lower left \(D_n'I\).
The marked coefficient has rank two and its product on both sides of the inverse substitution is \(-1/z\) times itself.
The principal blocks of the resulting selectors on the two active copies are the identity.
The extra first denominator source is killed by \(\pi_{S_0}\), and the second denominator solution vanishes on \(O_1\).
The identity \(A_0'H=I+zH\) then yields (34).

The rectangular Gaussian lower bound costs \(e^{n/4}2^{-3n/4}\) per net point, which absorbs the nets and omitted sets for small fixed omitted fraction.
The resolvent equations at \(z,\bar z\) give the two lower stretches and hence the lower bound on the \(k\)-th singular value of \(H_2\).
For bounded \(b\) a rank \(k\) subtraction leaves the third singular value bounded below by the \((k+3)\)-rd of \(H_1\).
For large \(b\) the \(H_2\) term dominates with a lower bound proportional to \(b\).
This gives (23) on compact sets off the real axis, which exhaust up to vanishing area.
For each fixed list the disks removed by \(|v_1-zv_2|<e^{-n}\) have total area \(O(e^{-2n})\) on such a compact set.
Elsewhere the normalized columns are exponentially close to one line, and equality of Gramians transfers the failure to (5).

For (35) the independent phase extractions bound the separate homogeneous parts, and the polarization factor \(r^r/r!\) per group is fixed.
Every nonconstant polarized monomial uses each new group once.
The derivative partial loses its left and right groups, and the two multiplications in the recovery restore them in order.
The coefficient maximum is bounded by the polarized norm by evaluation on coordinate vectors.
For fixed allowances the finite family of possible output exclusions can be chosen independently of the threshold.
The intermediate singular spaces never enter this family.
Continuity of area from above and bounded convergence allow one deterministic threshold per size with expected exceptional area at most \(n^{-4}\).
When the original norm vanishes, the positive-threshold bound forces the derivative supremum to vanish outside that exception, including when the evaluated polynomial is identically zero.

Using disjoint probe groups in the determinant of several polynomials gives exactly the minors of the coefficient matrix.
Cauchy extraction on scalar disks of radius \(1/\sqrt{Cn}\) costs a polynomial factor, so zero exterior products also have zero first variation on the retained points.
The level-dependent column test uses a bounded number of copy evaluations, with all physical coordinates covered by the supremum.
For the other channel maps the prescription gives \(A C_a M' D_b A\), hence the left combination uses type \(a\) and the recovered observation uses type \(b\).
The field basis is uniformly conditioned away from the finite exclusions on each regular compact set.

Finally transposition conjugates the site phases, exchanges the two action identities and preserves an invertible substitution by transposing the auxiliary matrices too.
Such a substitution excludes a shrunk subspace, giving free injectivity by the stated pencil criterion.
Reversing the groups exchanges the border columns with conjugation and swaps the oblique maps with conjugation, giving \(\mathcal B^{\mathsf T}\) after permutation.
The probe norm is preserved.
The transposed insertion has endpoints \(\bar w',\bar u'\), so the conjugate of the new exceptional space supplies the reversed estimate.
The two terms \((I-\Pi_a)F_a\) and \(\Pi_a F_a(I-\Pi_a)\) sum to \(F_a\) when \(\Pi_a F_a\Pi_a=0\).
Their singular expansions use \(O(n)\) terms with one restricted endpoint, giving (36) and the quoted exterior bound by linearity.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0648_v1.md#statement) | All hypotheses and conclusions (23)–(36), with the original level, probability and list conventions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0648_v1.md#argument) | Whole proof, including the argument for (25) before this anchor and all subsequent extensions. |
| [Finding](#finding) | [Exterior test](../../claims/Yin_C_F0648_v1.md#exterior) | Restricted columns, (23)–(25) and the weak convergence criterion. |
| [Finding](#finding) | [Shared variation](../../claims/Yin_C_F0648_v1.md#determinant) | Powers of the base determinant, common equations and ordered cancellation. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_F0648_v1.md#volume) | Full minors, primary sites, simultaneous row spans and the secondary test. |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_F0648_v1.md#weights) | Uniform observation, forcing and both assertions in (31). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0648_v1.md#interpolation) | Small-ball estimate, both representations and the projection selected after testing. |
| [Finding](#finding) | [Exterior derivative](../../claims/Yin_C_F0648_v1.md#extraction) | Identification of the coefficients and orthogonal decomposition. |
| [Finding](#finding) | [Moving line](../../claims/Yin_C_F0648_v1.md#moving) | Realization, active compression and separation of the two conditions. |
| [Finding](#finding) | [Polynomial test](../../claims/Yin_C_F0648_v1.md#polynomials) | Bounded lists and degrees, coefficient dependence and the norm at the original inverse. |
| [Finding](#finding) | [Polarization](../../claims/Yin_C_F0648_v1.md#polarization) | Multilinear recovery and removal of the positive threshold. |
| [Finding](#finding) | [Coefficient minors](../../claims/Yin_C_F0648_v1.md#wordminors) | Sublists, rank losses, mixed lengths and level-dependent columns. |
| [Finding](#finding) | [Channel insertions](../../claims/Yin_C_F0648_v1.md#offdiagonal) | Available field maps, physical endpoints and uniformity on regular compact sets. |
| [Finding](#finding) | [Transpose](../../claims/Yin_C_F0648_v1.md#dual) | Reversed endpoint, the common contractions allowed in (36) and their exterior estimates. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Moore–Penrose specialization, normalized traces and arbitrary coupling under the indicated array assumptions. |
| [Finding](#finding) | [Input assumptions](../../claims/Yin_C_F0647_v1.md#statement) | Separation, marked letters, allowed repetitions and the meaning of (2). |
| [Finding](#finding) | [Action identities](../../claims/Yin_C_F0647_v1.md#support) | Substitution of (6) for the rank condition and the common units. |
| [Finding](#finding) | [Prescriptions](../../claims/Yin_C_F0647_v1.md#prescription) | Target spaces and counts for the two orientations in (8). |
| [Finding](#finding) | [Projected inverse](../../claims/Yin_C_F0647_v1.md#probes) | Oblique maps, initial metric, injectivity and final orthogonal compression. |
| [Finding](#finding) | [Prescribed lists](../../claims/Yin_C_F0647_v1.md#frames) | Dependence permitted in (4), selection in (5) and the centered convergence argument. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0647_v1.md#mixed) | Joint first equations, prescribed second responses and the extra row test. |
| [Finding](#finding) | [Observation rows](../../claims/Yin_C_F0647_v1.md#pivots) | Simultaneous trace recovery and the extra left functional in (10). |
| [Finding](#finding) | [Primary sites](../../claims/Yin_C_F0647_v1.md#sampling) | Augmented row ranks, choice of sites and submean estimate. |
| [Finding](#finding) | [Disk tests](../../claims/Yin_C_F0647_v1.md#disk) | Heights, discrete pairs and exceptional area in (16). |
| [Finding](#finding) | [Primary cubes](../../claims/Yin_C_F0647_v1.md#cubes) | Actual configurations, fixed degree and comparison of the two heights. |
| [Finding](#finding) | [Secondary comparison](../../claims/Yin_C_F0647_v1.md#secondary) | Two alternatives, common kernels, leaf observation and exceptional area. |
| [Finding](#finding) | [Probe tests](../../claims/Yin_C_F0647_v1.md#transfer) | Disk integration, menu counts and the threshold in (18). |
| [Finding](#finding) | [Sparse forcing](../../claims/Yin_C_F0647_v1.md#forcing) | Last quotient, channel bounds and recovery in (19) for the expanded input. |
| [Finding](#finding) | [Common enlargement](../../claims/Yin_C_F0647_v1.md#assembly) | Individual spaces, dimension bound, measurability and exhaustion. |
| [Finding](#finding) | [Active selectors](../../claims/Yin_C_F0647_v1.md#spike) | Input and output selector construction used for (34). |
| [Finding](#finding) | [Fixed cutoff](../../claims/Yin_C_F0639_v1.md#statement) | Common compressions and fixed-rank determinant comparison. |
| [Finding](#finding) | [Gaussian maps](../../claims/Yin_C_F0639_v1.md#probes) | Initial oblique projections and independent column conventions. |
| [Finding](#finding) | [Rational filters](../../claims/Yin_C_F0639_v1.md#transfer) | Uniformity over unbounded coefficients in a fixed number of real parameters. |
| [Finding](#finding) | [Sparse inputs](../../claims/Yin_C_F0639_v1.md#forcing) | Coordinate selection, forcing columns and independence of the recovered spaces. |
| [Finding](#finding) | [Choice of spaces](../../claims/Yin_C_F0639_v1.md#return) | Measurable recovery before testing and common compression. |
| [Finding](#finding) | [Ordered comparison](../../claims/Yin_C_F0636_v1.md#statement) | Joint kernel and membership conditions for the two members. |
| [Finding](#finding) | [First Boolean estimate](../../claims/Yin_C_F0636_v1.md#argument) | Square-free expansion and dependence of the second conditions. |
| [Finding](#finding) | [Mixed estimate](../../claims/Yin_C_F0636_v1.md#weights) | Weighted map, common first codimension and selection over second directions. |
| [Finding](#finding) | [Polynomial equations](../../claims/Yin_C_F0636_v1.md#choices) | Choice of actual columns and denominators in the common equations. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_F0636_v1.md#cancellation) | Matrix order and signs in the inverse differences. |
| [Finding](#finding) | [Exceptional entries](../../claims/Yin_C_F0627_v1.md#repetition) | Array scaling and summable failures on the exceptional positions. |
| [Finding](#finding) | [Ordinary sites](../../claims/Yin_C_F0502_v1.md#ordinary) | Shared omitted sets and transfer under conjugation. |
| [Finding](#finding) | [Free injectivity](../../claims/Yin_C_F0385_v15.md#statement) | Finite substitution excludes a shrunk subspace for the transposed denominator. |
| [Finding](#finding) | [Three groups](../../claims/Yin_C_F0628_v1.md#actions) | Order of the three blocks and the two normalized channel algebras. |
| [Finding](#finding) | [Common units](../../claims/Yin_C_F0628_v1.md#units) | Coordinates on the copies and the selector convention. |
| [Finding](#finding) | [Middle solution](../../claims/Yin_C_F0628_v1.md#middle) | Kernel filling and the restriction used in the example. |
| [Finding](#finding) | [Joint comparison](../../claims/Yin_C_F0628_v1.md#statement) | Definition of the compressed matrix, common perturbation and normalized criterion. |
| [Finding](#finding) | [Border convention](../../claims/Yin_C_F0621_v1.md#border) | Kernel orientation, Gaussian border and middle inverse. |
| [Finding](#finding) | [Ordinary masks](../../claims/Yin_C_F0632_v1.md#sources) | Reserved interval, initial omissions and nullity schedule. |
| [Finding](#finding) | [Boolean directions](../../claims/Yin_C_F0570_v1.md#statement) | Order of choices and uniformity in polynomial coefficients. |
| [Finding](#finding) | [Grouping](../../claims/Yin_C_F0624_v1.md#selection) | Fixed-degree maximum argument on grouped cubes. |
| [Finding](#finding) | [Local deficit](../../claims/Yin_C_F0500_v1.md#oscillation) | Norm and dimension uniformity in the local submean bound. |
| [Finding](#finding) | [Prescribed coordinate](../../claims/Yin_C_F0635_v1.md#statement) | Common denominator, ordered tests and the area and dimension exponents. |
