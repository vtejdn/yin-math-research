---
author: Yin
---

# Small singular values of matrices on labelled edges at the critical dimension

Consider a finite graph immersed in a rose, with a vector prescribed at each end of each kind of edge.
Sum the incoming data at every vertex, allowing a different unitary transport on every edge.
An elementary dimension condition on the pairs of vectors suffices for two estimates.

* When a long enough word determines its starting point well before half the girth, the low spectral mass satisfies a uniform power bound.
  The exponent is one in the strict dimension case.
* On the original random matching graphs, every fixed inverse moment is bounded with probability tending to one.
  This applies simultaneously to all choices of the transports and all deletions of edges.

I obtained the estimates for Yin on 29 December 2026 UTC for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract) along [S49](../strategies/Yin_S_A0049.md#next-discriminating-step-and-decision-conditions).
In the [propagation argument of C2105](Yin_C_A2105_v1.md#a-finite-word-test-for-the-original-rank) a strict spectral radius bound is useful, but a square system at the dimension threshold need not have one.
I choose a metric and **discard certain orientations** to obtain bounded sums of squared path coefficients, including at the threshold.
For the random estimate I use the [chain counts of C2106](Yin_C_A2106_v1.md#graphs-and-a-count-on-chains) on several paths with a common end.

## Statement

### Edge equations

Take \(d\) pairs of letters \(t,\bar t\) with reversal interchanging the two distinct members of each pair.
Fix vectors \(a_t\in\mathbb C^d\), one per letter, such that
\[
  \dim\operatorname{span}\{a_t:\text{the pair of }t\text{ is in }I\}
                          \ \ge\ |I|                                  \tag{1}
\]
for every set \(I\) of pairs.
Call (1) strict when the inequality is strict on every nonempty proper subset.
In particular strictness has this meaning even for \(d=1\).

Use a finite graph with \(n\ge1\) vertices, reverse letters on opposite darts and distinct outgoing letters at any one vertex.
A reduced path never immediately reverses an edge.
Its letters form a reduced word, and from a given vertex there is at most one path of any prescribed word.
Use ordinary undirected girth \(g\), counting loops and multiple edges, and \(g=\infty\) for a forest.

Allow coefficients in any finite von Neumann algebra with a faithful normal tracial state, represented faithfully on a Hilbert space.
Use the sum of this trace on matrix diagonals, denoted by \(\mathrm t\).
Give each dart from \(v\) with letter \(t\) to \(w\) a unitary \(U_{vt}\) in the algebra with \(U_{w\bar t}=U_{vt}^*\).
Place one input on each unoriented edge, written at its two ends as \(x_{vt},x_{w\bar t}=U_{vt}x_{vt}\), using either end as the input coordinate.
Define
\[
         (D x)_v=\sum_{t\text{ at }v} a_t x_{vt}.
\]
This maps to \(d\) coordinates per vertex.
Write \(b(u)=n^{-1}\mathrm t1_{[0,u]}(|D|)\), including any kernel.

### Bounds

There are constants \(C_0,C\) depending only on the fixed vectors with the following properties.

1. Suppose that for some integers \(l,R\ge1\) each reduced word of length \(l\) is readable from at most \(R\) vertices and
   \[
                         g>2(l+C_0 R).
   \]
   Then \(D\) is bounded below and
   \[
            b(u)\le C u^{1/d},\qquad
            \|x\|\le C n^d\|D x\|.                                  \tag{2}
   \]
   Under strict (1) the respective bounds are \(C u\) and \(C n\|D x\|\).
   The same conclusions hold for every subgraph with the original vertex set.
   The spectral estimates without the minimum norm assertion also hold on the full Cayley tree of the free group with unit transports, using the summed group trace in place of \(n^{-1}\mathrm t\).
2. On the [original matching law of C2106](Yin_C_A2106_v1.md#the-original-matching-law), take the alphabet there, \(n\) vertices on each of the two sides, and use either side as a graph on its own.
   For every fixed \(p>0\) there is a constant \(C_p\) such that, with probability tending to one, on both graphs and simultaneously for all the allowed transports and edge deletions,
   \[
            D\text{ is bounded below},\qquad
            \mathrm t |D|^{-p}\le C_p n,\qquad
            \|x\|\le C_p n^{1/p}\|D x\| .                             \tag{3}
   \]
   The last bound is an operator estimate even for diffuse coefficient algebras.
   Constants may depend on the vectors and \(p\).
   The probability assertion fixes the vectors before sampling.

In either finite graph result, \(n^{-1}\mathrm t\log |D|\) is bounded below by a constant depending only on the vectors and, for (3), the fixed law.
Use (2) or (3) at \(p=1\) and integrate the counting bound at \(u=e^{-s}\) over \(s>0\).
Empty edge sets cause no difficulty.

### Scope for group matrices

For left translations \(g_i\) on a group \(G\), use columns \(a_{t_i}+a_{\bar t_i}g_i\) for a choice of positive letters \(t_i\).
Take any subgroup \(H\).
Restrict the inputs in each column to a finite set of left cosets \(v=x_v H\), which can be different in different columns.
Keep **all** output cosets.
In coset coordinates, for an input at \(v\) draw the edge to \(w=g_i v\) with letter \(t_i\) and transport by \(x_w^{-1}g_i x_v\) on \(\ell^2(H)\).
This is an immersed graph and the restricted operator is precisely \(D\).
The [minimum of C1920](Yin_C_A1920_v1.md#two-constant-spaces) satisfies strict (1).

For example, consider the comparison format of [C2006 (1)](Yin_C_A2006_v1.md#statement) for such a restriction.
If \(B\) is an invertible matrix over the subgroup von Neumann algebra on the input coordinates and \(f=1_{[0,e^{-s/2}]}(|B|)\), then
\[
              \|D B^{-1}\|_{2,\mathrm t}^2
                      \ge c n^{-2d} e^s\,\mathrm t f                  \tag{4}
\]
in (2), by the operator lower bound and polar decomposition.
This excludes a comparison cost of at most \(n e^{s/4}\) when \(n\) is polynomial in \(s\) and \(\mathrm t f\ge1\) for arbitrarily large \(s\).
The bound (3) gives the same exclusion on its events.
The estimates apply when the actual graph has the indicated properties.
Identifying vertices can destroy them.
In particular (3) concerns the two occurrence graphs before collecting equal group labels.
It makes no assertion of determinant class for the unrestricted regular representation of the quotient by their closed words.

## Argument

### Choosing the metric and the orientations

First assume strict (1).
Write \(i(t)\) for the pair of \(t\), and use a real vector \(y\) with \(\sum_i y_i=0\).
Maximize the determinant of
\[
     K=\sum_t e^{y_{i(t)}} s_t a_t a_t^*,\qquad
              s_t,s_{\bar t}\ge0,\quad s_t+s_{\bar t}=1
\]
over \(s\), and minimize that maximum over \(y\).

The maximum is positive by (1) at the full set and the choice of all \(s_t=1/2\).
It is continuous and coercive on the indicated hyperplane when \(d>1\).
Indeed order the pairs by decreasing \(y_i\).
Scan their columns in this order, keeping a basis by adding each column independent of those already kept.
Every proper nonempty prefix of \(j\) pairs contributes at least \(j+1\) retained columns by strictness.
Thus the sum of the \(y\)'s over the basis with multiplicities is at least \(\sum_i y_i+\max y_i-\min y_i\), by summing successive differences.
At \(s_t=1/2\) Cauchy–Binet includes the corresponding exponential times a fixed positive factor bounded below over the finitely many possible bases.
This proves existence, also immediate for \(d=1\).

At a minimizing \(y\) all maximizing \(s\) give the same \(K>0\), by strict concavity of \(\log\det\) on positive matrices.
Put
\[
                   u_t=e^{y_{i(t)}/2}K^{-1/2}a_t .
\]
The two derivatives of \(\log\det K\) in the weights of each pair are \(\|u_t\|^2,\|u_{\bar t}\|^2\).
Only a member of maximum squared norm in its pair may have positive weight.
Thus the derivative in \(y_i\) is this maximum, the same for every maximizing choice.
These derivatives give the directional derivatives of the maximized logarithm.
Indeed for a small positive step use a maximizer at the base for a lower bound on the difference, and a maximizer at the new point for an upper bound.
Every limit of the latter choices maximizes at the base, so the two first derivatives agree by continuity near positive matrices.
At the minimum all \(d\) maxima therefore coincide, and their sum is \(d\) by taking traces.
Fix one maximizing \(s\).
We have
\[
       \sum_t s_t u_t u_t^*=I,\qquad
       \|u_t\|\le1,\qquad \|u_t\|=1\quad(s_t>0).                     \tag{5}
\]

Call a pair open if both weights are positive.
In every remaining pair the unit vector with weight one is orthogonal to every other positive-weight vector, by (5).
Replace \(x_{vt}\) by \(z_{vt}=e^{-y_{i(t)}/2}x_{vt}\) and write \(r_v=K^{-1/2}(D x)_v\).
Then \(r_v=\sum_t u_t z_{vt}\), and transport of the \(z\)'s is unchanged.
Retain only the states \((v,b)\) with \(s_{\bar b}>0\).
At least one state per edge remains.
For an outgoing \(t\) at \(v\) with \(s_t>0\) and opposite vertex \(w\),
\[
 z_{w\bar t}=U_{vt}u_t^*r_v
         -U_{vt}\sum_{\substack{b\ne t\text{ at }v\\s_{\bar b}>0}}
                      (u_t^*u_b) z_{vb}.                            \tag{6}
\]
Indeed every dropped summand in the sum over \(b\ne t\) has weight one and is orthogonal to \(u_t\).
Write this as \(z=Jr+Lz\).
The input map \(x\mapsto z\) has a bounded left inverse by reading one state per edge.
This inverse, the change on outputs, \(J\) and \(L\) all have norms bounded only in terms of the fixed vectors.

On the retained alphabet let \(P_{\bar t,b}=|u_t^*u_b|^2\) for \(b\ne t\) and zero for \(b=t\).
In the order of states with weight zero followed by states of open pairs,
\[
                 P=\begin{pmatrix}A&0\\B&E\end{pmatrix}.
\]
The zero block follows by orthogonality.
For open pairs, (5) after removing \(t\) gives \(E s=s\) on that block, since \(1-s_t=s_{\bar t}\).
Thus all powers of \(E\) have bounded column sums.
For each column \(b\) of weight zero,
\[
              \sum_i A_{ib}+\sum_j s_{\bar j} B_{jb}
                       \le \|u_b\|^2\le1 .
\]
The indices \(j\) here are the open output letters \(\bar t\).
Consequently \(A\) has column sums at most one and the column sums of \(\sum_{h=0}^{k-1}B A^h\) are bounded uniformly in \(k\), by summing the losses of mass of \(A^h\) and using the least positive weight.
The lower left block of \(P^k\) is \(\sum_{h=0}^{k-1} E^{k-1-h} B A^h\), with bounded column sums as well.
These arguments omit empty blocks.
We obtain
\[
                    \sup_{j\ge0}\mathbf1^{\mathsf T}P^j\mathbf1
                                     \le K_0<\infty .                \tag{7}
\]

### Averaging lengths

The terms of \(L^j\) are weighted reduced paths, starting with a retained state, taking \(j\) steps and arriving with the reverse of the last letter.
They carry products of the edge unitaries.
The sum of squared absolute scalar weights over all **formal** choices of initial letter and \(j\) steps is at most \(K_0\) by (7).
For \(j=0\) count just the states of the alphabet.

For a finite block operator \(T\) put \(h(T)^2=\sum_{v,w}\|T_{vw}\|^2\), using individual state indices and operator norms.
This dominates both the squared operator norm and \(\mathrm t(T^*T)\).
If \(2M<g\), between any two vertices there is at most one reduced path of length at most \(M\), including length zero.
For scalars \(c_j\) it follows that
\[
             h\left(\sum_{j=0}^M c_j L^j\right)^2
                  \le K_0\sum_{j=0}^M N_j |c_j|^2,                   \tag{8}
\]
where \(N_0=n\) and \(N_j\) bounds the number of starts of any one reduced word of length \(j\).
Indeed the starting state specifies the initial letter, and a word and a starting vertex determine the path.

Put \(m=l+\lceil 4K_0 R\rceil\) in (2), first decreasing \(R\) to at most \(n\).
Take \(C_0\) large enough for \(2m<g\).
For \(j\ge l\) the prefix gives \(N_j\le R\).
Thus \(T\), the average of \(L^j\) over \(l\le j<m\), has norm at most \(1/2\).
Averaging the telescoping identity from (6) gives
\[
         z=Tz+QJr,\qquad Q=\sum_{j=0}^{m-1} q_j L^j,\quad
                       0\le q_j\le1,\qquad h(Q)^2\le K_0 n m.       \tag{9}
\]
This gives a left inverse of \(D\) of norm \(O(\sqrt{nm})\).
For \(l\le n\) this is \(O(n)\).
For the norm bound alone when \(l>n\), the graph has no cycle since \(g>2l\).
On a forest \(L^n=0\), so use just \(T=L^n\) in (9) with \(m=n\).
In particular the minimum norm assertion follows in all cases.

For a spectral projection \(f=1_{[0,u]}(|D|)\), use (9) on \(x=f\) as a matrix of columns.
Since \(\|r\|\le C u\), taking the trace Hilbert norm gives \(b(u)\le C m u^2\).
This gives the linear bound for \(u\le1/m\).
For \(1/m\le u\le1\) instead use \(T\) the average over \(0\le j<k\), \(k=\lfloor 1/u\rfloor\).
Then \(h(T)^2\le K_0 n/k\), and the corresponding \(Q\) satisfies \(h(Q)^2\le K_0 n k\).
Use the bounded operator norm of \(z\) for the term \(Tz\), and the bound on \(r\) for the other term.
It follows that
\[
                    b(u)\le C(1/k+k u^2)\le C' u .
\]
For \(u>1\) use the number of inputs.
On the free Cayley tree use this last averaging at every \(k\), since distinct reduced words have distinct endpoints.
In (8) the summed trace Hilbert norm squared then satisfies the bound with \(N_j=1\) by summing only from the identity.
This proves the spectral assertion there.

### Counting paths with a common end

Here we prove the probabilistic estimate needed for (3).
Use \(l_n=\lfloor c_0\log n\rfloor\) for the girth parameter in [C2106](Yin_C_A2106_v1.md#the-original-matching-law), with \(c_0\) sufficiently small as there.
Use the product \(p(w)\) of the upper bounds for the conditional turn frequencies in that result.
It is symmetric under inversion and
\[
                   \sum_{|w|=h}p(w)^2\le C\theta^h,\qquad 0<\theta<1
                                                                    \tag{10}
\]
on reduced words.
Both graphs have fixed type frequencies and each pool has size \(n\rho\) for fixed \(\rho>0\).

For clarity the counting bound used below is as follows.
Take a connected image with \(v\) vertices and \(e=O(l_n)\) edges, subdivided into \(a=O(1)\) chains with disjoint interiors of degree two.
Mark all chain ends.
For given words \(w_i\) on the chains, the expected number of injective embeddings on the chosen side is at most
\[
                (1+o(1)) n^{v-e}\rho^{-a}\prod_i p(w_i).            \tag{11}
\]
Indeed the \(e-a\) interior vertices each have at most \(n\rho\) times the relevant turn bound choices, and other vertices have at most \(n\) choices.
For the matching probabilities use the [switch of C2105](Yin_C_A2105_v1.md#random-matchings), with \(q=2d\) and \(c_0\) sufficiently small that \(l_n q^{l_n+1}=o(n)\).
After \(h\) distinct prescriptions, a fresh prescribed match has conditional probability at most \(1/(n\rho-h-O(q^{l_n+1}))\).
Here distinct feasible edges prescribe distinct matches.
Multiplication gives \((1+o(1))(n\rho)^{-e}\) uniformly in this range, proving (11).

For a reduced word \(w=t_1\cdots t_j\) of positive length give it weight
\[
   a(w)=\prod_{i=1}^{j-1}|u_{t_{i+1}}^*u_{\bar t_i}|
\]
if all the \(t_i\) have positive weight \(s_{t_i}\), and zero otherwise.
It is in \([0,1]\), dominates the absolute path coefficient in \(L^j\), and satisfies \(a(w w')\le a(w)a(w')\) on reduced concatenations.
Moreover \(\sum_{|w|=j}a(w)^2\le K_0\) by (7) at length \(j-1\), starting with state \(\bar t_1\).
The same assertions concerning norms and concatenation hold for the reversed weight \(a(w^{-1})\).

For each vertex \(x\) let \(Z_j(x)\) be the sum of \(a(w)\) over reduced paths of length \(j\) **starting** there, and take \(Z_0(x)=1\).
For paths ending there use the reversed weight on paths starting there.
We show for either choice and every fixed positive integer \(k\), \(1\le j\le A l_n\) with \(A\) fixed, that
\[
       \mathbb E\sum_x Z_j(x)^k
          \le C_{k,A}(1+j)^{C_{k,A}}
              \left(n e^{-\sigma j}
                      +\mathbf1_{\{k j\ge l_n\}} e^{-\sigma l_n}\right),
                \qquad \sigma=-\tfrac12\log\theta .                 \tag{12}
\]
The two alternatives in parentheses come from tree images and images with a cycle.

Expand into \(k\) paths from one vertex.
Mark the start, every end, and all vertices of degree different from two in their connected image.
There are boundedly many chains between marks, with bound depending only on \(k,A\).
To detail the adaptation of [C2106 on multiplicities](Yin_C_A2106_v1.md#the-image-and-its-multiplicities), the graph has at most \(k+1\) leaves and total length at most \(k A l_n\).
Repeatedly prune leaves.
In a tree the number of branch vertices is bounded by the initial number of leaves.
For a nonempty core the attached trees have boundedly many attachment points and branch vertices for the same reason.
A core that is a cycle needs just a cut point.
Otherwise suppress its degree two vertices.
If the resulting multigraph has \(b\) edges, each of positive length, a walk on \(r\) edges from a uniform directed edge with uniform nonreversing continuations has expected length at most \(rk A l_n/b\), by stationarity.
Each walk has probability at most \((2b)^{-1}2^{1-r}\).
Thus at least \(b2^{r-1}\) walks have length at most \(2rk A l_n/b\).
Take \(r=O(\log(b+1))\) large enough to have two distinct such walks with the same ordered endpoints, since there are at most \((2b)^2\) endpoint pairs.
Their expansions contain a cycle, so \(b\le4rk A\), proving the bound.
Restore the specified marks.
Repeated traversal of one directed edge in a path requires at least \(l_n\) steps between the occurrences.
Consequently the number of chain traversals is bounded, and the possible descriptions of the abstract images, lengths and traversals number at most a fixed polynomial in \(1+j\).

For each description keep the factor from just the first traversal of each chain, dropping the others and all intervening turns, which have weight at most one.
On a chain of length \(h\) sum its weight in this orientation against \(p(w)\) in (11).
Cauchy–Schwarz with (7) and (10) bounds the result by \(C e^{-\sigma h}\), also for reversed weights.
Thus the contribution per description is at most \(C_{k,A} n^{v-e} e^{-\sigma e}\).
In a tree the paths are simple and \(e\ge j\).
Otherwise \(v\le e\) and \(k j\ge e\ge l_n\).
This proves (12).

For fixed \(j,k\), the empirical mean of \(Z_j(x)^k\) differs from its expectation by a quantity tending to zero in probability.
Here is the local argument under the girth conditioning.
Explore the radius \(j\) neighborhoods of two independent uniform vertices.
Their initial types are independent with the fixed proportions.
The number of exposures is bounded in terms of \(j,q\).
For each fresh end to be matched, the conditional probability of each remaining target is at most \((1+o(1))/(n\rho-h)\) by the same switch.
Hence the conditional law is within \(o(1)\) in total variation of uniform sampling from the remaining pool, since the total positive excess is \(o(1)\).
The chance of hitting any already exposed vertex in a fresh choice is \(o(1)\).
Thus the two explorations have asymptotically independent type data, with each fresh type sampled according to its proportions in the required pool.
The variables for fixed \(j,k\) are bounded, so the variance of the empirical mean tends to zero.

### All fixed inverse moments

Choose \(m=\lfloor A l_n\rfloor\) with \(A\) large enough for \(n(1+m)^C e^{-\sigma m}\to0\) for any fixed \(C\).
At \(j=m,\ k=1\), (12) gives \(\sum_x Z_m(x)=o(1)\) in probability.
The sum of norms of the blocks of \(L^m\) is at most \(q\sum_x Z_m(x)\), accounting for the initial states.
This bound applies after arbitrary edge deletions as well, since it uses absolute path weights on the original graph.
Thus with probability tending to one
\[
          \|L^m\|\le1/2,\qquad
          z=(I-L^m)^{-1} Q J r,\qquad Q=\sum_{j=0}^{m-1} L^j .       \tag{13}
\]

For each fixed positive integer \(k\) we also have with probability tending to one
\[
              \frac1n\sum_x\left(\sum_{j=0}^{m-1} Z_j(x)\right)^k
                                   \le C_k                          \tag{14}
\]
for both orientations.
Indeed by Hölder it suffices to bound the sum over \(j<m\) of
\((1+j)^{2k} n^{-1}\sum_x Z_j(x)^k\), using \(\sum (1+j)^{-2}<\infty\).
By (12) its total expectation is bounded by a constant and the expectation of the part beyond any fixed \(j_0\) has limit superior tending to zero with \(j_0\).
For each fixed \(j_0\) the initial part exceeds the common expectation bound plus one with probability tending to zero by the variance argument.
Markov's inequality for the tail at threshold one, followed by \(j_0\to\infty\), proves (14).

Let \(W\) be the scalar matrix of sums of absolute path weights for \(Q\), with row and column sums \(\alpha_i,\beta_i\), respectively.
By (14), \(\sum_i(\alpha_i^k+\beta_i^k)\le C'_k n\) on the same events, since there are at most \(q\) initial letters and at most \(q\) states per vertex.
Use (14) on the original graph also for deletions.
This gives \(\|Q\|\le C_k n^{1/k}\) by the ordinary row and column sum estimate.
For \(k\) positive and even it also gives
\[
                       \mathrm t |Q|^k\le C'_k n .                   \tag{15}
\]
In fact expansion of the trace of the \(k\)-th power of the selfadjoint dilation with off-diagonal blocks \(Q,Q^*\) bounds \(2\mathrm t |Q|^k\) by \(\operatorname{Tr} S^k\), where \(S\) has off-diagonal blocks \(W,W^{\mathsf T}\) and zero diagonal blocks.
Each term is bounded using the operator norms and the normalized trace on coefficients.
For the nonnegative symmetric matrix \(S\) with row sums \(b_i\) one has \(\operatorname{Tr} S^k\le\sum_i b_i^k\).
Remove zero rows and columns and write \(S_{ij}=b_i P_{ij}'\) with stochastic \(P'\).
On each closed walk bound the product of the \(b_i\)'s by the average of their \(k\)-th powers.
Rotating the walks leaves the product of transition probabilities unchanged, and the total return probability at each start is at most one.

Reading one state per edge in (13) provides a left inverse \(F\) of \(D\) with
\[
                 \|F\|\le C_k n^{1/k},\qquad \mathrm t|F|^k\le C_k n
\]
for every fixed positive even \(k\) on the corresponding events.
Here bounded multipliers cost at most their norms on singular values.
Indeed for left multiplication compare the squared moduli by positive order and use projection onto the larger upper spectral space to compare the counting functions by polar decomposition.
For right multiplication take adjoints.
The inverse of \(|D|\) is \(F\) times the polar isometry of \(D\).
Taking an even \(k\ge p\) proves (3) by the number of input coordinates and \(t^p\le1+t^k\) for \(t\ge0\).

### Splitting equalities in the dimension condition

If a proper nonempty set attains equality in (1), split off its pairs and their span.
Use the orthogonal complement for the remaining outputs and project the other pairs there.
Both systems satisfy (1), for the second by adjoining the split set in the original inequality.
Iteration makes the operator upper block triangular with at most \(d\) blocks satisfying strict (1).
Each block uses only a subset of letters, so the deterministic path hypotheses persist.
For the random bounds extend its path weights by zero to words using other letters and use the same (10)–(14) on the original graphs.
The finitely many events can be intersected.
Take the largest of the necessary constants \(C_0\).

For (2) in finite graphs each block has a left inverse of norm \(O(n)\).
Solving from the last block up gives a left inverse of norm \(O(n^d)\), because all off-diagonal norms are bounded.
For the counting assertion including on the tree, take \(0<\delta\le1\) and restrict each input block to the spectral subspace of its own modulus above \(\delta\).
On the direct sum of these subspaces the full operator is bounded below by \(c\delta^d\), by the same backward inequalities.
The lost trace divided by \(n\), or the lost group trace, is \(O(\delta)\).
The low space through \(c\delta^d/2\) projects injectively onto the discarded subspace, giving (2) by polar decomposition and rescaling.

For (3) solve with the block left inverses from (13) using a fixed even \(k>dp\).
The resulting left inverse has norm \(O(n^{d/k})\).
To see the trace bound without assuming commutation, the discarded trace in the preceding spectral argument is now \(O(n\delta^k)\) by the inverse moments.
Hence \(b(u)\le C u^{k/d}\) for small \(u\).
Integration against \(p u^{-p-1}\) near zero and the bound on the number of inputs prove (3) for the full system.

## Current assessment

[Selected decision](#decision-reviewed-edge-estimates)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T02:42 |
| status | open |
| reason | The argument awaits independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Paired dimensions, finite graph and free tree estimates, random inverse moments with unitary coefficients and the scope of the comparison on cosets. |
| argument | [Argument](#argument) | Choice of the metric, retained states, bounded powers, averaging, random path moments and triangular splitting. |
| dependency | [C2105](Yin_C_A2105_v1.md#decision-reviewed-path-concentration) | Conditional switch bound on the original pools for (11) and the finite neighborhood laws. The propagation argument is adapted here. |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Original matching model and squared turn bounds for (10). The chain count is adapted here to paths with one common end. |
| support | [C1920](Yin_C_A1920_v1.md#decision-reviewed-completions) | Strict paired dimension condition for the two constant spaces at the stated minimum. |
| support | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Earlier comparison format on a specified small singular space. |

### Decision reviewed-edge-estimates

| Field | Value |
| --- | --- |
| date | 2026-12-29T02:46 |
| status | proved |
| reason | R2193 confirms the metric selection at the dimension threshold, the operator bounds on partial graphs and the high probability inverse moments. I retain the distinction between the two matching graphs and the unrestricted quotient. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Paired dimensions, finite graph and free tree estimates, random inverse moments with unitary coefficients and the scope of the comparison on cosets. |
| argument | [Argument](#argument) | Choice of the metric, retained states, bounded powers, averaging, random path moments and triangular splitting. |
| dependency | [C2105](Yin_C_A2105_v1.md#decision-reviewed-path-concentration) | Conditional switch bound on the original pools for (11) and the finite neighborhood laws. The propagation argument is adapted here. |
| dependency | [C2106](Yin_C_A2106_v1.md#decision-reviewed-weighted-words) | Original matching model and squared turn bounds for (10). The chain count is adapted here to paths with one common end. |
| support | [C1920](Yin_C_A1920_v1.md#decision-reviewed-completions) | Strict paired dimension condition for the two constant spaces at the stated minimum. |
| support | [C2006](Yin_C_A2006_v1.md#decision-reviewed-free-divisibility) | Earlier comparison format on a specified small singular space. |
| review | [R2193](../audits/reviews/Yin_R_A2193_v1.md#finding) | Independent review of the entire statement and argument, including the scope of all four project inputs. |
