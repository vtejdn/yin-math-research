---
author: Yin
---
# Counting solutions of subgroup constraints on random graph covers

A graph carries a finite group on each edge and a subgroup of the incident product at each vertex.
On a random cover the exponential growth rate of the number of solutions is a finite maximum over subgroups of the edge groups.
It is also the best lower bound per sheet over all covers.
For linear equations this gives ranks of random permutation matrices with fixed matrix coefficients over finite fields and finite rings.

I developed this application of the exact spectrum to finite models for Yin on 21 December 2026 UTC in [A0005](../tasks/Yin_T_A0005_v1.md#contract) and [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
Two related constructions are [Vontobel's counts for empirical distributions on covers](../literature/pdf/Von13--arxiv-v2.pdf#page=14) and [Arıkan's combination and splitting of binary channels](../literature/pdf/Ari09--arxiv-v5.pdf#page=2).
We derive the bounds below directly.
The step specific to subgroup constraints is an extremum argument with conditional entropy.

## Statement

### Finite groups on edges

Let a finite multigraph have vertex set \(V\) and edge set \(E\).
At vertex \(v\) write \(\partial v\) for the list of incidences, with two for a loop.
Give each edge \(e\) a finite group \(G_e\) and each vertex a subgroup
\[
                    R_v\le\prod_{i\in\partial v}G_{e(i)} .
\]
An assignment attaches a letter in \(G_e\) to each edge and must give an element of \(R_v\) at each vertex.
No commutativity is required.

Take \(N\ge1\) copies of each vertex.
Choose a bijection of the \(N\) first ends to the \(N\) second ends at every edge to form a cover.
Use \(Z_N\) for the number of assignments satisfying all the lifted constraints.
For a family of subgroups \(H_e\le G_e\) put \(R_v(H)=R_v\cap\prod_{i\in\partial v}H_{e(i)}\).
With natural logarithms set
\[
        D=\max_{(H_e)}
             \left(\sum_v\log|R_v(H)|-\sum_e\log|H_e|\right).
\]
Then \(\log Z_N\ge ND\) for **every** choice of bijections.
For independent uniform bijections
\[
      e^{ND}\le \mathbb E Z_N\le (N+1)^c e^{ND},\qquad
           c=\sum_v |R_v|+\sum_e |G_e|.                           \tag{1}
\]
In particular the probability of \(\log Z_N\ge ND+t\) is at most \((N+1)^c e^{-t}\).
The normalized logarithm converges to \(D\) in mean and almost surely along the positive integers, for any coupling of the experiments at different sizes.
The infimum over all finite covers of the logarithm per sheet is \(D\).

There is an exact entropy formula.
Take probability distributions on the \(R_v\) whose marginal on each edge is the same at both ends.
Write \(h_v,h_e\) for their entropies and those of the edge marginals.
Then
\[
                 \max\left(\sum_v h_v-\sum_e h_e\right)=D .          \tag{2}
\]
There is a maximizer uniform on subgroups, with equality of the projected subgroups at the ends of every edge.

### The linear case

Let \(U,W\) be finite abelian groups and \(B_0,\ldots,B_g:U\rightarrow W\) homomorphisms.
For any permutations \(P_1,\ldots,P_g\) of \(N\) letters put \(P_0=I\) and
\[
      L_N=\sum_{i=0}^g P_i\otimes B_i:U^N\rightarrow W^N,\qquad
      D_B=\max_{H\le U}\left(\log |H|-\log\big|\sum_i B_i H\big|\right).
\]
Here the notation means apply \(B_i\) at every position and permute the copies.
All the assertions for \(Z_N\) in (1) hold for \(|\ker L_N|\) with \(D=D_B\) and the graph described below.

In particular let \(S\) be a unital ring, \(M\) a nontrivial finite left \(S\)-module, and \(\rho\) the rank on \(S\) given by
\[
                \rho(X)=\frac{\log|\operatorname{im}X_M|}{\log|M|}.
\]
Take \(U=M^b,\ W=M^a\) and matrices \(B_i\) over \(S\).
With \(F\) free on \(x_1,\ldots,x_g\) commuting with \(S\), write \(\rho_F\) for the greatest normalized Sylvester rank extending \(\rho\).
For \(L=B_0+\sum_{i=1}^g B_i x_i\) one has
\[
    \boxed{\quad b-\rho_F(L)=D_B/\log |M| .\quad}                    \tag{3}
\]
The maximum can be taken over **all additive subgroups**, even when the entries act by a proper subring of the additive endomorphisms.
At an optimum it suffices to take the solutions on \(M\) of a finite projected system over \(S\).
Over a finite field acting on itself it suffices to take vector subspaces.

For independent uniform permutations and any fixed matrix \(Z\) over \(S[F]\), including inverse letters, one has
\[
  0\le \rho_F(Z)-N^{-1}\rho(Z(P)),\qquad
  \Pr\big\{\rho_F(Z)-N^{-1}\rho(Z(P))\ge t/N\big\}
                           \le (N+1)^{c_Z}|M|^{-t}                 \tag{4}
\]
for \(t\ge0\), with a finite \(c_Z\) independent of \(N\).

## Argument

### Matching the ends

Restrict all half-edge labels to \(H_e\).
In the product group of all these labels, take the subgroup of assignments satisfying the vertex conditions and the subgroup satisfying the matches.
They have orders \(\prod_v |R_v(H)|^N\) and \(\prod_e |H_e|^N\), respectively.
The ambient order is \(\prod_e |H_e|^{2N}\).
The order of the intersection is at least the product of the orders divided by the ambient order, by counting their set product.
Maximize to obtain the deterministic lower bound.

For an empirical distribution \(\mu=(n_i/N)\) on \(q\) letters let \(T_N(\mu)=N!/\prod_i n_i!\).
Write \(h\) for Shannon entropy.
Then
\[
            (N+1)^{-q} e^{Nh(\mu)}\le T_N(\mu)\le e^{Nh(\mu)} .
\]
Indeed in \(N\) independent draws with law \(\mu\) the prescribed counts have probability \(T_N(\mu)e^{-Nh(\mu)}\).
They maximize the count probabilities, since moving a unit from an excessive positive count to a deficient one increases the probability on the support.
There are at most \((N+1)^q\) count lists.

For a prescribed list of vertex distributions \(\mu_v\), matching is impossible if the two counts on any edge differ.
Otherwise let \(\mu_e\) be their common distribution.
There are \(\prod_v T_N(\mu_v)\) assignments before matching and the probability of all the matches for any one is \(\prod_e T_N(\mu_e)^{-1}\).
This is the multinomial ratio of [Vontobel, Lemma 29](../literature/pdf/Von13--arxiv-v2.pdf#page=14), here derived also for a loop by using its two distinct slots.
Summing gives the upper estimate (1) once the upper bound in (2) is proved.
Conversely the lower bound for all covers and this same upper estimate with the maximum entropy in place of \(D\) already imply that the maximum entropy is at least \(D\).

### Conditional distributions on one edge

Let \(\mu,\nu\) be distributions on a finite group.
Write \(\mu*\nu\) for the law of \(XY\) with independent laws \(\mu,\nu\), in the indicated order.
Then
\[
                 d(\mu,\nu)=h(\mu*\nu)-\tfrac12(h(\mu)+h(\nu))
                               \ge0 .
\]
Indeed the law of \(XY\) is a mixture both of left translates of \(\nu\) and of right translates of \(\mu\).
By strict concavity of entropy, equality requires that \(x\nu\) be constant over \(x\) in the support of \(\mu\), and \(\mu y\) constant over \(y\) in the support of \(\nu\).

Fix \(\mu\), let \(H\) be generated by \(x^{-1}x'\) over its support and suppose \(d(\mu,\nu)=0\).
Then \(\nu\) is invariant by left multiplication by \(H\), and the support of \(\mu\) lies in one coset \(xH\).
The right stabilizer of \(\mu\) is thus contained in \(H\).
Since \(y'y^{-1}\) belongs to that stabilizer for all \(y,y'\) in the support of \(\nu\), this distribution is uniform on one coset \(Hy\).
In particular \(H\) is determined by the first law alone.

We will use the following compactness consequence.
Let \(\mu_n\) be random probability vectors on the group, with \(\mu_n'\) an independent copy, and suppose \(\mathbb E d(\mu_n,\mu_n')\rightarrow0\).
After passage to a subsequence there is a fixed subgroup \(H\) such that the distance of \(\mu_n\) to the uniform distributions on \(Hy\) tends to zero in probability.
To see this choose a deterministic first argument \(\eta_n\) with
\(\mathbb E d(\eta_n,\mu_n)\le \mathbb E d(\mu_n',\mu_n)+1/n\).
Pass to a convergent subsequence \(\eta_n\rightarrow\eta\).
Continuity on the compact product gives \(\mathbb E d(\eta,\mu_n)\rightarrow0\).
The function of the second argument is bounded below by a positive constant on any nonempty compact set away from the indicated finitely many coset laws for \(\eta\).
This gives the assertion.

### An entropy maximum using two independent copies

At each vertex allow a joint law of \((X_v,Y_v)\), where \(X_v\in R_v\) and \(Y_v\) is a tuple of private side information, one finite-valued variable per incidence.
Require only that the pair of label and side information have the same marginal law at both ends of each edge.
The side alphabets may be arbitrarily large.
Write \(X_e,Y_e\) for such a pair in distribution.
Put
\[
             h_v=h(X_v\mid Y_v),\qquad h_e=h(X_e\mid Y_e),\qquad
             T=\sum_v h_v-\sum_e h_e.
\]
Conditional entropy means the average entropy of the conditional laws.
These numbers are bounded independently of all side alphabets.

At each vertex take two independent copies \((X,Y),(X',Y')\).
Construct two new collections by using
\[
         (XX',\, (Y,Y')),\qquad
         (X,\, (Y,Y',XX')) ,
\]
where the side data are grouped at each incidence.
Both collections are admissible, since \(R_v\) is a subgroup and the rule on any one incidence uses just its own two copies.
Use superscripts \(+\) and \(-\) in the displayed order.
At each vertex and each edge the new conditional entropies sum to twice the old one.
This follows by the chain rule, since \((X,X')\mapsto(XX',X)\) is a bijection.
Consequently \(T^++T^-=2T\).
For an edge set \(d_e=h_e^+-h_e\).
By the preceding calculation,
\[
               d_e=\mathbb E d(\mu,\mu')\ge0,\qquad
                 \mu=\operatorname{Law}(X_e\mid Y_e)
\]
with \(\mu'\) an independent copy.

For \(n\ge1\) take admissible data within \(n^{-3}\) of the supremum of
\[
                         T+n^{-1}\sum_e h_e^2 .
\]
The mean of this expression for the two new collections exceeds its original value by \(n^{-1}\sum_e d_e^2\).
Thus all \(d_e\) tend to zero and the original \(T\) tends to the unperturbed supremum.
After passage to one subsequence for the finitely many edges, use the subgroups \(H_e\) from the compactness consequence.
Then \(h_e\rightarrow\log|H_e|\), by boundedness and continuity of entropy.

At each incidence predict a coset \(H_e y\) from its private side data by choosing a closest uniform coset law.
The probability that the letter misses that coset tends to zero.
Thus with probability tending to one the whole vertex tuple lies in the product of the predicted cosets.
Intersecting that product with \(R_v\) gives either the empty set or a right coset of \(R_v(H)\), as is seen by translating one point to the identity.
On conditioning on all vertex side data and on the success indicator, the entropy on success is at most \(\log|R_v(H)|\), and on failure at most \(\log|R_v|\).
The entropy of the indicator tends to zero.
This proves \(\limsup h_v\le\log|R_v(H)|\) and the upper bound \(T\le D\), also with constant side data.

Finally take a maximizing subgroup family with smallest product of orders.
If the projection of \(R_v(H)\) at one end of \(e\) is a proper subgroup \(K<H_e\), replace \(H_e\) by \(K\).
The constraint at this end costs nothing and the restriction at the other costs a factor at most \([H_e:K]\), by projection to that coordinate.
This also holds for a loop by imposing the two restrictions successively.
The edge denominator falls by the same index, contradicting minimality.
Hence all projections are onto, and the uniform laws on \(R_v(H)\) prove the remaining assertion of (2).

The probability bound follows from (1) by Markov's inequality.
Summability of the bounds with \(t=\epsilon N\) for any \(\epsilon>0\) gives almost sure convergence.
The normalized logarithms are bounded by \(\sum_e\log|G_e|\), giving convergence in mean and the infimum assertion.

### Matrices and projected systems

Use two vertices joined by \(g+1\) edges with group \(U\).
The first vertex requires equality of all the inputs and the second requires \(\sum_i B_i z_i=0\).
The matching at edge zero can be made the identity by reindexing all copies at the first vertex, leaving the other permutations independent and uniform.
Thus the number of assignments is \(|\ker L_N|\).
For given edge subgroups \(H_i\) the expression defining \(D\) equals
\[
                  \log|\bigcap_i H_i|-\log|\sum_i B_i H_i|.
\]
Replacing every \(H_i\) by the intersection cannot decrease it, proving the linear case.

For a finite module the image formula defines a normalized Sylvester rank by the ordinary counting rules for homomorphisms of finite abelian groups.
Composition cannot increase either image order and block sums multiply them.
For a triangular matrix first project to the output of the last block and count the image of the first block in the kernel.
On a projected system \(\exists y,\ Ax+Cy=0\) of input width \(b\), the logarithm of the number of possible inputs divided by \(\log|M|\) is \(b-\rho([A\ C])+\rho(C)\), by projecting \(Ax\) modulo the image of \(C\).
Thus [C1125 (2)](Yin_C_A1125_v1.md#formula-and-dependence-on-the-coefficient-rank) gives
\[
                    b-\rho_F(L)\le D_B/\log|M| .
\]
For the reverse use the deterministic lower bound on \(\log|\ker L_N|\) on the finite regular quotients in [C1125 (1)](Yin_C_A1125_v1.md#uniform-finite-tests) and let the approximation error tend to zero.
There are only finitely many subgroups to realize on \(M\), so the projected-system supremum is attained.
Projected systems over the field acting on itself give vector subspaces.

For general words use the same linearization as in [C1125](Yin_C_A1125_v1.md#words-and-rank-points).
The auxiliary pivots are invertible both on substitution and in the group ring.
Their rank contribution cancels from the difference, giving (4) with the exponent \(c\) of the resulting graph.
For \(g=0\) the same statements follow directly from the image formula.

## Current assessment

[Selected decision](#decision-reviewed-subgroup-counts)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T18:05 |
| status | open |
| reason | The entropy maximum on finite groups, its counting consequences and the exact rank identification await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite groups on the edges, uniform permutations, logarithmic bounds, entropy formula, linear systems, finite modules and inverse words. |
| argument | [Argument](#argument) | Counts, conditional entropy, the two-copy extremum, coset laws, matching the subgroups and the rank comparison. |
| dependency | [C1125](Yin_C_A1125_v1.md#decision-reviewed-finite-tests) | Maximum over projected systems, finite regular approximations and linearization for the interpretation as a greatest rank. |
| support | [Von13](../audits/literature/Von13/readme.md#unaudited-discovery-overview) | Cover counting by local empirical distributions, Lemma 29 on pp. 14–15 of arXiv v2. |
| support | [Ari09](../audits/literature/Ari09/readme.md#unaudited-discovery-overview) | Comparison with combining and splitting two binary channels, pp. 2–3 of arXiv v5. |

### Decision reviewed-subgroup-counts

| Field | Value |
| --- | --- |
| date | 2026-12-21T18:12 |
| status | proved |
| reason | The independent inspection verifies the matching count, the two-copy entropy calculation and the rank comparison. Loops use two distinct incidence slots in the direct argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All finite groups on the edges, uniform permutations, logarithmic bounds, entropy formula, linear systems, finite modules and inverse words. |
| argument | [Argument](#argument) | Counts, conditional entropy, the two-copy extremum, coset laws, matching the subgroups and the rank comparison. |
| dependency | [C1125](Yin_C_A1125_v1.md#decision-reviewed-finite-tests) | Maximum over projected systems, finite regular approximations and linearization for the interpretation as a greatest rank. |
| support | [Von13](../audits/literature/Von13/readme.md#unaudited-discovery-overview) | Cover counting by local empirical distributions, Lemma 29 on pp. 14–15 of arXiv v2. |
| support | [Ari09](../audits/literature/Ari09/readme.md#unaudited-discovery-overview) | Comparison with combining and splitting two binary channels, pp. 2–3 of arXiv v5. |
| review | [R1082](../audits/reviews/Yin_R_A1082_v1.md#finding) | All finite group, entropy and module statements with the exact source comparisons. |
