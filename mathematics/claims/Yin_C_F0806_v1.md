---
author: Yin
---

# Almost sure convergence with a prescribed coupling of the diagonals

<a id="statement"></a>
## An extension for every diagonal path law

For the [coupling question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) take any [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) under (L-off) and (D-trunc).
Prescribe **any** joint law \(\Pi\) of the diagonals \(D=(D_n)_n\) across sizes with their given one-size laws.
Write \(H_n\) for the full list of strict upper entries at size \(n\), with its original product law \(\nu_n\).
A coupling extending \(\Pi\) must have that diagonal path law and the original law of \((D_n,H_n)\) for every \(n\).
We distinguish the additional condition
\[
                 \mathcal L(H_n\mid D)=\nu_n\quad
                          \text{almost surely for every } n.           \tag{1}
\]
It allows dependence between different \(H_n\)'s given the path.

Take any prescribed countable family of fixed square expressions built from complex matrix constants and the selfadjoint letters by addition, multiplication, adjoints and arbitrary finite nesting of rectangular Moore–Penrose inverses.
Allow free kernels and singular samples, with the [conventions of the nested probability theorem](Yin_C_F0799_v1.md#statement).
There exists an extension satisfying (1) on which, simultaneously for these expressions, the empirical eigenvalue probabilities converge weakly almost surely through all sizes to their free Brown probabilities.
For each expression use weights \(1/(mn)\) with algebraic multiplicities, where \(m\) is the output order, and normalized free output trace at the free standard semicirculars.
On the same event the potentials centered by their respective unit disk averages converge in every finite local \(L^q,\ 1\le q<\infty\).

One may simultaneously require ordinary local convergence in these norms for the expressions passing the [radius criterion](Yin_C_F0620_v1.md#statement) for a class containing the prescribed array, with all the continuous tests under the corresponding almost sure [envelope bounds](Yin_C_F0620_v1.md#tests), for each of countably many prescribed admissible envelopes.
Here the one-size inputs must satisfy the additional hypotheses of the chosen class.
The extension for the weak limit requires no such hypothesis.
These conclusions do not say that the weak limit holds under **every** extension.

<a id="tests"></a>
## Exact tests for one or every extension

For any Borel one-size errors \(e_n(D_n,H_n)\ge0\) (allowing infinity) and fixed \(\epsilon>0\), put
\[
       A_n=\{e_n>\epsilon\},\qquad
          p_n(d)=\int\mathbf1_{\{e_n(d,h)>\epsilon\}}\,d\nu_n(h).
\]
The following tests use the given \(\Pi\) and these functions, separately at each threshold.
All limits in the table are required for every \(\epsilon=1/j\), \(j\ge1\).
The conclusion tested is \(e_n\to0\) almost surely.

| Quantifier | With (1) | Without imposing (1) |
| --- | --- | --- |
| Some extension | \(p_n(D_n)\to0\) almost surely | \(l_M\to0\) |
| Every extension | \(\sum_n p_n(D_n)<\infty\) almost surely | \(u_M\to0\) |

Here the first cost is on the path space, with expectations under \(\Pi\),
\[
 l_M=\inf\left\{\mathbb E v(D):
    0\le v\le1,\quad \mathbb E[v(D)\mid D_n]\ge p_n(D_n)
                      \text{ a.s. for every } n\ge M\right\}.          \tag{2}
\]
The second uses only finite blocks and sets \(B_n\) in the individual diagonal spaces,
\[
 \begin{split}
 u_{M,N}&=\inf_{B_M,\ldots,B_N}
   \left\{\Pi\Big(\bigcup_{n=M}^N\{D_n\in B_n\}\Big)
        +\sum_{n=M}^N \mathbb E\big[\mathbf1_{\{D_n\notin B_n\}}p_n(D_n)\big]\right\},\\
 u_M&=\sup_{N\ge M}u_{M,N}.                                           \tag{3}
 \end{split}
\]
All sets and functions here may be taken Borel.
For a fixed threshold the maximum probability of infinitely many \(A_n\)'s over extensions without (1) is \(\lim_M u_M\).
Equivalently, \(u_M\to0\) if and only if there are one-size Borel sets \(B_n\) with
\[
 \Pi\{D_n\in B_n\ \text{infinitely often}\}=0,\qquad
       \sum_n\mathbb E\big[\mathbf1_{\{D_n\notin B_n\}}p_n(D_n)\big]
                                                                  <\infty .    \tag{4}
\]
The choices may depend on the threshold.
When there is no prescribed information, take \(D_n\) constant and include all inputs in \(H_n\).
The table then reduces to vanishing probabilities or their summability as in [the exact singularity comparison](Yin_C_F0600_v1.md#marginals).
In particular with no prescribed coupling the independent-size test is equivalent to the test for every coupling.
No universal summability estimate follows from this equivalence.
The conditional extension and finite-block criteria were developed for Yin on 2026-12-27.

<a id="argument"></a>
## Constructing a coupling from conditional masses

On the space of diagonal paths use any functions \(0\le q_n(D)\le1\) satisfying
\[
                         \mathbb E[q_n(D)\mid D_n]=p_n(D_n).           \tag{5}
\]
For a fixed threshold we can realize **any** event indicators with these conditional probabilities given \(D\).
Indeed, given \(D\) and the indicators, use the law \(\nu_n\) restricted and normalized on the indicated side of \(A_n\) with that size's diagonal fixed.
These kernels can, for example, be sampled by taking the first success among independent trials of law \(\nu_n\), separately for each \(n\).
A choice of a zero probability side is null by (5).
Averaging at \(D_n\) gives the full original upper law there.
When \(q_n=p_n(D_n)\) the construction also gives (1).
The same construction works for one deterministic threshold per size, and for indicators sampled jointly on the path space with extra randomness.
Conversely in any extension the conditional probabilities \(q_n=\mathbb E[\mathbf1_{A_n}\mid D]\) satisfy (5).

With (1), summability along almost every path gives finitely many failures by the conditional union bound.
If it fails on a set of positive measure, conditionally independent upper draws give infinitely many failures there almost surely by the product bound on the probability of no failure in a finite interval.
Existence of a successful extension with (1) implies \(p_n(D_n)\to0\) almost surely at each threshold by conditional bounded convergence.
Conversely for such limits choose increasing integers \(M_j\) such that
\[
   \Pi\left\{\sup_{n\ge M_j} p_n^{(j)}(D_n)>2^{-j}\right\}\le2^{-j},
\]
using superscript \(j\) for the threshold \(1/j\).
On \(M_j\le n<M_{j+1}\) use that threshold and \(q_n=p_n^{(j)}(D_n)\).
Then \(q_n\to0\) almost surely.
Take one independent uniform variable on \((0,1)\) and declare failure at \(n\) if it is below \(q_n\).
The indicators vanish eventually almost surely, which suffices for convergence.
The finitely many earlier sizes can use unrestricted independent samples.

Without (1), a successful extension gives an admissible \(v\) in (2) by conditioning the indicator of the union of all failures from \(M\) on the whole path.
Its integral tends to zero.
Conversely if (2) tends to zero at every threshold, choose increasing \(M_j\) and \(v_j\) admissible for threshold \(1/j\) from \(M_j\), with \(\mathbb E v_j\le2^{-j}\).
On the corresponding block take
\[
              q_n=v_j\,\frac{p_n^{(j)}(D_n)}{\mathbb E[v_j\mid D_n]}
\]
with zero value at zero denominator.
This satisfies (5) at the moving threshold and is bounded above by \(v_j\), which tends to zero almost surely.
Use the same single uniform variable construction.
This proves both existence tests.

<a id="finite"></a>
## The maximum union probability on a finite block

The cost inside (3) bounds the probability of the union of the failures from above by separating off the paths whose diagonal hits one of the \(B_n\)'s.
We show equality of the infimum with the maximum union probability.
On the path space look for nonnegative functions \(h_n\), \(M\le n\le N\), with
\[
        \sum_n h_n\le1,\qquad
             \mathbb E[h_n\mid D_n]\le p_n(D_n).
                                                                    \tag{6}
\]
If we have such functions, put disjoint intervals of lengths \(h_n\) consecutively in \([0,1]\) on each path.
Increase each length to
\[
            q_n=h_n+(1-h_n)
             \frac{p_n(D_n)-\mathbb E[h_n\mid D_n]}
                            {1-\mathbb E[h_n\mid D_n]}
\]
with zero added at zero denominator.
This gives (5) with \(h_n\le q_n\le1\).
Extend the intervals to the right on the unit circle, allowing overlaps.
One uniform variable gives union probability at least \(\mathbb E\sum h_n\).
It remains to reach \(u_{M,N}\) by (6).

For each size use successively refining finite Borel partitions of its diagonal space generating the Borel sets, for instance by the first entries of a countable base.
At one refinement step use a vertex for each pair \((n,C)\) of size and cell and a vertex for each atom \(P\) of the common refinement on the path space.
Give a left vertex \((n,C)\) weight \(\mathbb E[\mathbf1_{\{D_n\in C\}}p_n(D_n)]\).
On the right use weight \(\Pi(P)\) for \(P\).
Join \((n,C)\) to the atoms \(P\subseteq\{D_n\in C\}\).
The least total weight of vertices covering every edge is exactly the infimum in (3) restricted to unions of cells.
Indeed let \(B_n\) be the union of the cells at \(n\) whose left vertices are **not** in the cover.
The right vertices adjacent to those cells must all be in the cover and suffice on the right.
This gives precisely the two terms in (3).

On this finite bipartite graph one can put nonnegative masses on the edges summing at each vertex to at most its weight, with total mass equal to the least cover weight.
We detail the reduction to [König's theorem in Goemans, Theorem 1, p. 2](../literature/pdf/Goe07--handout-3.pdf#page=2).
For integer weights replace a vertex by that many copies and an edge by all edges between the corresponding groups.
Zero weight vertices can be covered for free.
A cover in the new graph contains one full group for each original edge with two positive endpoint weights, and conversely full groups of an original cover suffice.
Thus the minimum number of copies in a cover is the least original weight.
For completeness, in a maximum matching of the copies, start at unmatched left vertices and follow unmatched edges to the right and matched ones back.
No unmatched right vertex can be reached since an alternating path to it would increase the matching.
Unreached left vertices and reached right vertices cover every edge and contain exactly one endpoint of each matched edge and no unmatched vertices.
This proves the equality with the matching size.
Count matched edges between groups to get the required masses.
Scaling proves the rational case.
Approximate real weights from below by rationals and pass to a convergent subsequence of edge masses.
The finite minimum of the cover weights is continuous, proving the assertion.

The edge mass from size \(n\) into an atom divided by its probability gives \(h_n\) there, with zero used on null atoms.
These functions satisfy the sum bound, the conditional inequalities integrated over each individual cell, and \(\mathbb E\sum h_n\ge u_{M,N}\).

Pass to a common weakly convergent subsequence in \(L^2(\Pi)\) for these finitely many bounded sequences.
For example use a countable orthonormal basis, diagonal selection for the coefficients and the uniform norm bounds to obtain the limits and convergence against all test functions.
Tests by indicators preserve nonnegativity, the sum bound and the lower bound on the integral.
The conditional inequalities hold for each cell of each fixed partition in the limit since all later partitions refine it.
Approximation by the generating algebras gives (6) on the full one-size spaces.
This proves the finite maximum and hence the asserted interpretation of (3).

<a id="infinite"></a>
## Infinite occurrence

Now \(u_M\) is decreasing in \(M\) and bounds every tail union probability, by increasing the finite upper endpoint.
Choose successive disjoint finite blocks with maximum union probabilities at least \(\lim_M u_M-1/j\) in block \(j\), using (3).
Realize all their optimizing constructions on the same path space, with separate uniform variables and trials for the different blocks.
The probability of infinitely many block unions is at least the limsup of their probabilities, by taking decreasing tail unions.
This attains the upper bound \(\lim_M u_M\).
For (4), if \(u_M\to0\) choose increasing \(M_j\) with \(u_{M_j}\le 2^{-j}\) and use sets costing at most \(2^{1-j}\) on \([M_j,M_{j+1})\).
The sum bound follows directly, and Borel–Cantelli applied to the diagonal unions over blocks gives the first assertion there.
Conversely (4) makes the union cost on every sufficiently late block arbitrarily small.
This completes the proof of the table.

<a id="brown"></a>
## Conditional probabilities for the spectral limits

Almost every path of \(\Pi\) satisfies (D-trunc) with its actual diagonals.
Indeed in each color the independent variables \(X_i=\min\{|W_{j,ii}|^2,1\}\) at size \(n\) have \(\sum_i\mathbb E X_i=o(n)\).
Hence for fixed \(a>0\)
\[
 \Pi\left\{\sum_iX_i>an\right\}
    \le\exp\left(-an+(e-1)\sum_i\mathbb E X_i\right),
\]
which is summable.
Take countably many \(a\downarrow0\).
On each such deterministic path the independent strict upper laws still meet (L-off).
The nested probability theorem applies to these deterministic diagonals, giving convergence of the one-size error probabilities to zero for the weak and centered local conclusions.

Explicitly test the eigenvalue probabilities against a countable uniformly dense family on compact supports in \(C_0(\mathbb C)\), for instance piecewise linear compactly supported functions on rational grids with rational values.
Convergence for these tests gives vague convergence, hence weak convergence to the probability target by cutoffs.
For centered potentials use all integer disks and integer \(q\ge1\), which suffice by restriction and Hölder.
These are Borel tests by the rank strata of the operations, continuity of eigenvalue multisets and integration of the logarithmic kernel.
Combine the absolute errors and norm errors on the countable lists, including all the expressions, as a single sum with weights \(2^{-l}\), \(l\ge1\), truncating each error at one.
Conditional convergence in probability of this sum follows by taking finite heads.
The existence result with (1) applied to this error gives the claimed simultaneous almost sure extension.
The [pathwise tail transfer](Yin_C_F0620_v1.md#transfer) then applies under the additional one-size assumptions in the statement, in this very coupling.
This last application does not require the deterministic diagonal paths to have a separate second moment bound.

## Current assessment

[Selected decision](#decision-path-extension-reviewed)

## Assessment history

### Decision path-extension-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:23 |
| status | open |
| reason | The argument distinguishes unrestricted extensions of a prescribed diagonal path law from extensions preserving each upper law conditional on the path. The finite cover formula, attainment and simultaneous spectral application require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A prescribed diagonal law](#statement) | Simultaneous almost sure extension at all sizes for a countable family of nested expressions. |
| support | [Four tests](#tests) | Some or every extension with or without the additional conditional restriction, and the maximum probability of infinite occurrence. |
| argument | [Conditional masses](#argument) | Construction by restricted independent trials and the existence criteria. |
| argument | [Finite block](#finite) | The maximum union probability by weighted bipartite covers and limiting partitions. |
| argument | [Tail events](#infinite) | Attainment, tail criterion and one-size exceptional sets. |
| argument | [Spectral application](#brown) | Almost sure diagonal truncation, conditional probability limits and simultaneous countable tests. |
| support | [coupling question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Cross-size coupling and pathwise convergence. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence over positions and colors at every size and the two qualitative conditions. |
| dependency | [conventions of the nested probability theorem](Yin_C_F0799_v1.md#statement) | Actual evaluation and the probability limit with deterministic qualifying diagonals. |
| dependency | [radius criterion](Yin_C_F0620_v1.md#statement) | Array classes and additional radius condition for ordinary convergence. |
| dependency | [envelope bounds](Yin_C_F0620_v1.md#tests) | Scope of the pathwise envelopes for fixed laws and arrays. |
| support | [the exact singularity comparison](Yin_C_F0600_v1.md#marginals) | The unconstrained coupling criteria compared here. |
| support | [König's theorem in Goemans, Theorem 1, p. 2](../literature/pdf/Goe07--handout-3.pdf#page=2) | Source attribution for the finite bipartite matching and cover equality, reproved locally before passage to real weights. |
| dependency | [pathwise tail transfer](Yin_C_F0620_v1.md#transfer) | Pathwise tail and disk conclusions in the coupling constructed for the weak limit. |

### Decision path-extension-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:28 |
| status | proved |
| reason | The independent review verifies the four tests, the passage from weighted bipartite covers to the path measures and attainment of the maximum at each fixed tolerance. Conditional one-size convergence supplies a common almost sure extension for the countable family. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [A prescribed diagonal law](#statement) | Simultaneous almost sure extension at all sizes for a countable family of nested expressions. |
| support | [Four tests](#tests) | Some or every extension with or without the additional conditional restriction, and the maximum probability of infinite occurrence. |
| argument | [Conditional masses](#argument) | Construction by restricted independent trials and the existence criteria. |
| argument | [Finite block](#finite) | The maximum union probability by weighted bipartite covers and limiting partitions. |
| argument | [Tail events](#infinite) | Attainment, tail criterion and one-size exceptional sets. |
| argument | [Spectral application](#brown) | Almost sure diagonal truncation, conditional probability limits and simultaneous countable tests. |
| support | [coupling question](../tasks/Yin_T_F0012_v4.md#axis-a-lindeberg) | Cross-size coupling and pathwise convergence. |
| support | [independent Hermitian triangular arrays](../tasks/Yin_T_F0013_v2.md#input-model) | Independence over positions and colors at every size and the two qualitative conditions. |
| dependency | [conventions of the nested probability theorem](Yin_C_F0799_v1.md#statement) | Actual evaluation and the probability limit with deterministic qualifying diagonals. |
| dependency | [radius criterion](Yin_C_F0620_v1.md#statement) | Array classes and additional radius condition for ordinary convergence. |
| dependency | [envelope bounds](Yin_C_F0620_v1.md#tests) | Scope of the pathwise envelopes for fixed laws and arrays. |
| support | [the exact singularity comparison](Yin_C_F0600_v1.md#marginals) | The unconstrained coupling criteria compared here. |
| support | [König's theorem in Goemans, Theorem 1, p. 2](../literature/pdf/Goe07--handout-3.pdf#page=2) | Source attribution for the finite bipartite matching and cover equality, reproved locally before passage to real weights. |
| dependency | [pathwise tail transfer](Yin_C_F0620_v1.md#transfer) | Pathwise tail and disk conclusions in the coupling constructed for the weak limit. |
| review | [Independent review](../audits/reviews/Yin_R_F0810_v1.md#finding) | Independent review of prescribed diagonal paths, extension probabilities and the simultaneous spectral application. |
