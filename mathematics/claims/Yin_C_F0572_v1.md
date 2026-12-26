---
author: Yin
---

# Even principal deletions and paired changes for an alternating pencil

We study ordinary principal minors for the [almost-sure planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg).
The proof extends the [even-rank calculation](Yin_C_F0567_v1.md#statement) in two ways.
At odd active rank one can add a single coordinate to the target deletion while still varying only one star in its proof.
For a subsequent experiment requiring a full column change on every positive axis, one can instead delete two complete marked blocks and vary two stars together.

<a id="statement"></a>
## Sizes and estimates

Use the [ordinary sites and array hypotheses](Yin_C_F0502_v1.md#statement), including (L-off), (D-trunc) and arbitrary coupling across sizes.
Use a noisy strictly expanding pencil \(M=I_n\otimes C_0+\sum_{j=1}^g W_j\otimes C_j\) of channel order \(q\) at a fixed regular evaluation or on regular sheets of the fixed algebraic field.
In deterministic array coordinates let the marked noise coefficient have rank \(r\ge1\) and be supported on the first \(r\) rows and columns, with invertible block \(B\) there.
Bound \(B\) and \(B^{-1}\) on each fixed compact regular region.
For \(O=T^c,\ N=q|O|,\ b=\log n\), write \(L=M_{O,O}-K\) with the [frozen correction](Yin_C_F0563_v1.md#argument) in both permitted ranges.
In particular the correction is fixed before sampling the remaining ordinary marks.
Consider the event
\[
                        L^{\mathsf T}=-L,\qquad \det L\ne 0 .
\]
This is a test of a member of the experiment.
No conditioning of the product law on alternation is required.

Take the following lists \(I\) of ordinary coordinates, with size \(R\).

* For \(R=2r\) use the first \(r\) channels at both sites of an ordered pair of distinct sites.
* For odd \(r\) and \(R=r+1\) use the first \(r\) channels at one site and a fixed single channel at a second distinct site.
  When \(q>r\) one may instead take the first \(r+1\) channels of a single site.

Write \(a=1\) or \(2\) for the number of sites in the list and \(\nu_1\le\cdots\le\nu_N\) for the singular values of \(L\).
Put
\[
 A_j=\max(1,\nu_j^{-1}),\qquad
 H_R(L)=|\det L|\prod_{j=1}^R A_j,\qquad
 D_I=L_{\widehat I,\widehat I}.
\]
For every fixed \(0<\eta<1\), almost surely eventually on the event in question,
\[
   \#\{I:\ |\det D_I|\le e^{-(R+2)b^4}H_R(L)\}<\eta n^a.              \tag{1}
\]
Use the [pointwise and vanishing-area conventions](Yin_C_F0563_v2.md#statement), including the finite exclusions of the array tests.
For the remaining lists, in the coordinates \(I,I^c\) write
\[
 L=\begin{pmatrix}A_*&b_*\\c_*&D_I\end{pmatrix},\qquad
 S=A_*-b_*D_I^{-1}c_* .
\]
Every entry of \(D_I^{-1}c_*, b_*D_I^{-1}\) is bounded by \(e^{(R+2)b^4}\) in modulus.
Every minor of \(S\) of size \(j\le R\) is bounded in modulus by
\[
                   e^{(R+2)b^4}\prod_{i=R-j+1}^R\min(1,\nu_i).
\]
These are the [Cramer and Schur estimates](Yin_C_F0563_v2.md#response) with deletion size \(R\).
The numerator orders are \(N-R\) and \(N-R+j\), respectively.
No gap is imposed.

<a id="argument"></a>
<a id="ordinary"></a>
## An alternating ordinary approximation

Suppose first that \(M^{\mathsf T}=-M\) and \(M\) is invertible over the field at the sizes under consideration, in deterministic coordinates.
We can restrict the construction to \(qn\) even since an odd alternating matrix is singular.
If the marked coefficient \(C\) is symmetric or alternating, choose a basis for its kernel and complete it to a basis, putting the kernel last.
Congruence in channels then gives the indicated block \(B\).
Its nonsingularity follows since the kernel is the full radical of the bilinear form.
These operations preserve strict expansion and alternation.
All channel changes use only fixed field elements.
A deterministic diagonal unitary change of the inputs on sites also preserves the array hypotheses.

If the marked coefficient has neither type, the event of exact full alternation in these coordinates is almost surely absent eventually.
Indeed by the [independent marks](Yin_C_F0441_v1.md#statement) for that color alone there are at least \(c n^2\) eligible edges outside exponentially small failure.
Freeze the other colors and the candidates.
On an eligible edge two successful values for alternation would give \(\overline{d}\, C=-d C^{\mathsf T}\) for their nonzero scalar difference \(d\).
Transposing twice gives a sign, and an alternating matrix over a field of characteristic zero has even rank by successive splitting of nondegenerate two-dimensional planes.
Thus \(C\) would be symmetric or alternating, and in odd rank only the symmetric case is possible.
For a coefficient of neither type the conditional probability of success on this eligible graph is at most \((1-b_n/n)^{c n^2}\), where \(b_n\rightarrow\infty\) and \(b_n\le\log n\) are the mark parameters.
This is summable.
The argument applies over the field and at any fixed regular evaluation with a coefficient of neither type.
The subsequent deletion proof only uses alternation at successful members and the indicated support of one coefficient.

Start with the [ordinary construction](Yin_C_F0502_v1.md#ordinary) and denote its omitted set for the moment by \(T_0\).
If \(q|T_0|\) is odd, add the first site outside \(T_0\cup A\), with \(A\) the initial interval.
Otherwise take \(T=T_0\).
In the former case write \(T=T_0\cup\{p\}\), using \(T=[n]\) on the negligible size failures if no site is available.
The choice is made before exposing edges meeting \(T\) beyond those meeting \(A\).
There is still a deterministic size bound \(o(n)\) outside the original failures.

Here are the changes needed for this enlargement.

* In (4) of the ordinary construction, use \(E\cup\{p\}\) with \(T_0\) for an ordinary test set \(E\) with \(T\).
  The union erased is identical, and the \(l\)-th largest norm can only increase.
  This proves (4) for \(l\le |E|\le4l-1\).
  The [recurrence](Yin_C_F0502_v1.md#spread) and the [tail proof](Yin_C_F0502_v1.md#tail) use \(l\) sites in the first range and at most \(l+O(1)\) in the second, whose lower cutoff tends to infinity.
  In the [capped frame proof](Yin_C_F0539_v1.md#whitening) the further use has \(l=m_0\) and \(|E|=m_0+|J_0|\) with bounded \(|J_0|\).
  All these sizes qualify.
  Represent the correction by arbitrary inputs on the enlarged \(T\) in each argument.
  The subsequent rectangular and polynomial tests allow arbitrary sufficiently small erased sets, and [partial recovery](Yin_C_F0495_v1.md#statement) holds simultaneously over all sufficiently small omitted sets.
  Reverse exposure in the tail proof still has the original remaining edge law.
* For the [force and recovery estimates](Yin_C_F0523_v1.md#statement) use \(\mathcal J=\sum_j\operatorname{ran}W_{j,O,T}\) with the enlarged \(T\).
  The [projection construction](Yin_C_F0523_v1.md#proof) of the available set \(V_0\) only needs \(\dim\mathcal J\le g|T|\) for \(g\) colors, the deterministic size bound, and the norm and diagonal tests.
  It therefore gives the same \(n^4\) force bound for every fixed source count in \(V_0\).
  The transpose uses the conjugate range.
  Both the visibility proof and the scalar recovery argument apply by the preceding erasure checks.

Let \(J_T\) be the direct sum in the ordered \(q|T|\) coordinates of alternating two by two blocks with upper right entry one and lower left entry minus one.
Change only the omitted principal block to
\[
 H=M_{T,T}+\delta_n J_T,\qquad K=M_{O,T}H^{-1}M_{T,O}.
\]
Use the empty-block convention and put \(K=0\) on singular evaluations for the array tests.
It has the required two ranges and depends only on the allowed frozen data.
On successful invertible evaluations the changed full pencil \(M'\) and \(L\) are alternating.
In fact \(H^{-1}\) is alternating, \(M_{T,O}=-M_{O,T}^{\mathsf T}\), and \(K^{\mathsf T}=-K\).

Use the [ordinary approximation argument](Yin_C_F0509_v1.md#ordinary).
The determinant of \(H\) is monic in \(\delta_n\) because \(\det J_T=1\), and \(\det M'\) has nonzero constant term when \(M\) is invertible.
Thus almost every deterministic choice at fixed size gives the required field inverses almost surely on that event.
By continuity as \(\delta\downarrow0\) at every invertible full evaluation and bounded convergence of the area of failure, choose \(0<\delta_n<1/n\) so that, with failure probability at most \(n^{-3}\) on the event,
\[
             \|L^{-1}-(M^{-1})_{O,O}\|\le1
\]
on all sheets over \(|z|\le n\) outside area at most \(1/n\).
Here \(L^{-1}=(M'^{-1})_{O,O}\) when both required inverses exist.
At any specified deterministic point one can impose the analogous probability bound there as well on invertible evaluations by the same continuity argument.
This selection is made for the original laws, before the marks.

There is a second way to see the transfer of the polynomial site test for this particular Schur complement.
When \(p\) was moved, extend an isometry \(Z'\) on \(O\) to \(T_0^c\) by using the \(p\)-rows of \(-H^{-1}M_{T,O}Z'\).
The resulting \(Z\) has minimum stretch at least one.
On \(O\), its original equation agrees with \(LZ'\) up to the restricted column range from \(T_0\), since all the other eliminated columns come from \(T_0\).
Represent this error by a correction with image in the original range applied to \(Z\), using its left inverse.
The polynomial site estimate requires only this image condition for each orientation.
Count \(p\notin A\) as one more residual source.
Orthonormalizing \(Z\) on the right costs at most one on the residual and on the inverse substitution in the raw site variables.
This gives the same polynomial estimate up to fixed coefficient constants, using a fixed smaller exponent loss than the later \(b^4\) margins.
One may also bound the inverse tail for this construction directly by compression of the original true inverse corner and the two principal approximations, each costing norm at most one off vanishing area.

The [projection estimates from index \(r+1\)](Yin_C_F0540_v1.md#ordinary) still hold in these coordinates when \(r\) is the marked least rank.
In their [height and pivot argument](Yin_C_F0540_v1.md#columns), multiplication of each minor by \(\det H\) still gives a bordered determinant of degree \(O(n)\) in the fixed generators.
The principal perturbation has constant entries at each size and stays fixed throughout the remaining product.
In [equation (8)](Yin_C_F0540_v1.md#stars) insert \(B\) immediately before the leaf sum.
The reflected column still vanishes on the kernel of \(R_i\).
After multiplication by the adjugate of the transpose witness remove \(B\) using its bounded inverse on the enlarged chart, and use \(B^{\mathsf T}\) in the other orientation.
The scalar menus and all exponents of the [recovery argument](Yin_C_F0540_v1.md#recovery) are unchanged.
The [descending estimate](Yin_C_F0540_v1.md#projection) uses the tail at \(h+1\), \(h=\lceil400q^2\log n\rceil\), already checked above.
In particular it gives the same bounds (2)–(4) there.
For the comparison on the true inverse, include all of \(T\) before enlarging the original spaces using the transferred ordinary projections.
This retains both the original omitted set and the spaces of the [true inverse comparison](Yin_C_F0540_v1.md#statement).
No assumption on the inverse size of the original principal block has been used.

<a id="cube"></a>
## A common event in the product off one or two centers

Here is the form of the [successful cube argument](Yin_C_F0442_v1.md#statement) used twice below.
Expose other colors, diagonals and candidates, then the marks meeting \(A\), those meeting \(T\), and the rest outside the product on \(V_0\), in the [ordinary order](Yin_C_F0542_v1.md#central).
Use the marked color alone.
Assume \(|V_0|\ge0.9n\).
Suppose an event of conditional probability at least \(n^{-B_0}\) on this product satisfies the eligible and marked cuts at fraction \(1/1000\) and the upper count of [the mark construction](Yin_C_F0441_v1.md#statement).
On each member designate all but at most \(10^{-3}n^d\) ordered distinct \(d\)-tuples of available centers, where \(d=1\) or \(2\).
A designation may depend on the entire member.

Fix \(m\) and \(k>4\cdot2^m(B_0+4)\).
There are fixed centers \(j_1,\ldots,j_d\) and a cube of \(2^m\) assignments of **all** marks incident to those centers such that the following hold.

1. With probability at least \(n^{-(B_0+4)2^m}\) in the original product on \(V_0\setminus\{j_1,\ldots,j_d\}\), all corners belong to the event with this tuple designated.
2. On each axis and at each center the change is between distinct \(k\)-subsets of eligible leaves.
   The leaf supports are disjoint over all center and axis pairs.
   The edge between the two centers, when present, stays fixed.
   Consequently if the first \(r\) channels of the \(d\) centers form the border of order \(t=dr\), then each difference of the border column matrices has minimum stretch at least \(c/n\) on \(\mathbb C^t\).
   The same holds for the transposed border row differences.
   Indeed at each center a changed leaf contributes a nonzero scalar times \(B\) or \(B^{\mathsf T}\), and the scalar has modulus at least \(1/(3n)\).

To prove this choose \(2d\) disjoint sets of size \(\lfloor n/5\rfloor\) in \(V_0\), a center set and a leaf set for each index.
Within each center set all but at most \(2n/1000+o(n)\) sites have at least \(n/20\) eligible and between \(b_n/25\) and \(n/40\) marked neighbors in the corresponding leaf set.
The two lower bounds follow by taking the cut from the failing sites to that leaf set.
The upper bound follows from the total \(4n b_n\) ordered count.
The product of these sets of passing centers has more than \(10^{-3}n^d\) tuples.
Fix one tuple retaining probability at least \(n^{-B_0-d}\) of the event, degree conditions and designation by summing over at most \(n^d\) choices.

On each of the \(d\) disjoint rows towards its leaf set order the marked neighbors uniformly.
Reveal the degree and the ordered tail after the first \(mk\) positions, as well as all other marks touching a center.
Fix values retaining the same success lower bound.
Each row has at least \(n/40\) eligible positions left, and the first \(mk\) labels are independent uniform injections across rows, independent also of the untouched exterior product.
All assertions about this product law precede the success restriction.
Partition the remaining positions independently in each row into \(m\) equal parts up to rounding and require each successive packet of \(k\) labels to lie in its prescribed part.
For uniform random partitions the probability of this requirement is positive and independent of the injections.
As in the [one-row proof](Yin_C_F0442_v1.md#proof), some fixed partitions therefore retain the success lower bound with independent uniform \(k\)-subsets in the parts.
Each part offers at least \(n^{k/2}\) choices eventually.

Treat all \(d\) subsets in a part as **one** product coordinate.
The [box inequality](Yin_C_F0442_v1.md#box) followed by Jensen over the untouched marks gives probability at least \(n^{-(B_0+d)2^m}\) for success at all corners.
Coincidence in even one component of an axis costs at most \(dm n^{-k/2}\).
After removing collisions, fix the two choices for each part by averaging to obtain assertion 1.
Grouping axes by pairs of distinct binary strings within each group retains disjoint nonempty changes for every center on each new axis.

<a id="tests"></a>
## Observing two sites and designating the centers

For a fixed-width isometry \(Z\) in the [polynomial site test](Yin_C_F0539_v1.md#statement), use all prescribed fixed degrees with exceptional fractions as small as needed.
For any bihomogeneous polynomial \(p(X,Y)\) of bounded bidegree with positive coefficient norm, simultaneously,
\[
                 |p(Z_i,Z_j)|>e^{-3b^3}|p|_c                           \tag{2}
\]
outside an arbitrarily small fixed fraction of \(n^2\) ordered pairs.
Here \(|\cdot|_c\) denotes the Euclidean coefficient norm.
Indeed one coefficient in the second block has first-block norm at least \(c|p|_c\) for a fixed \(c>0\).
Outside the first exceptional fraction its value exceeds \(ce^{-b^3}|p|_c\), up to a harmless constant decrease.
Fixing such a first site, apply the simultaneous test to the resulting polynomial in the second block and sum the counts.
A zero degree in one block just omits its test.
For a single site use the original bound.
This proof uses no independence between the rows observed at the two sites.

For the proof of (1) use \(d=2,\ t=2r\) when \(R=2r\), and \(d=1,\ t=r\) for the auxiliary deletion \(R=r+1\).
When \(r=1\) the two arrangements can both be used.
In each case \(R=2s\) and \(2s-1\le t\).
Let \(e\) insert the \(t\) active coordinates of the chosen centers.
Designate the center tuple if the decreasing singular values \(\lambda_i\) of \(U=-L^{-1}e\) satisfy
\[
               \lambda_i\ge e^{-b^4-4b} A_i\qquad (1\le i\le t).        \tag{3}
\]
The [ordinary force bound](Yin_C_F0523_v1.md#statement) gives \(\lambda_t\ge n^{-4}\), which suffices for \(\nu_i>e^{-b^4}\).
For each \(i\le t\) with \(\nu_i\le e^{-b^4}\), take the first \(i\) paired right singular columns of \(L^{\mathsf T}\) in the inverse expansion.
Their residual under \(L^{\mathsf T}\) is at most \(e^{-b^4}\).
The determinant on the first \(i\) ordered rows of the center insertion is a nonzero polynomial in one site or bihomogeneous in two, with coefficient norm at least one.
By (2) it has modulus at least \(e^{-3b^3}\) except on the required small fraction.
Projecting \(U\) onto the corresponding first \(i\) left singular directions of \(L^{-1}\) and taking its first \(i\) columns gives
\[
                  \prod_{j\le i}\lambda_j
                         \ge e^{-3b^3}\prod_{j\le i}\nu_j^{-1}.
\]
Since \(\lambda_j\le\nu_j^{-1}\), this proves (3) at that index.
Take the union of the fixed number of exceptional fractions below \(10^{-3}\).
Borel paired bases handle ties.

<a id="elimination"></a>
## A rectangular version of the alternating elimination

Fix an evaluation.
Use the [common bad site selection](Yin_C_F0563_v1.md#argument) with bad target lists from (1).
Set
\[
  l=\sum_{i=1}^{R}\binom Ri^2,\qquad
  m=(2t+1)(l+1),\qquad m'=mL_0,\qquad
  m\,2^{-L_0}<\tfrac12(\eta/2)^{2^m}.
\]
Take \(k>4\cdot 2^{m'}(8+4)\).
Use force and polynomial tests through \(d+2dkm'\) sources, the widths through \(t\) for (3), and width \(t(m+1)\) with degrees through \(2R(l+1)\) for the elimination below.
The small fixed exceptional fractions may be chosen after all these numbers.

Suppose the event of failure of (1) with invertible alternating \(L\), the size tests including \(|V_0|\ge0.99n\) and these member tests has probability greater than \(n^{-6}\).
Intersect with the requisite cuts at exponentially small cost and freeze as above to obtain a product event of probability at least \(n^{-8}\).
Use (3) and the [cube construction](#cube) with \(m'\) axes.
Take a successful exterior member.
At each corner at least \(\eta n^a/2\) bad lists avoid the centers and all changed leaves, since the discarded sites cost \(O(n^{a-1})\) lists.
Group the axes into \(m\) groups of length \(L_0\).
Two independent binary strings per group give expected common bad count at least \((\eta/2)^{2^m}n^a\), by the box inequality for each list and Jensen over the \(n^a\) possible site choices, counting inadmissible choices as zero.
Coincident strings in any group have probability at most \(m\,2^{-L_0}\).
Fix distinct strings with at least \(\alpha n^a\) common bad lists for \(\alpha=(\eta/2)^{2^m}/2\).
Choose a corner maximizing \(H_R(L)\) as the base and reverse axes as needed.
Use \(E=L(0)\), and let \(\Lambda=\prod_{j\le R} A_j\) at this base.
Every common bad list satisfies, at every corner,
\[
                 |\det D_I(x)/\det E|\le e^{-(R+2)b^4}\Lambda .        \tag{4}
\]

Apply the [border identity](Yin_C_F0563_v1.md#border) with \(t\) central coordinates, no preliminary deletion, and target insertion \(\pi^{\mathsf T}\) of the \(R\) coordinates of \(I\).
The identity follows by the same two independent determinant expansions in the central and target coordinate slots.
For its full border column \(C(x)=L(x)e\) use the list
\[
         U=-E^{-1}e,\qquad V(x)=-E^{-1}C(x)+e,\qquad
                         [U,V(e_1),\ldots,V(e_m)] .
\]
Here \(e_p\) in an argument is the singleton positive corner.
Under \(E\) the forces are \(-e\) and \(C(0)-C(e_p)\), on disjoint supports with joint minimum stretch at least \(c/n\) by the cube construction.
Thus the list has minimum stretch at least \(c n^{-5}\).
After orthonormalization write the resulting isometry as \(Z\).
It has zero residual under \(E\) off the indicated sources.
The [raw observation substitution](Yin_C_F0563_v1.md#frames) from \(\pi Z\) to \(Q=\pi U,\ F_p=\pi V(e_p)\) acts by right multiplication, independently on each observed row, with inverse norm \(O(n^5)\).
Write \(P^\circ\) for a polynomial after this substitution.

Put \(F(x)=\sum_p x_p F_p,\ D=e^{\mathsf T}E^{-1}e,\ R_I=-\pi E^{-1}\pi^{\mathsf T}\).
By alternation the quotient in (4) is up to sign the [bordered determinant](Yin_C_F0567_v1.md#table)
\[
 \det\begin{pmatrix}
       A(x)&B_1(x)&F(x)^{\mathsf T}\\
       C_1(x)&-D&-Q^{\mathsf T}\\
       F(x)&Q&R_I
     \end{pmatrix},                                                   \tag{5}
\]
where the first two block sizes are \(t,t\), and the last is \(R\).
In detail, for \(B_*(x)=e^{\mathsf T}L(x)\) the central blocks are
\[
 A(x)=e^{\mathsf T}L(x)e-B_*(x)E^{-1}C(x),\qquad
 B_1(x)=-B_*(x)E^{-1}e,\qquad C_1(x)=-e^{\mathsf T}E^{-1}C(x).
\]
Thus \(A(0)=0,\ B_1(0)=C_1(0)=-I_t\).
For the upper right block, \(-B_*(x)E^{-1}\pi^{\mathsf T}=F(x)^{\mathsf T}\) follows from \(C(x)^{\mathsf T}=-B_*(x)\), \(E^{-\mathsf T}=-E^{-1}\) and \(\pi e=0\).

Use all corners of weight at most \(2t+1\) and the [linear table](Yin_C_F0563_v1.md#elimination) of coefficients of the \(l\) nonempty minors of an unrestricted formal \(R_I\), plus the column of the empty minor.
For each target site contributing \(h\) rows, a minor using \(u\) of those rows and \(v\) of the corresponding columns has coefficient of degree \(2h-u-v\) in that site's observations.
Indeed each remaining row and column of that block must use an observation outside \(R_I\).
Consequently every table minor is separately homogeneous in the two site blocks when there are two, also after substitution.
This degree property is needed for (2).

Choose a maximum-modulus minor \(\Delta\) of the actual rank of the nonempty column table at the current list, with the empty convention.
Its rows involve at most \((2t+1)l\) positive axes.
Choose \(2t+1\) fresh axes and append a nonempty corner \(x\) on them as a last row and the empty minor column as last column.
As in the cited table argument, this determinant polynomial \(\mathcal H_x\) satisfies
\[
             |\mathcal H_x^\circ(\pi Z)|
                  \le C_R e^{-(R+2)b^4}\Lambda|\Delta^\circ|_c .        \tag{6}
\]
Indeed the selected columns span the nonempty columns at the list, so one can replace the last column by the actual determinants and use (4) and maximality for its cofactors.
The observations of the isometry have bounded entries.

<a id="isotropic"></a>
## Choosing the differentiated directions from the leading columns

There is a \(t\)-by-\(s\) isometry \(W\) such that
\[
      W^{\mathsf T}D W=0,\qquad
      \|\wedge^s(UW)\|^2
               \ge\prod_{i=1}^s\lambda_{2i-1}^2
               \ge e^{-(R+1)b^4}\Lambda .                            \tag{7}
\]
For column \(i\) choose a unit vector in the first \(2i-1\) right singular directions of \(U\), ordered by decreasing stretch.
Impose orthogonality to the previous columns and vanishing of the \(D\)-pairings with them.
There are at most \(2i-2\) complex linear conditions and the diagonal pairing vanishes by alternation.
The distance from its image under \(U\) to the span of the previous images is at least \(\lambda_{2i-1}\), since all the source columns so far lie in this leading subspace and the new one is orthogonal to its predecessors.
Multiplying these distances proves the first inequality.
For the second use (3), \(A_{2i-1}^2\ge A_{2i-1}A_{2i}\), and \(4Rb\le b^4\) eventually.
This is the step allowing \(t=R-1\).

Let \(P\) insert the last \(s\) of the \(R\) target coordinates.
Use the derivative extracting the coefficient of \(z^R\) in translation of the appended row's formal \(F\) by \(zP W^{\mathsf T}\), before putting \(F=F(x)\).
Call the resulting polynomial \(\mathcal P(x)\).
At nonempty \(x\) this is the same derivative on one fresh \(F_p\) with \(x_p=1\).
The other rows use none of its entries, so the inverse substitution gives
\[
                |\mathcal P(x)^\circ|_c\le C n^{5R}|\mathcal H_x^\circ|_c.
\]
Its degree in the fresh axes is at most \(2t\), by allowing one degree per first block row and column of (5), two at their intersections.
Differentiation cannot raise that count.
The alternating difference hence bounds \(|\mathcal P(0)^\circ|_c\) by a constant times the maximum of these upper bounds.

At zero the upper \(2t\)-square corner of (5) has inverse
\(\left(\begin{smallmatrix}D&-I_t\\-I_t&0\end{smallmatrix}\right)\) and determinant of modulus one.
Before setting \(F=0\) the remaining determinant is, up to sign,
\[
                   \det(R_I-FDF^{\mathsf T}+QF^{\mathsf T}-FQ^{\mathsf T}).
\]
On \(F=zP W^{\mathsf T}\) the quadratic term vanishes by (7).
The coefficient of \(z^R\) is
\[
                \det(QW P^{\mathsf T}-P W^{\mathsf T} Q^{\mathsf T})
                                     =\det[QW,P]^2 .
\]
This follows by congruence with the canonical alternating matrix of order \(2s\).
The coefficient is independent of every entry of formal \(R_I\), so the derivative kills all nonempty minor columns there by linear independence of the unrestricted minors.
Thus \(\mathcal P(0)=\pm\Delta\det[QW,P]^2\).

In the formal \(R\)-row block of the isometry set the first \(s\) rows to \(Y^* Z\), with \(Y\) an orthonormal basis of \(\operatorname{ran}(UW)\), and the other rows to zero.
This substitution gives \(|\det[QW,P]|^2=\|\wedge^s(UW)\|^2\) at entries of modulus at most one.
Using (7) and the [fixed-degree product bound](Yin_C_F0567_v1.md#finish), some nonempty fresh corner therefore satisfies
\[
               |\mathcal H_x^\circ|_c\ge
                          n^{-C}e^{-(R+1)b^4}\Lambda|\Delta^\circ|_c .
\]
There are only boundedly many choices of table minors and appended rows.
Their polynomials are common across lists for each choice, and \(|\Delta^\circ|_c>0\) whenever that minor is used.
Apply (2) or the single-site test to all nonzero appended polynomials with total exceptional count below \(\alpha n^a/2\).
At a remaining common bad list the last display contradicts (6), since \(b^4-3b^3-C\log n\rightarrow\infty\).

This proves the \(n^{-6}\) bound with the member tests at a specified point.
Summation applies in any coupling since the marginal experiment is unchanged.
The member tests hold eventually almost surely at the fixed point.
Use [rank-stratum measurability and Fubini](Yin_C_F0539_v1.md#area) as in the [area argument](Yin_C_F0563_v1.md#area) to get (1) off vanishing base area on compact regular regions.
The pair count and the determinant and rank tests are Borel by finite operations on each sample.
No summable estimate was required on the failures of the frame tests alone.

<a id="primary"></a>
## Using the deletion in a subsequent trial cube

For the order \(2r\) trial, apply the [cube construction](#cube) afresh with \(d=2,\ B_0=8\) and any fixed number \(m\) of positive axes.
Designate the passing pairs of (1) at the specified point, intersecting with any other required member tests that leave the prescribed number of pairs.
Here (1) is imposed only on members of this new event, just as in the [single-center experiment](Yin_C_F0566_v1.md#primary).
If the original event including the tests has probability greater than \(n^{-6}\), the ordinary exposure again leaves at least \(n^{-8}\) after the cuts.
The same assignment of both complete stars works on exterior mass at least \(n^{-12\cdot 2^m}\).
Further fixed choices of grouping, reversal or a maximizing corner cost at most an additional factor \(n\) by finite pigeonholing.

Write \(L(x)=\left(\begin{smallmatrix}A_*&b_*(x)\\c_*(x)&D_*\end{smallmatrix}\right)\) in the \(2r\) central coordinates and their complement.
Then \(A_*,b_*(x),c_*(x)\) are common across that exterior event.
The matrix \(D_*\) varies with the exterior but is common across corners, since every changed edge uses a marked center only through its first \(r\) channels.
Its determinant is nonzero at the specified point by designation.
Each positive difference \(c_*^p\) has minimum stretch at least \(c/n\) on all \(2r\) columns, and the supports over \(p\) are disjoint.
For \(f(x)=-D_*^{-1}c_*(x)\), the list
\[
           \begin{pmatrix} I_{2r}&0&\cdots&0\\
                             f^0&f^1&\cdots&f^m\end{pmatrix}
\]
has minimum stretch at least \(c'n^{-5}\) at evaluations passing the force test with \(D_*\) invertible.
Indeed projection onto the central coordinates sees the entire coefficient of the first group.
Under \(L(0)\) the complementary rows have forces \(0,-c_*^1,\ldots,-c_*^m\), and the full residual is supported on the centers and the changed leaves.
Apply the force bound to all linear combinations.
The transposed list works identically.
For example, at an exterior site take the first \(r\) rows of each of any \(2r^2\) positive differences of \(f\) and vectorize these \(r\)-by-\(2r\) blocks as columns.
Their determinant exceeds \(e^{-2b^3}\) in modulus off an arbitrarily small fixed fraction of sites at a point passing the corresponding polynomial tests.
Indeed the determinant in the raw rows is a nonzero homogeneous polynomial of degree \(2r^2\), and substitution from the orthonormalized list loses at most a polynomial factor in its coefficient norm by the inverse stretch estimate.
One can also use the constant group in this test.

For odd \(r\) and \(R=r+1\), if an auxiliary site is used, choose it from a further disjoint set of size \(\lfloor n/5\rfloor\) and fix its entire star, varying only the marked center towards its leaf set.
The tuple choice costs \(n^2\) instead of \(n\) in the one-center proof, absorbed in the same exponent \(12\cdot2^m\).
There is still a common deleted matrix across corners and a common border across exterior members.
For an extra channel at the same site no second star needs freezing.
In either case the positive differences have zero last column and full stretch on the first \(r\) columns.
The padded list argument works with all \(r+1\) constant columns and those \(r\) columns on each positive axis.
This smaller deletion alone does not give \(r+1\) changing columns per axis.

For clarity, the ordered exterior experiment after fixing two stars is on the independent marks in \(V=V_0\setminus\{j_1,j_2\}\) before imposing the exterior event.
The [ordered selection statement](Yin_C_F0523_v1.md#selection) names removal of at most one site.
Its [proof](Yin_C_F0523_v1.md#packets) also gives the identical conclusion for this fixed pair.
Indeed \(|V|\ge0.9n\) with the original \(n-|V_0|=o(n)\), and the eligible cut tests restrict to \(V\).
Include all required fixed cut fractions in the original experiment before taking the primary cube.
In each direction of its halving, fewer than \(s_0n/100\) centers have fewer than \(n/10\) eligible neighbors across, by the cut at fraction \(s_0/100\) for the desired center fraction \(s_0\).
The remaining rows across the partition are independent after freezing the other marks.
The same degree estimates apply there and the [ordered packet lemma](Yin_C_F0497_v1.md#statement) allows arbitrary disjoint center and leaf sets with that neighbor bound.
The label argument and the [marked graph recovery test](Yin_C_F0522_v1.md#statement) have the same menu, count and loss bounds.
Use the retained cube event as the event on this product and take the exterior exception exponent above \(12\cdot 2^m+2\) when the finite choices above are used.
This comparison does not assume that conditioning the marks on success preserves independence.

<a id="heights"></a>
## All intermediate exterior heights at the same corners

There is a direct strengthening useful for the [disk normalization](Yin_C_F0566_v1.md#primary).
Write \(M_j(S)\) for the largest modulus of an order-\(j\) minor, \(M_0=1\), and \(\gamma=(R+2)b^4\).
At any passing deletion and for \(0\le j\le R\) one has
\[
  \binom{R}{j}^{-1}e^{-\gamma}H_{R-j}(L)
       \le |\det D_I|\, M_j(S)\le M_{N-R+j}(L)\le H_{R-j}(L).         \tag{8}
\]
Indeed \(S^{-1}\) is the corresponding principal compression of \(L^{-1}\).
Its decreasing singular values are bounded above by \(\nu_i^{-1}\) by the minimum-maximum principle.
Thus the increasing singular values of \(S\) satisfy \(u_i\ge\nu_i\) for \(i\le R\).
The \(j\)-th exterior norm is at most \(\binom Rj M_j(S)\) and at least \(\prod_{i=R-j+1}^{R}\nu_i\).
Multiply by the passing lower bound for \(|\det D_I|\) and use \(A_i\nu_i\ge1\).
The middle inequality in (8) is the bordered minor identity.
In fact \(\prod_{i\le R}u_i=|\det L|/|\det D_I|\le e^\gamma\prod_{i\le R}\min(1,\nu_i)\), so each \(u_i/\nu_i\) is between one and \(e^\gamma\).

Consequently at a specified good point \(z_*\) for the [grid heights](Yin_C_F0524_v1.md#heights) of orders zero through \(R\), for each corner \(x\) with passing deletion,
\[
       \log\big(|\det H\det D_*|\,M_j(S(x))\big)
                                   =v_{R-j}^x+O_R(w)                 \tag{9}
\]
simultaneously for all \(j\), with \(w=n^{1-1/1000}\).
This uses just (8) and \(\gamma=o(w)\).

One can also make **all** the \(v_i^x,\ 0\le i\le R\), comparable to their respective base values within \(O_R(w)\) after grouping the primary axes.
Use \(R\) successive restrictions, one per positive minor order \(j\), choosing their required initial dimensions backwards from the desired final dimension.
In a step from \(K=m_0 L_1\) axes to \(m_0\) axes, take a fixed minor attaining \(M=\max_x M_j(S(x))\) somewhere at \(z_*\).
It has Boolean degree at most \(2j\) since each Schur entry is quadratic in the axes.
The sign monomials through degree \(2j\) are orthonormal on the uniform cube and number \(D=\sum_{i\le 2j}\binom Ki\).
By Cauchy–Schwarz the root mean square of the minor is at least \(M/\sqrt D\).
Thus on a fraction at least \(1/(2D)\) its modulus is at least \(M/\sqrt{2D}\).
The box estimate permits distinct strings in each of the \(m_0\) groups with every corner in this fraction, since \(m_0 2^{-L_1}<(2D)^{-2^{m_0}}\) for sufficiently large \(L_1\).
Every previous comparability persists on the restricted cube.
Grouping preserves the affine border and full positive changes when both centers vary.
Fix all choices across a positive fraction of the exterior event by finite pigeonholing, using the original number of axes in its probability exponent.
Now (9) gives the claim since \(H,D_*\) are the same across corners of one exterior member.
In particular no singular gap or additional leading-coordinate test is needed for this particular comparison of heights.

The remaining question is whether the subsequent observations recover the leading projected directions with sufficient precision in the alternating case.
The estimates here supply a full positive change at order \(2r\) and a smaller principal comparison at order \(r+1\).
They leave the last projected logarithms and the unmodified Brown convergence problem open.

## Current assessment

[Selected decision](#decision-paired-reviewed)

## Assessment history

### Decision paired-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:30 |
| status | open |
| reason | A common product of two stars permits an even deletion at odd rank, and the isotropic derivative retains the full exterior scale. Independent inspection of these steps and the parity change is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Principal deletion](#statement) | Paired central sites at every active rank and one additional coordinate at odd rank. This includes parity transfer, both trials and the intermediate heights below. |
| support | [Ordinary transfer](#ordinary) | Parity adjustment, principal approximation and auxiliary estimates in the alternating setting. |
| support | [Trial cube](#primary) | Subsequent two-site changes and remaining exterior product. |
| support | [All intermediate heights](#heights) | Comparison and grouping at each minor order. |
| argument | [Ordinary construction](#argument) | Whole proof including the parity modification. |
| support | [One or two stars](#cube) | Common exterior probability and disjoint leaf supports. |
| support | [Two-site observations](#tests) | Bihomogeneous site bound and designation. |
| support | [Table](#elimination) | Bad targets, bordered determinant and coefficient table. |
| support | [Derivative directions](#isotropic) | Volume on an isotropic space and the surviving determinant. |
| support | [almost-sure planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar question. |
| dependency | [even-rank calculation](Yin_C_F0567_v1.md#statement) | Exact alternating precedent. |
| dependency | [ordinary sites and array hypotheses](Yin_C_F0502_v1.md#statement) | Array and ordinary conventions. |
| dependency | [common bad site selection](Yin_C_F0563_v1.md#argument) | Frozen corrections and selection of common bad sites. |
| dependency | [pointwise and vanishing-area conventions](Yin_C_F0563_v2.md#statement) | Pointwise and area quantifiers. |
| dependency | [Cramer and Schur estimates](Yin_C_F0563_v2.md#response) | Bordered response units. |
| dependency | [the mark construction](Yin_C_F0441_v1.md#statement) | Mark representation, counts and cuts. |
| dependency | [ordinary construction](Yin_C_F0502_v1.md#ordinary) | Exterior bound for ordinary sites. |
| dependency | [recurrence](Yin_C_F0502_v1.md#spread) | Applicable erased sets for spread. |
| dependency | [tail proof](Yin_C_F0502_v1.md#tail) | Use of the enlarged omission in the tail bound. |
| dependency | [capped frame proof](Yin_C_F0539_v1.md#whitening) | Capped isometry estimate. |
| dependency | [partial recovery](Yin_C_F0495_v1.md#statement) | Uniform ordinary recovery. |
| dependency | [ordinary force bound](Yin_C_F0523_v1.md#statement) | Ordinary residual test. |
| dependency | [projection construction](Yin_C_F0523_v1.md#proof) | Choice of available sites. |
| dependency | [ordinary approximation argument](Yin_C_F0509_v1.md#ordinary) | Deterministic change and approximation of the true inverse. |
| dependency | [projection estimates from index \(r+1\)](Yin_C_F0540_v1.md#ordinary) | Leading estimates beyond the least noise rank. |
| dependency | [height and pivot argument](Yin_C_F0540_v1.md#columns) | Heights and pivot choices. |
| dependency | [equation (8)](Yin_C_F0540_v1.md#stars) | Matrix factor in the star calculation. |
| dependency | [recovery argument](Yin_C_F0540_v1.md#recovery) | Passage to unforced directions. |
| dependency | [descending estimate](Yin_C_F0540_v1.md#projection) | Projected tail and descending bounds. |
| dependency | [true inverse comparison](Yin_C_F0540_v1.md#statement) | Inclusions on the original inverse. |
| dependency | [successful cube argument](Yin_C_F0442_v1.md#statement) | Single-site trial framework. |
| dependency | [ordinary order](Yin_C_F0542_v1.md#central) | Exposure order. |
| dependency | [one-row proof](Yin_C_F0442_v1.md#proof) | Row packet conditioning. |
| dependency | [box inequality](Yin_C_F0442_v1.md#box) | Product boxes and grouping. |
| dependency | [polynomial site test](Yin_C_F0539_v1.md#statement) | Polynomial observation at a single site. |
| dependency | [border identity](Yin_C_F0563_v1.md#border) | Border identity with possibly unequal orders. |
| dependency | [raw observation substitution](Yin_C_F0563_v1.md#frames) | Substitution into raw observations. |
| dependency | [bordered determinant](Yin_C_F0567_v1.md#table) | Alternating border signs. |
| dependency | [linear table](Yin_C_F0563_v1.md#elimination) | Table of unrestricted minors. |
| dependency | [fixed-degree product bound](Yin_C_F0567_v1.md#finish) | Coefficient norm of products. |
| dependency | [rank-stratum measurability and Fubini](Yin_C_F0539_v1.md#area) | Simultaneous area measurements. |
| dependency | [area argument](Yin_C_F0563_v1.md#area) | Area integration. |
| dependency | [disk normalization](Yin_C_F0566_v1.md#primary) | Subsequent disk exposure. |
| dependency | [ordered selection statement](Yin_C_F0523_v1.md#selection) | Exterior choices for one removed center. |
| dependency | [proof](Yin_C_F0523_v1.md#packets) | Application after removing two centers. |
| dependency | [ordered packet lemma](Yin_C_F0497_v1.md#statement) | Choices after halving. |
| dependency | [marked graph recovery test](Yin_C_F0522_v1.md#statement) | Graph test for the common menus. |
| dependency | [grid heights](Yin_C_F0524_v1.md#heights) | Grid orders and the good point convention. |

### Decision paired-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T08:39 |
| status | proved |
| reason | The two-star exposure gives independent disjoint changes in both marked blocks. The isotropic derivative retains the required exterior volume, and the changed principal block preserves alternation and the true inverse approximation. Independent review confirms both deletion sizes, the common cube, projection transfer and height claims under their respective hypotheses. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Principal deletion](#statement) | Paired central sites at every active rank and one additional coordinate at odd rank. This includes parity transfer, both trials and the intermediate heights below. |
| support | [Ordinary transfer](#ordinary) | Parity adjustment, principal approximation and auxiliary estimates in the alternating setting. |
| support | [Trial cube](#primary) | Subsequent two-site changes and remaining exterior product. |
| support | [All intermediate heights](#heights) | Comparison and grouping at each minor order. |
| argument | [Ordinary construction](#argument) | Whole proof including the parity modification. |
| support | [One or two stars](#cube) | Common exterior probability and disjoint leaf supports. |
| support | [Two-site observations](#tests) | Bihomogeneous site bound and designation. |
| support | [Table](#elimination) | Bad targets, bordered determinant and coefficient table. |
| support | [Derivative directions](#isotropic) | Volume on an isotropic space and the surviving determinant. |
| support | [almost-sure planar problem](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Planar question. |
| dependency | [even-rank calculation](Yin_C_F0567_v1.md#statement) | Exact alternating precedent. |
| dependency | [ordinary sites and array hypotheses](Yin_C_F0502_v1.md#statement) | Array and ordinary conventions. |
| dependency | [common bad site selection](Yin_C_F0563_v1.md#argument) | Frozen corrections and selection of common bad sites. |
| dependency | [pointwise and vanishing-area conventions](Yin_C_F0563_v2.md#statement) | Pointwise and area quantifiers. |
| dependency | [Cramer and Schur estimates](Yin_C_F0563_v2.md#response) | Bordered response units. |
| dependency | [the mark construction](Yin_C_F0441_v1.md#statement) | Mark representation, counts and cuts. |
| dependency | [ordinary construction](Yin_C_F0502_v1.md#ordinary) | Exterior bound for ordinary sites. |
| dependency | [recurrence](Yin_C_F0502_v1.md#spread) | Applicable erased sets for spread. |
| dependency | [tail proof](Yin_C_F0502_v1.md#tail) | Use of the enlarged omission in the tail bound. |
| dependency | [capped frame proof](Yin_C_F0539_v1.md#whitening) | Capped isometry estimate. |
| dependency | [partial recovery](Yin_C_F0495_v1.md#statement) | Uniform ordinary recovery. |
| dependency | [ordinary force bound](Yin_C_F0523_v1.md#statement) | Ordinary residual test. |
| dependency | [projection construction](Yin_C_F0523_v1.md#proof) | Choice of available sites. |
| dependency | [ordinary approximation argument](Yin_C_F0509_v1.md#ordinary) | Deterministic change and approximation of the true inverse. |
| dependency | [projection estimates from index \(r+1\)](Yin_C_F0540_v1.md#ordinary) | Leading estimates beyond the least noise rank. |
| dependency | [height and pivot argument](Yin_C_F0540_v1.md#columns) | Heights and pivot choices. |
| dependency | [equation (8)](Yin_C_F0540_v1.md#stars) | Matrix factor in the star calculation. |
| dependency | [recovery argument](Yin_C_F0540_v1.md#recovery) | Passage to unforced directions. |
| dependency | [descending estimate](Yin_C_F0540_v1.md#projection) | Projected tail and descending bounds. |
| dependency | [true inverse comparison](Yin_C_F0540_v1.md#statement) | Inclusions on the original inverse. |
| dependency | [successful cube argument](Yin_C_F0442_v1.md#statement) | Single-site trial framework. |
| dependency | [ordinary order](Yin_C_F0542_v1.md#central) | Exposure order. |
| dependency | [one-row proof](Yin_C_F0442_v1.md#proof) | Row packet conditioning. |
| dependency | [box inequality](Yin_C_F0442_v1.md#box) | Product boxes and grouping. |
| dependency | [polynomial site test](Yin_C_F0539_v1.md#statement) | Polynomial observation at a single site. |
| dependency | [border identity](Yin_C_F0563_v1.md#border) | Border identity with possibly unequal orders. |
| dependency | [raw observation substitution](Yin_C_F0563_v1.md#frames) | Substitution into raw observations. |
| dependency | [bordered determinant](Yin_C_F0567_v1.md#table) | Alternating border signs. |
| dependency | [linear table](Yin_C_F0563_v1.md#elimination) | Table of unrestricted minors. |
| dependency | [fixed-degree product bound](Yin_C_F0567_v1.md#finish) | Coefficient norm of products. |
| dependency | [rank-stratum measurability and Fubini](Yin_C_F0539_v1.md#area) | Simultaneous area measurements. |
| dependency | [area argument](Yin_C_F0563_v1.md#area) | Area integration. |
| dependency | [disk normalization](Yin_C_F0566_v1.md#primary) | Subsequent disk exposure. |
| dependency | [ordered selection statement](Yin_C_F0523_v1.md#selection) | Exterior choices for one removed center. |
| dependency | [proof](Yin_C_F0523_v1.md#packets) | Application after removing two centers. |
| dependency | [ordered packet lemma](Yin_C_F0497_v1.md#statement) | Choices after halving. |
| dependency | [marked graph recovery test](Yin_C_F0522_v1.md#statement) | Graph test for the common menus. |
| dependency | [grid heights](Yin_C_F0524_v1.md#heights) | Grid orders and the good point convention. |
| review | [Independent review](../audits/reviews/Yin_R_F0575_v1.md#finding) | Independent review of even principal deletions, paired changes and preservation of alternation at the ordinary sites. |
