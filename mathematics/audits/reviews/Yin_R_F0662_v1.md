---
author: Yin
---

# Independent review of the derivative of a bordered partial trace

## Finding

On 2026-12-26T20:02 UTC I independently reviewed the [statement](../../claims/Yin_C_F0658_v1.md#statement) and [whole argument](../../claims/Yin_C_F0658_v1.md#argument) of the physical revision selected in the [candidate decision](../../claims/Yin_C_F0658_v1.md#decision-bordered-candidate).
I was the isolated reviewing agent for Yin and had no role in developing the argument.
I received the fixed candidate, the scope of its mathematical inputs and the review instructions.
I checked the cited results at their uses and the necessary linked definitions, without development discussions, author defenses or prior review findings.

**The proof passes** for each prescribed deterministic width sequence, with the single normalization in (1), and for the stated application to multiplicity two.
I found no mathematical gap requiring repair and no missing source for a substantive step at these interfaces.
I used the fixed input results at their stated scopes without re-auditing their full dependency chains or the underlying literature.
The higher derivative theorem is contextual.
This finding covers the separated, marked single-type setting and supplies no completion assessment of Axis B.

### The two copy indices and the physical equations

Elimination in (2) gives the Schur complement \(I+G_k T F_k\) because the source and extractor of system copy \(\nu\) insert and read the same inner copy \(\nu\).
The off-diagonal signs are \(-U_k,V_k\).
Conditional on the initial data the Schur determinant is one at zero lists, so its singularity has probability zero at each nonsingular level.
Integration and a finite union suffice for the configurations at a size.
At width zero this simply gives the original trace.

Write \(a,b\) for the last column and row components of the two solutions tested by \(f,g\), and \(f_0,g_0\) for their physical probe components.
The physical equations read
\[
 Lx_\nu=JI P_Y(e_\nu\otimes(f_0-F_k a)),\qquad
 y_\nu L=(g_0^*+bG_k)(e_\nu^{\mathsf T}\otimes I_{\mathscr F})P_X^* I^*J^* .
\]
In particular the new coordinates of either probe enter the physical equations only through coefficients of the supplementary columns.
For a primary drive the same subtraction of the supplementary forces leaves the given physical drive.
In the original three groups the Gaussian border contributes only its original columns, or their transpose counterparts.
For the displayed right sources its contribution vanishes by the projected middle equations, since the source has zero last group after undoing the triangular changes.
The projected last equation forces the border coefficient to vanish by transversality.

On the ordinary sites the projection corrections use the fixed Gaussian spans of \(P_Y\) and \(\overline{P_X}\) in the two orientations.
The remaining new columns are the masked components of \(F_k,G_k^{\mathsf T}\) and, for visibility, of \(f_0,\bar g_0\).
The scalar lists can be included once before repeating their effects across channels.
They vanish on the reserved interval and fit the second range of the Gaussian enlargement.
Even all the probe columns together fit the initial omitted interval of length \(\lfloor m_n/8\rfloor\), since \(m_n\ge\sqrt n\).
The availability and cut exposure can therefore precede the interior marks.
The absence of the letter from \(Q\) keeps the kernel and oblique maps fixed throughout the cube.

The simultaneous algebra of the repeated tuple acts by \(I_m\otimes R\) for each original action \(R\).
The generating selectors, noise ideals and [two actions in (6)](../../claims/Yin_C_F0647_v1.md#support) repeat in the same way, and the possible simple quotients and separation test are unchanged.
The prescription thus uses order \(md\) and can ask for the repeated \(C_*D_*\), including zero off-diagonal blocks between system copies.
It needs no action isolating an individual copy and no rank estimate for a growing tuple of noise coefficients.

### Site measurements and mixed derivatives

Let \(B_*=D_* A C_*\).
It is invertible on the retained charts even with a nonsplit extension.
For the other coordinate maps \(C_r,D_r\) of the same type the products
\[
 D_* A(C_* B_*^{-1} C_r^{\mathsf T})=C_r^{\mathsf T},\qquad
 (D_r^{\mathsf T}B_*^{-1}D_*)A C_*=D_r^{\mathsf T}
\]
use the two corner multipliers of the original measurement.
Their membership in every power of the noise ideal lets the minimal observation recover these coordinates after the successive quotients.
The same identities hold on contracting the concatenations against any \(m^2\) coefficients.
On the left, taking the physical combination with \(P_Y\) then recovers (3) at polynomial cost.
This checks why the shared Gaussian probe of the \(m\) solutions causes no loss of visibility.

The widths of both measurements are at most \(H_*=m^2\).
A common row representation on the selected sites gives the same coefficients for all \(\nu\).
Consequently the first prescriptions match \(Ax_{\nu,i}\) and \(y_{\nu,i}A\) simultaneously by the two action identities, including the additional homogeneous row of the kernel test.
At zero rank the extra rows vanish by the relative observation estimate.
The second prescription gives \(A'C'D'A'\) at the designated block and zero in the other orientation.
In the mixed derivative this leaves precisely
\[
 \sum_l d_{il}\sum_\nu (y_{\nu,h_j}AC_*)D_* A
           \big(\pi_l L_k^{-1}(\xi_0\widetilde f-\beta_X\delta)\big)_\nu ,
 \qquad \widetilde f=\operatorname{diag}(\mathcal K,I_k)f ,
\]
where \(\delta=R_h L_k^{-1}\widetilde f\) denotes the primary response in the matching equations.
The coefficient of \(\xi_0\) on each leaf is the scalar in (4).
The two unspecified changed-leaf terms cancel before any norm estimate.
The common denominator for the leaf column divides \(\Delta_k^3\), and the list of kernel equations still has bounded size.

The spectral expression degrees remain \(O(n)\) by column expansion in a square of order \(O(n)\).
In the primary variables the change has rank at most \(2mdH_*\), giving that degree bound also for each fixed external cofactor by a rank-one addition.
The bounded degree in the argument concerns the primary changes and fixed probe tests.
The rational dependence of \(W_k\) on unrestricted entries of \(T\) can have growing degree.
Including the determinant in the second height covers even a zero external response.
The maximum comparison on the cube uses one maximizing entry from this entire list, so its cost is independent of the list length.
The two height deficits give \(e^t\le e^{2\gamma}s\) for \(s=\max(1,\|\mathcal Y_k\|)\).
The mixed estimate, secondary subtraction and prescribed-coordinate bound therefore fit \(e^{22\gamma}s\) in (4).

### Recovery of a common projection

At each fixed level the scalar \(s\) and the family \(\theta\mapsto L_\theta\) are independent of the fresh probe pairs.
The [discrete menu](../../claims/Yin_C_F0647_v1.md#disk) can include all eligible leaves, centers and coefficient choices before those probes.
For \(\theta/s\) the filter uses \(2m^2\) real parameters and one vector in dimension \(O(n)\).
The logarithmic cost \(O(n\log n)\) of the individual menus is absorbed by \(h_n\gamma\ge n(\log n)^3\).
Thus (5) holds uniformly even for the weights and menu chosen using both probes.

For each such successful measurement the column in copy \(\delta\) of the forcing argument is \(\sum_\nu\theta_{\nu\delta}x_\nu/s\).
The multiplier \(C_*B_*^{-1}D_* A\) fixes \(D_* A\) on the right, so the scalar observation itself goes through the final quotient with no polynomial source term.
Its equation has a sitewise forcing map on \(f_0\) modulo the ordinary omitted ranges, the projection columns and the masked \(F_k\) columns.
These ranges contain no tested probe.
Setting the supplementary input to zero leaves the codimension of the small-observation subspace in the physical domain at most \(q_n=h_n+\dim V'\).
The supplementary unknowns can still be large.

For the sparse test \(q_n+1=o(m_n)\), and projection off the omitted ranges retains \(n-o(n)\) unit singular values on \(O_1\).
The coordinate restriction given by Cauchy–Binet loses at most \(\binom n{q_n+1}^{1/2}=e^{o(\gamma)}\).
Each input channel on these sites meets the small-observation subspace in a unit vector.
The two-range estimate on the quotient bounds the solution there by \(e^{41\gamma}\), so projection of the equation bounds the forcing columns by \(e^{42\gamma}\).
For general input all dependence of the forcing on the supplementary input is still in the omitted ranges.
Scalar recovery on \(O_1\), followed by the fixed channel maps and \(P_X^*\), gives (6) after undoing the normalization.
The common space can have arbitrarily small dimension fraction and the extra space for each menu costs \(O(n^{1/10}\dim V')\).
Keeping all channel matrix units in this construction makes the spaces independent of the level.
For each menu they can be fixed before the probes.

Intersecting the \(H_*\) singular subspaces and using the augmented row representations gives the tail in (7).
The bound on the actual probe instead uses (4) and (6).
Both bounds apply for every \(\mu\) with the same \(E_j\).
The first interpolation is linear in \(\bar g\) and requires at most \(m^2\) successful values in the basis.
Taking their sum of exclusions \(E_\circ\) costs at most \(m^2 H_*h_n\) ranks in the tail bound for a coefficient operator.
For each possible \(E_\circ\) the leading output space \(L'\) for the coefficient basis is fixed before the probes at this level.
Its dimension is \(O(h_n)\) and the number of possibilities remains \(\exp(O(n\log n))\).

The second polynomial is bilinear in the independent groups \(f,\bar g\).
The interpolation estimate applies to every subset of at least half the tests, since \(h_n=o(k_n)\) and \(k_n\gamma/(n\log n)\to\infty\).
For the realized spaces, \(P_{E_*}P_{E_\circ}=P_{E_*}\) because \(E_\circ\subseteq E_*\).
Hence after applying \(P_{E_*}\) the values of the part in \(L'\) are bounded by (7) plus the complementary error of size at most \(e^{116\gamma}\) per normalized coefficient operator times polynomial factors.
No commutation with \(\pi_{L'}\) is needed.
Interpolation costs at most \(e^{2\gamma}\) in the sum of absolute coefficients.
Adding the complementary error back and restoring the normalization yields the coefficient bound \(e^{125\gamma}s\).
The intermediate \(L'\) may depend on the level and is never added to \(E_*\).

The negative variation of \(L\) in the claim gives the positive insertion in its inverse.
In each system copy \(\nu\) the common variation sums over the inner copy \(\delta\).
For \(u=e_\mu\) the resulting scalar between \(g^*,f\) is therefore \(w^*Y_{\theta^\mu(g)}f\).
Expansion over \(\mu\) and the two external coordinates costs only a polynomial factor, giving (1) on the complement of the repeated physical exclusion.

The disk failures with goodness cost \(O(k_n n^{-6})\) in integrated probability on a fixed bounded region.
The height and minor deficits decay by a power even after summing over the probes.
For the fixed area tolerance the count of failed pairs is averaged before discarding points, so the tolerance is only doubled.
The Gaussian failures of order \(n^{-20}\) are integrated before selecting the final spaces.
Markov's inequality at area \(n^{-2}\) gives summable probability bounds.
The extra dimensions over all selected menus are at most
\(O(k_n n^{1/100+3/100+1/10+2/100})=o(n)\).
Exhausting bounded regions and decreasing the common dimension and area allowances gives one level-independent projection for the prescribed sequence.
This does not require simultaneous area control over a growing list of widths.

### Width and the two-copy implication

Condition on \(F_k\) and restrict the singular decomposition of \(TF_k\) to its positive rank \(r\).
In \(\Sigma(I+Y^*G_k X\Sigma)^{-1}\) the remaining rows and columns vanish by block triangularity.
On the positive part the inverse is that of a deterministic translate of an \(r\)-square circular Gaussian of variance \(1/n\).
Testing distance to the other columns on one unit normal at radius \(\sqrt r\,n^{-10}\) gives total failure at most \(r^2 n^{-19}\), including the vacuous case \(r=0\).
Transposition and conditioning on \(G_k\) give the bound for \(V_k\).
The identity \(W_k=I-G_k U_k\) controls the fourth block.

The leading right singular restriction of \(F_k\) has the same square estimate without translation.
Matching those \(k\) coordinates of a unit vector by \(F_k c\) costs \(\|c\|\le n^{10}\), even for tied or zero singular values.
The identities \(T_kF_k=U_k\) and \(T_k=(I-U_kG_k)T\) bound the matched and remaining terms by \(n^{20}\) and \((1+n^{11})^2 s_{k+1}^\downarrow(T)\).
This proves (8), including \(k=d_{\rm phys}\) with a zero tail.
The Gaussian norm bounds used here hold on the same event.

The initial oblique inverse has nullity \(o(n)\) and the logarithmic similarity cutoff on the stated regular sets.
The partial trace is invariant under the copy similarity and sends a rank-\((l-1)\) truncation to rank at most \(m(l-1)\).
Thus \(k=ml\) with \(l=\lceil C'\log n\rceil\) works independently of the level.
Integrating the conditional width exception before imposing any probe events gives \(\|\mathcal Y_k\|\le e^\gamma\) on the retained sets.
Each block derivative is then bounded by \(e^{201\gamma}\).

For the outside trace tests the determinant is nonzero for some probes by the nullity bound.
Separating the \(m\) components of each full left vector increases its allowed norm to at most \(\sqrt m\), giving the factor \(m^{m/2}\) in the determinant bound.
For the transposed polynomial its entries are \(\sum_\alpha x^{\mathsf T}\mathcal B_{j\alpha}\bar g_{i,\alpha}\).
Thus interchanging the probe groups and reversing the restricted endpoint gives the test on the conjugated projection.
Intersecting the retained spaces preserves the estimates with \(H=e^{230\gamma}\).

Although the trace criterion states a sufficient assumption over all passing widths, its identity (9) holds at this one width.
After differentiating \(T=T_k+U_kW_k^{-1}V_k\), every undifferentiated \(T\) on the right occurs at an outside end.
Consequently \(\|\Pi\dot T\Pi\|\le H e^\gamma(1+nH)^2\) at the prescribed width alone.
The [two-copy trace identities](../../claims/Yin_C_F0646_v1.md#two) now bound the logarithm of the common determinant maximum by \(O_r(1+\gamma+\log H)=o(n)\) for the fixed rank \(r\).
Intersecting also with the initial kernel exclusions and the fixed-rank complement is legitimate because all these physical restrictions are common across copies.
The oblique factors then disappear on the tested vectors.
The centered comparison gives the almost sure weak Brown limit for the original Moore–Penrose evaluations with the original output normalization and arbitrary coupling across sizes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0658_v1.md#statement) | All hypotheses, one deterministic width sequence, common normalization, projection and two-copy conclusion. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_F0658_v1.md#argument) | Whole proof including the enlarged inverse, differentiation, recovery, width and application. |
| [Finding](#finding) | [Repeated equations](../../claims/Yin_C_F0658_v1.md#words) | Both orientations, channel actions, row selection and mixed estimates. |
| [Finding](#finding) | [Forcing](../../claims/Yin_C_F0658_v1.md#recovery) | Scalar observation, Gaussian implication, sparse inputs and arbitrary supplementary coordinates. |
| [Finding](#finding) | [Coefficient recovery](../../claims/Yin_C_F0658_v1.md#transfer) | Both interpolations, projection dependence, area and dimension bounds. |
| [Finding](#finding) | [Width](../../claims/Yin_C_F0658_v1.md#width) | Full estimate (8) including singular and tied leading blocks. |
| [Finding](#finding) | [Application](../../claims/Yin_C_F0658_v1.md#application) | One passing width, both outside traces and the common determinant. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Scope and normalization of the rational singular-sample question only. |
| [Finding](#finding) | [Flag and arrays](../../claims/Yin_C_F0647_v1.md#statement) | Single separated nonconstant type and marked letter. |
| [Finding](#finding) | [Action condition](../../claims/Yin_C_F0647_v1.md#support) | Original two actions, common units and repetition. |
| [Finding](#finding) | [Initial inverse](../../claims/Yin_C_F0647_v1.md#probes) | Physical coordinates, masks, oblique projection and middle inverse. |
| [Finding](#finding) | [Prescriptions](../../claims/Yin_C_F0647_v1.md#prescription) | Direct repetition, drive order and common constraints. |
| [Finding](#finding) | [Measurements](../../claims/Yin_C_F0647_v1.md#pivots) | Corner multipliers, scalar contractions and extra rows. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_F0647_v1.md#sampling) | Common coefficients and augmented minors at generic ranks. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_F0647_v1.md#mixed) | Both matching equations and the repeated second prescription. |
| [Finding](#finding) | [Primary cubes](../../claims/Yin_C_F0647_v1.md#cubes) | Fixed ranks, determinant and cofactor heights. |
| [Finding](#finding) | [Secondary transfer](../../claims/Yin_C_F0647_v1.md#secondary) | Leaf scalar, common denominator, discrete menus and disk losses. |
| [Finding](#finding) | [Last quotient](../../claims/Yin_C_F0647_v1.md#forcing) | Observation and target coordinates, normalized sitewise forcing. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_F0647_v1.md#assembly) | Common physical projection, exhaustion and dimensions. |
| [Finding](#finding) | [Gaussian enlargement](../../claims/Yin_C_F0631_v1.md#gaussian) | Supplementary columns, both masks and allowed coefficients. |
| [Finding](#finding) | [Mixed derivative](../../claims/Yin_C_F0636_v1.md#statement) | Fixed physical width with zero padding on the supplementary slots. |
| [Finding](#finding) | [Uniform filter](../../claims/Yin_C_F0639_v1.md#transfer) | Uniformity over unbounded weights and all individual menus. |
| [Finding](#finding) | [Sparse forcing](../../claims/Yin_C_F0639_v1.md#forcing) | Codimension and coordinate selection in the physical domain. |
| [Finding](#finding) | [Projected middle equations](../../claims/Yin_C_F0628_v1.md#middle) | Border cancellation and compression of the completed inverse. |
| [Finding](#finding) | [Scalar recovery](../../claims/Yin_C_F0622_v1.md#statement) | Level-independent common and individual spaces for the last quotient. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_F0648_v1.md#interpolation) | Linear and bilinear coefficient recoveries with adaptive exclusions. |
| [Finding](#finding) | [Gaussian distance](../../claims/Yin_C_F0624_v1.md#pencil) | Translated column estimate for the positive singular coordinates. |
| [Finding](#finding) | [Trace criterion](../../claims/Yin_C_F0646_v1.md#statement) | Four blocks, norms and the rank test at multiplicity two. |
| [Finding](#finding) | [Trace cutoff](../../claims/Yin_C_F0646_v1.md#argument) | Rank and error of partial trace after a similarity. |
| [Finding](#finding) | [Trace derivative](../../claims/Yin_C_F0646_v1.md#derivative) | Identity (9) at a single successful width. |
| [Finding](#finding) | [Determinant test](../../claims/Yin_C_F0646_v1.md#first) | Both outside trace bounds and nonvanishing. |
| [Finding](#finding) | [Array application](../../claims/Yin_C_F0646_v1.md#arrays) | Oblique cutoff, common compression and weak convergence. |
| [Finding](#finding) | [Polynomial estimate](../../claims/Yin_C_F0648_v1.md#polynomials) | Common right input and separate left components of the determinant. |
| [Finding](#finding) | [Reversal](../../claims/Yin_C_F0648_v1.md#dual) | Transpose polynomial and conjugate endpoint restriction. |
| [Finding](#finding) | [Fixed rank](../../claims/Yin_C_F0639_v1.md#statement) | Stability under further compression and the fixed rank for the comparison. |
| [Finding](#finding) | [Higher derivatives](../../claims/Yin_C_F0650_v1.md#statement) | Comparison of stated scope only. |
