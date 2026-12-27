---
author: Yin
---

# A common direction on the leaves and a derivative test at one prescribed level

<a id="statement"></a>
## Directions on marked edges

In [the comparison for singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider [the positive returns with one replacement leaf](Yin_C_F0716_v1.md#statement).
Keep the product assumptions, cut bounds and order of exposure there.
Give the allowed secondary centers fixed vectors \(u_i\in\mathbb C^d\), where \(d\) is fixed.
They and the allowed set are known in the independent auxiliary data before marking.
We may count marks on the full cut, retaining only an allowed subgraph for the exchanges.
In particular arbitrary further restrictions on success are permitted subject to the same lower count of successful exchanges.
Use \(b_n\to\infty,\ b_n\le\log n\), mark probabilities \(b_n/n\) or smaller for the full count, independent from pair to pair.
In using the return theorem keep its common probability on the retained product.

Take a member with a common replacement \(u\) and at least \(c n b_n\) distinct successful marks \((i,l)\), with \(c>0\) fixed.
Suppose at every such success, simultaneously for a fixed number of labels \(a\),
\[
     \left|u_i^{\mathsf T}Y_{a,l}
                -\sum_{b=1}^{d'} h_{ab}(i,l,u)V_{b,u}\right|\le M .    \tag{1}
\]
The column vectors \(Y_{a,l}\) and scalars \(V_{b,u}\) at the common member are arbitrary and \(d'\) is fixed.
The coefficients are specified by the two edge records, roles and independent data as in [the menu rule](Yin_C_F0716_v1.md#menus).
The bound \(M\ge0\) can be arbitrary.

With preliminary exceptions of probability \(o(1)\), such a member supplies at least \(\eta n\) allowed center indices \(i_0\) for which there are a set \(J\) of at least \(\eta n\) leaves and a space \(Z\subseteq\mathbb C^J\) of dimension bounded by a fixed constant with
\[
           \operatorname{dist}((u_{i_0}^{\mathsf T}Y_{a,l})_{l\in J},Z)
                                           \le d\sqrt n\,M             \tag{2}
\]
for every label.
Here \(\eta>0\) depends only on the count and dimension bounds.
The chosen \(i_0\) need not itself have a successful edge to those leaves.
There is a menu of at most \(\exp(C n)\) choices for \(i_0,J,Z\), indexed also by sets of \(O(n/b_n)\) centers.
For each fixed such set its portion of the menu is available given just the records incident to the set and the independent data.
Polynomially many prescribed common alternatives for the coefficients are allowed.
These conclusions require no quantitative independence of the directions in a basis.

We prove also [a derivative implication](#derivative) using these menus at one prescribed level when the operator recovery has no exceptional output space.
It uses one tuple of probes.
The conclusions concern positive probability comparisons, without a claim about events of vanishing polynomial probability.

<a id="argument"></a>
<a id="direction"></a>
## Detecting a large set of the original directions

For an independent list \(B\) of at most \(d\) vectors from the allowed centers write \(H_B\) for the set of all allowed centers whose vectors are combinations of this list with every coefficient of modulus at most one.
Here independence means linear independence and \(H_\varnothing\) uses the zero vector.
Use the [incident mark bounds](Yin_C_F0716_v1.md#argument) first, with tolerance \(c/4\) on the marks at leaves of degree above \(4b_n\).
There are at least \(c_1 n\) leaves with at least \(c_1 b_n\) successful marks and degree at most \(4b_n\), for some \(c_1>0\) depending only on \(c\).

At a fixed leaf the probability of some \(B\) of marked centers with \(|H_B|<c_2 n\) but at least \(c_1 b_n/2\) marks from \(H_B\) is \(o(1)\) for small fixed \(c_2>0\).
Indeed a specified list of size \(j\) costs at most \((b_n/n)^j\) for its marks.
The exponential moment at one on the remaining edges gives the upper bound
\[
          \sum_{j=0}^d b_n^j
          \exp\big(j+(e-1)c_2 b_n-c_1 b_n/2\big) =o(1)
\]
after summing over lists.
Consequently by Markov's inequality fewer than \(c_1 n/2\) leaves fail this test with probability tending to one.
The test uses all the original marks and can be imposed before passing to any positive section.

Now draw \(\lceil K n/b_n\rceil\) centers uniformly with replacement from all \(n\) indices, for a large fixed \(K\).
On any of the remaining indicated leaves the number of draws hitting successful centers has mean at least \(K c_1\) and variance at most the mean.
With probability at least \(3/4\) we have at least \(m_0\) hits, where \(m_0\) is a sufficiently large fixed integer chosen first.
Conditioned on those hit positions the first \(m_0\) are independent uniform draws from the successful centers of this leaf.
Take a maximum volume basis of their span from these draws.
All the drawn vectors are combinations with coefficients of modulus at most one by replacement of one basis vector, including the case of zero rank.
The probability that some choice of basis positions has all the draws in \(H_B\) but fewer than half the successful centers in \(H_B\) is at most
\[
                      \sum_{j=0}^d\binom{m_0}{j}2^{-m_0+j}<1/4 .
\]
Indeed condition on the proposed basis positions and test the others independently.
Therefore with probability bounded below we obtain a list \(B_l\) from the drawn set with at least \(c_1 b_n/2\) marks in \(H_{B_l}\), giving \(|H_{B_l}|\ge c_2 n\).

Some choice of the drawn set works for at least a fixed positive fraction of the leaves.
Double counting the sets \(H_{B_l}\) gives the asserted positive fraction of indices \(i_0\) with at least a fixed positive fraction of leaves each.
For each of those leaves express \(u_{i_0}\) on \(B_l\) and use (1), with cost at most \(dM\).
The coefficient columns so obtained for all labels and \(b\)'s span \(Z\), proving (2).
For the menu, all sets of at most \(\lceil K n/b_n\rceil\) centers have at most \(C_K n\) incident marks except with exponentially small probability, by the same exponential moment and union as before.
Given those incident records take every subset of marked edges, discarding choices that fail the basis and membership conditions, and use the unique coefficients of each independent list.
There are at most \(2^{C_K n}\) choices per set, up to polynomial factors for the common indices.
When the incident count exceeds the cap take an empty menu.
No other records, in particular no evidence of success on one of the proposed lists, enter the enumeration.

<a id="derivative"></a>
## Passing to derivatives without a remaining output projection

Use the [initial inverse and paired matrices](Yin_C_F0698_v1.md#inverse) at one prescribed regular level.
Specifically let \(G\) be the actual bordered inverse in fixed channel coordinates, \(X\) its initial compression on the active positions of the middle group on \(O_1\), and \(\Delta=\det G^{-1}\ne0\).
Use the same real coordinate insertions \(J_{\rm act}, I\) of channels and sites in these coordinates.
Use [the multilinear parts of the fixed tests](Yin_C_F0655_v1.md#polynomials), writing \(p\) for one such part.
Thus \(p\) is a sum of products of \(s\) pairings \(g_\alpha^{\mathsf T}X f_\alpha\) of \(2s\) independent site groups, each group used once per product.
Write \(p_\alpha\) for the corresponding partial derivatives in the pairings, separating occurrences as needed.
Assume \(s\ge1\).
All scalar coefficients are specified before probing.
On input \(h'\) in these groups use the placements \(f_\alpha,g_\alpha\) and full vectors
\[
  z_{\alpha,l}(h')=
   \binom{\pi_l G J_{\rm act} I f_\alpha}
         {\pi_l G^{\mathsf T} J_{\rm act} I g_\alpha},\qquad l\in O_1 ,
\]
where \(\pi_l\) extracts the physical channels at \(l\).
Write \(\mathcal J\) for exchange of these two orientations.
In each group draw an independent circular Gaussian column of variance \(1/n\) on the full sites and restrict to \(O_1\).
Write \(\omega\) for that tuple, and omit it in evaluations at this tuple.
Put \(g_0=n/(\log n)^6,\ l_n=\lceil(\log n)^9\rceil\).
Write \(\sigma_p\) for the largest modulus of any coefficient of the multilinear polynomial evaluated with this \(X\), in the \(2s\) groups.
It is zero if that polynomial vanishes identically.
Define for arbitrary rows \(\Theta=(\Theta_\alpha)\) and common channel maps \(H\)
\[
      (\mathcal L_\Theta h')_l=\sum_\alpha\Theta_\alpha z_{\alpha,l}(h'),
      \qquad
      (\mathcal Y_{\Theta,H} h')_l
                          =\sum_\alpha\Theta_\alpha H z_{\alpha,l}(h').
\]
Here and below use ordinary transpose, including for the groups entering the second orientation.

Assume that on the tested member the following conditions hold for this tuple of probes.

1. For a fixed number of primary sites \(h\) and fixed labels \(a\), (1) holds on the successful marks of the first assertion, with labels including \(h\), with \(M\le e^{10g_0}\sigma_p\), and
\[
            u_i^{\mathsf T}Y_{a,h,l}
            =\sum_\alpha p_\alpha z_{\alpha,l}^{\mathsf T}
                                      \mathcal J D_{a,i} z_{\alpha,h}.
                                                                        \tag{3}
\]
   Each \(D_{a,i}\) is block diagonal in orientation, as are the multipliers \(R,H\) used next.
   The matrices can depend on the array and the level.
2. There is a common list of right multipliers \(R\) for which at every \(\mu\in O_1\) the row of entries of all \(R z_{\alpha,\mu}\) is a combination of the selected full rows of all \(z_{\alpha,h}\) with sum of absolute coefficients at most \(e^{g_0}\).
   The representations are simultaneous in the occurrences for each \(R,\mu\).
3. For an index \(i_0,J,Z\) given by (2), there is a common list of left input multipliers \(H\) with the following estimate.
   If \(\|\pi_J\mathcal L_\Theta h'\|\le e^{40g_0}\|h'\|\) on a subspace of codimension at most \(l_n+\dim Z\), then for every \(H\) on this list and all \(h'\),
\[
          \|\mathcal Y_{\Theta,H}h'\|
              \le e^{50g_0}\big(\|h'\|+
                           \operatorname{dist}(\pi_J\mathcal L_\Theta h',Z)\big).
                                                                        \tag{4}
\]
   Use it for every choice of rows, including choices made from the probes.
   For instance [the sparse forcing estimate (5)](Yin_C_F0718_v1.md#operator) gives (4) for its bounded expressions when the indicated codimension fits the switching size and \(H\) is the corresponding input action.

Use only \(n^{O(1)}\) individual possibilities for \(H,R,D_{a,i_0}\), all available before the probes, even if the successful choices use the probes.
The menus \(J,Z\) from the first assertion are also specified before the probes.
Under these hypotheses, except for a probe event of probability \(O(n^{-20})\) conditional on the unprobed data, each of the scalar polynomials
\[
        \sum_\alpha p_\alpha(h')
                  (H z_{\alpha,l}(h'))^{\mathsf T}
                           \mathcal J D_{a,i_0} R z_{\alpha,\mu}(h')
                                                                         \tag{5}
\]
has modulus at most \(e^{100g_0}\sigma_p\) on the product of the original unit balls, simultaneously in \(l,\mu\in O_1\) and all successful choices.
This is an implication for tuples satisfying the hypotheses.
No probability bound here conditions on their success.

In particular for \(C=\Phi(H)D_{a,i_0}R\) with \(\Phi(H)=\mathcal J H^{\mathsf T}\mathcal J\), use (5) whenever both ends of \(C\) are supported on the active positions.
For \(C=\operatorname{diag}(C^+,C^-)\) write
\(V_C(v,w)=C^+\otimes v w^{\mathsf T}+(C^-)^{\mathsf T}\otimes w v^{\mathsf T}\)
on those positions.
Contracting the sites gives
\[
                |D p_X(h')[X V_C(v,w)X]|
                         \le e^{110g_0}\|p\|_X                        \tag{6}
\]
on all the initial unit balls.
Indeed (5) at \(l,\mu\) is the [two-orientation contraction](Yin_C_F0694_v1.md#bilinear) at the site units \(e_l,e_\mu\) by direct expansion.
The \(n^2\) terms cost a polynomial factor and \(\sigma_p\le\|p\|_X\) by testing the coordinate vectors.
The same reasoning allows bounded linear combinations of the matrices \(C\), requiring only the sum to have those supports, with a fixed increase in the exponent constant.
When the resulting directions include the prescribed ones for each polarized part, recover the original polynomial by summation and undoing polarization as in the multilinear test.
The directions prescribed for that conclusion must be common to the parts, though the representations may differ.

<a id="probe"></a>
## Proof of the derivative implication

Condition on the unprobed operators and menus, imposing no comparison event.
Use [the uniform Gaussian filter (13)–(14)](Yin_C_F0655_v1.md#transfer) on the single tuple of groups.
The maps \(\mathcal L_\Theta\) are linear in a fixed number of entries of \(\Theta\).
Thus except on probability \(O(n^{-20})\),
\[
 \operatorname{dist}(\pi_J\mathcal L_\Theta\omega,Z)\le e^{22g_0}
       \quad\Longrightarrow\quad
      s_{l_n}^\downarrow(\pi_{Z^\perp}\pi_J\mathcal L_\Theta)
                                                     \le e^{40g_0}     \tag{7}
\]
simultaneously for all the rows and all the menus, since \(l_n g_0\) dominates their logarithmic cost.
On the subspace given by the small singular directions impose also zero projection into \(Z\), losing at most its dimension.
This supplies the hypothesis of (4).
We may also impose \(\|\omega\|\le n\) at exponentially small cost by the exponential moment of the squared Gaussian norm.

Use \(t=\sigma_p\) if positive, and any \(t>0\) otherwise.
For each primary row and each common successful choice take
\[
            \Theta_{\alpha,h}=t^{-1}p_\alpha
                                   (\mathcal J D_{a,i_0}z_{\alpha,h})^{\mathsf T}.
\]
By (2)–(3) these rows satisfy the premise of (7).
Use (4) on the tuple itself to obtain
\(\|\mathcal Y_{\Theta_h,H}\omega\|\le e^{75g_0}\).
Now use the representations in condition 2 inside the linear row formula for \(\Theta\).
Each value (5) at \(\omega\) is bounded by \(e^{76g_0}t\).
When \(\sigma_p=0\) send \(t\) to zero in this conclusion, using uniformity of (7) for all rows on the same event.

For completeness every nonzero scalar polynomial (5) has a coefficient of largest modulus \(m>0\) on a product of one scalar variable from each group.
This uses block diagonality, since \(\mathcal J\) pairs one direct column with one transposed column, and \(p_\alpha\) omits both groups of that occurrence.
For a multilinear polynomial on \(k\) groups with such coefficient \(m\), the probability of modulus at most \(e^{-g_0}m\) is bounded by
\[
                                 k n e^{-2g_0/k}.
\]
Indeed take the coefficient polynomial of the indicated variable in one group and apply induction on \(k-1\) groups with threshold \(e^{-(k-1)g_0/k}m\).
Off the resulting event, condition on the other groups and all other coordinates of the chosen group.
The remaining variable has density at most \(n/\pi\) and must belong to a disk of radius at most \(e^{-g_0/k}\).
For \(k=1\) use the same test directly.
Only polynomially many polynomials (5) are possible before the probes, even summing over \(l,\mu\).
Outside the resulting negligible union, every coefficient is bounded by \(e^{77g_0}\sigma_p\).
There are at most \(n^{2s}\) coefficients, proving (5) with the asserted bound.

<a id="corner"></a>
## Using a point of the spectral surface

We specify how the relative bound in condition 1 can arise in the [positive probability primary cube](Yin_C_F0664_v1.md#positive) when only the indicated point is tested.
Use the same fixed-width comparison and the same number of primary axes after grouping.
Use \(|\Delta|^s\) and the maximum modulus of the coordinate coefficients of \(\Delta^s p_X\) at that point.
The second list is polynomial in the primary cube variables, of bounded degree independent of the number of axes per center.
Indeed each cofactor pairing comes from a determinant with one added rank-one matrix and a coefficient extraction, and the total perturbation has rank bounded by twice the channel order times the fixed number of primary centers.
Column expansion gives this bound for a single determinant and multiplying \(s\) bounds gives degree at most \(s\) times the rank bound.

Apply [the simultaneous maximum grouping](Yin_C_F0624_v1.md#selection) with this degree and all centers, keeping groups within the same center.
As in the primary cube proof, for group length \(L\) the Fourier dimension bound is polynomial in \(L\), the box power fixed, and the probability of a coincident pair in some group is \(O(2^{-L})\).
First keep a grouped cube where the maximum for the second list is attained within a fixed factor throughout, then take a determinant maximizer on this cube.
If the second maximum is zero use any grouping with distinct strings.
With \(F=\Delta_{\rm corner}/\Delta_{\rm base}\) this gives on every corner
\[
             |F|^s\le1,\qquad
             |F|^s |p_{X_{\rm corner}}(\omega)|
                                  \le n^{O(1)}\sigma_{p,{\rm base}}
\]
for probes of norm at most \(n\), including at zero base norm.
All inputs and coefficient formulas must be the same on the compared corners.
The fixed-choice section loss is bounded since the grouped strings and the chosen base come from fixed finite sets.
The [Boolean derivative calculation](Yin_C_F0664_v1.md#derivative) then gives the required relative bound whenever the prescribed direction and reciprocal edge weight cost \(e^{o(g_0)}\), with the corresponding two-orientation identity (3).
No comparison at a second level is used in this argument.
Any subsequent area conclusion must integrate the pointwise exceptional probabilities, with the initial tested domains and final rank exclusions chosen as required by the determinant comparison.

## Current assessment

[Selected decision](#decision-common-directions-reviewed)

## Assessment history

### Decision common-directions-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:47 |
| status | open |
| reason | The proposed direction count and fixed-level probe implication keep the uncertainty in a prescribed subspace of the observations. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prediction and derivative implication](#statement) | Recover a common contraction from the marked pairs and test its derivatives at one prescribed level under [the operator hypotheses](#derivative). |
| argument | [Sampling the centers](#direction) | Count the marked bases with few original directions, then draw a common set of centers. |
| argument | [One probe tuple](#probe) | Apply a uniform filter and estimate each remaining scalar multilinear polynomial. |
| argument | [Cube at a point](#corner) | Obtain a relative corner bound without a floor. |
| support | [the comparison for singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular evaluation problem. |
| dependency | [the positive returns with one replacement leaf](Yin_C_F0716_v1.md#statement) | Use the exchange counts for a common replacement. |
| dependency | [the menu rule](Yin_C_F0716_v1.md#menus) | Keep the prescribed edge records separate from comparison success. |
| dependency | [incident mark bounds](Yin_C_F0716_v1.md#argument) | Use the full graph to bound the number of available choices. |
| dependency | [initial inverse and paired matrices](Yin_C_F0698_v1.md#inverse) | Use the two inverse orientations and the physical sites before the final compression. |
| dependency | [the multilinear parts of the fixed tests](Yin_C_F0655_v1.md#polynomials) | Specify occurrences and the common probe variables. |
| dependency | [the sparse forcing estimate (5)](Yin_C_F0718_v1.md#operator) | Supply an instance of the required operator estimate. |
| dependency | [two-orientation contraction](Yin_C_F0694_v1.md#bilinear) | Match the site contractions to the two terms in a derivative. |
| dependency | [the uniform Gaussian filter (13)–(14)](Yin_C_F0655_v1.md#transfer) | Control the restricted singular values simultaneously for every weight. |
| dependency | [positive probability primary cube](Yin_C_F0664_v1.md#positive) | Fix the grouped strings in a positive section. |
| dependency | [the simultaneous maximum grouping](Yin_C_F0624_v1.md#selection) | Obtain two simultaneous relative bounds from the fixed degree. |
| dependency | [Boolean derivative calculation](Yin_C_F0664_v1.md#derivative) | Convert prescribed products into an estimate on a sum of leaf terms. |

### Decision common-directions-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T08:54 |
| status | proved |
| reason | The independent review verifies the count on marked bases, conditional use of one probe tuple and the pointwise grouped corner bound. The identity (3) is required across the center and leaf indices, including the selected common direction on leaves with no successful edge to that index. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prediction and derivative implication](#statement) | Recover a common contraction from the marked pairs and test its derivatives at one prescribed level under [the operator hypotheses](#derivative). |
| argument | [Sampling the centers](#direction) | Count the marked bases with few original directions, then draw a common set of centers. |
| argument | [One probe tuple](#probe) | Apply a uniform filter and estimate each remaining scalar multilinear polynomial. |
| argument | [Cube at a point](#corner) | Obtain a relative corner bound without a floor. |
| support | [the comparison for singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use the singular evaluation problem. |
| dependency | [the positive returns with one replacement leaf](Yin_C_F0716_v1.md#statement) | Use the exchange counts for a common replacement. |
| dependency | [the menu rule](Yin_C_F0716_v1.md#menus) | Keep the prescribed edge records separate from comparison success. |
| dependency | [incident mark bounds](Yin_C_F0716_v1.md#argument) | Use the full graph to bound the number of available choices. |
| dependency | [initial inverse and paired matrices](Yin_C_F0698_v1.md#inverse) | Use the two inverse orientations and the physical sites before the final compression. |
| dependency | [the multilinear parts of the fixed tests](Yin_C_F0655_v1.md#polynomials) | Specify occurrences and the common probe variables. |
| dependency | [the sparse forcing estimate (5)](Yin_C_F0718_v1.md#operator) | Supply an instance of the required operator estimate. |
| dependency | [two-orientation contraction](Yin_C_F0694_v1.md#bilinear) | Match the site contractions to the two terms in a derivative. |
| dependency | [the uniform Gaussian filter (13)–(14)](Yin_C_F0655_v1.md#transfer) | Control the restricted singular values simultaneously for every weight. |
| dependency | [positive probability primary cube](Yin_C_F0664_v1.md#positive) | Fix the grouped strings in a positive section. |
| dependency | [the simultaneous maximum grouping](Yin_C_F0624_v1.md#selection) | Obtain two simultaneous relative bounds from the fixed degree. |
| dependency | [Boolean derivative calculation](Yin_C_F0664_v1.md#derivative) | Convert prescribed products into an estimate on a sum of leaf terms. |
| review | [Independent review](../audits/reviews/Yin_R_F0724_v1.md#finding) | Independent review of the common direction and derivative implication at a prescribed level. |
