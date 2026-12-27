---
author: Yin
---
# A rank bound by reduced words and complex kernels on matching graphs

On 27 December 2026 UTC a delegated strategy researcher for Yin derived the path estimates and the characteristic-two test below.
I checked the estimates and the application to the prescribed types.
This is a test of the original rank question in [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions), using a single matrix on one set of edges.

## Statement

For [A0001](../tasks/Yin_T_A0001_v1.md#contract) it would suffice to find one nonzero vector in the kernel of (1) on a torsion-free group passing the finite word test (3).
The test requires that the right side of (3) be strictly below one, so a nonzero kernel would have dimension strictly between zero and one.
The test uses the group basis in the regular representation.
It allows coefficients at individual darts of a finite graph to be chosen after the entire graph and group are known.

A difficulty with starting from positive characteristic is already visible for the [matching groups of C44](../claims/Yin_C_A0044_v1.md#decision-prescribed-finite-quotient).
On one side alone there are integral matrices of the form (1) with a genuine nonzero kernel vector over the group ring modulo two.
The complex construction with the strict bound on the spectral radius in (2) fails on the occurrence graph with probability tending to one.
Even after collecting labels, a complex kernel supported on the given edges would have to place a fixed fraction of its squared norm on repeated labels.
At the logarithmic scale this would require polynomially many distinct repeated labels close to one another.
For a specific choice of the integral columns a lift of the prescribed binary vector on the collected edge set is impossible.

This tests a different use of the incidence data from [S9](../strategies/Yin_S_A0009.md#route) and the [two strict systems in C396](../claims/Yin_C_A0396_v1.md#matrix-spaces-and-classes).
There is no second factor whose coefficients have to solve a prescribed product table.
The same positive map as in C396 for isometric columns gives a bound for one group-ring matrix.
On the graph, no subdivision of a letter into classes on which the proposed amplitudes agree is needed.
The exclusion below uses actual paths with a common initial segment and a bound on the edge count of small sets.
More precisely, we prove the following results with the setups and quantifiers in the indicated sections.

* The regular nullity in (3) is bounded by the squared norms of sums over words with equal endpoints, with an exponential bound below half the marked girth in the strict case.
* On a finite graph (6) bounds the mass of any solution using counts of pairs of paths.
  Under (7)–(9) the estimates (10)–(11) force concentration and local growth on exceptional labels.
  The random matching estimates (12)–(13) apply under logarithmic girth conditioning with the specified growth restriction.
* On the [torsion-free examples](#a-test-on-actual-torsion-free-groups-in-characteristic-two-and-zero) the fixed integral matrix in (14) has a nonzero binary kernel on collected labels.
  The complex exclusions on original and collected edges have different scopes, as specified there.

## Argument

### A finite word test for the original rank

Let \(T\) have \(q\) letters with a fixed-point-free involution \(t\mapsto\bar t\), and let \(T_+\) contain one from each pair.
Use nonzero finite-dimensional complex Hilbert spaces \(E_t=E_{\bar t}\), a common finite-dimensional space \(H\), injective maps \(U_t:E_t\rightarrow H\) and any left inverses \(V_t\).
For a discrete group \(G\) choose \(g_t\in G\) with \(g_{\bar t}=g_t^{-1}\).
Use left convolution and sum the canonical group trace on matrix diagonals.
Consider
\[
  D x=\sum_{t\in T_+}
       (U_t\otimes I+U_{\bar t}\otimes\lambda_{g_t})x_t,
   \qquad x_t\in E_t\bar\otimes\ell^2(G).
   \tag{1}
\]
On all signed letters put \(C_{tu}=V_tU_u\) for \(t\ne u\) and \(C_{tt}=0\).
Define a positive linear map on tuples of matrices by
\[
  (\mathcal P F)_{\bar t}=\sum_{u\ne t}C_{tu} F_u C_{tu}^*,
  \qquad M_m=\sum_t\operatorname{Tr}_{E_t}\big((\mathcal P^m I)_t\big).
  \tag{2}
\]
Here \(I\) in the tuple space has identity entries.
Write \(\nu(D)\) for kernel dimension.
For \(m\ge1\) one has
\[
 \nu(D)\le \sum_{a,b\in T}\sum_{h\in G}
       \left\|\sum_{\substack{t_0=a,\ t_m=b\\ g_{\bar t_m}\cdots g_{\bar t_1}=h}}
       C_{\bar t_m,t_{m-1}}\cdots C_{\bar t_1,t_0}\right\|_{\rm HS}^2.
 \tag{3}
\]
In particular the right side equals \(M_m\) if no nonempty reduced word of length at most \(2m\) represents the identity.
The marked girth is the least length of a nonempty reduced word representing the identity, with value infinity if there is none.
If \(\rho(\mathcal P)<1\) then \(M_m\le A\theta^m\) for any \(\rho(\mathcal P)<\theta<1\), with \(A\) independent of \(m\).

Indeed form \(z\) on the doubled list by \(z_t=x_t,\ z_{\bar t}=(I\otimes\lambda_{g_t})x_t\) for \(t\in T_+\).
This is an isometry up to the factor \(\sqrt2\).
The unitary involution \(J\) given by \((Jz)_{\bar t}=(I\otimes\lambda_{g_t})z_t\) fixes this list.
On \(\ker D\), applying \(V_t\) to the zero sum gives \(z=-Cz\), with group coordinates implicit.
Consequently \(L=-JC\) fixes the doubled kernel.
If \(\pi\) projects onto the doubled image of this kernel, then
\[
       \pi=L^m\pi L^{m*}\le L^m L^{m*}.
       \tag{4}
\]
Its summed group trace is \(\nu(D)\) by the isometry.
Expanding the trace of the upper bound in the group basis gives (3).
Nonzero summands follow reduced words since \(C_{tt}=0\).
When those words are distinct at fixed ends, the sum of the individual squared norms is exactly \(M_m\) by (2).
The last estimate follows from finite-dimensional matrix powers.

The torsion-free hypothesis is essential to the proposed counterexample.
For \(q\ge4\), take scalar \(E_t\), the \(q\) unit vectors of a regular simplex centered at zero in dimension \(q-1\), and \(V_t=U_t^*\).
Then \(\rho(\mathcal P)=1/(q-1)\) since the off-diagonal inner products are \(-1/(q-1)\).
The only relation is their sum, so the doubled kernel has equal entries invariant under every \(g_t\).
Its dimension in the normalization of (1) is the reciprocal of the order of the generated subgroup, taken as zero when the subgroup is infinite.
Indeed invariant functions are constant on each right coset, and projecting the vector at the identity onto them gives the normalized indicator of the subgroup when it is finite.
Finite groups with arbitrarily large marked girth exist by completing each positive generator's partial left translation within a free group ball to a permutation of that ball, using the inverse permutation for the inverse generator.
Every reduced word up to the radius acts correctly on the center.
Thus even the strict test (3) and a nonzero kernel can coexist in finite groups.
Here a nontrivial torsion-free generated subgroup makes the kernel zero.

### Graphs and a bound from two paths

On a finite nonempty set \(X\) of \(n\) vertices let the letter \(t\) act by a partially defined injection \(x\mapsto x\cdot t\), with reverse given by \(\bar t\).
Write \(X_t\) for its domain.
The oriented edges are the darts \((x,t)\) for \(x\in X_t\).
Pairing a dart with its reverse gives one unoriented edge, counted with multiplicity.
Seek a nonzero list \(z_{x,t}\in E_t\) satisfying
\[
  z_{x\cdot t,\bar t}=z_{x,t},
       \qquad \sum_{t:x\in X_t} U_t z_{x,t}=0 \quad (x\in X).
  \tag{5}
\]
If \(\ell(x\cdot t)=g_t\ell(x)\) for labels \(\ell(x)\in G\), sum each signed component over equal labels, extending by zero at missing darts.
Reversal bijects the contributing darts at the two ends and the vertex equations add.
Any nonzero collected list therefore supplies a kernel in (1).
The converse holds on the graph of any prescribed finite set of actual directed group edges closed under reversal, for kernel vectors supported on those edges.
This last graph uses the actual group elements as vertices.

For a reduced word \(w\) let \(N_w\) count the starts at which all its successive steps are defined.
Set
\[
  B_s(X)=\left(\sum_{|w|=s\ {\rm reduced}}(N_w/n)^2\right)^{1/2},
  \qquad \|z\|_p^p=\sum_{(x,t)}\|z_{x,t}\|^p .
\]
Then every solution of (5) satisfies
\[
 \frac{\|z\|_1^2}{n}
 \le \left(M_m+\sum_{j=1}^m M_{m-j}M_j B_{2j}(X)\right)\|z\|_2^2
       \qquad(m\ge1).
 \tag{6}
\]

To prove this, restrict \(C\) at each vertex to its present letters and take \(J\) to reverse darts.
The same calculation fixes \(z\) under \(L=-JC\).
Starting at \((x,t)\), follow a reduced word \(w=u_1\cdots u_m\) with \(u_1\ne t\).
The corresponding matrix in \(L^m\), apart from a sign, is
\[
    A_t(w)=C_{u_m,\bar u_{m-1}}\cdots C_{u_2,\bar u_1} C_{u_1,t}.
\]
For \(m=1\) use the last factor alone and for the empty word use \(I_{E_t}\).
Let \(R_m(x,t)\) be the sum of the Hilbert–Schmidt norms of these matrices over the indicated readable words.
The triangle inequality on all terminal darts gives
\[
  \|z\|_1\le \sum_{(x,t)}R_m(x,t)\|z_{x,t}\|
                     \le\|R_m\|_2\|z\|_2 .
\]
Over the full alphabet, summing \(\|A_t(w)\|_{\rm HS}^2\) over all admissible \(t,w\) of length \(m\) gives \(M_m\).

In \(\|R_m\|_2^2\) equal words contribute at most \(nM_m\).
For distinct words write them as \(hu,hv\) with longest common prefix \(h\) and suffixes of length \(j>0\).
For fixed initial \(t,h\) let \(s\) be the current dart letter after \(h\), taking \(s=t\) for the empty prefix.
The product of norms is bounded by
\[
 \|A_t(h)\|_{\rm HS}^2\|A_s(u)\|_{\rm HS}\|A_s(v)\|_{\rm HS}.
\]
The word \(u^{-1}v\) is reduced since the suffixes begin differently.
The number of possible starts \(x\) is at most \(N_{u^{-1}v}\), by the injective map sending \(x\) to the end of the first path.
The word of length \(2j\) determines the two suffixes.
Thus Cauchy–Schwarz bounds the sum of the last two norms times the start counts by \(M_j n B_{2j}(X)\).
Summing the first squared norm over \(t,h\) gives \(M_{m-j}\), proving (6).

### Small sets and repeated labels

Assume \(\rho(\mathcal P)<1\).
There are constants \(K\ge1\) and \(0<c<1\) determined by the matrices with the following property.
For any solution of (5) there are vertex weights \(a_x\) such that
\[
  K^{-1}\sum_t\|z_{x,t}\|^2\le a_x\le\sum_t\|z_{x,t}\|^2,\qquad
  a:=\sum_x a_x\le c\sum_{\{x,y\}\ {\rm edge}}\min(a_x,a_y).
  \tag{7}
\]
Indeed put \(F=\sum_{m\ge0}\mathcal P^m I\), take \(I\le F\le K I\) and fix \(0<\sigma<1\) with \(\mathcal P F=F-I\le\sigma F\).
Write \(b_{x,t}=\|F_t^{-1/2}z_{x,t}\|^2\) and \(a_x=\sum_t b_{x,t}\).
The block row with entries \(F_{\bar t}^{-1/2}C_{tu}F_u^{1/2}\) has squared norm at most \(\sigma\) by (2).
For the edge from \(x\) to \(y=x\cdot t\), applying \(V_t\) to (5) and using this row gives
\[
 b_{y,\bar t}\le \sigma(a_x-b_{x,t}).
\]
The two dart weights are comparable within a factor \(K\) by reversal.
Hence their sum is at most \(c a_x\) with \(c=(1+(\sigma^{-1}-1)/(1+K))^{-1}\), and also at most \(c a_y\).
Sum over edges to obtain (7).

Fix \(1<\beta<1/c\) and \(0<\eta<1\).
Suppose outside a set \(D_0\) of vertices every set of size at most \(\eta n\) spans at most \(\beta\) times its size in edges.
For \(S\) of that size its internal edge count is then at most \(\beta |S|+q|S\cap D_0|\).
For larger \(S\) use \(q|S|/2\).
Integrate these bounds on \(S=\{x:a_x>u\}\) over \(u\ge0\), observing that \(|S|>\eta n\) implies \(u<a/(\eta n)\).
By (7) and \(\min(a_x,b)\le\sqrt{a_x b}\),
\[
 (1-c\beta)a\le cq\sum_{x\in D_0}a_x
                +\frac{cq}{2}\sqrt{\frac{a}{\eta n}}\,\|z\|_1 .
 \tag{8}
\]

Consider a sequence with \(n\rightarrow\infty\), fixed matrices and fixed \(\eta,\beta\).
Assume
\[
 \rho(\mathcal P)\,
   \limsup_{j\to\infty}
       \big(\limsup_{n\to\infty} B_{2j}(X)\big)^{1/j}<1 .
 \tag{9}
\]
For \(\rho(\mathcal P)=0\), (6) alone forces zero by nilpotence for large \(m\), since at least one of \(j,m-j\) is at least \(m/2\).
Otherwise take a slightly larger \(\theta<1\) preserving the strict inequality.
The factor in parentheses in (6) has limit superior in \(n\) bounded by a constant times
\(\theta^m(1+\sum_{j=1}^m\limsup_n B_{2j}(X))\), tending to zero.
Thus the second term on the right of (8) is \(o(a)\), uniformly in the solution.
For all large \(n\),
\[
       \sum_{x\in D_0,t}\|z_{x,t}\|^2\ge
          \kappa\|z\|_2^2,\qquad
       \kappa=\frac{1-c\beta}{2cqK}>0.
 \tag{10}
\]
In particular with \(D_0=\varnothing\) all solutions vanish.
The same reasoning is uniform on compact families of fixed dimensions with a common upper bound on the spectral radii strictly satisfying (9).
Indeed \(F=(I-\mathcal P)^{-1}I\) in the sense of the inverse linear map varies continuously.
The power bound is uniform by the matrix resolvent on the circle of radius \(\theta\) chosen above the common upper bound.

Now start with \(D_0=\varnothing\) and identify vertices having the same group label, merging identical darts.
Suppose the number of vertices involved in identifications is \(o(n)\).
The new graph is immersed because the letter operation is left multiplication by \(g_t\) on group elements.
Its order is \(n-o(n)\).
For each fixed word the normalized count of starts changes by \(o(1)\), since outside a fixed-radius neighborhood of those vertices the graph is unchanged and degrees are bounded.
Condition (9) persists.
Take \(D_0\) on this graph to be the group elements with at least two preimages.
Every set avoiding \(D_0\) lifts with its internal edges to the original graph, so (8) and (10) apply to all solutions on the collected graph.
These solutions need not have lifted to solutions before identification.

Suppose the marked girth of the group is greater than \(2m\).
For a nonzero solution on the collected graph once (10) holds, (4) and (10) imply
\[
 \sup_{x\in D_0}
       |\{y\in D_0: yx^{-1}\text{ has word length at most }2m\}|
         \ \ge\ \kappa/M_m .
 \tag{11}
\]
In fact the solution extended by zero belongs to the doubled kernel.
With \(E\) the site projection onto \(D_0\) on every signed coordinate, (10) gives \(\|E\pi E\|=\|E\pi\|^2\ge\kappa\).
The positive operator \(L^m L^{m*}\) in (4) has propagation at most \(2m\) and the trace of each site diagonal block is \(M_m\).
By positivity every block has norm at most \(M_m\), using Cauchy–Schwarz for the positive form on two site vectors.
After restriction to \(D_0\) the largest possible number of nonzero blocks in any row or column is bounded by the left side in (11).
The norm bound by this number times \(M_m\) follows by Cauchy–Schwarz on each row followed by summation over columns.
This proves (11), with \(M_m=0\) already giving zero kernel.
If the girth is at least \(b\log n\) for fixed \(b>0\), take \(m=\lfloor b(\log n)/3\rfloor\).
The required number of distinct repeated labels is then at least a constant times \(n^{(b/3)\log(1/\theta)}\).

### Random matchings

Here is a setting in which the graph conditions can be tested before choosing amplitudes.
Prescribe the sets of outgoing letters at the vertices with limiting type frequencies and \(|X_t|=|X_{\bar t}|\ge p_*n\) for a fixed \(p_*>0\).
Choose independent uniform bijections of each inverse pair of pools, with reverse steps given by their inverses.
Allow conditioning on girth at least \(l_n\ge3\) whenever the event is nonempty and \(q^{l_n+1}=o(n)\).
Take \(q\ge2\).
Write
\[
 p_t=\lim |X_t|/n,\qquad h_{tu}=\lim |X_t\cap X_u|/|X_t|,
 \qquad W_{tu}=\mathbf1_{u\ne\bar t}\,h_{\bar t,u}^2 .
 \tag{12}
\]
For any fixed \(\beta>1\), some \(\eta>0\) gives the small-set bound with no exceptions with probability tending to one.
For every fixed \(s\ge1\),
\[
            B_s(X)^2\ \longrightarrow\
             (p_t^2)_t^{\mathsf T} W^{s-1}\mathbf1
             \quad\text{in probability}.
 \tag{13}
\]
In particular if \(\rho(\mathcal P)<1\) and \(\rho(\mathcal P)\rho(W)<1\), (5) has no nonzero solution with probability tending to one.
The statement holds simultaneously on compact families as above with the two strict bounds uniform.
For this probabilistic assertion it suffices to choose one large \(m\) in (6) using the limiting values in (13), then apply (13) at the finitely many lengths through \(2m\) to make the second term in (8) smaller than half its left side.
The same finite choice suffices for (10) after identifying \(o(n)\) vertex occurrences in probability.
In fact (6) on the collected graph gives \(\|z\|_1/(\sqrt n\|z\|_2)\rightarrow0\) in probability uniformly over nonzero solutions, taking the supremum over an empty family as zero.
For any prescribed tolerance choose \(m\) to make the limiting upper bound smaller than that tolerance before taking \(n\) large.

For the proof use the switch in [C44](../claims/Yin_C_A0044_v1.md#girth-conditioning-and-bounded-patterns).
After \(r\) distinct feasible prescriptions, the conditional probability of an additional specified match in a pool of size \(N\) with fresh endpoints in that pool is at most
\[
                 1/(N-r-O(q^{l_n+1}))
\]
when the denominator is positive.
Indeed switch it with any unprescribed edge of the same pool outside the distance \(l_n\) neighborhoods of its endpoints.
A short cycle using one new edge would violate the distance restriction.
One using both would either violate that restriction or join the old endpoints of a removed edge by a path shorter than \(l_n-1\).
The switched tuple and specified match determine the original tuple and the switch.
Without conditioning the bound follows directly.

For a fixed set of \(h\) vertices there are at most \(qh^2\) possible internal matches.
For \(r=\lceil\beta h\rceil\) and \(h\le\eta n\) the probability of some such set with \(r\) internal edges is bounded by
\[
     \binom nh\binom{qh^2}{r}
                   (2/(p_*n))^r
          \le [C(h/n)^{\beta-1}]^h
\]
for sufficiently small \(\eta\).
This uses the switch successively on distinct prescriptions, discarding incompatible choices.
After decreasing \(\eta\), the sum tends to zero by splitting at \(\sqrt n\).

For boundedly many exposures the same probability upper bound is \((1+o(1))/N\).
The conditional law of the next partner is consequently within \(o(1)\) of uniform on its pool in total variation, by summing the positive excesses.
Follow a fixed reduced word from a uniform vertex, stopping on failure.
A fresh match hits a previously visited vertex with probability \(o(1)\), and away from these hits reduction prevents reusing the arrival dart.
Thus the probability of success tends to \(p_{u_1}\prod_{i=1}^{s-1}h_{\bar u_i,u_{i+1}}\) for a word \(u_1\cdots u_s\).
Following the same word from two independent uniform starts gives the square of this limit by the same exposure argument.
This proves convergence of each normalized count by its variance and then (13).

The exclusion can be global even when every individual vertex equation has a nonzero solution.
For example divide \(q=36\) letters into twelve triples and take the three unit vectors of a centered equilateral triangle for each triple, in mutually orthogonal planes.
Any inverse pairing works with adjoint left inverses since the row sums in (2) are \(1/2\).
Use equally frequent types consisting of a full triple and one letter from each of two other distinct triples.
Every vertex has the relation on its full triple.
Conditional on one given letter, either other letter of its triple occurs with probability \(3/5\), and each of the 33 outside letters with probability \((4-6/5)/33\), by symmetry and the type size.
Thus the row sums of \(W\) are \(2(3/5)^2+(4-6/5)^2/33<1\).
The graph assertion applies even without girth conditioning.
In contrast, for the regular simplex with every letter present at every vertex, \(\rho(W)=q-1\) and \(\rho(\mathcal P)\rho(W)=1\).
The constant dart assignment survives on every such graph.

### A test on actual torsion-free groups in characteristic two and zero

Use the trivial prescribed quotient in [C44](../claims/Yin_C_A0044_v1.md#matching-within-the-prescribed-color-classes) and its small logarithmic girth constant.
The graph and group inputs here are the [reviewed matching construction](../claims/Yin_C_A0044_v1.md#decision-prescribed-finite-quotient), [C40 on the individual labels](../claims/Yin_C_A0040_v1.md#distinct-labels-away-from-the-roots) and the [type counts in C46](../claims/Yin_C_A0046_v1.md#isolated-edges-and-their-bipartite-graphs).
For the additional assertion of logarithmic marked girth use the [filling estimate in L54](../ledger/Yin_L_A0054_v1.md#the-geometric-input-and-its-application-to-the-planted-laws), applying [MD26, Proposition 4.4](../literature/pdf/MD26.pdf#page=15) to the shortest nonempty cyclically reduced relation.
This last input is used at the level of its statement and applicability, without a new proof audit.

The first side has \(v=16513\) ordinary letters given by the points of the projective plane of order 128 and three extra letters with distinct ordinary inverses.
The total is \(q=16516=2d\).
Each first-side vertex carries a line of \(k=129\) ordinary letters and either zero or two extras.
The three possible pairs each have frequency \(p/2\) conditional on any line, with \(p=129/16513\), by [the type specification in Ope26f, Section 2.1](../literature/pdf/Ope26f.pdf#page=4).
All signed marginals are \(p=k/v\).
Conditional on an ordinary letter, another ordinary letter occurs with probability \(1/k\), and any given extra occurs with probability at most \(3p/2\).
The reverse conditional probability for one ordinary and one extra is identical by the equal marginals.
Give the three ordinary inverses of extras weight five and all other letters weight one in a vector \(f\).
For a row \(t\) of (12) with \(\bar t\) ordinary,
\[
   (Wf)_t\le (v-1+12)/k^2+3(3p/2)^2<1.
\]
If \(\bar t\) is extra,
\[
   (Wf)_t\le(v+12)(3p/2)^2+2<5=f_t .
\]
Thus \(\rho(W)<1\) by the weighted supremum norm.
The admissible girth constants of C44 give \(q^{l_n+1}=o(n)\).

On the connected first side use the inverses of the forward root path labels for \(\ell(x)\) and the inverse of the rose letter for \(g_t\), so that the required multiplication is on the left.
With probability tending to one the groups are torsion-free and all but \(o(n)\) vertex occurrences have unique labels.
The conclusions below concern these realizations with the additional events of the preceding section.

Take \(E_t=\mathbb C\), \(H=\mathbb C^{d+1}\) and select any \(d+1\) distinct lines \(L_i\).
Prescribe integral columns \(U_t\) by their parities
\[
  (U_t)_i\equiv
  \begin{cases}
     \mathbf1_{t\notin L_i} &\text{for ordinary }t,\\
     0 &\text{for extra }t
  \end{cases}
   \pmod 2 .
 \tag{14}
\]
For every vertex line, the number of its points outside \(L_i\) is either zero or 128.
Consequently the list of ones solves (5) modulo two.
The summing argument following (5) is purely algebraic and gives a nonzero vector over the actual group ring in characteristic two, since at a vertex with unique label its outgoing entries survive.
This is a matrix kernel, with no assertion of a one-sided inverse.

There exist fixed choices of integral columns in (14) with \(\rho(\mathcal P)<1\) in characteristic zero.
To see this take real orthonormal rows in \(\mathbb R^q\) consisting of the normalized constant row and the normalized sine and cosine pairs at frequencies \(1,\ldots,d/2\) on the cyclic set of order \(q\).
Orthogonality follows by summing the roots of unity and the squared column norms are all \((d+1)/q\).
After scaling the columns to unit norm the matrix \(U\) satisfies \(UU^*=(q/(d+1))I\).
For the adjoint left inverses the row sums in (2) are \(q/(d+1)-1<1\).
Approximate a large common multiple of these columns by integer entries of the prescribed parities with errors at most one.
Using \(V_t=(U_t^*U_t)^{-1}U_t^*\), the blocks \(C_{tu}\) are invariant under a common rescaling of the columns and continuous near the initial system.
This proves the strict bound after rounding with a sufficiently large multiple.

One may further require that every \(d+1\) columns be independent.
Before rounding, an invertible complex change of rows replaces the real trigonometric rows by the consecutive powers from \(-d/2\) through \(d/2\) of the distinct \(q\)-th roots of unity.
After scaling columns these give Vandermonde matrices on every \(d+1\) positions.
There are only finitely many minors to keep nonzero in the approximation.

For any fixed strict system, the logarithmic marked girth would make a nonzero complex kernel of (1) a counterexample to A0001 on every sufficiently large good realization.
Yet with probability tending to one even arbitrary complex dart values cannot solve (5) nontrivially on the original occurrence graph.
The latter exclusion holds uniformly over compact strict families of the indicated kind, regardless of (14).
A nonzero solution on the **collected** edge set must satisfy (10) and (11), with \(D_0\) the repeated labels.
The distinction matters because a zero vertex sum after collection permits nonzero sums at the original vertices with that label.

Already (6) excludes integral lifts of the binary vector on the collected edge set with a common bound on the absolute values, for any fixed strict choice in (14).
Indeed at \(n-o(n)\) singleton occurrences the outgoing dart entries have to be odd, so their absolute values sum to at least \(n-o(n)\).
A uniform bound gives squared norm \(O(n)\), contradicting the uniform estimate following (13).

For the choice preserving every indicated minor, the restriction on the collected edge set excludes a lift of this binary vector **without any coefficient bound**.
At each vertex with a nonzero incident value at least \(d+2=8260\) incident letters have nonzero values by (5).
A label with just one preimage carries at most 131 letters, so all values there vanish.
In fact each active vertex must have at least 64 preimages.
The induced support with its nonzero edges has minimum degree at least \(d+2\).
If the marked girth exceeds \(2m\), every active vertex has at least
\[
           1+(d+2)\sum_{j=0}^{m-1}(d+1)^j
\]
active vertices within word distance \(m\), including itself, by following reduced paths with distinct endpoints.
Moreover if \(S\) is the active vertex set, then its preimage \(P\) in the original graph has size \(o(n)\).
Every active edge lifts to at least one edge within \(P\), and distinct edges require distinct lifts.
The small-set bound gives \((d+2)|S|/2\le\beta |P|\) for any fixed \(\beta>1\) on the corresponding high-probability event.
Thus even for a different nonzero solution on these edges the average number of preimages per active label would have to be at least \(4130/\beta\).

These estimates give a test of the construction.
For the collected graph (11) requires a cluster of repeated labels as well as solutions to the equations at them and their neighbors.
A bound on the total number of repeated labels of order \(o(n)\) alone does not give the needed local exclusion at the asserted scale.
A different graph law could also escape (9) through many common readable paths, but would still have to give a torsion-free group, a nonzero collected vector and the strict upper bound in (3).
The simplex example shows why many common paths and large marked girth alone would not ensure torsion-freeness.
The argument has no exclusion for arbitrary square summable kernels off the specified edges and does not decide the original question.

## Current assessment

[Selected decision](#decision-reviewed-path-concentration)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:07 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nullity test and concentration bounds through (11), conditioned random matchings, binary kernel and restrictions on complex solutions in the stated graph laws. |
| argument | [Argument](#argument) | All derivations including distinct endpoints, two paths, small-set bounds, conditioning, local concentration, the application and the integral approximation. |
| dependency | [C44](Yin_C_A0044_v1.md#decision-prescribed-finite-quotient) | Girth-conditioned law for the trivial quotient, matching switch, connectedness and torsion-free realizations. |
| dependency | [C40](Yin_C_A0040_v1.md#decision-matching-connectivity) | All but a vanishing fraction of first-side vertices have unique group labels. |
| dependency | [C46](Yin_C_A0046_v1.md#decision-forced-letter-ratios) | Conditional type counts for ordinary letters and extra letters. |
| dependency | [L54](../ledger/Yin_L_A0054_v1.md#the-geometric-input-and-its-application-to-the-planted-laws) | Marked systole from the reduced filling bound in MD26 on the original law, used at statement and application depth. |
| dependency | [Ope26f](../literature/pdf/Ope26f.pdf#page=4) | Section 2.1, the signed alphabet, first-side degrees and exact type frequencies. |
| support | [C396](Yin_C_A0396_v1.md#matrix-spaces-and-classes) | Earlier positive map for systems of isometries, for comparison. |

### Decision reviewed-path-concentration

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:13 |
| status | proved |
| reason | I accept the proof. Counting the two suffixes gives concentration on the actual repeated labels, whereas the vanishing conclusion before collection applies to the occurrence graph. The prescribed binary kernel cannot be lifted on the indicated edges for the simultaneous minor choice. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Nullity test and concentration bounds through (11), conditioned random matchings, binary kernel and restrictions on complex solutions in the stated graph laws. |
| argument | [Argument](#argument) | All derivations including distinct endpoints, two paths, small-set bounds, conditioning, local concentration, the application and the integral approximation. |
| dependency | [C44](Yin_C_A0044_v1.md#decision-prescribed-finite-quotient) | Girth-conditioned law for the trivial quotient, matching switch, connectedness and torsion-free realizations. |
| dependency | [C40](Yin_C_A0040_v1.md#decision-matching-connectivity) | All but a vanishing fraction of first-side vertices have unique group labels. |
| dependency | [C46](Yin_C_A0046_v1.md#decision-forced-letter-ratios) | Conditional type counts for ordinary letters and extra letters. |
| dependency | [L54](../ledger/Yin_L_A0054_v1.md#the-geometric-input-and-its-application-to-the-planted-laws) | Marked systole from the reduced filling bound in MD26 on the original law, used at statement and application depth. |
| dependency | [Ope26f](../literature/pdf/Ope26f.pdf#page=4) | Section 2.1, the signed alphabet, first-side degrees and exact type frequencies. |
| dependency | [MD26](../literature/pdf/MD26.pdf#page=15) | Proposition 4.4 for reduced cone pictures, via L54 under the original matching law at statement and application depth. |
| support | [C396](Yin_C_A0396_v1.md#matrix-spaces-and-classes) | Earlier positive map for systems of isometries, for comparison. |
| review | [R2074](../audits/reviews/Yin_R_A2074_v1.md#finding) | Independent review through (14), all uses of the matching law, marked girth at the stated scope, and the distinction between the two edge sets. |
