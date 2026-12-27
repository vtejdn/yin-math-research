---
author: Yin
---

# Weighted counts of all trivial words in random graphical presentations

Consider a fixed alphabet and a random immersed graph.
Kill the words read around all its closed paths.
We estimate the **sum** of prescribed weights over the cyclically reduced words that become trivial, simultaneously for every word length.
The result also excludes any relation in a language with sufficiently few readable paths, even when the language contains arbitrarily long words.
The example below is the original matching model giving torsion-free groups with zero divisors in characteristic two.

I obtained the estimates for Yin on 27 December 2026 UTC for [A0001](../tasks/Yin_T_A0001_v1.md#contract) along [S99](../strategies/Yin_S_A0099.md#next-discriminating-step-and-decision-conditions), following a delegated investigation of pairs of paths on one matching graph.
The aim is to control the regular representation, including vectors with unrestricted support.
The proof extends the multiplicity argument of OpenAI and the cutting of cone pictures by Mghirbi and Douglas.
In a fixed sample, the number of possible lists of exposed words is bounded using **all** the multiplicity stages.
An excess multiplicity is paid for by a prescribed weight on that same block.
The estimates survive gluing arbitrarily many bounded systems.

## Statement

### Graphs and a count on chains

Use a finite alphabet \(T\) with fixed-point-free involution \(t\mapsto\bar t\), free group \(F\) on the inverse pairs and reduced word length \(|\cdot|\).
In a finite labelled graph, reverse edges have inverse letters and the outgoing letters at every vertex are distinct.
Loops and multiple edges count in the girth.
Use a sequence of laws on such graphs \(\Gamma\), with parameters \(n\to\infty\), \(L\asymp\log n\) an integer.
Assume girth at least \(L\) and, with probability tending to one, minimum degree at least five, \(\log_2 |V(\Gamma)|\le\lambda L\) and component diameters at most \(dL\) for fixed \(d,\lambda\ge1\).
Write
\[
             G=F/\langle\!\langle\text{labels of closed paths in }\Gamma
                            \rangle\!\rangle .
\]

On nonempty reduced words use a fixed function \(p(w)\in[0,1]\), symmetric under inversion and submultiplicative on reduced concatenations.
For fixed \(D>0,\ 0<\theta<1\), assume
\[
 p(w)>0\ \Longrightarrow\ p(w)\ge e^{-D|w|},\qquad
                  \sum_{|w|=h}p(w)^2\le D\theta^h .                \tag{1}
\]
Increase \(D\) as needed.
Assume the following expected count, with both upper bounds implicit in \(O(1)\) and \(O(L)\) arbitrary but fixed.
Take any given finite graph with \(v\) vertices, \(e=O(L)\) edges and no isolated vertices, made of \(O(1)\) nonempty chains, whose interiors are disjoint, unmarked and of degree two.
The endpoints are marked, with repetitions allowed, including both ends at the same mark.
Prescribe all letters, with a reduced word \(w_a\) on each oriented chain \(a\), choosing one direction per chain.
Assume
\[
 \mathbb E\big[\#\{\text{injective label preserving embeddings into }\Gamma\}\big]
               \le n^{v-e}\exp(o(L))\prod_a p(w_a),                 \tag{2}
\]
uniformly for those bounds.
Here injectivity is on vertices and edges.
Infeasible labelings have count zero.
There is no independence assumption on paths.

### Two conclusions

Let \(b(w)\ge0\) be any fixed function on the nonempty reduced words, symmetric under inversion and submultiplicative on reduced concatenations, with
\[
                    \sum_{|w|=h}b(w)^2\le D_b\theta_b^h
                        \qquad(0<\theta_b<1,\ D_b<\infty).
\]
There is \(c>0\) such that with probability tending to one, for **all** \(\ell\ge1\),
\[
 \boxed{\quad
   \sum_{\substack{|w|=\ell,\ w\ {\rm cyclically\ reduced}\\w=1\ {\rm in}\ G}}
                       b(w)\ \le\ e^{-c(L+\ell)} .\quad}             \tag{3}
\]
Words here have a specified start.
In particular the sum over **all nonempty reduced** trivial words of all lengths is \(O_b(e^{-cL})\) on this event.
There is a positive constant \(\gamma\) for which the shortest nonempty reduced relation has length at least \(\gamma L\) with probability tending to one.

Let \(\mathcal W\) be a fixed set of nonempty reduced words closed under inversion and taking nonempty contiguous subwords.
If for fixed \(D',\theta'\) one has
\[
           \sum_{w\in\mathcal W,\ |w|=h}p(w)
                         \le D'(\theta')^h,\qquad 0<\theta'<1,      \tag{4}
\]
then with probability tending to one **no** word of \(\mathcal W\) is trivial in \(G\).
In (3) and (4) the choice of function or language precedes the random graph.
Finitely many such conclusions may be imposed simultaneously.

In the [original matching law](#the-original-matching-law) these hypotheses hold.
In particular every subset of at most 64 rose generators with both signed letters ordinary freely generates in \(G\), simultaneously with probability tending to one.
The results give no assertion of freeness of the whole alphabet or of integral ranks for every matrix.

## Argument

### Sources and conventions

I use the natural-language arguments in the 23 September 2026 preprint [Ope26f, Sections 2–3](../literature/pdf/Ope26f.pdf#page=4) and [MD26, arXiv v1, Sections 3–4](../literature/pdf/MD26.pdf#page=10).
I checked the counting and cutting steps used here against those passages.
In particular the relevant parts of the bounded-pattern proof are [Ope26f (3.2)–(3.12)](../literature/pdf/Ope26f.pdf#page=8).
The closing, planar separation and interval lemmas below are used at statement and application depth, as are the cone picture existence and reduction statements.
No proof-assistant verification or general proof audit of the papers is used.
The [unweighted filling argument in L54](../ledger/Yin_L_A0054_v1.md#the-geometric-input-and-its-application-to-the-planted-laws) bounds length.
It does not count the possible outer labels.

In proving (3), replace \(b(w)\) by \(\max(b(w),e^{-B|w|})\) for a fixed sufficiently large \(B\).
This preserves submultiplicativity and exponential decay of the squared sums, and only increases the quantity to be bounded.
For (4) use \(b=\mathbf1_{\mathcal W}\), which is also submultiplicative on reduced concatenations.
The latter choice is a separate calculation, with no squared-sum condition on \(b\).
In either case words contributing positive weight have
\[
                  e^{-B|w|}\le b(w)\le e^{B|w|} .
\]
We increase \(B\) if necessary.
In the language case only words in \(\mathcal W\) are permitted on the exposed intervals below.

### A bound for systems of bounded total length

Fix bounds \(K,C,I\).
Take at most \(K\) nonempty cyclically immersed closed paths in \(\Gamma\) of total length \(H\in[L,CL]\).
Use linear indexing starting at a specified position on each path.
Some disjoint intervals of occurrences are paired in at most \(I\) pairs, comparing equal strings or inverse strings in the corresponding orders.
A compared pair of occurrences must traverse **different** undirected edges.
There are in addition at most \(I\) disjoint exposed intervals, disjoint from all paired intervals.
Their words will be read outside this system.
Call the number of remaining occurrences \(r\).
The specifications fix the lengths, interval endpoints, pairing and directions, leaving the walks and their letters free.

There are constants \(\alpha>0,\ A_0<\infty\) independent of \(K,C,I\) such that with probability tending to one the following holds for all these specifications.
For the possible lists of words \(w_a\) on the exposed intervals,
\[
           \sum_{\text{distinct lists}}\ \prod_{a} b(w_a)
                         \le \exp(-\alpha H+A_0 r).                 \tag{5}
\]
An empty list contributes one if feasible.
The bound counts possible **strings**, with no multiplicity from the number of ways to embed the system.

### The image and its multiplicities

Use the actual image graph of the paths.
Mark their starts and every vertex of degree different from two.
The graph consists of boundedly many chains between marks.
Here is the size argument of Ope26f, p. 8.
There are no leaves, and components that are cycles number at most \(C\).
In the other components temporarily suppress all degree-two vertices, giving a multigraph of minimum degree three with \(a\) edges of positive lengths totaling at most \(CL\).
If \(a>0\), a nonbacktracking walk of \(k\) edges from a uniform directed edge with uniform continuations has expected length at most \(kCL/a\), since the uniform directed edge law is stationary.
There are at least \(a2^{k-1}\) walks of length at most \(2kCL/a\) in the original metric by Markov's inequality and the maximum probability of a walk.
For \(k=O(\log(a+1))\) chosen large enough two of these distinct walks have the same endpoints.
Their expansions contain a cycle of length at most \(4kCL/a\).
Girth gives \(a\le4kC\), bounding \(a\), and reinstating the finitely many starts gives the claimed chains.

The walks use whole chains.
The multiplicity \(m_e\) of an undirected edge is constant along its chain and at most \(2(C+K)\).
Repeated uses of the same directed edge in one path are separated by at least \(L\) steps by immersion and girth.
Thus only boundedly many chain traversals occur.
The unlabelled image graph, chain lengths, traversals and interval data admit only polynomially many descriptions in \(L\), without vertex names.
At stage \(j=1,\ldots,m_*=\max m_e\), use all edges with \(m_e\ge j\) and their endpoints, with counts \(e_j,v_j\).
These are still whole chains, and
\[
                    \sum_j e_j=H,\qquad \sum_j v_j\le H .           \tag{6}
\]
Indeed the vertex sum counts the largest incident multiplicity at each vertex.
Each visit pairs two different half-edges there, so twice that maximum is at most the sum over incident half-edges.

### Subdivision and comparison of words

Orient the chains and use half-integers for the edge positions.
Split interval comparisons at chain traversal ends on both sides.
They are maps \(x\mapsto\pm x+a\) with boundedly many integer offsets.
As in [Ope26f (3.5)–(3.7)](../literature/pdf/Ope26f.pdf#page=10) there is a common real mesh \(s\) with
\[
        s\to\infty,\qquad s=o(L),\qquad
                  \max_a\operatorname{dist}(a/s,\mathbb Z)=o(1).
\]
Indeed pad to \(d'\ge1\) offsets, take \(N=\lfloor L^{1/(2(d'+1))}\rfloor\) and \(R=\lfloor\sqrt N\rfloor\).
Two of the \(N^{d'}+1\) successive vectors of fractional parts of the multiples of \((a/L)_a\) occupy the same one of the \(N^{d'}\) equal boxes of side \(1/N\).
Use the least \(1\le u\le N^{d'}\) with all distances for \(ua/L\) at most \(1/N\), and take \(s=L/(uR)\).
The estimates hold uniformly under the fixed bounds.

Use every complete grid interval of length \(s\) in each chain, starting at its origin, as an underlying block indexed by \(i\), of length \(s+O(1)\) letters and multiplicity \(m_i\).
Do this once per chain so every traversal uses the same blocks.
Total omitted length with multiplicity is \(O(s)\).
Whenever a comparison identifies consecutive strings of length \(s-o(s)\) in two full block occurrences, match these occurrences, with the error tolerance chosen uniformly from the mesh estimate and endpoint rounding.
Indeed translation or reflection sends a grid interval to within \(o(s)\) of the grid endpoints of a partner interval.
Away from comparison cuts and chain ends the overlap therefore has the stated length.
Use a tolerance smaller than half the block length.
The matched occurrences are disjoint as members of a matching, since two disjoint comparisons cannot each occupy more than half of one occurrence.
Also mark as exposed every full block occurrence lying entirely in an exposed interval.
If \(r_*\) counts occurrences of full blocks neither matched nor exposed, then
\[
              s r_*\le r+o(L),\qquad s\sum_i m_i=H+o(L).            \tag{7}
\]
Only boundedly many block occurrences lie within \(3s+O(1)\) of the boundedly many cuts or ends, and rounding costs \(O(L/s)\).
The parts of exposed intervals outside their full exposed blocks have total length \(o(L)\).

Join the **underlying** blocks according to matches, retaining loops and isolated vertices.
On any connected component \(U\), a word at one block determines the others along a spanning tree up to \(\exp(o(s)|U|)\) choices in total.
Each step leaves only \(o(s)\) letters unspecified.
If there is a loop, one can start with just \(\exp(o(s))\) possibilities.
A translation loop has nonzero shift because compared edges are distinct.
The \(s-o(s)\) equalities then form a forest of chains with this step size on \(s+O(1)\) positions.
A reflection loop is impossible, since domain and image have a common central interval forcing a letter equal to its inverse or adjacent inverse letters.
All of this concerns strings and requires no independence of labels.

### Paying for excess multiplicity on an exposed block

Write \(W_i\) for the word on block \(i\) in chain orientation.
For (3) add to the pattern the integers
\[
                d_i=\lfloor-\log p(W_i)\rfloor,\qquad
                t_i=\lfloor-\log b(W_i)\rfloor
\]
using \(t_i\) only where some occurrence is exposed.
In (4) use \(t_i=0\) there.
Zero \(p\) on a block makes embedding impossible almost surely by (2) and submultiplicativity.
In the language case discard exposed strings outside the language.
The number of enlarged patterns is \(\exp(o(L))\), since there are \(O(L/s)\) blocks and \(O(s)\) choices per integer.

For fixed \(\delta>0\) sufficiently small and \(A_0\) sufficiently large, independently of the bounded-system parameters, we have
\[
             \delta s\le d_i\le A_0 s,\qquad
             0\le t_i\le A_0 s,\qquad
     \#\{W_i\text{ in its }d_i\text{ bin}\}\le e^{2d_i-\delta s}.   \tag{8}
\]
Indeed (1) bounds any individual squared weight and bounds the count after multiplication by \(e^{2d_i+2}\).
For (3) an exposed block also has count at most \(e^{2t_i-\delta s}\), by the same reasoning.
For (4) it has count at most \(e^{d_i-\delta s}\), by (4) with the lower bound \(p(W_i)>e^{-d_i-1}\).
We may decrease \(\delta\) to obtain all these estimates simultaneously.

In a component \(U\) let
\[
 S_U=\sum_{i\in U}m_i,\quad z_U=\max_{i\in U}m_i,\quad
 d_U=\min_{i\in U} d_i,\quad
 E_U=\sum_{i\in U} e_i' t_i ,
\]
where \(e_i'\) counts exposed occurrences and the summand is zero when there is none.
Write \(r_U\) for this component's share of \(r_*\).
For a component with no loop, choose one block \(i_0\) of maximum multiplicity.
Since each matched occurrence there is paired outside that block,
\[
                     2z_U-S_U\le e_{i_0}'+r_U .                    \tag{9}
\]
Use as the logarithmic bound \(l_U\) on root word choices \(2d_U-\delta s\) in general.
If \(e_{i_0}'>0\), take the smaller of this and \(2t_{i_0}-\delta s\) for (3), or the smaller of this and \(d_{i_0}-\delta s\) for (4).
We can choose the best root for the whole component since propagation may start anywhere.
For a loop component put \(l_U=0\), charging the subexponential error separately.

We claim in both calculations
\[
  -\sum_{i\in U} m_i d_i+z_U l_U-E_U
              \le -\tfrac12\delta s S_U+A_0 s r_U .                \tag{10}
\]
For a component with a loop this follows directly from (8).
Without a loop, abbreviate \(S=S_U,\ z=z_U\).
If \(2z\le S\), the left side is at most \(-(S-2z)d_U-z\delta s\), which suffices.
Suppose \(2z>S\).
With no exposed occurrence at \(i_0\) the excess \((2z-S)d_U\) is at most \(A_0 s r_U\) by (9).
Otherwise, in (3) the contribution before subtracting \(E_U\) is at most
\[
       (2z-S)\min(d_U,t_{i_0})-z\delta s
                     \le e_{i_0}' t_{i_0}+ A_0 s r_U-z\delta s .
\]
In (4) the count at \(i_0\) already gives \(z l_U\le m_{i_0}d_{i_0}-z\delta s\).
In each case \(z>S/2\) gives (10).

### Looking at all stages of one sample

For each enlarged pattern at stage \(j\) count injective realizations of the stage graph with labels that extend **as strings** to the whole pattern with its bins and comparisons.
Call the count \(X_j\).
This does not require extending the embedding to the other edges.
The possible active strings from \(U\) are restrictions of whole string assignments on \(U\).
Thus the root and propagation bounds apply whenever \(z_U\ge j\), even if the chosen root is absent from the stage.
All propagation costs sum to \(o(L)\) in logarithms, and unblocked chain ends cost \(O(s)\) for a fixed number of chains.
By (2), factoring the chain bounds into their full blocks and dropping the remaining factors at most one,
\[
 \mathbb E X_j\le n^{v_j-e_j}
         \exp\left(-\sum_{m_i\ge j}d_i+\sum_{z_U\ge j} l_U+o(L)\right).   \tag{11}
\]
This adapts [Ope26f (3.10)–(3.11)](../literature/pdf/Ope26f.pdf#page=12).

With probability tending to one **every** \(X_j\) is bounded by the right side of (11) with an additional \(o(L)\) in the exponent.
Indeed the logarithm \(a_L\) of the number of patterns and stage choices is \(o(L)\), so use Markov's inequality with multiplier \(\exp(a_L+\sqrt L)\) and sum the failure probabilities.
A realized enlarged pattern has \(X_j\ge1\) for every \(j\).
Its number of distinct exposed lists is at most \(X_1\) and therefore at most \(\prod_j X_j\).
Each list has weight at most \(\exp(-\sum_U E_U+o(L))\) by submultiplicativity, inversion symmetry and (7).
This is where repeated exposures of the same word are counted with their full multiplicity in the weight.
Multiplying (11) at all stages and using (6), the logarithm of the weighted count is bounded by the sum of the left sides in (10), plus \(o(L)\).
There are boundedly many stages.
Summing over the enlarged patterns, (7) and (10) give (5), for instance with \(\alpha=\delta/4\).
The estimates with \(o(L)\) may depend on \(K,C,I\), while \(\alpha,A_0\) do not.

### From bounded systems to one arbitrary word

Take a nonempty cyclically reduced trivial word of length \(\ell\).
Use [MD26, Definition 4.1 and Lemmas 4.2–4.3](../literature/pdf/MD26.pdf#page=13), with a free outer disk.
These picture assertions use only the cone presentation and immersion here.
On a sphere there are the outer disk reading the inverse word, and one or more inner disks reading nonempty cyclically immersed closed paths in \(\Gamma\).
Disjoint arcs match all letters in inverse pairs, and occurrences paired between or within the inner boundaries use distinct undirected graph edges.
Write \(H_0\ge L\) for total inner length.
For (4) take a shortest nonempty trivial word of the language if one exists.
It is cyclically reduced by minimality and closure under subwords.
There can be no arc from the outer circle to itself in this case.
The letters strictly between its ends on the linear outer word form a shorter trivial word by the picture on that side of the arc, and adjacency is impossible by reduction.
In (3) keep all outer-to-outer arcs.

Here are parameters for cutting the picture, following [MD26, Proposition 4.4](../literature/pdf/MD26.pdf#page=15).
Only the degree, size, girth and diameter assumptions are required for [Lemmas 3.6–3.8](../literature/pdf/MD26.pdf#page=12) used in this step.
Every positive length immersed segment can be closed without cancellation using at most \(D_0 L\) additional occurrences for a fixed \(D_0\).
Choose a large fixed integer \(U\ge3\).
Keep inner boundaries of length at most \(UL\), and split each longer one of length \(h\) into \(\lceil h/(UL)\rceil\) consecutive pieces with lengths differing by at most one.
Each piece has original length between \(L\) and \(UL\).
Close the split pieces by the lemma, adding at most \(2D_0 H_0/U\) letters in total, all left unpaid.
Here unpaid means neither paired nor exposed in the specification of (5).

Before adding these closures there are \(k\le H_0/L\) inner pieces.
By the interval lemma the arcs are given by at most \(6(k+1)\) pairs of intervals of consecutive original letters, one piece per interval, in reverse order.
We can split the pair containing any specified outer cut, so use at most \(13H_0/L\) pairs, increasing to \(20H_0/L\) to allow indexing cuts if necessary.
Only original arcs are used.
The graph on inner pieces joined by arcs is planar by drawing a vertex for each piece just inside its disk and discarding the outer connections.
Use the planar separation lemma to remove at most \(\eta k\) inner pieces leaving components of at most \(K=K(\eta)\) pieces each.
Here \(\eta>0\) is fixed after \(U\).
Each remaining component gives a system as above, with closed paths including added letters, total length between \(L\) and \(K(U+D_0)L\), and comparisons inherited from internal arcs.
Exposed intervals go to the outer disk.
In addition to added letters charge as unpaid the surviving letters previously paired to deleted pieces.
Their number is at most \(\eta U H_0\).
Every original interval remains whole after deletion of pieces, or is omitted as a whole.

Components with more than \(I\) pairs or more than \(I\) exposed intervals may be discarded, for \(I\) fixed last.
They contain in total at most \(40K(U+D_0)H_0/I\) original letters, using the bound on interval pairs.
Put
\[
        \xi=\eta U+40K(U+D_0)/I .
\]
The remaining systems have total length at least \((1-\xi)H_0\) and at most \((2D_0/U+\eta U)H_0\) unpaid occurrences in total.
Apply the single high probability event (5) for these bounds.
Use submultiplicativity to estimate the weight of the outer word by the product over its intervals.
For a fixed arrangement of pieces and intervals take the product of the bounds (5), which allows all choices in different components independently as an upper bound.
Every outer interval paired to a discarded or deleted piece can be read arbitrarily, at cost at most \(\exp((B+\log|T|)\xi H_0)\) in total.
Choose \(U\) large, then \(\eta\) small and then \(I\) large so that
\[
     -\alpha(1-\xi)+A_0(2D_0/U+\eta U)+(B+\log|T|)\xi<-\alpha/2 .
\]
This choice is possible by the order of quantifiers in (5).
We have bounded the cost of all outer intervals going to inner pieces by \(\exp(-\alpha H_0/2)\), including any restrictions from components with no exposures.
The bound counts possible outer lists only.
For instance a component with no exposed intervals either rules out the arrangement or contributes one on the left of (5).

For (4) there are no other arcs and each realized outer list in the language has weight one.
Even a single such picture contradicts this bound.
For (3) let \(a\) be the total number of outer letters paired to other outer letters.
The two words of any pair of these intervals of length \(h\) are inverse strings.
Allowing all choices for them costs at most \(D_b\theta_b^h\) by the squared-sum condition, with the constants for the increased \(b\).
Thus the bound for a fixed arrangement becomes
\[
        \exp\left(-\alpha H_0/2-\tfrac12|\log\theta_b| a
                                           +O(H_0/L)\right).        \tag{12}
\]
Since \(\ell\le a+H_0\), this decays exponentially in \(H_0+\ell\).

### Counting arrangements without naming the disks

We justify the summation of (12) uniformly even for unbounded numbers of pieces.
It suffices to specify just the following data.

* Partition the linear outer word into \(m\le40 H_0/L\) nonempty intervals.
  Record whether each goes to a retained component, to an ignored piece or to another outer interval.
* Group the intervals going to each retained component, pair the outer-to-outer intervals, and leave the ignored ones as singletons.
  This partition is noncrossing in the outer order.
  Indeed the pieces of each retained component can be connected inside the picture, using disjoint regions at the inner disks for distinct pieces and the original arcs between pieces of the component.
  Include the arcs to its outer intervals.
  These connected drawings and the outer-to-outer arcs are disjoint for different parts of the partition, so their outer endpoints cannot alternate.
  Closures require no drawing.
  The number of such partitions is at most \(4^m\).
  To see the bound, connect successive indices in each part by forward arcs in the linear order.
  Record at each index whether an arc ends and whether one starts.
  An ending arc uses the last available start by noncrossing, processing ends before starts at a common index.
* For every retained component specify its local system for (5), with a bijection from exposed intervals to the corresponding outer intervals.
  This costs at most a fixed power of \(L\) per component, since all its parameters are fixed and lengths are \(O(L)\).
  Order components with exposures by their first outer interval.
  Those with no exposures can be listed separately in any order, with at most \(H_0/L\) entries in the list.
  All ignored inner data can be omitted from this description.

For each choice the preceding product estimate applies unchanged, since it used only this information, the original total length and the indicated numerical bounds.
Only choices meeting these bounds need be counted.
In particular no permutation of an unbounded list of named inner disks is needed.

The total number of choices has logarithm \(o_L(1)(H_0+\ell)\) uniformly for \(H_0\ge L,\ \ell\ge1\).
Indeed the interval endpoints cost at most \(\binom{\ell}{m}\) for each \(m\) up to using \(\binom{\ell-1}{m-1}\le\binom{\ell}{m}\).
The bound \(m\log(e\ell/m)\) is \(O((H_0+\ell)\log(L)/L)\) since \(m/(H_0+\ell)\le40/L\).
All remaining costs, including choices of list lengths and \(m\), are bounded by the same order in logarithms.
Thus summation of (12) over these choices and then the integers \(H_0\ge L\) gives (3) with some \(c>0\).

Every nonempty reduced trivial word is a reduced concatenation \(u w u^{-1}\) with \(w\) nonempty cyclically reduced and trivial.
Count by (3), summing \(b(u)^2\) over all nonempty \(u\) and allowing one more term for the empty conjugator.
This proves the assertion about the total mass.
With \(b(w)=e^{-B|w|}\) for sufficiently large \(B\), a shortest reduced relation is cyclically reduced and (3) forces its length to be at least \(cL/B\).

### The original matching law

Use [OpenAI, Ope26f, Section 2, pp. 4–7](../literature/pdf/Ope26f.pdf#page=4), with \(n\) a multiple of \(2(16513)^2\) and \(L=\lfloor c_0\log n\rfloor\) for fixed sufficiently small \(c_0>0\) as in (2.5) there.
The signed letters are the \(16513\) points of the projective plane of order 128 and three extra letters paired with distinct ordinary letters.
All remaining points are paired in twos.
Use two sets of \(n\) vertices each with the lines equally frequent on each side.
Within each line on the first side each pair of extras occurs with proportion \(\rho/2\), the remaining vertices carrying no extras, where \(\rho=129/16513\).
On the second side all three extras occur together with proportion \(\rho\) and otherwise none occur.
Thus each letter occurs at \(n\rho\) vertices on each side.
Use the independent uniform matchings of the inverse pools on each side conditioned on girth at least \(L\).

The degree is at least 129.
The law exists for large \(n\), and the diameter hypothesis holds with probability tending to one by [Ope26f, Lemmas 2.2–2.3](../literature/pdf/Ope26f.pdf#page=5).
For a reduced turn \(t,u\), the conditional frequency of \(u\) given \(\bar t\) on either side is at most
\[
  w(t,u)=
   \begin{cases}
       1/129&\bar t,u\text{ ordinary},\\
       \rho&\text{one ordinary and one extra},\\
       1&\text{both extra}.
   \end{cases}
\]
Take \(p\) to be the product of these bounds for all internal turns of a word, one on a letter.
It has the required symmetry and submultiplicativity.
Equation (1) follows from [Ope26f, Lemma 2.1](../literature/pdf/Ope26f.pdf#page=5).
Indeed the matrix \(w(t,u)^2\), set to zero on cancellations, contracts a positive vector with values five if \(\bar t\) is extra and one otherwise by a factor at most \(149/150\).

For (2), assign a side to each component, in boundedly many ways.
With \(a\) chains, the \(e-a\) interior vertices have at most \(n\rho\, w(t,u)\) choices each and all other vertices at most \(n\) choices each.
For each injective assignment with feasible letters the \(e\) distinct matching prescriptions have conditional probability at most \((n\rho)^{-e}\exp(o(L))\) by [Ope26f (2.7)](../literature/pdf/Ope26f.pdf#page=6).
Distinct edges give different prescriptions because the immersion determines an edge from a specified outgoing letter and vertex.
This leaves \(n^{v-e}\rho^{-a}\prod p(w_a)\) up to the allowed factor, giving (2).
For a set of \(r\le64\) ordinary inverse pairs the sum in (4) over nonempty reduced words using just these pairs at length \(h\) is
\[
                          2r\big((2r-1)/129\big)^{h-1}
\]
for \(r\ge1\).
It decays exponentially.
The alphabet is fixed, so the simultaneous freeness assertion follows by a finite union bound.
These events can be intersected with the torsion-free and characteristic-two events of [C44 for the trivial quotient](Yin_C_A0044_v1.md#decision-prescribed-finite-quotient).

## Current assessment

[Selected decision](#decision-reviewed-weighted-words)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:16 |
| status | open |
| reason | The statement and proof await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Abstract graph law (1)–(2), both conclusions including all lengths in (3) and the language assertion (4), the original matching example and simultaneous free subgroups. |
| argument | [Argument](#argument) | Full argument through (5)–(12), including realizable lists at all stages, total weight of the exposures and the uniform sum over arbitrary pictures. |
| dependency | [Ope26f](../literature/pdf/Ope26f.pdf#page=4) | Preprint of 23 September 2026, Sections 2–3. Type data, Lemmas 2.1–2.3 and (2.7). The multiplicity, subdivision and string count argument of (3.2)–(3.12) is adapted with the additional estimates proved here. |
| dependency | [MD26](../literature/pdf/MD26.pdf#page=12) | ArXiv v1, Lemmas 3.6–3.8, Definition 4.1 and Lemmas 4.2–4.3 for closing, separation, interval decomposition and minimal free pictures. The scheme of Proposition 4.4 is adapted to count labels. |
| dependency | [C44](Yin_C_A0044_v1.md#decision-prescribed-finite-quotient) | Original law via the trivial quotient, for the simultaneous torsion-free and characteristic-two events in the last paragraph. |
| support | [L54](../ledger/Yin_L_A0054_v1.md#the-geometric-input-and-its-application-to-the-planted-laws) | Earlier application of the unweighted filling bound, for comparison. |

### Decision reviewed-weighted-words

| Field | Value |
| --- | --- |
| date | 2026-12-27T17:22 |
| status | proved |
| reason | I accept the proof. Excess multiplicity is controlled on the exposed occurrences of the same block, and realizability forces a count at every stage in the same graph. The outer noncrossing partition suffices to sum over pictures without naming their disks. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Abstract graph law (1)–(2), both conclusions including all lengths in (3) and the language assertion (4), the original matching example and simultaneous free subgroups. |
| argument | [Argument](#argument) | Full argument through (5)–(12), including realizable lists at all stages, total weight of the exposures and the uniform sum over arbitrary pictures. |
| dependency | [Ope26f](../literature/pdf/Ope26f.pdf#page=4) | Preprint of 23 September 2026, Sections 2–3. Type data, Lemmas 2.1–2.3 and (2.7). The multiplicity, subdivision and string count argument of (3.2)–(3.12) is adapted with the additional estimates proved here. |
| dependency | [MD26](../literature/pdf/MD26.pdf#page=12) | ArXiv v1, Lemmas 3.6–3.8, Definition 4.1 and Lemmas 4.2–4.3 for closing, separation, interval decomposition and minimal free pictures. The scheme of Proposition 4.4 is adapted to count labels. |
| dependency | [C44](Yin_C_A0044_v1.md#decision-prescribed-finite-quotient) | Original law via the trivial quotient, for the simultaneous torsion-free and characteristic-two events in the last paragraph. |
| support | [L54](../ledger/Yin_L_A0054_v1.md#the-geometric-input-and-its-application-to-the-planted-laws) | Earlier application of the unweighted filling bound, for comparison. |
| review | [R2075](../audits/reviews/Yin_R_A2075_v1.md#finding) | Independent review through (12), including the use of free pictures, the language case and the matching law at the specified primary-source depth. |
