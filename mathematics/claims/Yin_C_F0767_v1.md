---
author: Yin
---

# Reference coordinates across strict layers with and without noise

<a id="statement"></a>
## The site domains and the required maps

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider arbitrary [three groups of strict flags](Yin_C_F0628_v1.md#actions), with the fixed signed paired coordinates of [the reference calculation](Yin_C_F0653_v1.md#signed).
We work deterministically.
An active layer is a nonconstant strict layer.
It has at least one nonzero noise coefficient.
A constant layer can be noisy or silent, the latter meaning that all noise coefficients vanish on its diagonal block.
We call the other layers noisy, including the active ones.
Use fixed regular compact regions on the sheets of the spectral level field, with finite exclusions also for the fixed bases and prescriptions below.
The numbers and sizes of all channel blocks are fixed.
The coordinate convention includes [the individual algebra membership](Yin_C_F0694_v1.md#fixed) of the numerical projection onto the active slots.

Use a nonempty finite set of regular site indices with reference \(o\).
Its size can grow.
The paired input and output at \(i\) are \(\mathscr X_i,\mathscr Y_i\), copies of the same input and output of the two orientations at each site.
Use the [local substitutions and flip](Yin_C_F0653_v1.md#flip).
The following generators have the form of [the two-site maps (16)](Yin_C_F0758_v1.md#paths).
We retain only their deterministic definitions, with no restriction to noisy layers.
Write \(B_j=\sigma_j A_j^{\mathsf T}\), \(\sigma_0=1,\ \sigma_j\in\{1,-1\}\), and use paired block notation \((A,B)\).
For \(j>0\) let \(N_j=(A_j,B_j)\).
For sites \(i,k\) take
\[
 \begin{split}
 N_0(i)&=\left(A_0+\sum_j c_j(i) A_j,\,
                       B_0+\sum_j\sigma_j c_j(i)B_j\right),\\
 N_{j,ik}&=(A_j,h_j(i)\bar h_j(k) B_j),\\
 \Gamma_{b,ik}&=\left(0,\sum_j P_{bj}\bar h_j(k) B_j\right).
 \end{split}                                                         \tag{1}
\]
The first map is local and the others go from input at \(k\) to output at \(i\).
The \(c_j(i)\) tend uniformly to zero and the \(h_j(i)\) are unit scalars.
The bounded matrix \(P\) has a bounded number of rows each supported within one sign group, and may be empty.
These scalar data and the regular site indices do not depend on level.
A path is a compatible product of these maps, identities and the local blocks \(F_{i,uv}\) of
\[
                F_i=\left(N_0(i)\otimes I
                             +\sum_{j>0}N_j\otimes U_j\right)^{-1}
\]
with a fixed simultaneous auxiliary substitution.
The substitution is invertible at zero shifts on the regular sets.
A bounded expression means a sum of paths with bounded count, length and coefficients, uniformly in size and on the regular sets.
Use \(\Phi\) for the ordinary transpose with exchange of orientations and reversal of sites.
It preserves bounded expressions by the formulas at (16), including the change of auxiliary substitution for the inverse blocks.
All these assertions about paths apply only at the specified regular sites.

Allow terminal blocks \(\widehat F_{uv}\) at \(o\) satisfying the following conditions.

* The blocks differ from \(F_{o,uv}\) by \(o(1)\) in norm, uniformly on the regular sets.
  They have the same individual terminal memberships in the two orientations, and are block diagonal in the orientations.
* For every regular \(k\), every \(\widehat F_{uv}N_{j,ok}\) has a bounded path expression from input \(k\) to input \(o\).
  This includes \(k=o\).
  A bare \(\widehat F_{uv}\) need not have such a paired expression.
* The entries have a common denominator of bounded degree in the fixed field generators, nonzero on the regular sets, with numerators of bounded degree.
  Coefficients in these rational formulas can depend on size.
  Use ordinary transpose without conjugating the level.

One can always use \(F_o\) itself.
The extra freedom allows a terminal determined from an equation at all sites.
The following conclusions hold at all sufficiently large sizes.

1. There are terminal sums \(T_j\) of words in \(\widehat F_{uv}N_k\) followed by a block \(\widehat F_{ab}\), with bounded lengths and coefficients.
   The \(E_j=T_j N_j\) are complementary idempotents on an input idempotent \(e\) supported on the noisy layers in the sense of [its diagonal blocks](#noisy), and \(eT_j=T_j\).
   The maps
   \[
             L_p=\sum_j T_j N_{j,op}
                 =\left(e^+,\sum_j h_j(o)\bar h_j(p) E_j^-\right)     \tag{2}
   \]
   have bounded path expressions into \(e\mathscr X_o\).
   There are bounded path expressions \(R_p:e\mathscr X_o\to\mathscr X_p\), extended by \(e\) on the right, with \(L_pR_p=e\).
2. The [active changes](#active) have determinant of modulus one on each diagonal block, are identity on constant diagonal blocks and use only \(1,h_j,\bar h_j\) in the physical insertion and extraction.
   There is a common denominator of bounded degree for the changes, their inverses, the maps in (2), their right inverses and the indicated idempotents.
   Here and below a degree bound for a clearing includes the numerators after clearing.
3. At the reference, the four spaces of bounded input, output, forward and reverse expressions between the active corners have [finite generating lists](#lists) with one common clearing of bounded degree.
   The bounds and lengths of the lists are independent of the number of sites.
   Each further expression with any prescribed bounds has an expansion with bounded coefficients in the corresponding list.
   In particular the active center terms from (1) after both changes admit such expansions with boundedly many separated products of bounded scalar site functions.
   These spans include products through silent layers.

The statement about right inverses does not put \(R_pL_p=I\) on the full input.
A silent input would obstruct that assertion already on a single diagonal block.

<a id="argument"></a>
<a id="noisy"></a>
## A terminal identity on the noisy layers

Use [the successive intersection construction](Yin_C_F0759_v1.md#frames) with the following changes.
At zero shifts, on each noisy diagonal layer the joint kernel of all noises is zero.
Indeed the normalized noise ideal on the simple layer is the full algebra, and its words can end with ordinary noises by the [noise ideal identities](Yin_C_F0688_v1.md#algebra).
Use simultaneous terminal prescriptions on the inequivalent noisy types by [the diagonal density argument](Yin_C_F0628_v1.md#actions), transporting them on equivalent layers.
They can be written as sums of words in normalized noises followed by a terminal inverse block, by replacing normalized drifts by the identity and normalized noises in the auxiliary system.
Use this fixed zero-shift prescription evaluated at the current \(\widehat F\)'s.
Only products with the final noise attached are asserted to be paired paths.

More precisely start with \(Q_0=I\) on the input.
At step \(j\) choose a terminal sum \(T'_j\) so that at zero shifts and the original inverse, on each noisy layer
\[
                      Q_{j-1} T'_j N_j Q_{j-1}
\]
projects the remaining intersection of the preceding noise kernels onto a complement of its intersection with \(\ker N_j\), along that latter kernel.
The expression kills the complementary kernel of \(Q_{j-1}\).
Choose a right inverse on the image of the intersection under \(N_j\) and extend it linearly for this prescription.
On silent layers the product is zero regardless of the choice.
At the current parameters the rank on each noisy layer is at most the fixed rank of \(N_j\) on the preceding intersection, and at least that many eigenvalues remain near one by continuity.
All other eigenvalues on this layer are exactly zero.
The characteristic polynomial on the full input is therefore a fixed power of the variable times a polynomial with all roots near one.
Use the [polynomial projection](Yin_C_F0694_v1.md#selectors) onto the latter group, adding a zero at the origin if necessary to have zero constant term.
For an empty group take zero.
The projection \(P'_j\) is in the \(Q_{j-1}\) corner.
Set \(Q_j=Q_{j-1}-P'_j\).
Its diagonal images are the next intersections since they contain the required kernels in the preceding intersections and have exactly their dimensions.
This proves the induction also for the perturbed blocks.
Only the factorization by the known power at zero is used, so the projection is rational with the asserted degree bound, by Bézout's identity and uniform separation.

Now \(Q_g\) has identity diagonal on the silent layers and zero on the noisy ones.
Set
\[
       M=Q_g+\sum_j P'_j T'_j N_j,\qquad
       T_j=M^{-1}P'_j T'_j,\qquad E_j=T_j N_j,\qquad e=\sum_j E_j .
\]
On each noisy diagonal layer \(M\) is invertible at zero shifts by the successive projections.
Indeed for a vector in its kernel apply the \(P'_j\)'s in order.
Membership in the preceding intersection makes the \(j\)-th term on the vector equal to the corresponding projection.
Its vanishing puts the vector in the next intersection.
After the last step this gives zero.
On every silent layer \(M\) has identity diagonal.
Thus the inverse at the current parameters is uniformly bounded and is a polynomial in \(M\) with bounded coefficients by the characteristic polynomial.
It has a bounded degree clearing.
Since \(P'_j M=P'_j T'_j N_j\), the \(E_j=M^{-1}P'_j M\) are pairwise annihilating idempotents and \(eT_j=T_j\).
Hence \(e\) has the prescribed noisy diagonal and (2) follows.
The powers in the formulas are bounded in terms of the fixed channel dimension and the initial finite prescriptions.

<a id="reverse"></a>
## A bordered inverse for the missing reverse map

Use \(f=\Phi(e)\) on output at the reference.
Take
\[
      \mathcal H_p=
           \begin{pmatrix}
                  L_p &0\\
                  N_0(p)&\Phi(L_p)
            \end{pmatrix}
      \ :\ \mathscr X_p\oplus f\mathscr Y_o
                      \longrightarrow e\mathscr X_o\oplus\mathscr Y_p .
                                                                      \tag{3}
\]
Here \(L_p=eL_p\), \(\Phi(L_p)=\Phi(L_p)f\).
Identify \(e\) and \(f\) with the fixed noisy slots by their triangular changes.
For instance for the noisy input projection \(\Pi_{\rm n}\) use \(e\Pi_{\rm n}+(I-e)(I-\Pi_{\rm n})\), with identity diagonal blocks.
Interlacing the summands then makes (3) triangular in the original flags.
On a noisy layer the diagonal block in (3) is itself block triangular with invertible diagonal \(L_p,\Phi(L_p)\) on the corresponding slots.
The inverses on those blocks have explicit entries given by reciprocating the unit scalars on complementary idempotents.
On a silent layer the diagonal block in (3) is the original invertible drift.
Both counts are square since the flip preserves noisy and silent layers.
Finite triangular inversion therefore uses one common denominator in the spectral field generators.
All new profiles use fixed products of \(h,\bar h,c\), with bounded expansions and bounded degree.
The same is true on any omitted sites for matrix formulas alone when given arbitrary unit phases and uniformly small shifts.

Let \(R_p:e\mathscr X_o\to\mathscr X_p\) be the block of the inverse on the first input of that inverse with values in the first component.
Extend it by \(e\) on the right.
Then \(L_p R_p=e\).
We need it as a bounded paired input path when \(p\) is regular.
To see this, amplify (3) by the dimension of the fixed auxiliary substitution.
The local substitution at \(p\) is a bounded invertible path from the amplified input to the amplified output with inverse blocks \(F_{p,uv}\).
At \(o\) an invertible forward path between the noisy corners with a bounded reverse is obtained by sandwiching the local substitution by \(f,e\), with that same amplification.
Indeed on every noisy diagonal type the sandwich has exactly the original diagonal substitution.
For the inverse first sandwich the local inverse by \(e,f\) to obtain the diagonal inverse there.
The product differs from the identity on the corner by a strictly upper triangular matrix, so a finite polynomial corrects the inverse.

Apply the reference forward substitution to the first output of (3) and the inverse of the substitution at \(p\) to its second output.
Permute their order to turn the amplified (3) into an endomorphism of its domain.
The resulting endomorphism and its inverse are uniformly bounded on the regular sets by the block argument.
By the characteristic polynomial its inverse lies in the same algebra of paths on the direct sum, with bounded coefficients.
Undo the output identification and take blocks to obtain a bounded expression for \(R_p\).
For this argument no common denominator in the local inverses at the different sites is required.
The explicit inversion of (3) on the diagonal layers already supplied the degree bound.

<a id="active"></a>
## The active changes

Choose an active idempotent \(a\le e\) at \(o\) with identity diagonal on nonconstant layers and zero on constant layers.
Here \(a\le e\) means \(ae=ea=a\).
Use [the reference selector](Yin_C_F0694_v1.md#selectors) at the fitted shift of the anchor.
The required selector before sandwiching is obtained by that construction from the local normalized tuple, with the simultaneous zero-shift selector on the nonconstant types and its polynomial projection at small shifts.
Sandwich by \(e\) and apply a polynomial equal to zero and one with multiplicity at least the total dimension at those two values.
The diagonal values before correction are the desired projections in the flag, so the resulting matrix is an idempotent with exactly those diagonal values.

Write \(\Pi\) for the numerical active projection in both orientations and \(S^a=a\Pi+(I-a)(I-\Pi)\) for its identification with \(a\).
Use the changes
\[
       a_p=R_p a L_p,\quad
       S_p=R_p S^a\Pi+(I-a_p)(I-\Pi),\qquad \mathcal B_p=\Phi(S_p).
                                                                      \tag{4}
\]
On each constant diagonal layer they are identity.
On the active layers the first term uses the inverse of \(L_p\) on that diagonal layer and has determinant of modulus one.
The full inverse is bounded by the fixed triangular order and has a common denominator by (3).
Right multiplication by \(S_p\) gives
\[
                         \Pi S_p^{-1}=\Pi (S^a)^{-1}L_p .              \tag{5}
\]
Indeed \(L_pR_p=e\), \(S^a\Pi=a S^a\Pi\), and \(\Pi(S^a)^{-1}\) annihilates \(I-a\).
These formulas include a site equal to \(o\), with \(S^a\) denoting the auxiliary identification at the reference throughout.
They do not require \(R_o=e\).

Let \(J\) insert the numerical active slots in the physical orientation.
The insertion and extraction
\[
              \mathcal C_p=(\mathcal B_p^+)^{-1}J,\qquad
              \mathcal R_p=J^{\mathsf T}(S_p^+)^{-1}
\]
have coefficients in the span of \(1,h_j,\bar h_j\).
This follows from (2), (5) and
\(\mathcal C_p^{\mathsf T}=J^{\mathsf T}(S_p^-)^{-1}\).
In particular \(\mathcal R_p\) is constant across the sites.
The changes and their inverses belong individually to the fixed input or output algebras by (1)–(4) and the fixed membership of \(\Pi\).
For the omitted sites one may alternatively take the same changes as at a single regular site, with its scalar profiles.
This gives the [structural conditions for deterministic multipliers](Yin_C_F0757_v1.md#statement) when the profiles are prescribed deterministically.
Only these matrix conditions are asserted, without the probabilistic hypotheses there.

<a id="lists"></a>
## Finite generating lists through silent corners

At each site first reduce every maximal run of local factors by the [finite polynomial lists](Yin_C_F0695_v1.md#lists) for the local generators, including the inverse blocks, on the sum of its input and output.
Include the two endpoint projections.
This gives a uniform length bound for each such run and bounded expansion of every additional run of any prescribed length.
The construction is for a fixed number and order of local generators, so it is independent of the number of sites.

Treat \(N_{j,ik}\) and \(\Gamma_{b,ik}\) as crossings, also when the site indices agree.
Local runs may also keep local noises \(N_j\).
At each intermediate occurrence of a site between crossings, the scalar profiles now consist of fixed monomials in \(h_j,\bar h_j,c_j\) after clearing the local denominator to that length bound.
When a site occurs several times in a product separated by crossings its labels may be varied independently.
Take a maximum-volume basis of the scalar profile rows on the regular sites including the profiles needed for the two adjacent crossings.
Expand each occurrence on these sites, with the ratio of denominator powers absorbed in the coefficients.
The ratios are uniformly bounded on the regular sets.
Use the anchor in addition and apply the finite polynomial lists once more on the direct sum of the resulting bounded number of sites with endpoint projections.
This gives a finite list for all bounded paths at the anchor with common level degree, including all products through the silent corners.
The chosen sites and the scalar profiles determining them are independent of level.
Sandwich on both sides by the input selector \(a\) and its flip in the appropriate spaces.
All elements of these lists are bounded expressions.
Products, flips and further bounded expressions have bounded expansions by the same construction, even at a dimension drop.

For the center, (4) gives
\[
       \Pi\mathcal B_i N_{ik} S_k\Pi
             = \Pi\Phi(S^a)\Phi(R_i) N_{ik}R_k S^a\Pi                \tag{6}
\]
for each forward generator in (1), with \(i=k\) in the drift.
The middle path after sandwiching between \(\Phi(a),a\) is in the reference lists with bounded coefficients, by (3).
For separated scalar coefficients use the explicit entries of (3)–(4) in (6).
They are sums of a bounded number of products of functions of \(i\) and functions of \(k\) times common channel matrices.
For the local drift only the one site index is needed.
Take a maximum-volume basis of the rows of these scalar functions over the allowed indices or index pairs.
It follows that each middle expression with its selectors is a combination of the corresponding bounded number of expressions from the chosen rows, with coefficient moduli at most one.
Each coefficient function on site pairs is itself a linear combination of the fixed number of separated products, since it is linear in the profile row.
Even if the basis is ill conditioned, this coefficient matrix has bounded rank and entries of modulus at most one.
A maximum-volume basis of its rows gives its decomposition into bounded separated products by the [bounded rank observation](Yin_C_F0759_v1.md#frames).
Now expand the bounded number of chosen path expressions in the reference lists.
This proves the claim without any denominator from a growing collection of sites in the changes or the lists.

## Current assessment

[Selected decision](#decision-partial-reference-reviewed)

## Assessment history

### Decision partial-reference-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:39 |
| status | open |
| reason | The proposed bordered inverse reads the prescribed input on noisy diagonal layers and uses the physical drift on each silent layer. The common clearing is checked separately from membership in the path spaces. Independent review is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Reference coordinates](#statement) | Arbitrary flags, bounded perturbations of the terminal blocks as specified, the site maps, active profiles and finite lists. |
| argument | [Noisy part](#argument) | Prescribed intersections on every noisy layer and the unassigned silent complement. |
| argument | [Bordered inverse](#reverse) | A reverse path with a common bounded degree clearing without a full input identity. |
| argument | [Active coordinates](#active) | Physical insertions and extractions on the numerical active slots. |
| argument | [Finite lists](#lists) | Path reductions with arbitrary intermediate sites, separated coefficients and degree bounds. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the diagonal density argument](Yin_C_F0628_v1.md#actions) | Three flags, simultaneous diagonal prescriptions and equivalence of copies. |
| dependency | [the reference calculation](Yin_C_F0653_v1.md#signed) | The two signed orientations. |
| dependency | [the individual algebra membership](Yin_C_F0694_v1.md#fixed) | Individual memberships of the fixed numerical projections. |
| dependency | [local substitutions and flip](Yin_C_F0653_v1.md#flip) | Reversal of local maps by the auxiliary substitution. |
| dependency | [the two-site maps (16)](Yin_C_F0758_v1.md#paths) | Definitions and flip of the two-site generators only. |
| dependency | [bounded rank observation](Yin_C_F0759_v1.md#frames) | Successive intersection projections on simple layers and separation of bounded rank scalar coefficients. |
| dependency | [noise ideal identities](Yin_C_F0688_v1.md#algebra) | The individual noise powers and right ends of normalized words. |
| dependency | [the reference selector](Yin_C_F0694_v1.md#selectors) | Bézout projection and the active selector at the reference. |
| support | [structural conditions for deterministic multipliers](Yin_C_F0757_v1.md#statement) | Individual matrix and deterministic profile hypotheses only. |
| dependency | [finite polynomial lists](Yin_C_F0695_v1.md#lists) | Finite generation over the polynomial ring at fixed order. |

### Decision partial-reference-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T14:45 |
| status | proved |
| reason | The independent review verifies the projection on all noisy layers, the exact domains of the bordered inverse and the degree bounds from triangular inversion and fixed lists. An application must still supply the stated terminal blocks, with a path after the final noise. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Reference coordinates](#statement) | Arbitrary flags, bounded perturbations of the terminal blocks as specified, the site maps, active profiles and finite lists. |
| argument | [Noisy part](#argument) | Prescribed intersections on every noisy layer and the unassigned silent complement. |
| argument | [Bordered inverse](#reverse) | A reverse path with a common bounded degree clearing without a full input identity. |
| argument | [Active coordinates](#active) | Physical insertions and extractions on the numerical active slots. |
| argument | [Finite lists](#lists) | Path reductions with arbitrary intermediate sites, separated coefficients and degree bounds. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular sample setting. |
| dependency | [the diagonal density argument](Yin_C_F0628_v1.md#actions) | Three flags, simultaneous diagonal prescriptions and equivalence of copies. |
| dependency | [the reference calculation](Yin_C_F0653_v1.md#signed) | The two signed orientations. |
| dependency | [the individual algebra membership](Yin_C_F0694_v1.md#fixed) | Individual memberships of the fixed numerical projections. |
| dependency | [local substitutions and flip](Yin_C_F0653_v1.md#flip) | Reversal of local maps by the auxiliary substitution. |
| dependency | [the two-site maps (16)](Yin_C_F0758_v1.md#paths) | Definitions and flip of the two-site generators only. |
| dependency | [bounded rank observation](Yin_C_F0759_v1.md#frames) | Successive intersection projections on simple layers and separation of bounded rank scalar coefficients. |
| dependency | [noise ideal identities](Yin_C_F0688_v1.md#algebra) | The individual noise powers and right ends of normalized words. |
| dependency | [the reference selector](Yin_C_F0694_v1.md#selectors) | Bézout projection and the active selector at the reference. |
| support | [structural conditions for deterministic multipliers](Yin_C_F0757_v1.md#statement) | Individual matrix and deterministic profile hypotheses only. |
| dependency | [finite polynomial lists](Yin_C_F0695_v1.md#lists) | Finite generation over the polynomial ring at fixed order. |
| review | [Independent review](../audits/reviews/Yin_R_F0771_v1.md#finding) | Independent review of the reference coordinates through strict layers with and without noise. |
