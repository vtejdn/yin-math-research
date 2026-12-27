---
author: Yin
---

# Response prescriptions with overlapping corrections on exceptional pairs

<a id="statement"></a>
## Assumptions and conclusion

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the physical and sparse readings](Yin_C_F0775_v1.md#statement).
In particular all strict flags are allowed.
Except on a deterministic set \(\mathcal E\) of \(o(n^2)\) unordered pairs there are the prescribed site ratios
\[
              \sigma_j (W_j)_{li}=h_j(i)\bar h_j(l)(W_j)_{il} .
\]
Use the original Hermitian letters with arbitrary permitted distributions on the exceptional pairs, (L-off), (D-trunc), and a prescribed regular level on the indicated sheets.
Write \(d=m+3q\) for the physical order and \(d_*=2d^2\).
Use \(A_j,B_j=\sigma_j A_j^{\mathsf T}\), the two orientations \(A(W),B(Z)\), \(Z_j=\sigma_j W_j^{\mathsf T}\), \(N_0(i)\), the crossings \(N_{k,ir},\Gamma_{\alpha,ir}\) and local inverse blocks \(F_{i,ab}\) as there.
The repeated scalar shifts are denoted by \(c_k(i)\), with \(V_k=W_k^\circ-C_k\) on the site side, distinguished from the site spaces below.
We continue to write \(h=(\log n)^3\).

Use [the sparse product experiment](Yin_C_F0773_v2.md#statement) for the primary and secondary changes, both in a fixed letter \(j\) active on at least one layer and outside \(\mathcal E\).
A primary center \(h_*\) and \(b\) axes of signed changes are as in [the grouped response test](Yin_C_F0769_v1.md#response).
The union of their leaf supports is bounded, lies in the available sparse sites and has no conflicts for the [sparse projection](Yin_C_F0775_v1.md#force).
These supports are disjoint between axes of the same center.
Use both site orders, so a change \(d_l\) at leaf \(l\) in the row at \(h_*\) has magnitude at least \(1/(3n)\) and the two scalar drives multiplying identity at the leaf are
\[
                      \bar d_l,\qquad \sigma_j d_l .
\]
Their ratio is \(h_j(l)/h_j(h_*)\).
Use the actual transverse bordered inverse at the alternative and its ordinary transpose in the corresponding fixed channel coordinates.
On each axis this gives two \(d\)-square response matrices at each site.
Write \(X_i\) for their \(d_*\)-by-\(b\) matrix after vectorizing both on each axis, with the same ordering for other matrix pairs below.
These are full solutions with the specified sparse forces and the independent unmasked border lists.

A primary packet on every changed axis will be required to represent one common leaf \(\lambda\), with bounded coefficients, for the following fixed-dimensional vector at its leaf \(l\).
\[
           \Big( (\mathcal T_l^+, h_j(l)\mathcal T_l^-)
                         :\ \mathcal T_l\ \text{in (15)}\Big).          \tag{1}
\]
Here (15) is [the corrected terminal list](Yin_C_F0775_v1.md#span).
Use the entire list in common order including the terminal and auxiliary indices.
The vector is prescribed before the remaining marks at the chosen level.
The representation uses only a bounded number of its entries from the packet.
When there are several primary centers require the same represented leaf across centers.
The [primary sampling](Yin_C_F0773_v2.md#primary) allows these requirements with arbitrary fixed accuracy on the fraction of unrepresented leaves in the common pool.

Take arbitrary common homogeneous equations on the axes and a bounded number of axis deletions, with total row count at most \(c_0\).
At a secondary center \(i\) allow also the two homogeneous matrix equations at its two secondary leaves in [the two-leaf comparison](Yin_C_F0631_v1.md#changes).
It suffices that these are homogeneous combinations of rows of \(X_l,X_u\) at the assigned leaves \(l,u\).
Use
\[
                          b\ge 3d_*+c_0+1 .                           \tag{2}
\]
Take the width before the packet length, using the fixed rank bounds on the changes.
On each target list below the sought prescription is
\[
                         X_i y=v_i^{\rm new},\qquad
                                 \|y\|\le e^{C h},                    \tag{3}
\]
with \(y\in\mathbb C^b\) satisfying those homogeneous equations.
Each target is tested separately.

For any small prescribed loss of possible secondary centers the following assertions hold with probability tending to one.
The [targets constructed below](#columns) are determined before the remaining fair bits, allowing dependence on the common primary choices.
They are [bounded paired paths with a scalar on the second component](#path), perturbing the indicated paths by \(o(1)\) in norm.
For those indices the assertion (3) holds except on an arbitrarily small prescribed fraction of the allowed sites when using no extra leaves.
With the two extra leaves, the average of failures in the [reverse distribution](Yin_C_F0773_v2.md#primary) is below an arbitrarily small prescribed tolerance.
This assertion is for the member at its original law, simultaneously for the fixed-width choices of primary supports, the finite lists of target indices, and all common homogeneous rows.
Only the prescribed reverse distribution of leaf choices is used.
The bound is for nonconflicting triples in the additional site spaces specified below.
Boundedly many conflicting center-leaf pairs per site may be forbidden before selecting the graph.
The extra loss from conflicts between the two leaves is \(O(1/b_n)\) in that reverse distribution, where \(b_n\to\infty\) is the sampling degree, distinct from the fixed axis width \(b\).
The permitted loss of possible centers can precede this arbitrarily small reverse tolerance.
This order is essential when the reverse tolerance is only fixed after a positive section has been obtained.

<a id="argument"></a>
<a id="columns"></a>
## Correction columns before the fair bits

Take \(D_0\) and the anchor \(o\) from the physical reading.
Use [the paired defect (1) and the small approximation (2)](Yin_C_F0775_v1.md#defect) in that result.
Write the two by their site entries as
\[
         \mathcal D_{ir}=\mathcal D^0_{ir}+\mathcal L_{ir},\qquad
         \mathcal D^0_{ir}=\sum_\alpha (\widetilde Y_\alpha)_{ir}
                                                \Gamma_{\alpha,ir}.
\]
Both terms have zero plus component.
The scalar site matrices in the original differences and their approximation are prescribed on the old data, independently of the remaining marks.
The first term on the right has operator norm \(o(1)\), its displayed matrices \(\widetilde Y_\alpha\) have bounded norm and support on \(D_0\) in both indices, and the sum of ranks of the site matrices in the remainder is at most \(C'\zeta n+o(n)\).
Here \(\zeta\) can be arbitrarily small when making the preparation for the physical reading, with \(C'\) independent of that choice.
All ranks in the following construction are charged on the site coordinates.

Use any fixed terminal index in (1), a crossing color \(k>0\), a local inverse block and an input action \(P\) at the anchor from the [bounded reference lists](Yin_C_F0767_v1.md#lists).
Use also the full reference input expressions before projecting on the active corner, with their left and right noisy selectors if desired.
For \(r\in D_0\) form
\[
             K_{r\lambda}=F_{r,ab}N_{k,ro}P\mathcal T_\lambda,\qquad
             v_r=\left(K_{r\lambda}^+,
                              \frac{h_j(\lambda)}{h_j(h_*)}K_{r\lambda}^-
                    \right).
                                                                    \tag{4}
\]
Put \(v_r=0\) elsewhere.
In (4) the auxiliary indices \(a,b\) on a block are independent of the width notation in (2).
It suffices to retain the finite list indices for which at least one \(K_{r\lambda}\) has a nonzero diagonal block on an active layer for some \(r\in D_0\).
The reason for this restriction is to ensure nonempty direction tests in the interpolation.

Fix one auxiliary index \(a_0\) and let
\[
           \mathcal B_{ir}=\delta_{ir}v_r-
                 F_{i,a_0a_0}\mathcal D^0_{ir} v_r,\qquad
           \mathcal B:\mathbb C^n\longrightarrow(\mathbb C^{d_*})^n. \tag{5}
\]
A matrix pair in this formula is viewed as a vector in \(\mathbb C^{d_*}\).
The products before vectorization are ordinary channel products.
The norm of the operator in (5) is bounded by the fixed channel bounds and the norm of \(\mathcal D^0\).
Its rows outside \(D_0\) are zero.

<a id="loss"></a>
## Paying the rank error before the reverse tolerance

The span of the functions of \(r\) needed for \(v_r\) is contained in the span of a fixed number of prescribed lists \(d_t(r)\), independent of the primary leaf \(\lambda\), the primary center and the width.
Indeed take the entries of \(F_{r,ab}\) times \(1,h_k(r)\) on \(D_0\), extended by zero.
They can depend on the prescribed level here.
The common channel multipliers in (4) do not require new lists of site functions.
Write \(\mathcal L\) as a fixed sum of scalar matrices \(L_\nu\) on sites times common channel matrices.
Take the fixed subspace
\[
             \mathcal M=\bigcap_{\nu,t}
                       \ker(L_\nu\operatorname{diag}(d_t)).
\]
One may also require the scalar vector to vanish off \(D_0\).
The codimension is at most \(C''\zeta n+o(n)\).
For \(s\in\mathcal M\) the site column \(v_r s_r\) is killed by \(\mathcal L\).
We will not impose the full codimension cost of \(\mathcal M\) on a later small fraction of failed centers.

At each \(i\) take the span \(V_i\) of the row \(e_i^{\mathsf T}\) and all the rows in \(r\) of the form
\[
                 (\widetilde Y_\alpha)_{ir}\bar h_k(r)d_t(r)
\]
for the fixed profile lists.
They contain the rows of \(\mathcal B_i\), the \(i\)-th output block in (5), and their dimension is at most a fixed \(s_0\).
Use [the contraction on the row spaces](Yin_C_F0765_v1.md#regularizer) on their restrictions to \(\mathcal M\) first, extending the resulting contraction \(R\) by zero on \(\mathcal M^\perp\).
Explicitly, one can take these restricted spaces in the full \(n\)-space as \(V_i\pi_{\mathcal M}\) and perform the minimization there within \(\mathcal M\).
In that proof the sum of input row dimensions is at most \(s_0 n\), so for \(L>2s_0\)
\[
 \operatorname{Tr}(I-R^2)\le\operatorname{codim}\mathcal M+2s_0 n/L,
 \qquad
             \sum_i P_i\preceq L I,\qquad P_i=\pi_{V_i R}.            \tag{6}
\]
As usual the projection acts on the adjoint columns of the row space.
This is also valid for an oblique relation among the original row generators.
Keep the centers \(i\in D_0\) with \((R^2)_{ii}\ge1/2\) and forbid distinct pairs with \(\|P_iP_l\|>1/8\).
The trace bound allows any prescribed positive fractional loss of centers by choosing \(L\) large and \(\zeta\) small in advance.
The [support estimate](Yin_C_F0765_v1.md#supports) gives at most \(64s_0 L\) conflicting partners per site.
The target at a retained center is
\[
                    v_i^{\rm new}=\frac{\mathcal B_i R^2 e_i}{(R^2)_{ii}} .
                                                                      \tag{7}
\]
This choice uses no remaining bit other than the specified primary choices selecting the index and the common channel coefficients in (4).
The same spaces work at all the indicated primary choices.
All support conflicts and eligible center sets are fixed before the two products used for changes.

<a id="path"></a>
## The paired path in the response

Write \(\kappa=h_j(\lambda)/h_j(h_*)\).
In (7) the target is precisely \((K_{i\lambda}^{\rm new,+},\kappa K_{i\lambda}^{\rm new,-})\) with
\[
  K_{i\lambda}^{\rm new}
      =K_{i\lambda}
        -F_{i,a_0a_0}\sum_{r,\alpha}
        \frac{(R^2)_{ri}}{(R^2)_{ii}}(\widetilde Y_\alpha)_{ir}
                                      \Gamma_{\alpha,ir} K_{r\lambda}.
                                                                      \tag{8}
\]
The second term has zero plus component.
It has norm \(o(1)\) since \(\|\mathcal D^0\|=o(1)\), \(\|R\|\le1\) and the \(K_{r\lambda}\)'s are bounded.
For each fixed \(\alpha\) the sum of absolute coefficients before expanding the paths is bounded uniformly, by Cauchy–Schwarz on the row of \(\widetilde Y_\alpha\) and the indicated column of \(R^2\).
A bounded number of paths suffices.
In the occurrence of \(r\), expand \(\Gamma_{\alpha,ir} F_{r,ab}N_{k,ro}\) on a maximum-volume basis of the scalar profile rows over \(D_0\).
The entries use only \(\bar h_k(r)\) and the finite \(d_t(r)\)'s and their fixed products.
Every row therefore has bounded expansion in a bounded list of actual such paths.
Thus (8) gives a bounded paired expression at the prescribed level and it is independent of \(h_*\) after removing \(\kappa\).
There is no assertion of a uniform degree clearing in the numerical coefficients of that expression.
The final direction list uses the fixed reference lists.

<a id="fresh"></a>
## Directions tested by the actual increments

We verify the [fresh direction count](Yin_C_F0683_v1.md#fresh) required to use linear combinations of the columns (5) as corrections on the old variables.
Use the [internal experiment on the two orientations](Yin_C_F0631_v1.md#fresh) on all letters.
There are \(o(n^2)\) failed positions in probability at its lower magnitude cutoff.
We may also discard \(\mathcal E\) for the fresh counts.
Thus except on \(o(n)\) rows each letter has \(|d_{il,k}|\ge1/(2n)\) and the prescribed signed ratio at all but \(o(n)\) columns.
These counts are imposed at the original law.

For a fixed receiving row \(i\) passing these requirements, and a row functional \((\lambda_+,\lambda_-)\) on the full stacks of the identity responses, suppose the absolute evaluations on the paired increment vectors
\[
                 (d_{il,v} A_v x_l,\ \sigma_v\bar d_{il,v} B_v y_l)
\]
are at most \(\theta/(2n)\) off a sufficiently small fixed fraction of columns for each \(v\).
On dividing by \(d_{il,v}\) these give the observation for \((\lambda_+ A_v,\lambda_- B_v)\) with root multiplier \(p_r=h_v(i)\bar h_v(r)\), error \(\sqrt n\,\theta\) and no prediction.
The common good set for these observations can miss as small a fixed fraction as required.
The receiver \(i\) need not itself lie in \(D_0\).
The ordinary equations of these stacks have sparse drives supported at the changed leaves, and the remaining unmasked border translations are allowed.

Apply (B) of the sparse comparison at each changed leaf \(l\) of each axis, separately for its corresponding part of the row.
Indeed all other axes have zero drive at that site.
Since the first scalar drive has magnitude at least \(1/(3n)\), the resulting bound at any \(r\in D_0\), for each bounded input path \(P_{ro}\), is
\[
       \left|\lambda_+ A_v (P_{ro}\mathcal T_l)^+
         + h_v(i)\bar h_v(r)\frac{h_j(l)}{h_j(h_*)}
                            \lambda_- B_v (P_{ro}\mathcal T_l)^-\right|
                                 \le\theta e^{C'h}.                  \tag{9}
\]
The notation on a matrix pair in (9) uses the row restricted to that axis and the same vectorization as (3).
Use the common representation in (1) on its packet to replace \(l\) by \(\lambda\).
This gives, on each axis, smallness on \(N_{v,ir} P_{ro}\mathcal T_\lambda\) with the second component scaled by \(\kappa\).
It includes a pure minus path with the same scaling, because the conclusion holds for every allowed bounded prefix.
No small angular coefficient or small singular value of the map on the axis has been divided out.

<a id="images"></a>
## Images of the allowed corrections

For brevity keep the fixed scalar \(\kappa\) on the minus components of every target below.
For \(r,s\in D_0\) the direction list on row \(i\) can be taken from
\[
 \begin{split}
        &N_{v,ir} K_{r\lambda},\\
        &N_{v,is} F_{s,uv'}\Gamma_{\alpha,sr} K_{r\lambda},\\
        &N_0(i)K_{i\lambda}\qquad(i\in D_0),
 \end{split}                                                         \tag{10}
\]
on each axis, over all letters \(v>0\), indices of the pure markers and inverse blocks in the second line.
The first two lines are bounded in (9) with \(\lambda\) in place of \(l\) by choosing their indicated prefixes.
For the third line use
\[
       N_0(i) F_{i,ab}=\delta_{ab} I-
                     \sum_{v,t}(U_v)_{at}N_v F_{i,tb}.
\]
Thus it uses first the crossing \(N_{k,io}\) with root \(o\) or an ordinary \(N_v=N_{v,ii}\) with root \(i\).
Both are allowed in (9) on those rows.
As in (8) choose a bounded list for (10) with bounded coefficient expansions by maximum volume on the scalar profiles of \(r,s\).
One can do this with fixed sites before testing the fresh entries, using the shifted inverse profiles and phases only.
The hypothesis after (4) makes the first line nonzero for at least one choice on each row.
In fact the layer on which \(K_{r\lambda}\) is nonzero has jointly injective noises on that diagonal, and changing the unit scalar on the minus part does not change this conclusion.

By contraposition, if a row has maximum absolute evaluation \(M_0>0\) on the bounded list, take \(\theta=M_0 e^{-C''h}\) with \(C''>C'\) sufficiently large in (9).
At least a fixed positive fraction of the fresh columns then have a coefficient with absolute evaluation at least \(M_0 e^{-C''h}/(2n)\).
All statements can be made with the common constants on the given compact sets.
The zero maximum requires no lower bound for testing differentiation in that row direction.
Thus the [common sample and stabilized spans](Yin_C_F0631_v1.md#pilot) for the actual fresh vectors contain the whole of (10) on every retained interpolation row by the annihilator test.
The directional part of the [adaptive table estimate](Yin_C_F0631_v1.md#tables) uses (10) at the indicated precision, with its derivative exponent a sufficiently large fixed multiple of \(h\) as in [the one-level correction](Yin_C_F0769_v1.md#correction).

We check the required effect in the physical equations of the correction \(u=\mathcal B s\), where \(s\in\mathcal M\).
In this calculation only, the column variable \(s\) is distinct from a site index.
Write \(v s\) for the site column \(v_r s_r\), and \(\mathcal F_0\) for the local block diagonal map with blocks \(F_{i,a_0a_0}\).
Thus
\[
                u=v s-\mathcal F_0\mathcal D^0 v s .
\]
In the physical pencil applied to \(v s\), the part from \(\mathcal L\) vanishes by construction.
The remaining terms on row \(i\) are the local drift on \(v_i s_i\), the ordinary terms \((V_k)_{ir} N_{k,ir} v_r s_r\) and \((\mathcal D^0 v s)_i\).
In this expression we use the minus scaling on (10) exactly once, as already included in \(v_r\).
For \(i\in D_0\) the drift on the negative correction is
\[
       -(\mathcal D^0 v s)_i+
          \sum_{k,t}(U_k)_{a_0t}N_k F_{i,ta_0}(\mathcal D^0 v s)_i .
\]
The two first discrepancy terms cancel.
The remaining sum uses the second line of (10) with \(s=i\) as site label.
Outside \(D_0\) both the local correction and \((\mathcal D^0 v s)_i\) vanish.
For the other terms on that correction, use the actual noise on a pure minus path.
For a source site \(r'\in D_0\), every multiple of \(B_k\) acting on the minus part alone agrees with the action of \(N_{k,ir'}\) on that pair up to a unit phase and the original scalar multiplier.
This is valid also at the exceptional positions.
In detail use the site matrix \(Z_k-\sigma_k\operatorname{diag}(c_k)\) on that component after extracting the local drift.
There is no need to annihilate the action of the rank discrepancy a second time.
All terms just described lie in the appropriate list spans with coefficients at most \(n^{C_3}\|s\|\), by the bounded profile expansions, second moments for the original off-diagonal entries and the finite numbers of summations.
Rows where the actual diagonal has been reassigned can be left out of the interpolation, at sublinear rank cost.
No positive fraction of rows outside \(D_0\) was discarded in this calculation.

For a correction vanishing on the fresh sites, its image on the old variables in the rectangle is therefore annihilated by all retained graph annihilators.
The rank estimate in the table argument uses the original physical operator in the old columns.
It does not replace that operator by a compressed system with the rank error in the count.
The construction of (6) is precisely what permits the number of failed centers to be tested at a much smaller fraction than the rank allowance in the preparation of \(\mathcal D^0\).

<a id="dual"></a>
## Independent scalar equations at disjoint triples

A development agent for Yin obtained the following method for correcting simultaneous equations at overlapping supports on 2026-12-27.
Apply the [dual row test](Yin_C_F0696_v1.md#correction) at a failure of (3).
Use a target cost \(e^{C_4 h}\), with \(C_4\) sufficiently large compared with the derivative exponent just chosen.
A zero target never fails.
For assigned leaves \(l,u\) of the tested center \(i\), on failure there are rows satisfying
\[
  \rho_i v_i^{\rm new}=1,\qquad
  \|\rho_i X_i+\alpha_i X_l+\beta_i X_u-t_i C_0\|
                                                     <e^{-C_4 h}.   \tag{11}
\]
Here \(C_0\) denotes the at most \(c_0\) common and deleted rows, padded by zeros if needed.
Indeed the minimal norm solution subject to those equations and the leaf constraints has the usual dual test on their common kernel.
Equivalently if every row evaluation on the target is bounded by the cost times its norm on the image of the allowed unit ball, separation gives a preimage in the ball of the stated cost.
On failure normalize that evaluation to one, then subtract its component in the homogeneous constraint row space.
The two additional terms are allowed arbitrary rows of the two leaf matrices, which suffices for the actual constraints.
In the test without extra leaves omit both terms.

Suppose a fixed positive fraction of centers have nonconflicting failed assignments with distinct sites across those triples.
We will obtain these assignments from the reverse law below.
Restrict to a common deletion pattern and a sufficiently small fixed positive fraction of the disjoint triples.
For \(M\) such triples form the rows
\[
              f_i=(\rho_i\mathcal B_i+
                         \alpha_i\mathcal B_l+\beta_i\mathcal B_u)R .
\]
The term \(\rho_i\mathcal B_i R\) has norm at least \(1/2\) by evaluation on \(R e_i\) and (7).
The angles of the three row spaces in (6) imply \(\|f_i\|\ge1/3\).
For a single site this follows without an angle test.
Divide (11) and the parameters on that row by \(\|f_i\|\) when using its homogeneous residual.
The residual has norm at most \(3e^{-C_4 h}\), with no separate bound on the row parameters.

Use the [disjoint triple estimate](Yin_C_F0765_v1.md#supports) with (6).
The matrix of the normalized rows has at least \(M/(4L)\) singular values at least \(1/\sqrt2\).
Select the fresh sample avoiding all the assigned sites, the drive supports and the sublinear initial omissions.
Here the fixed fraction of assigned sites can be chosen small compared with the qualifying column fraction, so those counts are retained.
Require \(\mathcal B R w\) to vanish on the fresh sites by at most \(d_*\lambda_1 n\) linear equations on \(w\), with fresh fraction at most \(\lambda_1\).
If needed remove any further \(o(n)\) exceptional inputs by the same restriction.
The codimension of \(\mathcal M\) has already been paid in (6).
For \(\lambda_1\) sufficiently small this leaves at least \(M/(8L)\) singular values of the specified size.
Take \(m'\) a fixed positive multiple of \(n\), rounded down below that count.
Choose \(m'\) normalized rows using the maximum-volume minor argument in the same estimate.
Their matrix on this restricted scalar space has a right inverse costing at most \(2n\).

Use that right inverse separately on each axis to make the selected \(m'b\) scalar residuals exactly zero by changes of the form \(\mathcal B R w\).
The input norm cost is at most \(6 n^{3/2} e^{-C_4 h}\) per axis.
These corrections may affect all the selected leaves and centers, whose contributions have already been included in \(f_i\).
By the calculation following (10) the complementary equations do not change and the projected residuals change only by admissible combinations of the derivative lists with coefficients within the required bounds.
At the exact point the selected \(m'b\) scalar equations have rank \(m'b\) on the kernel of all retained complementary equations in the old inputs, by the very same right inverse construction, holding all fresh sites and all row parameters fixed.

<a id="bilinear"></a>
## Counting the corrected rows

Use the [old equations and graph annihilators](Yin_C_F0631_v1.md#rank) of the row-dependent rectangle, keeping just the common good rows of the interpolation table.
Let \(k_0\) be the lower rank there in the old inputs.
It is the sum of their complementary row ranks up to the losses for the fresh sites, omitted columns and physical nullity.
Choose \(k_0\) independent equations at the witness, with at most exponentially many choices.
Together with the \(m'b\) corrected scalar equations they have Jacobian rank \(k_0+m'b\), already in the old input variables.
Only the selected \(m'\) triples require scalar parameters \(\rho_i,\alpha_i,\beta_i,t_i\), at most \(3d_*+c_0\) variables each.
The common rows \(C_0\) are a fixed number of further parameters.
There is no need to specify \(R\), the choice of a right inverse, or the \(\mathcal B\) coefficients as extra variables in this rank count.
The existence of the corrected equations with the stated rank and admissible errors is all that is imposed in the relaxed experiment.

The corrected equations are bilinear in the rows and the inputs, with the common rows held separately.
The old complementary equations are linear in the inputs and have graph coefficients using only the fixed common sample, the channel data and the known candidate records.
After the [common sample selection](Yin_C_F0631_v1.md#pilot) keep its finitely many columns separately in the fixed group.
Clear denominators there and use the fresh variables separately in the table polynomials as in [the original three monomial counts](Yin_C_F0626_v1.md#rank).
Clearing a nonzero denominator in an exact equation multiplies its differential by the same nonzero value on the zero set.
The main group degrees of the equations are at most two and the main group degrees of the evaluation polynomials are \(O(L_0 n)\) uniformly in the interpolation degree \(L_0\).
The other two groups have the bounds for the additional groups following that count, including after taking the products of the graph denominators.
One can first take the common sample out of the list of old inputs, losing only bounded rank, or count duplicate fixed parameters for it and retain the full old rank.

Apply [the common differential count (48)](Yin_C_F0765_v1.md#jacobian) to each fixed choice of supports, estimated ranks, pivots, selected equations and table data on this common good row set.
The logarithmic main cost is the old variable count less \(k_0\), further reduced by
\[
                      (b-3d_*-c_0)m'\ \ge\ m'
\]
in the coefficient of \(\log L_0\).
The original [weighted evaluation lower bound](Yin_C_F0696_v1.md#interpolation) is unchanged because the small projected corrections are on the same permitted lists and the complex powers still give the off-diagonal estimates.
The fixed positive saving \(m'/n\) precedes the choice of the interpolation degree, and the fresh fraction can be decreased after it.
This gives the same contradiction at any prescribed fixed exponential rate.
The sums of row ranks and the discarded good-row losses are exactly those of the original rank count because the new \(m'b\) equations were imposed on the kernel of **all** retained complementary equations before any table losses.

<a id="weights"></a>
## The reverse average and the order of the tests

Use [the incidence and weight bounds for the sparse choices](Yin_C_F0773_v2.md#primary) with the actual fair bits on the remaining eligible pairs.
Take the fixed good-row margins used there, or their indicated relaxations.
The conclusion may be imposed on any eligible cuts determined by the specified preparations.
Remove conflicting pairs for the center against its leaves.
The conflicts of the two leaves with each other cost \(O(1/b_n)\) in the average.
Suppose the mean probability of the indicated failures exceeds a fixed positive tolerance.
At that fixed member independently sample one reverse assignment per good center.
With probability bounded below we obtain a fixed positive fraction of nonconflicting failed triples with disjoint sites by the collision argument there.
All common homogeneous conditions are kept fixed on the draw.
The probability statement can therefore be tested by averaging over that many specified assignments and taking a union over the subset of centers.
In the test with no extra leaves use just that subset.

For each set of \(M\) centers and a fixed assignment, the product of reverse weights is at most \((C/b_n^2)^M\) times the indicators of initial selection on the \(2M\) distinct pairs.
Hold these \(2M\) records fixed before the interior interpolation, so none of their entries is on its fresh rectangle.
The conditional bound on existence of a witness with the indicated ranks and scalar corrections, given these records, has arbitrary fixed exponential rate by the preceding count.
Here it is important to use the following order.

1. Impose the ordinary preparations, first-power estimates, directional tests, nullity bounds and singular and norm estimates at their original marginal laws.
   Include the [sublinear physical nullity](Yin_C_F0626_v1.md#variables) and polynomial bound for entries on the retained rows.
   The numerical columns of the inverse on the alternative member supply a witness for the tests.
   Their initial probability of failing the preliminary estimates need only tend to zero.
2. In bounding the probability of the remaining failures, use the implication to the relaxed interpolation event of the preceding argument.
   For fixed assignments it retains the allowed old physical equations, the table conditions and the scalar equations with the required rank.
   It does not impose the successful selection of the omission, the estimates (A) or (B), or any restrictions on the unused support records as extra conditioning.
   If a bounded sparse support or one of its entry values is needed among old data, expose those boundedly many records as well, avoiding them in the fresh choice.
   Only polynomially many discrete choices of primary supports, changes of bounded width and their selected indices occur.
   The estimate is simultaneous over all the relevant bounded support sizes when their upper bounds have been fixed.
3. At this conditional step all unexposed upper laws outside \(\mathcal E\) are the original laws before taking sections, and the internal candidate construction can be used there with its original marginals.
   The exceptional pairs and diagonal data can be held fixed in the tests.
   They enter the old equations and the shift and correction lists, and may be skipped in the fresh counts, with \(o(n)\) candidate losses per row outside \(o(n)\) rows.
   The reported bound on support cost in (6) is imposed only at the witness.
   The coefficient matrices of the derivative lists after projecting onto the row graphs use fixed site data and a fixed number of channel entries from (4).
   In particular the entries of \(\mathcal T_\lambda\) can be kept as a bounded number of free parameters without knowing the omitted set that gave them.
   One may treat the common numerical matrices in \(P\) and its local factors in the same way.
   The finite expressions used for the directions in (10) can be taken from common profile bases independent of the fresh entries.
   With this convention the [conditional table argument](Yin_C_F0631_v1.md#tables) has exactly the required polynomial dependence on its variable groups.
   The correction columns and the contraction \(R\) serve only to verify the existence of exact independent equations at those points.

Thus we can multiply the exponential bound for the fixed tested choices by the probabilities of the \(2M\) preliminary selections and sum over at most \(n^{2M}\) assignments as in the sparse weight calculation.
The residual fixed exponential cost, including \(2^n\) possible subsets and the other selection counts, is covered by the prescribed rate.
If the subsets or cuts depend on the preparation, include all their possibilities at the subset cost as well.
The event of a large average has therefore vanishing probability, since at each offending member a fixed positive probability of the independent assignment draw would have produced the disjoint failures.
The argument without extra leaves needs no weights.
A common deletion pattern can always be retained on a positive fraction before the count by the fixed bound on the number of patterns.

First fix the loss target for possible centers and choose \(L,\zeta\) in (6) accordingly, with the smaller values of \(\zeta\) permitted by the terminal comparison.
The number of common homogeneous rows determines \(b\) in (2), and the number of primary packets and their lengths can then be fixed.
The projection threshold for sparse supports can be chosen after those bounds.
After the desired tolerance for reverse failures is given, take the missed fraction for applying (B) in (9) with this fixed stack width and use the fresh direction count.
Fix the small fraction of disjoint triples, then the smaller discarded interpolation tolerances and the positive rank saving in the old variables, then the degree and the small fresh fraction.
The constant \(C\) in (3) can be chosen after those steps.
The allowable cost is \(e^{C h}\) for each fixed choice of bounds.
All assertions use the actual law of the tested member.
The argument needs no concentration of a statistic of the sampled kernel across a change of state.

## Current assessment

[Selected decision](#decision-overlapping-response-reviewed)

## Assessment history

### Decision overlapping-response-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:46 |
| status | open |
| reason | The rank remainder is charged before the reverse tolerance by restricting the scalar correction columns. The proposed Jacobian count then controls overlapping leaf assignments. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescriptions](#statement) | Sparse exceptional pairs, adjusted targets, homogeneous restrictions, and the two-leaf average on the actual member. |
| argument | [Physical columns](#argument) | One common represented leaf, the list indices and the site coefficients in (5). |
| argument | [Initial restrictions](#loss) | Annihilating the rank remainder before choosing the contracted site spaces. |
| argument | [Perturbing the target](#path) | Bounded paired path and uniform small norm of its correction. |
| argument | [Drive estimates](#fresh) | The actual increments and all required sparse forces. |
| argument | [Correction images](#images) | The stabilized spans, true diagonal terms and the ordinary, drift and exceptional images of (5). |
| argument | [Row selection](#dual) | Disjoint triples, variable row parameters and independent exact equations. |
| argument | [Rank saving](#bilinear) | Restrictions of the evaluation polynomials, corrected ranks and order of degrees and tolerances. |
| argument | [Weighted average](#weights) | Conditional table tests, assignment sums and the preceding preliminary events. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the physical and sparse readings](Yin_C_F0775_v1.md#statement) | Ordinary sites and original physical force hypotheses including arbitrary silent layers. |
| dependency | [the sparse product experiment](Yin_C_F0773_v2.md#statement) | Two-stage experiment and conditional availability. |
| dependency | [the grouped response test](Yin_C_F0769_v1.md#response) | Physical drives, equivalent choices of ordering and response conventions. |
| dependency | [sparse projection](Yin_C_F0775_v1.md#force) | Admissible sparse supports before the changes. |
| dependency | [the corrected terminal list](Yin_C_F0775_v1.md#span) | Corrected paired terminal and separate spanning on active diagonal copies. |
| dependency | [the incidence and weight bounds for the sparse choices](Yin_C_F0773_v2.md#primary) | Common leaf, costs of two prescribed selections and disjoint triples. |
| dependency | [the two-leaf comparison](Yin_C_F0631_v1.md#changes) | Homogeneous response conditions at the two secondary leaves. |
| dependency | [the paired defect (1) and the small approximation (2)](Yin_C_F0775_v1.md#defect) | Rank part and bounded small-norm part of the actual difference. |
| dependency | [bounded reference lists](Yin_C_F0767_v1.md#lists) | Fixed lists at the reference after choosing the anchor. |
| dependency | [the contraction on the row spaces](Yin_C_F0765_v1.md#regularizer) | Projection sum on the kernel of the old loss map. |
| dependency | [disjoint triple estimate](Yin_C_F0765_v1.md#supports) | Angles, trace cost and a well-conditioned row selection after further restrictions. |
| dependency | [fresh direction count](Yin_C_F0683_v1.md#fresh) | The directional implication and the actual fresh span test. |
| dependency | [internal experiment on the two orientations](Yin_C_F0631_v1.md#fresh) | Internal selectors for the relevant two orientations. |
| dependency | [common sample selection](Yin_C_F0631_v1.md#pilot) | Common columns and the rank of the stabilized row span. |
| dependency | [conditional table argument](Yin_C_F0631_v1.md#tables) | Independent row test, derivative bounds and the fixed number of channel variables. |
| dependency | [the one-level correction](Yin_C_F0769_v1.md#correction) | Exponent scale at one level and complementary equations. |
| dependency | [dual row test](Yin_C_F0696_v1.md#correction) | Normalization of a dual witness to failure. |
| dependency | [old equations and graph annihilators](Yin_C_F0631_v1.md#rank) | Old variables and projected equations at the fresh rectangles. |
| dependency | [the original three monomial counts](Yin_C_F0626_v1.md#rank) | Degree counts in the three groups of variables. |
| dependency | [the common differential count (48)](Yin_C_F0765_v1.md#jacobian) | Common equation rank on the retained exact set and logarithmic count. |
| dependency | [weighted evaluation lower bound](Yin_C_F0696_v1.md#interpolation) | Lower bound at the corrected points for the table evaluations. |
| dependency | [sublinear physical nullity](Yin_C_F0626_v1.md#variables) | Sublinear nullity on the full physical tuple. |

### Decision overlapping-response-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T15:55 |
| status | proved |
| reason | Independent review verifies the physical correction, the common row restrictions, the simultaneous Jacobian saving and the reversed assignment average. I corrected the two occurrences of the row length in the count to d_* as checked in the review. I adopt the result with its original-law and common-constraint qualifications. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescriptions](#statement) | Sparse exceptional pairs, adjusted targets, homogeneous restrictions, and the two-leaf average on the actual member. |
| argument | [Physical columns](#argument) | One common represented leaf, the list indices and the site coefficients in (5). |
| argument | [Initial restrictions](#loss) | Annihilating the rank remainder before choosing the contracted site spaces. |
| argument | [Perturbing the target](#path) | Bounded paired path and uniform small norm of its correction. |
| argument | [Drive estimates](#fresh) | The actual increments and all required sparse forces. |
| argument | [Correction images](#images) | The stabilized spans, true diagonal terms and the ordinary, drift and exceptional images of (5). |
| argument | [Row selection](#dual) | Disjoint triples, variable row parameters and independent exact equations. |
| argument | [Rank saving](#bilinear) | Restrictions of the evaluation polynomials, corrected ranks and order of degrees and tolerances. |
| argument | [Weighted average](#weights) | Conditional table tests, assignment sums and the preceding preliminary events. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the physical and sparse readings](Yin_C_F0775_v1.md#statement) | Ordinary sites and original physical force hypotheses including arbitrary silent layers. |
| dependency | [the sparse product experiment](Yin_C_F0773_v2.md#statement) | Two-stage experiment and conditional availability. |
| dependency | [the grouped response test](Yin_C_F0769_v1.md#response) | Physical drives, equivalent choices of ordering and response conventions. |
| dependency | [sparse projection](Yin_C_F0775_v1.md#force) | Admissible sparse supports before the changes. |
| dependency | [the corrected terminal list](Yin_C_F0775_v1.md#span) | Corrected paired terminal and separate spanning on active diagonal copies. |
| dependency | [the incidence and weight bounds for the sparse choices](Yin_C_F0773_v2.md#primary) | Common leaf, costs of two prescribed selections and disjoint triples. |
| dependency | [the two-leaf comparison](Yin_C_F0631_v1.md#changes) | Homogeneous response conditions at the two secondary leaves. |
| dependency | [the paired defect (1) and the small approximation (2)](Yin_C_F0775_v1.md#defect) | Rank part and bounded small-norm part of the actual difference. |
| dependency | [bounded reference lists](Yin_C_F0767_v1.md#lists) | Fixed lists at the reference after choosing the anchor. |
| dependency | [the contraction on the row spaces](Yin_C_F0765_v1.md#regularizer) | Projection sum on the kernel of the old loss map. |
| dependency | [disjoint triple estimate](Yin_C_F0765_v1.md#supports) | Angles, trace cost and a well-conditioned row selection after further restrictions. |
| dependency | [fresh direction count](Yin_C_F0683_v1.md#fresh) | The directional implication and the actual fresh span test. |
| dependency | [internal experiment on the two orientations](Yin_C_F0631_v1.md#fresh) | Internal selectors for the relevant two orientations. |
| dependency | [common sample selection](Yin_C_F0631_v1.md#pilot) | Common columns and the rank of the stabilized row span. |
| dependency | [conditional table argument](Yin_C_F0631_v1.md#tables) | Independent row test, derivative bounds and the fixed number of channel variables. |
| dependency | [the one-level correction](Yin_C_F0769_v1.md#correction) | Exponent scale at one level and complementary equations. |
| dependency | [dual row test](Yin_C_F0696_v1.md#correction) | Normalization of a dual witness to failure. |
| dependency | [old equations and graph annihilators](Yin_C_F0631_v1.md#rank) | Old variables and projected equations at the fresh rectangles. |
| dependency | [the original three monomial counts](Yin_C_F0626_v1.md#rank) | Degree counts in the three groups of variables. |
| dependency | [the common differential count (48)](Yin_C_F0765_v1.md#jacobian) | Common equation rank on the retained exact set and logarithmic count. |
| dependency | [weighted evaluation lower bound](Yin_C_F0696_v1.md#interpolation) | Lower bound at the corrected points for the table evaluations. |
| dependency | [sublinear physical nullity](Yin_C_F0626_v1.md#variables) | Sublinear nullity on the full physical tuple. |
| review | [Independent review](../audits/reviews/Yin_R_F0780_v1.md#finding) | Independent review of the simultaneous response prescription with overlapping corrections. |
