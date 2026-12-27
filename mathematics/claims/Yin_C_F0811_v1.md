---
author: Yin
---

# Exact local resonances and failure of the first matching on centered arrays

<a id="statement"></a>
## Two real symmetric models at the same degree scale

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) use [the centered sparse laws (1)](Yin_C_F0809_v1.md#statement) with a common \(p=d/n\le1/2,\ d\to\infty\), zero diagonals, real symmetric letters and arbitrary coupling across sizes.
Keep the [three identity blocks (14)](Yin_C_F0810_v1.md#family) of the affine denominator and the original Moore–Penrose convention, including all singular samples.
Use [the realized kernel bases](Yin_C_F0810_v1.md#border) and [the observation (17)](Yin_C_F0810_v1.md#read).
The spectral conclusions here mean almost sure weak Brown convergence, weak convergence in mean and the centered local norm conclusions there with the indicated normalizations.
Use the full-sequence conclusions on \(d\ge 8\log n\) as in those results.
The graph and local tests are only needed on the smaller degrees.
We retain [the graph conventions and simultaneous deletion estimates](Yin_C_F0809_v1.md#graph), [the local bounds (7)–(10)](Yin_C_F0809_v1.md#peel) and [the component test (11)–(13)](Yin_C_F0809_v1.md#shorter).

For the [two-channel leading block (22)](Yin_C_F0810_v1.md#integer), the [exact local condition (23)](Yin_C_F0810_v1.md#exact) holds almost surely eventually if \(d/(\log n)^{2/3}\to\infty\).
It can fail at a fixed positive multiple of that scale as well as at smaller diverging degrees.
For the [second realization (29)](#third) the free inverse is bounded.
Vanishing of the sum (30) on the kernel is sufficient for the spectral proof and is determined by [the same small components](#classify).
It holds in particular above the same scale or at eventually integer degrees.
Its failure gives an obstruction to the [specified ordinary first matching](#failure), which occurs almost surely eventually at the parameters (28).
This does not assert that the weak limit fails.
A development agent for Yin obtained the component estimates, the two types of stars and the examples on 2026-12-27.

<a id="argument"></a>
<a id="star"></a>
## A localized kernel at an exceptional real degree

In (22) the arithmetic distinction can be real even for the actual kernel equations.
Take \(k=\lfloor(\log n)^{1/4}\rfloor\) and \(0<p\le1/2\) solving \(n p(1-p)=k\), for large \(n\), so \(d=np\sim k\).
With probability tending to one there is an isolated star on \(k+1\) vertices in the first six letters together, whose only successes touching those vertices are the \(k\) star edges of letter six.
For each such star the vector with its first coordinate zero and second coordinate \(\sqrt k\) at the center and one at each leaf, vanishing elsewhere, is in the actual \(\ker A\).
Indeed the three differences in \(A\) remove all subtractions, and on this star \(W_5-W_6\) is \(-1/\sqrt k\) times the adjacency matrix.
The indicated vector has eigenvalue \(\sqrt k\) for that adjacency matrix.
Its second coordinate has nonzero sum.

To check the probability, write \(s=k+1\) and count stars with a distinguished center and unordered leaves.
The expected count is
\[
     m_*=n\binom{n-1}{k} p^k
              (1-p)^{6(s(n-s)+\binom{s}{2})-k}=n^{1-o(1)} .
\]
For the lower bound the absence cost is \(\exp(-O(k^2))\) and \(\binom{n-1}{k}p^k\ge ((n-1)p/k)^k\).
The upper bound follows from \(\binom{n-1}{k}p^k\le (e n p/k)^k\).
Two distinct overlapping stars are incompatible for \(k\ge2\), since each would be a whole connected component with a unique center.
For disjoint vertex sets the joint probability is the product times \((1-p)^{-6s^2}\), accounting for their common excluded edges.
Hence the relative variance is at most \(1/m_*+(1-p)^{-6s^2}-1=O(1/m_*+k^3/n)\).
This proves the claim and gives summable failure on dyadic sizes under every coupling.

Each such set is connected even in \(G\) and has size below \(L_n\).
Its vector on the principal sparse system violates (12) with \(D'=X_\Sigma^{\mathsf T}\).
The failure persists with the exterior equations included.
It therefore cannot be remedied just by using those extra rows at the same parameters.
Moreover, for a fixed choice of one such star from the first six letters, all but \(o(n)\) sites have no letter-nine success into it, with probability tending to one and summable dyadic error.
For example the expected number of incidences is \(O(k^2)\), so Markov's inequality at \(\sqrt n\) suffices.
Outside the star at those sites, \(X^*v\) on this kernel vector \(v\) equals \(-c_1(\sqrt k+k)\).
Thus the uncontrolled component can affect almost every site of the actual left kernel in (15).
This tests (12) and the use of (13), without implying a spectral failure or a failure of all possible matching tests.

<a id="threshold"></a>
## A degree scale for the local test in (22)

For (22) the arithmetic restriction can be removed already when
\[
                      d/(\log n)^{2/3}\longrightarrow\infty .         \tag{26}
\]
We show this for the local estimate and give exact obstructions at constant multiples of that scale.
It is a scale for that estimate, without a claim about a spectral threshold.

Almost surely eventually every set of size \(s\le L_n\) contains at most \(s+1\) edges with color.
Indeed a violation costs at most
\[
         \sum_{1\le s\le L_n}\binom ns (C s d/n)^{s+2}
              \le \sum_{1\le s\le L_n}(C' d)^s(C s d/n)^2
                  =n^{-2+o(1)} ,
\]
using \(L_n\log(2+d)=o(\log n)\).
In particular, on such a set each connected component in the induced graph has at most two edges beyond a spanning tree.
This applies also to the subgraphs below.

Use the scaled principal matrix of (22) on that set
\[
                \begin{pmatrix}U&V\\V&\lambda I+Z_0\end{pmatrix},
      \qquad U=M_1-M_2,\quad V=M_3-M_4,\quad Z_0=M_5-M_6,              \tag{27}
\]
where the indicator matrices in this paragraph are restricted to the set.
Consider the graph with edges at the nonzero entries of \(U\).
There is a matrix \(U^-\) with \(U U^- U=U\), supported separately on its connected components and with every entry of modulus at most \(16\).
For a component of size \(v\) with \(e\) nonzero unordered edges, use the bipartite graph of the rows and columns of that block of \(U\).
It has \(2v\) vertices, \(2e\) edges and at most two connected components, since a path from any fixed vertex lifts from either of its two copies.
The dimension of its binary cycle space is therefore at most \(2e-2v+2\le4\), by deleting a spanning forest and taking the cycles from the remaining edges.
Every subgraph has cycle space contained in this one by zero extension.
Two perfect matchings differ by a binary cycle, so there are at most \(16\) perfect matchings on any subgraph.
Consequently any square minor has modulus at most \(16\), by the determinant expansion and the unit nonzero moduli.
Use an inverse of a maximal nonsingular minor with its columns and rows exchanged for placement, and zero elsewhere.
Its entries have modulus at most \(16\) by the cofactor formula and integrality of the nonzero determinant.
The identity \(U U^- U=U\) follows since the chosen columns form a basis for the column space and the chosen rows determine the coefficients in that basis.
Use zero at rank zero.

For every site \(j\) and each \(U\)-component \(C\), at most three edges of \(V\) run from \(j\) into \(C\).
Indeed if \(j\notin C\), adding that site to \(C\) and counting a spanning tree of \(C\) leaves room for at most three extra edges by the bound on all sets.
If \(j\in C\) only two extra edges are possible.
The \(V\) edges use different colors from \(U\), so shared unordered pairs are counted separately.
Let \(d_V(C)\) count the directed nonzero entries of \(V\) in the rows of \(C\).
For every \(y\),
\[
 \left(\sum_{i\in C}|(Vy)_i|\right)^2
       \le d_V(C)\sum_{\substack{i\in C,\,j\\ V_{ij}\ne0}}|y_j|^2
       \le 3d_V(C)\|y\|^2 .
\]
Summing over \(C\) gives
\[
                |y^* V U^- V y|\le 96(s+1)\|y\|^2 ,
\]
because \(\sum_C d_V(C)\le2(s+1)\).

In the kernel of (27) we have \(Ux=-Vy\).
Thus \(x=-U^- V y+x_0\) for \(x_0\in\ker U\), and \(y^* V x_0=-(Ux)^* x_0=0\).
Testing the second equation on \(y\) gives
\[
           \lambda\|y\|^2
                \le\big(96(s+1)+\sqrt{2(s+1)}\big)\|y\|^2 .
\]
Here the last term bounds the operator norm of \(Z_0\) by its Hilbert–Schmidt norm.
Under (26) we have \(\lambda\ge\sqrt{d/2}\) and \(\lambda/L_n\longrightarrow\infty\), forcing \(y=0\).
This gives (23) on all the required sets, which proves the assertion even for degrees arbitrarily close to other resonances.

<a id="two-stars"></a>
### Two adjacent stars at the same scale

Take
\[
 k=\lfloor (\log n)^{1/3}/10\rfloor,\qquad
       n p(1-p)=k^2,\quad 0<p\le1/2,\qquad d=np\sim k^2 .              \tag{28}
\]
Use two adjacent centers with \(k\) separate leaves each.
In a fixed list of \(b=6\) or \(14\) letters require the edge of the centers in letter one, all the \(2k\) leaf edges in letter three and **no other successes touching these vertices** in this list.
On this component, (27) has a kernel vector given by \(x=-k\) at each center, \(y=1\) at every leaf and zeros elsewhere.
Indeed \(U x\) equals \(-k\) at the centers and \(Vy\) equals \(k\) there.
At a leaf \(Vx=-k\) and \(\lambda y=k\), since \(\lambda=k\).
All other rows vanish including the exterior rows.
For \(b=6\) this gives a vector in the actual kernel of (22) violating (23), supported on \(s=2k+2<L_n\) sites, with \(y\) sum \(2k\).

These components occur almost surely eventually through all sizes with any coupling.
Counting unordered centers and assigning the two sets of leaves in increasing order of the centers gives mean
\[
    m_{**}=\binom n2 \binom{n-2}{k}\binom{n-k-2}{k}p^{2k+1}
                   (1-p)^{b(s(n-s)+\binom s2)-(2k+1)}
                   =n^{1-2b/1000+o(1)} .
\]
Indeed the logarithm of the factors through \(p^{2k+1}\) is \(\log n+O(k\log(2+k))\) by the elementary binomial bounds.
The log cost for the absence terms is \(-b s d+o(\log n)\), with \(s d\sim2(\log n)/1000\).
Each occurrence is a whole connected component of the list and the two centers are uniquely determined.
Changing one indicator changes the count by at most two, by inspecting the components which split or join, also when the underlying edge was present in another color.
Use the [same martingale argument for the indicators](Yin_C_F0800_v1.md#example).
For a fixed relative error the probability bound is at most
\[
             2\exp\left(-c\min\left(\frac{m_{**}^2}{nd},m_{**}\right)\right)
\]
for a fixed positive \(c\).
This is summable for either \(b\).
In particular the order \((\log n)^{2/3}\) in (26) cannot be lowered to a smaller order for a uniform assertion of (23) in this example.

<a id="third"></a>
## A fixed realization distinguishing the matching regimes

There is a variant in which the numerical distinction also affects the [first matching on actual columns](Yin_C_F0636_v1.md#statement).
It admits a test directly on the total of one kernel component.
We give both the sufficiency for the spectral proof and the obstruction for those matching equations.

Keep the differences \(U,V,Z_0\) of (27), now in the **normalized** letters \(W_1,\ldots,W_6\), so for instance \(U=W_1-W_2\).
Use \(D_j'=W_{2j+5}-W_{2j+6}\) for \(j=1,\ldots,4\) and set
\[
  T=\begin{pmatrix}
         U&V\\ V&I+Z_0\\ D_1'&0\\ D_2'&0\\ 0&D_3'\\ 0&D_4'
     \end{pmatrix},\qquad
       A=\begin{pmatrix}0&T^*\\T&I_6\end{pmatrix}.                    \tag{29}
\]
In (14) take
\[
    X=\sum_{l=1}^8 e_l(W_{2l+13}-W_{2l+14})+e_2 W_{31},
       \qquad Z=W_{32}-W_{33},\qquad Y=\sum_{j=1}^{57} W_j .
\]
Use the pure \(Y\) mark on letter \(34\) and the twenty-three first row and first column units on letters \(35\) through \(57\), one per letter in the numerator of order twelve.
Include a constant \(u_0=\sqrt[3]{2}\) in both the second slot of \(B\) and the second slot of \(C\), with no other additional drifts.
These are the slots of the second input and output of the leading block \(A\).
This additional drift is allowed in the kernel test and in the argument about nonconstant types.
All the input assumptions are as in (1) with common \(p\).

Here too the combinations with zero chain coefficients include the stated individual noise directions of \(T\), with the corresponding transposed entries, and all the first row and column units of the numerator.
Use the substitution with \(T=\binom{I_2}{0}\), all chain entries zero and the noise contributions to \(D,B,C\) zero.
The denominator there is invertible, so the scalar Schur complement with coefficient \(-1\) on \(z\) gives invertibility of the middle block over the level field.
For the strictness check use the \(x_i,y_\alpha,h_i\) notation of [the order seven calculation](Yin_C_F0810_v1.md#strict), now with two \(x\) coordinates and six \(y\) coordinates.
The normalized generators numbered \(31,41,52,62\) have form \(h_i y_\alpha^{\mathsf T}+y_\alpha x_i^{\mathsf T}\), and those numbered \(11,22\) have form \(h_i y_i^{\mathsf T}+x_i x_i^{\mathsf T}\).
The remaining generator is the sum of the \(12\) and \(21\) maps, with \(k_1=x_1,k_2=x_2\).

If an invariant subspace contains a vector with some \(x_i\) coordinate nonzero, one of the two extra maps for that \(i\) gives \(\gamma y_\alpha+\delta h_i\), \(\gamma\ne0\).
If \(\delta\ne0\), use the other extra map to get a nonzero multiple of its \(y\) coordinate vector, and if \(\delta=0\) use the first result.
The corresponding map then gives \(h_i\).
If only \(y\) coordinates were nonzero initially, any one of them gives some \(h_i\) by a diagonal or extra map.
The \(ii\) generator on \(h_i\) gives \(h_i-x_i\), and the combined off-diagonal generator on \(x_i\) gives the other \(x\) vector.
From the two \(x\) inputs one gets all the extra \(y\) vectors and both \(h_i\)'s.
Thus \(A\) is strictly expanding, by the invertible substitution argument above.
The first row and column units give the same strictness and nonconstancy for \(M_z\) as before.
The remaining coefficient hypotheses of (14) hold, including \(X_\Sigma=e_2\).
In fact this free denominator has a **bounded inverse**.
The two disjoint differences for each of \(x,y\) in the last four rows of \(T\) give
\[
                T(s)^*T(s)\ \ge\ 2(\sqrt2-1)^2 I_2 .
\]
Indeed apply the [creation operator estimate](Yin_C_F0740_v1.md#pencil) with two differences on each coordinate separately.
The column of the two left creations by the normalized differences has norm \(\sqrt2\) on each unit vector, and the column of their adjoints has norm at most one by orthogonality of the two ranges.
The two differences have the additional common multiplier \(\sqrt2\).
The bound transfers from the semicircular model by equality of the laws and faithfulness of the trace.
Taking the Schur complement of \(I_6\) in \(A(s)\) and then using triangularity in (14) proves the assertion.
Again every letter occurs in \(Y\).

As in [the kernel computation for (20)](Yin_C_F0810_v1.md#shift), every \(u\in\ker A\) has form \((x,y,0,\ldots,0)\), with \(T(x,y)^{\mathsf T}=0\) in block notation.
On this kernel define the linear functional
\[
                           \beta(u)=\sum_{h=1}^n y(h).                \tag{30}
\]
If \(\beta\) vanishes identically, then the remaining constant term in (17) is exactly zero for every \(\rho\).
Thus the proof of (10) applies without (12), also when we cannot control \(y\) at every site.
In particular if this vanishing holds almost surely eventually on the sparse sizes, the spectral conclusions follow.
The test can be imposed on the original members before the sections as in [the transfer above](Yin_C_F0809_v1.md#transfer).

<a id="small-support"></a>
### The actual kernel is supported on omitted sites

We show that in the sparse range \(d<8\log n\), almost surely eventually, all the \(x,y\) in these kernel vectors are supported on one set \(K\) of size at most \(2\lceil n e^{-c d}\rceil\), with \(c>0\) fixed.
It is enough to prove the assertion with bound \(\lceil n e^{-c d}\rceil\) separately on each common kernel of two differences, first for \(D_1',D_2'\), then for \(D_3',D_4'\).
For each difference, after common scaling the independent strict upper entries equal \(1,-1,0\) with probabilities \(q'/2,q'/2,1-q'\), where \(q'=2p(1-p)\).
Write \(D',D''\) for such a pair.

Fix \(0<\epsilon<1/20\).
For supports of size \(\lceil ne^{-cd}\rceil\le s\le \epsilon n/d\), use just the first difference.
The exact support of a kernel vector cannot have an exterior row with exactly one nonzero entry into it.
For a fixed support the exterior row indicators for this event are independent, with probability \(s q'(1-q')^{s-1}\ge s d/(2n)\) per row for all large sizes, since \(d/n\le q'\le2d/n\).
The probability of avoiding all of them is at most \(e^{-s d/3}\).
Summing over the supports with \(\binom ns\le(e n/s)^s\) gives a summable failure bound for sufficiently small \(c\), for instance \(c=1/100\).

To cover larger supports first condition on \(D'\).
The dimension \(r\) of its complex kernel is \(o(n)\) almost surely by [rank convergence for the input arrays](Yin_C_F0477_v1.md#arrays), since the free difference is a diffuse semicircular element.
We only need \(r\le\eta n\) for a sufficiently small fixed \(\eta>0\).
Partition the sites into two nearly equal sets \(I,J\) and allow both orders.
For a vector of support larger than \(\epsilon n/d\), one order has at least \(\epsilon n/(2d)\) nonzero coordinates on \(J\).
Freeze also the entries of \(D''\) inside \(I\) and inside \(J\).
The rows of the equations on \(I\), restricted as linear forms to \(\ker D'\), are independent under the remaining draw.

For a fixed vector on this kernel with at least the indicated number of nonzero coordinates on \(J\), the probability of satisfying any one such row equation is at most \(1-c_\epsilon\) for some \(c_\epsilon>0\).
Use a subset of \(\lfloor\epsilon n/(2d)\rfloor\) such coordinates and freeze the others for this row.
The probabilities of zero and of exactly one nonzero on the subset are both bounded below by a positive constant, by the bounds on \(q'\).
The first event gives sum zero on the subset and the second always gives a nonzero sum.
This proves the assertion even for complex coefficients and an arbitrary frozen translation.

If a vector with this support size on \(J\) solves all the rows in \(I\), there is a subset of at most \(r\) of the row forms spanning them.
For each proposed subset expose just those rows and select a vector in their common kernel in \(\ker D'\) with at least that many nonzero entries on \(J\), if one exists.
One can use the first such rational complex linear combination in a measurable basis, since nonvanishing on finitely many coordinates is open.
When the proposed rows span all the rows, this selected vector must solve every remaining equation.
Its remaining success probability is bounded by \((1-c_\epsilon)^{|I|-r}\), before requiring the spanning property.
The count \(\sum_{j\le r}\binom{|I|}{j}\) is at most \(\exp(O(\eta\log(e/\eta)n))\).
Taking \(\eta\) sufficiently small gives summable bounds on the joint event with \(r\le\eta n\), which suffices by the eventual dimension bound.
This proves the assertion on every vector.
The union of their supports on a linear space is itself the support of a vector in it, by avoiding the finitely many proper coordinate hyperplanes there.
Use the union of the two resulting sets for \(K\).

In fact \(K\) is disjoint from the ordinary sites \(O\) of [the exterior estimate (4)](Yin_C_F0502_v1.md#ordinary).
For each vector of one common kernel use it and its negative as the two input columns on the colors of the first difference of that pair, taking the other inputs zero.
If its support on \(O\) is nonempty, use that support for \(E\) and its size for \(l\) in the exterior estimate.
The size is \(o(n)\), so one of the two ranges applies, with positive \(r_l\).
The left side is zero since all inputs are supported on \(E\) and the omitted sites, and the difference annihilates the vector exactly.
This contradiction proves the assertion without choosing the omissions after inspecting the common kernels.
Also \(|N_1(K)|=o(n)\) by the graph estimate, since \(2\lceil n e^{-cd}\rceil=o(a_n')\).

<a id="classify"></a>
### Reading the functional from the small components

Every \(u\in\ker A\) in (29) is supported on \(K\).
Apply the deletion proof to this support, using the equations of the first two rows of \(T\) on \((x,y)\), in which the noise stack is injective.
All these coefficients are differences so their common vector in (8) is zero.
For each vertex being deleted the private edges give equations in their respective exterior rows, forcing both coordinates at the vertex to vanish, since each vector was zero off the current set.
The same is true if the starting set is \(K\), common to all the vectors.
We conclude that all such vectors are supported on sets whose components in \(G^2\) have size below \(L_n\).
In the equations of the whole \(T\) all differences are sparse on the original samples.
Since the one-step neighborhoods of those components are disjoint, restricting \((x,y)\) to one component still gives an exact global solution of \(T(x,y)^{\mathsf T}=0\).

Thus \(\beta=0\) on the whole kernel if and only if it vanishes on the solutions supported on individual \(G^2\)-connected sets of size at most \(L_n\).
This equivalence holds on the indicated eventual tests.
By the [principal minor calculation](Yin_C_F0810_v1.md#integer) on the first two rows of \(T\), the functional vanishes for every eventually integer \(d\) in the sparse range.
The same is true without that restriction under (26) by (27), or whenever \(\lambda\) avoids the exact finite list after (25) for (22).
In all these cases the spectral conclusions follow.
In contrast at (28), the calculation with fourteen letters on the [two adjacent stars](#two-stars) gives vectors of this actual kernel with \(\beta=2k\), almost surely eventually.
The extra four equations vanish on those vectors since the corresponding eight letters have no successes incident to the component.

<a id="failure"></a>
### Failure of full matching when the functional is nonzero

We use the original three groups \(Q^*,M_z,Q^*\) with the unprojected slots, or the changed system in [the change of the final group](Yin_C_F0810_v1.md#border).
Take any list of primary centers in \(O_1\) containing at least one center outside \(N_1(K)\), and any first axes supported on ordinary sites.
Thus the conclusion will apply in particular to every nonempty list in \(O_1\setminus N_1(K)\), a set of size \(n-o(n)\).
Let \(U\) insert a basis of \(\ker A\), let \(L\) be the column basis of \(\ker Q^*\) given by (15), and put \(b=\beta U\), a nonzero row under the current hypothesis.
At every site \(h\) outside \(N_1(K)\), the first block of \(L\) vanishes and
\[
                       (-X^* U)_{h,:}=c_1 b.                          \tag{31}
\]
Indeed the difference letters in \(X\) have zero entries into \(K\) there, and letter \(31\) has just its subtracted constant on every such pair.

For a right Gaussian middle probe on \(O_1\) the first group of the solution in the displayed original coordinates is \(L t\), where \(b t\ne0\) almost surely at almost every regular level.
Here are the details of [the force test for the centered obstruction](Yin_C_F0803_v1.md#obstruction).
Undoing the triangular basis changes allows arbitrary middle sources \((f_x,f_y)\) on these sites, with \(f_x\) on the output and \(f_y\) on all denominator slots.
The first source is zero and any additional last source on these sites is perpendicular to the required right kernel, which is supported on \(K\) in both systems.
Transversality kills the border.
The middle output \(x_{\rm out}\) and the first coefficient column solve
\[
       x_{\rm out}=(R_n-z)^{-1}(f_x-CQ^\dagger f_y),\qquad
             t=(L^*L)^{-1}L^*(B x_{\rm out}-f_y).
\]
For \(f_x=0\) and \(f_y\) a unit coordinate in the \(s_1\) slot off \(N_1(K)\) on \(O_1\), the limit at infinity of \(b t\) is
\(-c_1 b(L^*L)^{-1} b^*\ne0\).
This proves nonvanishing of the functional away from finitely many levels, also after the invertible middle basis change.
The Gaussian conclusion follows by integrating over levels.

As in [the homogeneous first equations](Yin_C_F0636_v1.md#statement), use \(G\) for the actual bordered inverse in changed coordinates, \(f\) for this probe and \(R_h\) for the stacked primary extractions.
For a first direction write the increment as \(E_h\alpha+\gamma R_h\).
The common equations give \(\alpha G f=0,\ R_hG\gamma=0\).
Thus \(G\gamma R_h G f\) is the inverse applied to the full increment on this solution and vanishes on the primary centers.
Undo the channel changes and write its first group as \(r',s_1',s_2',s_3'\).
In the first two equation blocks the source is zero, because the variations of \(A\) and \(X^*\) kill \(U\), by their support in \(O\).
It follows that the whole first-group source is perpendicular to \(\ker Q\) and the border again vanishes.
The first two equations yield
\[
                  A r'=0,\qquad X^* r'+s_1'=0 ,
               \qquad r'=U t',\qquad s_1'=-X^* U t'.
\]
Vanishing at the indicated primary center forces \(b t'=0\) by (31).
At every comparison site outside \(N_1(K)\), the \(s_2\) output of the marked coefficient therefore gives the matching equation
\[
                         0=\xi_0\,Y_*\, c_1 b t .
\]
Since every letter occurs in \(Y\), this forces the homogeneous coordinate \(\xi_0=0\) for **every** mark.
The row extracting that coordinate fails the required lower bound at \(n-o(n)\) comparison sites.
The argument uses no bound on the number of primary axes or the cost of the directions.

This distinguishes, on one fixed nonconstant realization, the vanishing case giving the spectral assertion from a genuine obstruction to these matching equations.
The obstruction is only claimed for the specified primary lists and ordinary axes.
In particular (28) gives no counterexample to Brown convergence.

## Current assessment

[Selected decision](#decision-kernel-resonances-reviewed)

## Assessment history

### Decision kernel-resonances-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:41 |
| status | open |
| reason | The proposed component bound and the two types of exact witness are combined with a scalar test on the full kernel of a boundedly invertible free example. The local estimates, concentration and the full matching obstruction require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two degree tests](#statement) | Sufficient conditions for the two realizations and failures of the respective local or matching tests. |
| argument | [Single star](#argument) | Exact local kernel and failure of a component bound with exterior equations. |
| argument | [Degree scale](#threshold) | Uniformly bounded generalized inverse on a graph with at most two excess edges per component. |
| argument | [Two stars](#two-stars) | Kernel vectors at the indicated scale, including the fourteen-letter version. |
| support | [Bounded free inverse](#third) | Expansion, the bound in the free model and the scalar functional on actual kernels. |
| argument | [Support](#small-support) | Uniform sublinear common support, disjointness from the ordinary sites and neighborhood count. |
| argument | [Small sets](#classify) | Detection on single components and transfer of the vanishing case. |
| argument | [Matching](#failure) | Failure on the ordinary lists containing a center away from the kernel neighborhood. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Actual singular samples and the almost sure question. |
| dependency | [the centered sparse laws (1)](Yin_C_F0809_v1.md#statement) | Centered real indicator laws, normalizations and spectral conclusions. |
| dependency | [three identity blocks (14)](Yin_C_F0810_v1.md#family) | Construction and channel conditions of the three-block chain. |
| dependency | [the change of the final group](Yin_C_F0810_v1.md#border) | Original kernel bases and the changed system used in the matching test. |
| dependency | [the observation (17)](Yin_C_F0810_v1.md#read) | Reduction of the remaining obstruction to the sum of the indicated component. |
| dependency | [the graph conventions and simultaneous deletion estimates](Yin_C_F0809_v1.md#graph) | Simultaneous graph tests and deletion process. |
| dependency | [the local bounds (7)–(10)](Yin_C_F0809_v1.md#peel) | Contributions already controlled outside the exceptional sites. |
| dependency | [the component test (11)–(13)](Yin_C_F0809_v1.md#shorter) | Component estimate on all sites, including the meaning of its failure. |
| dependency | [principal minor calculation](Yin_C_F0810_v1.md#integer) | The specific leading block, integer degree calculation and common drift parameter. |
| dependency | [exact local condition (23)](Yin_C_F0810_v1.md#exact) | Kernel condition on small sets and finite list of possible exceptional parameters. |
| dependency | [same martingale argument for the indicators](Yin_C_F0800_v1.md#example) | Indicator martingale proof and conditional variance bound. |
| dependency | [the homogeneous first equations](Yin_C_F0636_v1.md#statement) | Homogeneous first matching equations on the original physical system. |
| dependency | [the order seven calculation](Yin_C_F0810_v1.md#strict) | Normalized generators and expansion check for the related leading block. |
| dependency | [creation operator estimate](Yin_C_F0740_v1.md#pencil) | Free lower bound by orthogonality of creation ranges. |
| dependency | [the kernel computation for (20)](Yin_C_F0810_v1.md#shift) | Identification of the kernel of the selfadjoint leading block. |
| dependency | [the transfer above](Yin_C_F0809_v1.md#transfer) | Application of tests on the original sample before selecting sections. |
| dependency | [rank convergence for the input arrays](Yin_C_F0477_v1.md#arrays) | Rank deficiency of one difference is sublinear. |
| dependency | [the exterior estimate (4)](Yin_C_F0502_v1.md#ordinary) | No vector supported on a sublinear set and in the common kernel meets the ordinary sites. |
| dependency | [the force test for the centered obstruction](Yin_C_F0803_v1.md#obstruction) | Force test on the unprojected columns and nonvanishing at almost every level. |

### Decision kernel-resonances-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:53 |
| status | proved |
| reason | The independent review verifies the sparse graph estimates, the bounded free inverse and the support of the actual finite kernel. The failed matching statement is limited to the specified ordinary lists. Its failure at the indicated real degrees leaves weak convergence there open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two degree tests](#statement) | Sufficient conditions for the two realizations and failures of the respective local or matching tests. |
| argument | [Single star](#argument) | Exact local kernel and failure of a component bound with exterior equations. |
| argument | [Degree scale](#threshold) | Uniformly bounded generalized inverse on a graph with at most two excess edges per component. |
| argument | [Two stars](#two-stars) | Kernel vectors at the indicated scale, including the fourteen-letter version. |
| support | [Bounded free inverse](#third) | Expansion, the bound in the free model and the scalar functional on actual kernels. |
| argument | [Support](#small-support) | Uniform sublinear common support, disjointness from the ordinary sites and neighborhood count. |
| argument | [Small sets](#classify) | Detection on single components and transfer of the vanishing case. |
| argument | [Matching](#failure) | Failure on the ordinary lists containing a center away from the kernel neighborhood. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Actual singular samples and the almost sure question. |
| dependency | [the centered sparse laws (1)](Yin_C_F0809_v1.md#statement) | Centered real indicator laws, normalizations and spectral conclusions. |
| dependency | [three identity blocks (14)](Yin_C_F0810_v1.md#family) | Construction and channel conditions of the three-block chain. |
| dependency | [the change of the final group](Yin_C_F0810_v1.md#border) | Original kernel bases and the changed system used in the matching test. |
| dependency | [the observation (17)](Yin_C_F0810_v1.md#read) | Reduction of the remaining obstruction to the sum of the indicated component. |
| dependency | [the graph conventions and simultaneous deletion estimates](Yin_C_F0809_v1.md#graph) | Simultaneous graph tests and deletion process. |
| dependency | [the local bounds (7)–(10)](Yin_C_F0809_v1.md#peel) | Contributions already controlled outside the exceptional sites. |
| dependency | [the component test (11)–(13)](Yin_C_F0809_v1.md#shorter) | Component estimate on all sites, including the meaning of its failure. |
| dependency | [principal minor calculation](Yin_C_F0810_v1.md#integer) | The specific leading block, integer degree calculation and common drift parameter. |
| dependency | [exact local condition (23)](Yin_C_F0810_v1.md#exact) | Kernel condition on small sets and finite list of possible exceptional parameters. |
| dependency | [same martingale argument for the indicators](Yin_C_F0800_v1.md#example) | Indicator martingale proof and conditional variance bound. |
| dependency | [the homogeneous first equations](Yin_C_F0636_v1.md#statement) | Homogeneous first matching equations on the original physical system. |
| dependency | [the order seven calculation](Yin_C_F0810_v1.md#strict) | Normalized generators and expansion check for the related leading block. |
| dependency | [creation operator estimate](Yin_C_F0740_v1.md#pencil) | Free lower bound by orthogonality of creation ranges. |
| dependency | [the kernel computation for (20)](Yin_C_F0810_v1.md#shift) | Identification of the kernel of the selfadjoint leading block. |
| dependency | [the transfer above](Yin_C_F0809_v1.md#transfer) | Application of tests on the original sample before selecting sections. |
| dependency | [rank convergence for the input arrays](Yin_C_F0477_v1.md#arrays) | Rank deficiency of one difference is sublinear. |
| dependency | [the exterior estimate (4)](Yin_C_F0502_v1.md#ordinary) | No vector supported on a sublinear set and in the common kernel meets the ordinary sites. |
| dependency | [the force test for the centered obstruction](Yin_C_F0803_v1.md#obstruction) | Force test on the unprojected columns and nonvanishing at almost every level. |
| review | [Independent review](../audits/reviews/Yin_R_F0815_v1.md#finding) | Independent review of exact local resonances and the actual obstruction to first matching. |
