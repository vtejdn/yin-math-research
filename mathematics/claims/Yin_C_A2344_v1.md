---
author: Yin
---

# Entropy of the distinct end points in a scaled Gram identity

I obtained this restriction for Yin on 29 December 2026 UTC on [S49](../strategies/Yin_S_A0049.md#route) for torsion-free [A0006](../tasks/Yin_T_A0006_v2.md#contract).
[C2341](Yin_C_A2341_v1.md#decision-reviewed-strict-gram-test) iterates a product by squaring when the middle factors can be interchanged.
Here a compression of the **inverse** Gram matrix works without that interchange.
The cost of cutting off the small spectrum of an end point is paid only once, regardless of how many paths reach it.
In the case of periods two and three this increases the necessary tail constant of [C2339](Yin_C_A2339_v1.md#decision-reviewed-critical-angles) by a factor greater than twelve.

## Statement

### The walk and the loss

Use a finite von Neumann algebra with a faithful normal tracial state \(\tau\).
Take an injective positive contraction \(X\), two trace preserving normal \(*\)-automorphisms \(\varphi,\psi\) and elements \(U,V\) satisfying
\[
            X=e^d UV^*,\qquad UU^*=\varphi X,\quad VV^*=\psi X,
                         \qquad d>0.                                 \tag{1}
\]
In particular this covers \(AA^*=\lambda\,\varphi(A)\psi(A)^*\) with \(A\) injective and \(|\lambda|>1\), after a common normalization and absorption of the phase.
For the [ordinary group-ring proposal](Yin_C_A2015_v1.md#why-look-at-the-two-products) take the normalized regular matrix trace.
No finite support hypothesis is needed here.

Let \(g\) start at the identity and at each step replace it by \(g\varphi\) or \(g\psi\) with equal probabilities, independently.
The action on \(X\) uses composition in the displayed order.
At a vertex \(g\) the matrix is \(gX\).
The following stopping rules suffice.

* In a finite full binary tree follow the letters until reaching a leaf.
* More generally use a finite set of active states with a designated starting state and two equally likely transitions at each active state, allowing repetitions and cycles.
  Each state, including each terminal state, carries a fixed translate of \(X\), the starting state carrying \(X\).
  The successors of a state carrying \(gX\) must carry \(g\varphi X,g\psi X\) for some representative \(g\) of that state.
  Assume absorption almost surely from every active state.

Let \(m\) be the expected number of steps and \(p_i>0\) the terminal probabilities after combining all identical terminal matrices.
Write \(H(p)=\sum p_i\log(1/p_i)\), with natural logarithms, and
\[
    F(t)=\tau\mathbf1_{[0,e^{-t})}(X),\qquad
    L_T=\int_0^T F(t)\,dt,\qquad D=md.
\]
Then at every \(T\ge D\),
\[
 \boxed{\quad D+L_{T-D}\ \le\ \sum_i p_i L_{T/p_i} .\quad}              \tag{2}
\]
If \(m>0\), we have \(H(p)>0\) and
\[
     \limsup_{T\to\infty} T F(T)
          \ \ge\ \liminf_{T\to\infty}\frac{L_T}{\log T}
          \ \ge\ \frac{md}{H(p)} .                                   \tag{3}
\]
At fixed depth \(n\), let \(H_n\) denote the entropy of the random **automorphism**, before any further identifications on \(X\).
Then (3) gives the bound \(d/h\) with \(h=\lim H_n/n=\inf H_n/n\), interpreted as infinity when \(h=0\).

Already \(h\le\log 2\).
If **any two different words in the two forward letters**, allowing the empty word, have the same value on \(X\), the lower bound for the liminf in (3) is strictly greater than \(d/\log 2\).
Thus the critical rate in C2339 for (1) requires a free positive orbit on the single matrix \(X\).

### Restrictions without a prescribed tail

There cannot be stopping rules as above with unbounded \(m\) and a bounded number of distinct terminal matrices.
In particular (1) is impossible if the two automorphisms generate a virtually cyclic group.
This exclusion applies also to nonnormal factors in the group-ring example.

For commuting \(\varphi,\psi\) one necessarily has
\[
                     \limsup_{t\to\infty} t^{1/3}F(t)>0 .             \tag{4}
\]
For \(\varphi^2=\psi^3=1\), put
\[
   v=(\sqrt{17}-1)/4,\qquad u=1/(2-v^2),\qquad z=u/(1+u),
   \qquad h_0=\tfrac12\left((1-2z)\log(1/u)
                           +(1-3zv^2)\log(1/v)\right).
\]
Then
\[
     \liminf_{T\to\infty} L_T/\log T\ \ge\ d/h_0,
                 \qquad h_0<(\log 2)/12 .                           \tag{5}
\]
Here \(h_0\) is the exact entropy rate of this walk on \(C_2*C_3\) itself.
The improvement uses the single Gram matrix in (1).
It does not assert (5) for [two different initial factors with those periods](Yin_C_A1922_v1.md#a-bounded-commutative-realization-of-the-discrepancy).
Nor do we claim optimality of (4) or (5), or existence of a finite group-ring solution.

## Argument

### Compressing one inverse at all the states

For a projection \(Q\) and a translate \(Y\) of \(X\), suppose \(Y^{-1/2}Q\) is bounded.
Write
\[
  C_Q(Y)=(Y^{-1/2}Q)^*(Y^{-1/2}Q),\qquad
  b_Q(Y)=\tau\log_Q C_Q(Y),
\]
where the logarithm is in the corner with identity \(Q\), with the original trace.
Use zero trace for the zero corner.
Here \(C_Q(Y)\ge Q\).
All products of affiliated operators use the closed operations in \(L^0(\mathcal M)\), as in [C2319](Yin_C_A2319_v1.md#two-finite-computations).
In particular boundedness of the product with \(Q\) puts the range of \(Q\) in the domain of the closed operator by closedness and density.

For a transition as in (1) suppose the compressions at all three states are defined.
Both \(U,V\) have full support on either side by finiteness.
In the corner,
\[
       (V^{-1}Q)^*(U^{-1}Q)=e^d C_Q(X),\qquad
       (U^{-1}Q)^*(U^{-1}Q)=C_Q(\varphi X)
\]
and the last formula also holds with \(V,\psi\).
The inverses multiplied by \(Q\) are bounded by polar decomposition.
Normalize the two columns \(U^{-1}Q,V^{-1}Q\) on the right by the inverse square roots of their corner Grams.
Their cross product is an invertible contraction in the corner.
Bounded log determinant multiplicativity and the nonpositive log determinant of the contraction give
\[
       b_Q(X)+d\,\tau Q\ \le\
                    \tfrac12(b_Q(\varphi X)+b_Q(\psi X)).              \tag{6}
\]
We use the [finite tracial version of FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation), scaling the corner trace back.
The same reasoning applies to each translated equation, with the **same** \(Q\) throughout.
Neither invariance of \(Q\) nor a determinant of an unbounded inverse is required.

The absorption time has finite mean since from each of the finitely many active states there is a path to a terminal state, giving a uniform positive chance of absorption in a bounded number of steps.
Summing (6) until absorption gives
\[
               b_Q(X)+D\,\tau Q\le\sum_i p_i b_Q(Y_i),               \tag{7}
\]
where \(Y_i\) are the terminal matrices.
Indeed the expectation telescopes up to each bounded time and the state values are bounded for this fixed \(Q\).

### Paying once for each terminal matrix

Put \(a=1-\tau Q\).
For \(s\ge0\), the spectral count above \(e^s\) of \(C_Q(Y)\) is between
\[
                    (F(s)-a)_+\quad\text{and}\quad F(s).
\]
For the lower bound intersect \(Q\) with the spectral space of \(Y\) below \(e^{-s}\).
On the intersection the quadratic form is strictly above \(e^s\) on unit vectors.
For the upper bound intersect the upper space of the compression with the complementary spectral space of \(Y\).
This intersection is zero.
Both dimension comparisons follow from the trace inequality for intersections, obtained by polar decomposition of the projection of one space onto the complement of the other.

Consequently \(b_Q(X)\ge L_{T-D}-(T-D)a\).
For a terminal matrix use \(s_i=T/p_i\) and require
\(Q\le\mathbf1_{[e^{-s_i},1]}(Y_i)\).
The compression then has no spectrum above \(e^{s_i}\), and its count above \(e^s\) for \(0\le s<s_i\) is at most \(F(s)-F(s_i)\), by the upper comparison inside this spectral space.
Thus
\[
                       b_Q(Y_i)\le L_{s_i}-s_i F(s_i).
\]
Take \(Q\) the meet of the indicated terminal projections and the spectral projections above or at \(e^{-R}\) at all active states.
For \(k\) active states, \(a\le\sum_i F(s_i)+kF(R)\).
Substitute in (7) to get
\[
     D+L_{T-D}\le T a+\sum_i p_i L_{s_i}-T\sum_i F(s_i).
\]
As \(R\to\infty\), \(F(R)\to0\) by injectivity.
This proves (2), even when the terminal projections do not commute.

### Consequences of the inequality

For a fixed rule with \(D>0\), \(L_T-L_{T-D}\to0\).
Thus (2) forces at least two terminal values.
Put \(f(s)=L_{\exp s}\), \(h_i=\log(1/p_i)\) and \(h_*=\max_i h_i\).
For \(s\) large enough,
\[
                 D-o(1)\le\sum_i p_i(f(s+h_i)-f(s)).
\]
Integrate from a fixed sufficiently large point to \(R\).
The right side is at most \(H(p) f(R+h_*)\) by nonnegativity and monotonicity.
Dividing by \(R\) gives the second inequality of (3).
The first follows by integrating the eventual bound \(F(t)\le C/t\) for any \(C\) strictly above a finite limsup.

Combining terminal probabilities decreases entropy strictly for each genuine merge, by splitting the logarithm into the logarithm of the total mass and that of a conditional probability.
The product law on independent steps has additive entropy.
Hence \(H_{n+k}\le H_n+H_k\), giving the limit formula by writing \(n\) in blocks of a fixed length with bounded remainder.
Applying (3) for every \(n\) proves the rate bound.

If two incomparable words for the prefix order agree on \(X\), terminate the tree on those words, completing other branches at the larger of the two lengths.
Before merging the leaf entropy is \(m\log 2\) since a leaf of length \(j\) has probability \(2^{-j}\).
The merge gives a strict improvement.
If the words are comparable, cancel the common prefix to obtain a nonempty word fixing \(X\).
Follow this word, terminating at the first deviation, and on completing the word restart from the starting state.
This is a finite absorbing rule of the prescribed type.
For word length \(k\) put \(a=2^{-k}\).
The expected length is \(2\) since the conditional probability of stopping at each next step is \(1/2\).
The probabilities of termination at the respective positions are \(2^{-j}/(1-a)\), \(1\le j\le k\), before possible mergers.
Their entropy is strictly less than \(2\log 2\), since the mean of the final position is at most the mean total length and \(\log(1-a)<0\).
This also gives strict improvement, or impossibility if all mass merges.

For at most \(N\) terminal values, (2) at \(T=D\) gives
\[
                            D\le L_{ND}.                              \tag{8}
\]
Indeed \(L\) is concave and \(\sum_i p_i D/p_i\le ND\).
Since \(L_s=o(s)\), (8) excludes unbounded mean duration at fixed \(N\).
On a finite group of automorphisms deterministic depths already give the contradiction.
In an infinite virtually cyclic group write each element uniquely as \(t^\ell r\) with \(t\) generating a finite index infinite cyclic subgroup and \(r\) a chosen right coset representative, taking \(1\) for the identity coset.
Right multiplication by either step changes \(\ell\) by a uniformly bounded amount.
Use the intervals \(|\ell|\le n\) as finite sets of active states.
If the positive semigroup is finite use deterministic depths.
Otherwise from each interior point there is a positive path out of this finite set by cancellation and infinitude.
Use just the first exit, which therefore has finite mean.
The end points lie within bounded distance in the integer coordinate of the two ends of the interval and the mean exit time tends to infinity.
This contradicts (8).

For commuting automorphisms retain the binomial probabilities \(p_j=2^{-n}\binom nj\) at depth \(n\), with no need to identify further equalities.
Inequality (2) still holds with labels left separate, by the same proof or by monotonicity of \(L\).
One has \(\sum_j p_j^{1/3}\le C(n+1)^{1/3}\).
Indeed apply Hölder with exponents \(3,3/2\) to \((p_j w_j)^{1/3} w_j^{-1/3}\) for \(w_j=1+(j-n/2)^4/n^2\).
The sum of \(p_j w_j\) is bounded by expansion of the fourth moment of a sum of independent centered fair bits, where only equal or paired indices survive.
Also \(\sum w_j^{-1/2}=O(\sqrt n)\) by summing in bands of width \(\sqrt n\).
If \(F(t)=o(t^{-1/3})\), then \(L_t=o(t^{2/3})\).
At \(D=T=nd\), (2) would give \(nd\le o(n^{2/3})\sum_j p_j^{1/3}=o(n)\).
This proves (4).

### The rate for two and three

Write \(a,b\) for the two generators of \(C_2*C_3\) and \(G_n\) for the product after \(n\) letters.
Use reduced words with alternating syllables from \(\{a\}\) and \(\{b,b^2\}\).
Equivalently one may define this group by prepending the generators to the set of reduced words with cancellation inside the first syllable.
Those permutations have the required periods, and a reduced product sends the empty word to that word, proving uniqueness.

Give syllables \(a,b,b^2\) weights \(u,v,v^2\), respectively.
Let \(w(g)\) be the product of those weights, with \(w(1)=1\).
The identities
\[
       u(2-v^2)=1,\qquad v(2-u)=1,\qquad u(v+v^2)=1
\]
give
\[
        \tfrac12\big(w(a^{-1}g)+w(b^{-1}g)\big)=w(g)
                       \qquad(g\ne1).                                \tag{9}
\]
This follows by inspecting the first syllable.
At \(1\) the left side is \((u+v^2)/2<1\).
For any fixed \(g\), condition on successive steps of \(w(G_n^{-1}g)\).
Its conditional expectation decreases by the fixed positive defect in (9) at visits to \(g\) and is unchanged otherwise.
Thus each fixed point has finite expected visits and the probability of ever visiting \(g\) is at most \(w(g)\), by stopping at the first visit or time \(n\) and then taking the limit.

Almost surely the first syllable eventually stabilizes, since it can only change at bounded length.
Denote the three limit probabilities by \(z_a,z_b,z_{b^2}\).
To end up beginning with any of the three syllables requires first visiting the corresponding one-syllable word.
After that first visit the remaining infinite walk has the original law, by conditioning on each possible first visit time.
The ultimate first syllable remains the specified syllable exactly when the walk from this fresh start ultimately begins in the other factor.
Otherwise the two first syllables in the same factor either change the syllable or cancel it and expose the other factor, since the length tends to infinity.
Hence
\[
    z_a\le u(1-z_a),\qquad z_b\le v z_a,\qquad z_{b^2}\le v^2 z_a .
\]
They must be equalities since the probabilities sum to one and \(z(1+v+v^2)=1\).
The last syllable at each time has the same distribution as the first, by reversing the independent letters, which reverses the order of the syllables.

Let \(J_n\) be the entropy of \(G_n\).
We have
\[
   \mathbb E[-\log w(G_n)]\le J_n\le
                        \mathbb E[-\log w(G_n)]+O(\log(n+1)).
\]
The lower bound uses the hitting probability estimate.
For the upper bound apply concavity of \(\log\) to the ratio of \(w\) to the point probabilities on the support.
The sum of the weights through syllable length \(n\) is \(O(n+1)\), since the total for each pair of alternating syllables with prescribed initial factor is \(u(v+v^2)=1\).

Appending \(a\) increases the negative log weight by \(\log(1/u)\) except for a last \(a\), when it decreases by this amount.
Appending \(b\) increases it by \(\log(1/v)\) except for a last \(b^2\), when it decreases by twice this amount.
The mean increment therefore tends to \(h_0\), proving \(J_n/n\to h_0\).
For the strict numerical comparison one has
\(0.7807<v<0.7808,\ 0.7191<u<0.7194,\ z>0.418\)
by squaring or substitution.
The exponential series gives \(\log(1/u)<0.331,\ \log(1/v)<0.249\) by retaining terms through degree three, and \(\log 2>0.69\) by integrating the first two terms of \(2/(1-s^2)\) from zero to \(1/3\).
These bounds give \(h_0<0.69/12\).
A quotient cannot increase the entropy at any depth.
This proves (5).

## Current assessment

[Selected decision](#decision-reviewed-gram-entropy)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:05 |
| status | open |
| reason | Independent verification is pending for the inverse compressions, the stopping rules and the entropy bounds. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All stopping rules, entropy and tail estimates, orbit exclusions and periods. |
| argument | [Argument](#argument) | Compression, finite absorption, common cuts, growth and entropy calculation. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Log determinant products of bounded invertibles in corners. |
| support | [C2319](Yin_C_A2319_v1.md#decision-reviewed-middle-subgroups) | Affiliated inverse convention. |
| support | [C2341](Yin_C_A2341_v1.md#decision-reviewed-strict-gram-test) | Finite support obstruction and scaled Gram setting. |
| support | [C2339](Yin_C_A2339_v1.md#decision-reviewed-critical-angles) | Earlier one-step tail constant. |
| support | [C2015](Yin_C_A2015_v1.md#decision-reviewed-incidence-obstructions) | Ordinary product proposal. |
| support | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Different factors with the same periods. |

### Decision reviewed-gram-entropy

| Field | Value |
| --- | --- |
| date | 2026-12-29T14:10 |
| status | proved |
| reason | I accept the bounds and exclusions under (1) after independent verification. For the ordinary product the specialization takes the second factor to be the adjoint of the first. Distinct initial factors remain open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All stopping rules, entropy and tail estimates, orbit exclusions and periods. |
| argument | [Argument](#argument) | Compression, finite absorption, common cuts, growth and entropy calculation. |
| dependency | [FK52](../audits/literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Log determinant products of bounded invertibles in corners. |
| support | [C2319](Yin_C_A2319_v1.md#decision-reviewed-middle-subgroups) | Affiliated inverse convention. |
| support | [C2341](Yin_C_A2341_v1.md#decision-reviewed-strict-gram-test) | Finite support obstruction and scaled Gram setting. |
| support | [C2339](Yin_C_A2339_v1.md#decision-reviewed-critical-angles) | Earlier one-step tail constant. |
| support | [C2015](Yin_C_A2015_v1.md#decision-reviewed-incidence-obstructions) | Ordinary product proposal. |
| support | [C1922](Yin_C_A1922_v1.md#decision-reviewed-orbit-products) | Different factors with the same periods. |
| review | [R2311](../audits/reviews/Yin_R_A2311_v1.md#finding) | Full independent review of the corner calculation, finite stopping, the entropy rate and the stated interfaces. |
