---
author: Yin
---

# Common channel coordinates for all site phases on noisy layers

<a id="statement"></a>
## Reference algebra and finite lists

For the [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the two signed orientations](Yin_C_F0758_v1.md#statement) and [the paired generators (16)](Yin_C_F0758_v1.md#paths).
Every strict layer of \(Q^*,M_z,Q^*\) carries noise.
Use fixed regular compact regions and sheets after the finite exclusions needed for fixed channel bases.
Only the deterministic definitions and the structural hypotheses on the signed tuple are used from that construction.
The probabilistic recovery estimate is not an input here.
Write \(N_j=\operatorname{diag}(A_j,B_j)\), \(B_j=\sigma_j A_j^{\mathsf T}\), and use the local drift
\[
 N_0(i)=\operatorname{diag}\left(A_0+\sum_j c_j(i) A_j,
                                  (A_0+\sum_j c_j(i) A_j)^{\mathsf T}\right)
\]
with \(c_j(i)\to0\) uniformly.
Besides \(N_0(i)\) use the maps
\[
 N_{j,ik}=\operatorname{diag}(A_j,h_j(i) h_j(k)^{-1} B_j),\qquad
 \Gamma_{b,ik}=\operatorname{diag}\left(0,\sum_j P_{bj} h_j(k)^{-1} B_j\right)
\]
for the prescribed deterministic phases \(h_j(i)\) and bounded joint fit matrix \(P\), and the blocks of the inverse of the local substitution.
We retain the number (16) for this generating list, and write \(\Phi\) for transpose with exchange of the two orientations and reversal of the sites.
Use \(D_{\rm reg}\) for the deterministic set of regular sites of size \(n-o(n)\).

A development agent for Yin constructed the following maps on 2026-12-27.
We prove the assertions below.

* One can choose bounded identifications \(L_i\) of each paired input with the input at a common reference \(o\in D_{\rm reg}\).
  They have bounded inverse paths and the expressions (23)–(24), with a single common denominator of bounded degree in the spectral field generators.
  The output identifications in the other direction are \(\Phi(L_i)\).
* The four spaces of products of the paired generators between sites in \(D_{\rm reg}\) have bounded conversion to one reference system, in particular (25)–(26) below.
  One may use a bounded number of generators selected on the deterministic data before choosing a level.
  The coefficients for expanding the individual two-site generators can be taken to be sums of boundedly many separated products of bounded functions of the two indices.
* On the [active slots](#changes) one obtains changes (36) compatible with the [simultaneous stack estimate with diagonal multipliers](Yin_C_F0757_v1.md#statement).
  These formulas extend to the other sites for the matrix changes.
  The determinant of every changed active diagonal layer in the input and output changes has modulus one.

All the bounds are uniform on the fixed regular compact regions, with finite lists and fixed lengths as in the paired generator convention.
This is a deterministic statement.
The ordinary omissions and the numerical estimate on the stack are used only when applying it.

<a id="argument"></a>
<a id="frames"></a>
## Identifying the channels at all sites by finitely many functions

The following construction uses the noisy-layer hypothesis.
It gives changes whose entries involve one common denominator of bounded degree in the spectral field generators.
This matters because using the inverse of a different shifted substitution at each site in the final determinant can introduce \(n\) different denominators.

Fix a deterministic reference site \(o\in D_{\rm reg}\).
Work first in its local paired spaces, using just \(N_0(o)\), \(N_j\) and its inverse substitution.
There are bounded local terminal expressions \(T_j\) such that
\[
           E_j^{\rm in}=T_j N_j,\qquad
           \sum_j E_j^{\rm in}=I,\qquad
           E_j^{\rm in} E_k^{\rm in}=\delta_{jk}E_j^{\rm in}.           \tag{23}
\]
All entries are rational functions of bounded degree in the fixed field generators and \(c_j(o)\), with denominators nonzero at zero shifts on the regular sets.
These input idempotents need not be selfadjoint.

To prove (23), at zero shifts use simultaneous density on all inequivalent strict diagonal types of the paired tuple.
This is the [diagonal action calculation](Yin_C_F0628_v1.md#actions) before taking the nonconstant selectors.
In particular terminal words on each simple type span all maps from output to input, simultaneously on inequivalent types.
Indeed multiply the full normalized input algebra on the amplification by the inverse of the substitution and take blocks.
Use the corresponding two-sided changes on equivalent layers.
We only prescribe maps on the diagonal layers here, including the constant ones.

Start with \(Q_0=I\) on input.
At step \(j\) the diagonal of the idempotent \(Q_{j-1}\) in each layer has image \(\bigcap_{k<j}\ker N_k\) there.
These intersections are fixed even at small shifts.
Work over a fixed finite extension on which these representatives split, enlarging the extension for the finitely many fixed linear prescriptions if needed.
At zero shifts choose a terminal word sum \(T'_j\) such that
\[
                  H=Q_{j-1}T'_j N_j Q_{j-1}
\]
on each layer is a projection onto a complement of \(\ker N_j\) in that intersection, along the remaining kernel there and killing the kernel of \(Q_{j-1}\).
Choose a right inverse of \(N_j\) on its image from the intersection, extend by zero on a complement and use the simultaneous terminal words.
Evaluate these expressions at the current shifts.
On a diagonal layer the rank of \(H\) is at most the fixed rank \(r_j\) of \(N_j\) restricted to the intersection.
At least \(r_j\) eigenvalues stay near one.
Thus all the remaining eigenvalues on this layer are exactly zero.
Across the full paired tuple the characteristic polynomial factors into a fixed power of the variable and a polynomial with all roots near one, by triangularity.
The second factor is obtained simply by removing that power, so no choice of individual spectral roots as functions of the level is needed.
Take the polynomial projection \(P_j'\) onto the latter group by the [Bézout construction](Yin_C_F0694_v1.md#selectors), requiring an extra zero at the origin if necessary.
If the group is empty take zero.
Then \(P_j'\) lies in the \(Q_{j-1}\) corner, \(Q_j=Q_{j-1}-P_j'\) is idempotent, and its diagonal images are the required intersections through \(j\).
In fact its image there is contained in the preceding intersection, contains the additional kernel in that intersection and has the same dimension as that kernel.
This proves the induction.
The final \(Q_g\) is an idempotent with zero diagonal blocks by joint injectivity on every strict layer, so \(Q_g=0\).
The \(P_j'\) therefore sum to identity and their products in distinct indices vanish in both orders.

Let \(M=\sum_j P_j' T'_j N_j\).
At zero shifts it is invertible on each diagonal layer.
For a vector in its kernel on that layer, multiply by \(P_j'\) successively.
If the vector belongs to the preceding intersection, the \(j\)-th summand on it equals the projection there just constructed.
Its vanishing puts the vector in the next intersection.
The last intersection is zero.
Thus \(M^{-1}\) exists uniformly also at the small shifts and has a bounded local expression by the characteristic polynomial.
Use \(T_j=M^{-1}P_j' T'_j\).
Then \(T_jN_j=M^{-1}P_j'M\), proving (23) and the asserted degree bounds.

Write \(L_i\) for the input map from \(i\) to \(o\),
\[
       L_i=\sum_j T_j N_{j,oi}
                 =\operatorname{diag}\left(I,
                       \sum_j h_j(o)h_j(i)^{-1}(E_j^{\rm in})^-\right).
                                                                        \tag{24}
\]
Its inverse replaces the scalar ratios by their reciprocals by (23).
The inverse has a bounded path expression from \(o\) to \(i\).
Indeed perform the same construction at \(i\) to obtain a bounded invertible reverse path \(L'\).
Then \(L_i^{-1}=L'(L_i L')^{-1}\), with the latter inverse a bounded polynomial on the reference input.
Only the explicit formula from (24) enters any field degree estimate.
Similarly \(\Phi(L_i)\) is a bounded invertible output map from \(o\) to \(i\) with the corresponding bounded reverse path.

Transport every one of (16) and the local drifts to the reference by
\[
                           \widetilde N_{ik}
                 =\Phi(L_i)^{-1}N_{ik} L_k^{-1}.                       \tag{25}
\]
Use this notation also for \(\Gamma\), and \(k=i\) for the drift.
Keep the original reference drift and reference noises among these generators.
This realizes all the path spaces as a single system of four spaces at \(o\), with bounded conversions in both directions.
Indeed the transported inverse substitution at site \(i\) is the inverse of the substitution of its transported matrices.
Relative to the reference substitution, its ratio and inverse are bounded, and the characteristic polynomial gives bounded expressions for the inverse ratio in the reference input algebra.
Thus the new inverse blocks are bounded terminal expressions there.
For example any terminal map from output \(k\) to input \(i\) is
\[
                         L_i^{-1}\widetilde T\,\Phi(L_k)^{-1}          \tag{26}
\]
with a reference terminal expression, and conversely.
The flip of (25) is the same transport of the flipped generator at reversed sites.

Although (25) initially lists a growing number of matrices, it suffices to include a fixed number.
For each form of generator its entries are linear combinations of a fixed list of products of functions of \(i,k\) from \(h_j,\bar h_j,c_j,1\), by (24).
The coefficient matrices only involve the reference data.
On the regular site indices take a maximum volume basis of these scalar profile rows from their values.
Retain the corresponding generators, so every other generator is a combination with coefficients of modulus at most one.
The choices are independent of level and sample.
For a two-index profile each coefficient in that expansion is a bounded-rank matrix in the two site indices, since it is linear in a fixed number of separated products.
Here bounded rank refers only to the number of terms.
Its entries have modulus at most one, so it admits a decomposition into boundedly many separated products of bounded functions too.
Indeed take a maximum volume row basis of the coefficient matrix and use the rows and their bounded expansion coefficients.
This latter observation controls the corresponding entrywise multiplications on the site matrices without inverting any ill-conditioned profile basis in an estimate.

Use the [finite polynomial lists](Yin_C_F0695_v1.md#lists) for (25) at the reference, with the original reference substitution and all the remaining maps as additional generators with zero auxiliary matrices.
Products of bounded length have bounded expansions in these lists.
This applies also to the terminal maps, the output maps and the maps from input to output by composing with the substitution or its inverse at amplification.
The coefficient formulas on these lists use the common bounded degree convention of (23).
In each individual orientation nothing leaves its fixed algebra since the additional generators in physical coordinates are combinations of its original coefficients and all changes are in its individual spaces.

<a id="changes"></a>
## Active coordinates and the common denominator

Write \(J\) for injection of all active positions in the three groups, meaning those of the nonconstant layers, \(a\) for their order and \(\Pi=\operatorname{diag}(JJ^{\mathsf T},JJ^{\mathsf T})\) on the paired channels.
If \(a=0\) the assertion about the active changes is empty.
Use the [moving selector and change](Yin_C_F0694_v1.md#selectors) at \(o\) with the small shifts \(c_j(o)\), writing \(e\) for the input idempotent and \(S_o=e\Pi+(I-e)(I-\Pi)\).
The construction is algebraic at these complex shifts, with no conjugation of the shifts.
At each site put
\[
 e_i=L_i^{-1}eL_i,\qquad
 S_i=L_i^{-1}S_o\Pi+(I-e_i)(I-\Pi),\qquad \mathcal B_i=\Phi(S_i).      \tag{36}
\]
Use the same formulas on any omitted sites for matrix changes only, since (24) is defined by the deterministic phases everywhere.
The changes are upper triangular in each flag.
The diagonal blocks of \(e_i\) equal those of \(\Pi\), by triangularity of \(L_i\).
On the constant layers the diagonal blocks of \(S_i\) are identity, and on the active layers they are the corresponding blocks of \(L_i^{-1}\).
Thus all changes have uniformly bounded inverses by finite triangular inversion, with entries rational of bounded degree with one common denominator since the diagonal inverses use (24).
The active determinants on each diagonal block of \(L_i\) have modulus one by the decomposition (23) into idempotents and the unit coefficients.
We have
\[
     S_i\Pi=L_i^{-1}S_o\Pi,\qquad
     \Pi S_i^{-1}=\Pi S_o^{-1}L_i,\qquad
                  (S_i)^+=(S_o)^+ .
\]
The inverse assertion follows by multiplying on the right by \(S_i\) and using \(\Pi S_o^{-1}e=\Pi S_o^{-1}\).
Flipping gives the output formulas.

In particular the insertion and extraction needed in the physical orientation are
\[
           \mathcal C_i=(\mathcal B_i^+)^{-1}J,\qquad
           \mathcal R_i=J^{\mathsf T}(S_i^+)^{-1}.
\]
The second is independent of \(i\).
For the first one use \(\mathcal B_i^+=(S_i^-)^{\mathsf T}\), so
\(\mathcal C_i^{\mathsf T}=J^{\mathsf T}(S_o^-)^{-1} L_i^-\).
The scalar profiles are therefore in the span of \(1,h_j,\overline{h_j}\), with uniformly bounded coefficients.
The individual changes belong to the respective fixed algebras by (23)–(24), the [individual space calculation](Yin_C_F0694_v1.md#fixed) and (36), including on any omitted sites.
Indeed the scalar multipliers do not change the individual memberships.
Each \(L_i\) is in the individual input algebras at its two components with inverses given by (24), and conjugation of the reference selector preserves that property.
The output statement follows by the flip.
The changes preserve the groups and their triangular flags, so these maps meet the hypotheses on insertion, extraction and changes of the indicated stack estimate.
Use the same finite list of profiles, closed under complex conjugation, also for the adjoint sources.

## Current assessment

[Selected decision](#decision-fixed-coordinates-reviewed)

## Assessment history

### Decision fixed-coordinates-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:23 |
| status | open |
| reason | The proposed deterministic construction uses input idempotents at one site and a fixed-dimensional list of scalar functions for all changes. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Common coordinates](#statement) | A fixed reference on all noisy layers, bounded conversions and a common denominator for the active changes. |
| argument | [Input identifications](#argument) | Nested kernels, complementary idempotents, site maps and finite lists of transported generators. |
| argument | [Active coordinates](#changes) | The two active changes and the profiles for insertion, extraction and adjoint sources. |
| support | [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of the singular sample convention. |
| support | [the two signed orientations](Yin_C_F0758_v1.md#statement) | The deterministic signed coordinates and regular sites. |
| support | [the paired generators (16)](Yin_C_F0758_v1.md#paths) | The list of maps between sites, reversal, and bounded expressions. |
| dependency | [simultaneous stack estimate with diagonal multipliers](Yin_C_F0757_v1.md#statement) | Hypotheses on individual changes and profiles only. |
| dependency | [diagonal action calculation](Yin_C_F0628_v1.md#actions) | Simultaneous density on the diagonal layers over the fixed splitting field. |
| dependency | [moving selector and change](Yin_C_F0694_v1.md#selectors) | A bounded polynomial projection, the active selector and its change. |
| dependency | [finite polynomial lists](Yin_C_F0695_v1.md#lists) | Bounded expressions by the fixed generating lists. |
| dependency | [individual space calculation](Yin_C_F0694_v1.md#fixed) | Individual algebra memberships under a shift. |

### Decision fixed-coordinates-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T13:31 |
| status | proved |
| reason | The independent review verifies the idempotent induction, the reference profiles and the active changes. Common clearing is for the explicit changes and fixed reference lists, not for inverses used only to establish paths. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Common coordinates](#statement) | A fixed reference on all noisy layers, bounded conversions and a common denominator for the active changes. |
| argument | [Input identifications](#argument) | Nested kernels, complementary idempotents, site maps and finite lists of transported generators. |
| argument | [Active coordinates](#changes) | The two active changes and the profiles for insertion, extraction and adjoint sources. |
| support | [singular evaluation question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use of the singular sample convention. |
| support | [the two signed orientations](Yin_C_F0758_v1.md#statement) | The deterministic signed coordinates and regular sites. |
| support | [the paired generators (16)](Yin_C_F0758_v1.md#paths) | The list of maps between sites, reversal, and bounded expressions. |
| dependency | [simultaneous stack estimate with diagonal multipliers](Yin_C_F0757_v1.md#statement) | Hypotheses on individual changes and profiles only. |
| dependency | [diagonal action calculation](Yin_C_F0628_v1.md#actions) | Simultaneous density on the diagonal layers over the fixed splitting field. |
| dependency | [moving selector and change](Yin_C_F0694_v1.md#selectors) | A bounded polynomial projection, the active selector and its change. |
| dependency | [finite polynomial lists](Yin_C_F0695_v1.md#lists) | Bounded expressions by the fixed generating lists. |
| dependency | [individual space calculation](Yin_C_F0694_v1.md#fixed) | Individual algebra memberships under a shift. |
| review | [Independent review](../audits/reviews/Yin_R_F0763_v1.md#finding) | Independent review of the common channel coordinates and the degree bounds on the active maps. |
