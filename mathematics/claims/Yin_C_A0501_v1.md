---
author: Yin
---
# Path ranks for freely independent group labels with operator coefficients

This project deduction for Yin on 13 December 2026 UTC concerns the [bounded-template question of A0006](../tasks/Yin_T_A0006_v2.md#contract) and [S25](../strategies/Yin_S_A0025.md#current-question).
The delegate investigating fixed size tested whether the [single integral entry of C500](Yin_C_A0500_v1.md#one-integral-entry) could be evaluated by short products with an independent group label for every matrix position.
The [free lists in C482](Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses) permit simultaneous prescription of commutators on such labels.
The estimate below adapts the [path argument of C485](Yin_C_A0485_v1.md#where-the-suffix-product-becomes-unique) to operators of arbitrary rank.
It also allows cancellations between paths with the same label.

## Statement

Take a finite directed acyclic graph with distinct source \(s\) and sink \(t\), and \(a\) arrows.
Allow parallel arrows, counted separately, and keep only vertices and arrows on some path from \(s\) to \(t\).
Let \((\mathcal M,\tau)\) be a finite von Neumann algebra with a faithful normal tracial state.
For a matrix over \(\mathcal M\) let \(\operatorname{rk}\) be the trace of the projection onto the closure of its range, summing \(\tau\) along the diagonal.
Each arrow \(e\) carries a label \(x_e\) in a group \(K\) and a bounded operator \(U_e\in\mathcal M\).
For a path \(P\) take the products \(x(P),U(P)\) in composition order, with the last arrow on the left.
Empty paths have identity products.
The labels and operators can be chosen separately and the operators need not commute.
For example \(U_e\) may incorporate a group translation and projections before and after it.

Call paths from \(s\) to \(t\) complete.
Take a subset \(\Lambda\subset K\) freely generating its subgroup, and put
\[
             C_f=\sum_{P\ {\rm complete},\ x(P)=f} U(P).
\]
Use the following two bounds.

1. If all complete paths with \(U(P)\ne0\) have distinct labels in \(\Lambda\), then
   \[
                   \sum_{P\ {\rm complete}}\operatorname{rk}U(P)
                         \le 1+a .                                    \tag{1}
   \]
2. Without any distinctness or support restriction,
   \[
     \sum_{f\in\Lambda}\operatorname{rk}C_f
       \le 1+2a+\sum_v\deg(v)\,\epsilon_v,\qquad
     0\le\epsilon_v\le
       \sum_{\substack{P\ {\rm complete},\ v\in P\\ x(P)\notin\Lambda}}
                    \operatorname{rk}U(P).                            \tag{2}
   \]
   Here \(\deg(v)\) counts incident arrows, and \(\epsilon_v\) is the sum of ranks of the blocks outside \(\Lambda\) in [the matrix at \(v\)](#repeated-labels).
   In particular the bound is \(1+2a\) if all nonzero complete paths have labels in \(\Lambda\), even with repetitions and cancellation.

For the two counting conditions of C500, keeping a freely independent label at each of the \(k^2\) positions with the indicated operator rank requires \(a\ge c k/(1+\log k)\) for large \(k\) if there are no nonzero paths outside those labels.
The [application below](#separate-labels-for-all-matrix-positions) gives the necessary cancellation estimate when such paths occur.
For \(k=2^d,\ d\ge1\), the two sums of permutation operators alone admit products of \(d\) binomials each while preserving the overlap estimates of C500 up to constants.

## Argument

### A rank estimate for a forest

For a finite block matrix \(M=(M_{h,g})\) suppose the bipartite graph of nonzero blocks, with columns \(g\) and rows \(h\), is a forest.
In each column let \(b_g\) be the second largest block rank, counting ties separately and setting \(b_g=0\) if there are fewer than two nonzero blocks.
Then
\[
                         \sum_g b_g\le \operatorname{rk} M .            \tag{3}
\]

For each column with \(b_g>0\) keep two edges of rank at least \(b_g\).
One can match all these columns to different rows using these edges.
Indeed the resulting forest, after removal of isolated vertices, has a leaf row since each column has degree two.
Match it to its neighbor and delete both, leaving all remaining column degrees unchanged.
Repeat until all columns are matched.

Restrict the original matrix to the matched vertices and pair the matched blocks on the diagonal.
This matrix can be made block triangular.
An off-diagonal nonzero block in row \(i\) and column \(j\) gives a directed edge \(i\to j\) on the pairs.
A directed cycle would give a cycle alternating with matched edges in the original forest.
Order the pairs by successively taking a vertex with no incoming edge.
This is the triangular case of the [matching argument in C207](Yin_C_A0207_v1.md#localization-and-the-weighted-matching), here allowing rectangular blocks and partial ranks.

The rank of such a block upper triangular matrix is at least the sum of the diagonal ranks.
Indeed projection of its closed range onto the last row space has dense image in the closed range of the last diagonal block.
The kernel of that projection on the closed range contains the closed range from the preceding columns, with zero last component.
Polar decomposition and induction give the assertion.
Restriction to rows and columns cannot increase rank, proving (3).

A useful way to obtain a forest is to label the row vertices by \(h\in K\) and the columns by \(g\in K\), retaining edges with \(hg\in\Lambda\).
If the labels of all incident edges at each vertex are distinct, a simple cycle would give the relation
\[
              \prod_{i=1}^{l}(h_i g_i)^{-1}(h_i g_{i+1})=1,
                     \qquad g_{l+1}=g_1 .
\]
This is a nonempty reduced word in the free generators by the distinctness at each successive vertex, which is impossible.
In particular the criterion applies when row labels are distinct and column labels are distinct.
It also applies to rows and columns indexed by paths if all nonzero complete products have distinct labels.

### Distinct labels

At a vertex \(v\) take all prefixes from \(s\) to \(v\) as columns, and suffixes from \(v\) to \(t\) as rows.
Use the entries \(U(B)U(A)\) for suffix \(B\) and prefix \(A\).
This matrix factors as the column of all \(U(B)\) times the row of all \(U(A)\), so its rank is at most one.
Under the hypothesis of (1) its nonzero graph is a forest by the preceding argument.

For each prefix with some nonzero continuation, choose one outgoing arrow beginning a continuation of largest complete rank.
Fix one choice in each tie.
At the sink there is no choice to make.
Continuing from the source by the chosen arrows gives at most one complete path, of rank at most one.
Assign any other nonzero complete path to its last arrow where it departed from the chosen continuation.
For a given arrow out of \(v\), the assigned paths have distinct prefixes ending at \(v\).
Indeed the prefix and this arrow determine the rest of the path by the fixed choices at all later prefixes.
For each assigned prefix there is another suffix starting with the chosen arrow and giving at least the assigned rank, even if several suffixes on one arrow have maximal rank.
Thus the assigned rank is at most the second largest in that column of the matrix at \(v\).
By (3) the sum assigned to one arrow is at most one, proving (1).

### Repeated labels

At \(v\) group prefixes by their label \(g\) and last incoming arrow \(e\), writing \(A_{g,e}\) for the sum of their operators.
Group suffixes by their label \(h\) and first outgoing arrow \(j\), with analogous sums \(B_{h,j}\).
For the empty prefix at the source use a single formal incoming position and for the empty suffix at the sink a single formal outgoing position.
These positions are omitted from \(\deg(v)\).
Use only labels of actual paths, with zero entries for missing arrow choices.
The matrix at \(v\) has blocks
\[
              M_{h,g}=\big(B_{h,j}A_{g,e}\big)_{j,e},\qquad
              \epsilon_v=\sum_{hg\notin\Lambda}\operatorname{rk}M_{h,g}.
\]
It factors through one copy of the input space, by the column of suffix sums and the row of prefix sums.
Each complete path through \(v\) contributes to just one entry of one block.
Subadditivity of rank gives the upper bound for \(\epsilon_v\) in (2), and setting all these blocks to zero gives a matrix of rank at most \(1+\epsilon_v\).
The remaining graph is a forest by distinctness of the row and column labels.
For each \(g\) choose a preferred \(h\) of largest remaining block rank, breaking ties once, and make no choice if the column is zero.
Write \(b_{v,g}\) for the second largest remaining block rank.
By (3),
\[
                         \sum_g b_{v,g}\le 1+\epsilon_v .              \tag{4}
\]

For a complete path of label \(f\in\Lambda\), at each vertex of the path let \(I_v\) be the indicator that the suffix label \(h\) is preferred for the prefix label \(g\) there.
For \(C_f\ne0\) the sink indicator is one, since the only suffix there is empty and its block is nonzero.
At the source the indicator is zero except for at most one \(f\), whose coefficient has rank at most one.
For every other \(f\) with \(C_f\ne0\) write
\[
              C_f=\sum_{P:\,x(P)=f} \ \sum_{e:u\to v\ {\rm in}\ P}
                                      (I_v-I_u) U(P),                 \tag{5}
\]
where the paths in this sum are complete.

Fix an actual arrow \(e:u\to v\) and prefix label \(g\) at \(u\).
If the suffix label at \(v\) is \(h\), then \(f=h x_e g\).
The labels at \(u\) are \(g,h x_e\) and those at \(v\) are \(x_e g,h\).
Thus the indicator difference is constant on all these paths.
Their summed operator, before multiplication by the difference, is
\[
          \left(\sum_j B^{v}_{h,j}\right)U_e
                       \left(\sum_i A^{u}_{g,i}\right).               \tag{6}
\]
The superscripts specify the vertex.
At \(u\), (6) is the sum along the outgoing row \(e\) of the block with labels \(h x_e,g\).
At \(v\) it is the sum down the incoming column \(e\) of the block with labels \(h,x_e g\).
These identities hold separately for each parallel arrow.
Either operation is a restriction followed by composition with a row or column of identities, so the rank of (6) is at most either block rank.

If \(I_v-I_u=1\), the suffix at \(u\) is not preferred and the one at \(v\) is preferred.
For fixed \(e,g\) there is at most one such \(h\), and (6) has rank at most \(b_{u,g}\).
For \(I_v-I_u=-1\) there is likewise at most one such \(h\), since \(h x_e\) is prescribed by the preference at \(u\).
Its rank is at most \(b_{v,x_e g}\).
The map \(g\mapsto x_e g\) is injective.
Hence (4) bounds the total rank counted for this arrow by \(2+\epsilon_u+\epsilon_v\).
Summing over arrows, using subadditivity in (5) and adding the possible source term proves (2).

### Separate labels for all matrix positions

Use \(S,T,\pi,w_i,v_j\) and \(\theta=\tau(\pi)\) from [C500, (4)–(6)](Yin_C_A0500_v1.md#two-counting-conditions).
For each \(i,j\) the coefficient operator
\[
                        T w_i v_j^{-1} S=w_i\pi v_j^{-1}
\]
has rank \(\theta\ge c_1/(k(1+\log k))\).
Consider an implementation requiring these operators separately as the \(C_{\lambda_{ij}}\) for freely independent labels \(\lambda_{ij}\), allowing unitary factors on either side of each coefficient.
One example of such labels is \(a_i b_j a_i^{-1}\) in the free group on all the \(a_i,b_j\).
In a reduced word in these elements, each maximal run with a common \(i\) gives a nonempty reduced word on the \(b_j\) between \(a_i\) and \(a_i^{-1}\).
Adjacent runs have distinct \(i\), so the word remains nontrivial.
These are the kind of free generators on which the [HNN construction of C482, (6)](Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses) can prescribe independent multipliers from a direct factor.

Apply (2) to \(\Lambda=\{\lambda_{ij}\}\).
It gives
\[
        1+2a+\sum_v\deg(v)\epsilon_v
                    \ge k^2\theta\ge\frac{c_1 k}{1+\log k}.
\]
In particular a product of sums with \(O((1+\log k)^b)\) total summands for a fixed \(b\) cannot do this for arbitrarily large \(k\) with all \(\epsilon_v=0\).
Each summand in a factor supplies one arrow between consecutive vertices.
When all coefficients outside \(\Lambda\) vanish at the output, a positive \(\epsilon_v\) detects contributions that must cancel before or at the final sum.
The bound concerns the specified separate coefficients.
It does not require the labels of a general integral matrix, or the actual words \(w_i v_j^{-1}\), to be free.
An equality after evaluating the labels as operators need not give the separate coefficient identities.
This leaves open other computations of the integral entry in C500.

### Short sums of the permutations alone

Keep the counting conditions of C500, taking \(k=2^d\), \(n=\lceil\log_4(256k)\rceil\), \(m=2n^2+n\).
Take the entire finite position set large enough that the complements of \(B,L\) each have size \(M\ge2n^2\).
Use \(2d\) free letters \(u_{l,b}\) for \(1\le l\le d,\ b=0,1\), acting by independent uniform permutations preserving \(B\) as a set.
For the binary index \(j=(j_1,\ldots,j_d)\) take
\[
           v_j=u_{d,j_d}\cdots u_{1,j_1},
           \qquad\sum_j v_j=(u_{d,0}+u_{d,1})\cdots(u_{1,0}+u_{1,1}).
\]
Use a second independent family preserving \(L\) to define the \(w_i\) by the same rule.
The semidirect products with the free groups are torsion-free when the initial group is torsion-free.
The permutations for two distinct \(j\) are independent uniform elements of the group preserving \(B\).
Indeed choose one differing position and condition on all letters except the pair at that position.
Each product is then a left and right translate of its own uniform permutation.
The same reasoning applies to the \(w_i\).

The projection \(Q_j=v_j\pi v_j^{-1}\) requires \(S\), zeros on a uniform \(n\)-subset of \(B\), and ones on an independent uniform \(n\)-subset of its complement.
Condition on the first permutation and its event \(Q_j\).
For a different \(l\) the probability of zeros throughout the new subset of \(B\) is at most \(2^{1-n}\) by the subset count in [C500](Yin_C_A0500_v1.md#two-counting-conditions).
If the old outside subset is \(D\) and the new one is \(D'\), the conditional probability of ones throughout \(D'\) is \(2^{-n}\mathbb E 2^{|D\cap D'|}\).
Expanding the latter power by subsets of \(D\) gives
\[
                \mathbb E 2^{|D\cap D'|}
                   \le\sum_{E\subseteq D}(n/M)^{|E|}
                   =(1+n/M)^n\le e^{1/2}<2 ,
\]
since each prescribed \(E\) is contained in the sample without replacement with probability at most \((n/M)^{|E|}\).
The coordinates outside \(B\cup D\) are still independent unbiased bits.
Consequently \(\mathbb E\tau(Q_j Q_l)\le4\theta\,4^{-n}\), and likewise for the \(w_i\) by exchanging zeros and ones.
The expected sum of the two overlap deficits in C500 is at most \(8\binom{k}{2}\theta\,4^{-n}\le k\theta/64\).
A deterministic choice therefore gives the same bound, and (4) of C500 still holds with an adjusted absolute constant.

This gives short products for the two sums and their adjoints.
When they occur with just an identity coefficient between them, the compression
\(T(\sum_i w_i)(\sum_j v_j^{-1})S=(\sum_i w_i)\pi(\sum_j v_j^{-1})\)
has rank at most \(\theta\).
Already at four positions the words \(w_i v_j^{-1}\) for two distinct \(i\) and two distinct \(j\) satisfy a rectangle relation.
The construction therefore supplies neither an independent label for every pair nor a way of inserting the prescribed coefficients \(A_{ij}\) into the short products.

## Current assessment

[Selected decision](#decision-reviewed-path-ranks)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-13T21:59 |
| status | open |
| reason | The path estimates with operator coefficients, the application to separate labels and the short products for the permutation sums await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both bounds, the necessary cost for freely independent labels at all positions and the alternative permutation choices. |
| argument | [Argument](#argument) | Whole argument including the forest rank estimate, ties, aggregation by arrows, changes of preference and pairwise overlaps. |
| dependency | [C500](Yin_C_A0500_v1.md#two-counting-conditions) | The two counting conditions, the trace of the common event and the overlap estimates in the application and alternative choices. |
| support | [C485](Yin_C_A0485_v1.md#where-the-suffix-product-becomes-unique) | The earlier path argument with scalar coefficients and a selected suffix. |
| support | [C207](Yin_C_A0207_v1.md#localization-and-the-weighted-matching) | Ordering matched rows and columns by the directed graph on the matched pairs. |
| support | [C482](Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses) | Motivation for the separate requirement on the freely independent labels. |

### Decision reviewed-path-ranks

| Field | Value |
| --- | --- |
| date | 2026-12-13T22:16 |
| status | proved |
| reason | The forest argument controls the sum of ranks after aggregation and charges additional terms outside the specified labels. The alternate permutation choices preserve the necessary overlap estimates while giving short products for the sums alone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both bounds, the necessary cost for freely independent labels at all positions and the alternative permutation choices. |
| argument | [Argument](#argument) | Whole argument including the forest rank estimate, ties, aggregation by arrows, changes of preference and pairwise overlaps. |
| dependency | [C500](Yin_C_A0500_v1.md#two-counting-conditions) | The two counting conditions, the trace of the common event and the overlap estimates in the application and alternative choices. |
| support | [C485](Yin_C_A0485_v1.md#where-the-suffix-product-becomes-unique) | The earlier path argument with scalar coefficients and a selected suffix. |
| support | [C207](Yin_C_A0207_v1.md#localization-and-the-weighted-matching) | Ordering matched rows and columns by the directed graph on the matched pairs. |
| support | [C482](Yin_C_A0482_v1.md#reading-a-list-of-group-elements-by-binary-addresses) | Motivation for the separate requirement on the freely independent labels. |
| review | [Independent finding R444](../audits/reviews/Yin_R_A0444_v1.md#finding) | Both path estimates, the exact implementation restriction and the scope of the alternative choices. |
