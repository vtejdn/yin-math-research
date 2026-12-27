---
author: Yin
---

# Sparse sets of designated entries and fewer tested letters in the signed comparison

<a id="statement"></a>
## A power of the size in just one letter

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider [the twenty-five-letter example with one extra rank](Yin_C_F0804_v1.md#one-rank) on the longer chain, with \(X=W_1\) and \(Z=W_3-W_4\).
With the original laws, [the full first matching](Yin_C_F0804_v1.md#homogeneous) can fail at every ordinary site.
For any fixed \(0<\epsilon<1\) we give deterministic sets of \(O(n^{1+\epsilon})\) unordered pairs such that replacing the entries on these pairs in letter nine by independent fair signs divided by \(\sqrt n\) suffices for almost sure weak Brown convergence through every size.
This allows every coupling across sizes and uses the actual Moore–Penrose convention.
Keep all other entries as in the example, or use the [further choices of fifteen letters](#few) below.
In either case the same first matching still fails with probability tending to one.
The spectral result uses the [one-rectangle theorem](Yin_C_F0817_v1.md#statement), with the changes to its assumptions proved here.
Use all the hypotheses not changed below, including independence within each size, real or purely imaginary strict upper entries with prescribed signs per letter after the common gauge, (L-off), (D-trunc) and injectivity of the free denominator.
Retain its trace normalizations, arbitrary fixed flags and conclusions for the mean probabilities and centered local norms.
These applications and changes to the comparison were obtained by a development agent for Yin on 2026-12-27.

Use equation numbers (1)–(21) of that theorem, including its [two exterior bounds](Yin_C_F0817_v1.md#exterior), [normalization of the columns](Yin_C_F0817_v1.md#columns), [correction](Yin_C_F0817_v1.md#corrections), [rank count](Yin_C_F0817_v1.md#tables), [passage to spectral conclusions](Yin_C_F0817_v1.md#limit) and [integer variant](Yin_C_F0817_v1.md#integer).
We first describe applications under the original hypotheses there.
The [weighted version](#design) and [elimination of letters](#eliminate) will then give the claimed bound on the replacements.

<a id="argument"></a>
<a id="examples"></a>
## Two-point laws and a growing kernel where the first matching fails

Here are examples of the scope of the calculation.

First take one or more real symmetric letters with fair signs divided by \(\sqrt n\) and zero diagonal.
For each nonconstant orbit require at least one such letter active on it.
For every other letter take independent centered standardized real Bernoulli upper entries at common parameter \(p_n=d_n/n\) divided by \(\sqrt n\), with zero diagonal, where \(d_n\to\infty\) arbitrarily slowly and \(d_n\le\log n\).
Use all within-size independence and arbitrary coupling across sizes.
All entries satisfy (L-off) by the bound \(1/\sqrt{d_n}\) for the Bernoulli letters for large sizes.
Use any two disjoint quarters for each rectangle.
The sign letters use \(D_j=[n]\), (1) with \(b_{il}=0,\eta_n=1\) and (2) with \(v_n=4\log n\).
The other letters have \(D_j=\varnothing\).
If \(M_j\) is their symmetric indicator matrix with zero diagonal and \(a=(np_n(1-p_n))^{-1/2}\), use
\[
            S_j=a(M_j+p_n I),\qquad T_j=-a p_n \mathbf1\mathbf1^{\mathsf T}.
\]
Thus (3) holds and the graph uses just the uncentered successes.
Use \(\lambda_n=d_n\), \(t_n=\sqrt{d_n}\) in (4), since the smaller Bernoulli mass is \(p_n\) and the two values are separated by \(a\).
For (5), almost surely eventually every set of size \(s\) with \(a_n\le s\le n\) meets at most \(C_g d_n s\) successful unordered pairs summed over the sparse letters.
Indeed for fixed sites the mean is at most \(g d_n s\).
The exponential moment bound at one gives a tail \(\exp(-2d_n s)\) for \(C_g\) large enough, absorbing \(\binom ns\le\exp(s(1+t_n))\) and the sums over \(s,n\).
Pad smaller sets to size \(a_n\) at the start.
After \(d\) steps the size is at most \((1+C_g d_n)^d a_n=o(n)\).
This verifies all assumptions, including when some of the sparse letters occur on every diagonal group.

The sign letters in this example can all be replaced by centered standardized real Bernoulli letters of success probabilities \(r_{j,n}\in[n^{-1/2+\epsilon},1/2]\) for any fixed \(0<\epsilon<1/2\), common within each letter, using the same matrix scaling.
Use these letters as marks.
Take \(D_j^1=[n]\) for these letters, take \(\alpha=\delta=1/2+\epsilon\), and use \(Z\) equal to the raw centered variable in (1) with offset zero and \(\eta_n=1\).
The bound on \(Z\) follows from \(r_{j,n}^{-1/2}\le n^{(1-\delta)/2}\).
The smaller mass gives (20), and the dense-column sets \(D_j^0\) are empty.
The \(M_j'\) for the other letters are combinations of the indicator and identity matrices.
The replacement columns are combinations of at most two indicator vectors.
Thus (21) holds with \(\ell=0\) in the preceding example.
This allows **every** letter to be sparse, with no restriction coupling the smaller degree \(d_n\) to \(r_{j,n}\).

For a concrete singular realization use [the twenty-five-letter example with one extra rank](Yin_C_F0804_v1.md#one-rank) with \(X=W_1\) and \(Z=W_3-W_4\).
Take the same Bernoulli laws with \(p_n=7\log n/(64n)\) on all letters except \(W_9\), where we now use the dense fair signs.
Thus
\[
 \begin{split}
 \Gamma&=\operatorname{col}_{j=1}^4(W_{2j-1}-W_{2j}),\qquad
 A=\begin{pmatrix}0&\Gamma^*\\ \Gamma&I_4\end{pmatrix},\qquad
 Y=\sum_{j=1}^{24} W_j-24 W_{25},\\
 Q&=\begin{pmatrix}
 A&E_0 X&0&0\\
 0&I&Y&0\\
 0&0&I&Z\\
 0&0&0&I
 \end{pmatrix},\qquad
 D=W_9,\qquad B=\operatorname{col}_{j=10}^{17} W_j,\qquad
 C=[W_{18}\ \cdots\ W_{25}].
 \end{split}
\]
Here \(E_0\) inserts the first channel of \(A\).
The [four differences](Yin_C_F0740_v1.md#pencil) give a bounded free inverse.
The coefficient span still contains every first row and first column unit in \(M_z\), since the sum of letters five and six has just the \(Y\) slot with coefficient two.
The same strict expansion and nonconstancy proof therefore applies.
The letter \(W_9\) acts in both \(D\) and \(Y\).
Hence the result applies using that single mark, with the last denominator coupling \(Z\) still present.

The [kernel calculation](Yin_C_F0804_v1.md#parity) involves only the first eight letters.
It gives \(\ker\Gamma=\mathbb C^{K_n}\), \(|K_n|\ge n^{1/8}/2\) and no first-letter success at these sites with probability tending to one and summable failures on dyadic sizes.
In particular \(\dim\ker Q(W)\ge n^{1/8}/2\) eventually on those sizes almost surely.
The [failure of the original first matching](Yin_C_F0804_v1.md#homogeneous) also persists.
Indeed \(X E\) for the insertion \(E\) of \(K_n\) has every row off \(K_n\) equal to the same nonzero multiple of \(\mathbf1^{\mathsf T}\).
The right kernel of \(Q\) is supported on \(E_0E\) and the left kernel basis has blocks \(E_0E,-XE,YXE,-ZYXE\).
In the right solution of the Gaussian middle probe, the coefficient \(t\) of this last basis still has \(\mathbf1^{\mathsf T}t\ne0\) almost surely at almost every level.
The [test at infinity](Yin_C_F0803_v1.md#obstruction) uses only the second block of the basis for this nonvanishing.
Whatever the value of \(W_9\), the first two equations of the response to a primary variation off \(K_n\) force its first two blocks to be \(E_0Et',-XEt'\).
Vanishing at the primary centers forces \(\mathbf1^{\mathsf T}t'=0\).
The next block of the matching would require \(\mathbf1^{\mathsf T}t'=\xi_0\mathbf1^{\mathsf T}t\), since every letter has a nonzero coefficient in \(Y\).
This forces the homogenizing coordinate \(\xi_0\) to vanish.
The dense marked letter thus permits the present comparison even on these failures.
The proof, including failure of that first matching, is unchanged with \(W_9\) replaced as above, for instance with \(r_{9,n}=n^{-1/3}\).

<a id="doubled"></a>
### An exceptional column on a doubled two-point realization

Start with the [thirteen-letter numerator](Yin_C_F0663_v1.md#obstruction), with \(X=W_2,\ Z=W_3,\ Y=\sum_j W_j\) and
\[
        Q_0=\begin{pmatrix}
              W_1& X&0&0\\0&I&Y&0\\0&0&I&Z\\0&0&0&I
             \end{pmatrix}.
\]
The numerator is a single nonconstant strict type, with no possible signed transpose equivalence by the two kernel tests there.
For this application take a nine-channel numerator with denominator
\[
                                 Q=Q_0\oplus Q_0^* .
\]
For this second example use \(21\) letters in \(Y\) and one output channel.
Keep the drift \(-z\) on the first coordinate and the prescribed denominator drift on the rest.
Take just the denominator coefficients on letters \(1,2,3,4\).
In particular letter \(4\) has coefficient \(E_{34}+E_{87}\), since the second denominator occupies channels \(6,\ldots,9\).
For the other \(17\) letters add to this fourth coefficient the \(17\) individual units of the first row and first column, counting \(E_{11}\) once.
All units are in the coefficient span and \(E_{22}+E_{66}\) is the first coefficient minus the fourth.
Thus any input subspace with a vector of nonzero first coordinate has full image span, and on the remaining coordinates the drift plus \(E_{22}+E_{66}\) acts as identity while the first row supplies an additional dimension.
The first row and first column units force inverse scalar changes in any comparison preserving all noise coefficients.
The varying drift therefore rules out a constant representative.
The fourth coefficient and the one with \(E_{14}\) added have identical kernels and their transposes have distinct kernels, ruling out all signed transpose equivalences.
Both free denominators are injective by triangularity and the absence of an atom at zero in the semicircle law.

Use the following arrays in this doubled realization.
All diagonals vanish, and all strict upper entries in a size and across letters are independent, with Hermitian reflection and arbitrary coupling between sizes.
For \(W_1\) off site \(1\) use the fair values \(\pm\mathrm i/\sqrt n\).
For every other position and letter take a parameter \(b>0\) specific to that entry and use the law
\[
 \begin{array}{c|cc}
       \text{value}&b/\sqrt n&-1/(b\sqrt n)\\ \hline
       \text{probability}&1/(1+b^2)&b^2/(1+b^2)
 \end{array}
\]
multiplied by \(\mathrm i\) on \(W_1\).
Use \(1<b<2\) for the real letters and \(e^{-n^3}/2<b<e^{-n^3}\) for the first letter at site \(1\).
These laws have mean zero and variance \(1/n\).
At every fixed threshold only the \(n-1\) pairs incident to site one can contribute a Lindeberg tail for large \(n\).
The sum of their normalized second moments divided by \(n\) is at most \(1/n\), and the (L-off) average in raw units with factor \(2/(n(n-1))\) is at most \(2/n\).
By summability almost surely eventually every first-letter entry at site \(1\) takes the small value.
All nonzero changes off site \(1\) have sizes comparable to \(n^{-1/2}\).

In the doubled example every letter is uniformly spread on any fixed positive fraction of rows except for the first letter at site one.
Use \(D_1=[n]\setminus\{1\}\) and all columns for every other letter.
For the remaining column use \(T_1=W_1^\circ e_1 e_1^{\mathsf T}\), \(S_1=0\) in (3).
The exceptional column in (4) can be just that same site.
All other columns satisfy (4) by their fixed lower masses and polynomial separations, and (5) holds with the empty graph.
Use a real mark on the nonconstant numerator and a rectangle avoiding site one.
The two raw values with parameter between one and two have bounded modulus, mean zero and variance one, so (1) holds at unit scale.
This gives the almost sure conclusion there, including odd sizes, without using a pointwise frequency estimate for a Schur complement.

<a id="design"></a>
## Using only a sparse set of the entries of the selected letter

One may weaken both the rectangle condition (1) and the mass condition (20).
Keep the indicated exponents, in particular \(\max(\kappa_0,\nu)<\kappa'<\delta\) in the integer version and \(a=(\delta-\kappa')/10\).
Keep the bounds in (1) except for the two bounds on \(s_{il}:=\mathbb E Z_{il}^2\).
Use the following condition instead.
For all nonnegative weights on \(J_*\) with
\[
          \sum_l w_l'=1,\qquad
                   \max_l w_l'\le C_6 n^{-1+\kappa'+4a},
\]
require
\[
             c\le \sum_{l\in J_*}s_{il}w_l'\le C                     \tag{22}
\]
outside \(o(n)\) rows of \(I_*\), uniformly over those weights for each fixed \(C_6\).
The exceptional rows may depend on the weights.
The test (20) may be replaced by the following one.
For every set \(\mathcal E\) of \(\lceil n^{1-\alpha}\rceil\) distinct pairs \((j,l)\) with \(l\in D_j^1\), require
\[
           \sum_{i\in J_*}
              \min\left\{1,\sum_{(j,l)\in\mathcal E,\ l\ne i} p_{ilj}\right\}
                                   \ge c n .                          \tag{23}
\]

Indeed the interchange on the first exterior rows gives the same positive linear sum of failure probabilities by (23), since the minimum only loses a constant factor when replaced by one minus the exponential of the negative argument.
Removing \(F\) costs at most \(|F|\) in (23).
For (22) extend the weights from \(J_1\) by zero.
On the list in [the row experiment](Yin_C_F0817_v1.md#tables) take \(w_l'=(u^{\mathsf T}a_l)^2\) for each element \(u\) of a fixed sufficiently fine net of the real unit sphere.
These are admissible weights by the bound just above the definition of \(L_n'\).
Outside the union of the exceptional sets, the nominal covariance \(\sum_l s_{il}a_la_l^{\mathsf T}\) has eigenvalues in \([c/2,2C]\).
For instance a mesh smaller than \(c/(10C)\) gives the upper bound by approximating a top eigenvector, and that bound controls the error at the bottom eigenvector.
For the discarded part add the uniform weights on \(J_*\) to the weights \(n^{4a}\|c_l\|^2\) and divide by their new sum, between one and \(1+2r\).
This gives a uniform upper bound for \(\sum_l s_{il}n^{4a}\|c_l\|^2\) outside another \(o(n)\) rows.

For fixed such lists in the record step of [conditional sampling](Yin_C_F0724_v1.md#table), the nonnegative summands in each directional conditional variance are independent before exposing the records.
Each is bounded by \(O(n^{-6a})\) by the unchanged bound on \(|Z_{il}|\).
Their sums of expectations have just been bounded on all but \(o(n)\) rows.
A deviation by a fixed small constant in any of these sums has probability at most \(2\exp(-c' n^{6a})\), by the exponential moment bound for independent variables in an interval and the upper bound on the mean sum.
Use the finite net and only the upper bound on the discarded part.
In both the record and table steps take list nets with centers in the original admissible lists, for instance at coordinate mesh \(n^{-5}\).
There are at most \(\exp(O_h(n\log n))\) points.
For each fixed point charge its own deterministic exceptional rows to the allowance of \(\delta_1 n\), using at most \(\delta_1 n/4\) eventually, then apply the original row estimates on the remaining rows.
The conditional center, tail and occupancy bounds follow there with the same constants up to fixed factors.
Returning from the mesh perturbs each sampled sum by \(O_h(n^{1+(1-\delta)/2-5})\), negligible at all the indicated scales.
Thus (19) and the conclusion still follow.
In particular arbitrary \(o(n^2)\) omissions from the rectangle of (1) are harmless for (22) if all omitted entries are taken as offsets, after removing from \(J_*\) the \(o(n)\) columns with more than a suitable \(o(n)\) omissions.
Indeed the weighted missing mass summed over all rows is then \(o(n)\).
Shrinking \(J_*\) this way preserves (2), (20) and (23) by their respective caps.

Here is a class where even a positive fraction of designated entries is unnecessary.
Fix \(0<\chi<1/2\), put \(p=n^{-\chi}\) and take a deterministic simple undirected graph of adjacency \(B_n\) with
\[
       \|B_n-p\mathbf1\mathbf1^{\mathsf T}\|
                             \le C\sqrt{n p}(\log n)^2 .              \tag{24}
\]
Such graphs exist for every large size.
For independent Bernoulli pairs of parameter \(p\) center the adjacency off its zero diagonal to obtain \(B_n'\).
In the expectation of the trace of power \(2k\), for \(k=\lceil\log n\rceil\), a nonzero closed walk uses \(e\le k\) distinct edges, each at least twice and at most \(e+1\) distinct vertices in total.
Its absolute expected contribution is at most \(p^e\) by independence, centering and the second moment bound.
There are at most \((2k)^{2k}\) vertex patterns before labels, and each pattern contributes at most \(n(np)^k\) after summing the labels, since \(np\ge1\).
The \(2k\)-th root gives existence as in (24), allowing the diagonal correction.
Also the edge count is \((1+o(1))n^2p/2\) by testing (24) on the constant unit vector.

Take the centered standardized Bernoulli model of [the first example](#examples) at parameter \(d_n/n\) on all letters.
On the edges of this graph alone replace the raw entries of each selected letter by independent fair signs.
Keep zero diagonal, independence, the scaling \(1/\sqrt n\) and the original choice of active letters.
Take \(D_j^1=[n]\) for the selected letters and \(D_j=\varnothing\) for all others.
Choose
\[
              \tfrac12<\alpha=\delta<1-\chi,\qquad
              1-\alpha<\kappa'<\delta,\qquad 0<\nu<\kappa' .
\]
Then (21) holds with \(\kappa_0=1-\alpha\), since a column of a selected letter uses only four values off its zero diagonal, and the other matrices \(M_j'\) are the same as in that example.
The count (4) still holds on all columns, and neither the graph in (5) nor its neighborhood bound changes.

In (1) use \(\eta_n=\sqrt p\), putting the whole entry into its offset off the designated graph and using \(Z_{il}=\pm p^{-1/2}\) with zero offset on its edges.
Then \(s_{il}=(B_n)_{il}/p\).
For (22) the squared Euclidean norm of the discrepancy from one on the rows is at most
\[
    C n^{1+\chi}(\log n)^4\|w'\|^2
               \le C' n^{\chi+\kappa'+4a}(\log n)^4=o(n),
\]
since \(\kappa'+4a<\delta<1-\chi\).
For (23) at least one selected letter occurs on \(m\ge n^{1-\alpha}/g\) distinct sites in the list.
The same discrepancy bound for its uniform weights on these \(m\) sites is \(O(n^{1+\chi}(\log n)^4/m)=o(n)\).
Hence on all but \(o(n)\) rows of \(J_*\) there are at least \(pm/2\) graph neighbors in these sites, each providing a probability \(1/2\), and \(pm\to\infty\).
This proves (23).
The singular example above thus also allows just \(O(n^{3/2+\epsilon})\) fair replacements in \(W_9\), for any fixed \(0<\epsilon<1/2\), with all the other entries of all letters at the original sparse parameter.
The kernel and first matching calculations are unchanged.

<a id="eliminate"></a>
## Eliminating letters from the equations used for restoration

There is a different way to remove the restriction \(\alpha+\delta>1\) in the examples.
It applies when the columns producing large values before a silent layer can be eliminated by equations that survive every removal of a common noise kernel.
It lets the [example with the growing kernel](#examples) use only \(O(n^{1+\epsilon})\) fair replacements in \(W_9\) for **every** fixed \(0<\epsilon<1\), as shown below.

Keep (1) or its version (22) and keep (4) for all letters.
Choose a subset \(\mathcal J\) of the letters.
The conditions (2), (3) and graph in (5) now use just the letters outside \(\mathcal J\).
The diagonal exceptions in (5) still include all letters.
There are no restrictions (2), (3), (20), (21) or (23) on the letters in \(\mathcal J\).
This set can include the very letter used in (1).
The following test suffices for the same conclusions.

Use the simultaneous level field and the [stack](Yin_C_F0817_v1.md#target), for every fixed \(h\) and almost all offsets.
Use a common invertible substitution with drift multiplier identity.
Write \(F_{ac}\) for its auxiliary inverse blocks, and \(\mathcal B\) for the span of positive-length words in \(F_{ac}\mathbb H_j\), \(j>0\).
Put \(\mathcal R=\mathbb F I+\mathcal B\) over that field.
Require equality of these two spaces of **tuples** of matrices,
\[
 \begin{split}
 \operatorname{span}\{(\mathbb H_* T F_{ac}\mathbb H_j)_{j\in\mathcal J}
                      :T\in\mathcal R,\ a,c\}
   ={}&
 \operatorname{span}\{(\mathbb H_* T F_{ac}\mathbb H_j)_{j\in\mathcal J}
                      :T\in\mathcal B^d,\ a,c\}.                     \tag{25}
 \end{split}
\]
Here \(d=m+3q\) as before, and the same \(T,a,c\) are used in each component of a generating tuple.
In particular the test need not recover the whole marked matrix as \(\mathbb H_* T\) with \(T\in\mathcal B^d\).
The [single substitution criterion below](#triangular) checks (25) without taking increasingly many levels.

Here is the proof.
We need (8) only for the rows \(\lambda=f\theta_*\mathbb H_*\).
On \(D'\) copies of the stack take the fixed observed row \(a_0\) whose block \(r\) is \(e_r^{\mathsf T}\mathbb H_*\).
Multiply the solution of copy \(r\) by \(\theta_* f_r\).
Thus the observation is exactly \(\lambda x_i\).
The [minimal pair calculation](Yin_C_F0622_v1.md#statement) allows any such fixed nonzero row over the field.
Its application to obtain (9) and the bounded projection uses the same dimensions, with the new fixed row throughout.

For a stack matrix \(T\) write \(\widehat T\) for its identical action in the \(D'\) copies.
The minimal input and output row spaces are
\[
  V=\operatorname{span}\{a_0\widehat T:T\in\mathcal R\},
                 \qquad H=\sum_{a,c} V\widehat F_{ac}.                \tag{26}
\]
Indeed \(H\widehat{\mathbb H}_j\subseteq V\) for \(j>0\) by definition, and the same holds at zero by multiplying the inverse substitution with the substitution.
Thus \(\dim H\le\dim V\).
Multiplying the amplified \(V\) by the inverse gives the reverse dimension inequality by the definition of \(H\).
In any equal pair containing \(a_0\), multiplication by the amplified substitution is an isomorphism between the amplified rows.
Consequently the input row space is invariant under every \(\widehat F_{ac}\widehat{\mathbb H}_j\), and the output row space contains the inverse-block images of that input row space.
This proves minimality.

By [successive removal in the input row spaces](Yin_C_F0725_v1.md#length), after \(r\) removals the rows are
\[
    V_r=V\widehat{\mathcal B}^{\,r},\qquad
                       H_r=\sum_{a,c} V_r\widehat F_{ac},
                    \qquad V_0=V,\quad H_0=H .
\]
Use the span of row products in this notation.
The last spaces can be taken to be \(V_d,H_d\).
For \(h'\in H_r\) equations (25) and (26) now give one \(h''\in H_d\) such that
\[
                (h'-h'')\widehat{\mathbb H}_j=0
                                      \qquad(j\in\mathcal J).         \tag{27}
\]
Indeed writing out the blocks of \(a_0\widehat T\widehat F_{ac}\widehat{\mathbb H}_j\) just lists the rows of the corresponding tuple in (25).
Take linear choices of \(h''\) on a basis.
All tests and choices use only the fixed tuples, with finite specialization exceptions.

The final quotient bound still uses (4) on **all** the letters.
The first exterior test needs only the large Gaussian coefficients and the indicated columns outside \(\mathcal J\), with all other terms allowed when testing a crossing.
In restoring \(V_r\) from \(V_{r+1}\), replace each tested equation \(h'\) by \(h'-h''\) as in (27).
The drift of \(h''\) belongs to \(V_d\subseteq V_{r+1}\).
It therefore vanishes on the kernel being restored.
The same left inverse recovers that kernel in the adjusted equations.
Every noise row of \(h'-h''\) belongs to \(V_{r+1}\), and all terms of the letters in \(\mathcal J\) disappear, including their reassigned diagonals.
The common Gaussian coefficients and the columns in (2) for the other letters are still bounded, since these rows are fixed combinations of the first rows of (9).
Thus [the restoration proof](Yin_C_F0817_v1.md#restoration) only uses matrices from outside \(\mathcal J\) in (10) and in its graph.
If there are no such matrices, one uses just the exceptional sites and bounded terms.
The rest of the proof from (8) is unchanged, with all original equations retained for (16) and the original inverse used in the comparison.
This proves the assertion.

<a id="triangular"></a>
## A test on the two outer groups

Here is a sufficient condition for (25) at a scalar substitution.
In the raw [three groups of the signed system](Yin_C_F0681_v1.md#targets), write each orientation in upper triangular order, reversing the groups in the transposed system.
Use a common scalar substitution at which the two outer blocks and the middle block are invertible over the level field in each orientation.
In either orientation write its value and its noise coefficients as
\[
   H(t)=\begin{pmatrix}L&-P&0\\0&M&-J\\0&0&L\end{pmatrix},
      \qquad H_j=\operatorname{diag}(L_j,M_j,L_j)\quad (j>0).
\]
The sign of the second orientation is included in each of its noise coefficients.
The following two assumptions in these coordinates suffice.

* Take linear combinations of noise coefficients which are zero on the two outer groups in **both** orientations.
  For each orientation separately require that the span of the positive-length products of \(M^{-1}M'\) for the resulting middle coefficients \(M'\) contain an invertible matrix.
  It suffices to use combinations with constant coefficients.
* In both orientations, for \(j\in\mathcal J\) require
\[
        L_* L^{-1} L_{i_1} L^{-1}\cdots L_{i_s} L^{-1} L_j=0
                     \qquad(s\ge0,\ i_1,\ldots,i_s>0),               \tag{28}
\]
  using \(L_*L^{-1}L_j\) at \(s=0\).
  This is a finite span test by closing the space of products on the outer groups.

Indeed put \(T_j=H(t)^{-1}H_j\) in each orientation and take the simultaneous direct sums, including the copies and translates.
All membership tests are unchanged by the invertible input and output channel changes, since normalized words are conjugated on inputs and the tuple in (25) transforms by the two changes on the outside.
Set
\[
    \iota b'=(L^{-1}P b',b',0),\qquad
    \pi(u',b',r')=b',\qquad e=\iota\pi,\qquad C'=I-e
\]
on each summand.
For combinations as in the first test the normalized matrices are exactly \(\iota M^{-1}M'\pi\).
Thus \(e\) belongs to the simultaneous \(\mathcal B^d\).
To see simultaneity, the space of combinations of words on the middle groups projects to a space containing an invertible element on each summand, by the first test also after translation.
The product of the finitely many determinant polynomials is nonzero.
Choose one element invertible on all these groups and take its \(d\)-th power.
A polynomial in that power with zero constant term equals identity on all the middle groups, by their product characteristic polynomial with nonzero constant term.
On the original groups it is exactly \(e\), since \(\pi\iota=I\).

For every noise index
\[
               C'T_j(u',b',r')=(L^{-1}L_j u',0,L^{-1}L_j r').
\]
This follows by subtracting the first component of the lift of the middle output in the triangular inverse.
In \(H_*T_{i_1}\cdots T_{i_s}T_j\) insert \(e+C'\) before each normalized letter, including the last one.
The term with no \(e\) vanishes by (28).
Every other term has the form \(H_* T T_j\) with \(T\in\mathcal B^d\), the same \(T\) for every \(j\in\mathcal J\), since the inserted \(e\) appeared before the last normalized letter.
This proves (25) simultaneously.

In the twenty-five-letter example take \(\mathcal J=\{9,\ldots,25\}\).
Use \(t_5=1,\ t_6=-1\) and other coordinates zero.
Then \(Y=X=Z=0\), and \(A(t)\) is invertible since the real four-vector of substituted differences is nonzero.
The outer block is diagonal on the four indicated denominator groups.
The middle value is \(\operatorname{diag}(-z,Q(t))\), or its transpose.
The first row and first column units used in [the example](#examples) are obtained by subtracting the \(Y\) slot, so those combinations vanish on both outer groups.
Their normalized products span the middle matrix algebra, since \(M^{-1}\) preserves the first coordinate and its complement and is invertible on both.
Condition (28) holds because all \(L_j\) for \(j\in\mathcal J\) are supported on just the single \(Y\) slot of the outer triangular pencil.
In either triangular order the image of this strictly triangular slot cannot reach its input group again under the triangular products.
Thus all steps of (25) apply.

It follows that the law of \(W_9\) need only satisfy the original real symmetric zero-diagonal assumptions, (4) and the single rectangle test (1) or (22), regardless of (20) and (21).
For example one can use any common centered standardized real Bernoulli parameter in \([n^{-1+\delta},1/2]\) for any fixed \(0<\delta<1\), with the original scaling and all other letters unchanged.
Use \(\lambda_n=7\log n/64\) in (4) here.
For the fair replacements of [the sparse design](#design) take any \(0<\chi<1\), and \(0<\nu<\kappa'<\delta<1-\chi\).
Equation (24) and the proof of (22) still work, and (23) is unnecessary.
This gives the stated \(O(n^{1+\epsilon})\) replacements with \(\chi=1-\epsilon\).
All diagonal and kernel tests are the same as before.
In particular the original matching fails even though (25) holds and restores the needed bounds.

<a id="few"></a>
## Which letters need a quantitative exterior test

In the variant with (25), it suffices to assume (4) for a set \(\mathcal J_0\) satisfying
\[
        \sum_{j\in\mathcal J_0} H_d\widehat{\mathbb H}_j=V_d           \tag{29}
\]
on the [same fixed tuples](#eliminate).
This set and \(\mathcal J\) need not be disjoint.
Indeed in the second exterior test keep all coefficients as variables in the hyperplane count.
Test only for large coefficients in \(\mathcal J_0\), drawing the two independent copies on the offending positions there.
The cap and union cost have the same bounds.
Precisely (29) says that the last quotient noise maps for those letters alone are jointly injective.
Thus each of the top sites in the order-statistic iteration still has a coefficient of the required size in one of the tested letters.
All the remaining steps work unchanged.

For the twenty-five-letter example with \(X=W_1\) and \(Z=W_3-W_4\), one can take
\[
              \mathcal J_0=\{1,\ldots,8,17,25\},\qquad
                        \mathcal J=\{9,\ldots,25\}.
\]
To see this use the scalar substitution just given.
First, the positive normalized products contain every \(\iota C_0\pi\) on the middle groups, independently on each level and orientation and repeated on identical copies.
The normalized pure first diagonal unit acts on the middle with its nonzero eigenvalue \(-1/z\) at that level in both orientations, using the translated level for \(z\).
These eigenvalues are distinct across the levels.
By polynomial interpolation with value zero at zero we obtain the lift of the first middle diagonal unit on both orientations of just one level.
On the left of the normalized pure first row units with column index greater than one it kills their transposed action, since the middle substitution is block diagonal with respect to the first coordinate.
On the right it kills the forward action and keeps the transpose.
The pure first column units give the other direction of multiplication.
The remaining middle block \(Q(t)\) is invertible.
Taking linear combinations and products now gives all the claimed units at that level.
These matrices belong to \(\mathcal B^d\), by their left identity \(e\) constructed above.

In each orientation separately we claim the rows of \(\pi T_j\), \(j\in\mathcal J_0\), span all rows of \(\pi\).
It suffices to check that a common kernel vector has zero middle coordinate.
Write this coordinate \((x,m)\) with \(m=(u,b,c,f)\), \(u\in\mathbb C^5\), and the last outer coordinate \(y=(v,b',c',f')\), \(v\in\mathbb C^5\).
In the kernel equations multiply the middle by its substitution \(M\).
They become
\[
                       M_j(x,m)+J L^{-1} L_j y=0 ,
\]
where \(M_j(x,m)\) denotes the column obtained by applying the noise coefficient.
The pure \(B_8\) and \(C_8\) units are available by subtracting multiples of the sum for letters five and six from the last two tested letters.
Thus \(x=f=0\) in both orientations.

Denote the first basis vector of the five-channel group by \(e_0\), the others by \(e_1,\ldots,e_4\).
Put \(A_t=A(t)\), \(A_g'=e_0 e_g^{\mathsf T}+e_g e_0^{\mathsf T}\), \(1\le g\le4\).
In the forward orientation, the equations of the first eight letters are
\[
                       Q_j m+Q(t)^{-1}Q_j^{\mathsf T} y=0 ,
\]
and in the other orientation they are
\[
                       Q_j^{\mathsf T}m+Q(t)^{-1} Q_j y=0 .
\]
In both cases the sum for letters five and six forces \(c=b'=0\) in the forward order and \(b=c'=0\) in the reverse order.
The sum for letters one and two, after removing the same \(Y\) slot, forces \(b=0\) in the forward order and \(e_0^{\mathsf T}u=0\) in the reverse order.
In the forward order it also forces \(e_0^{\mathsf T}v=0\), and in the reverse order \(b'=0\).
In reverse order the coefficient of \(Z\) in letter three then gives \(c=0\) in the last channel.
The first blocks in either order now give
\[
                         A_t A_g' u+A_g' v=0
                                       \qquad(1\le g\le4).
\]
Since \(A_t e_0=2e_3\) and \(A_t e_g=e_g+2\mathbf1_{\{g=3\}}e_0\), any \(g\ne3\) yields \(e_0^{\mathsf T}u+e_0^{\mathsf T}v=0\).
One of these two coordinates is already zero, so both vanish.
The four equations then give \(u=0\), which proves the kernel assertion.

For every untested letter \(l\), \(T_l\) is the sum of a multiple of \(T_5+T_6\) and a pure middle term \(\iota C_0\pi\).
By the row span just verified the latter is a sum of terms \((\iota C_j'\pi)T_j\) with \(j\in\mathcal J_0\), by choosing the coefficients separately on each orientation and level.
The simultaneous choices are permitted by the middle units above.
Thus on multiplying by \(V_d\), which is stable under every such lifted middle term on the repeated copies, we obtain
\[
       V_d=\sum_{j>0}V_d\widehat T_j
                          =\sum_{j\in\mathcal J_0}V_d\widehat T_j .
\]
The first equality uses stabilization at \(d\).
Since \(H_d=V_d\widehat{H(t)^{-1}}\) this is (29).

Consequently one can keep the logarithmic Bernoulli parameter on just the ten tested letters.
Take zero diagonals, real symmetric letters and the same scaling and independence as before.
On the remaining fifteen letters one may use arbitrary centered upper laws with the prescribed variance and (L-off), subject just to (1) or (22) on \(W_9\).
This includes arbitrary such laws outside the \(O(n^{1+\epsilon})\) designated fair positions of \(W_9\).
The graph and bounded rank parts involve only the first eight letters, and (4) holds on all ten tested letters with \(\lambda_n=7\log n/64\).
The argument at infinity and the obstruction at the primary centers still use only the kernel tests on the first eight letters, independently of these replacements.
Also the rectangle test may be moved from \(W_9\) to **any one** of those fifteen letters.
Indeed each is active in the one nonconstant type, (28) uses exactly the same \(Y\) slot, and the proof of (29) is independent of the chosen mark.
Thus, for example, one can take the mark in the column \(B\) and in \(Y\), with no quantitative assumption on \(D=W_9\).

## Current assessment

[Selected decision](#decision-designated-positions-reviewed)

## Assessment history

### Decision designated-positions-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:11 |
| status | open |
| reason | The proposed replacements in one letter use nonuniform covariance, elimination of letters before restoring the quotients, and restricted exterior tests. The constructions and the longer example with original matching failure require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A sparse set of fair entries](#statement) | All-size conclusions on the twenty-five-letter example with a prescribed power of the size in designated positions of one letter. |
| argument | [Mixed examples](#argument) | First applications of the rectangle and integer alternatives, and failure of the original physical matching despite the spectral limit. |
| support | [Doubled example](#doubled) | Two-point inputs with one exceptional column, including the singular odd dimensions. |
| argument | [Weighted design](#design) | Variance tests, conditional tables, edge count and the sparse set of replacements. |
| argument | [Elimination](#eliminate) | Equality of tuple spans and substitution in the row spaces before restoring each kernel. |
| argument | [Triangular systems](#triangular) | Direct test on the outer groups, simultaneous lift of the middle identity and application to the longer kernel chain. |
| argument | [Fewer quantitative columns](#few) | Joint injectivity, the ten specified letters, and possible choice of the active letter among the other fifteen. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-sequence spectral convergence on singular inputs. |
| dependency | [the twenty-five-letter example with one extra rank](Yin_C_F0804_v1.md#one-rank) | Longer realization, parameters and hypotheses of the comparison. |
| dependency | [failure of the original first matching](Yin_C_F0804_v1.md#homogeneous) | Failure on the unprojected columns used for the marked letter. |
| dependency | [one-rectangle theorem](Yin_C_F0817_v1.md#statement) | Signed rectangle theorem and general conventions. |
| dependency | [two exterior bounds](Yin_C_F0817_v1.md#exterior) | Exterior estimates and their mass assumptions. |
| dependency | [normalization of the columns](Yin_C_F0817_v1.md#columns) | Quantile and leverage bounds used in the covariance test. |
| dependency | [correction](Yin_C_F0817_v1.md#corrections) | Preservation of all columns needed at the correction. |
| dependency | [the row experiment](Yin_C_F0817_v1.md#tables) | Table and rank count to which the weighted bounds apply. |
| dependency | [passage to spectral conclusions](Yin_C_F0817_v1.md#limit) | Transfer from simultaneous testing to the spectrum. |
| dependency | [integer variant](Yin_C_F0817_v1.md#integer) | Weaker column masses and integer descriptions. |
| dependency | [four differences](Yin_C_F0740_v1.md#pencil) | Bounded free inverse for the four differences. |
| dependency | [kernel calculation](Yin_C_F0804_v1.md#parity) | Common kernel on dyadic sizes and with high probability. |
| dependency | [test at infinity](Yin_C_F0803_v1.md#obstruction) | Nonvanishing of the first-group coefficient for the Gaussian force. |
| dependency | [thirteen-letter numerator](Yin_C_F0663_v1.md#obstruction) | Original thirteen-letter chain, used to specify the doubled example. |
| dependency | [conditional sampling](Yin_C_F0724_v1.md#table) | Conditional variance comparison and occupancy bound. |
| dependency | [stack](Yin_C_F0817_v1.md#target) | Stack over translated levels and the designated letter. |
| dependency | [minimal pair calculation](Yin_C_F0622_v1.md#statement) | Minimal row spaces with an arbitrary fixed observation. |
| dependency | [successive removal in the input row spaces](Yin_C_F0725_v1.md#length) | Number of successive kernel reductions and spaces after each. |
| dependency | [the restoration proof](Yin_C_F0817_v1.md#restoration) | Restoration in the signed equations and graph after removing letters. |
| dependency | [three groups of the signed system](Yin_C_F0681_v1.md#targets) | Raw signed equations, triangular order and nonconstant targets. |

### Decision designated-positions-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T20:20 |
| status | proved |
| reason | The independent review verifies the weighted covariance tests, both algebraic eliminations, the examples and the ten-letter condition. The doubled example now distinguishes the two equivalent normalizations of the Lindeberg tail as checked in the review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A sparse set of fair entries](#statement) | All-size conclusions on the twenty-five-letter example with a prescribed power of the size in designated positions of one letter. |
| argument | [Mixed examples](#argument) | First applications of the rectangle and integer alternatives, and failure of the original physical matching despite the spectral limit. |
| support | [Doubled example](#doubled) | Two-point inputs with one exceptional column, including the singular odd dimensions. |
| argument | [Weighted design](#design) | Variance tests, conditional tables, edge count and the sparse set of replacements. |
| argument | [Elimination](#eliminate) | Equality of tuple spans and substitution in the row spaces before restoring each kernel. |
| argument | [Triangular systems](#triangular) | Direct test on the outer groups, simultaneous lift of the middle identity and application to the longer kernel chain. |
| argument | [Fewer quantitative columns](#few) | Joint injectivity, the ten specified letters, and possible choice of the active letter among the other fifteen. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Full-sequence spectral convergence on singular inputs. |
| dependency | [the twenty-five-letter example with one extra rank](Yin_C_F0804_v1.md#one-rank) | Longer realization, parameters and hypotheses of the comparison. |
| dependency | [failure of the original first matching](Yin_C_F0804_v1.md#homogeneous) | Failure on the unprojected columns used for the marked letter. |
| dependency | [one-rectangle theorem](Yin_C_F0817_v1.md#statement) | Signed rectangle theorem and general conventions. |
| dependency | [two exterior bounds](Yin_C_F0817_v1.md#exterior) | Exterior estimates and their mass assumptions. |
| dependency | [normalization of the columns](Yin_C_F0817_v1.md#columns) | Quantile and leverage bounds used in the covariance test. |
| dependency | [correction](Yin_C_F0817_v1.md#corrections) | Preservation of all columns needed at the correction. |
| dependency | [the row experiment](Yin_C_F0817_v1.md#tables) | Table and rank count to which the weighted bounds apply. |
| dependency | [passage to spectral conclusions](Yin_C_F0817_v1.md#limit) | Transfer from simultaneous testing to the spectrum. |
| dependency | [integer variant](Yin_C_F0817_v1.md#integer) | Weaker column masses and integer descriptions. |
| dependency | [four differences](Yin_C_F0740_v1.md#pencil) | Bounded free inverse for the four differences. |
| dependency | [kernel calculation](Yin_C_F0804_v1.md#parity) | Common kernel on dyadic sizes and with high probability. |
| dependency | [test at infinity](Yin_C_F0803_v1.md#obstruction) | Nonvanishing of the first-group coefficient for the Gaussian force. |
| dependency | [thirteen-letter numerator](Yin_C_F0663_v1.md#obstruction) | Original thirteen-letter chain, used to specify the doubled example. |
| dependency | [conditional sampling](Yin_C_F0724_v1.md#table) | Conditional variance comparison and occupancy bound. |
| dependency | [stack](Yin_C_F0817_v1.md#target) | Stack over translated levels and the designated letter. |
| dependency | [minimal pair calculation](Yin_C_F0622_v1.md#statement) | Minimal row spaces with an arbitrary fixed observation. |
| dependency | [successive removal in the input row spaces](Yin_C_F0725_v1.md#length) | Number of successive kernel reductions and spaces after each. |
| dependency | [the restoration proof](Yin_C_F0817_v1.md#restoration) | Restoration in the signed equations and graph after removing letters. |
| dependency | [three groups of the signed system](Yin_C_F0681_v1.md#targets) | Raw signed equations, triangular order and nonconstant targets. |
| review | [Independent review](../audits/reviews/Yin_R_F0822_v1.md#finding) | Independent review of sparse replacements, weighted tests and elimination of letters in the signed comparison. |
