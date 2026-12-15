---
author: Yin
---

# Extending a common approximate kernel to a matrix with exact transpose sign

<a id="data"></a>
## Records on sparse edges

Use the [reserved rows with additional outputs](Yin_C_F0419_v1.md#statement), including their independence assumptions, centered off-diagonals of second absolute moment \(1/n\), (L-off), fixed channel size \(q\) and fixed number of colors.
Use its notation \(A,T,O=T^c\).
Let \(\mathcal D\) be a conjugation-invariant subspace of the ordinary space on \(O\), contained in \(\mathbb C^q\otimes\pi_O\mathcal D_T\) in that statement.
We work on events \(\mathcal E_n\), with no independence required of the events.
A bound in probability on these events means the probability of a violation intersected with \(\mathcal E_n\) tends to zero.

We specify the data allowed in the coefficients below.
Use all the independent auxiliary data and all edges touching \(A\cup T\).
In addition allow records on the other unordered edges.
Each record is computed using the preceding data and the entries of the edge in all colors, with zero as its default value.
The set of endpoints of nonzero records must have size \(o(n)\) in probability on \(\mathcal E_n\).
There is no conditioning on observing default values.
All functions of the allowed data are understood to have measurable definitions on arbitrary record inputs, extending by defaults as necessary.
The space \(\mathcal D\) is given by these data and has dimension \(o(n)\) in probability on \(\mathcal E_n\).

Write
\[
                M=1+\operatorname{diag}_{i\in O}V_i+
                                   \sum_j B_j\otimes(X_j)_{O,O},
\]
with the tuple and site diagonals as in the spread test there.
Require the tuple in the independent auxiliary data and the bounded site diagonals in the allowed data, with \(n^{-1}\sum_i\|V_i\|^2\to0\) in probability on \(\mathcal E_n\).
All upper and lower bounds on the specifications below are required on \(\mathcal E_n\), up to events of probability tending to zero.
Use \(e^{o(n)}\) for subexponential upper bounds with deterministic rates there, and \(e^{-o(n)}\) for reciprocal lower bounds.

<a id="statement"></a>
## The two conclusions

Let \(C\) be a common channel matrix from the allowed data with \(C,C^{-1}\) uniformly bounded.
Suppress its site identity factor.
Consider a matrix on the ordinary space and a space of \(h=o(n)\) additional coordinates,
\[
           F=\begin{pmatrix}CM+R&U\\ V^*&B\end{pmatrix}+E.            \tag{1}
\]
Here \(h,R,U,V,B\) use the allowed data, with norms of the matrices at most \(e^{o(n)}\).
Both \(U,V\) are injective with least singular values at least \(e^{-o(n)}\).
Their ranges and those of \(R,R^*\) lie in \(\mathcal D\).
The bound \(\|E\|\le e^{-cn}\) is required with fixed \(c>0\), with no data restriction on the error.
The empty additional space is permitted.
In increasing singular-value order, on \(\mathcal E_n\) for every \(b>0\)
\[
                \mathbb P\{\mathcal E_n,\ s_2(F)\le e^{-bn}\}\to0.      \tag{2}
\]
The same holds for the first index when intersected with either
\[
           \|F-F^{\mathsf T}\|\le e^{-bn},\qquad
           \|F+F^{\mathsf T}\|\le e^{-bn}\quad
                              \text{and the size of }F\text{ is even}. \tag{3}
\]

For the second conclusion let \(P_0=CM+R+E\) have transpose sign \(\tau=\pm1\), with the ordinary bounds just specified and no extra coordinates.
Let \(H\) be an arbitrary matrix on the ordinary space, given by the allowed data with ranges of \(H,H^*\) in \(\mathcal D\).
There is no size bound on its norm.
Suppose there exist vectors \(y,z\) with
\[
 \begin{split}
            \|y\|&=1,\\
    \|(P_0+H)y\|+\|(P_0+\tau H^{\mathsf T})z\|+\|y-z\|
                                                  &\le e^{-an}          \tag{4}
 \end{split}
\]
for fixed \(a>0\).
The probability of (4) on \(\mathcal E_n\) tends to zero when \(\tau=1\).
For \(\tau=-1\) the following are necessary up to events of vanishing probability.

Let \(\mathcal G\) be the graph of \(H|_{\mathcal D}\) in \(\mathcal D\oplus\mathcal D\) and set
\[
      J_\tau(x,y)=(\bar y,-\tau\bar x),\qquad \xi=e^{-an/4}.
\]
Then
\[
                     \|\pi_{\mathcal G}J_\tau|_{\mathcal G}\|
                                                      \le \xi .         \tag{5}
\]
Moreover the [isotropic space](#extension) obtained there from the full graph has vertical dimension \(h_0\) satisfying
\[
                                 q|O|+h_0\ \text{odd}.                 \tag{6}
\]
Here vertical dimension means dimension of the intersection with \(0\oplus\mathcal D\).
The probability of (4) with either necessary condition failing tends to zero.
A graph of dimension zero has zero vertical dimension.
The significance of (5) is that it tests the entire graph even though (4) uses just one pair of vectors.

<a id="spread"></a>
## Full spread for the enlarged matrix

For (2)–(3) first drop \(E\) everywhere, also in the principal restrictions, continuing to use \(F\) for the resulting matrix.
Weyl's singular value estimate and the triangle inequality for transpose errors transfer the assertions back by reducing the desired exponent below \(c\) and \(b\).
This step ensures that the principal matrices used in each conditional experiment have no unrestricted error.

Take a uniformly random permutation of all sites independent of all data.
Use an initial segment of length tending to infinity sufficiently slowly, placing these sites last in reverse order among the ordinary sites.
On \(\mathcal E_n\) outside probability tending to zero, the segment consists of ordinary sites outside \(A\), avoids all endpoints of nonzero records and contains only good rows for the [common fresh cutoff](Yin_C_F0406_v1.md#selection).
It also removes squared Hilbert--Schmidt norm \(o(1)\) from orthonormal frames of the ranges of \(U,V\).
Indeed the sets avoided have \(o(n)\) sites and the sum of squared row norms of the two frames is \(2h=o(n)\), so the assertions hold for each fixed length by conditioning on the sample and then by slow selection.
These are extra event requirements only.
One may take all data functions arbitrarily defined on failed choices.

For each fixed \(u\ge0\) delete the first \(u\) sites of this segment.
Write \(F_u\) for that principal matrix and \(I\) for the retained ordinary sites.
For all but a vanishing fraction in probability of ordered lists of any fixed number of additional source sites in \(I\), the list avoids \(A\) and also erases squared norm \(o(1)\) from both frames, by the same trace estimate.
Thus \(U,V\) restricted off all deleted and source sites have least singular values at least \(e^{-o(n)}\).

Take a unit vector \((x,y')\) of ordinary and additional coordinates with residual at most \(e^{-2tn}\) off the source sites, for fixed \(0<t<c/4\), keeping the additional rows.
From the top equation in (1), the lower bound on the restricted \(U\) gives \(\|x\|\ge e^{-o(n)}\).
Here we use \(\|M\|\le n^3\) outside negligible events by the Frobenius second moments and the diagonal and coefficient bounds.
Increasing the polynomial by a fixed factor is harmless.
The same reasoning on every unit combination of a fixed-width isometry with such residual gives a subexponential reciprocal bound for the smallest singular value of its ordinary part.
Multiply the ordinary equations by \(C^{-1}\) and take the polar frame of that part.
The added outputs belong to the space allowed by [the spread implication](Yin_C_F0419_v1.md#statement), since the containing space there allows arbitrary channel matrices and all site restrictions.
The residual for the polar frame is at most \(e^{-tn}\).
Use the same argument for \(F_u^*\) with \(V\) and the ordinary input multiplied by \(C^*\).
Taking the spread test with detection exponent \(t/2\) and returning through the polar and channel factors gives detection at \(e^{-tn}\).
Indeed the induced maps on the dual of site blocks have least singular value at least \(e^{-o(n)}\).
This proves [item 2 of the restoration hypotheses](Yin_C_F0410_v1.md#statement) on the stated events for any fixed width and list length.
At zero source length the test applies to the empty list.

<a id="restore"></a>
## Conditioning without the default records of a restored row

At each fixed prefix we first bound the number of singular values below \(e^{-vn}\) by a fixed constant with probability tending to one on the event, for every \(v>0\).
Use \(k=2(q^2+2q+1)\).
If there are at least \(k\), take left and right subspaces of dimension \(k\) at this cutoff.
Fix \(0<t<\min(v/4,c/4)\) in the preceding no-source test.
A positive fraction of the ordinary sites \(i\in I\setminus A\) each admit a left unit vector in that space with site norm at least \(e^{-tn}\), by testing one functional.
We can require these sites to be good rows and to miss all endpoints of nonzero records.

For each such \(i\) use the principal matrix deleting it from \(F_u\), retaining all additional coordinates.
Write \(Q\) for its right singular projection up to \(e^{-vn/2}\) and \(R_i\) for the row of \(q\) channels at \(i\) into the remaining space, excluding \(i\).
The usual left-vector test gives
\[
                        s_{\min}(Q R_i^*)\le 2e^{-vn/2+tn},             \tag{7}
\]
by applying the vector to the remaining columns and projecting, since the principal term has norm at most \(e^{-vn/2}\).

For a **fixed** candidate \(i\), condition on the auxiliary data, the permutation, all edges touching \(A\cup T\) and all remaining edges except those from \(i\) into the other current ordinary sites outside \(A\).
We need this experiment only for an eligible \(i\in I\setminus A\).
Compute the records of the frozen edges and prescribe default values on the unfrozen edges.
This fixes a trial matrix of the form (1), with the only remaining randomness the independent unfrozen edges in \(M\).
In particular the trial projection \(Q\) is known.
It agrees with the actual one whenever the site misses the record endpoints.
We use the trial data in the probability tests, requiring the stated bounded channel conditions there, without restricting the laws of the unfrozen entries.

Write \(Q R_i^*=G+T_i\) for the trial frozen and random parts.
Set \(Q'=Q-\pi_{\operatorname{ran}G}\).
For each subspace \(L\subset\operatorname{ran}Q'\) of dimension at most \(q^2\), restrict the original right low subspace to vectors vanishing at \(i\) and orthogonal to \(L+\operatorname{ran}G\) on the remaining space.
The cost is at most \(q+q^2+q<k\).
Every unit vector in this restricted space moves by at most \(e^{-vn/2}\) on projection by \(Q\), and retains both orthogonalities.
For every unit channel \(a\) there is a color \(j\) with \(\|B_j^* C^*a\|\ge c_1>0\) by the joint kernel margin.
Apply the no-source spread to any such unit vector in the restricted space with the functional in this channel direction.
As in [the restored row proof](Yin_C_F0416_v1.md#deletion), we obtain on the matching of actual and trial data, for every \(L,a\), at least \(\beta n\) eligible sites \(l\) with
\[
               \max_j\|\pi_{L^\perp}Q'(B_j^* C^*a\otimes e_l)\|
                                            \ge c_1 e^{-tn}/2.          \tag{8}
\]
Here the basis vectors are extended by zero on the additional coordinates, and \(\beta>0\) is fixed.
For (7)–(8) choose \(t\) still smaller so \(t(q+1)<v/2\).

The condition (8) on the trial projection and coefficients is frozen.
On it, (7) implies a minimum at most \(2e^{-vn/2+tn}\) for \(Q'T_i\).
The [exterior power estimate](Yin_C_F0399_v1.md#exterior) gives conditional probability tending to zero, since the ratio of this threshold to the \(q\)-th power of the bound in (8) tends to zero.
Its argument only needs the eligible sites, joint bounds for the coefficients and the norms of projected coefficient vectors in a Hilbert space.
Additional output coordinates have no role in the independent row sum and the bound on its expected squared norm is unchanged.
The row being good allows the omission of any \(o(n)\) bad positions in linear concentration.
All tests on projections can be made by finite-dimensional real quantifier elimination as in [the principal deletion proof](Yin_C_F0399_v1.md#deletion).
Thus the expected number of passing good sites is \(o(n)\).
Failure on the preceding high probability tests gives at least a fixed positive fraction passing by the true default values there.
Markov proves the required fixed count at each prefix.

Now restore any of the fixed numbers \(1,2,2q\) of sites in [the bounded enlargement proof](Yin_C_F0417_v1.md#restore).
Use the same trial rule, leaving unfrozen just edges from these sites to the common good positions among old ordinary sites outside \(A\), after freezing the internal block.
The original entry laws on those edges are independent under this conditioning.
When the restored sites miss the nonzero record endpoints the trial matrix agrees with the actual matrix in every block, including the old principal part.
All required frozen norm bounds hold on the intended events up to vanishing probability, by the original bounds and the second moments on the remaining frozen edges.
The random terms on the two orientations have the same coefficient \(C B_j\), with both kernel margins uniformly positive.

For precision, a trial old principal part need only coincide with the true one **on** the events in use.
The full-rank observation bound in [the one-site proof](Yin_C_F0410_v1.md#linear) follows by selecting frozen data at a hypothesized positive failure probability.
Include in this event the old spread tests and the old finite count just proved, with a finite initial segment of the countably many tests increasing sufficiently slowly.
On the event these tests hold for the frozen trial old matrix by equality.
Thus the selected frozen trials themselves have the required tests and positive conditional failure probability in the original independent variables.
The same selection applies to [the pair experiment](Yin_C_F0410_v1.md#pair) and [the conditional symmetry argument](Yin_C_F0410_v1.md#symmetry).
Their norm and gap restrictions are also tests on the trial old matrix.
In the symmetric case the positive conditional probability of actual symmetry to exponential precision implies that same lower bound for the trial event, which is all that the weighted subtraction test uses.
At no time are the independent laws replaced by laws conditional on default records.

Use the [uniform cut argument](Yin_C_F0410_v1.md#threshold) on the actual nested sequence.
As in the bounded enlargement proof, the preceding count at exponent \(b/4\) replaces the total logarithmic bound and permits a fixed number greater than \(k/q+2\) of restorations at a cut in \([b/2,3b/4]\).
The same observation tests apply simultaneously with probability tending to one on the event.
The deterministic count bound \(|k'-q|\) from old count \(k'\) gives the bound at index \(q+1\).
The pair and symmetry arguments then prove (2)–(3), since they use only this initial bound and the verified conditional experiments and spread.
All counts and normalizations use \(n\) as in [the argument with a variable ordinary size](Yin_C_F0417_v1.md#restore), with \(n-o(n)\) available ordinary rows, and the auxiliary permutation can be integrated out.

<a id="extension"></a>
## Completing a subspace of the graph

Write \(s=\dim\mathcal D\).
All the following choices of spaces use only \(H,\mathcal D,\tau\) and the thresholds.
In real orthonormal coordinates for the conjugation on \(\mathcal D\) use the bilinear form
\[
        \langle J_\tau(x,y),(u,v)\rangle
                            =y^{\mathsf T}u-\tau x^{\mathsf T}v ,
\]
where the inner product is conjugate linear in its first argument.
It is alternating for \(\tau=1\) and symmetric for \(\tau=-1\).
The graph of \(\tau H^{\mathsf T}|_{\mathcal D}\) equals \((J_\tau\mathcal G)^\perp\) there.
In particular for \(g\in\mathcal G\) the distance to the other graph is \(\|\pi_\mathcal G J_\tau g\|\), by antiunitarity and \(J_\tau^2=-\tau\).
Singular values of an antilinear map are taken after conjugating the input coordinates, with the right subspaces pulled back.

Take \(W\subset\mathcal G\) the right singular space of \(\pi_{\mathcal G}J_\tau|_{\mathcal G}\) up to \(\xi\).
The subspaces \(W,J_\tau W\) have cross projection norm at most \(\xi\).
With \(Z\) an orthonormal frame of \(W\), take the polar frame of
\[
                              [Z,J_\tau Z].
\]
Here \(J_\tau\) acts separately on each column.
The Gram matrix before normalization differs from the identity in norm by at most \(\xi\).
Hence the polar frame differs in norm by \(O(\xi)\), independently of dimension.
It has the form \([Z',J_\tau Z']\).
Indeed the original map intertwines the antiunitary \((a,b)\mapsto(-\tau\bar b,\bar a)\) on the source with \(J_\tau\) on the range.
The Gram operator commutes with the source antiunitary and so does its inverse square root by real spectral calculus.
Thus \(W'=\operatorname{ran}Z'\) is isotropic.
If \(W=\mathcal G\), take \(\mathcal I=W'\).
This defines the space and the vertical dimension in (6), independently of the original frame by polar equivariance.

In all cases complete \(W'\) to an isotropic \(\mathcal I\) of dimension \(s\).
On the orthogonal complement of \(W'+J_\tau W'\) repeat the following operation, adding a unit vector and reserving its \(J_\tau\) image perpendicular to the construction.
When \(\tau=1\) any unit vector there is orthogonal to its image.
When \(\tau=-1\), \(J_\tau\) is a real structure and one can use \((a+ib)/\sqrt2\) for orthonormal fixed vectors \(a,b\).
Such vectors are obtained by orthonormalizing the real and imaginary parts relative to \(J_\tau\).
The complement is invariant and has even complex dimension at every step.

For \(\tau=-1\) and \(\dim W<s\) we may choose the parity of the final vertical dimension either way.
Indeed complete first to dimension \(s-1\), obtaining \(W''\), and let \(V_0=0\oplus\mathcal D\), \(d_0=\dim(W''\cap V_0)\).
Then \(V_0\cap(J_\tau W'')^\perp\) has dimension \(d_0+1\), by the rank \(s-1-d_0\) of the first projection of \(W''\).
Adjoining any vector there outside \(W''\) produces one isotropic extension with vertical dimension \(d_0+1\).
There is a different extension since on the final two-dimensional invariant complement the two lines from \((a\pm ib)/\sqrt2\) are distinct.
Any different extension has vertical dimension \(d_0\), since the extra vertical direction modulo \(W''\) was unique.
Choose the one with \(q|O|\) plus the vertical dimension even whenever possible.
All choices can be made measurably by spectral projections, coordinate pivots, orthonormalization and the indicated dimension tests, taking the empty space convention at \(s=0\).

<a id="relation"></a>
## Realizing the isotropic relation by a bounded border

For such a maximal isotropic space let \(D_0=\{v:(0,v)\in\mathcal I\}\), \(h_0=\dim D_0\), and let \(U_0\) be a frame with orthonormal columns for \(D_0\).
The possible first coordinates form \(\mathcal D\ominus\bar D_0\), by isotropy and dimension.
The component of the output perpendicular to \(D_0\) is a linear function of this input.
Extend it by zero on \(\bar D_0\) and on \(\mathcal D^\perp\), obtaining \(Y\) on the ordinary space with \(Y^{\mathsf T}=\tau Y\).
Indeed this identity on inputs perpendicular to \(\bar D_0\) follows from the bilinear form, and the other pairings vanish by the specified ranges and kernel.
Extend the relation by the zero operator on \(\mathcal D^\perp\).

Use [the transpose-preserving singular split](Yin_C_F0417_v1.md#border) for \(Y\), writing
\[
      Y=Y_0+U_1 \Theta U_1^{\mathsf T},\qquad
       \|Y_0\|,\|\Theta^{-1}\|\le1,\qquad
          \Theta^{\mathsf T}=\tau\Theta,\quad Y_0^{\mathsf T}=\tau Y_0 ,
\]
where \(U_1\) is an orthonormal frame of the large left directions, perpendicular to \(U_0\).
Let \(h_1\) be its number of columns.
The matrix
\[
       F_{\mathcal I}=
         \begin{pmatrix}
             P_0+Y_0 & U_0 & U_1\\
             \tau U_0^{\mathsf T}&0&0\\
             \tau U_1^{\mathsf T}&0&-\tau\Theta^{-1}
         \end{pmatrix}                                                \tag{9}
\]
has transpose sign \(\tau\).
It meets (1), with the two auxiliary frames orthonormal on their respective sides.
In particular the prescribed range contains both \(\mathcal D\) and its complex conjugate.
When \(\tau=-1\) the number \(h_1\) is even by invertibility of the skew \(\Theta\).
For every \((x,v)\) in the extended relation there are auxiliary inputs producing output \((P_0x+v,0,0)\) from \(x\) in (9).
Use the coordinates of the vertical part of \(v\) and \(\Theta U_1^{\mathsf T}x\).

Suppose (4) holds.
Then \((y,-P_0y)\) lies within \(e^{-an}\) of the graph of \(H\) extended by zero on \(\mathcal D^\perp\).
It lies within \(e^{-an+o(n)}\) of the graph of \(\tau H^{\mathsf T}\) by using \(z\), since \(\|P_0\|\le e^{o(n)}\) outside negligible events.
The norms of these pairs are at most \(e^{o(n)}\).
Project onto the first graph.
In the \(\mathcal D\oplus\mathcal D\) component the result has distance at most \(e^{-an+o(n)}/\xi\) from \(W\), by the distance formula and singular cutoff.
Its remaining component belongs to the graph of zero on \(\mathcal D^\perp\).
Replacing \(W\) by \(W'\) costs \(O(\xi)e^{o(n)}\).
Thus there is an \((x,v)\) in the extended isotropic relation within \(e^{-an/4+o(n)}\) of \((y,-P_0y)\).
In particular \(\|x\|\ge1/2\) and \(\|P_0x+v\|\le e^{-an/4+o(n)}\).
This gives an exponentially small first singular value of (9).
By (2)–(3) this is excluded on the event of symmetry, and also in even skew size.
For odd skew size the choice of parity forced \(\dim W=s\), which gives precisely (5)–(6).
This proves the assertions.

## Current assessment

[Selected decision](#decision-extension-reviewed)

## Assessment history

### Decision extension-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:23 |
| status | open |
| reason | A trial with default records leaves the restored edges independent. Completing the directions common to two graphs then tests all possible parities of an enlarged matrix. Independent inspection is pending. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Enlarged matrix and common pair](#statement) | Second index, the two signs and the full graph condition in the skew case. |
| support | [Records](#data) | Probability convention, distribution of entries and data permitted for all corrections. |
| argument | [Spread](#spread) | Full proof including both sides of the auxiliary frame. |
| support | [Trial experiments](#restore) | Fixed count, sparse records and conditional use of the restoration proof. |
| support | [Isotropic extension](#extension) | Antiunitary pairing, polar frame and parity choice. |
| support | [Bounded realization](#relation) | Splitting large directions, restrictions on ranges and transfer of residuals. |
| dependency | [Additional outputs](Yin_C_F0419_v1.md#statement) | Reserved rows, sources and common spread with unbounded translations. |
| dependency | [Fresh rows](Yin_C_F0406_v1.md#selection) | Simultaneous good rows and cutoff. |
| dependency | [Restoration hypotheses](Yin_C_F0410_v1.md#statement) | Spread test for enlarged matrices. |
| dependency | [Linear tests](Yin_C_F0410_v1.md#linear) | Conditional selection at positive probability and the linear observations. |
| dependency | [Uniform cut](Yin_C_F0410_v1.md#threshold) | Deterministic count at each restoration across a common gap. |
| dependency | [Pair test](Yin_C_F0410_v1.md#pair) | Two orientations with offsets in additional coordinates. |
| dependency | [Transpose signs](Yin_C_F0410_v1.md#symmetry) | Conditional symmetry, skew pairing and symmetric ordered returns. |
| dependency | [Projected row](Yin_C_F0416_v1.md#deletion) | Domain cost in channels and erasure of fixed output terms. |
| dependency | [Exterior power](Yin_C_F0399_v1.md#exterior) | Small minimum for a random row into a projected output space. |
| dependency | [Deletion](Yin_C_F0399_v1.md#deletion) | Projection tests and measurability. |
| dependency | [Transpose split](Yin_C_F0417_v1.md#border) | Isolating large singular directions with preserved sign. |
| dependency | [Modified restoration](Yin_C_F0417_v1.md#restore) | Variable number of ordinary sites and count in place of total loss. |

### Decision extension-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-15T17:28 |
| status | proved |
| reason | The sparse edge trial controls the bounded border. Independent inspection confirms that any spare direction in the skew completion allows either parity and that full pairing gives the stated necessary conditions. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Enlarged matrix and common pair](#statement) | Second index, the two signs and the full graph condition in the skew case. |
| support | [Records](#data) | Probability convention, distribution of entries and data permitted for all corrections. |
| argument | [Spread](#spread) | Full proof including both sides of the auxiliary frame. |
| support | [Trial experiments](#restore) | Fixed count, sparse records and conditional use of the restoration proof. |
| support | [Isotropic extension](#extension) | Antiunitary pairing, polar frame and parity choice. |
| support | [Bounded realization](#relation) | Splitting large directions, restrictions on ranges and transfer of residuals. |
| dependency | [Additional outputs](Yin_C_F0419_v1.md#statement) | Reserved rows, sources and common spread with unbounded translations. |
| dependency | [Fresh rows](Yin_C_F0406_v1.md#selection) | Simultaneous good rows and cutoff. |
| dependency | [Restoration hypotheses](Yin_C_F0410_v1.md#statement) | Spread test for enlarged matrices. |
| dependency | [Linear tests](Yin_C_F0410_v1.md#linear) | Conditional selection at positive probability and the linear observations. |
| dependency | [Uniform cut](Yin_C_F0410_v1.md#threshold) | Deterministic count at each restoration across a common gap. |
| dependency | [Pair test](Yin_C_F0410_v1.md#pair) | Two orientations with offsets in additional coordinates. |
| dependency | [Transpose signs](Yin_C_F0410_v1.md#symmetry) | Conditional symmetry, skew pairing and symmetric ordered returns. |
| dependency | [Projected row](Yin_C_F0416_v1.md#deletion) | Domain cost in channels and erasure of fixed output terms. |
| dependency | [Exterior power](Yin_C_F0399_v1.md#exterior) | Small minimum for a random row into a projected output space. |
| dependency | [Deletion](Yin_C_F0399_v1.md#deletion) | Projection tests and measurability. |
| dependency | [Transpose split](Yin_C_F0417_v1.md#border) | Isolating large singular directions with preserved sign. |
| dependency | [Modified restoration](Yin_C_F0417_v1.md#restore) | Variable number of ordinary sites and count in place of total loss. |
| review | [Independent review](../audits/reviews/Yin_R_F0424_v1.md#finding) | Restoration with records, both transpose signs, isotropic completion and its bounded realization. |
