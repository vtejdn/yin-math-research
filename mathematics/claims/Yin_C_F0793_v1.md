---
author: Yin
---

# Input maps and physical sparse forces for unrestricted entry directions

<a id="statement"></a>
## Two terminal readings at a prescribed level

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the restored physical costs](Yin_C_F0792_v1.md#statement) for arbitrary strict flags, (L-off) and (D-trunc).
Use the prescribed diagonal path, regular regions, original equations and the two choices of domains there.
Take the [finite silent correction](Yin_C_F0788_v1.md#statement) and let \(o\) be a common anchor with \(a_o,b_o\ge1/2\) for the finitely many sets of weights, as permitted by [the weighted limits](Yin_C_F0788_v1.md#weights).
We may take it off the small set \(B\) for the ordinary construction.
Use the same local initial substitution and anchor maps in all the constructions.
Write \(e\) for the noisy input idempotent, \(E=e^-,\ C=I-E\).
We use \(P_{ro}\) from the anchor input to the observed input with the hypotheses of [the preliminary column estimates](Yin_C_F0791_v1.md#statement), including the pure companion of the marked letter, the prescribed root phase \(\xi_0=p_r\) and its root qualifications.
Such prefixes can depend on the tested data within the stipulated uniform lengths and polynomial bounds.
Call a reading small if bounded by \(\theta e^{C_1h}\), \(h=(\log n)^3\), with a fixed constant for the given bounds and tolerances.
The constructions of these two measurements for Yin date from 2026-12-27.

Use the notation
\[
  \phi_p(M,p_r)=s_p(M^+)+p_r y'_p(M^-)
\]
for the two solution readings after insertion of the indicated matrix \(M\).
For a terminal \(T\) write \(\psi_{{\rm sp},l}(T,p_r)\) for the same measurement with the two **sparse** forces at \(l\) in place of the two solution columns.
All claims of smallness use the scalar observation at tolerance \(\theta\) and the stated hypotheses on the solution, forces, prediction and missed fraction in the corresponding construction.
They hold at a prescribed regular level with probability tending to one.
We give both conclusions with a common regular population \(D_0\) missing an arbitrarily small fixed fraction.

* Use the ordinary construction with \(D=D_0\setminus B\).
  There are deterministic augmented maps \(L'_p\) satisfying the hypotheses of [the adjusted input map](Yin_C_F0779_v1.md#statement) on \(D_0\).
  For the current mark with its ordinary omission \(T\), we have
  \[
                 |\phi_p(P_{ro}L'_p,p_r)|\le \theta e^{C_1 h}
                           \qquad(p\in D\setminus T).                  \tag{A}
  \]
  The map is common across the marks using this \(D\) and the same ordinary numerical data.
  Its scalar site profiles can be fixed before any upper entries, borders or probes once \(B\) is prescribed.
  The omission can use the earlier masks and probe bank, in the order specified in the restored cost estimate.
* For each marked letter use the sparse construction with \(D=D_0\), no additional probes and zero prediction.
  There is an available set in \(D_0\) missing at most a prescribed small fixed fraction of all sites, with at most a fixed number of conflicting partners per site for a given fixed support bound.
  There are uniformly bounded terminals \(\mathcal T_{\beta,l}=e\mathcal T_{\beta,l}\) on this set.
  If the sparse support consists of available sites with no conflicts then
  \[
               |\psi_{{\rm sp},l}(P_{ro}\mathcal T_{\beta,l},p_r)|
                      \le \theta e^{C_1 h}
                         \qquad(l\text{ in the sparse support}).      \tag{B}
  \]
  The set, conflicts and scalar data for the terminals may be chosen before the remaining marked bits after resolving the bits incident to the sparse omission.
  They need no choice of the observed solution, prefix, phase list, selected sparse support or spectral level.
  The available sites and scalar data can be chosen independently of a later restriction to particular pools of marked changes.
  The loss in the available set can be set before the bound on the number of sparse sites is increased to any larger fixed constant.
  The conflict count can increase with that bound.

For each \(\beta\) the plus component of \(\mathcal T_{\beta,l}\) is independent of \(l\).
On each active diagonal copy separately the terminals span the terminal space with bounded coefficients.
Their channel dependence can be separated with a fixed number of terms.
We specify [the paired expressions available for the sparse terminals](#paths) in products.
A bare numerical terminal is not assumed to be a paired path at its sparse site.
The readings in (A) and (B) are conclusions on the **sampled** member.

<a id="argument"></a>
<a id="ordinary"></a>
## Restoring the ordinary map on the silent complement

Take the [reference maps on the noisy corner](Yin_C_F0767_v1.md#statement) using the actual local inverse blocks at \(o\).
Thus the local terminals \(T_j=eT_j\) give
\[
               L_p=\sum_{j>0} T_j N_{j,op}.
\]
Using [the anchor terminal identity (4)](Yin_C_F0788_v1.md#substitution) write \(T_j=\sum_\beta l_{j\beta}T^0_{\beta,o}\).
The \(l_{j\beta}\) are bounded with a common clearing of bounded degree.
Use all the projection centers of [the direct lists (7)](Yin_C_F0788_v1.md#profiles).
For \(p\in D\) put
\[
 G_p=\sum_{j,\beta}l_{j\beta}
       \big[m_{p,j}(T^-_{\beta,\cdot})(o)
                - h_j(o)\bar h_j(p)(T^0_{\beta,o})^-\big] B_j ,
              \qquad H_p=G_p C,\qquad L'_p=L_p+(0,H_p).              \tag{1}
\]
Set \(G_p=0\) off \(D\).
Here \(G_p\) denotes an input matrix, distinct from the site matrices \(G_{\beta,il}\) in the physical equation.
The centers use the full corrected terminals, whereas the site-ratio term in (1) uses only the initial ones.
By linearity, with the common prefix understood on the left of the readings,
\[
       \sum_{j,\beta}l_{j\beta} z_{\beta,p,j}(o)
                      =\phi_p(P_{ro}(L_p+(0,G_p)),p_r).
\]
In particular this expression is small on \(D\setminus T\) by the direct sup norm estimate.

We check the correction in (1), including its use in the second measurement.
It is left supported by \(E\) and belongs to the individual input algebra since all terminal factors have this support and the indicated terminal memberships.
The bounds on the separated lists and the projections in [the weighted profile calculation](Yin_C_F0788_v1.md#limit) give a fixed norm bound for \(G_p\).
For this use the original formal terms with their bounded profile coefficients.
A projection of a term with only a preceding weighted bound has a bounded unweighted center by the small trace loss and the extension estimate there.
All common channel entries have a common clearing of bounded degree, including the anchor coefficients.
The remaining dependence on \(p\) uses only the numerical coefficient functions of the projections evaluated at \(o\), the \(\bar h_j(p)\) and the restriction to \(D\).
These give a bounded number of deterministic profiles independent of level and of all the sampled matrices.

For path conversion decompose the bracket in (1) into the initial discrepancy and the prediction on \(R_{\beta,\cdot}\), the correction in the minus terminal.
On the initial terms expand on the [initial row basis](Yin_C_F0791_v1.md#pure).
The discrepancy on a scalar interpolation function is bounded by \(C_2 n\omega_j\).
Hence its product with \(B_j\) is a polynomially bounded multiple of the pure generator \(\omega_j B_j\), with zero term at \(\omega_j=0\).
The initial paired terminal before this crossing is at the basis row.
For the remaining terms use [the first marker calculation](Yin_C_F0791_v1.md#first) and [the subsequent pure expansions](Yin_C_F0791_v1.md#later).
After taking the center, each such term before \(B_j\) has an initial terminal, a pure marker and an individual continuation, with polynomial coefficient cost.
Here the center is a projection in all letters so that its bounded extension on the enlarged list gives precisely that cost.
The final \(B_j\) can be taken from \(p\) to the current terminal endpoint by compensating its unit factor.
This proves the path condition for the pair \((0,G_p)\) and also for \((0,H_p)\) by [the individual conversion after a marker](Yin_C_F0779_v1.md#pure).
The conversion may have polynomial coefficients even though the augmented map itself is bounded.
All products after a marker preserve individual membership.

It follows that \(y'_p(P^-_{ro}G_p E)\) is small at every \(p\in D\setminus T\).
Indeed the just constructed pure expressions give admissible prefixes for the stable estimate, and \(E\) belongs to the stable individual ideal.
Use the [restoration of the stable basis](Yin_C_F0792_v1.md#stable) there, increasing the exponent constant for the polynomial coefficients.
Subtract this last reading with multiplier \(p_r\) from the preceding sum, as in [the observation on the adjusted map](Yin_C_F0779_v1.md#observation).
This proves (A) since \(G_p-G_p E=H_p\).
In particular \(H_p=E H_p C\) as required.
The bounded right inverses and finite lists of the adjusted map now apply.
A prefix expressed on those lists may be converted back to the original paths for (A) and (B), subject to the same pure companion hypothesis.
This use requires the fixed length and power bounds after conversion in the underlying scalar observations.

<a id="force"></a>
## Isolating the force in the sparse equation

We now work with \(D=D_0\) and the center \(h_{j_*}(i)\bar h_{j_*}(p)\) for the marked letter \(j_*\).
Take the sparse omission \(T\) and fix any remaining bits incident to \(T\) at their sampled values.
All the sparse data below are constructed for this one product.
Write \(I=D_0\setminus T\), and \(\pi\) for restriction to \(I\) with zero extension.
Take the fixed auxiliary version of \(G\) in [the restoration on the final support](Yin_C_F0792_v1.md#fresh).
In particular use
\[
           \widehat G'_{\beta,il}=\widehat G_{\beta,il}
                                  -\delta_{il}\widehat\Theta_{\beta,i}
\]
from that choice.
This matrix and the terminals with hats use the last row weights.
Let \(J\) be the common full auxiliary witness of [the simultaneous matrix bounds (2)–(3)](Yin_C_F0782_v1.md#statement).
It has bounded norm and satisfies \(\|J-I_n\|_{\rm HS}^2\le6\zeta n\) at the small prescribed trace cost.
For every formal matrix combination in the auxiliary list,
\[
                     \|J\widetilde A(c)\|\le C_3 v(c).
                                                                    \tag{2}
\]
For the unmeasured scalar entries of \(\widehat G'_\beta\) themselves, this gives a bounded operator norm **after** \(J\).
Indeed the individual formal coefficients have bounded \(v\) by [the successive bounds on their column energies](Yin_C_F0788_v1.md#limit), and the common channel coefficients are bounded.
For a child measured at an input not in \(T\) and tested in that construction the right side of (2) is small after the corresponding measurement.

Use [the weighted identities (11) and (12)](Yin_C_F0788_v1.md#equation) with prefix \(P_{ro}\).
First keep the rows in \(I\) and use the auxiliary residuals on the interior square.
The difference for the marked letter is bounded there by [the physical change (4)](Yin_C_F0792_v1.md#fresh) and the now restored individual estimate, since every retained input has the companion bound.
Keep the original residual rank errors for the auxiliary array, and retain every contribution of the omitted inputs.
Substitute (12) in the \(C\) term at **all** intermediate sites \(l\in I\), including the sites of the sparse forces.
For \(l\in I\) the resulting column of matrices multiplying its force, on moving that force to the left, is the restriction of
\[
           W_{\beta,l}(i)=\delta_{il}\widehat T_{\beta,l}
                                -(0,\widehat G'_{\beta,il} F_s).
                                                                    \tag{3}
\]
The minus sign comes from subtracting the first term of (12) from the force in (11).
The other terms of (12) give the stable term with \(F_s B_0 E\) and the child columns with the full \(F_s B_j\).
There is no projection onto just one input corner in the latter columns.

<a id="projection"></a>
### A fixed projection after applying the matrix witness

Apply \(J\) and then an orthogonal projection \(P_1\) removing the following spaces.
In each case use the full finite list of scalar site coefficients before the solution readings, common channel factors and arbitrary prefixes are inserted.

1. Remove \(J\ker\pi\), the \(J\)-images of the auxiliary rank errors, and the \(J\)-images of the non-sparse forces and their terms in (3).
   Include the original exceptional diagonal axes and their corresponding force images.
   All these spaces have dimension at most a fixed multiple of the rank and site losses plus \(o(n)\).
   For the borders take all the supplied unmasked columns with their prescribed profiles.
2. Remove the images of every omitted input in \(T\), both in the direct columns and through the child matrices.
   The incident values of the physical letters are fixed.
   Include the images of intermediate axes outside \(I\) under \(J\widetilde A\) for the full matrix list, and under \(J\) times the raw \(\widehat G\) and \(\widehat\Theta\) lists.
   Thus the use of full columns or of the restricted sums at these positions gives the same surviving equation.
   For instance \(P_1 J\pi=P_1 J\) and \(P_1 J\pi\widetilde A(c)\pi=P_1 J\widetilde A(c)\).
3. At inputs outside \(D_0\) remove the prescribed [exterior column images](Yin_C_F0792_v1.md#exterior) after \(J\).
   These include the unmarked direct and child columns and the full auxiliary marked direct columns.
   The changes of the latter from the auxiliary values have small norm after summing, by the integrated estimate there and the small costs for all \(p\notin D_0\cup T\).
   At these inputs the marked child is measured.

This is a common space.
The [translation count](Yin_C_F0792_v1.md#translations) applies to these lists with no probe contributions here.
In particular its dimension can be made at most an arbitrarily small fixed fraction of \(n\), plus \(o(n)\).
The number of formal site lists is fixed by the physical channels and their expansions.
Summing a bounded number of solution copies against arbitrary measuring rows at each site still gives scalar coefficients on the same lists.
All images used in \(P_1\) are specified without the remaining choices of the marked letter, even when omitted sites meet the sparse candidate graph.
The terms using the sparse forces in \(I\) are **retained** in (3).

After these operations every other term on the right is small in Euclidean norm.
Here are the bounds.
The direct terms on \(I\) are small on the receiving rows by their restored sup or weighted diagonal bounds and the polynomial norm bound on the letters.
This includes the two local terms of (11) by the positive weight at \(o\).
The remaining individual terms are small by the stable estimate, including the contribution from \(F_s B_0 E\) in (12).
For each measured child use (2) on the full coefficient matrix, after removing the images just specified.
The actual signed transpose column then costs at most a fixed polynomial factor, as does summation over the input labels.
Likewise the integrated changes cost at most a polynomial times the small bound.
These factors are absorbed by increasing \(C_1\).
Thus if \(S\subset I\) is the sparse support, for each \(\beta\) we have
\[
  \left\|\sum_{l\in S}P_1J
             \left(\psi_{{\rm sp},l}
                        (P_{ro}W_{\beta,l}(i),p_r)\right)_{i=1}^n
     \right\|\le \theta e^{C_1h}.                                    \tag{4}
\]
The contraction estimate was used before isolating any one site.
No bound in the child seminorm was used on a raw force image without its left witness.

<a id="separation"></a>
### Reading the force at each of its sites

For each \(l\) take the space of adjoint rows of the columns \(P_1J W_{\beta,l}\) on their scalar expansions, together with \(e_l^*\).
The dimension is uniformly bounded.
Use [the contraction (47)](Yin_C_F0765_v1.md#regularizer) on these spaces with large fixed parameter \(L\) and call the resulting positive contraction \(R\).
For a support bound \(a\), choose the conflict threshold \(\delta>0\) with \((a-1)\delta\le1/2\).
Use the conflicts of [the small support estimate](Yin_C_F0765_v1.md#supports).
There are at most a fixed number of conflicting partners per site for these parameters.
If the sites are nonconflicting, applying \(R\) to (4) and using that estimate on the adjoint rows gives the same small bound with a factor \(\sqrt2\) for each separate summand after \(R\).

Write \(J_1=RP_1J\).
Use
\[
        J_1-I_n=RP_1(J-I_n)+R(P_1-I_n)+(R-I_n).
\]
The squared Hilbert–Schmidt norm divided by \(n\) can be made arbitrarily small by the trace allowance, the rank loss of \(P_1\) and the large parameter \(L\).
In fact the last term is bounded in squared Hilbert–Schmidt norm by \(\operatorname{Tr}(I_n-R^2)\).
These choices need no bound on \(a\).
Keep the sites \(l\in I\) with \(|(J_1)_{ll}|\ge1/2\) and \(a_l,b_l\ge1/2\).
The losses in these three tests are arbitrarily small by the respective trace estimates and the choice of \(I\).
For such \(l\) set \(\gamma_l=b_l d_l\), with \(d_l\) the determinant of the local substitution.
The \(l\)-th component in the separated estimate divided by \((J_1)_{ll}a_l\gamma_l\) now gives (B) with
\[
     \mathcal T_{\beta,l}
       =\frac{\widehat T_{\beta,l}}{a_l\gamma_l}
            -\left(0,\frac{\sum_i(J_1)_{li}\widehat G'_{\beta,il}F_s}
                              {(J_1)_{ll}a_l\gamma_l}\right).
                                                                    \tag{5}
\]
The coefficient of the force and the projection choice are common before the observing prefix is inserted.
For (5) use the positive lower bound on \(|d_l|\), the bounded weighted profiles and (2) on the scalar matrices of the numerator.
This gives a uniform norm bound.
All contractions and projections used the separated site lists only.
For the auxiliary witness one may take any measurable choice with the simultaneous numerical bounds on the auxiliary array, for example by compact selection from the closed matrix inequalities.
The loss and conflict conclusions therefore have the stated timing.
For the separation in (4) only the conflict threshold depends on the support bound.
If the support bound changes in the underlying comparison, take its own omission and projection with the same loss allowances, as permitted by [the parameter order](Yin_C_F0792_v1.md#order).

<a id="paths"></a>
## Terminal span and its use in paths

With \(\lambda=(\rho,k)\), \(\beta=(\lambda,a,b)\), the initial part of (5) is precisely
\[
                        C_\rho N_{k,ol} F_{l,ab}.
\]
The remaining terms are pure minus, with left support \(E\).
They end in \(F_s\) by [the finite recursion (9)](Yin_C_F0788_v1.md#recursion) and (5).
Their diagonal blocks vanish on every noisy layer.
Thus \(\mathcal T_{\beta,l}^+=C_\rho^+ A_k F^+_{ab}\) is constant in \(l\) by the choice of substitution.
The separated forms and the single inverse \(d_l^{-1}\) in (5) suffice for the channel computation.
For example one can clear by \(d_l\) before separating the bounded scalar entries of \(J_1\widehat G'\) from the common channel coefficients.
For values at a chosen level we may simply take the finite vector of actual minus entries in (5).

On any one active copy use [the diagonal span argument](Yin_C_F0775_v1.md#span) for the initial term.
Explicitly, the \(C_\rho\) may include a list giving every terminal on that copy at the anchor, by taking a full set of normalized words followed by the inverse blocks there and using the identity action of \(e\) on this layer.
The common kernel of the \(N_{k,ol}F_{l,ab}\) on this copy is zero.
Indeed the joint noise kernel vanishes and the blocks of the inverse have joint kernel zero.
It follows by row span that the initial products span every terminal on this copy.
At zero shifts the spanning estimates are uniform by compactness, including the unit phase factors in the second orientation.
The small shifts preserve that bound.
The diagonal products are exactly unchanged by the two corrections.
This proves the claimed separate spanning property without a joint selection of coefficients on inequivalent copies.

Finally the initial term is a paired path from the output at \(l\) to the input at \(o\).
For each pure term of the correction, the first marker calculation above gives an original paired prefix ending with that marker, followed by individual minus factors at the marker's input.
In the sum of (5) use the polynomial entry bounds on the auxiliary list and the bounded norm of \(J_1\).
In particular all sites needed at the first marker belong to \(D_0\).
The at most \(n\) summands over \(i\) can be combined on the fixed lists of initial row indices, marker indices and individual matrix products of the pure expansions.
All terms on a common such list have a common channel factor, with scalar sums of polynomial size.
Equivalently one can keep polynomially many summands for a linear reading and absorb their count in its polynomial cost.
If bounded count is required, at a fixed pair of endpoints use maximum volume on this finite list of channel matrices.
A maximal independent selection of greatest volume gives coefficients of modulus at most one for each discarded matrix and the number retained is bounded by the channel dimension.

For any further ordinary noise \(N_{j,lp}\) on the right, with \(p\in D_0\), the corrected product \(\mathcal T_{\beta,l}N_{j,lp}\) has a paired expression from input \(p\) to input \(o\) of polynomial cost.
Use the given paired crossing on the initial term.
On a pure term take the crossing to its actual terminal site, restoring the required factor \(h_j(l)\bar h_j(p)\) by a ratio of units.
The same reasoning allows individual continuation on that pure term before the last crossing.
The corresponding converted terms retain a pure marker.
These facts do not relocate a bare terminal ending with an inverse block.
All uses of formulas (3) and (5) in (B) were measurements of numerical matrices against the actual force at \(l\).

## Current assessment

[Selected decision](#decision-physical-terminals-reviewed)

## Assessment history

### Decision physical-terminals-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:55 |
| status | open |
| reason | The proposed readings recover the ordinary input map and isolate a numerical terminal at each nonconflicting sparse force. Independent verification is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Input and force readings](#statement) | Ordinary maps on the current mask, and force separation on available sparse supports for a prescribed level. |
| argument | [Ordinary map](#argument) | Construction of the extra term on the silent complement and its bounded and polynomial expansions. |
| argument | [Force identity](#force) | Full weighted matrix witness with the auxiliary residuals and the physical equation. |
| argument | [Removal of the other terms](#projection) | Left contraction followed by projection, including intermediate and exterior input terms. |
| argument | [Separated sites](#separation) | Common contraction, threshold dependence and explicit terminal formula. |
| argument | [Products](#paths) | Uniform diagonal span on each copy and endpoint requirement on a subsequent crossing. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations and the rational operator question. |
| dependency | [the restored physical costs](Yin_C_F0792_v1.md#statement) | Two constructions and the precise scalar observation and omission qualifications. |
| dependency | [finite silent correction](Yin_C_F0788_v1.md#statement) | Numerical and physical data, including the last row weights. |
| dependency | [the weighted limits](Yin_C_F0788_v1.md#weights) | Anchor choice on common sets and limits of the weighted expressions. |
| dependency | [the preliminary column estimates](Yin_C_F0791_v1.md#statement) | Permissible prefixes, pure companions, regular root versions and solutions. |
| dependency | [the adjusted input map](Yin_C_F0779_v1.md#statement) | Conditions and consequences for a correction supported on the silent complement. |
| dependency | [reference maps on the noisy corner](Yin_C_F0767_v1.md#statement) | Original anchor maps with local inverse and left support of the input terminals. |
| dependency | [the anchor terminal identity (4)](Yin_C_F0788_v1.md#substitution) | Anchor expansion and new local substitution with constant plus component. |
| dependency | [the direct lists (7)](Yin_C_F0788_v1.md#profiles) | Full predicted coefficients and original measurements. |
| dependency | [the successive bounds on their column energies](Yin_C_F0788_v1.md#limit) | Bounded profiles, formal expansions and column estimates for unmeasured scalar entries. |
| dependency | [initial row basis](Yin_C_F0791_v1.md#pure) | Row interpolation retaining the original paired channel factors. |
| dependency | [the first marker calculation](Yin_C_F0791_v1.md#first) | Compensated first marker in the auxiliary numerical expansions. |
| dependency | [the subsequent pure expansions](Yin_C_F0791_v1.md#later) | Continuation and extension of the marker expansions with polynomial cost. |
| dependency | [the individual conversion after a marker](Yin_C_F0779_v1.md#pure) | Path conversion for the final noise crossing and individual right factor. |
| dependency | [restoration of the stable basis](Yin_C_F0792_v1.md#stable) | Stable power estimates for every retained input. |
| dependency | [the observation on the adjusted map](Yin_C_F0779_v1.md#observation) | Subtraction on the noisy input projection. |
| dependency | [the physical change (4)](Yin_C_F0792_v1.md#fresh) | Use of the auxiliary residual in the actual equation at every retained input. |
| dependency | [the simultaneous matrix bounds (2)–(3)](Yin_C_F0782_v1.md#statement) | Old matrix seminorm, bounded left matrix witness and Hilbert–Schmidt comparison. |
| dependency | [the weighted identities (11) and (12)](Yin_C_F0788_v1.md#equation) | All original noise terms and the sign of the recovered sparse coefficient. |
| dependency | [exterior column images](Yin_C_F0792_v1.md#exterior) | Prescribed exterior spaces and integrated bounds at marked exterior inputs. |
| dependency | [translation count](Yin_C_F0792_v1.md#translations) | Dimensions of all common translations, including force and intermediate axes. |
| dependency | [the contraction (47)](Yin_C_F0765_v1.md#regularizer) | Common positive contraction on the adjoint rows. |
| dependency | [the small support estimate](Yin_C_F0765_v1.md#supports) | Bounded conflicts and lower estimate on a sum of nonconflicting rows. |
| dependency | [the parameter order](Yin_C_F0792_v1.md#order) | Separation of small fixed losses from an increased sparse support width. |
| dependency | [the finite recursion (9)](Yin_C_F0788_v1.md#recursion) | End factor of all corrections and the zero diagonal on noisy copies. |
| dependency | [the diagonal span argument](Yin_C_F0775_v1.md#span) | Row span under the joint kernel condition on each active copy. |

### Decision physical-terminals-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:02 |
| status | proved |
| reason | The independent review verifies the correction and its separate stable reading in (A), the contraction before the projection and nonconflicting separation in (B), and the terminal spans and endpoint restrictions. The sparse reading remains a numerical assertion on the sampled member at a prescribed level. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Input and force readings](#statement) | Ordinary maps on the current mask, and force separation on available sparse supports for a prescribed level. |
| argument | [Ordinary map](#argument) | Construction of the extra term on the silent complement and its bounded and polynomial expansions. |
| argument | [Force identity](#force) | Full weighted matrix witness with the auxiliary residuals and the physical equation. |
| argument | [Removal of the other terms](#projection) | Left contraction followed by projection, including intermediate and exterior input terms. |
| argument | [Separated sites](#separation) | Common contraction, threshold dependence and explicit terminal formula. |
| argument | [Products](#paths) | Uniform diagonal span on each copy and endpoint requirement on a subsequent crossing. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluations and the rational operator question. |
| dependency | [the restored physical costs](Yin_C_F0792_v1.md#statement) | Two constructions and the precise scalar observation and omission qualifications. |
| dependency | [finite silent correction](Yin_C_F0788_v1.md#statement) | Numerical and physical data, including the last row weights. |
| dependency | [the weighted limits](Yin_C_F0788_v1.md#weights) | Anchor choice on common sets and limits of the weighted expressions. |
| dependency | [the preliminary column estimates](Yin_C_F0791_v1.md#statement) | Permissible prefixes, pure companions, regular root versions and solutions. |
| dependency | [the adjusted input map](Yin_C_F0779_v1.md#statement) | Conditions and consequences for a correction supported on the silent complement. |
| dependency | [reference maps on the noisy corner](Yin_C_F0767_v1.md#statement) | Original anchor maps with local inverse and left support of the input terminals. |
| dependency | [the anchor terminal identity (4)](Yin_C_F0788_v1.md#substitution) | Anchor expansion and new local substitution with constant plus component. |
| dependency | [the direct lists (7)](Yin_C_F0788_v1.md#profiles) | Full predicted coefficients and original measurements. |
| dependency | [the successive bounds on their column energies](Yin_C_F0788_v1.md#limit) | Bounded profiles, formal expansions and column estimates for unmeasured scalar entries. |
| dependency | [initial row basis](Yin_C_F0791_v1.md#pure) | Row interpolation retaining the original paired channel factors. |
| dependency | [the first marker calculation](Yin_C_F0791_v1.md#first) | Compensated first marker in the auxiliary numerical expansions. |
| dependency | [the subsequent pure expansions](Yin_C_F0791_v1.md#later) | Continuation and extension of the marker expansions with polynomial cost. |
| dependency | [the individual conversion after a marker](Yin_C_F0779_v1.md#pure) | Path conversion for the final noise crossing and individual right factor. |
| dependency | [restoration of the stable basis](Yin_C_F0792_v1.md#stable) | Stable power estimates for every retained input. |
| dependency | [the observation on the adjusted map](Yin_C_F0779_v1.md#observation) | Subtraction on the noisy input projection. |
| dependency | [the physical change (4)](Yin_C_F0792_v1.md#fresh) | Use of the auxiliary residual in the actual equation at every retained input. |
| dependency | [the simultaneous matrix bounds (2)–(3)](Yin_C_F0782_v1.md#statement) | Old matrix seminorm, bounded left matrix witness and Hilbert–Schmidt comparison. |
| dependency | [the weighted identities (11) and (12)](Yin_C_F0788_v1.md#equation) | All original noise terms and the sign of the recovered sparse coefficient. |
| dependency | [exterior column images](Yin_C_F0792_v1.md#exterior) | Prescribed exterior spaces and integrated bounds at marked exterior inputs. |
| dependency | [translation count](Yin_C_F0792_v1.md#translations) | Dimensions of all common translations, including force and intermediate axes. |
| dependency | [the contraction (47)](Yin_C_F0765_v1.md#regularizer) | Common positive contraction on the adjoint rows. |
| dependency | [the small support estimate](Yin_C_F0765_v1.md#supports) | Bounded conflicts and lower estimate on a sum of nonconflicting rows. |
| dependency | [the parameter order](Yin_C_F0792_v1.md#order) | Separation of small fixed losses from an increased sparse support width. |
| dependency | [the finite recursion (9)](Yin_C_F0788_v1.md#recursion) | End factor of all corrections and the zero diagonal on noisy copies. |
| dependency | [the diagonal span argument](Yin_C_F0775_v1.md#span) | Row span under the joint kernel condition on each active copy. |
| review | [Independent review](../audits/reviews/Yin_R_F0797_v1.md#finding) | Independent review of the adjusted input map and the separated numerical sparse terminal. |
