---
author: Yin
---

# From an approximate relation on a triangular system to one signed pair of strict factors

<a id="statement"></a>
## A sample defect for two possibly different types

Use the [independent Hermitian arrays](Yin_C_F0592_v1.md#statement) with (L-off), (D-trunc) and arbitrary couplings over sizes for [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
Use a fixed finite extension of the level field, a finite family of square tuples with invertible substitutions and [strict triangular flags](Yin_C_F0424_v1.md#statement) and compact regular regions on their sheets.
Use \(0\) for the drift index, \(1,\ldots,g\) for noises, and an overbar on a site array for entrywise complex conjugation.
Channel coefficients are evaluated at the level, with no conjugation of that level.
Write \(T(W)=I_n\otimes T_0+\sum_{j>0}W_j\otimes T_j\) for a tuple \(T\).
A strict type is called constant if it has a representative with complex constant coefficients by two channel changes.
Equivalent tuples have the same active letters, those with nonzero noise coefficient.

Take a fixed first tuple \(P\), of order at most \(N\).
Suppose the noise images of \(P\) span its output and every simple quotient is among given nonconstant strict types \(T\) on the first flag.
Here and below use equal input and output subpairs and their quotients, as in [the simple quotient calculation](Yin_C_F0631_v1.md#notation).
We require the properties also at limiting regular points.
Take a second tuple \(V\), of order at most \(N\), in bounded upper triangular coordinates.
It can vary with the sample and level.
Each of its diagonal layers is one fixed strict representative from a prescribed second flag, evaluated at that level.
Repetitions, omissions and arbitrary uniformly bounded off-diagonal coefficients are allowed.
The same is true with uniformly bounded equivalences and inverses on the diagonal layers.
In particular the [bounded flag construction](Yin_C_F0671_v1.md#layers) permits the observable quotients of any fixed tuple having that flag.

Form a finite list.
For each of the designated first types \(T\), take all signings \(\sigma\) on its active letters such that \(T^\sigma=(T_0,\sigma_1T_1,\ldots,\sigma_g T_g)\) is equivalent by two channel changes to a type on the second flag.
Signs at inactive letters have no effect.
Use the following deterministic choices for every member of this list.

* Minimize [the phase distance](Yin_C_F0647_v1.md#statement) for these signs on the active letters, writing the minimum as \(a_n(T,\sigma)\).
  Thus the summands for \(i\ne l\) before division by \(n^2\) are
  \[
               1-\operatorname{Re}\big(\sigma_j\bar\lambda_i\lambda_l
                                      n\mathbb E[(W_j)_{il}^2]\big).
  \]
  Conjugate \(W\) by a diagonal unitary whose squares are \(\bar\lambda_i\) for a minimizing list.
  Call the result \(X\).
* Apply [the direction median gauge](Yin_C_F0584_v1.md#phase) to \(X\) using any one fixed active letter of \(T\) with its indicated sign.
  Write \(\widehat W\) for the result.
  The definitions by the weighted phases, the \(0.99\) quantile and the coordinate medians make sense for all these arrays, with fixed choices in ties and unit projection of zero taken as one.
  We use the accuracy assertions about these choices only along sequences with \(a_n(T,\sigma)\to0\).

For \(0<\alpha<1\) set
\[
\begin{split}
 \mathcal L(T)&=\{(G,S):\ \max(\|G-I\|,\|S-I\|)\le1/2,\quad
                               GT_j=T_j S\quad(j>0)\},\\
 d_{n,\alpha}(T,\sigma)&=
  \min\left(1,\ \min_{(G,S)\in\mathcal L(T)}
       s_{\lfloor\alpha n\rfloor+1}^{\downarrow}
         \big(T^\sigma(\overline{\widehat W}) S-GT(\widehat W)\big)\right).
                                                               \tag{1}
\end{split}
\]
Repeat channel matrices at all sites.
The set is compact and contains the identity pair.
This definition does not require the two strict types to be transposes of each other.
In particular the two near-identity matrices are separate.
After multiplication on the right by \(S^{-1}\), the matrix tested in (1) is
\[
   I_n\otimes(T_0-GT_0S^{-1})
           +\sum_{j>0}(\sigma_j\overline{\widehat W_j}-\widehat W_j)
                                                        \otimes T_j . \tag{2}
\]

Here is the quantitative implication.
Put \(h=(\log n)^3\).
For a sequence of positive \(b\le e^{-h}\) write \(L\equiv_b L'\) for equality up to rank \(o(n)\) and operator norm error \(b n^{O(1)}\).
Use the same notation with other positive scales below.
Work along any sequence passing the simultaneous tests specified in the proof.
They hold almost surely eventually at each fixed tolerance, uniformly on the regular compact sets after the finite exclusions below.
Suppose site-diagonal maps \(R,D\) from the respective first channel spaces to the second satisfy
\[
               V(\bar W)R\equiv_b D P(W),\qquad
          \#\{i:\max(\|R_i\|,\|D_i\|)\ge c\}\ge c n                 \tag{3}
\]
for a fixed \(c>0\).
No initial upper bound on the site maps is required.
On a subsequence some one member \((T,\sigma)\) of the list satisfies
\[
      a_n(T,\sigma)\longrightarrow0,\qquad
        T^\sigma(\overline{\widehat W}) S\equiv_{b^\kappa} G T(\widehat W),
             \qquad \kappa=(N+1)^{-2},                               \tag{4}
\]
with \((G,S)\in\mathcal L(T)\) tending to the identity pair.
Thus for every fixed \(\alpha>0\) as in (1), eventually along that subsequence
\(d_{n,\alpha}(T,\sigma)\le b^{\kappa/2}\).
If the list is empty there is no such sequence in (3).
All the assertions concern existence at each level, with uniformity obtained by permitting arbitrary choices of points along the testing sequence.

When \(P\) comes from an invariant part of a first fixed tuple and \(V\) from the transposed opposite tuple, one may also test the comparison with the roles of the orientations reversed.
For this take transposed representatives on the other flag, use \(\bar W\) as first array and the conjugate gauges.
The [reversal below](#reverse) identifies the resulting defect with a test of (1) in the original order when the two full flags agree before transposition.

<a id="argument"></a>
<a id="sites"></a>
## One strict row against a system

Use strict representatives over the fixed extension.
Besides the regularity of the given flags, exclude rank losses in the coefficient spans, strict noise margins, simple quotient tests and linear intertwining systems for **all** the strict representatives and their signings.
Include these exclusions for the fixed layers of \(P\).
The [strict pair lemma](Yin_C_F0424_v1.md#pairs) shows that a nonzero solution of the two-map intertwining equations between two strict tuples is invertible on both sides.
Indeed a nonzero map must be onto by strict expansion on its image and nonshrinkage on its kernel, and the kernels constitute an equal subpair of the strict source.
Thus a fixed signing giving an equivalence at a limiting regular point gives one over the field by the linear rank test.
Use bounded representatives of these equivalences with bounded inverses by deleting finitely many more points.
In particular a constant type cannot be equivalent to a signing of a nonconstant one at these levels.
All limits below may be taken on a single compact chart.

We will use the simultaneous implication [for arbitrary site weights (6)](Yin_C_F0671_v1.md#validation) in two forms.
Before any signing, take all signs in that calculation equal to one, and call the phases \(a_{il,j}^0\).
They have modulus one, with conjugate phases on reversed pairs.
No closeness of these phases to one is used in this form.
In detail, in [the finite-parameter estimate (7)](Yin_C_F0584_v1.md#switch) the lower probability for a discrepancy uses the tilted mass \((2+o(1))/n\) off \(o(n^2)\) pairs and the [coordinate median inequality](Yin_C_F0554_v1.md#validation).
The mass uses only (L-off), centering and the stated variances, since the independent difference has mean squared modulus \(2/n\), the lower cutoff discards at most \(1/n^2\), and the upper cutoffs can tend to zero slowly.
The median inequality uses only unit directions and applies also with the above tie rule.
The matching, bit estimate and [elimination of training weights](Yin_C_F0584_v1.md#rectangle) use only those bounds and independence on disjoint rectangles.
Thus the proof of (6) there, including the use of \(2g+1\) copies sharing the training data, gives the implication unchanged without the assertion about the limit of the phases.
The second use is on the first gauged array \(X\), with the specific signs of a member of the finite list and only its active letters.
Here \(a_{il,j}=1+o(1)\) off \(o(n^2)\) pairs along \(a_n(T,\sigma)\to0\) by the weighted difference estimate there.
Use the gauges and the corresponding tests for the finite list simultaneously.

Consider a strict tuple \(A\) and a fixed tuple \(B\) with invertible substitution, and a relation
\[
                      A(\bar W)R'\equiv_u D' B(W).                     \tag{5}
\]
In this calculation \(u\) tends to zero faster than any power of \(1/n\).
Suppose on a fixed positive fraction of sites at least one of the block norms of \(R',D'\) exceeds \(v\), where \(w=u/v\) also tends to zero faster than any inverse polynomial.
Take \(B=P\) or one of its strict layers.
In the first case its noise images span the output.
In the second case the same is true if the layer is noisy.
For now suppose at least one of \(A,B\) has noise.
Applied entrywise, the first validation test gives
\[
            D'_i B_j=a_{il,j}^0 A_j R'_l+O(u n^{O(1)})\qquad(j>0)    \tag{6}
\]
on all but \(o(n^2)\) ordered pairs.
The diagonal of (5) need not be controlled in this step.
If \(A\) is noiseless then (6) and the horizontal margin of \(B\) give \(D'\equiv_u0\), and (5) with the invertible drift of \(A\) gives \(R'\equiv_u0\).
If \(B\) is noiseless start with the vertical margin of \(A\).
These conclusions contradict the positive fraction above \(v\).
Products with a fixed number of the arrays preserve the indicated precision, since cutting them at norm \(n\) costs rank \(o(n)\) by their tight singular laws.

For two noisy tuples remove \(o(n)\) sites to leave all but \(o(n)\) good neighbors at each remaining site in both orders.
Normalize by the maximum block norm on the remaining sites, setting the removed blocks to zero.
The maximum is at least \(v\), so the precision of (5) is now \(\equiv_w\).
The retained blocks are bounded by one and have a nonzero limiting second moment along a subsequence.
Indeed if a row block \(D'_i\) attains the maximum, some normalized \(D'_iB_j\) has norm bounded below by the horizontal margin.
By (6) all its good neighbors have \(R'_l\) bounded below after normalization.
Starting with a maximizing \(R'_l\) uses the vertical margin of \(A\).
This also gives the lower bound on both sides by applying the same argument to such a neighbor.

Use [the limiting site equations (12)](Yin_C_F0631_v1.md#graph) for (5) with these bounded maps.
They need no observation equation once a positive second moment is known.
Indeed the uniform squared error argument there applies to the bounded coefficients and site blocks with the same rank \(o(n)\) and vanishing norm error.
It uses uniform integrability of the squared singular values after truncation, and concentration with both orientations of each unordered pair on the bounded nets.
It gives the drift equation and the two noise equations there with \(A,B\) in place of \(V,P\).
The essential spans of the kernels and ranges, nonshrinkage of \(B\) and strict expansion of \(A\) then give surjections onto \(A\) almost surely for the limiting maps.
The joint noise kernel of \(A\) is zero.
Thus the kernel on the input side is fixed by the common row space of the noise products, its coefficient span is the output kernel, and the quotient of \(B\) by that pair is strict.
These are exactly the steps of that proof up to identification of the quotient.
Use [the two-type argument](Yin_C_F0643_v1.md#separation) as in [the flag comparison](Yin_C_F0647_v1.md#prescription) on this quotient and \(A\).
It gives, after passing to a subsequence, a signed equivalence between a simple quotient of \(B\) and \(A\) with phase distance tending to zero.
In particular their active letters coincide.
This inference holds even if some of the other layers of \(B\) use additional letters.

<a id="layers"></a>
## Selecting the row and then the column

Pass to fixed layer lists and use bounded channel changes to put the diagonal tuples in the chosen representatives.
These operations preserve the positive fraction in (3) after decreasing \(c\).
We select twice using the same following sequence of thresholds, with starting value \(u_0\),
\[
                  u_j=u_0^{1-j/(N+1)}\qquad (0\le j\le N).
\]
At either selection keep a subsequence so that the fractions of blocks above the respective thresholds have limits.

First take \(u_0=b\).
Starting at the bottom of \(V\), test row layer \(j\) of the two maps at \(u_j\).
Stop at the first positive limiting fraction.
Such a row exists by (3), since even \(u_N\) tends to zero and there are at most \(N\) rows of blocks.
All preceding rows of both maps are \(\equiv_{u_{j-1}}0\).
Thus the selected row equation is (5) with \(A\) the selected strict layer, \(B=P,\ u=u_{j-1},\ v=u_j\).
In fact the terms from the lower rows involve only fixed length sums of bounded channel coefficients times the arrays or identity acting on those rows.
Hence the normalization in the preceding section leaves the equation at precision \(u/v=b^{1/(N+1)}\), with blocks bounded by one and positive second moment.
We also learn that \(A\) is equivalent to \(T^\sigma\) for one member of the prescribed list with \(a_n(T,\sigma)\to0\).
Here it is essential to test the whole \(P\) before selecting any layer in it.

For the normalized equation now take \(u_0=b^{1/(N+1)}\).
Test the column layers of the two maps starting at the first layer of \(P\) and moving to the right.
There is again a first positive limiting fraction, since the maps are bounded with a positive limiting second moment.
Earlier columns cost precision \(u_{j-1}\), this time on the right of (5), since \(P\) is upper triangular.
The same reasoning applies to the selected strict layer \(B\) of \(P\), with the same strict \(A\) as before.
At least \(A\) is noisy.
After normalization we have precision \(u/v=b^\kappa\) with bounded maps and positive second moment on both sides.
Moreover \(A\) is equivalent to \(B^{\sigma'}\) for some signs \(\sigma'\) with phase distance tending to zero.

Both signings have the active set of \(A\), and \(\sigma'=\sigma\).
In fact fix one of these letters and use the two lists of minimizing phases.
Each list gives mean squared error \(o(1)\) between its signed phase products \(\sigma_j\lambda_i\bar\lambda_l\) and the ordered pseudovariances, since the latter have modulus at most one.
If the signs differed, the ratios \(r_i\) of the two phase lists would have \(r_i\bar r_l\) within mean squared error \(o(1)\) of \(-1\).
This is impossible since the average of \(r_i\bar r_l\) including the diagonal is nonnegative.
Consequently \(B\) is equivalent to the original \(T\).
The selected layer of \(P\) need not itself have been a simple quotient.
We have identified its type without assuming a splitting of an extension.

<a id="compare"></a>
## The site phases for an arbitrary signed equivalence

Use the fixed equivalences on this pair and apply the first deterministic site gauge and its conjugate on the two sides.
In the resulting coordinates the relation reads
\[
           T^\sigma(\bar X)R'\equiv_{b^\kappa} D'T(X) .                 \tag{7}
\]
The two maps are still bounded with positive second moments along a subsequence.
Write \(E=b^\kappa n^{O(1)}\) in norm estimates, permitting fixed extra polynomial factors.
Apply the second validation test to (7), giving
\[
                  D'_i T_j=a_{il,j}T_j R'_l+O(E) \quad(j>0)           \tag{8}
\]
on all but \(o(n^2)\) pairs with \(a_{il,j}=1+o(1)\).
Keep \(n-o(n)\) sites each having all but \(o(n)\) neighbors passing in both orders.

Within each of the two lists all retained blocks agree up to \(o(1)\), by common good neighbors and the two noise margins.
Their limits after a subsequence give an endomorphism pair of the limiting \(T\).
Indeed the noise equations follow from (8).
In (7) replace the maps by their limits, with rank \(o(n)\) on discarded sites and vanishing error in singular measure elsewhere by tightness.
The off-diagonal difference \(X_j-\sigma_j\bar X_j\) has expected squared Hilbert–Schmidt norm \(o(n)\) after suppressing the diagonal, by the first gauge.
Its full version tends to zero in singular measure on [the singular count tests](Yin_C_F0559_v1.md#shifts), including the deletion of the few large diagonal entries.
For this use of convergence along selected sequences one may impose concentration of each count at fixed threshold about its expectation by bounded rank changes on exposing successive upper rows.
Thus the drift discrepancy repeated \(n\) times tends to zero in singular measure, proving the drift equation.
By strict expansion the limiting pair consists of the same scalar identity on each side.
The scalar is nonzero by the second moment bound.
Divide both maps by this scalar.
On the retained sites both lists tend uniformly to identity, with uniformly bounded inverses.

We give the change to [the synchronization argument](Yin_C_F0584_v1.md#channel) when the tuple has no transpose identity.
Fix a retained reference \(r\).
For \(i\) retained take a common good neighbor \(l\) of \(i,r\) and put
\[
  p_{ij}=a_{il,j}/a_{rl,j},\qquad p_{rj}=1,\qquad
          L_i=D'_i(D'_r)^{-1},\qquad U_i=R'_i(R'_r)^{-1}.
\]
All \(p_{ij}\) tend uniformly to one.
The two orders of (8) and the conjugacy of the edge phases give
\[
             D'_i T_j=p_{ij}D'_r T_j+O(E),\qquad
             T_jR'_i=p_{ij}T_jR'_r+O(E).
\]
On each good pair \(i,l\) it follows that
\[
                   D'_rT_j=(a_{il,j}p_{lj}/p_{ij})T_jR'_r+O(E).
\]
The reverse pair replaces the scalar by its reciprocal.
The scalar tends uniformly to one and \(T_jR'_r\) is bounded below in norm for each active \(j\).
Consequently on the good pairs and for these letters,
\[
 \begin{split}
       &p_{ij}=a_{il,j}p_{lj}+O(E),\qquad D'_r T_j=T_j R'_r+O(E),\\
       &L_iT_j=p_{ij}T_j+O(E),\qquad T_jU_i=p_{ij}T_j+O(E).            \tag{9}
 \end{split}
\]
For the first identity on the second line use \(D'_rT_j=T_jR'_r+O(E)\) to the right of \(L_i\) and then cancel \(R'_r\).

Choose a basis \(C\) of noise columns and a basis \(B_0\) of noise rows, the latter written as rows.
Take them over the field.
Use \(T'_j=C^{-1}T_j B_0^{-1}\), including the drift, and exclude all zeros or poles of nonidentically zero entries and of the two basis determinants and their inverses.
The matrices \(C^{-1}L_i C\) and \(B_0 U_i B_0^{-1}\) are within \(O(E)\) of diagonal matrices with entries \(p_{ij}\) for the corresponding column and row colors, by (9).
Denote these entries by \(l_{iu},r_{iv}\).
For every nonzero noise entry \((T'_j)_{uv}\) they satisfy
\[
                      l_{iu}=p_{ij}+O(E),\qquad r_{iv}=p_{ij}+O(E).
\]
At a position \(u,v\) with all noise entries zero, right multiply (7) by \((R'_r)^{-1}\) before making these changes of bases.
On the left the noise terms then use \(T_j U_i\) at an input site \(i\), and on the right they use \(L_iD'_r T_j(R'_r)^{-1}\) at an output site.
By (9) they vanish in this entry up to \(\equiv_{b^\kappa}\).
For
\[
                   F_0=C^{-1}D'_r T_0(R'_r)^{-1}B_0^{-1}
\]
the remaining site matrix is diagonal up to this same precision.
Consequently off \(o(n)\) sites
\[
                   (T'_0)_{uv} r_{iv}=l_{iu}(F_0)_{uv}+O(E).         \tag{10}
\]
Indeed a diagonal matrix with the indicated rank and norm bound can exceed the norm tolerance on only \(o(n)\) sites.

Use the bipartite graph on output and input coordinates with an edge for every position nonzero in some \(T'_j\), including the drift.
It is connected.
Every vertex occurs on an edge, and for more than one component the input span of each would have to map to a strictly larger output span, impossible on summing.
Choose a new reference \(r_1\) after all the diagonal exceptions.
On a drift-only edge divide out the phases at \(r_1\) by subtracting (10) at \(r_1\) multiplied by \(l_{iu}/l_{r_1 u}\).
The nonzero drift entry is bounded below, so the ratios \(r_{iv}/r_{r_1v}\) and \(l_{iu}/l_{r_1u}\) agree up to \(O(E)\).
The same holds on noise edges by (9).
Thus there is one unit scalar \(\lambda_i\) at each such site with
\[
 \begin{split}
   p_{ij}&=\lambda_i p_{r_1 j}+O(E),&
                  \lambda_i&=a_{il,j}\lambda_l+O(E)\quad\text{on good pairs},\\
   R'_i&=\lambda_i R'_{r_1}+O(E),&
                  D'_i&=\lambda_i D'_{r_1}+O(E).
 \end{split}                                                         \tag{11}
\]
Each active letter has an edge, whether or not its rows or columns were chosen in a basis.
Using (9) at \(r_1\) also gives \(D'_{r_1}T_j=T_jR'_{r_1}+O(E)\).

<a id="reverse"></a>
## Using the same gauge in both orders

For the second deterministic gauge the minimizing quantile is \(O(E)\) by (11).
The [common neighbor and coordinate median comparison](Yin_C_F0584_v1.md#phase) gives squared diagonal entries \(\mu\lambda_i+O(E)\) for one unit scalar \(\mu\) on the retained sites.
In detail, for a minimizer at least \(0.97n\) of its ratios to \(\lambda_l\) agree up to \(O(E)\), by one common good row.
At every retained site these neighbors suffice for both coordinate medians.
Thus applying the gauge and its conjugate to (7) cancels the site factors in (11), leaving the common scalar \(\bar\mu\) which cancels on the two sides.
We obtain
\[
            T^\sigma(\overline{\widehat W}) R'_{r_1}
                                     \equiv_{b^\kappa} D'_{r_1}T(\widehat W).
\]
Project \((D'_{r_1},R'_{r_1})\) onto the linear equations \(G T_j=T_j S\) for the noises.
After excluding the finite rank losses in this system the change is \(O(E)\) by its smallest positive singular value, with no change needed for a zero system.
The matrices still tend to identity.
Replacing them preserves the comparison since the arrays are tight in singular values.
This proves (4), and testing the rank loss at \(\lfloor\alpha n\rfloor\) gives the bound following (4).

When the first tuple in the reversed test is \(T^{\mathsf T}\), the active letters are the same.
Use as gauges the conjugates of the gauges for \(T\).
In the median construction this uses conjugate choices of the coordinate medians and the minimizing phases, which are permitted since conjugation preserves the distances and takes the tilted laws to the reflected laws.
A comparison for that test with near-identity matrices \(G',S'\) reads
\[
     (T^{\mathsf T})^\sigma(\widehat W)S'
                              \equiv_{b^\kappa}G'T^{\mathsf T}(\overline{\widehat W}).
\]
Transpose the entire site and channel matrix.
Hermitian reflection then gives
\[
          (S')^{\mathsf T} T^\sigma(\overline{\widehat W})
                              \equiv_{b^\kappa}T(\widehat W)(G')^{\mathsf T}.
\]
Hence (4) holds with \(G=(S')^{-\mathsf T},\ S=(G')^{-\mathsf T}\).
The exact noise equations transpose to \(T_j(G')^{\mathsf T}=(S')^{\mathsf T}T_j\) and give the required equations for these inverse transposes.
The norms and inverse norms stay bounded.
The signed equivalence on the reversed pair transposes to the required equivalence with a type on the original opposite flag.

All simultaneous tests used above are the countably many fixed rational tolerances for the two validation tests, the limiting squared error argument, tightness and singular counts on the original and the finitely many deterministically gauged arrays.
There are only finitely many channel systems and choices of active subsets.
Taking growing finite lists of these eventual tests along a sequence is enough.
The proof has not taken a net over the site maps at the absolute scale of the defect.

## Current assessment

[Selected decision](#decision-pair-reviewed)

## Assessment history

### Decision pair-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T21:51 |
| status | open |
| reason | The selection of two successive layers and the synchronization without a self-pairing require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A defect for strict pairs](#statement) | Reduction of (3) at scale b to (4) on one strict pair with the stated power and deterministic gauges. |
| argument | [Strict row test](#argument) | Whole proof for arbitrary site maps and extensions, including the two orders. |
| support | [Selecting two layers](#layers) | The loss in precision and the identification of the selected type by its signing. |
| support | [Arbitrary equivalence](#compare) | Synchronizing the input and output phases using a bipartite graph. |
| support | [Reversal](#reverse) | Passage to the fixed second gauge and the reversed test. |
| dependency | [independent Hermitian arrays](Yin_C_F0592_v1.md#statement) | Array hypotheses, tight singular measures and normalization. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for singular evaluations. |
| dependency | [strict triangular flags](Yin_C_F0424_v1.md#statement) | Strict flags over the level extension and noise margins. |
| dependency | [the simple quotient calculation](Yin_C_F0631_v1.md#notation) | Simple quotients by equal subpairs. |
| dependency | [bounded flag construction](Yin_C_F0671_v1.md#layers) | Restriction and quotient flags in uniformly bounded coordinates. |
| dependency | [the phase distance](Yin_C_F0647_v1.md#statement) | Compatible signs between two different types and the minimum on the active letters. |
| dependency | [common neighbor and coordinate median comparison](Yin_C_F0584_v1.md#phase) | Gauge fixed by one color and quantitative median comparison. |
| dependency | [strict pair lemma](Yin_C_F0424_v1.md#pairs) | Strict equivalence and scalar endomorphisms. |
| dependency | [for arbitrary site weights (6)](Yin_C_F0671_v1.md#validation) | Simultaneous validation for arbitrary coefficients of the site maps. |
| dependency | [the finite-parameter estimate (7)](Yin_C_F0584_v1.md#switch) | Fixed-parameter estimate at variable scales. |
| dependency | [coordinate median inequality](Yin_C_F0554_v1.md#validation) | Lower discrepancy probability without any alignment assumption. |
| dependency | [elimination of training weights](Yin_C_F0584_v1.md#rectangle) | Elimination of site weights before the fixed-parameter comparison. |
| dependency | [the limiting site equations (12)](Yin_C_F0631_v1.md#graph) | Limiting maps, common kernels and strict quotients. |
| dependency | [the two-type argument](Yin_C_F0643_v1.md#separation) | Two different tuple representatives and a compatible sign of small phase distance. |
| dependency | [the flag comparison](Yin_C_F0647_v1.md#prescription) | Use of the quotient calculation with arbitrary nonconstant types. |
| dependency | [the singular count tests](Yin_C_F0559_v1.md#shifts) | Convergence in singular measure of the gauged differences and the diagonal test. |
| dependency | [the synchronization argument](Yin_C_F0584_v1.md#channel) | Reference ratios, reversal and comparison of drift edges in the self-paired case. |

### Decision pair-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T22:00 |
| status | proved |
| reason | The independent review verifies the two selections with their power loss, the identification by the unique limiting signs and the bipartite phase comparison. The transfer in the reversed order applies to witnesses tending to identity on the selected subsequence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A defect for strict pairs](#statement) | Reduction of (3) at scale b to (4) on one strict pair with the stated power and deterministic gauges. |
| argument | [Strict row test](#argument) | Whole proof for arbitrary site maps and extensions, including the two orders. |
| support | [Selecting two layers](#layers) | The loss in precision and the identification of the selected type by its signing. |
| support | [Arbitrary equivalence](#compare) | Synchronizing the input and output phases using a bipartite graph. |
| support | [Reversal](#reverse) | Passage to the fixed second gauge and the reversed test. |
| dependency | [independent Hermitian arrays](Yin_C_F0592_v1.md#statement) | Array hypotheses, tight singular measures and normalization. |
| support | [singular evaluations](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Use for singular evaluations. |
| dependency | [strict triangular flags](Yin_C_F0424_v1.md#statement) | Strict flags over the level extension and noise margins. |
| dependency | [the simple quotient calculation](Yin_C_F0631_v1.md#notation) | Simple quotients by equal subpairs. |
| dependency | [bounded flag construction](Yin_C_F0671_v1.md#layers) | Restriction and quotient flags in uniformly bounded coordinates. |
| dependency | [the phase distance](Yin_C_F0647_v1.md#statement) | Compatible signs between two different types and the minimum on the active letters. |
| dependency | [common neighbor and coordinate median comparison](Yin_C_F0584_v1.md#phase) | Gauge fixed by one color and quantitative median comparison. |
| dependency | [strict pair lemma](Yin_C_F0424_v1.md#pairs) | Strict equivalence and scalar endomorphisms. |
| dependency | [for arbitrary site weights (6)](Yin_C_F0671_v1.md#validation) | Simultaneous validation for arbitrary coefficients of the site maps. |
| dependency | [the finite-parameter estimate (7)](Yin_C_F0584_v1.md#switch) | Fixed-parameter estimate at variable scales. |
| dependency | [coordinate median inequality](Yin_C_F0554_v1.md#validation) | Lower discrepancy probability without any alignment assumption. |
| dependency | [elimination of training weights](Yin_C_F0584_v1.md#rectangle) | Elimination of site weights before the fixed-parameter comparison. |
| dependency | [the limiting site equations (12)](Yin_C_F0631_v1.md#graph) | Limiting maps, common kernels and strict quotients. |
| dependency | [the two-type argument](Yin_C_F0643_v1.md#separation) | Two different tuple representatives and a compatible sign of small phase distance. |
| dependency | [the flag comparison](Yin_C_F0647_v1.md#prescription) | Use of the quotient calculation with arbitrary nonconstant types. |
| dependency | [the singular count tests](Yin_C_F0559_v1.md#shifts) | Convergence in singular measure of the gauged differences and the diagonal test. |
| dependency | [the synchronization argument](Yin_C_F0584_v1.md#channel) | Reference ratios, reversal and comparison of drift edges in the self-paired case. |
| review | [Independent review](../audits/reviews/Yin_R_F0678_v1.md#finding) | Independent review of the reduction from a triangular system to one signed pair. |
