---
author: Yin
---

# Joint tests for reducible numerators with all the variables in the denominator

<a id="statement"></a>
## Two sets of sufficient conditions

In [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) retain [the setting and notation of (1)–(22)](Yin_C_F0647_v1.md#statement) and [the derivative tests (23)–(36)](Yin_C_F0648_v1.md#statement).
Use (L-off), (D-trunc), arbitrary couplings across sizes and an injective \(Q(s)\).
The projections and the marked letters now follow one of the two rules given below.
The [first version](#inside) uses the action of the noise on a larger list of types.
The [second version](#stable) uses the two kernel conditions at a positive fraction of sites, with no phase hypothesis on any constant type.
In both versions we obtain almost sure weak Brown convergence (2) for distinct nonconstant types and the stated tests for repeated types.
Neither version requires an unused letter.
The [reversed endpoint](#dual) is included in both versions.

<a id="inside"></a>
## Allowing the marked letters to occur in the denominator

We give a version under additional hypotheses on the constant factors.
The [calculation for a single strict numerator](Yin_C_F0643_v1.md#statement) uses several primary colors to match the responses when the denominator changes.
Here we use separate primary sites for the different types, prescribing on the common copies as in (7).
This allows the same method for a reducible numerator and for the determinant of several probe pairs in (26).

Use the [square projection equations](Yin_C_F0624_v1.md#pencil) as specified below.
Put \(p'=\sum_a m_a p_a\), let \(Q_b^*\) denote \(p'q\) copies of \(Q^*\) in this section only, and use as physical pencil
\[
                            H^\sharp=H\oplus Q_b^*\oplus Q_b^* .
\]
One may alternatively use the two direct summands \(Q_\sharp\) from [the common equations (7)](Yin_C_F0632_v1.md#sources), each consisting of \(p'q\) copies of \(Q\oplus Q^*\).
The choice determines which constant factors have to be considered.

The following assumptions suffice in place of the original marking, rank and separation assumptions on the nonconstant types.

* Each strict factor of \(H^\sharp\) has at least one nonzero noise.
* Use the [pairwise sign condition](Yin_C_F0647_v1.md#statement) for **all** its strict types, including the constant ones.

Then (2) holds if each nonconstant type occurs once.
With repetitions, (4), (24) at all exterior orders, (35) and the convergence tests (5), (23) hold, using the following convention for the initial metric.
For \(Q_b^*\) use \(P_X,P_Y\) on \(O_1\) projecting onto the complements of \(\mathcal L|_{O_1}\) and \(\mathcal K|_{O_1}\), respectively, along Gaussian spans of matching widths.
Use these projections in (3).
For \(Q_\sharp\) use the original projections in (3).
In either case the prescribed input lists and polynomial coefficients must be independent of the off-diagonal entries on **all** colors used for primary or secondary changes.
They may still depend on the diagonals and the independent Gaussian lists before masking, with the fresh probes excluded.

There is a weaker sufficient hypothesis.
Take a set \(\mathcal B_*\) of noisy strict types in \(H^\sharp\), including all the nonconstant types.
Use the pairwise sign condition when at least one of the two types belongs to \(\mathcal B_*\).
For each \(b\in\mathcal B_*\) choose one primary color \(j_b\) active on it.
For each nonconstant \(a\) take this same color \(j_a\) as its secondary color.
Use the [ideal construction](Yin_C_F0647_v1.md#support) in the physical pencil with \(\mathcal B_*\) in place of \(\mathcal A_*\).
Require (6) for the physical coefficient of every secondary color, with these ideals.
If every type is noisy and selected, (6) holds because their selectors sum to the identity.

<a id="argument"></a>
### The two prescriptions

Obtain the bases by applying [the common unit construction](Yin_C_F0628_v1.md#units) to all the selected types.
Its use of nonconstancy to separate the designated types from the others is replaced here by selection of entire equivalence classes.
The other requirement for each selected class is a nonzero noise coefficient on its diagonal factor, ensuring the surjection of the noise ideal on that simple representation.
All the units are obtained as before, and the final marked coordinate adjustment can use \(j_b\) on each selected class.
These changes preserve the direct summands since the algebras preserve them, the selectors are polynomials in the algebra elements, and the bases on the other coordinate spaces are formed by applying those elements to the first coordinate bases.
In particular changes between equivalent copies also preserve the direct summands since the inter-coordinate matrices being inverted are block diagonal across them.
They still respect the three groups of \(H\).
Use these choices from the outset and their induced middle flag and changes of \(H\) in (3).

For the [prescription proof](Yin_C_F0647_v1.md#prescription) the generating-idempotent argument now identifies a quotient from the selected classes, possibly a constant one.
The comparison to any opposite simple factor is covered by the stated sign condition, including the case of two constants.
This is also [the smaller ideal criterion](Yin_C_F0643_v1.md#fewer) applied to the two conjugate ideals generated by these selectors.
Its proof uses the restriction's generating action, and [the pairwise separation calculation](Yin_C_F0643_v1.md#separation) uses only strictness of the pair obtained.
The same proof gives (8) with the drive \(A=A_{j_b}\) of each primary color in turn, where \(A_j\) now denotes the coefficient of the entire changed \(H^\sharp\).
There is no need to have all these types active in any one color.

<a id="slots"></a>
### A common inverse across the cuts

Here are the equations before changing the two extra summands, with \(L\) already in the changed coordinates of \(H\).
Write \(Q_1=Q_b^*\) or \(Q_\sharp\), and \(\mathcal E=\mathcal D\) from the square projection equations or the corresponding two-kernel extractor of the common equations.
Thus the physical spaces of \(\mathcal E\ker Q_1,\mathcal E\ker Q_1^*\), after restriction to \(O_1\), are exactly the repeated excluded spaces for \(P_X,P_Y\).
Let \(G_X,G_Y\) repeat the same scalar Gaussian lists in all \(p'\) channels for their respective projections.
Denote the corresponding total widths by \(d_X,d_Y\), and put \(d_1=\dim\ker Q_1\).
For a raw source \(f'\in\mathscr F\) use
\[
 \begin{split}
 L x+ J I G_Y e &= J I f',\\
 Q_1 w+S_w h &=0,\qquad
 Q_1 \zeta+\mathcal E^* I G_Y e+S_\zeta h'=\mathcal E^* I f',\\
 G_X^* I^*(J^*x+\mathcal E w)&=0,\qquad
                       T_w^* w=0,\qquad T_\zeta^*\zeta=0 .
 \end{split}                                                         \tag{37}
\]
Take full independent Gaussian matrices \(S_w,S_\zeta,T_w,T_\zeta\) of widths \(d_1,d_1-d_Y,d_1-d_X,d_1\) from unmasked lists.
Read the output by \(I^*(J^*x+\mathcal E w)\).
The proof of [the square equations (1)–(2)](Yin_C_F0624_v1.md#pencil) applies to these projections.
In particular the projections of the \(G_X,G_Y\) columns on the excluded spaces are invertible there, by the repeated scalar Gaussian square, even though the lists are shared across channels.
Projecting the first auxiliary equation onto \(\ker Q_1^*\) gives \(h=0\).
Projecting the second there gives \(h'=0\) and \(f'-G_Y e=P_Y f'\) by complementarity of the projected \(S_\zeta\) columns to the range of the projected \(\mathcal E^* I\).
The last two constraints remove the free kernel in \(\zeta\) and the part of \(\ker Q_1\) invisible to \(I^*\mathcal E\) in \(w\).
Thus one first solves the system for \(\zeta,e,h'\), then \(L\), then the system for \(w,h\).
The output is exactly \(P_X^* I^*J^*x\).
In the transpose the corresponding solution in the first physical group for an output test row \(g'\) is \(g' P_X^* I^* J^* G\) as a row, by allowing an arbitrary independent forcing of the first equation.
These identities give (3) and its transpose at each actual member.
The additional terms in the middle solution formula that are killed by the original two-sided projections are still of rank \(O(k)\) before the final two kernel exclusions.
They vanish on the final complements, so the rank argument and final compression are unchanged.

Apply the fixed channel changes of the two extra summands to the physical variables and equations of (37), transforming the source and test maps accordingly.
Use its whole square inverse in the primary and secondary comparisons, and its determinant for the height functions.
The determinant is nonzero generically by the three square steps, and the relevant polynomial degrees are \(O(n)\) by column expansion.
The three dimension labels \(k,d_X,d_Y\) determine all widths.
Keep the same prefixes at equal labels, so the source, test, border and auxiliary coefficient maps are fixed across changes at those labels.
All transversality assertions hold simultaneously for the finitely many configurations at fixed size by conditional Gaussian sampling.
For the auxiliary widths use the original interval schedule with \(k=o(m_n)\), so all the required prefixes eventually fit, and use [the full and masked Gaussian ranges](Yin_C_F0631_v1.md#gaussian).
On the physical groups the ordinary equations have the sparse drives or the raw sources modulo precisely the allowed ranges.
In the sparse forcing argument the raw source is now inserted also as \(\mathcal E^* I f'\), still a sitewise map.
The fresh Gaussian columns are still excluded from those correction ranges when proving (19).
Extraction in (10), (19) uses the first physical group, applying \(P_Y\) for the left rows or \(P_X^*\) for the right columns, by the two identities for (37).

<a id="colors"></a>
### Matching with a different primary color for each type

Use the site count from [the primary selection](Yin_C_F0647_v1.md#sampling) or [the minor construction](Yin_C_F0648_v1.md#volume) for **each** \(b\in\mathcal B_*\), taking the maximum multiplicity there over all those types.
Use disjoint primary sites \(h_{b,j}\) for the different \(b\), with axes at those sites only in color \(j_b\).
Increase the width of the mixed derivative to the total site count times the physical order of \(H^\sharp\), and choose the two group sizes after this increase.
For the rows \(S_b^\pm\) use \(A_{j_b}\) on the full physical group, with the actual solutions of (37) and its transpose.
Use the extra rows involving \(T_a\) or (28) only for the target nonconstant \(a\).
All scalar estimates and the selected-row minor bounds apply to these rows by the same input and output ideals and ordinary equations.

For (13) use the secondary coefficient \(A_{j_a}\) at \(i\).
The primary row and column increments in slot \((b,j)\) use \(A_{j_b}\).
The proof of (14) now gives
\[
      M x_i=\sum_{b,j} W_{b,j} A_{j_b} x_{h_{b,j}},\qquad
      y_{r,i}N=\sum_{b,j} y_{r,h_{b,j}}A_{j_b} W'_{b,j}.
\]
Indeed a term \(R_1 C_{b,k} C_{b,k}^{\mathsf T}R_2\) of \(M\) is matched on the rows selected for \(b\), and likewise in \(N\).
The same identities hold simultaneously on the concatenated solution lists for (26) and (35).
After the separate first prescriptions, multiplying these identities by \(A_{j_a}\) on the indicated sides gives exactly the secondary equations because of (6).
For (15) or (27) use only the second axes on the sites for \(a\), zero elsewhere.
The resulting observed row is the same \(D_a A_{j_a}\).
In particular both terms involving the changed leaves in the mixed derivative still cancel exactly.
For [the other insertions](Yin_C_F0648_v1.md#offdiagonal) use the primary sites of \(a\) for the second directions and use \(j_b\) on the secondary cut, where \(a,b\) are two nonconstant types.
Here \(C_a,D_b\) are selected from their respective colors, and \(\mathscr W\) is formed with the full selected set \(\mathcal B_*\).
The prescribed block in (15) then becomes \(A_{j_a} C_a M' D_b A_{j_b}\), so even the two marked colors need not coincide.

For the probability argument use [the independent representations on all the primary colors](Yin_C_F0639_v1.md#colors) with a common \(b_n\).
Split the primary center interval into a fixed number of equal parts, one for each \(b\), and use its color on the cut from that part to the primary leaves.
Use the secondary color on the original secondary cut.
After exposing the omitted data, candidates and all other marks, the retained cuts form a simple graph with product marks.
The eligible cut and degree tests used above apply with the tolerated primary exception fractions decreased in proportion to this fixed number.
Each part thus has at least \(c n\) centers of marked degree between \(b_n/50\) and \(2b_n\) for some fixed \(c>0\), apart from the same \(o(n^{-6})\) cost on the good availability event.
At step \(j\) in the successive cube selection designate marks only in the required part, taking \(\eta_0\) small enough relative to \(c\) and the fixed total number of corners.
The lower bound on designations is now \(c'n b_n\) for some \(c'>0\), which suffices.
Use \(B_0=13\) in that selection to allow pigeonholing the three dimension labels at the start, of total cost \(O(n^3)\).
All retained members and all their alternatives then use the same labels.
In particular the common polynomial in the primary variables is the determinant or cofactor of (37) with fixed slots, even though the projections it realizes change between members.
The secondary cut, ordered packets and menu enumeration require no change.
This proves the stated version, including the joint exterior estimates when each of the relevant letters occurs in \(Q\).

<a id="stable"></a>
## Another version on sizes with common kernel constraints on many sites

We combine [the use of fixed kernels](Yin_C_F0644_v1.md#statement) with the repeated-type estimates.
Use the hypotheses of [the original statement](Yin_C_F0647_v1.md#statement), including (1) and pairwise separation on the nonconstant types alone, except that a marked letter may occur in \(Q\).
In (1) continue to use only the entire **middle** pencil \(M_z\) and its nonconstant diagonal blocks.
For each fixed \(\beta>0\) restrict the conclusions to those sizes on which, for every marked letter \(j\),
\[
      G_j'=\{i:Q_j\pi_i K=0,\ Q_j^*\pi_i L_0=0\},\qquad
                                 |G_j'|\ge\beta n .                   \tag{38}
\]
Here \(Q_j\) is the marked coefficient in the denominator, \(\pi_i\) extracting the \(q\) physical channels in this formula.
It is enough to choose one such letter per nonconstant type, allowing the same letter for several types.
The sets in (38) need not have common sites.
Then (4), (24) and (35) hold with the original initial projections, on these sizes.
In this version the prescribed input lists and coefficient expressions can additionally depend on the pair of kernels \(K,L_0\), since they will be identical throughout every comparison.
In particular (2) holds there for distinct types occurring once or under the same conditions (5) or (23) by type.
This means convergence of the errors multiplied by the size indicator, with no conditioning of the array laws.
There is no sign condition on any constant factor.

<a id="restriction"></a>
### The equations used to compare and to recover a column

Fix one such letter and suppress its index on \(G_j'\), writing \(G'\).
For the mixed comparison use [the smaller bordered matrix](Yin_C_F0644_v1.md#middleonly) with fixed Borel kernel bases and the middle channel changes \(U_M,V_M\).
Use the oblique maps directly on the middle channels.
Write \(A=U_M M_j V_M\) and \(\widehat A\) for the corresponding coefficient in the full changed \(H\).
The physical increments in the smaller system with fixed kernels involve just \(A\).
Its determinant is used for the height functions and for normalizing cofactors.
The middle inverse of the smaller system is the changed constrained middle inverse.
It therefore gives \(\mathcal B\) after the two oblique projections, by the calculation for (3).

For the ordinary site estimates lift a source of this smaller system to a source solely in the middle of the [original three-block bordered matrix](Yin_C_F0621_v1.md#border), undoing \(U_M\) first.
Transform the solution and equations by the full upper triangular changes of \(H\).
Use the analogous transpose procedure, undoing the input change on the original test side.
Let \(\widehat x_i,\widehat y_i\) be the resulting full site column and row, with \(x_i,y_i\) the smaller middle column and row.
Then, on \(G'\),
\[
                   D_{b,k}\widehat A\,\widehat x_i=D_{b,k}A x_i,
             \qquad
          \widehat y_i\widehat A C_{b,k}=y_i A C_{b,k},               \tag{39}
\]
where the coordinate maps are understood on the corresponding full or middle space.
In fact before the channel changes the coefficient of the three-block system is \(\operatorname{diag}(Q_j^*,M_j,Q_j^*)\).
The last component of the original right solution belongs to \(L_0\).
Thus on \(G'\) its contribution through \(Q_j^*\) to the changed middle row is zero and the first component never contributes by triangularity.
For the transpose the first component belongs to \(\overline K\) and is killed by \(\bar Q_j\) at these sites.
On the entire ordinary set the changed middle coordinates themselves still agree after the oblique projections, which kill the corresponding terms from \(L_0,\overline K\).

In (9) restrict the rows to \(G'\cap O\), using the smaller solutions.
As extra rows on that set take all the left and right sides on the smaller system in (39), with the indicated concatenation for several solutions.
Keep the full projected rows for (10) or (28).
These estimates of the scalar observations follow by the same trace argument on the full lifts.
Indeed with \(B_b=D_b\widehat A C_b\) the input multiplier
\[
                        C_b B_b^{-1} D_{b,k}\widehat A
\]
belongs to every power of the input noise ideal and takes \(D_b\widehat A\) to \(D_{b,k}\widehat A\).
For the other side use the output multiplier \(\widehat A C_{b,k} B_b^{-1}D_b\) on \(\widehat A C_b\).
For the full projected rows use the pure coordinate calculations of (10) before multiplying by \(P_Y\).
The upper vector test uses a positive fixed fraction of sites, even when restricted to \(G'\), while the recurrence uses all of \(O\).
Consequently (10) holds at all but the stated number of sites of \(G'\) and the minor comparisons apply to the restricted rows and the full projected rows.
The row lists for those minors are fixed for the level variable at the given member, which is all the local oscillation argument requires.

<a id="restrictedmatch"></a>
### Why the middle rank suffices in both equations

The weaker list of extra rows just obtained requires an adjustment in matching.
Select \(C_1,D_1\) from full-rank diagonal minors of the middle \(A\) as in [the proof of (6)](Yin_C_F0647_v1.md#support).
Write \(W_0=C_1(D_1 A C_1)^{-1}D_1\).
The full map supported on these same middle coordinates belongs to \(\mathscr W\) for the selected nonconstant types of \(H\).
Indeed sandwiching \(\widehat A\) between the two corresponding pure coordinate selectors uses exactly the middle submatrix of \(A\), so the geometric sum construction of \(W_0\) applies.
By (1), \(A W_0 A=A\) on the middle space.
The full identity with \(\widehat A\) in place of \(A\) is not needed.

For a selected middle pair of indices \(b,k\) on the output side, the values \(D_{b,k} A x_i\) are combinations of \(D_b A x_{h_l}\) by (39) and the row selection.
Use the same coefficients for all right probes being matched.
Since \(W_0=W_0 D_1^{\mathsf T}D_1\), this gives
\[
                    W_0 A x_i=\sum_l W_l A x_{h_l}
\]
with maps built from \(W_0 D_{b,k}^{\mathsf T} D_b\).
Likewise \(W_0=C_1 C_1^{\mathsf T} W_0\) and the other combination in (39) give
\[
                    y_i A W_0=\sum_l y_{h_l} A W'_l
\]
using maps \(C_b C_{b,k}^{\mathsf T}W_0\) for the selected input indices.
All these maps supported on the middle belong to \(\mathscr W\) by its two module actions.

For such \(W,W'\), both prescriptions (8) hold on the middle solutions with \(A\) in place of the full coefficient.
To verify this use the full lifts of **identity** drives and [the identity-drive prescription](Yin_C_F0643_v1.md#prescription) on [the smaller ideals](Yin_C_F0643_v1.md#fewer) of the nonconstant types selected here.
The pairwise and finite extension arguments are those in [the prescription proof](Yin_C_F0647_v1.md#prescription), with the identity drive in place of the coefficient at the source test.
This gives any \(W,W'\) on the full changed site responses independently.
Allow the larger fixed axis count there before the common rows and deletions.
On the right the embedding of a pure original middle drive into the changed full source has identity on the changed middle, a possible first component and zero last component.
The map extracting the smaller middle solution from a changed full solution uses the identity there and a possible term from the last component.
Thus prescribing \(W\) supported solely from middle to middle gives exactly \(W\) on the smaller response, since it kills the first component and has zero last component.
The transpose statement follows by reversing the two maps and transposing.
Multiplying these responses by the smaller \(A\) on the drive side proves (8) as used here.
The two sums above therefore supply (13) on \(G'\) by \(A W_0 A=A\).
The second prescription uses the same pure \(C_a D_a\) as before.

In the prescribed-coordinate argument the values of the leaf columns need only agree with the mixed calculation at the exchanged positions, which will all be in \(G'\).
For their first coordinate on **all** the leaves use the lifted row \(D_a\widehat A\) on the corresponding full columns in (39).
This agrees with the smaller formula at the exchanged positions and gives exactly the observation used for (19) in the full system, even if the final observed set contains other leaves.
The terms involving \(X\) can be kept from the smaller formula everywhere.
These expressions have common denominators of degree \(O(n)\) by multiplying the fixed powers of the two determinants.
In (20) the raw forcing is the pure middle source inserted as above, still a sitewise channel map modulo the allowed ranges.
This proves the same transfer under the use of (39).

<a id="localcount"></a>
### The site and packet choices with several primary centers

Include (38) for the chosen letter in the tested failure event.
Use [the selection under a good-site condition](Yin_C_F0644_v1.md#eligible), with a primary center part and its own leaf part for **each** required primary site, and a secondary center and leaf part.
All the counts of parts and axes are fixed before the probability comparison.
Averaging over the partition and using the simultaneous cut and degree bounds there gives a fixed positive fraction of primary choices in each part in \(G'\), of the required degrees with at least \(c b_n\) marked neighbors also in \(G'\), for some fixed \(c>0\).
Decrease the availability and pivot tolerances in terms of these fractions.
At each step in [the site selection](Yin_C_F0647_v1.md#sampling) every preceding successful tuple at this actual member still admits at least \(c' n\) next choices for some fixed \(c'>0\), by (10) on \(G'\) for the finitely many functionals chosen at that step.
Hence a positive fraction of the full tuples work at each member.
Fix one tuple by averaging before applying the box argument.

Use the [index label](Yin_C_F0644_v1.md#labels) at all these centers and the [simultaneous choice of used positions](Yin_C_F0644_v1.md#eligible) with the full tuple and all its tests in the success indicator.
More explicitly, after fixing an exposure and the tuple, pigeonhole the label for those stars at cost at most \(n^{C_{H_*}}\).
Order the marked edges independently in the stars and require the fixed number of used positions in each to end in \(G'\), at a further fixed positive probability factor.
Apply the uniform injection and box argument on all stars with their respective disjoint leaf parts, conditioning on degrees and unused marks.
The label and all site choices apply to each actual corner separately, and the common label determines the same \(G'\) and nullity at all corners with that exterior.
All used marks therefore have both endpoints in this common \(G'\), so the two kernels agree at all corners.
The packet length for the box is chosen after the exponent including \(C_{H_*}\) and the total fixed number of axes.
Thus the primary grouping and normalized cofactor maxima still leave an event of inverse polynomial probability on the secondary product.
This procedure uses the probability of choosing the whole tuple in place of the successive powers in [the earlier construction](Yin_C_F0647_v1.md#cubes).

For the secondary product use [the requests and label preservation for a single packet](Yin_C_F0644_v1.md#secondary).
The label for the second directions now includes the finite simultaneous prescriptions for every indicated primary site and deletion, at the same relative area tolerance.
The exceptional site fraction can be decreased before imposing the last regular exclusions.
The request requires both the center and every leaf in the packet to lie in \(G'\), and a positive prescription label.
Its index label for this one center has polynomially many values independently of packet length.
Thus the same packet selection gives a fixed positive multiple of \(n b_n\) distinguished marks with the two alternatives and unchanged kernels.
Use all the prescribed menus on the full graph and give centers outside \(G'\) the whole coefficient space as test kernel.
They pass the first test for every row, while on \(G'\) this test follows by (13)–(14) as above.
All changes used for the second test stay in \(G'\), permitting the lifted leaf values from (39).
This proves the same probability bound with the size indicator.
The remaining area and Gaussian tests apply on these sizes as in [the indicator argument](Yin_C_F0644_v1.md#recovery).

For example in [the two different types](Yin_C_F0647_v1.md#example) keep \(Q,C,B\) and take
\[
                  D_{\rm out}=\mathrm i\,\operatorname{diag}(1,2) W_2 .
\]
Use \(W_2\) a normalized GUE.
Use \(W_1\) real symmetric with the exceptional strict upper entries on the first \(\lfloor\sqrt n\rfloor\) axes \(S_0\) as in [the moving-line construction](Yin_C_F0648_v1.md#moving), zero diagonal there and a normalized real Gaussian symmetric matrix on their complement.
The ordinary strict upper variance is \(1/n\) and one may use diagonal variance \(2/n\) there.
Then \(K=S_0\oplus0,\ L_0=0\oplus S_0\) almost surely eventually, using invertibility of the compression of \(W_2\) as before.
Both letters occur in \(Q\).
Use letter 1 as the mark, so (38) holds off \(S_0\) and (1) holds by the two rank-one entries in the denominator positions.
The two strict diagonal types are separated from constants and from each other by the drift trace after normalizing the sum of the noises, which is \(-z/\mathrm i\) or \(-z/(2\mathrm i)\).
All sign tests involving these types pass by the vanishing pseudovariance of \(W_2\).
The scalar constant type from \(W_1\) fails its own sign test.
This illustrates the advantage of (38) for a reducible numerator.

<a id="dual"></a>
## Reversing the endpoint

In (37) transposition exchanges the two extra summands after transposing their coefficients, and exchanges the projection lists and corresponding full Gaussian groups.
In (38) it conjugates and exchanges the two kernel conditions and hence preserves each of the good sets.
Thus the [transposed derivative argument](Yin_C_F0648_v1.md#dual) applies also in both denominator versions.
In the first version take the transposed channel changes in reversed order and the conjugate oblique projections on exchanged sides, so the resulting initial inverse is precisely the transpose of (3).
In the second use the same operation on the smaller system and its full lifts.
In both, taking the common physical enlargement for the two orientations gives (36) on the indicated sizes.

## Current assessment

[Selected decision](#decision-denominator-reviewed)

## Assessment history

### Decision denominator-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:02 |
| status | open |
| reason | The full physical pencil or the two kernel conditions at many sites give two proposed extensions of the joint estimates to letters occurring in the denominator. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two versions](#statement) | Joint column, derivative and convergence tests for reducible numerators with marked variables in the denominator. |
| support | [Moving kernels](#inside) | Full and restricted lists of active factors, projections and allowed data. |
| argument | [Simultaneous prescriptions](#argument) | Whole proof for moving kernels, including (37) and the colored selection. |
| support | [Fixed kernel conditions](#stable) | Restrictions to sizes satisfying (38), without conditioning on their occurrence. |
| argument | [Lifted equations](#restriction) | Proof using the middle system, (39), restricted matching, counting and example. |
| support | [Endpoint reversal](#dual) | Transposition in both versions. |
| support | [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Convergence under the specified Moore–Penrose convention. |
| dependency | [the original statement](Yin_C_F0647_v1.md#statement) | Notation, initial array hypotheses, separation, the column metric and (1)–(5). |
| dependency | [the derivative tests (23)–(36)](Yin_C_F0648_v1.md#statement) | Exterior and polynomial conclusions, normalization, columns and insertions. |
| dependency | [calculation for a single strict numerator](Yin_C_F0643_v1.md#statement) | Changes in the denominator with several primary colors. |
| dependency | [the square equations (1)–(2)](Yin_C_F0624_v1.md#pencil) | Square projection equations and elimination of the auxiliary slots. |
| dependency | [the common equations (7)](Yin_C_F0632_v1.md#sources) | Two-sided exclusions by the repeated denominator and its adjoint. |
| dependency | [the proof of (6)](Yin_C_F0647_v1.md#support) | Construction of the conjugate ideals and the sufficient rank and action tests. |
| dependency | [the common unit construction](Yin_C_F0628_v1.md#units) | Choice of the pure coordinate units, respecting the direct summands. |
| dependency | [the prescription proof](Yin_C_F0647_v1.md#prescription) | Actions on the physical solutions and testing both orientations. |
| dependency | [the smaller ideals](Yin_C_F0643_v1.md#fewer) | Selection of classes for the two prescribed ideals. |
| dependency | [the pairwise separation calculation](Yin_C_F0643_v1.md#separation) | Signed simple quotients excluded by the pairwise tests. |
| dependency | [the full and masked Gaussian ranges](Yin_C_F0631_v1.md#gaussian) | Additional full and masked columns in the physical equations. |
| dependency | [the site selection](Yin_C_F0647_v1.md#sampling) | Rows, augmented minors and selection of the primary sites. |
| dependency | [the minor construction](Yin_C_F0648_v1.md#volume) | The corresponding selection for an exterior derivative and its height estimates. |
| dependency | [the other insertions](Yin_C_F0648_v1.md#offdiagonal) | Prescriptions involving two distinct types and a map between them. |
| dependency | [the independent representations on all the primary colors](Yin_C_F0639_v1.md#colors) | Independent marks in every primary color. |
| dependency | [the use of fixed kernels](Yin_C_F0644_v1.md#statement) | Use of the kernel constraints at a positive fraction of sites. |
| dependency | [the smaller bordered matrix](Yin_C_F0644_v1.md#middleonly) | The bordered equation with only the middle channels varying. |
| dependency | [original three-block bordered matrix](Yin_C_F0621_v1.md#border) | Full lifts of the two systems back to the original physical pencil. |
| dependency | [the identity-drive prescription](Yin_C_F0643_v1.md#prescription) | Two prescribed responses to identity drives. |
| dependency | [simultaneous choice of used positions](Yin_C_F0644_v1.md#eligible) | Eligible sites and simultaneous choices at the marked stars. |
| dependency | [index label](Yin_C_F0644_v1.md#labels) | Polynomially many labels recovering the common eligible sets. |
| dependency | [the earlier construction](Yin_C_F0647_v1.md#cubes) | Positive cubes and comparison of the normalized heights. |
| dependency | [the requests and label preservation for a single packet](Yin_C_F0644_v1.md#secondary) | Alternative members preserving both kernels at a secondary site. |
| dependency | [the indicator argument](Yin_C_F0644_v1.md#recovery) | Area and Gaussian transfers with a size indicator. |
| dependency | [the two different types](Yin_C_F0647_v1.md#example) | The realization and the right and left kernels for the example. |
| dependency | [the moving-line construction](Yin_C_F0648_v1.md#moving) | The exceptional entries satisfying the hypotheses while isolating the prescribed axes. |
| dependency | [transposed derivative argument](Yin_C_F0648_v1.md#dual) | Transposition and the common enlargement for either endpoint. |

### Decision denominator-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T19:13 |
| status | proved |
| reason | The independent review verifies the physical projection slots and the simultaneous colors for moving kernels, and the prescribed middle responses and full lifts on the sizes with stable kernel conditions. Both versions give the stated joint derivatives and the indicated sufficient tests for convergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two versions](#statement) | Joint column, derivative and convergence tests for reducible numerators with marked variables in the denominator. |
| support | [Moving kernels](#inside) | Full and restricted lists of active factors, projections and allowed data. |
| argument | [Simultaneous prescriptions](#argument) | Whole proof for moving kernels, including (37) and the colored selection. |
| support | [Fixed kernel conditions](#stable) | Restrictions to sizes satisfying (38), without conditioning on their occurrence. |
| argument | [Lifted equations](#restriction) | Proof using the middle system, (39), restricted matching, counting and example. |
| support | [Endpoint reversal](#dual) | Transposition in both versions. |
| support | [the Moore–Penrose question](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Convergence under the specified Moore–Penrose convention. |
| dependency | [the original statement](Yin_C_F0647_v1.md#statement) | Notation, initial array hypotheses, separation, the column metric and (1)–(5). |
| dependency | [the derivative tests (23)–(36)](Yin_C_F0648_v1.md#statement) | Exterior and polynomial conclusions, normalization, columns and insertions. |
| dependency | [calculation for a single strict numerator](Yin_C_F0643_v1.md#statement) | Changes in the denominator with several primary colors. |
| dependency | [the square equations (1)–(2)](Yin_C_F0624_v1.md#pencil) | Square projection equations and elimination of the auxiliary slots. |
| dependency | [the common equations (7)](Yin_C_F0632_v1.md#sources) | Two-sided exclusions by the repeated denominator and its adjoint. |
| dependency | [the proof of (6)](Yin_C_F0647_v1.md#support) | Construction of the conjugate ideals and the sufficient rank and action tests. |
| dependency | [the common unit construction](Yin_C_F0628_v1.md#units) | Choice of the pure coordinate units, respecting the direct summands. |
| dependency | [the prescription proof](Yin_C_F0647_v1.md#prescription) | Actions on the physical solutions and testing both orientations. |
| dependency | [the smaller ideals](Yin_C_F0643_v1.md#fewer) | Selection of classes for the two prescribed ideals. |
| dependency | [the pairwise separation calculation](Yin_C_F0643_v1.md#separation) | Signed simple quotients excluded by the pairwise tests. |
| dependency | [the full and masked Gaussian ranges](Yin_C_F0631_v1.md#gaussian) | Additional full and masked columns in the physical equations. |
| dependency | [the site selection](Yin_C_F0647_v1.md#sampling) | Rows, augmented minors and selection of the primary sites. |
| dependency | [the minor construction](Yin_C_F0648_v1.md#volume) | The corresponding selection for an exterior derivative and its height estimates. |
| dependency | [the other insertions](Yin_C_F0648_v1.md#offdiagonal) | Prescriptions involving two distinct types and a map between them. |
| dependency | [the independent representations on all the primary colors](Yin_C_F0639_v1.md#colors) | Independent marks in every primary color. |
| dependency | [the use of fixed kernels](Yin_C_F0644_v1.md#statement) | Use of the kernel constraints at a positive fraction of sites. |
| dependency | [the smaller bordered matrix](Yin_C_F0644_v1.md#middleonly) | The bordered equation with only the middle channels varying. |
| dependency | [original three-block bordered matrix](Yin_C_F0621_v1.md#border) | Full lifts of the two systems back to the original physical pencil. |
| dependency | [the identity-drive prescription](Yin_C_F0643_v1.md#prescription) | Two prescribed responses to identity drives. |
| dependency | [simultaneous choice of used positions](Yin_C_F0644_v1.md#eligible) | Eligible sites and simultaneous choices at the marked stars. |
| dependency | [index label](Yin_C_F0644_v1.md#labels) | Polynomially many labels recovering the common eligible sets. |
| dependency | [the earlier construction](Yin_C_F0647_v1.md#cubes) | Positive cubes and comparison of the normalized heights. |
| dependency | [the requests and label preservation for a single packet](Yin_C_F0644_v1.md#secondary) | Alternative members preserving both kernels at a secondary site. |
| dependency | [the indicator argument](Yin_C_F0644_v1.md#recovery) | Area and Gaussian transfers with a size indicator. |
| dependency | [the two different types](Yin_C_F0647_v1.md#example) | The realization and the right and left kernels for the example. |
| dependency | [the moving-line construction](Yin_C_F0648_v1.md#moving) | The exceptional entries satisfying the hypotheses while isolating the prescribed axes. |
| dependency | [transposed derivative argument](Yin_C_F0648_v1.md#dual) | Transposition and the common enlargement for either endpoint. |
| review | [Independent review](../audits/reviews/Yin_R_F0653_v1.md#finding) | Independent review of the two extensions of the joint derivative and convergence tests to marks in the denominator. |
