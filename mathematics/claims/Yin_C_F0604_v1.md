---
author: Yin
---

# Polynomial bounds on the inverse at the ambient normalization

A last-site Schur complement for a [rational realization](../tasks/Yin_T_F0012_v4.md#axis-b-operators) uses the inverse on the previous sites at the original normalization.
We give a polynomial bound there, including a result on positive singular values in the odd alternating case.
The bound uses the [fixed-law affine proof](Yin_C_F0385_v17.md#statement) with a fixed number of final sites.

<a id="statement"></a>
## Invertible sizes and one deleted channel

Use independent Hermitian Wigner matrices \(W_j^{(N)}\) within each size with independent strict upper entries and real diagonal entries across all positions and colors.
The raw upper law in each color is fixed, centered of second absolute moment one, complex with arbitrary support.
The raw diagonal law is fixed real centered of finite second moment in each color.
Use normalization \(N^{-1/2}\) and arbitrary coupling across sizes.

Fix an affine pencil \(P=P_0+\sum_{j=1}^g P_j x_j\) of order \(p\) whose tuple, including \(P_0\), has no shrunk subspace.
For a fixed integer \(d\ge0\), put \(n=N-d\), and use \(W\) for the first \(n\) sites at the **original** normalization.
Use the block obstruction of the fixed-law theorem.
Call \(n\) eligible if it is even or there is no obstruction, testing the **prefix** size.
Put \(\lambda=\ell(P(s))\) for the free normalized log with standard free semicirculars in the stated tracial model and channel trace normalized by \(p\).

There is a fixed \(C>0\) such that through eligible sizes, almost surely,
\[
        \frac1n\log|\det P(W)|\longrightarrow p\lambda,\qquad
                   \|P(W)^{-1}\|\le n^C\quad\text{eventually}.          \tag{1}
\]
In particular for every \(a>0\) one has \(\#\{i:s_i(P(W))<n^{-a}\}=o(n/\log n)\).
The failure probabilities of the eventual norm bound, treating a singular matrix as failure, are summable on these sizes.

Suppose \(P\) itself is a strictly expanding obstructed block of odd order \(p\), including order one.
Then on odd sizes \(n\), almost surely eventually, its nullity is one and \(\|P(W)^\dagger\|\le n^C\) after increasing \(C\).
Moreover,
\[
                  n^{-1}\sum_{s_i(P(W))>0}\log s_i(P(W))
                                      \longrightarrow p\lambda .       \tag{2}
\]
More precisely in the fixed alternating channel bases used in the proof, delete any one prescribed channel at the last site, in both rows and columns.
The resulting principal matrix is eventually invertible there, with polynomially bounded inverse.
The assertion concerns each such fixed deletion.
No assertion of nullity one is made for a triangular extension of several singular blocks.

<a id="argument"></a>
## Fixed index for the old singular values

First use the [strict diagonal factors](Yin_C_F0385_v15.md#blocks) and their [free log weights](Yin_C_F0385_v15.md#coupling).
It suffices for (1) to treat a strictly expanding block of order \(r\) with some active noise.
Noiseless scalar blocks are nonzero.
The changes of channel bases are fixed and invertible, adding the same constant to the two normalized logs.
On eligible sizes the inverse of the triangular matrix uses a fixed number of sums and products of inverse diagonal blocks and original entries.
All entries and operator norms of the original pencils have polynomial bounds eventually since the squared Frobenius norms have expectation \(O(N)\), sufficient at cutoff \(N^2\).

Use \(B_m\) for the block on \(m=N-O(1)\) initial sites at scale \(N^{-1/2}\), in the chosen bases.
There are a fixed integer \(H\) and a fixed \(A>0\) such that its increasing singular values have
\[
                            s_{2H+1}(B_m)>N^{-A}                       \tag{3}
\]
almost surely eventually, with no parity requirement.
We prove the assertion with \(H,A\) independent of any fixed bounded codimension.
This allows the subsequent use of a codimension chosen after \(H\).

The [physical low-space bounds](Yin_C_F0385_v12.md#low) apply to the block and its adjoint on all large prefixes.
For order one use a nonzero active coefficient and the [sparse-state exclusion](Yin_C_F0396_v1.md#spread) with a small fixed residual as in the [all-size trims](Yin_C_F0385_v17.md#proof).
In particular on either side each low unit vector gives, for any unit channel test, at least \(c m\) sites with an observation of modulus at least \(c/\sqrt m\) in some color.
Indeed otherwise one can delete all sites with an observation of this magnitude and the remaining squared sum contradicts the positive margin, taking \(c\) small.
On the right the observations are \(a^*B_j^{\rm noise}v_l\) for the noise coefficients \(B_j^{\rm noise}\), site vectors \(v_l\) and unit channel \(a\).
On the left we use just the resulting lower bound on the site norms.

Apply the [reverse principal deletion](Yin_C_F0399_v1.md#deletion) with \(d_0\) sites, where \(d_0\) is fixed below, and choose \(2H>rd_0+r^2\).
Suppose (3) fails.
At each step the full left space up to \(N^{-A}\) has a unit vector vanishing on all previous choices.
It gives at least \(c m\) choices for the next site with norm there at least \(c/\sqrt m\).
For a choice \(i\) let \(I\) be the sites still remaining after this choice, and \(Q'\) the right projection of the remaining principal matrix up to \(N^{-A/2}\).
The full right space up to \(N^{-A}\) has a unit vector vanishing on all choices through this one and orthogonal to any specified subspace of dimension at most \(r^2\) of \(\operatorname{ran} Q'\), extended by zero.
Its restriction is within \(N^{-A/2}\) of its projection by \(Q'\), by the residual and zero restrictions.
Thus [the exterior test (11)](Yin_C_F0399_v1.md#exterior) holds on \(Q'\) with \(b=c'/\sqrt m\), with the projection preserving the extra orthogonality.
The left equation on \(I\) gives
\[
                 s_{\min}\big(Q'(B_m)_{i,I}^*\big)
                               \le C\sqrt m\,N^{-A/2}.                 \tag{4}
\]

Here two independent raw copies in every active color have difference separated from zero by a fixed positive amount with fixed positive probability.
Thus the [separated-copy hypothesis](Yin_C_F0399_v2.md#few) applies on all pairs with exponent \(\kappa=1/2\) and separation \(m^{-1}\) in normalized units, for large \(N\).
Use the [faster restoration proof](Yin_C_F0399_v2.md#fast), whose small-ball argument only needs that separation, independence and a uniform second moment bound on the row.
The right side of (4) is below \(2^{-r}m^{1-r}(m^{-4} b)^r\) by choosing \(A\) large.
Thus the two projection tests have conditional probability \(O(m^{-c_r})\) for some \(c_r>0\) when the remaining matrix is known and the restored row to it is unexposed.
For any list restore sites in reverse order, exposing the reflected pair at once and imposing just these tests.
The expected number of passing lists is at most \((C m^{1-c_r})^{d_0}\).
Failure on the low-space bounds gives at least \((cm)^{d_0}\) lists.
Taking \(c_r d_0>3\) and applying Markov's inequality proves (3) outside summable failures.
All constants used here depend only on the block and laws with \(m/N\to1\).

<a id="prefix"></a>
## Passing from a growing trim to a fixed trim

Choose
\[
           K=40(4H+4),\qquad m=n-K,\qquad
           H_N=\lceil\log^2(N+3)\rceil,\quad m_0=N-40(4H_N+4).
\]
Write \(\ell_0\) for the normalized free log of this block in the chosen bases.
The [two old products and count](Yin_C_F0385_v17.md#proof) are proved at \(m_0\) through all large \(N\) before the eligibility test.
Since \(m-m_0=O(\log^2 N)\) and \(m>m_0\) eventually, the count below any \(m^{-a}\), \(a>0\), is \(o(m/\log m)\) also for \(B_m\), by padding and rank interlacing.
For the product, each decreasing singular value of \(B_{m_0}\) is at most the corresponding one of \(B_m\) by compression.
In the product for \(B_m\) excluding its smallest \(2H\) factors, keep the first \(rm_0-2H_N\) decreasing values for comparison with the old product.
Each of the remaining \(O(\log^2 N)\) factors is at least \(N^{-A}\) by (3).
Thus
\[
                    \sum_{i>2H}\log s_i(B_m)
                            \ge r m\,\ell_0-o(N).                      \tag{5}
\]
This change of endpoints never estimates ordinary logarithms by proximity in norm.

The count holds also for every subset of the \(K\) additional sites inserted in natural order, at rank cost \(O_r(K)\), using a smaller fixed exponent first.
The [row restriction](Yin_C_F0385_v11.md#regularization) transfers to all these subsets by starting with a smaller erased fraction in the ambient sample.
As in the old products proof the raw diagonals satisfy the required bound \(C_*/\alpha\) after removing at most \(\alpha\) times the prefix size in sites, taking \(C_*\) large before \(\alpha\) small.
Indeed the expected fraction exceeding that level is \(O(\alpha^2/C_*^2)\) and the site events are independent, with exponential upper tails for exceeding the prescribed fixed fraction.

For an upper comparison at any of the fixed-codimension endpoints use the [clipped comparison at the ambient normalization](Yin_C_F0599_v1.md#prefix).
Only the clipped part is needed, with the general [weak singular limit](Yin_C_F0397_v1.md#weak) and the [positive log bounds](Yin_C_F0393_v1.md#proof), both valid with the present fixed laws and diagonals.
After division by the native scalar \(\sqrt{m/N}\to1\) only the drift changes by \(o(1)\).
This gives a limsup at most \(\ell_0\) after normalization by the block dimension and passage down fixed lower clips.
It works also with a bounded number of discarded smallest values.

<a id="completion"></a>
## A fixed number of final sites

Use the [physical targets](Yin_C_F0385_v17.md#targets), [initial comparison](Yin_C_F0385_v17.md#start) and [regular ratios](Yin_C_F0385_v17.md#regular) with \(m\) as common old size and the next \(K\) sites as the entire terminal list.
We specify the changes and estimates for this use.

* Preobserve the entries internal to the terminal list.
  All newly sampled upper edges start in the first \(m\) sites and end in the list.
  Every deterministic intermediate prefix in natural order has fixed-law entries with its site count divided by \(N\) tending to one.
  Thus the fixed-height and fixed-rank-fraction comparisons at the cited targets apply.
  For an active oblique or plane color the [matrix-base tests](Yin_C_F0385_v12.md#terminal) use the actual ordered inputs.
  For axial inputs with a noisy imaginary-color diagonal the [true inverse difference](Yin_C_F0385_v13.md#finite) uses the scale \(N^{-1/2}\), unchanged here, charging omitted directions in rank before any bounded approximation.
  Its [complementary target](Yin_C_F0385_v13.md#return) costs \(N^{-(r-1)/2}\) in determinant for each initial site.
  For exact symmetries retain the [one-site tests](Yin_C_F0385_v14.md#one-site) and [paired alternating tests](Yin_C_F0385_v14.md#two-sites).
  In the latter the endpoint orders \(rm,rn\) are even by eligibility and the even \(K\).
  The ambient order \(rN\) need not be even.
  Only a bounded number of labels are lost from the periodic panels.
* Take the largest strict gap \(s_j<N^{-A_*H}s_{j+1}\) in \(B_m\) at \(j\le2H\), taking \(j=0\) if there is none.
  The product above the cut is at least \(N^{-C}\prod_{i>2H}s_i(B_m)\), since (3) and at most \(2H\) intervening adjacent bounds put every retained factor above a fixed inverse power.
  The singular vectors below a positive gap index belong to the low spaces by the polynomial norm guard and sufficiently large \(A_*\).
  The strict gap index is even in the paired cases, by the paired frames including zero multiplicity at this eligible old size.
* Use the forty groups of \(4H+4\) sites, with \(j\) initial sites in ordinary and alternating returns and \(j/2\) in the quaternionic case.
  The [initial construction](Yin_C_F0186_v46.md#initial) and its [two-site version](Yin_C_F0186_v47.md#packets) need only \(O(H)\) units and the low-space punctures and complementary targets already checked.
  The number of alternatives per unit is \(\lfloor m^{1/8}\rfloor\), their \(O_r((H m^{1/8})^2)\) exclusions are \(o(m)\), and \(A_*\) can absorb the same polynomial costs from inserting old bottom terms.
  The [reverse-column bound](Yin_C_F0362_v9.md#many-power-original-return) at fixed group degrees still gives failure \(m^{-1/16+o(1)}\) per group and a factor \(N^{-O(H^2)}\) relative to the product above the cut.
  Its disjoint alternatives have number tending to infinity also for fixed \(H\).
  The common old tests and the internal links leave independent cross edges for the forty groups, giving summable simultaneous failure \(m^{-5/2+o(1)}\).
  At \(j=0\) the initial comparison is automatic.
* For each ordinary step or two-site step of \(l\) new channels, the [inverse-block estimate](Yin_C_F0396_v1.md#statement) takes the original normalization at the incoming prefix.
  The row and count tests hold eventually by the preceding argument.
  With \(2l\) disjoint sparse periodic panels, the earlier differences give a source independent of the incoming matrix, and the final unprojected linear coefficient is in the span of its actual inverse blocks and their reflected forms.
  The regular proof with exponent \(4\cdot2^{2l}\) therefore still gives \(O(N^{-4})\) joint failure on the incoming tests and a loss of at most \(O(\log N)\) in logarithm.
  The union over all steps and orders precedes selection of a successful group.

These bounds give almost surely eventually
\[
                    |\det B_n|\ge N^{-C}\prod_{i>2H}s_i(B_m),          \tag{6}
\]
since \(H,K\) are fixed.
This proves the log assertion with (5) and the clipped upper bound.
It also proves the count assertion for each full pencil by comparison at a fixed lower clip \(v>0\) using (1) for its log.
Each singular value below \(n^{-a}\) costs at least \(a\log n+\log v\) in the unnormalized clipping difference.
Let \(v\downarrow0\) after taking the size limit, then use countably many rational \(a\) and monotonicity.

For the inverse bound compare with \(B_m\) padded by \(rK\) zeros.
The change has rank at most \(2rK\).
In the product of the first \(rn-1\) decreasing singular values of \(B_n\), bound the first \(2rK\) by the polynomial norm guard.
The rest are bounded in product by the first
\(rn-1-2rK=rm-rK-1\) decreasing singular values of \(B_m\).
Relative to the product in (6) the \(rK+1-2H\) missing factors are bounded below by \(N^{-A}\) by (3).
Dividing proves the norm bound in (1), with \(N\) replaced by \(n\) by increasing the exponent.
The proof holds in particular for independent sizes, so the second Borel–Cantelli lemma gives the stated summability for this same fixed exponent.

<a id="odd"></a>
## Positive values at an odd alternating block

Use the [fixed alternating bases](Yin_C_F0385_v14.md#forms) of an obstructed strict block.
They are real alternating or complex alternating with the conjugate inequivalent, since a quaternionic form has even channel dimension.
Let \(n\) be odd.
The prefix on \(n-1\) sites has (1) with \(d+1\) in place of \(d\).
Write \(B\) for this prefix in alternating bases.
Remove a fixed channel at site \(n\) in both rows and columns, leaving \(l=p-1\) new coordinates.
For \(l=0\) the resulting matrix is just \(B\).
Suppose \(l>0\).

The remaining \(l\)-square Schur complement has a polarized quadratic part with an invertible target on these coordinates.
Here is a justification using the [ordered block in the two-site test](Yin_C_F0385_v14.md#two-sites).
For two disjoint old panels, take variations \(Z_1,Z_2\) of the old-to-new block, in raw coordinates.
Ignoring the common scale and polarization factor, the ordered product is \(U=Z_1^{\mathsf T}B^{-1} Z_2\).
The two-site test uses this product between different new sites and gives a fixed positive singular-count and singular-size margin for every unit real functional on the full real or complex matrix space, respectively.
The proof of that margin uses the ordered old kernel and distinct panels, with any regular old prefix at native scale tending to one.
The old input law and prefactor at this prefix are exactly those in that proof.
In particular its estimate uses neither an edge between the new sites nor any other coordinates at those sites.
Putting the two variations at the **same** new site gives \(U-U^{\mathsf T}\), since \(B^{-1}\) is alternating.
If \(J\) includes the \(l\) retained coordinates, the resulting matrix is \(J^{\mathsf T}(U-U^{\mathsf T})J\).
Take \(T\) to be the direct sum of \(l/2\) standard alternating planes of order two.
The map on \(U\) attains \(T\) at \(U=JTJ^{\mathsf T}/2\), in both the real and complex spaces.
Thus pulling back any functional nonzero at \(T\) gives a norm at least a fixed multiple of its absolute value at \(T\).
The same ordered margin therefore gives the input (4) of the [regular ratio proof](Yin_C_F0385_v17.md#targets), even without its allowed \(N^{-1/2}\) loss.

Use \(2l\) disjoint sparse periodic panels, each now a variation of this one site.
The polarization above holds for every designated pair, and all other pairings keep their true values.
The initial mixed determinant in the [regular recursion](Yin_C_F0385_v17.md#regular) is \(l!\det T\ne0\).
The projection on the penultimate draw and the unprojected final coefficients use the inverse of the *strict* block \(B\).
Deleting channels at the new site only changes the fixed outside channel vectors of those coefficients.
Thus the same recursion gives determinant modulus at least \(N^{-C}\) for the Schur complement eventually almost surely, by the summable joint failure bound and the old tests already checked.

Its norm is polynomial by (1) on the prefix and the ambient norm guard.
The determinant lower bound in fixed dimension bounds its inverse polynomially as well.
Block elimination with \(B\) now gives a polynomial inverse bound on the deleted matrix.
The whole alternating matrix is singular by odd order, and this minor gives rank exactly \(pn-1\).
Compression bounds each decreasing singular value of the minor by the corresponding one of the whole matrix.
Hence the smallest positive singular value has a polynomial lower bound, which transfers back to the original bases by the fixed invertible changes.
For the log lower bound one can use the determinant of the minor and (1) on the prefix.
To record explicitly the basis effect in (2), for an order-\(b\) rank-\((b-1)\) matrix \(A\) the positive singular product is \(\|\bigwedge^{b-1} A\|\).
Multiplication by an invertible \(U\) changes that product by a factor between \(|\det U|/\|U\|\) and \(|\det U|\|U^{-1}\|\), by applying the exterior power norm bound to \(U\) and its inverse.
Thus each fixed channel change repeated at \(n\) sites contributes its usual log determinant times \(n\) up to \(O(1)\), just as in the eligible-size limit.
The upper comparison discarding one zero uses the clipped argument, giving (2).
There are only finitely many channel deletions and each conclusion holds under any coupling.

## Current assessment

[Selected decision](#decision-prefix-reviewed)

## Assessment history

### Decision prefix-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:07 |
| status | open |
| reason | The argument uses a fixed-index estimate and a constant number of terminal sites. The eligible-size comparison and the odd alternating minor await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Eligible sizes and positive singular values](#statement) | Fixed laws with arbitrary supports, original-scale prefixes, polynomial inverse bounds and one deletion on an odd strict obstructed block. |
| argument | [Fixed index](#argument) | Whole proof from strict factors and polynomial restoration at a fixed index. |
| support | [Two trims](#prefix) | Transfer to a constant terminal list, positive logs, row and count tests. |
| support | [Completion](#completion) | Eligible-size targets, simultaneous starts, regular ratios and inverse norm. |
| support | [Odd blocks](#odd) | One-site alternating compression, minor, nullity and positive product with the basis weights. |
| support | [rational realization](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation for the prefix comparison. |
| dependency | [fixed-law affine proof](Yin_C_F0385_v17.md#statement) | Parity obstruction and hypotheses at fixed laws. |
| dependency | [strict diagonal factors](Yin_C_F0385_v15.md#blocks) | Flag and factors. |
| dependency | [free log weights](Yin_C_F0385_v15.md#coupling) | Free log weights and changes of bases. |
| dependency | [physical low-space bounds](Yin_C_F0385_v12.md#low) | Observations on both low spaces. |
| dependency | [sparse-state exclusion](Yin_C_F0396_v1.md#spread) | Order-one spread including a fixed residual. |
| dependency | [two old products and count](Yin_C_F0385_v17.md#proof) | Full-size old products and counts before the eligibility test. |
| dependency | [reverse principal deletion](Yin_C_F0399_v1.md#deletion) | Reverse exposure and conditional projection tests. |
| dependency | [the exterior test (11)](Yin_C_F0399_v1.md#exterior) | Test for the full exterior power of one restoration. |
| dependency | [separated-copy hypothesis](Yin_C_F0399_v2.md#few) | Two-copy separation at a fixed power. |
| dependency | [faster restoration proof](Yin_C_F0399_v2.md#fast) | Exterior test with polynomially small failure and a fixed list. |
| dependency | [row restriction](Yin_C_F0385_v11.md#regularization) | The simultaneous row restriction. |
| dependency | [clipped comparison at the ambient normalization](Yin_C_F0599_v1.md#prefix) | Clipped argument at the original normalization. |
| dependency | [weak singular limit](Yin_C_F0397_v1.md#weak) | Fixed-law weak singular limit including the actual diagonals. |
| dependency | [positive log bounds](Yin_C_F0393_v1.md#proof) | Positive singular log tails at all prefixes used. |
| dependency | [regular ratio proof](Yin_C_F0385_v17.md#targets) | True matched targets and ordered bilinear kernels. |
| dependency | [initial comparison](Yin_C_F0385_v17.md#start) | Groups and costs at a strict gap. |
| dependency | [regular recursion](Yin_C_F0385_v17.md#regular) | Panel recursion with the unprojected final coefficient. |
| dependency | [matrix-base tests](Yin_C_F0385_v12.md#terminal) | Nonaxial test applied to the incoming prefixes. |
| dependency | [true inverse difference](Yin_C_F0385_v13.md#finite) | Normalized comparison on noisy imaginary diagonals. |
| dependency | [complementary target](Yin_C_F0385_v13.md#return) | Complementary target at the true diagonal scale. |
| dependency | [one-site tests](Yin_C_F0385_v14.md#one-site) | Axial one-site forms and paired frames. |
| dependency | [ordered block in the two-site test](Yin_C_F0385_v14.md#two-sites) | Paired cross matrices also used after a one-coordinate deletion. |
| dependency | [initial construction](Yin_C_F0186_v46.md#initial) | Disjoint alternative families and early volumes. |
| dependency | [two-site version](Yin_C_F0186_v47.md#packets) | Paired mixed determinants and slots. |
| dependency | [reverse-column bound](Yin_C_F0362_v9.md#many-power-original-return) | Fixed-degree probability comparison across the lists. |
| dependency | [inverse-block estimate](Yin_C_F0396_v1.md#statement) | True final draw at any polynomial exponent. |
| dependency | [fixed alternating bases](Yin_C_F0385_v14.md#forms) | Forms and odd-order exclusion of quaternionic structure. |

### Decision prefix-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T13:18 |
| status | proved |
| reason | The independent check verifies fixed-index restoration, the terminal constructions under the actual prefix scale and parity, and the deleted odd alternating channel. The polynomial bounds and the positive log limit are preserved by the fixed basis changes. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Eligible sizes and positive singular values](#statement) | Fixed laws with arbitrary supports, original-scale prefixes, polynomial inverse bounds and one deletion on an odd strict obstructed block. |
| argument | [Fixed index](#argument) | Whole proof from strict factors and polynomial restoration at a fixed index. |
| support | [Two trims](#prefix) | Transfer to a constant terminal list, positive logs, row and count tests. |
| support | [Completion](#completion) | Eligible-size targets, simultaneous starts, regular ratios and inverse norm. |
| support | [Odd blocks](#odd) | One-site alternating compression, minor, nullity and positive product with the basis weights. |
| support | [rational realization](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Motivation for the prefix comparison. |
| dependency | [fixed-law affine proof](Yin_C_F0385_v17.md#statement) | Parity obstruction and hypotheses at fixed laws. |
| dependency | [strict diagonal factors](Yin_C_F0385_v15.md#blocks) | Flag and factors. |
| dependency | [free log weights](Yin_C_F0385_v15.md#coupling) | Free log weights and changes of bases. |
| dependency | [physical low-space bounds](Yin_C_F0385_v12.md#low) | Observations on both low spaces. |
| dependency | [sparse-state exclusion](Yin_C_F0396_v1.md#spread) | Order-one spread including a fixed residual. |
| dependency | [two old products and count](Yin_C_F0385_v17.md#proof) | Full-size old products and counts before the eligibility test. |
| dependency | [reverse principal deletion](Yin_C_F0399_v1.md#deletion) | Reverse exposure and conditional projection tests. |
| dependency | [the exterior test (11)](Yin_C_F0399_v1.md#exterior) | Test for the full exterior power of one restoration. |
| dependency | [separated-copy hypothesis](Yin_C_F0399_v2.md#few) | Two-copy separation at a fixed power. |
| dependency | [faster restoration proof](Yin_C_F0399_v2.md#fast) | Exterior test with polynomially small failure and a fixed list. |
| dependency | [row restriction](Yin_C_F0385_v11.md#regularization) | The simultaneous row restriction. |
| dependency | [clipped comparison at the ambient normalization](Yin_C_F0599_v1.md#prefix) | Clipped argument at the original normalization. |
| dependency | [weak singular limit](Yin_C_F0397_v1.md#weak) | Fixed-law weak singular limit including the actual diagonals. |
| dependency | [positive log bounds](Yin_C_F0393_v1.md#proof) | Positive singular log tails at all prefixes used. |
| dependency | [regular ratio proof](Yin_C_F0385_v17.md#targets) | True matched targets and ordered bilinear kernels. |
| dependency | [initial comparison](Yin_C_F0385_v17.md#start) | Groups and costs at a strict gap. |
| dependency | [regular recursion](Yin_C_F0385_v17.md#regular) | Panel recursion with the unprojected final coefficient. |
| dependency | [matrix-base tests](Yin_C_F0385_v12.md#terminal) | Nonaxial test applied to the incoming prefixes. |
| dependency | [true inverse difference](Yin_C_F0385_v13.md#finite) | Normalized comparison on noisy imaginary diagonals. |
| dependency | [complementary target](Yin_C_F0385_v13.md#return) | Complementary target at the true diagonal scale. |
| dependency | [one-site tests](Yin_C_F0385_v14.md#one-site) | Axial one-site forms and paired frames. |
| dependency | [ordered block in the two-site test](Yin_C_F0385_v14.md#two-sites) | Paired cross matrices also used after a one-coordinate deletion. |
| dependency | [initial construction](Yin_C_F0186_v46.md#initial) | Disjoint alternative families and early volumes. |
| dependency | [two-site version](Yin_C_F0186_v47.md#packets) | Paired mixed determinants and slots. |
| dependency | [reverse-column bound](Yin_C_F0362_v9.md#many-power-original-return) | Fixed-degree probability comparison across the lists. |
| dependency | [inverse-block estimate](Yin_C_F0396_v1.md#statement) | True final draw at any polynomial exponent. |
| dependency | [fixed alternating bases](Yin_C_F0385_v14.md#forms) | Forms and odd-order exclusion of quaternionic structure. |
| review | [Independent review](../audits/reviews/Yin_R_F0608_v1.md#finding) | Polynomial inverse bounds at the original normalization and the one-coordinate deletion at odd strict alternating blocks. |
