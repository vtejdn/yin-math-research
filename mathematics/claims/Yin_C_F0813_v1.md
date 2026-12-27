---
author: Yin
---

# Which configurations obstruct the centered kernel test at the two critical scales

<a id="statement"></a>
## Local failure and two probability questions

For [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) consider [the two centered examples](Yin_C_F0811_v1.md#statement).
Use the real symmetric indicator arrays \(M_j\) with zero diagonals, all strict upper indicators independent at a given size and all with the same probability \(p=d/n\le1/2,\ d\to\infty\).
The letters are \(W_j=(M_j+pI-p\mathbf1\mathbf1^{\mathsf T})/\lambda\), where
\(\lambda=\sqrt{np(1-p)}\).
Use the graph \(G\) of all successes in the example, including letters outside the leading block.
Connect distinct sites at distance at most two in \(G\) to form \(G^2\).
Use \(L_n=\lceil 400\log n/d\rceil\).
The following tests refer only to \(d<8\log n\).
At the remaining sizes declare no local failure, since the [large degree comparison](Yin_C_F0809_v1.md#statement) applies directly.

Use the three differences \(U=M_1-M_2,\ V=M_3-M_4,\ Z_0=M_5-M_6\) and the system
\[
                        Ux+Vy=0,\qquad Vx+(\lambda I+Z_0)y=0 .        \tag{1}
\]
The two cases will be indexed by \(b\).

* At \(b=4\), use (1) alone from [the pencil (22)](Yin_C_F0810_v1.md#integer).
* At \(b=8\), use (1) together with
  \[
       (M_7-M_8)x=(M_9-M_{10})x=(M_{11}-M_{12})y=(M_{13}-M_{14})y=0
  \]
  as in [the bounded free inverse example (29)](Yin_C_F0811_v1.md#third).

Let \(A_n\) mean that some solution on **all** sites, supported on a \(G^2\)-connected set of at most \(L_n\) sites, has \(y\ne0\).
Let \(B_n\) require instead \(\sum_i y_i\ne0\).
At \(b=4\) the event \(A_n\) is exactly failure of [the local condition (23)](Yin_C_F0810_v1.md#exact).
At \(b=8\), almost surely eventually \(B_n\) agrees on the tested sizes with nonvanishing of (30) on the full kernel, by [the localization and decomposition of that kernel](Yin_C_F0811_v1.md#classify).
These eventual identities are for each arbitrary coupling.
They allow the same limiting probabilities and summability criteria, since applying them on independent sizes gives summable probabilities of disagreement by the second Borel–Cantelli lemma.

Use either \(E_n=A_n\) or \(E_n=B_n\).
Define
\[
                    X_n=\left(\frac{\log n}{2b}\right)^{1/3},
         \qquad    Y_n=\left(\frac{2\log n}{b}\right)^{1/3}.           \tag{2}
\]
The following two assertions use \(\lambda=\lambda_n\), in the indicated ranges, with arbitrary deterministic positive errors \(\epsilon_n\to0\) in the lower bounds.

1. For \(\lambda\ge X_n-1/3-\epsilon_n\), define \(T_n=0\) unless there are positive integers \(i\le j\) with
   \[
        ij=\lambda^2,\qquad 0\le i+j-2\lambda<1/4,\qquad s=i+j+2\le L_n .
   \]
   There is at most one pair.
   If present put
   \[
              T_n=\frac{(n)_s(2p)^{s-1}}{(1+\mathbf1_{\{i=j\}}) i!\,j!}
                             e^{-b d s}.                             \tag{3}
   \]
   Then
   \[
                    \Pr(E_n)=1-\exp(-T_n)+o(1).
                                                                    \tag{4}
   \]
   In particular the failure probability tends to zero exactly when \(T_n\to0\).
2. For \(\lambda\ge Y_n-8/3-\epsilon_n\), define \(J_n=0\) unless \(\lambda=2k\) at a positive integer \(k\) with \(s=k+4\le L_n\).
   In this case put
   \[
                  J_n=\frac{(n)_s\,2^{k+3}p^s}{2\, k!}\,e^{-b d s}.    \tag{5}
   \]
   Then for some nonnegative summable sequence \(e_n\) and deterministic \(\eta_n\to0\),
   \[
               |\Pr(E_n)-J_n|\le \eta_n J_n+e_n .                     \tag{6}
   \]
   Consequently \(\sum_n\Pr(E_n)<\infty\) exactly when \(\sum_n J_n<\infty\).

Here \((n)_s=n(n-1)\cdots(n-s+1)\), and \(T_n,J_n\) are zero at the sizes not tested.
Each assertion uses only its own lower bound eventually, and can be restricted to a deterministic subsequence.
The first concerns the probability at a given size.
The second gives eventual absence of failure almost surely under **every** coupling, or infinitely many failures almost surely on independent sizes if the series diverges.
These are criteria on a specified sequence of real degrees, including possible exact resonances.
They were obtained for Yin on 2026-12-27.

In particular summability gives the almost sure spectral conclusions of the two examples by using \(A_n\) at \(b=4\) and \(B_n\) at \(b=8\).
In the latter case the opposite alternative on independent sizes gives the [specified first matching obstruction](Yin_C_F0811_v1.md#failure) infinitely often almost surely.
All such failures here are failures of hypotheses or of matching.
The proofs do not give an example of failure of weak Brown convergence.

<a id="argument"></a>
<a id="count"></a>
## Cost of a connected support with prescribed excess

We may assume the union \(S\) of the actual supports of \(x,y\) is itself connected in \(G^2\).
Indeed components of that union have disjoint closed neighborhoods in \(G\).
Since only differences appear together with the diagonal term, restricting the solution to each component keeps every equation valid on the whole sample.
A nonzero \(y\), or a nonzero sum, occurs on at least one such component.

Put \(s=|S|\).
At each site of \(S\) choose a nonzero variable among \(x,y\).
For \(x\) the active indicators there are those in \(U,V\) and, when imposed, the two additional differences on \(x\).
For \(y\) use \(V,Z_0\) and the additional differences on \(y\).
Their number in either case is \(b\).
For an exterior row a single success from these prescribed active indicators into \(S\), with no other success into it in the entire list of \(g_0\) letters, is impossible.
Indeed one of the equations at that exterior row would have a nonzero term alone.
There are \(b s\) such patterns.
The exclusion holds even if some sites of \(S\) have both variables nonzero.

Use \(h\) for the excess in the graph on \(S\) retaining only nonzero \(U,V,Z_0\) entries, with different labels counted separately.
A \(G^2\)-connected \(S\) is contained in a \(G\)-connected set of \(r\in[s,2s]\) sites, by adding intermediate sites on a spanning tree.
If \(h\ge h_0\) for \(h_0=0,1,2\), the enlarged induced graph of colored successes contains a spanning tree and at least \(h_0\) additional distinct edges with color.
In fact each nonzero difference edge identifies one success and the rank of the binary cycle space cannot decrease on adjoining edges and sites.
Equivalently extend a spanning forest of the difference graph to a tree of the enlarged set before taking the additional edges.

For fixed enlarged set and support and the indicated variable choices, the probability of avoiding all the forbidden exterior rows outside the enlarged set is at most
\[
           (1-bs p(1-p)^{g_0s-1})^{n-r}
                        \le \exp(-b d s+o(1)),                        \tag{7}
\]
independent of the internal edges being required.
The error is uniform since \(sd=O(\log n)\).
Choosing the enlarged set, a subset with one of two labels per included site, and \(r-1+h_0\) colored edges costs at most
\[
           \binom nr 3^r (g_0 r^2)^{r-1+h_0}p^{r-1+h_0}
                \le n^{1-h_0}\exp(C s\log\log n)
\]
including the success probabilities.
Here and below constants can be increased for all sufficiently large \(n\).
The degree assumptions in either range give \(d\gtrsim(\log n)^{2/3}\), \(s\le L_n=O((\log n)^{1/3})\).
Summing over \(r\) gives the bound
\[
              n^{1-h_0}\exp(-b d s+C' s\log\log n)                   \tag{8}
\]
for a support of size \(s\) with \(h\ge h_0\).
For \(h\ge2\) it gives summable probabilities on summing also in \(s\), since \(\sum_n n^{-1}\exp(-c(\log n)^{2/3})<\infty\).

<a id="rigidity"></a>
## Which sizes need the sharp graph bound

Use the [two deterministic extremal bounds](Yin_C_F0812_v1.md#statement) for the restriction of (1) to the support.
A bounded \(s\) is excluded for \(\lambda\to\infty\), since there are finitely many matrices there and each admits only bounded parameters by the same quadratic identity, or by substituting a fixed generalized inverse of \(U\).
For \(h=0\) we have \(s\ge2\lambda+2\), and for \(h=1\) we have \(s\ge\lambda/2+4\).

In the first range the total probability for \(h=1\) tends to zero already by (8).
For \(h=0\) the part with \(s\ge2\lambda+2+1/4\) tends to zero.
Indeed \(d\ge\lambda^2\), and at \(\lambda=X_n-1/3-\epsilon_n\)
\[
                 b\lambda^2(2\lambda+2)=\log n+o((\log n)^{2/3}).
\]
The left side increases with \(\lambda\).
The extra \(1/4\) in the size therefore saves a fixed positive multiple of \((\log n)^{2/3}\) in the exponent, dominating all the errors and the number of sizes in (8).
Thus only the first near-equality in the deterministic result needs to be counted.
It forces exactly the pair and signs tested in (3).
Uniqueness follows since the interval forces the integer sum and the product is known.

In the second range the \(h=0\) bounds are summable, since the leading term \(2b\lambda^3\) in the cost is at least \((4-o(1))\log n\).
At \(\lambda=Y_n-8/3-\epsilon_n\) we have
\[
                  b\lambda^2(\lambda/2+4)=\log n+o((\log n)^{2/3}).
\]
For \(h=1\) the part with \(s\ge\lambda/2+4+1/16\) therefore costs at most \(n^{-1}\exp(-c(\log n)^{2/3})\) after summing (8) in \(s\), again summable.
What remains has exactly the second near-equality shape with \(\lambda=2k\).
This gives the test on the integer and the support size in (5).

<a id="shapes"></a>
## Counting the two signed shapes with exterior equations

For one indicated shape assign \(x\) to its \(U\) sites and \(y\) to all its leaves.
The [kernel entries in the extremal cases](Yin_C_F0812_v1.md#solutions) imply that **these** coordinates must be nonzero in any solution witnessing the given shape.
Thus (7) applies with these fixed choices without a factor for the other possible nonzero coordinates.
Test all exterior sites by taking \(r=s\).
Each sign on an indicated edge specifies one success in the corresponding pair of indicators.
For an upper bound impose the specified successes and the absence of the forbidden exterior rows.
For a lower construction impose the specified successes and require every remaining active indicator at every assigned site to be zero on all edges incident to that site, including edges internal to \(S\).
Activation is according to the assigned coordinate as in (7).
Thus at each site \(b\) letters are tested.
This allows arbitrary indicators in the inactive letters at a pair where both endpoints permit it.
The probability of this particular configuration with all the indicated absences is
\[
                        p^e(1-p)^{b s(n-s)+O(s^2)}
                            =p^e e^{-b d s+o(1)},                     \tag{9}
\]
where \(e=s-1\) or \(s\) is the edge count.
The error is uniform and the upper bound just given differs by a factor at most \(1+o(1)\).
The solution with just the assigned coordinates from the deterministic result now satisfies the full equations.
In fact other indicators multiply only zero coordinates in those equations.
The support is connected already by the specified edges.
To witness \(B_n\), keep the sign choices for which that solution has nonzero sum.
This loses a fraction \(o(1)\) of the choices, since the signs on the \(V\) edges run independently over both possibilities and the sets grow.

For the first shape choose the two centers and the two leaf sets in
\[
                          \frac{(n)_s}{(1+\mathbf1_{\{i=j\}}) i!\,j!}
\]
ways.
When \(i<j\) the smaller side specifies the first center.
There are \(2^{s-1}\) sign choices.
For the second shape choose the site where the fourth vertex attaches to the triangle, the other two triangle sites as an unordered pair, the fourth vertex and the leaf set in \((n)_s/(2\,k!)\) ways.
There are four sign choices on the triangle with positive product and two on the additional edge, followed by \(2^k\) on the leaves.
This gives mean counts \((1+o(1))T_n\) and \((1+o(1))J_n\) for the corresponding lower constructions.
Moreover, the probability of any near-equality witness without a lower configuration is at most \(o(T_n)\) or \(o(J_n)\), respectively.
Indeed take the difference between the upper event and the included lower event for each signed configuration, summing also the upper probabilities for any omitted sign choices.
This bound may be used for either event under test.

<a id="overlap"></a>
## Occurrence probabilities

For either lower construction distinct configurations of that same shape cannot occur with intersecting vertex sets.
To see this retain the raw letter labels.
All indicators of letters three and four are tested at every assigned site.
An occurrence therefore has the specified, completely isolated \(V\) stars in these two letters.
The leaf counts tend to infinity in both cases.
In the first case this follows from \(ij=\lambda^2\) and \(i+j=2\lambda+O(1)\).
A shared vertex then identifies a shared center or, for the second shape, can be a site with degree zero in these two letters, which must be on the triangle.
At a shared leaf the center is forced as well.
At every designated \(x\) site the indicators of letters one and two are tested on **all** its incident edges.
They identify the full \(U\) edge or the full triangle with its additional edge, including the center with the \(V\) leaves in the second shape.
Consequently all the \(x\) sites, then all the leaves and edge signs, agree.
This proves the claim of incompatibility apart from the identical configurations already counted without repetitions.

For any fixed number \(l\) of disjoint configurations the joint probability is their product times a factor between one and \((1-p)^{-O(l^2 s^2)}=1+o(1)\).
Only absence requirements between different supports may have been counted twice.
The share of ordered lists with intersecting sets in the product of the individual probabilities is \(O(l^2 s^2/n)=o(1)\), by symmetry of each support under site permutations.
If \(Z\) counts the lower configurations in one case and \(m_n=\mathbb E Z\), we have thus proved
\[
                        \mathbb E(Z)_l=(1+o(1))m_n^l
\]
for each fixed positive \(l\), with the zero-mean case understood directly.

If \(m_n\to\infty\), the variance bound with \(l=2\) gives \(\Pr(Z>0)\to1\).
Along any subsequence with \(m_n\) bounded, the alternating upper and lower inclusion-exclusion sums for \(\Pr(Z=0)\) give
\(\Pr(Z=0)=\exp(-m_n)+o(1)\).
Indeed the sums through any fixed even or odd order bound the probability from the respective sides by expanding on each integer value of \(Z\).
Their limiting error from truncating the exponential series can be made arbitrarily small uniformly for bounded \(m_n\).
For \(m_n\to0\) the first two bounds give \(\Pr(Z>0)=(1+o(1))m_n\).

This proves (4), using the lower configurations alone when their mean diverges, and otherwise the comparison of the two counts and the negligible probabilities from (8).
For (5), \(J_n\le n^{-1+o(1)}\) follows from the parameter lower bound and \(s=O((\log n)^{1/3})\) when the shape is possible.
Thus the small-mean estimate, the \(o(J_n)\) bound and the summable remainder from (8) prove (6).
The coupling assertions follow from the two Borel–Cantelli lemmas and the indicated spectral and matching implications of the kernel conditions.

## Current assessment

[Selected decision](#decision-configurations-reviewed)

## Assessment history

### Decision configurations-candidate

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:50 |
| status | open |
| reason | The two proposed tests separate loss of probability from summability by using all mandatory active edges, tree configurations and a configuration with one cycle. The support union, inactive letters, occurrence counts and interfaces to the actual examples need independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two probability criteria](#statement) | Detection at one size and summability in the indicated parameter ranges, for nonzero second coordinate or nonzero sum. |
| argument | [Connected supports](#argument) | Mandatory indicator incidences at each vertex, exterior row cost and graphs with excess edges. |
| argument | [Size bounds](#rigidity) | The two parameter windows and the vanishing or summable contributions from other support sizes. |
| argument | [Witness counts](#shapes) | Sign choices, inactive letters, exterior equations and comparison with exact isolated configurations. |
| argument | [Overlaps](#overlap) | Incompatibility on intersecting sets, factorial moments, the exponential probability and the summability error. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Coupling of sizes and singular evaluations. |
| dependency | [the two centered examples](Yin_C_F0811_v1.md#statement) | Input conventions and scope of the two centered models. |
| dependency | [large degree comparison](Yin_C_F0809_v1.md#statement) | Spectral comparison on the remaining sizes. |
| dependency | [the pencil (22)](Yin_C_F0810_v1.md#integer) | Leading block for the first system. |
| dependency | [the bounded free inverse example (29)](Yin_C_F0811_v1.md#third) | Leading block and additional four equations of the second system. |
| dependency | [the local condition (23)](Yin_C_F0810_v1.md#exact) | Local condition with all exterior rows and the spectral implication. |
| dependency | [the localization and decomposition of that kernel](Yin_C_F0811_v1.md#classify) | Small support reduction and spectral sufficiency for the actual kernel sum. |
| dependency | [specified first matching obstruction](Yin_C_F0811_v1.md#failure) | Matching obstruction when the sum fails to vanish. |
| dependency | [two deterministic extremal bounds](Yin_C_F0812_v1.md#statement) | Extremal sizes and rigidity in the two excess cases. |
| dependency | [kernel entries in the extremal cases](Yin_C_F0812_v1.md#solutions) | Mandatory nonzero coordinates, realized solutions and the fraction of useful sign choices. |

### Decision configurations-reviewed

| Field | Value |
| --- | --- |
| date | 2026-12-27T19:57 |
| status | proved |
| reason | The independent review verifies the active indicator counts, the role of the exterior equations, exact symmetry and sign factors, and the separate vanishing and summable remainders. Failure of the resulting matching test does not disprove weak convergence. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Two probability criteria](#statement) | Detection at one size and summability in the indicated parameter ranges, for nonzero second coordinate or nonzero sum. |
| argument | [Connected supports](#argument) | Mandatory indicator incidences at each vertex, exterior row cost and graphs with excess edges. |
| argument | [Size bounds](#rigidity) | The two parameter windows and the vanishing or summable contributions from other support sizes. |
| argument | [Witness counts](#shapes) | Sign choices, inactive letters, exterior equations and comparison with exact isolated configurations. |
| argument | [Overlaps](#overlap) | Incompatibility on intersecting sets, factorial moments, the exponential probability and the summability error. |
| support | [singular evaluations of Axis B](../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Coupling of sizes and singular evaluations. |
| dependency | [the two centered examples](Yin_C_F0811_v1.md#statement) | Input conventions and scope of the two centered models. |
| dependency | [large degree comparison](Yin_C_F0809_v1.md#statement) | Spectral comparison on the remaining sizes. |
| dependency | [the pencil (22)](Yin_C_F0810_v1.md#integer) | Leading block for the first system. |
| dependency | [the bounded free inverse example (29)](Yin_C_F0811_v1.md#third) | Leading block and additional four equations of the second system. |
| dependency | [the local condition (23)](Yin_C_F0810_v1.md#exact) | Local condition with all exterior rows and the spectral implication. |
| dependency | [the localization and decomposition of that kernel](Yin_C_F0811_v1.md#classify) | Small support reduction and spectral sufficiency for the actual kernel sum. |
| dependency | [specified first matching obstruction](Yin_C_F0811_v1.md#failure) | Matching obstruction when the sum fails to vanish. |
| dependency | [two deterministic extremal bounds](Yin_C_F0812_v1.md#statement) | Extremal sizes and rigidity in the two excess cases. |
| dependency | [kernel entries in the extremal cases](Yin_C_F0812_v1.md#solutions) | Mandatory nonzero coordinates, realized solutions and the fraction of useful sign choices. |
| review | [Independent review](../audits/reviews/Yin_R_F0817_v1.md#finding) | Independent review of the two sharp configuration probabilities and their relation to the realized kernels. |
