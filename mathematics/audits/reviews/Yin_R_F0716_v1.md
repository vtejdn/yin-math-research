---
author: Yin
---

# Independent review of oblique changes across site classes

## Finding

At 2026-12-27T07:33 UTC I independently reviewed the full [statement](../../claims/Yin_C_F0712_v1.md#statement) and [argument](../../claims/Yin_C_F0712_v1.md#argument) of the [candidate dated 2026-12-27T07:29](../../claims/Yin_C_F0712_v1.md#decision-cross-classes-candidate), including the separation example.
I was the reviewing agent in a separate context and took no part in development.
The initial inputs were the fixed candidate, its specified dependencies, the indicated Task scope and the applicable rules.
I followed the necessary definitions and formulas in those inputs without consulting proposer discussions, defenses or prior review findings.

**Mathematical verdict.** The proof establishes the claim at the stated scope.
I found no outstanding mathematical gap or repair condition.
This includes weak convergence in probability under arbitrary coupling, weak convergence of the means and all stated finite moments of the local centered errors for the fixed realization with the Moore–Penrose convention.
It gives no almost sure conclusion for arbitrary coupling and does not settle the full Task.

**Source coverage.** The cited fixed project arguments supply the inputs used below at the indicated interfaces.
I found no missing substantive source for the extension.
I checked those interfaces and the new deductions, taking the underlying observation, interpolation, volume and rank estimates as established at their stated scope.
I did not re-audit the entire earlier chain or its external literature.

### The two cuts

Conditioning on the diagonal data leaves the upper vectors unchanged in law.
The finite partition and shifts use only those data, and the large coefficient defining each reference sign exists independently of the mark hypothesis.
The covariance test is still needed on the entire alphabet outside the stated exceptional pairs.
Multiplication of the real vector by the diagonal phases preserves its covariance lower bound in the complex channels, and conjugation when reordering sites preserves the same bound.
The actual letters have variance \(1/n\) by perpendicularity of the two scalar components, with the marginal tail bounds passing to the sums.

The deterministic cutoff and exceptional sites cost \(o(n^2)\) positions.
Pigeonholing the remaining ordered class pairs costs only a fixed factor.
The four-role assignment has expected edge count at least \(\delta'n^2/16\) in each cut and only \(O(n^3)\) intersecting pairs of edges can contribute to its variance.
This works also when \(s=t\).
The choice precedes the candidate records and preserves the original upper orientation in both cuts.
On the prescribed graph the conditional two-candidate construction is local to each edge and gives the same eligibility lower bound and \(|d|\ge c/(3n)\).
Independence gives a positive density of eligible edges before the subsequent loss of \(o(n)\) sites.
The omissions and projection tests use the permitted exposure before leaving the surviving marks independent.
If fewer than \(bn/2\) centers had at least \(bn/2\) neighbors, the total would be below \(bn^2\).
On the resulting centers the probability of missing the degree window is \(O(1/b_n)\) per row by the conditional variance bound.
Thus each graph supplies the two fixed positive fractions needed in the section argument, with no density test on a further cut.

### Correcting variables in \(s\) with the sources in \(t\)

For observation in \(s\), the listed products in (2) lie in \(\mathscr F_t\) of the positive observation estimate since \(\mathscr R_s\subseteq\mathbb C I+\mathscr B_s\).
For the identity columns the force part of its error vanishes modulo the sparse support and translations, including the bare inverse blocks at the observed sites.
Its estimate (4) then controls the force on **all** of \(O_t\) modulo the restricted translations alone.
For a supported vector \(w\) the bound \(\|\pi_{\mathcal E|_{O_t}}w\|\le\|w\|/2\) gives distance at least \(\sqrt3\|w\|/2\).
This applies before dropping the sparse exceptions, since they are included in the projection test.
On the remaining support the drive columns are disjoint and each has norm at least \(c/(3n)\).
Consequently the fixed-row estimate recovers every target coefficient from any prescribed positive fraction of \(s\), absorbing the polynomial loss in \(e^{C(\log n)^2}\).

For \(N_{s0}K\), expanding the first selector of \(e_s^2\) leaves a positive local factor before the retained selector.
The amplified inverse identity at \(s\) removes that first noise, with commutator terms already beginning in a noise.
Every term retains its terminal \(F_t\) and has a bounded expansion in noise images of the same list.
Hence the directional count controls the drift acting on each corrected variable, including when a listed matrix is small or the list loses rank.
No drift on a different class acts on such a variable.

The cross columns can be chosen in the secondary center pool itself, since it has positive proportion in \(s\) and the fixed-row estimate works on every positive fraction there.
Take the observation fraction smaller than this pool and choose the corrected fraction small enough to leave the directional counts after deletions.
This keeps the primary records and the specified secondary exchanges off the fresh rectangle even for coincident classes.
For fixed sets the fresh rows retain independent whole vectors, with no conditioning on success, degree or set selection.
All the other classes remain in the complementary equations, so the full nullity bound still gives the rank used in (6) of the old-parameter count.
The finitely many drift and terminal matrices cost only a fixed number of common parameters.
The additional leaves are uncorrected and the saving per corrected site is still at least one.
The interpolation comparison therefore retains its arbitrary fixed exponential rate and the bounded-product cost \(e^{129(\log n)^3}\).
The reverse average uses distinct old edges for the required present marks.
Per selected row the sum costs at most \(n^2[C/(nb_n)](b_n/n)=C\), absorbed before the set counts.
This is the whole-vector argument for the prescribed rows, including the area estimate, without assuming independent components on an edge.

### Active maps and the two orders

The nonzero noise indices survive invertible input and output changes and signed transpose.
One marked letter therefore works throughout each combined class of copies, even if different combined classes use disjoint graphs.
The coefficient \(P_j\) has bounded expansion by \(|\zeta_j|\ge c\), and each occurrence maps input \(s\) to output \(t\).
In (3) the intervening product takes output \(t\) back to input \(s\).
At zero shifts all four inserted maps are \(P\) next to supported multipliers.
The plus part is unchanged and the minus part on the combined class acquires the common factor \((\rho_j^{-1}/\tau_j)^2\) of modulus one for reference sign \(\tau_j\).
Thus invertibility is uniform in the phases on regular compacts and persists under the vanishing shifts.
The corner inverse of the product with the lifted reverse has bounded characteristic-polynomial coefficients and nonvanishing denominator there.

Transporting the sum times \(R_\nu\) from class 1 gives exactly (4).
The output-to-input path \(K_{st}\) ends on the right in \(F_t\) after drift reduction and satisfies \(e_s K_{st}=K_{st}\), placing it in (2).
The right multiplier has left selector \(e_s\), while flipping the left multiplier gives left selector \(e_t\).
For either designated class the original reference direction and reverse give (7) of the class factorization on every terminal class, including the observed bare blocks.
These are algebraic force identities.
They require no marks supporting the reference signs.
The full input list and bounded reverse expand the flip of the whole direction even if \(\Phi(P_j)\) is not proportional to \(P_j\).

Writing \(A=A_j,\ \rho=\rho_j,\ K=K_{st}\), the two inverse columns with drives \(\bar d_l\) start on the same primary leaves and are evaluated at the same secondary center.
Transposing the second response in the primary row introduces \(d_l/\bar d_l=\rho^{-1}\), while the reversed secondary weight gives \(\rho\).
The scalar identity per occurrence is
\[
 \rho^{-1}y_h^{\mathsf T}A(K^-)^{\mathsf T}A x_l
 +\rho\,y_l^{\mathsf T}A K^+ A x_h
 =\rho\,z_l^{\mathsf T}\mathcal J P_j K P_j z_h .
\]
In particular there is no prescription with exchanged source and center for the minus block.
The two zero conditions use the same additional leaves and equal border widths keep the physical inverse slots fixed.

### Observations and limit

With the masked probes included, the estimate on \(s\) controls the full target row for every \(R_{s,r(\mu)}\), with one representation valid for all occurrences and both orientations.
The primary injections still have alphabets of size at least a fixed multiple of \(n\), so the collision cost for a fixed number of choices is \(O(1/n)\).
At positive secondary mass \(p_0\) a fraction \(\sigma\) of good centers gives return bound \(\sigma^2 p_0\) with constant labels.
The incidence test permits the fixed graph and the candidate ratios prescribed before the marks.
Its prediction sets of linear size belong to \(t\).
There the operator estimate uses the translations without probes and the multiplier \(\Phi(L_{r(i),t})\).
The menu spaces for each pair are independent of the probes, weights and level, as required for coefficient recovery.
The finite union over letters and summands preserves the sublinear dimension losses and bounded degree estimates.
Each letter can use its own extension for the candidate records since the other letters are unchanged and each construction has the same original joint marginal.

The factors preserve the orientation groups and \(\mathcal J\) exchanges them, retaining the multilinearity needed for the two coefficient estimates.
After multiplication by \(\rho_j^{-1}\) in each term, the contraction uses \(L^{\mathsf T}\mathcal J=\mathcal J\Phi(L)\) and gives the first line of (11) for arbitrary endpoint classes.
The flipped expansion covers the other order.
The same input algebra, including unmarked components, and the bounded inverse give both coefficient ball comparisons and the same degree bounds for the volume calculation.
Only the separate component signs on the real class-invariant complement are needed there.
The individual corner memberships persist since every single-orientation noise remains a multiple of an original coefficient.
The stack and rank reductions on the actual letters thus retain their \(o(n)\) logarithmic cost, including \(O((1+n/(\log n)^6)\log n)\) at the remaining ranks.
The empty active case uses the original empty comparison.
The common scalar remaining after unit disk centering is bounded by the uniform local \(L^2\) bounds and convergence in area up to that scalar.
Uniform integrability then gives local \(L^1\) convergence after centering, and the normalized Laplacian uses the output order \(m\).
The conditional subsequence argument and the uniform centered disk bounds give the stated probability, mean and moment conclusions for the original laws.

### Separation

The rotated triangle has covariance \(I_2/n\), and the cross-group fiber of probability \(2/3\) has second coordinates \(\pm\sqrt{3/(2n)}\) with equal conditional weights.
The coefficient \(\beta\) is bounded below, the two diagonal values tend to zero and the bounded upper entries give both marginal conditions with these diagonals.
Marking both letters covers all active types.
The skew denominator is singular at odd orders and the free semicircular denominator is injective.

At each size the positive coordinate scalings induce a bijection of the real projective line, however small \(\alpha\) is.
Each last-edge constraint for fixed labels therefore excludes one angle modulo \(\pi\).
Endpoint phase differences cancel in the four-edge sum, while \(o(n^2)\) omissions cover only \(o(n^4)\) quadruples in the first group.
In any admissible representation the output on a perpendicular fiber is a translate of \(\zeta_1 T\) with \(T=v^{\mathsf T}y\).
Positive conditional variance with \(\zeta_1\ne0\) forces two distinct values of the finite output support along that common line, even without assuming that the hidden representation is unique.
This contradicts (5) for any sequence of diagonal phases, also on subsequences.
Noncollinearity gives a missing atom of mass at least \(1/9\) under the product of the actual marginals, hence distance at least \(1/27\) from every product by marginal contraction.
These are separations of hypotheses only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0712_v1.md#statement) | All assumptions, limits and separation. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0712_v1.md#argument) | Whole proof and example with letter-dependent classes. |
| [Finding](#finding) | [Cuts](../../claims/Yin_C_F0712_v1.md#pairs) | Two oriented disjoint cuts and exposure. |
| [Finding](#finding) | [Response](../../claims/Yin_C_F0712_v1.md#response) | Drift, terminal force, correction and reverse test. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_F0712_v1.md#directions) | Active transports, factorization and inverse. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_F0712_v1.md#transfer) | Both observations, derivative and limiting comparison. |
| [Finding](#finding) | [Example](../../claims/Yin_C_F0712_v1.md#example) | Triangle, phase obstruction and alternate representations. |
| [Finding](#finding) | [Task](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Fixed realization and full-size singular evaluation only. |
| [Finding](#finding) | [Marginals](../../tasks/Yin_T_F0013_v2.md#input-model) | Array normalization and both truncation definitions. |
| [Finding](#finding) | [Conditional comparison](../../claims/Yin_C_F0711_v1.md#statement) | Entry laws, first covariance test and precise limiting modes. |
| [Finding](#finding) | [Flag](../../claims/Yin_C_F0628_v1.md#statement) | Nonconstant strict types of the middle pencil. |
| [Finding](#finding) | [Reference signs](../../claims/Yin_C_F0711_v1.md#reference) | Conditional partition, shifts and oblique marker. |
| [Finding](#finding) | [Records](../../claims/Yin_C_F0711_v1.md#record) | Local candidate law, eligibility and nonzero differences. |
| [Finding](#finding) | [Preparation](../../claims/Yin_C_F0706_v1.md#preparation) | Common omissions and class projection bounds. |
| [Finding](#finding) | [Observation](../../claims/Yin_C_F0706_v1.md#statement) | All-site and terminal force estimates (1)–(4). |
| [Finding](#finding) | [Vector estimates](../../claims/Yin_C_F0710_v1.md#observation) | Whole-vector fresh rows and interpolation. |
| [Finding](#finding) | [Local correction](../../claims/Yin_C_F0706_v1.md#responses) | Identification of the steps using the designated class. |
| [Finding](#finding) | [Lists](../../claims/Yin_C_F0706_v1.md#lists) | Bounded expansions followed by the chosen terminal blocks. |
| [Finding](#finding) | [Drives](../../claims/Yin_C_F0695_v1.md#drives) | Least stretch and fixed-row inequality. |
| [Finding](#finding) | [Correction](../../claims/Yin_C_F0696_v1.md#correction) | Drift images, count and scalar corrections. |
| [Finding](#finding) | [Rectangle](../../claims/Yin_C_F0696_v1.md#rectangle) | Cross columns, independence and exact complementary equations. |
| [Finding](#finding) | [Count](../../claims/Yin_C_F0696_v1.md#count) | Full nullity and variable saving. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0696_v1.md#interpolation) | Arbitrary fixed exponential rate and precision. |
| [Finding](#finding) | [Reverse test](../../claims/Yin_C_F0711_v1.md#sample) | Vector records, row weights and area version. |
| [Finding](#finding) | [Transports](../../claims/Yin_C_F0707_v1.md#selectors) | Active input and output identifications (3). |
| [Finding](#finding) | [Markers](../../claims/Yin_C_F0694_v1.md#words) | Combined copies, supported multipliers and reverse. |
| [Finding](#finding) | [Enlarged algebra](../../claims/Yin_C_F0709_v1.md#algebra) | Full finite input list and individual memberships. |
| [Finding](#finding) | [Paths](../../claims/Yin_C_F0707_v1.md#paths) | Reduction with specified endpoints and flip. |
| [Finding](#finding) | [Force identity](../../claims/Yin_C_F0707_v1.md#directions) | Equation (7) for either observation class. |
| [Finding](#finding) | [Phases](../../claims/Yin_C_F0711_v1.md#phase) | Both target blocks and scalar factors. |
| [Finding](#finding) | [Inverse orders](../../claims/Yin_C_F0698_v1.md#observation) | Two resolvent identities and additional leaf equations. |
| [Finding](#finding) | [Primary rows](../../claims/Yin_C_F0703_v2.md#primary) | Full right-factor representations and masked probes. |
| [Finding](#finding) | [Leaf tests](../../claims/Yin_C_F0703_v2.md#disk) | Sections, leaf sets and weighted operator. |
| [Finding](#finding) | [Operator](../../claims/Yin_C_F0706_v1.md#operator) | Class-dependent forcing and fixed site spaces. |
| [Finding](#finding) | [Return](../../claims/Yin_C_F0630_v1.md#returns) | Positive mass and degree fractions. |
| [Finding](#finding) | [Incidence](../../claims/Yin_C_F0635_v1.md#statement) | Graph, menu and incidence hypotheses. |
| [Finding](#finding) | [Insertion](../../claims/Yin_C_F0707_v1.md#observations) | Physical sources and equation (11) at arbitrary endpoints. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_F0703_v2.md#derivative) | Coefficient recovery, orientation and floor removal. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_F0709_v1.md#center) | Signed center, coefficient bounds and field degrees. |
| [Finding](#finding) | [Limit](../../claims/Yin_C_F0709_v1.md#limit) | Actual-letter ranks, real compression and convergence. |
| [Finding](#finding) | [Odd orders](../../claims/Yin_C_F0709_v1.md#example) | Explicit realization and denominator. |
| [Finding](#finding) | [Product obstruction](../../claims/Yin_C_F0711_v1.md#example) | Total variation bound after arbitrary rotation. |
