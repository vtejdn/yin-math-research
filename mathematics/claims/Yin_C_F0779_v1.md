---
author: Yin
---

# Adjusting the input map on the silent complement

<a id="statement"></a>
## Reference maps with one additional triangular term

In [the singular evaluation problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the paired site data and reference maps](Yin_C_F0767_v1.md#statement).
Keep the same regular sets, anchor \(o\), noisy input idempotent \(e\), active idempotent \(a\le e\), numerical active projection \(\Pi\), and the transpose with exchange of orientations \(\Phi\).
We use the same numerical channel coordinates at all sites.
Write \(E=e^-\) for the second component at \(o\), and \(C=I-E\).
In a matrix product at a different site, \(E,C\) denote these same numerical matrices on the second input copy there.
They need not be orthogonal.
The diagonal blocks of \(E\) are identity on every noisy layer and zero on every silent one.

Write \(L_p:\mathscr X_p\to e\mathscr X_o\) and \(R_p:e\mathscr X_o\to\mathscr X_p\) for the unmodified maps, extended by \(e\) on the appropriate side, so that \(L_pR_p=e\).
We replace \(L_p\) by
\[
           L'_p=L_p+D_p,\qquad
                   D_p=(0,H_p),\qquad H_p=E H_p C.                 \tag{1}
\]
Suppose the following hold.

* Each \(D_p\) is uniformly bounded and in the individual input algebras on the two orientations, in particular preserving the given triangular flags.
* The entries have a common clearing of bounded degree in the fixed field generators, nonzero on the regular sets.
  As always a degree assertion includes the numerators after clearing.
  Their dependence on \(p\) lies in a fixed bounded-dimensional space of scalar site functions independent of level and sheet.
  The space may depend on the size.
* At every regular \(p\), \(D_p\) has an expression in the original paired paths from input \(p\) to input \(o\) with bounded lengths and counts and coefficients of modulus at most \(n^b\) for some fixed \(b\).
  This last assumption is needed only for the conversion to original paths.

Use the augmented path system with the \(D_p\) and their flips as additional generators, on regular sites.
The following conclusions hold.

1. The \(L'_p\) have uniformly bounded right inverses \(R'_p\) on \(e\), with bounded expressions in the augmented paths on regular sites.
   They give the same diagonal blocks as before for all the active changes and their inverses, and a common clearing of bounded degree.
2. The physical insertion and extraction have expansions with bounded common channel coefficients on a fixed number of level-independent scalar unit profiles.
   For deterministic prescribed profiles in the hypotheses on \(D_p\), and deterministic original \(h_j\), these satisfy [the multiplier hypotheses for the stack](Yin_C_F0757_v1.md#statement).
   This is a structural assertion at the level of the changes.
3. The four spaces of expressions at the active reference corners in the augmented system have finite generating lists with the same bounded expansion, flip, product, degree and separated center properties as [the original lists](Yin_C_F0767_v1.md#lists).
   Every bounded expression of any prescribed bounds in the augmented system has an expression on the original paths with polynomial coefficient cost at each regular level under the third hypothesis.
   That cost is used only for linear tests of the expressions.
   There is no polynomial loss in the bounds on the **augmented** lists or their expansions.

We also give a [sufficient condition for obtaining the reading with this change](#observation) and [a way to check the path requirement for pure terms](#pure).
No small norm of the correction, uniform conditioning of the site profiles or lower bound on their nonzero minors is required.

<a id="argument"></a>
## The finite inverse and the active changes

By (1) and the flag memberships \(D_p\) has zero diagonal on every layer.
Indeed either the left or the right projection vanishes there.
Thus \(D_p R_p=eD_p R_p e\) is strictly triangular on the two flags.
Let \(d\) be at least the number of layers in either one.
Use
\[
       W_p=e+\sum_{j=1}^{d-1}(-D_p R_p)^j,\qquad R'_p=R_p W_p.
\]
Then \((e+D_p R_p)W_p=e\) by nilpotence, so \(L'_p R'_p=e\).
The diagonal blocks of \(L'_p,R'_p\) agree with those of \(L_p,R_p\).
For \(a'_p=R'_p a L'_p,\ S^a=a\Pi+(I-a)(I-\Pi)\), take
\[
      S'_p=R'_p S^a\Pi+(I-a'_p)(I-\Pi),\qquad
                    \mathcal B'_p=\Phi(S'_p).
\]
Here \(a'_p\) is idempotent since \(L'_pR'_p=e\).
These changes have the same diagonal blocks as [the original active changes](Yin_C_F0767_v1.md#active), with identity on constant layers and determinant of modulus one on each diagonal layer.
They have bounded inverses by finite triangular inversion, with the original inverses on the diagonal blocks.
Alternatively \(S'_p-S_p\) is strictly triangular and so one can correct \(S_p^{-1}\) by another finite geometric sum.
This gives a common clearing of bounded degree for all these maps and their inverses, using the original clearing and that in (1).
All individual memberships persist under these operations.
As in the original calculation,
\[
                     \Pi (S'_p)^{-1}=\Pi(S^a)^{-1} L'_p,             \tag{2}
\]
since multiplication on the right by \(S'_p\) gives \(\Pi\).
Indeed \(L'_p R'_p S^a\Pi=S^a\Pi\), and \(L'_p(I-a'_p)=(I-a)L'_p\) is killed by \(\Pi(S^a)^{-1}\).
None of these identities claims that \(R'_p L'_p\) acts identically on the silent layers.

<a id="profiles"></a>
## Common scalar profiles

Take a maximum-volume basis of the rows of a matrix of scalar profiles spanning the specified space for (1), using its actual dimension.
If this dimension is zero use the empty list.
Every evaluation is a combination of the selected evaluations with coefficients of modulus at most one by the determinant replacement formula.
Consequently
\[
                         D_p=\sum_t d_t(p) D_{p_t}
\]
with \(|d_t(p)|\le1\) and bounded channel coefficients \(D_{p_t}\) having the common clearing.
These scalar coefficients are independent of level, and the indices can be chosen by the prescribed profiles alone.
The same is true with the appropriate flip.
By the original formula \(L_p=(e^+,\sum_j h_j(o)\bar h_j(p) E_j^-)\) and (2), only \(1,\bar h_j,d_t\) are needed for active extraction in both orientations.
The physical insertion is the transpose of the second extraction.
The first extraction is constant.
Each bounded scalar profile of modulus at most one is the average of two unit profiles.
Indeed write it as \(r u\) at each site with \(0\le r\le1,\ |u|=1\), taking \(u=1\) at zero, and use \(u(r\pm{\rm i}\sqrt{1-r^2})\).
Include the conjugates and the constant unit as well.
This gives the asserted multiplier form, with no change in level degrees.
An analogous finite scalar expansion of the full changes uses also the original fixed products of \(h,\bar h,c\) in [the explicit triangular inverse](Yin_C_F0767_v1.md#reverse), and bounded products of the enlarged list.
Thus level-independent range exclusions can use all of these products when required.

<a id="lists"></a>
## Bounded generation before converting to the original paths

For the additional input generators use the crossing endpoints \(p,o\) and for their flips the output endpoints \(o,p\), with the anchor occurrence fixed.
First reduce runs of the original local factors at each occurrence by [the finite polynomial lists](Yin_C_F0695_v1.md#lists).
Their number, dimension and uniform length bounds are unchanged.
If an intermediate site occurrence is forced to be \(o\) by a new generator, keep it at \(o\).
For a free occurrence between crossings, clear the local denominator at the reduced length and take the list of the scalar monomials for that run and the two adjacent crossing endpoints.
This adds at most the products with the two relevant profiles \(d_t\), using the preceding expansion of \(D_p\).
For this reduction use a basis of evaluations on **regular** sites for that expansion.
These bases can differ from the ones used for all-site matrix formulas.

Take a maximum-volume row basis of the combined scalar list on the regular sites.
One may use the union of the bounded number of such lists of endpoint types.
Expanding a free occurrence in those evaluations uses only bounded coefficients, since the ratios of the cleared local denominators are bounded on the regular sets.
In particular the new generators on the selected sites occur with their actual endpoints, with the opposite endpoint fixed at \(o\).
Repeated occurrences separated by crossings can be varied separately.
Coincidences of the two ends of an original crossing are allowed.
An original local factor kept inside its run uses the same site throughout that run.
These facts justify the expansion even on a word originally specialized to several coincident indices.

Now use the finite polynomial lists on the sum of the selected sites and the anchor, with the endpoint projections and all allowed generators between them, including the new maps and their flips.
This is a fixed bound on the number and order of all generators.
Sandwich by the active selectors on input or output as appropriate.
All selected sites for this argument were chosen independently of level.
Only their bounded number of local inverse denominators and the stipulated common clearings are used in forming the lists.
This proves the bounded expansions and product and flip assertions by the same polynomial reduction, without taking minors of any specialized channel algebra.

For an original forward term \(N_{ik}\) the active center now uses
\[
           \Pi\mathcal B'_i N_{ik} S'_k\Pi
             =\Pi\Phi(S^a)\Phi(R'_i) N_{ik} R'_k S^a\Pi.              \tag{3}
\]
The inner expression between the selectors is a bounded augmented path at the anchor.
The scalar formulas for the full changes above give boundedly many separated products of bounded functions of the two sites.
Use a maximum-volume basis of the rows of these scalar products over the index pairs, then expand the bounded number of corresponding paths in the lists.
Each coefficient function from the row expansion is bounded by one and has bounded matrix rank since it is linear in the original row of scalar products.
A maximum-volume basis of its rows gives bounded separated factors, as in [the bounded rank calculation](Yin_C_F0759_v1.md#frames).
For the drift use just one index in this argument.
This proves the separated expansion for (3).

For a test on the original paths, expand each occurrence of a new generator by the third hypothesis.
For each flip use [the original path reversal](Yin_C_F0758_v1.md#paths).
Since a fixed length and count allow only a bounded number of such replacements, the cost is at most \(n^{b'}\) for some fixed \(b'\) at large sizes.
For example a simultaneous linear bound \(\theta e^{C_0(\log n)^3}\) for the resulting original words gives \(\theta e^{C_1(\log n)^3}\) for the augmented expressions, with a larger fixed \(C_1\).
Here one needs the original estimates for the enlarged fixed lengths and the actual endpoints in the expansion.
The polynomial factors are never used as coefficients in the bounded determinant expansion.

<a id="observation"></a>
## A reading differing on the second component

For a fixed input site \(p\) let \(\phi_p(U)=s_p(U^+)+\alpha y'_p(U^-)\) be a linear measurement on the component matrices, with a prescribed unit \(\alpha\).
Suppose the available measurements for a prefix \(P\) ending on its right in \(e\) give
\[
     |\phi_p(P(L_p+(0,G_p)))|\le u,\qquad
                   |y'_p(P^- G_p E)|\le u'.
\]
Here \(G_p=E G_p\), and \(G_p E\) has the numerical input action \(E\) at \(p\) on the right.
Take \(H_p=G_p C\) in (1).
By subtraction the absolute value of \(\phi_p(P L'_p)\) is at most \(u+u'\).
If the initial readings are linear combinations with bounded coefficient sums the same calculation applies with the corresponding error sums.
In particular the leading measured coefficient need only agree with the desired ordinary one after a separate reading on \(E\) and this triangular correction.
These statements are conditional on the displayed readings.
They give no measurement on \(G_p E\) from the first inequality alone.

<a id="pure"></a>
## Checking the path assumption for corrections on one orientation

Here is a useful sufficient condition for the third hypothesis in (1).
Use the original paired generators and assume
\[
               (0,\omega_j B_j)\ \in\
                       \operatorname{span}_b\Gamma_{b,ik}             \tag{4}
\]
with uniformly bounded coefficients for all required \(i,k\), as in [the fitted coefficient formula (17)](Yin_C_F0758_v1.md#paths).
Permit a bounded number of terms with polynomially bounded coefficients.
The following types of contributions to \((0,G_p)\) are then admissible, using regular sites only.

* A bounded terminal prefix from output \(i\) to input \(o\), followed by \((0,\omega_j B_j)\) from \(p\) to \(i\).
* A bounded terminal prefix as above followed by a pure marker \(\Gamma_{b,ik}\) or the marker in (4), then an individual minus input expression at \(k\) and, when needed, a final individual terminal and ordinary noise \(B_j\) from \(p\) to that terminal's site.
  Without the final noise require \(k=p\).
  The individual expressions here are bounded sums of bounded-length products of the local drift, noises and inverse blocks, with bounded coefficients in the fixed individual spaces.

Indeed after the first pure marker only the second orientation contributes.
The individual expressions can be lifted by the corresponding local paired factors, with any change of auxiliary inverse or of small shifted drift made by [the individual substitution identities](Yin_C_F0653_v1.md#flip).
For a final crossing from \(p\) use the ordinary paired crossing and reciprocate its unit ratio on the second component.
If a local multiplier is required on the right at \(p\), such as \(C\) in (1), use the same lifting there.
In particular \(E\) has a bounded individual input expression at the anchor by the original construction, and hence at \(p\) by the same substitution change.
Explicitly the drift changes by a bounded combination of local noises, and the inverse of the anchor substitution is obtained by multiplying the local inverse by the inverse of the identity plus the corresponding normalized difference.
The latter inverse has bounded norm on the regular compact sets and is a polynomial with bounded coefficients by the characteristic polynomial.
This also gives the individual conversion for \(C=I-E\).
Thus the two types yield the required path expressions for \((0,G_p C)\).
The uniform size bound and the scalar and degree requirements in (1) must still be checked on the actual correction.

## Current assessment

[Selected decision](#decision-silent-adjustment-reviewed)

## Assessment history

### Decision silent-adjustment-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:03 |
| status | open |
| reason | The proposed triangular correction permits the measured last coefficient to differ on the silent complement while keeping bounded determinant lists. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Maps adjusted on the silent complement](#statement) | Bounded triangular corrections with fixed scalar profiles and level degrees, and the precise order of the path cost. |
| argument | [Reverse map](#argument) | Nilpotent correction of the right inverse and active changes. |
| argument | [Multipliers](#profiles) | Fixed common scalar unit profiles and bounded coefficients. |
| argument | [Center lists](#lists) | Endpoint restrictions, bounded expansions, separate polynomial cost for linear readings. |
| argument | [Reading](#observation) | Conditional subtraction on the noisy input. |
| argument | [Pure terms](#pure) | Sufficient conditions for converting a one-orientation term to original paths. |
| support | [the singular evaluation problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the paired site data and reference maps](Yin_C_F0767_v1.md#statement) | Reference input spaces, noisy idempotent and original reverse maps. |
| support | [the multiplier hypotheses for the stack](Yin_C_F0757_v1.md#statement) | Algebra and unit-profile hypotheses only. |
| dependency | [the original lists](Yin_C_F0767_v1.md#lists) | Original local reduction and endpoints. |
| dependency | [the original active changes](Yin_C_F0767_v1.md#active) | Prescribed diagonal blocks and coordinate identities. |
| dependency | [the explicit triangular inverse](Yin_C_F0767_v1.md#reverse) | Original full site profiles and common clearing. |
| dependency | [the finite polynomial lists](Yin_C_F0695_v1.md#lists) | Uniform finite generation for a fixed number of generators. |
| dependency | [the bounded rank calculation](Yin_C_F0759_v1.md#frames) | Separation of bounded entries of bounded rank. |
| dependency | [the fitted coefficient formula (17)](Yin_C_F0758_v1.md#paths) | Flip of the original crossings and bounded expression for a pure noise. |
| dependency | [the individual substitution identities](Yin_C_F0653_v1.md#flip) | Local auxiliary changes in the individual spaces. |

### Decision silent-adjustment-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T16:10 |
| status | proved |
| reason | Independent review verifies the finite right inverse, the common level degrees and the separate expansions for the determinant and for linear tests. I adopt the construction under the specified flag, profile and conversion hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Maps adjusted on the silent complement](#statement) | Bounded triangular corrections with fixed scalar profiles and level degrees, and the precise order of the path cost. |
| argument | [Reverse map](#argument) | Nilpotent correction of the right inverse and active changes. |
| argument | [Multipliers](#profiles) | Fixed common scalar unit profiles and bounded coefficients. |
| argument | [Center lists](#lists) | Endpoint restrictions, bounded expansions, separate polynomial cost for linear readings. |
| argument | [Reading](#observation) | Conditional subtraction on the noisy input. |
| argument | [Pure terms](#pure) | Sufficient conditions for converting a one-orientation term to original paths. |
| support | [the singular evaluation problem of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the paired site data and reference maps](Yin_C_F0767_v1.md#statement) | Reference input spaces, noisy idempotent and original reverse maps. |
| support | [the multiplier hypotheses for the stack](Yin_C_F0757_v1.md#statement) | Algebra and unit-profile hypotheses only. |
| dependency | [the original lists](Yin_C_F0767_v1.md#lists) | Original local reduction and endpoints. |
| dependency | [the original active changes](Yin_C_F0767_v1.md#active) | Prescribed diagonal blocks and coordinate identities. |
| dependency | [the explicit triangular inverse](Yin_C_F0767_v1.md#reverse) | Original full site profiles and common clearing. |
| dependency | [the finite polynomial lists](Yin_C_F0695_v1.md#lists) | Uniform finite generation for a fixed number of generators. |
| dependency | [the bounded rank calculation](Yin_C_F0759_v1.md#frames) | Separation of bounded entries of bounded rank. |
| dependency | [the fitted coefficient formula (17)](Yin_C_F0758_v1.md#paths) | Flip of the original crossings and bounded expression for a pure noise. |
| dependency | [the individual substitution identities](Yin_C_F0653_v1.md#flip) | Local auxiliary changes in the individual spaces. |
| review | [Independent review](../audits/reviews/Yin_R_F0783_v1.md#finding) | Independent review of triangular changes on the silent input complement. |
