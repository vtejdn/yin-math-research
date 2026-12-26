---
author: Yin
---

# The varying atomless threshold under bounded average raw diagonal second moments

<a id="statement"></a>
## The two contributions to the series

Use the [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) and the [bounded free inverse tier](../tasks/Yin_T_F0012_v4.md#axis-b-operators).
Fix a square affine pencil \(Q\) with \(Q(s)^{-1}\) bounded at a standard free semicircular tuple in a finite von Neumann algebra with faithful normal tracial state.
The raw strict upper entries are centered of second absolute moment one, with total mass outside the point atoms at least \(p_n\in[0,1]\) at every position.
Use normalized matrix entries in
\[
 \Delta_n=\frac1n\sum_{j,i}\mathbb E\min(1,|W_{j,ii}|^2),\qquad
 \theta_n=n(1-p_n)^{n-1},\qquad
 b_n=\mathbb P\{\det Q(W)=0\}.
\]
Assume \(\Delta_n\rightarrow0\).
The following estimate sharpens the [one-size bound](Yin_C_F0606_v1.md#statement) for arbitrary mass sequences.
For all sufficiently large \(n\),
\[
                  b_n\le C_Q\left(\theta_n\Delta_n+
                                    \frac{\theta_n^2}{n}+n^{-2}\right).       \tag{1}
\]
The constant is uniform in the laws, while the starting size may depend on the diagonal laws.

Consider the universal guarantee that for each such fixed pencil and sequence of laws, under every coupling, \(\det Q(W)\ne0\) almost surely for all sufficiently large sizes.
Under bounded average raw diagonal second moments this guarantee holds if and only if
\[
                         \sum_n\frac{\theta_n+\theta_n^2}{n}<\infty .           \tag{2}
\]
For \(np_n=\log n+c\log\log n\) eventually this means \(c>1\).
With zero diagonals the criterion becomes \(\sum_n\theta_n^2/n<\infty\), giving \(c>1/2\).
More generally, for any deterministic \(u_n\ge0\) with \(u_n\rightarrow0\), the criterion with \(\Delta_n=O(u_n)\) is
\[
                       \sum_n \left(\theta_n u_n+\theta_n^2/n\right)<\infty . \tag{3}
\]
The same criterion applies if we replace the bound on \(\Delta_n\) by \(\sum_{j,i}\mathbb E|W_{j,ii}|^2=O(nu_n)\), with or without centering the diagonals.
The probability-one event is for each fixed model and pencil.
All three criteria remain sharp with (L-off), even for one color and the fixed pencil \(Q(x)=x-3\).
The upper estimate (1) does not use (L-off).
With (L-off) the [planar theorem](Yin_C_F0592_v1.md#statement) gives almost sure full-sequence weak Brown convergence in the guaranteed regimes for any fixed affine realization with this denominator.

The two terms in (3) have different origins.
An isolated site can meet an exceptional diagonal.
Two isolated sites can interact through a large fixed entry, or two colors can be absent at the same site.
The proof keeps nearby pairs of low-degree sites and discards local configurations involving three low degrees.
It uses the drift to replace one color at most sites of the border, even when that color has positive degree.
Only a smaller set needs a designated neighbor in a low-degree color.

<a id="argument"></a>
<a id="border"></a>
## The size of the border

We first record the change needed in the [bordered affine argument](Yin_C_F0601_v1.md#statement) and the [infinite product argument at a border](Yin_C_F0602_v1.md#statement).
With \(N\) regular sites and maximum degree \(O(\log N)\) per color, allow the border order \(s\) and the pivot set size \(|P_0|\) to be at most \(N^{3/5}\).
Keep all other hypotheses, including the expansion outside the pivot set and the indicated deletion tolerance in the infinite product argument.
The affine conclusions and the conclusion for a product of infinite sets at a border both extend to these sizes.
We will prove the required attachment estimates separately.

Indeed, in the [first count](Yin_C_F0601_v1.md#first) the contradiction for \(d<q\) uses \(s=o(N)\) in the inequality \(N\le q(2q^2+q+g)k+q^2+s\).
The parts after omitting \(P_0\) have sizes at least \(\tau N-o(N)\).
The number of further missing sites is bounded by the deficit \(a_0<\beta N/4\), so the small sets in the expansion count still have size less than \(\beta N\).
The reference calculation thereafter uses the bounded \(a_0\), with neighbors supplied outside \(P_0\).
In the [gradient bound (10)](Yin_C_F0601_v1.md#gradient) one has \(a=f+a_0,\ f\le s,\ a_0,c=O(1)\).
For the left kernel comparison one ignores at most \(O((|P_0|+2h)\log N)\) rows of sites by the degree bound.
The resulting rank bound is \(O(N^{3/5}\log N)=o(N^{2/3})\), as required for the comparison with the given family or for specialization.
The constant relation and recovery steps are unchanged.
In the infinite product argument the initial affine count uses the same \(s=o(N)\), and the [count of varying slopes](Yin_C_F0602_v1.md#argument) cancels \(f\).
The extra sites omitted there number at most \(8qN/b<\beta N/4\), where \(b\) is the deletion budget in that argument.
Hence the missing sites including \(P_0\) still number less than \(\beta N\) before the bounded count, and the final comparisons use \(2s+4q=o(N^{2/3})\).
These changes justify the larger border in both arguments.

<a id="graph"></a>
## A core determined by the incident counts

Use the [strict flag](Yin_C_F0385_v15.md#blocks) and [component sampling](Yin_C_F0603_v1.md#argument).
Free injectivity excludes a shrunk subspace, and splitting at tight subspaces gives upper triangular coefficients with square diagonal factors.
It suffices to bound the probability for a single noisy diagonal factor of order \(q\), with strictly expanding tuple \(D,B_1,\ldots,B_g\) after removing its inactive colors.
Noiseless diagonal factors are invertible.
For odd \(q\), the [bounded free exclusion](Yin_C_F0598_v1.md#domain) rules out a nonzero matrix \(S_0\) with
\[
 (S_0D)^{\mathsf T}=-S_0D,\qquad
 (S_0B_j)^{\mathsf T}=\epsilon_j S_0B_j
                    \quad(\epsilon_j\in\{-1,1\},\ 1\le j\le g).             \tag{4}
\]
Write \(D_i=D+\sum_j W_{j,ii} B_j\).
All transposes and bilinear pairings below are over \(\mathbb C\), without conjugation.

We can assume \(\theta_n\le\sqrt n\), since otherwise (1) is immediate.
Set
\[
 p=\min(p_n,3\log n/n),\quad \theta=n(1-p)^{n-1},\quad
                  e_n=\theta\Delta_n+\theta^2/n .
\]
For large \(n\) we have \(\theta\le\sqrt n\), \(\theta\le\theta_n+2n^{-2}\) and \((\log n)/3\le np\le3\log n\).
Use independent masks of parameter \(p\) on the strict upper positions in the \(g\) colors.
On a present edge draw the normalized entry in an atomless component of weight \(p\).
On an absent edge use the residual law.
As in the [conditional identity test](Yin_C_F0606_v1.md#argument), draw in advance the diagonals, all residuals, and the labels of the infinite cells of the atomless laws, independently of the masks.
At fixed masks and these data, singularity is equivalent almost surely to a determinant identity on the Cartesian product of the indicated cells.
This follows by the [monomial decomposition](Yin_C_F0600_v1.md#marginals) for each independent position.
We can also sample a potential value in every cell selected by a label in advance, since the identity test applies simultaneously to the finitely many masks at this size.
We use these further draws to fix entries within the border and to witness bounds on the core.

Put \(\sigma=1/100\) and \(k=\lceil d\log n\rceil\) with \(d>0\) sufficiently small.
Call \((i,j)\) low if the full mask degree of site \(i\) in color \(j\) is at most \(k+2\).
For any \(1\le l\le 110\),
\[
          \mathbb P\{\operatorname{Bin}(n-l,p)\le k+2\}
                     \le C_* n^\sigma\theta/n=:a .                      \tag{5}
\]
This follows by factoring out \((1-p)^{n-l}\le2\theta/n\) and bounding the remaining sum by \(\sum_{r\le k+2}(4\log n)^r/r!\) as in the [low-degree calculation](Yin_C_F0603_v1.md#low).
Use distances in the union of the colored graphs.
The following exceptions cost \(O(e_n+n^{-3})\).

* More than \(n^{11/20}\) sites have a low color.
  The falling factorial moment of order 100 of the number of such sites is at most \((gna)^{100}\) by testing one color at each of 100 distinct sites only against their complement.
  Thus the probability is \(O(n^{-4})\).
* Some site lies within distance four of the centers of three distinct low pairs \((i,j)\), allowing repeated centers in different colors.
  The paths give a tree on at most 13 sites connecting the centers, allowing a single vertex when all three coincide.
  For each tree on \(v\) sites, test the three degrees outside the tree, independently of each other and of its edges.
  The union bound is \(O(\sum_{v=1}^{13}n^v p^{v-1}a^3)=O(n(\log n)^{12}a^3)=O(\theta^2/n)\), since \(\theta\le\sqrt n\).

Let \(C\) be the largest induced set on which every site has at least \(k\) neighbors of each color in that set.
It is the union of all sets with this property, equivalently the set left after repeatedly deleting any site with fewer than \(k\) remaining neighbors in a color.
Write \(Z=[n]\setminus C,\ t=|Z|,\ m=|C|\), and let \(d_{ij}\) count the neighbors of \(i\in Z\) in \(C\) in color \(j\).
Outside the exceptions each deleted site has a low color.
Indeed by induction at most two previously deleted neighbors can occur at a site, so its degree in a color causing deletion was at most \(k+1\) initially.
Consequently \(t\le n^{11/20}\) and the union graph on \(Z\) is a matching together with isolated vertices.
For \(i\in Z\), let
\[
                         L_i=\{j:d_{ij}<k\}.
\]
This set is nonempty and every \(j\in L_i\) is low there, since at most one neighbor lies in \(Z\).
Thus \(|L_i|\le2\), and if \(|L_i|=2\), then \(i\) has no neighbor in \(Z\).
Discard the event that some site has two zero counts in \(L_i\).
Under the preceding graph restrictions it would be isolated in both colors in the full graph, of total probability \(O(\theta^2/n)\) by a union bound.

The core definition gives the required conditional distribution.
Prescribe \(C,Z\), all internal masks on each of them and the counts \(d_{ij}\).
These data alone determine whether \(C\) is the largest such set.
Besides its internal degree condition, there must be no nonempty \(U\subseteq Z\) with \(d_{ij}+\deg_{U,j}(i)\ge k\) for every \(i\in U\) and every \(j\).
Here \(\deg_{U,j}\) denotes degree within \(U\).
Hence, on each such class of positive probability, the groups of neighbors in \(C\) indexed by \((i,j)\) are independent uniform subsets of their specified sizes.
This remains true after prescribing the advance data.
We give each group an independent uniform ordering and call each place in it a slot.
We will bound the surviving cases under this conditioning without additionally conditioning on the graph or matrix successes.

<a id="graph-tests"></a>
## Uniform graph estimates

Use the [partition, small-set and rank estimates](Yin_C_F0603_v1.md#graphs) with the present \(d\).
We detail the allowances for the larger border and nearby pairs.
Outside probability \(O(n^{-3})\) the maximum degree per color is at most \(D_*\log n\) for a sufficiently large fixed \(D_*\).
There is a partition of \(C\) into \(2q\) parts supplying at least \(d_0\log n\) neighbors in each part, in each color at every site of \(C\), with \(d_0=d/(4q)\).
It uses the same labeling argument, since the internal minimum degree is at least \(k\).
Each part has size at least \(d_0 m/D_*\).

Use the constants \(h,L,\tau,\zeta,\gamma,\beta,\delta\) from that proof with these \(d_0,D_*\), taking \(\delta\) small enough for both bordered arguments.
Write \(L_{\rm exp}=L\) for the expansion constant in this graph estimate.
Take \(a_*=8(g+1)\) as the bound per vertex and color on neighbors in a pivot list and \(b\) a sufficiently large fixed deletion budget for the [infinite product argument](Yin_C_F0602_v1.md#statement) and [unbordered test](Yin_C_F0600_v1.md#argument).
With additional error \(O(n^{-3})\), no set of \(v\le\gamma n\) sites spans \(\zeta v\log n\) or more edges in a single color, and the rank test holds with \(k_0=\lceil\delta n/2\rceil\) on the original graph even after \(b\) incident deletions per vertex and color.
The first estimate uses only \(np\le3\log n\).
For the second, the [two-sample count](Yin_C_F0598_v1.md#sampling-rank) with \(\lfloor p(\delta/2)^2 n^2/8\rfloor\) marks still has order \(n\log n\) marks, dominating the fixed deletion cost and the \(O(n\log\log n)\) logarithm of the polynomial dimension bound.

All applications will remove at most \(3t\) core sites with at most six neighbors there per site and color.
On the remaining \(N=n-O(n^{11/20})\) sites the rank test follows by extension by zero since \(k_0\le\lceil\delta N\rceil\).
Each inherited part has at least \(\tau N\) vertices.
After ignoring the pivot vertices and allowing the edge deletions, every remaining vertex still has at least \(d_0\log n/2\) available neighbors per part and color, since \(6+a_*+b\) is fixed.
Failure of expansion for \(v\le\beta N\) vertices would put at least \(d_0v\log n/4\) edges on at most \((L_{\rm exp}+1)v\) vertices, contradicting the small-set estimate with \(\zeta=d_0/(4(L_{\rm exp}+1))\).
Thus the [graph properties and cut test](Yin_C_F0598_v1.md#graph) give all the expansion, connectivity and nonbipartiteness requirements even on the overlaps used below.

<a id="trim"></a>
## Sites that need a low-degree neighbor

Let \(H\) be the pencil on \(Z\times Z\) at the sampled entries.
We describe a subset \(A\subseteq Z\) on which \(H_{AA}\) is close to the unshifted drift.
For arbitrarily small fixed \(\eta>0\) the required bound will be
\[
                \|H_{AA}-\operatorname{diag}_{i\in A}D\|\le\eta .           \tag{6}
\]
The number of sites that need a designated low-degree neighbor will be controlled in expectation.

Put \(I=\{i:|L_i|=1,\ d_{ij}=0\text{ for }j\in L_i\}\), \(P_2=\{i:|L_i|=2\}\) inside \(Z\).
Choose a fixed small \(\eta_0>0\) such that \(\max_j |W_{j,ii}|\le\eta_0\) implies \(\|D_i-D\|\le\eta/3\).
Set \(\kappa=1/12\).
Mark a site if the diagonal test fails there or some off-diagonal entry between it and another site in \(Z\) has magnitude greater than \(n^{-\kappa}\) in some color.
Define
\[
 P_1=\{i\in Z\setminus(I\cup P_2): i\text{ is marked}\},\quad
                  A=Z\setminus P_1,\qquad P=P_1\cup P_2 .
\]
These sets are determined before disclosing the crossing masks.
Let \(\mathcal D\) denote the count and internal mask conditions \(t\le n^{11/20}\), \(d_{ij}\le D_*\log n\), \(1\le |L_i|\le2\), every color in \(L_i\) low in the full graph, and no two zero counts at a site of \(Z\).
These conditions too are determined by the prescribed data, since full degrees in \(Z\) are the counts plus internal degrees.
Then
\[
             \mathbb E[\mathbf1_{\mathcal D}|P|]
                = O\big(n^\sigma\theta\Delta_n+
                             n^{2\sigma+2\kappa}\theta^2/n\big)
                = O(n^{1/5} e_n) .                                      \tag{7}
\]
Indeed a site in \(P_2\) costs \(O(a^2)\) by (5) and independence of the colors.
For a diagonal mark in \(P_1\) multiply the diagonal failure probability by \(O(a)\) and use that these diagonal probabilities sum to \(O(n\Delta_n)\).
For an off-diagonal mark on a given pair, test one low color at each endpoint only outside the pair, independently of the actual entry on the pair.
The latter exceeds \(n^{-\kappa}\) in magnitude with probability at most \(n^{2\kappa}/n\) in each color by its second moment.
Summing \(O(a^2 n^{2\kappa}/n)\) over pairs proves (7).

We now prove (6) with exceptions of cost \(O(e_n+n^{-3})\), keeping the preceding graph restrictions.
A diagonal failure at \(P_2\) costs \(O(n\Delta_n a^2)=O(\theta\Delta_n)\).
An off-diagonal mark at \(P_2\) costs \(O(n^2 a^3 n^{2\kappa}/n)=O(\theta^2/n)\) by testing both low colors there and one at the other endpoint outside the pair.
In both estimates we used \(\theta\le\sqrt n\).

At a specified site membership in \(I\) on the retained graph costs \(O(\theta/n)\).
Indeed a color with zero count into \(C\) is either fully isolated or has just one neighbor \(l\) in \(Z\).
For the latter case test its isolation outside \(\{i,l\}\), require the edge to \(l\), and test a low color at \(l\) outside the pair.
These independent tests give the bound \(O((\theta/n)(1+npa))=O(\theta/n)\) after summing over \(l\) and the colors.
Thus a diagonal failure in \(I\) costs \(O(\theta\Delta_n)\).
For two sites in \(I\), ignore the edge between them in all colors.
Each endpoint may have one exceptional neighbor outside the pair in its zero-count color, necessarily at a low site.
The exceptional neighbors, when present, are distinct since the graph on \(Z\) is a matching.
Specify \(r\in\{0,1,2\}\) such neighbors, require the \(r\) edges, and test the two isolations and the \(r\) low degrees only outside the at most four specified sites.
The total bound is \(O((\theta/n)^2\sum_{r=0}^2(npa)^r)=O(\theta^2/n^2)\), using only tests independent of all entries on the pair.
Their unconditional second moments are \(1/n\), so
\[
 \mathbb E\!\left[\mathbf1_{\{\text{retained graph}\}}
           \sum_{\substack{i,l\in I\\ i\ne l}}\sum_j |W_{j,il}|^2\right]=O(\theta^2/n) . \tag{8}
\]
Thus the entries on \(I\times I\) exceeding \(n^{-\kappa}\) off the diagonal contribute at most \(\eta/3\) in operator norm to \(H_{AA}\) outside probability \(O(\theta^2/n)\), by the squared Hilbert–Schmidt norm and Markov's inequality.
All other large off-diagonal entries in \(A\) have already been excluded by the marks.

It remains to control the small entries.
Conditional on the masks, let \(R_{il}\) be the independently sampled normalized residual entries of a single color on all strict upper positions in \(Z\), including those unused.
They satisfy
\[
       \mathbb E|R_{il}|^2\le\frac1{n(1-p)},\qquad
               |\mathbb E R_{il}|\le\frac{\sqrt{p/n}}{1-p}.
\]
The second bound uses centering of the original entry and Cauchy–Schwarz on the component of mass \(p\).
Truncating at \(n^{-\kappa}\) by setting larger entries to zero changes each mean by at most \(n^\kappa/(n(1-p))\).
The Hermitian matrix of truncated means, with zero diagonal, therefore has norm \(o(1)\) by the row sum bound and \(t\le n^{11/20}\).
For the centered truncated matrix \(X\) and fixed integer \(r\ge1\),
\[
 \mathbb E\operatorname{Tr}X^{2r}
        \le C_r t\sum_{l=1}^r(t/n)^l n^{-2\kappa(r-l)} .
\]
Indeed a contributing closed walk has every unoriented edge at least twice.
With \(l\) distinct edges it visits at most \(l+1\) vertices, and each edge costs a second moment \(O(1/n)\) and a bound \(2n^{-\kappa}\) for each further occurrence.
Taking \(r=24\) gives \(O(n^{-3})\), enough for every fixed positive norm threshold.
Replacing the truncated residuals by the actual truncated values on the mask edges changes the norm by at most \(2n^{-\kappa}\) per color since the graph on \(Z\) is a matching.
Restrict to \(A\) only after this estimate on all of \(Z\).
The finitely many matrices \(B_j\) give the last \(\eta/3\) in (6) by taking sufficiently small fixed thresholds.

We also use the [large core subset bound](Yin_C_F0606_v1.md#bounds) with a small fixed tolerance \(\eta_c>0\).
At the potential values of the core pencil \(M_C\), outside exponentially small probability some \(C_0\subseteq C\) of size at least \(m/3\) has
\[
          \|D_l-D\|\le\eta_c\quad(l\in C_0),\qquad
                         \|(M_C)_{C_0 C_0}\|_{\rm HS}=O(\sqrt m).          \tag{9}
\]
Indeed the proof there bounds the truncated upper square sum by \(O(n)\) and deletes fewer than \(n/8\) exceptional diagonal sites and at most \(n/5\) endpoints of large entries.
Deleting also \(t=o(n)\) sites still leaves the asserted size.
We use the \(O(\sqrt m)\) estimate before its relaxation to \(m^{3/4}\).

<a id="regular"></a>
## Obtaining one family on the core

When \(t=0\) the [unbordered product criterion](Yin_C_F0600_v1.md#statement) with the verified deterministic graph hypotheses excludes an identity.
Indeed an identity would require odd \(q\) and an invertible alternating family, giving the forbidden signs at a sufficiently small diagonal site by the [bounded free exclusion](Yin_C_F0598_v1.md#domain).
Take \(\eta_c\) in (9) sufficiently small for this purpose.

Now let \(t>0\).
Use the conditioning in the [core construction](#graph), including the counts, internal masks and advance data, but leaving the ordered groups of crossing neighbors random.
For each \(i\in P\) designate a color \(l_i\in L_i\) with \(d_{i l_i}>0\), choosing by the counts alone.
Let \(v_i\) be its first neighbor in the random ordering, and let \(V=\{v_i:i\in P\}\).
The conditional cost of coincident designated neighbors is at most \(|P|^2/m\).
Use distinct designated neighbors below.

Each \(i\in A\) has exactly one color \(j_i\) in \(L_i\) left after omitting the designated color if present.
Put
\[
        \mathcal J_i=
         \begin{cases}
            \{1,\ldots,g\}\setminus\{j_i\},&i\in A,\\
            \{1,\ldots,g\},&i\in P_1 .
         \end{cases}
\]
Thus the colors to be tested at \(i\) are the high-count colors \(j\notin L_i\) and, when \(i\in P\), the designated color.
For each \(i\in A\), let
\[
           U_i=\bigcap_{j\in\mathcal J_i}\ker B_j,\qquad
           U_i'=\bigcap_{j\in\mathcal J_i}\ker B_j^{\mathsf T}.
\]
An empty intersection denotes \(\mathbb C^q\).
The [missing-color injectivity test](Yin_C_F0605_v1.md#argument) gives injectivity of \(D\) on \(U_i\) and of \(D^{\mathsf T}\) on \(U_i'\).
Indeed a nonzero common null vector for the tested noises and drift contradicts strict expansion on a line when \(q>1\), also for the transpose tuple.
For \(q=1\) the only issue would be \(g=1,D=0\), ruled out by (4).
Thus by taking \(\eta\) in (6) small we have injectivity of \(H_{AA}\) and \(H_{AA}^{\mathsf T}\) on the respective direct sums, uniformly in the number of sites.

Consider any surviving choice of ordered groups with an identically singular determinant.
The identity holds in particular with \(H\) fixed at the potential values already used in (6).
First enlarge the border to \(Z\cup V\).
For each \(i\in Z\) choose a neighbor in \(C\setminus V\) in every color outside \(L_i\).
For each \(v_i\in V\) choose a neighbor there in every color.
Make three lists of these choices with all the chosen sites distinct.
Each group has at least \(k\) candidates in \(C\) before exclusions.
All candidates and designated vertices for a site \(i\) lie within distance two of it.
Another group competing for such a candidate belongs to a site of \(Z\) within distance four of \(i\).
There is at most one other such site by the exclusion of three low pairs.
Thus each choice excludes at most a fixed number of previously chosen sites and designated vertices, so greedy selection works.
Each core vertex has at most two neighbors in \(V\), and at most \(a_*\) in each pivot list since their associated sites of \(Z\) lie within distance three of the vertex.
The [uniform graph estimates](#graph-tests) therefore apply on \(C\setminus V\) with each of these lists as \(P_0\).
Both the enlarged border order and each list size are \(O(t)=o((m-|V|)^{3/5})\).

We check the rank conditions for the [infinite product argument](Yin_C_F0602_v1.md#statement) with the [larger border](#border).
On \(Z\cup V\), the subspace undetected by the list coefficients consists of vectors supported on \(Z\) annihilated there by all \(B_j\) for \(j\notin L_i\).
Indeed the common noise kernel on \(V\) is zero by [strict expansion](Yin_C_F0424_v1.md#pairs).
On this subspace the matrix within the enlarged border can be made injective by varying the designated entries in rows \(v_i\).
Scale those entries by the same large positive number and divide the rows at \(V\) by that number.
The limiting rows impose \(B_{l_i}y_i=0\) for \(i\in P\), forcing \(y_i=0\) on \(P_1\) and leaving \(y_i\in U_i\) on \(A\).
The rows at \(A\) then give \(H_{AA}y_A=0\), hence \(y_A=0\).
Use the same argument for the transposed matrix with \(U_i'\).
On the indicated supported subspaces only one orientation of each designated entry occurs in each test.
Conjugating the transpose minor polynomial gives two nonzero polynomials in the same oriented variables.
Their product is nonzero somewhere on the independent infinite sets.
This justifies the choice on the actual sets without requiring large available values.

With these entries fixed, scale the selected coefficients of each list in its regular rows.
The leading rows test precisely the noises used to define the preceding subspace, and the within-border rows are injective on that subspace.
The same polynomial product argument as in the [two orientations of the pivot test](Yin_C_F0602_v1.md#pairing) gives full column and row rank on all three lists at once.
Consequently the two constrained spaces project onto any one or two regular sites, since a whole list remains after those sites are omitted.
The infinite product argument gives lines at all variable positions on \(C\setminus V\) and a nonzero block diagonal family satisfying the variable equations there with symmetric part of rank at most \(4qt\).
Empty lists are allowed when the within-border matrix alone has full rank.

Collect the sets \(V\) obtained from all surviving identically singular choices at the prescribed data.
If the collection is empty there is no contribution.
If \(P\ne\varnothing\) and no three members are disjoint, the union of a maximal disjoint subcollection meets every member and has size at most \(2|P|\).
The conditional probability of these singular choices is at most \(2|P|^2/m\), since a designated first neighbor must hit this fixed union.
Otherwise use three disjoint members or, for \(P=\varnothing\), the result on the whole core directly.
The [overlap argument](Yin_C_F0602_v1.md#overlap) gives lines at every core variable position and a single nonzero complex block diagonal family \(S=\operatorname{diag}_{l\in C}S_l\) satisfying the variable equations on the full core, with
\[
       K=S M_C+M_C^{\mathsf T}S^{\mathsf T},\qquad
                         \operatorname{rank}K\le6qt .                    \tag{10}
\]
Indeed any deleted union of up to three of these sets costs at most six neighbors per vertex and color, so the colors are connected and nonbipartite on the overlaps.
The [small-rank comparison](Yin_C_F0601_v1.md#gradient) applies since \(t=o(m)\).
Normalize at one site common to the three regular sets.
Restoring the rows and columns on a deleted set costs at most \(2qt\) in rank.
The matrix \(K\) is constant on the core lines.
The collection, the family and \(K\) may all be fixed at the prescribed data before the actual crossing groups are disclosed.
The three chosen members can use different crossings since all overlap comparisons concern only the prescribed core.

By the [comparison with the drift](Yin_C_F0605_v1.md#family), for small enough \(\eta_c\) this last case has even \(q\), even \(f_0=\dim\ker D\), and every \(S_l\) and \(S_l^{-1}\) bounded uniformly after normalization.
Here is the size check for that argument.
Normalize first to Hilbert–Schmidt norm one at one site.
The products \(S_lB_j\) agree up to phases in each color by reflection on the lines and even walks, and each has a transpose sign by an odd walk.
This bounds the site norms above and away from zero by the full noise image span.
By (9) and (10),
\[
            \sum_{l\in C_0}\|K_{ll}\|_{\rm HS}
             \le\sqrt{\operatorname{rank}K}\,\|K_{C_0 C_0}\|_{\rm HS}
             =O(\sqrt{tm})=o(m).
\]
The first inequality pairs with a block diagonal contraction and bounds the trace norm by rank and Hilbert–Schmidt norm.
Renormalize at a minimizing site in \(C_0\).
Any limit as \(m\rightarrow\infty\) and \(\eta_c\downarrow0\) satisfies (4) and is invertible by the [zero-defect kernel argument](Yin_C_F0598_v1.md#uniqueness).
This excludes odd \(q\), forces even rank of \(D\), and gives a uniform inverse bound there by compactness.
All inverse bounds follow since \(\sum_j(S_l B_j)(S_l B_j)^*\) is independent of \(l\) and \(\sum_j B_jB_j^*\) is positive definite.

<a id="selection"></a>
## Choosing neighbors whose columns can be corrected

Use the full core as the regular sites and \(Z\) as the border.
Write \(F^\circ,G^\circ\) for the crossing blocks in the regular rows and the border rows, respectively, using the residuals as defaults everywhere.
Fix the matrix
\[
                R=\begin{pmatrix} K\\ G^\circ\\ (S F^\circ)^{\mathsf T}\end{pmatrix},
                 \qquad \operatorname{rank}R\le8qt .                   \tag{11}
\]
Let \(E\subseteq C\) consist of all endpoints occurring in the crossing groups.
A slot with endpoint \(v\) is usable if no other slot has endpoint \(v\) and the \(q\) columns of \(R\) at \(v\) lie in the span of its columns on \(C\setminus E\).
In particular any prescribed coordinates at usable endpoints can be corrected to lie in \(\ker R\) by using only coordinates outside \(E\).
This allows many other slots to intersect one another or a column basis.

For any \(r\) prescribed slots of one group, where \(1\le r\le8\), the conditional probability that none is usable is at most
\[
                  r!\left(\frac{C_1 t\log n}{m-D_*\log n}\right)^r .     \tag{12}
\]
To prove this, fix all other slots, including the rest of the same group.
The \(r\) slots are a uniform ordered sample without replacement from the remaining sites for that group.
Start with \(E'\) the set of endpoints already exposed and choose a basis of the columns on \(C\setminus E'\) using at most \(8qt\) sites.
If none of the remaining slots is usable, at least one must hit \(E'\) or this basis.
Otherwise they are distinct, none coincides with any exposed slot, and the basis remains entirely outside \(E\), making all of them usable.
Expose such a hit and repeat with the enlarged \(E'\) and a new basis.
This proves the existence of an order of the \(r\) slots in which each hits the corresponding set.
For each fixed order the conditional chance at every step is bounded by the displayed ratio, since \(|E'|\le g D_*t\log n\).
Taking the union over orders proves (12).

Require the designated first neighbor for every \(i\in P\) to be usable.
In every high-count group require at least one usable neighbor among its first eight, which exist for all large \(n\).
The conditional cost of failure, by (12), is at most
\[
             C_2\left(\frac{|P|t\log n}{n}
                     + t\left(\frac{t\log n}{n}\right)^8\right).          \tag{13}
\]
Choose one usable slot per \(i\in Z,\ j\in\mathcal J_i\) accordingly and write \(v(i,j)\) for its endpoint.
Their set, used as \(P_0\) on the full core, has at most \(a_*\) neighbors per site and color by the same distance bound as for the lists.
In particular the affine hypotheses hold for this pivot set.

All conditional estimates have counted surviving identities by larger events at given data.
For (12) the matrix in (11) is fixed by considering the entire finite collection of possible ordered groups yielding surviving identities.
We impose no conditioning on whether the realized choice belongs to that collection.
All bounds with the groups random can thus be summed over the disjoint prescribed classes and integrated over the advance data.
Equivalently one can bound the finite counts pointwise using any suitable family at those data.
Combining (13) with the costs of coincident designated neighbors and the case of no three disjoint members gives a total at most
\[
     C_3 n^{-9/20}\log n\,\mathbb E[\mathbf1_{\mathcal D}|P|]
       + C_3 n^{11/20}(n^{-9/20}\log n)^8=O(e_n+n^{-2})                \tag{14}
\]
by (7), \(t\le n^{11/20}\) and \(|P|\le t\).

<a id="parity"></a>
## Two parity tests with the same border

It remains to exclude an identity for any surviving choice with these usable slots.
Write \(F,G\) for the actual crossing blocks.
Fix the crossing values so that every chosen scalar differs from its default and the pivot rank tests on \(P_0\) both hold.
Indeed, scaling the chosen coefficients in the regular rows tests all noise colors at \(P_1\) and all but \(j_i\) at \(i\in A\).
The remaining subspace supported on \(A\) in \(\bigoplus_{i\in A}U_i\) is tested injectively by \(H_{AA}\) as above.
The transpose test uses \(U_i'\) and \(H_{AA}^{\mathsf T}\).
The nonzero minor product argument applies after removing one value from each chosen infinite set.

The identity extends to the full core lines by separate polynomial restriction.
The [affine result](Yin_C_F0601_v1.md#statement) with the [larger border](#border) applies using its second alternative by (10), since \(6qt<m^{2/3}\) for large \(n\).
Thus the generic nullity on the core variables is one and, by uniqueness, our same \(S\) gives
\[
 x^{\mathsf T}K x'+x^{\mathsf T} S F y'+(x')^{\mathsf T} S F y=0
                       \quad\text{if }Gx+Hy=Gx'+Hy'=0.                  \tag{15}
\]
The [alternating form on the core](Yin_C_F0605_v1.md#core) now gives odd \(f=\dim\ker H\).
Indeed \(X=\{x:Gx\in\operatorname{im}H\}\) has dimension \(qm-f\) by the row rank test.
Taking \(x=0\) in (15) gives \(S F(\ker H)\subseteq X^\perp\), with equality by column rank and invertibility of \(S\).
Choose a linear lift \(y(x)\) with \(Gx+Hy(x)=0\).
The form \((x',x)\mapsto (x')^{\mathsf T}S(M_C x+F y(x))\) on \(X\) is alternating by (15).
Its kernel over the function field of the core variables is the projection of the full kernel, because a residual in \(S F(\ker H)\) can be cancelled by changing \(y(x)\) in \(\ker H\).
This projection is injective by the column rank test.
The form thus has nullity one, so \(qm-f\) is odd.
Since \(q\) is even, \(f\) is odd.

For the second test, let \(c_{ij}\ne0\) be the difference of the chosen scalar in \(G\) from its default at \(v(i,j)\), with conjugate difference in \(F\).
For arbitrary \(u=(u_{ij})_{i\in Z,j\in\mathcal J_i}\), \(u_{ij}\in\mathbb C^q\), prescribe the regular coordinates \(x_{v(i,j)}=u_{ij}/c_{ij}\), setting all others on \(E\) to zero.
By usability choose a linear correction supported on \(C\setminus E\) to obtain \(Rx=0\).
The chosen endpoints each occur once among all crossing slots.
Thus \(Kx=0\) and the default contributions vanish, leaving
\[
        Gx=L u,\qquad x^{\mathsf T} S F y=u^{\mathsf T} J y,\qquad
 (Lu)_i=\sum_{j\in\mathcal J_i} B_j u_{ij},\quad
 (Jy)_{ij}=\frac{\overline{c_{ij}}}{c_{ij}} S_{v(i,j)} B_j y_i .
\]
These are the two maps of the [border equations](Yin_C_F0605_v1.md#equations).
In particular (15) implies
\[
          u^{\mathsf T}J y'+(u')^{\mathsf T}J y=0
                     \quad\text{if }L u+Hy=L u'+Hy'=0.                 \tag{16}
\]

Apply the [second parity argument](Yin_C_F0605_v1.md#parity) with \(A\) as the set missing one tested color and with (6).
For clarity, write \(L^{(i)},J^{(i)}\) for the site maps.
At \(i\in P_1\), choose a matrix \(T_i\) with \(q\) columns so that \(L^{(i)}T_i\) and \(T_i^{\mathsf T}J^{(i)}\) are invertible, possible by the full image and zero common kernel tests.
At \(i\in A\), choose \(T_i\) with \(f_0\) columns such that
\[
                 \begin{pmatrix}
                 D & L^{(i)}T_i\\ T_i^{\mathsf T}J^{(i)} & 0
                 \end{pmatrix}                                         \tag{17}
\]
is invertible.
For the quotient map \(\pi:\mathbb C^q\rightarrow\mathbb C^q/\operatorname{im}D\), the map \(\pi L^{(i)}\) is onto since \(\ker D^{\mathsf T}\cap U_i'=0\).
Also \(J^{(i)}\) is injective on \(\ker D\) since \(\ker D\cap U_i=0\).
The two determinant polynomials for \(\pi L^{(i)}T_i\) and \(T_i^{\mathsf T}J^{(i)}|_{\ker D}\) can therefore be made nonzero simultaneously, as can those at \(P_1\).
In the kernel of (17), applying \(\pi\) to the first row then kills the second coordinate and leaves the first in \(\ker D\), where the second row is injective.
The inverses in (17) admit a uniform bound by compactness of the phases and the bounded site matrices with bounded inverses, taking finitely many local choices of \(T_i\).
This includes \(f_0=0\) with empty added rows and columns.

Put \(T=\bigoplus_i T_i\), with even domain dimension \(d'=q|P_1|+f_0|A|\).
The square map
\[
                       (y,z)\mapsto(Hy+LTz,\ T^{\mathsf T}Jy)
\]
is invertible for sufficiently small fixed \(\eta\) in (6).
In its kernel the second equation first forces \(y_{P_1}=0\).
The equations on \(A\) have the matrix of the direct sum of (17) with drift block changed to \(H_{AA}\).
The perturbation has norm at most \(\eta\), less than the reciprocal of the uniform inverse bound, giving \(y_A=z_A=0\).
Then \(z_{P_1}=0\) by the first equation.
The choices are consistent since the core bounds were obtained from (9) independently of \(\eta\) and use only \(t\le n^{11/20}\).

On \(Hy+LTz=0\), use \(a'=T^{\mathsf T}Jy\) as arbitrary coordinates of dimension \(d'\).
Writing \(z=M a'\), equation (16) with \(u=Tz\) says \(M\) is alternating.
Its nullity is \(f\), since \(z=0\) leaves precisely \(Hy=0\).
The even dimension and even rank give even \(f\), a contradiction.
This proves the bound for a single strict block by (14) and the graph and matrix estimates.
The finite union over blocks and \(\theta\le\theta_n+2n^{-2}\) prove (1).

<a id="sharp"></a>
## Sharpness, including a single color

The first Borel–Cantelli lemma gives sufficiency of (3) from (1), including the untruncated diagonal condition since it implies the truncated one.
We prove necessity with independent sizes, so divergence of the singularity series gives infinitely many failures almost surely.
Put
\[
        p'_n=\max(p_n,\log n/(2n)),\qquad \theta'_n=n(1-p'_n)^{n-1}.
\]
Then \(\theta'_n\) is the minimum of \(\theta_n\) and a quantity asymptotic to \(\sqrt n\).
In particular \(w_n=\min(1,\theta_n^2/n)\) is comparable to \((\theta'_n)^2/n\) for large \(n\).
Indices with \(p'_n>1/2\) contribute convergent series to (3).
On unused sizes take bounded continuous centered unit-variance raw upper laws and zero diagonals.

First suppose \(\sum_n\theta_n^2/n=\infty\), equivalently \(\sum_n w_n=\infty\).
There is a direct two-color example with a one-size lower bound of order \(w_n\) for \(p'_n\le1/2\).
Use
\[
        Q(x_1,x_2)=
          \begin{pmatrix}0&x_1&x_2\\ x_1&-1&0\\x_2&0&-1\end{pmatrix}.
\]
Its free Schur complement \(s_1^2+s_2^2\) is bounded below by \((\sqrt2-1)^2\) by the [two-creation-operator calculation](Yin_C_F0376_v12.md#original).
Indeed the column of the two left creations has lower norm \(\sqrt2\), and the column of their adjoints has norm at most one by orthogonality of the creation ranges.
Use zero diagonals and independent raw upper entries \(\chi U/\sqrt{p'_n}\), where \(\chi\) is Bernoulli of parameter \(p'_n\) and \(U\) is independently uniform on \([-\sqrt3,\sqrt3]\).
These entries are centered of variance one and satisfy (L-off), since their normalized magnitudes are at most \(\sqrt{3/(np'_n)}\rightarrow0\).
The number of sites isolated in both colors has mean \(\mu=(\theta'_n)^2/n\) and second moment at most \(\mu+4\mu^2\) by the two shared edge tests for a pair of sites.
The chance of at least one such site is at least \(\mu/(1+4\mu)\) by Cauchy–Schwarz.
If \(i\) is isolated in both colors then \((e_i,0,0)\) lies in the kernel of \(Q(W)\).

For one color take \(Q(x)=x-3\), boundedly invertible at the standard semicircle.
Keep zero diagonals and put
\[
             \alpha_n=\frac1{20}\left(1+\sum_{l=2}^n w_l\right)^{-1/2}.
\]
Then \(\alpha_n\rightarrow0\) while \(\sum_n\alpha_n w_n=\infty\) by comparison with the increments of the square root.
At each upper position independently use the following law for the normalized entry on the retained sizes \(p'_n\le1/2\).
\[
 \begin{array}{c|c}
   \text{value or conditional law} & \text{probability}\\ \hline
   U\sqrt{(1-9\alpha_n)/(np'_n)} & p'_n\\
   \text{fair sign times }3 & \alpha_n/n\\
   0 & r_n=1-p'_n-\alpha_n/n
 \end{array}
\]
The mean is zero, the second moment is \(1/n\), and the normalized atomless part is uniformly small.
The contribution of the large atoms to the raw second moment is \(9\alpha_n\rightarrow0\), verifying (L-off).
An isolated pair joined by an entry of magnitude three gives an eigenvalue three.
The count of such unordered pairs has mean
\[
             \mu=\binom n2(\alpha_n/n)r_n^{2(n-2)}
                      \asymp \alpha_n w_n .
\]
Indeed \(1-p'_n\ge1/2\) and \((1-\alpha_n/(n(1-p'_n)))^{2(n-2)}\) stays bounded away from zero.
Two distinct pairs sharing a vertex are incompatible.
For disjoint pairs joint probability is the product times \(r_n^{-4}=O(1)\), since four zero tests are shared.
The second moment is at most \(\mu+C\mu^2\), giving a divergent series of failure probabilities.
This construction accounts for the quadratic term even when the allowed diagonal moments vanish identically.

Finally suppose \(\sum_n\theta_n^2/n<\infty\) but \(\sum_n\theta_n u_n=\infty\).
Then \(\theta_n=o(\sqrt n)\), so \(p'_n=p_n\) eventually.
Use \(Q(x)=x-3\) and the preceding Bernoulli times uniform upper law, with independent normalized diagonal entries equal to a fair sign times three with probability \(u_n/9\) and zero otherwise for large \(n\).
The diagonals are centered, their total normalized second moment is \(nu_n\), and \(\Delta_n=u_n/9\).
The count of isolated sites with diagonal equal to positive three has mean \(\mu=\theta_n u_n/18\) and second moment at most \(\mu+2\mu^2\) when \(p'_n\le1/2\).
Thus the failure probabilities dominate \(\mu/(1+2\mu)\) and have divergent sum.
This is the [marked isolation example](Yin_C_F0606_v1.md#consequences) with centering and the prescribed diagonal rate.

For bounded average raw diagonal second moments take \(u_n=1/n\), since \(\sum_{j,i}\mathbb E|W_{j,ii}|^2=n^{-1}\sum_{j,i}\mathbb E|\zeta_{j,ii}|^2\).
For zero diagonals take \(u_n=0\).
At the displayed logarithmic window \(np_n^2\rightarrow0\) and \(\theta_n\sim(\log n)^{-c}\).
The two summands in (2) therefore have thresholds \(c>1\) and \(2c>1\), respectively.

## Current assessment

[Selected decision](#decision-series-reviewed)

## Assessment history

### Decision series-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:36 |
| status | open |
| reason | Conditioning on the core and its crossing counts yields two terms for the universal threshold. The proof including the sharpness examples awaits independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [The critical series](#statement) | One-size estimate, sharp criteria for prescribed diagonal rates, the bounded raw moment and zero-diagonal windows, and weak convergence on eventual exactness. |
| argument | [Size of the border](#argument) | Whole proof including both universal criteria and the two terms in the general series. |
| support | [The core](#graph) | Conditional distributions of its attachments and graph exceptions. |
| support | [Graph estimates](#graph-tests) | Uniform rank, partitions, expansion, and deletions. |
| support | [Trimming the border](#trim) | The drift on most border sites and the expected count of sites requiring low-degree pivots. |
| support | [Common family](#regular) | Obtaining one block diagonal family independently of the actual crossing groups. |
| support | [Usable neighbors](#selection) | Correcting coordinates outside the attachment endpoints. |
| support | [Parity](#parity) | Two parity tests for the same border with drift approximation on the selected sites. |
| support | [Lower bounds](#sharp) | Isolated sites in two colors, a large edge in one color, and a centered diagonal at a single isolated site. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independent entries within each size and the averaged off-diagonal condition. |
| support | [bounded free inverse tier](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Eventual exactness for every coupling in the bounded free tier. |
| support | [one-size bound](Yin_C_F0606_v1.md#statement) | Earlier varying bound and assumptions. |
| dependency | [planar theorem](Yin_C_F0592_v1.md#statement) | Limit on exact events under (L-off) and diagonal truncation. |
| dependency | [affine result](Yin_C_F0601_v1.md#statement) | Affine singularity criterion with a small border and pivot set. |
| dependency | [infinite product argument](Yin_C_F0602_v1.md#statement) | Infinite sets of possible entries with a fixed border. |
| dependency | [first count](Yin_C_F0601_v1.md#first) | Allowing a larger sublinear number of border rows. |
| dependency | [small-rank comparison](Yin_C_F0601_v1.md#gradient) | Rank estimate after omitting the pivot neighbors. |
| dependency | [count of varying slopes](Yin_C_F0602_v1.md#argument) | Bounds on the number of varying slopes with the larger border. |
| dependency | [strict flag](Yin_C_F0385_v15.md#blocks) | Reduction to strict diagonal factors. |
| dependency | [component sampling](Yin_C_F0603_v1.md#argument) | Separating mass at the lower bound and conditioning on the cells. |
| dependency | [bounded free exclusion](Yin_C_F0598_v1.md#domain) | Odd order excludes a signed alternating family at small drift error. |
| dependency | [conditional identity test](Yin_C_F0606_v1.md#argument) | Potential values sampled before disclosing the masks. |
| dependency | [monomial decomposition](Yin_C_F0600_v1.md#marginals) | Representation giving almost sure equivalence with a product identity. |
| dependency | [low-degree calculation](Yin_C_F0603_v1.md#low) | Uniform binomial bound for any fixed number of deleted neighbor sites. |
| dependency | [partition, small-set and rank estimates](Yin_C_F0603_v1.md#graphs) | Small-set density, part sizes and the rank test. |
| dependency | [unbordered test](Yin_C_F0600_v1.md#argument) | Deletion allowance for a product of infinite sets. |
| dependency | [two-sample count](Yin_C_F0598_v1.md#sampling-rank) | Interpolation and probability after a fixed per-vertex deletion budget. |
| dependency | [graph properties and cut test](Yin_C_F0598_v1.md#graph) | Expansion consequences on the large core and overlaps. |
| dependency | [large core subset bound](Yin_C_F0606_v1.md#bounds) | Finding a large core subset with a bounded Hilbert–Schmidt norm after normalization. |
| dependency | [unbordered product criterion](Yin_C_F0600_v1.md#statement) | Excluding singularity when the whole graph is regular. |
| dependency | [missing-color injectivity test](Yin_C_F0605_v1.md#argument) | Drift on the common kernels of all but one noise. |
| dependency | [strict expansion](Yin_C_F0424_v1.md#pairs) | Noise image span and kernels on the regular sites. |
| dependency | [two orientations of the pivot test](Yin_C_F0602_v1.md#pairing) | Simultaneous two-sided pivot rank by separate polynomial restriction. |
| dependency | [overlap argument](Yin_C_F0602_v1.md#overlap) | Comparing and gluing families from three choices of designated neighbors. |
| dependency | [comparison with the drift](Yin_C_F0605_v1.md#family) | Even order and drift rank, uniform boundedness after normalization. |
| dependency | [zero-defect kernel argument](Yin_C_F0598_v1.md#uniqueness) | Invertibility of a nonzero limiting family. |
| dependency | [alternating form on the core](Yin_C_F0605_v1.md#core) | Nullity parity of the alternating form on the projected kernel. |
| dependency | [border equations](Yin_C_F0605_v1.md#equations) | Two maps from the crossing on the corrected columns. |
| dependency | [second parity argument](Yin_C_F0605_v1.md#parity) | Parity of the restricted form after adding coordinates. |
| dependency | [two-creation-operator calculation](Yin_C_F0376_v12.md#original) | Free lower bound in the two-color example. |
| dependency | [marked isolation example](Yin_C_F0606_v1.md#consequences) | Isolation lower example with the current diagonal rate. |

### Decision series-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-26T20:46 |
| status | proved |
| reason | The independent review verifies the larger border, counting and conditioning on the core, the two parity tests on the same border, and both terms of the sharp universal series including one-color lower examples. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [The critical series](#statement) | One-size estimate, sharp criteria for prescribed diagonal rates, the bounded raw moment and zero-diagonal windows, and weak convergence on eventual exactness. |
| argument | [Size of the border](#argument) | Whole proof including both universal criteria and the two terms in the general series. |
| support | [The core](#graph) | Conditional distributions of its attachments and graph exceptions. |
| support | [Graph estimates](#graph-tests) | Uniform rank, partitions, expansion, and deletions. |
| support | [Trimming the border](#trim) | The drift on most border sites and the expected count of sites requiring low-degree pivots. |
| support | [Common family](#regular) | Obtaining one block diagonal family independently of the actual crossing groups. |
| support | [Usable neighbors](#selection) | Correcting coordinates outside the attachment endpoints. |
| support | [Parity](#parity) | Two parity tests for the same border with drift approximation on the selected sites. |
| support | [Lower bounds](#sharp) | Isolated sites in two colors, a large edge in one color, and a centered diagonal at a single isolated site. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independent entries within each size and the averaged off-diagonal condition. |
| support | [bounded free inverse tier](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Eventual exactness for every coupling in the bounded free tier. |
| support | [one-size bound](Yin_C_F0606_v1.md#statement) | Earlier varying bound and assumptions. |
| dependency | [planar theorem](Yin_C_F0592_v1.md#statement) | Limit on exact events under (L-off) and diagonal truncation. |
| dependency | [affine result](Yin_C_F0601_v1.md#statement) | Affine singularity criterion with a small border and pivot set. |
| dependency | [infinite product argument](Yin_C_F0602_v1.md#statement) | Infinite sets of possible entries with a fixed border. |
| dependency | [first count](Yin_C_F0601_v1.md#first) | Allowing a larger sublinear number of border rows. |
| dependency | [small-rank comparison](Yin_C_F0601_v1.md#gradient) | Rank estimate after omitting the pivot neighbors. |
| dependency | [count of varying slopes](Yin_C_F0602_v1.md#argument) | Bounds on the number of varying slopes with the larger border. |
| dependency | [strict flag](Yin_C_F0385_v15.md#blocks) | Reduction to strict diagonal factors. |
| dependency | [component sampling](Yin_C_F0603_v1.md#argument) | Separating mass at the lower bound and conditioning on the cells. |
| dependency | [bounded free exclusion](Yin_C_F0598_v1.md#domain) | Odd order excludes a signed alternating family at small drift error. |
| dependency | [conditional identity test](Yin_C_F0606_v1.md#argument) | Potential values sampled before disclosing the masks. |
| dependency | [monomial decomposition](Yin_C_F0600_v1.md#marginals) | Representation giving almost sure equivalence with a product identity. |
| dependency | [low-degree calculation](Yin_C_F0603_v1.md#low) | Uniform binomial bound for any fixed number of deleted neighbor sites. |
| dependency | [partition, small-set and rank estimates](Yin_C_F0603_v1.md#graphs) | Small-set density, part sizes and the rank test. |
| dependency | [unbordered test](Yin_C_F0600_v1.md#argument) | Deletion allowance for a product of infinite sets. |
| dependency | [two-sample count](Yin_C_F0598_v1.md#sampling-rank) | Interpolation and probability after a fixed per-vertex deletion budget. |
| dependency | [graph properties and cut test](Yin_C_F0598_v1.md#graph) | Expansion consequences on the large core and overlaps. |
| dependency | [large core subset bound](Yin_C_F0606_v1.md#bounds) | Finding a large core subset with a bounded Hilbert–Schmidt norm after normalization. |
| dependency | [unbordered product criterion](Yin_C_F0600_v1.md#statement) | Excluding singularity when the whole graph is regular. |
| dependency | [missing-color injectivity test](Yin_C_F0605_v1.md#argument) | Drift on the common kernels of all but one noise. |
| dependency | [strict expansion](Yin_C_F0424_v1.md#pairs) | Noise image span and kernels on the regular sites. |
| dependency | [two orientations of the pivot test](Yin_C_F0602_v1.md#pairing) | Simultaneous two-sided pivot rank by separate polynomial restriction. |
| dependency | [overlap argument](Yin_C_F0602_v1.md#overlap) | Comparing and gluing families from three choices of designated neighbors. |
| dependency | [comparison with the drift](Yin_C_F0605_v1.md#family) | Even order and drift rank, uniform boundedness after normalization. |
| dependency | [zero-defect kernel argument](Yin_C_F0598_v1.md#uniqueness) | Invertibility of a nonzero limiting family. |
| dependency | [alternating form on the core](Yin_C_F0605_v1.md#core) | Nullity parity of the alternating form on the projected kernel. |
| dependency | [border equations](Yin_C_F0605_v1.md#equations) | Two maps from the crossing on the corrected columns. |
| dependency | [second parity argument](Yin_C_F0605_v1.md#parity) | Parity of the restricted form after adding coordinates. |
| dependency | [two-creation-operator calculation](Yin_C_F0376_v12.md#original) | Free lower bound in the two-color example. |
| dependency | [marked isolation example](Yin_C_F0606_v1.md#consequences) | Isolation lower example with the current diagonal rate. |
| review | [Independent review](../audits/reviews/Yin_R_F0669_v1.md#finding) | Independent review of the sharp atomless series with prescribed diagonal rates and its two logarithmic thresholds. |
