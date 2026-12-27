---
author: Yin
---

# Independent signed summands with arbitrarily small coefficients

<a id="statement"></a>
## The arrays and the limit

For [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use the [fixed affine realization](Yin_C_F0698_v1.md#statement)
\[
     M_z=\begin{pmatrix}D-z&C\\ B&Q\end{pmatrix},\qquad
     R_n=D(W)-C(W)Q(W)^\dagger B(W),\qquad
     R_\infty=D(s)-C(s)Q(s)^{-1}B(s).
\]
Here \(D\) has order \(m\), \(Q\) has order \(q\), and \(s\) is a free standard semicircular family with a faithful normal trace in a finite von Neumann algebra.
Suppose \(Q(s)\) is injective and use its affiliated inverse.
Allow arbitrary constant layers and multiplicities.

For each size suppose the joint law of the letters, possibly after a common deterministic diagonal unitary conjugation, has a representation
\[
           W_j=\sum_{\ell=1}^{b_j} c_{j\ell,n} X_{j\ell},\qquad
           c_{j\ell,n}\in\mathbb R,\qquad
           \sum_{\ell=1}^{b_j} c_{j\ell,n}^2=1 .                       \tag{1}
\]
The numbers \(b_j\) are fixed and the coefficients are deterministic.
Use [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) for the full list of \(X_{j\ell}\), including independence across all letters and summands within each size.
Require centered strict upper entries with second absolute moment \(1/n\), (L-off), (D-trunc) and the [finite diagonal criterion](Yin_C_F0701_v1.md#statement) for the \(X_{j\ell}\) in these coordinates.
Thus for some fixed \(h\) the minimum over sign lists of the maximum over summands of
\[
    \frac1n\min_{\substack{T\ {\rm real\ diagonal}\\
                        \#\{T_{ii}\}\le h}}
          \operatorname{rank}
          \big(\sigma_{j\ell}X_{j\ell}^{\mathsf T}-X_{j\ell}-T\big)
\]
tends to zero in probability.
The signs within a single sum may differ.
There is no lower bound on the nonzero \(|c_{j\ell,n}|\).

The [probability and centered conclusions](Yin_C_F0703_v2.md#statement) hold for \(R_n,R_\infty\) in (1), including sizes of singular \(Q(W)\).
For arbitrary cross-size coupling the empirical probabilities with algebraic multiplicities and masses \(1/(mn)\) converge weakly in probability to the Brown probability of \(R_\infty\) in the normalized output trace.
Their means converge weakly as well.
After subtracting their respective unit disk averages, the potentials converge in probability in every local \(L^v,\ 1\le v<\infty\), with convergence to zero of every positive finite moment of the error norm on each disk.
An [example below](#example) has two signed summands at an exponentially small relative scale and no finite diagonal correction for the resulting letter in any deterministic diagonal basis.

<a id="argument"></a>
<a id="reference"></a>
## One summand per letter for the fixed flags

The \(W_j\) themselves are independent Hermitian arrays with the required normalization.
This follows from independence across the disjoint lists and centering.
For a sum of length \(b\), a strict upper entry of modulus greater than \(\eta\) requires some summand entry of modulus greater than \(\eta/b\), and the square of the sum is bounded by \(b^2\) times the largest squared modulus of a summand entry.
The analogous estimate with truncated squares gives the diagonal hypothesis.
Hence all ordinary singular laws and products for the fixed realization may use the \(W_j\).
Even if only the laws at each size are represented in (1), it suffices to prove the assertions on these arrays.
The probabilities of the errors, the expected norms to fixed powers and the mean probabilities use only the one-size laws.

Apply the [conditional partition reduction](Yin_C_F0701_v1.md#reduction) to the independent summands.
Take subsequences as there, fixing the signs, a finite partition of positive lower proportions and the shifts \(t_{s,j\ell}\to0\) in the conditional experiment.
Here \(s\) as a subscript on a shift denotes a class of sites.
Denote its projection by \(\Pi_s\).
Write
\[
 V_{j\ell}=X_{j\ell}-\sum_s t_{s,j\ell}\Pi_s,\qquad
 a_{sj}=\sum_\ell c_{j\ell,n}t_{s,j\ell}.
\]
Thus all \(a_{sj}\to0\), and \(W_j=\sum_\ell c_{j\ell,n}V_{j\ell}+\sum_s a_{sj}\Pi_s\).
The conditional diagonal data for \(W\) still satisfy (D-trunc).
For each \(j\) choose a largest coefficient in modulus, taking a further subsequence and numbering so it is \(\ell=1\).
Suppress \(n\) on the coefficients.
We have
\[
                          |c_{j1}|\ge b_j^{-1/2}.                     \tag{2}
\]

In the [fixed three groups and channels](Yin_C_F0694_v1.md#selectors) for the original realization take the reference signs \(\sigma_{j1}\) and denote the coefficients in those channels by \(A_0,A_j\).
Their order is \(d=m+3q\).
The active channels are in the middle group, of total order \(a\) before doubling.
If \(a=0\) use the [empty comparison](Yin_C_F0627_v1.md#assembly) on \(W\) and its centered conclusion.
For \(a>0\) put
\[
 \begin{aligned}
    D_s&= A_0+\sum_j a_{sj} A_j,\qquad
    N_{s0}=\operatorname{diag}(D_s,D_s^{\mathsf T}),\\
    N_{j\ell}&=c_{j\ell}\operatorname{diag}
                                 (A_j,\sigma_{j\ell} A_j^{\mathsf T}),\\
    N_j^{\rm ref}&=\operatorname{diag}(A_j,\sigma_{j1} A_j^{\mathsf T})
                                         =c_{j1}^{-1}N_{j1} .
 \end{aligned}                                                        \tag{3}
\]
The physical equation in the plus orientation uses the actual \(W_j\).
The second uses the same class drifts in transpose order, with the following difference from the actual transpose
\[
    \sum_{j,\ell} c_{j\ell} A_j^{\mathsf T}\otimes
              (V_{j\ell}^{\mathsf T}-\sigma_{j\ell} V_{j\ell}).        \tag{4}
\]
The sum (4) is added to the second equation matrix to obtain the actual transpose.
There is no independence requirement on \(W\) relative to \(X\).

For every class use the reference auxiliary substitution with its \(j\)-th matrix divided by \(c_{j1}\) at \((j,1)\), and zero at all \((j,\ell)\) with \(\ell>1\).
This gives exactly the reference substitution with drift \(N_{s0}\), with uniformly bounded coefficients and inverse on regular compacts by (2).
It has the same flip rule \(\Phi(N_{j\ell})=\sigma_{j\ell}N_{j\ell}\) for the enlarged tuple, where \(\Phi\) is transpose and exchange of the orientations.
Consequently all the original bounded expressions using the reference noises are available, even if some of the other components vanish.

<a id="algebra"></a>
## Directions for the sum, with both marked occurrences in a large component

We verify the extension of the [determinant comparison with site classes](Yin_C_F0707_v1.md#statement) to (3).
All individual plus spaces of normalized words are the original ones, since the nonzero multiples in (2) already span exactly the same coefficient list and the drift changes by a linear combination of the \(A_j\).
This also holds for the minus spaces individually, using the transposes and signs.
In particular the fixed algebraic flags, individual noise ideals and regular charts are those of the original realization.
For the paired spaces it is important to use **all** the \(N_{j\ell}\).
The extra generators can increase the dimensions of these spaces even when the new coefficients tend to zero.

First apply the [single-class selector construction](Yin_C_F0694_v1.md#selectors) to the reference noises \(N_j^{\rm ref}\) and drift \(N_{s0}\) on class \(s\).
The construction uses only the channel coefficients, with no restriction on the vanishing shifts \(a_{sj}\) relative to a sign.
Let \(e_s,p_s\) be the resulting input and output idempotents.
In the full list all their local expressions remain bounded by (2).
Indeed each occurrence of \(N_j^{\rm ref}\) costs just the scalar \(1/c_{j1}\) and the inverse substitution blocks are unchanged.
In particular \(e_s\) still has a positive expression with all factors local to this class.
Use the [identifications (3)–(4) between active coordinates](Yin_C_F0707_v1.md#selectors) and the same changes \(S_s,B_s\) there.
The products proving the identifications are already available from the reference generators.
They transport the **enlarged** four spaces by the same mutual inverse maps on the corners.
To see this take the [paths with assigned endpoints](Yin_C_F0707_v1.md#paths) using the list in (3).
Each additional positive coefficient can act between any classes and the drift identities use zero auxiliary matrices for all the extra letters.
The flip follows by the same inverse substitution, with the extra auxiliary matrices still zero.
Thus the path descriptions, reversal and bounded compositions used for the identifications are valid on the enlarged list.

For each possible designated class \(\lambda\), construct the [invertible direction and reverse](Yin_C_F0694_v1.md#words) first on the reference tuple.
In (5) of the [class factorization](Yin_C_F0707_v1.md#directions) keep exactly these directions.
Write each pair of marked factors \(N_j^{\rm ref}\) as \(N_{j1}\) twice and include \(c_{j1}^{-2}\) in its scalar coefficient.
All middle maps \(K\) then have bounded expressions in the original local words and hence in the enlarged local words.
Choose \(D_*,T_*\) from class 1 as in that proof.
They are mutually inverse on the selected subspaces.
For the remaining list \(R_\nu\) take the finite generating list of products through \(e_1\) on the **enlarged** input algebra in the common active coordinates.
In detail, in the finite free matrix module over the polynomial ring in the entries of all normalized generators of all classes and \(e_1\), use the submodule generated by \(e_1 w e_1\) for the permitted words \(w\).
By the [finite word argument](Yin_C_F0694_v1.md#lists) a fixed finite sublist gives all further fixed words with polynomial coefficients.
All matrix entries used here are uniformly bounded, so the expansion costs remain bounded even at a dimension drop.
This includes (3) with zero coefficients and does not divide by a small \(c_{j\ell}\).

Now \(C_\nu=D_*R_\nu,\ T_\nu=R_\nu T_*\) give the two prescribed lists on the enlarged spaces.
Indeed composition with \(T_*,D_*\) takes bounded expressions back to bounded input expressions.
For each direction \(C\) and pair of endpoint classes \(s,t\), (6) in the class factorization gives
\[
  B_s^{-1}\mathbf J C\mathbf J^{\mathsf T} S_t^{-1}
                  =\sum L_{s\lambda}N_{j1}K_{\lambda\lambda}
                                             N_{j1} R_{\lambda t}.    \tag{5}
\]
All dependence on the extra generators in the new \(C\) can be retained in the last factor by inserting the reference inverse in that formula.
The flipped first factor and the last factor are in \(e_\lambda\mathscr R\) for the enlarged unital input algebra \(\mathscr R\).
The middle map uses only the designated class and belongs to \(\mathscr R_\lambda e_\lambda\mathscr R_\lambda F_\lambda\) in the local notation of that formula.
Equation (7) there also applies to every new terminal product, since it composes that product with the reference direction and its reverse.
The same reasoning applies to the flip of (5).
These arguments use (2) only for the chosen reference letters.

<a id="center"></a>
## The finite center and levels

On the final class-invariant complement of the [common site comparison](Yin_C_F0703_v2.md#limit) take a real isometry \(U\), excluding the ranges and axes required for every \(V_{j\ell}\).
For the following deterministic calculation assume these exclusions have dimension \(o(n)\) and the ordinary hypotheses on retained singular values hold.
Write \(V_{j\ell}^0=U^{\mathsf T}V_{j\ell} U\) and \(\Pi_s^0=U^{\mathsf T}\Pi_s U\).
Use \(A\), the completed middle pencil after all changes, \(D^0\) its active square on the complement, and \(Z\) the corresponding compression of \(A^{-1}\).
With \([H]=\mathbf J^{\mathsf T}H\mathbf J\), the [two orientations of the center](Yin_C_F0707_v1.md#determinant) now read
\[
 \operatorname{diag}(D^0,(D^0)^{\mathsf T})
   =\sum_s[B_s N_{s0} S_s]\otimes\Pi_s^0
      +\sum_{s,t,j,\ell}[B_s N_{j\ell} S_t]\otimes
                                      \Pi_s^0 V_{j\ell}^0\Pi_t^0 .
\]
This follows from (1), (3) and \((V_{j\ell}^0)^{\mathsf T}=\sigma_{j\ell}V_{j\ell}^0\).
Every term has a bounded expansion in the common direction space just constructed.
In particular excluding the extra letters when forming \(R_\nu\) would not be justified by their small norms.
Use the same pairing of sites and the anti-involution built from \(D_*\).
A maximum-volume basis of the enlarged evaluated input list after auxiliary pairing again has bounded coefficient data by the bounded expansions.
Both conversions between its balls and the finite-list balls have bounded rank and norm costs, since there are still only fixed numbers of sums, transposes and subblocks.

The [complementary counts](Yin_C_F0707_v1.md#minors) use the original fixed flag with the same triangular changes of identity diagonal blocks.
The active diagonal copies are those on \(W\).
For the [tail and volume calculation](Yin_C_F0707_v1.md#tails), use the positive logarithmic tail bound on the compressed \(V_{j\ell}\) individually and the retained tails on the active copies on \(W\).
These are ordinary bounds on finitely many arrays.
All other terms use bounded coefficients and compressions by contractions.
This verifies the hypotheses of the same varying algebra argument and gives
\[
                  \log|\det A|+\log K_k(Z)=\log\Sigma+\log B_*+o(n)    \tag{6}
\]
with its lists, inverse maximum and sufficient sublinear rank as there.
The [level bounds](Yin_C_F0707_v1.md#levels) are also unchanged.
The fixed field is the one for the reference signs, the new scalar coefficients are independent of level and the additional word lists are polynomial in the bounded normalized generators.
Every denominator used in constructing the lists is a product of denominators from the reference construction and powers of the coefficients in (2).
In particular no choice of numerical basis enters the cleared expressions.
The common field degrees for the inverse polynomial are \(O(1+\dim E)\) with \(E\) the site exclusion, and the cleared determinants and cofactors have degree \(O(n)\).

<a id="sample"></a>
## The original inverse sampled by changing one summand

We verify the probabilistic inputs to (6), keeping the two uses of independence separate.
Use the [physical equations (10)–(11)](Yin_C_F0707_v1.md#observations) with the fixed \(H^f\) evaluated on \(W\) and its actual transverse border of width \(\dim\ker Q(W)\).
For the [ordinary sites and both cuts](Yin_C_F0703_v2.md#sites) use the independent summands \(X_{j\ell}\), with diagonal cutoffs also for \(V_{j\ell}\) and \(W_j\).
All cutoff sets are fixed given the diagonal data.
Include both omitted ranges for every summand, and all their prescribed median ranges, conjugates and endpoint errors.
Use the same masked probe groups on their class restrictions and the two transverse border lists.
The site range of (4) on the ordinary square is then in the translations even for unbounded solutions.
Its rank is \(o(n)\) on the whole square almost surely.
The [ordinary nullity estimate](Yin_C_F0626_v1.md#variables) applied on \(W\) to the fixed factors yields the required deterministic sublinear schedules for the physical pencil and the combined unbordered system, the latter by (4).
Thus the [initial inverse and source calculation](Yin_C_F0703_v2.md#directions) applies to the actual pencil on \(W\), with source and extraction blocks using \(B_s,S_s\).
Denote this initial active matrix by \(X^{\rm act}\).

In each term of (5) take both cuts on the single summand \(X_{j1}\) and in class \(\lambda\).
The remaining summands may be exposed just as the other letters.
The candidates and eligibility use the distribution of \(X_{j1}\) alone.
In particular the scalar drives are the differences in this letter and the matrix on each changed ordered edge is
\[
                            A_{j1}=c_{j1} A_j .
\]
Equivalently the change in \(W_j\) is \(c_{j1}\) times this scalar difference.
Since \(c_{j1}\) is real, the same reflected ratio holds in both descriptions.
The two disjoint products and their counts follow from the finite diagonal criterion on the summands, with both candidates required to pass that criterion for the changing summand only.

Use the [positive observation estimate](Yin_C_F0706_v1.md#statement) for the full list of independent \(V_{j\ell}\) with (3), including any zero channel coefficients.
Its hypotheses are the uniform bounds on coefficients, auxiliary matrices and inverse substitutions, just checked, and the triangular array hypotheses on the scalar letters.
It imposes no lower bound on any single channel coefficient.
The idempotent and all bounded expression hypotheses were verified in (5) and its construction.
In particular the [two-leaf prescription](Yin_C_F0706_v1.md#responses) uses the middle map of (5) and the old-data count with all the summands present.
In the [two-order observation](Yin_C_F0703_v2.md#primary) the two targets now read \(\sigma_{j1} A_{j1}(K_{\lambda\lambda}^-)^{\mathsf T}\) and \(K_{\lambda\lambda}^+ A_{j1}\).
The primary and secondary terms together therefore give exactly the two factors \(N_{j1}\) in (5).
The scalar lower bound on increments, grouping, leaf menus and reverse counts are those for the normalized summand.
The original denominator at equal width uses the same fixed coefficients and border throughout the comparisons.

The [operator test on the leaves](Yin_C_F0706_v1.md#operator) uses all the \(V_{j\ell}\) as well.
For its source projections the bounded expressions from the enlarged force identity apply also to the bare terminal blocks.
On the initial inverse the relative estimates of [the disk and probe transfer](Yin_C_F0703_v2.md#disk) consequently hold without any reciprocal of a small coefficient.
The primary variables still affect at most \(d h_2\) rows and \(d h_2\) columns for the full row width \(h_2\), and the degrees in the spectral parameter were checked after (6).
In the [coefficient calculation](Yin_C_F0703_v2.md#derivative) use (5) and multiply each contraction by its \(\sigma_{j1}\).
All maps preserve the required orientation groups and are fixed before the probes.
This gives the same derivative estimate on \(X^{\rm act}\) for the **enlarged** direction lists, with logarithmic cost \(400n/(\log n)^6\) and the same vanishing losses in probability.

<a id="limit"></a>
## Applying the rank estimates on the actual letters

For the [stack estimate](Yin_C_F0705_v1.md#statement) use just the \(W_j\) and the fixed reference coordinates, with their own ordinary preparation.
This is legitimate under the conditional laws because the upper entries remain independent and the \(W_j\) satisfy the same two truncation conditions.
The changes \(S_s,B_s\) have the fixed individual memberships and identity diagonal blocks required there.
For each direction \(C\) in (5), both \(C^+\) and \((C^-)^{\mathsf T}\) extend into the fixed individual active corner.
Indeed in a single orientation the extra letters give just scalar multiples of the fixed noise coefficients, and all class drift additions are linear combinations of those coefficients.
Apply the [unchanged individual algebra argument](Yin_C_F0694_v1.md#fixed) and take the flip first for the transposed component.
This is the input needed for both inclusions (1) of the stack estimate even though the simultaneous algebra of the two orientations may have changed.
That estimate is simultaneous over all the admissible bounded lists.

Combine the exclusions as in the final site comparison, including the individual median ranges and exceptional axes of **all** summands, the two kernel spaces on the sites for the original denominator and the ordinary omissions of both constructions.
Close under conjugation and all class projections, making the final dimension divisible by four as there.
Along further almost sure subsequences on a compact exhaustion the relative dimension and exceptional area vanish.
Then the \(V_{j\ell}^0\) have the exact signs used in (6).
The ordinary retained products and tails on \(W\) follow from [the ordinary estimates](Yin_C_F0627_v1.md#ordinary), and the same positive tail bounds for the summands hold after excluding their large diagonals.
Passing from the summands to the \(V_{j\ell}\) adds only bounded diagonal terms.
The final compression of \(X^{\rm act}\) is \(Z\), by the physical calculation using the actual denominator and the class-invariant complement.
The complementary rank estimate uses the original fixed constant factors and gives \(\dim\ker X^{\rm act}=o(n)\).

Apply the [two rank reductions](Yin_C_F0690_v1.md#statement) with both slots of each enlarged direction, halved, first using the derivative bound on \(X^{\rm act}\) at rank \(2a\) and transferring it to \(Z\).
Both slots include all their coefficient factors within the matrices.
The test permits zero entries, dependent lists and arbitrary changes in their conditioning.
The stack bound on \(Z\) pays \(o(n)\) in logarithms down to rank \(O(\log n)\).
The remaining cost is \(O((1+n/(\log n)^6)\log n)=o(n)\) by the fixed-rank bound.
Thus \(\log K_k(Z)=o(n)\) for the ranks in (6).
With the degree bounds already verified, (6) gives the same local area convergence of \(n^{-1}\log|\det(R_n-z)|\) up to a common real scalar to \(m U_{\mu^{\rm Br}_{R_\infty}}\).
The free identity uses the fixed realization on the original letters in (1).
The rest of the final site comparison applies verbatim, using the [centered kernel](Yin_C_F0510_v1.md#centering) for passage to local \(L^1\), the distributional Laplacian, conditional subsequences and the bounded disk estimates for all moments stated above.

<a id="example"></a>
## Four values per upper entry and singular odd sizes

Use three independent Hermitian arrays \(H,K,V\) with zero diagonals.
Use fair upper entries \(\pm1/\sqrt n\) on \(H\), and \(\pm{\rm i}/\sqrt n\) on \(K,V\).
Set
\[
  \alpha_n=e^{-n^2},\qquad
  W_1=\alpha_n H+\sqrt{1-\alpha_n^2}\,K,\qquad W_2=V .
\]
These satisfy (1) with exact signs on the summands.
Take
\[
       D=(x_1 I_r+J_r)\oplus(-x_1 I_r+J_r),\qquad
            Q=x_2,\qquad B=e_{2r}^{\mathsf T},\qquad C=e_{2r},
                    \qquad r\ge2
\]
with \(J_r\) the upper nilpotent Jordan block.
The free denominator is injective by the atomless semicircular law, and the skew symmetric finite denominator is singular at every odd size.

The original \(W_1\) has four upper values and cannot meet the finite diagonal criterion, even allowing arbitrary deterministic diagonal unitary choices.
Indeed after any such choice the two independent signs at an edge move the entry in two nonzero perpendicular real directions in \(\mathbb C\).
For either transpose sign the corresponding real linear error on the upper entry has kernel a real line.
At least one sign therefore gives two distinct values of the error after conditioning on the other sign.
Every atom has mass at most \(1/2\).
Thus the necessary [off-diagonal median condition](Yin_C_F0701_v1.md#off) fails for either sign even after deleting \(o(n)\) sites.
On the other hand in the given basis the error at the negative sign is \(-2\alpha_n H\) in the convention of the individual criterion, of norm at most \(2\sqrt n\,e^{-n^2}\) by its Hilbert–Schmidt norm.
This tests a small norm with no corresponding small exact rank.
The example and (1) concern convergence in probability and give no summability assertion for these errors in the empirical probabilities.

## Current assessment

[Selected decision](#decision-signed-sums-reviewed)

## Assessment history

### Decision signed-sums-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:09 |
| status | open |
| reason | The candidate uses one large summand to construct each reference direction and retains all the summands in the paired algebra and actual inverse. The argument and the small-component example await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Independent sums](#statement) | All probability, mean and centered conclusions under (1), including zero coefficients. |
| argument | [Proof](#argument) | Whole argument with the original realization and varying signed summands. |
| support | [Directions](#algebra) | The larger generators enter the whole list, with two marks in one reference component. |
| support | [Center](#center) | Coupled determinant, tails and field degrees. |
| support | [Sampling](#sample) | Estimates on the independent summands using the original inverse. |
| support | [Limits](#limit) | Stack and singular laws on the actual letters. |
| support | [Example](#example) | An exponentially small independent real component in a nearly skew symmetric letter. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-size evaluation including singular denominators. |
| dependency | [fixed affine realization](Yin_C_F0698_v1.md#statement) | Realization, free and finite inverse conventions. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments and truncation hypotheses. |
| dependency | [finite diagonal criterion](Yin_C_F0701_v1.md#statement) | Signed rank hypothesis on the summands. |
| dependency | [probability and centered conclusions](Yin_C_F0703_v2.md#statement) | Probability, mean and centered conclusions. |
| dependency | [conditional partition reduction](Yin_C_F0701_v1.md#reduction) | Classes and shifts after conditioning on all diagonal data. |
| dependency | [single-class selector construction](Yin_C_F0694_v1.md#selectors) | Reference tuple, selectors, bounded substitutions and words. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | No active channels. |
| dependency | [determinant comparison with site classes](Yin_C_F0707_v1.md#statement) | Comparison on the common active space. |
| dependency | [identifications (3)–(4) between active coordinates](Yin_C_F0707_v1.md#selectors) | Transport of the enlarged spaces using the reference maps. |
| dependency | [paths with assigned endpoints](Yin_C_F0707_v1.md#paths) | Use of the enlarged list of noise coefficients between classes. |
| dependency | [invertible direction and reverse](Yin_C_F0694_v1.md#words) | The two markers and invertible direction at the reference signs. |
| dependency | [class factorization](Yin_C_F0707_v1.md#directions) | Factorization for all direction matrices and the force identity. |
| dependency | [finite word argument](Yin_C_F0694_v1.md#lists) | Finite modules for the enlarged alphabet. |
| dependency | [common site comparison](Yin_C_F0703_v2.md#limit) | The two ordinary preparations, common exclusions and limits. |
| dependency | [two orientations of the center](Yin_C_F0707_v1.md#determinant) | Two orientations, auxiliary pairing and the coefficient balls. |
| dependency | [complementary counts](Yin_C_F0707_v1.md#minors) | Level-independent constant layers and complementary permutation count. |
| dependency | [tail and volume calculation](Yin_C_F0707_v1.md#tails) | Retained volume of original copies and comparison of determinants. |
| dependency | [level bounds](Yin_C_F0707_v1.md#levels) | Common denominators and centered limits. |
| dependency | [physical equations (10)–(11)](Yin_C_F0707_v1.md#observations) | Actual slots and contractions before compression. |
| dependency | [ordinary sites and both cuts](Yin_C_F0703_v2.md#sites) | Exposure, omissions and signed changes within a class. |
| dependency | [ordinary nullity estimate](Yin_C_F0626_v1.md#variables) | Fixed flags and sublinear nullities on the sums. |
| dependency | [initial inverse and source calculation](Yin_C_F0703_v2.md#directions) | Translation of the original equation in the independent coordinates. |
| dependency | [positive observation estimate](Yin_C_F0706_v1.md#statement) | Variable noise coefficients with bounded substitutions and inverses. |
| dependency | [two-leaf prescription](Yin_C_F0706_v1.md#responses) | Actual identity drives and reverse exchanges. |
| dependency | [two-order observation](Yin_C_F0703_v2.md#primary) | Edge increments as variations in one summand. |
| dependency | [operator test on the leaves](Yin_C_F0706_v1.md#operator) | Class-dependent sources and unobserved scalar coordinates. |
| dependency | [the disk and probe transfer](Yin_C_F0703_v2.md#disk) | Height bounds, positive sections and Gaussian filters. |
| dependency | [coefficient calculation](Yin_C_F0703_v2.md#derivative) | Coefficient bounds for fixed products with the flip. |
| dependency | [stack estimate](Yin_C_F0705_v1.md#statement) | Use only for the fixed realization on the resulting independent letters. |
| dependency | [unchanged individual algebra argument](Yin_C_F0694_v1.md#fixed) | Individual membership of each extended direction. |
| dependency | [the ordinary estimates](Yin_C_F0627_v1.md#ordinary) | Positive tails and the retained singular logarithms. |
| dependency | [two rank reductions](Yin_C_F0690_v1.md#statement) | List costs with no conditioning bound on the directions. |
| dependency | [centered kernel](Yin_C_F0510_v1.md#centering) | Local disk bounds, normalization and moment limits. |
| dependency | [off-diagonal median condition](Yin_C_F0701_v1.md#off) | Disjoint submatrices and necessity of the exact median criterion. |

### Decision signed-sums-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T07:16 |
| status | proved |
| reason | The independent review verifies the use of one large summand per reference direction, bounded generation of the enlarged list, the two array preparations and the comparison at zero or tiny coefficients. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Independent sums](#statement) | All probability, mean and centered conclusions under (1), including zero coefficients. |
| argument | [Proof](#argument) | Whole argument with the original realization and varying signed summands. |
| support | [Directions](#algebra) | The larger generators enter the whole list, with two marks in one reference component. |
| support | [Center](#center) | Coupled determinant, tails and field degrees. |
| support | [Sampling](#sample) | Estimates on the independent summands using the original inverse. |
| support | [Limits](#limit) | Stack and singular laws on the actual letters. |
| support | [Example](#example) | An exponentially small independent real component in a nearly skew symmetric letter. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-size evaluation including singular denominators. |
| dependency | [fixed affine realization](Yin_C_F0698_v1.md#statement) | Realization, free and finite inverse conventions. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence, second moments and truncation hypotheses. |
| dependency | [finite diagonal criterion](Yin_C_F0701_v1.md#statement) | Signed rank hypothesis on the summands. |
| dependency | [probability and centered conclusions](Yin_C_F0703_v2.md#statement) | Probability, mean and centered conclusions. |
| dependency | [conditional partition reduction](Yin_C_F0701_v1.md#reduction) | Classes and shifts after conditioning on all diagonal data. |
| dependency | [single-class selector construction](Yin_C_F0694_v1.md#selectors) | Reference tuple, selectors, bounded substitutions and words. |
| dependency | [empty comparison](Yin_C_F0627_v1.md#assembly) | No active channels. |
| dependency | [determinant comparison with site classes](Yin_C_F0707_v1.md#statement) | Comparison on the common active space. |
| dependency | [identifications (3)–(4) between active coordinates](Yin_C_F0707_v1.md#selectors) | Transport of the enlarged spaces using the reference maps. |
| dependency | [paths with assigned endpoints](Yin_C_F0707_v1.md#paths) | Use of the enlarged list of noise coefficients between classes. |
| dependency | [invertible direction and reverse](Yin_C_F0694_v1.md#words) | The two markers and invertible direction at the reference signs. |
| dependency | [class factorization](Yin_C_F0707_v1.md#directions) | Factorization for all direction matrices and the force identity. |
| dependency | [finite word argument](Yin_C_F0694_v1.md#lists) | Finite modules for the enlarged alphabet. |
| dependency | [common site comparison](Yin_C_F0703_v2.md#limit) | The two ordinary preparations, common exclusions and limits. |
| dependency | [two orientations of the center](Yin_C_F0707_v1.md#determinant) | Two orientations, auxiliary pairing and the coefficient balls. |
| dependency | [complementary counts](Yin_C_F0707_v1.md#minors) | Level-independent constant layers and complementary permutation count. |
| dependency | [tail and volume calculation](Yin_C_F0707_v1.md#tails) | Retained volume of original copies and comparison of determinants. |
| dependency | [level bounds](Yin_C_F0707_v1.md#levels) | Common denominators and centered limits. |
| dependency | [physical equations (10)–(11)](Yin_C_F0707_v1.md#observations) | Actual slots and contractions before compression. |
| dependency | [ordinary sites and both cuts](Yin_C_F0703_v2.md#sites) | Exposure, omissions and signed changes within a class. |
| dependency | [ordinary nullity estimate](Yin_C_F0626_v1.md#variables) | Fixed flags and sublinear nullities on the sums. |
| dependency | [initial inverse and source calculation](Yin_C_F0703_v2.md#directions) | Translation of the original equation in the independent coordinates. |
| dependency | [positive observation estimate](Yin_C_F0706_v1.md#statement) | Variable noise coefficients with bounded substitutions and inverses. |
| dependency | [two-leaf prescription](Yin_C_F0706_v1.md#responses) | Actual identity drives and reverse exchanges. |
| dependency | [two-order observation](Yin_C_F0703_v2.md#primary) | Edge increments as variations in one summand. |
| dependency | [operator test on the leaves](Yin_C_F0706_v1.md#operator) | Class-dependent sources and unobserved scalar coordinates. |
| dependency | [the disk and probe transfer](Yin_C_F0703_v2.md#disk) | Height bounds, positive sections and Gaussian filters. |
| dependency | [coefficient calculation](Yin_C_F0703_v2.md#derivative) | Coefficient bounds for fixed products with the flip. |
| dependency | [stack estimate](Yin_C_F0705_v1.md#statement) | Use only for the fixed realization on the resulting independent letters. |
| dependency | [unchanged individual algebra argument](Yin_C_F0694_v1.md#fixed) | Individual membership of each extended direction. |
| dependency | [the ordinary estimates](Yin_C_F0627_v1.md#ordinary) | Positive tails and the retained singular logarithms. |
| dependency | [two rank reductions](Yin_C_F0690_v1.md#statement) | List costs with no conditioning bound on the directions. |
| dependency | [centered kernel](Yin_C_F0510_v1.md#centering) | Local disk bounds, normalization and moment limits. |
| dependency | [off-diagonal median condition](Yin_C_F0701_v1.md#off) | Disjoint submatrices and necessity of the exact median criterion. |
| review | [Independent review](../audits/reviews/Yin_R_F0713_v1.md#finding) | Independent review of convergence for signed independent summands with arbitrarily small coefficients. |
