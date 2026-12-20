---
author: Yin
---

# When prescribed conjugations realize all the ranks of a reduced tracial graph

Take several fixed families of operators in a finite algebra.
Conjugate each family as a whole by one unitary from its prescribed subalgebra.
There is an exact criterion for attaining the ranks of free amalgamation over the corresponding commutants.
Only the central parts where the families can move enter the criterion.
Every failure is detected by an identity of degree at most two in the given families.

## Statement

### Internal conjugation and the reduced evaluation

Let \(M\) have a faithful normal tracial state, and for \(1\le i\le g<\infty\) take unital von Neumann subalgebras \(Q_i\subseteq M\), with repetitions allowed.
Put \(D_i=Q_i'\cap M\).
Fix any sets \(S_i\subseteq Q_i\), and set \(N_i=W^*(D_i,S_i)\subseteq M\).
Let \(\mathcal N\) be the reduced tracial graph with central vertex \(M\) and a separate copy of each \(N_i\) attached over \(D_i\), as in [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph).
Write \(j_i\) for its leaf inclusions and regard \(M\subseteq\mathcal N\).
Compare two evaluations on an expression using coefficients in \(L^0(M)\) and operands from the leaves.
\[
 \begin{array}{ll}
   \text{Reduced:} & z\in L^0(N_i)\longmapsto j_i(z),\\
   \text{Internal:} & z\in L^0(N_i)\longmapsto v_i z v_i^*,
                           \qquad v_i\in\mathcal U(Q_i).
 \end{array}
\]
The coefficient copy stays fixed.
A word matrix is a finite rectangular matrix of finite sums of products of such operands and coefficients, allowing adjoints.
Ranks are dimensions of images with the summed matrix trace.
For every such matrix the internal rank is bounded above by the reduced rank.

For \(s\in S_i\) put \(s^\circ=s-E_{D_i}(s)\) and set
\[
           b_i(s)=E_{D_i}((s^\circ)^*s^\circ),\qquad
           p_i=\bigvee_{s\in S_i}\operatorname{supp}(b_i(s))\quad\text{in }Z(Q_i).     \tag{1}
\]
Here the support is taken in the coefficient algebra.
The empty join is zero.
In fact \(E_{D_i}|_{Q_i}=E_{Z(Q_i)}|_{Q_i}\), and \(Z(Q_i)\subseteq Z(D_i)\).
Thus \(p_i\) is the smallest central part of \(Q_i\) outside which all the given operators are central in \(Q_i\).

In the corner of \(M_g(M)\) by \(p=\operatorname{diag}(p_i)\), with normalized corner trace, use the two diagonal algebras
\[
                Q^\circ=\bigoplus_i p_i Q_i,\qquad
                D^\circ=\bigoplus_i p_i D_i .
\]
They are taken with the common unit \(p\).
Use the convention that nonembedding holds for \(p=0\).

### The criterion

The following properties are equivalent.

1. \(Q^\circ\nprec_{pM_g(M)p}D^\circ\) in the sense of [Pop14, §1.5](../audits/literature/Pop14/Yin_U001.md#pop14-u001).
   Equivalently no corner of any \(p_iQ_i\) embeds into any \(p_jD_j\) through \(p_i M p_j\), including when \(i=j\).
2. The supremum over all the internal conjugations equals the reduced rank on every word matrix.
3. For every countable list of affiliated coefficients in \(M\) and countable lists of affiliated operands in the \(N_i\), let \(E_0,E_i\) be their respective rank-closed complex star-regular closures in the corresponding affiliated algebras, with units included.
   For a dense \(G_\delta\) set of \(v=(v_i)\) in \(\prod_i\mathcal U(Q_i)\) all these ranks agree simultaneously with coefficients in \(E_0\) and operands in \(E_i\).
   This holds for operator norm and for convergence in measure.
   On this set matching the evaluations gives a rank-preserving star isomorphism between the two generated star-regular closures and between their rank closures, fixing \(E_0\).
4. Every scalar polynomial with bounded coefficients in \(M\) using at most two occurrences from the \(S_i\)'s in each monomial which vanishes for all internal conjugations also vanishes in the reduced evaluation.

When 1 holds the reduced trace on words with bounded entries is in the pointwise closure of the internal traces.
This last assertion concerns approximation.
The simultaneous rank assertion in 3 does not require the mixed moments of the chosen tuple to equal the reduced moments.

## Argument

### The active corners

For \(d\in D_i\), \(E_{Q_i}(d)\) lies in \(Z(Q_i)\) by bimodularity.
Thus pairing each \(x\in Q_i\) against all \(d\in D_i\) gives \(E_{D_i}(x)=E_{Z(Q_i)}(x)\).
Each central element of \(Q_i\) commutes with \(D_i\) and lies in \(D_i\).
On any central projection of \(Q_i\), zero compression of \(b_i(s)\) is equivalent by faithfulness to equality of \(s\) with its central expectation on that cut.
This proves the assertion about (1).
In particular \(p_i Q_i\) has **no nonzero abelian central summand**.
Off \(p_i\) the two algebras \(N_i,D_i\) coincide, so every \(D_i\)-centered element of \(N_i\) is supported on \(p_i\).

The relative commutant of \(Q^\circ\) in the block corner is precisely \(D^\circ\).
Indeed the diagonal block units force a commuting element to be diagonal, and \(p_i\) is central in \(Q_i\).
For clarity, a forbidden pair of corners means there are projections \(q\in p_i Q_i,\ d\in p_j D_j\), a unital embedding \(\psi:qQ_iq\to dD_jd\), and an intertwining partial isometry \(w\in qMd\) with the commutant and faithfulness conditions in §1.5.
Such data give a block embedding immediately.
Conversely an embedding on the block algebra has a nonzero entry between some two blocks.
Restrict the source to that block, take the indicated target component of the homomorphism, and use the polar part of the nonzero entry.
As in [C1004, (4)](Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence), cut the source by the central support of the representation on the range of this polar part.
The target projection is the image of the new source unit.
The resulting nonzero map is faithful on that range, giving exactly the indicated pair of corners.

### Realizing the trace in the limit

Assume 1.
For \(p=0\) every leaf is already its edge and all conclusions are immediate.
For nonzero \(p\), use [C1004](Yin_C_A1004_v1.md#decision-reviewed-prescribed-support) at the identity of the block corner, with \(Q^\circ,D^\circ\) there.
We explain how its alternating tests realize the reduced trace on any finite list of bounded words.

By the [reduced tree rule](Yin_C_A0839_v1.md#a-loop-and-a-graph), expand the words into coefficient terms and reduced terms
\[
               a_0 j_{i_1}(y_1)a_1\cdots j_{i_l}(y_l)a_l ,
\]
where the \(a_j\) are in \(M\), the \(y_j\) are centered over the corresponding \(D_{i_j}\), and \(a_j\) is centered over \(D_{i_j}\) whenever \(i_j=i_{j+1}\) at an internal position.
In fact expand each leaf into centered and edge parts, and when successive leaves are the same split the separating coefficient over the common edge.
An edge part permits multiplication in that leaf, reducing the number of occurrences.
The expansion remains valid in the internal evaluation since \(v_i\) commutes with \(D_i\).
The reduced terms have zero trace.

In the block corner place \(y_j\) in the \(i_j\)-th diagonal block and place \(p_{i_j}a_j p_{i_{j+1}}\) in the \((i_j,i_{j+1})\) block between consecutive occurrences.
All these entries are centered over \(D^\circ\).
For the off-diagonal entries this follows just from their positions.
Take an identity endpoint first and put \(p_{i_l}a_l a_0 p_{i_1}\) in the closing \((i_l,i_1)\) position at the other endpoint.
This last coefficient needs no centering.
With the block diagonal unitary \(V\) of C1004 insert \(V,V^*\) on the two sides of each \(y_j\).
This gives a word of length \(2l\) in that test.
Its normalized corner trace is the internal trace of the displayed reduced term divided by \(\sum_i\tau(p_i)\), by the support property and cyclicity.
The unitary \(V\) is the sum of its diagonal components, which we extend by \(I-p_i\) on their respective complements to obtain \(v_i\).
All desired traces can be made arbitrarily small at once by C1004.
This proves the asserted approximation.

On each bounded word matrix the Gram powers are bounded uniformly in the conjugations and have traces tending to the reduced ones along such a net.
Polynomial approximation on the common compact interval gives weak convergence of the Gram laws.
The rank of the limit is at most the liminf of the ranks, by continuous approximation from below to the indicator of the positive half-line.
The upper bound for **every** internal rank follows from [C987, (2)](Yin_C_A0987_v1.md#two-ranks-on-one-presentation) using the full affiliated vertex and edge algebras.
Each internal evaluation is trace preserving separately on the vertices and identifies the two copies of \(L^0(D_i)\), since commutation extends by spectral truncation.
Thus it is a competing Sylvester rank and the reduced rank is greatest.
Finally truncate any finite list of affiliated entries in rank.
The error on a word matrix is at most the sum of the discarded ranks counted with multiplicity over the occurrences, by telescoping and the product bound.
The error estimate is uniform on the internal and reduced sides.
This proves 2.

### Simultaneous attainment

We verify the adaptation of [C975](Yin_C_A0975_v1.md#decision-reviewed-simultaneous-maxima) to different prescribed algebras.
Under 1, each nonzero \(p_iQ_i\) has no minimal projection by [the halving argument of C1004](Yin_C_A1004_v1.md#corners-and-the-simultaneous-single-occurrence) applied to the diagonal algebra.
Conjugation on \(N_i\) does not depend on the component in \((I-p_i)Q_i\), since that component commutes with the fixed algebra on the complement.
We can therefore work in the product of active unitary groups, extending each variable by \(I-p_i\), and then take the product with the unused groups.
The full product has the stated topologies under these direct decompositions.

In \(M\) put the initial coefficient list and the finitely many leaf lists together, adjoining the projections \(p_i\).
The resulting alphabet is countable.
Internal evaluation is a matrix polynomial in the active unitaries and their adjoints with coefficients from the rank-closed regular algebra of this alphabet.
In particular it allows operands chosen from the separate \(E_i\)'s.
We show that all such polynomial ranks attain their respective internal suprema on one dense \(G_\delta\).

First work with selfadjoint variables in the respective bounded corners \(p_i Q_i\), in operator norm.
For an initial polynomial template put the arbitrary complex coefficients and conjugates in finitely many scalar slots as in [C975](Yin_C_A0975_v1.md#an-open-dense-condition-on-each-compact-set-of-coefficients).
The rank calculations, rank sublevels and continuity of evaluation all take place in the same ambient \(M\).
The proof there covers any compact ball of parameters on which one witness tuple beats a rational threshold by a positive margin.
Given a starting tuple, decompose the difference to the witness into finitely many small-rank selfadjoint directions **in each corresponding corner**, using partitions of \(p_i\) by projections in \(Q_i\).
For a difference \(H_i\) the directions are \((H_i e+e H_i)/2\) in its own coordinate.
The traces of the pieces can be chosen arbitrarily small by halving.
The [loss of at most one direction per parameter](Yin_C_A0975_v1.md#removing-at-most-one-direction-per-parameter) uses only ranks in \(M\) and polynomial dependence on real parameters.
It therefore gives the same density within this product of corners by making the total loss smaller than the margin.
The product of the finitely many closed real norm spaces is complete, so the countable intersections over balls, templates and thresholds give the same dense set as in C975.
That proof's [regular coefficients argument](Yin_C_A0975_v1.md#from-polynomial-to-regular-coefficients) uses a fixed graph for each occurrence and rank approximation uniform in all substituted variables, so it applies to the combined alphabet.

Use the [Cayley transform in C975](Yin_C_A0975_v1.md#unitary-tuples) separately with unit \(p_i\).
Equivalently extend the selfadjoint variable by zero, take the ordinary transform and get the identity on the complement.
The image with a gap at \(-1\) in each active corner is norm dense in the prescribed unitary product, by spectral calculus within the same subalgebra.
Inverse equations have unique outputs and the same rank shifts, so we obtain a norm dense set of simultaneous maximizers.
The countable open conditions on compact coefficient balls for the unitary templates are open in both indicated topologies by lower semicontinuity of the ambient rank and compactness.
Their intersection contains this norm dense set and has the claimed simultaneity by the same regular coefficient passage.
This proves the assertion about the internal suprema.
By 2 these are the reduced values.

Equality of all word ranks on the lists gives equality of the ranks of regular expressions by the [projected graphs of C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns).
Testing differences for rank zero gives a well-defined star isomorphism matching the two evaluations in both directions.
By [rank completeness and continuity as in C977](Yin_C_A0977_v1.md#equality-in-the-original-factor) it extends to the two rank closures.
This proves 3 under 1.
Conversely 3 implies 2 by including the finitely many entries of each expression in the lists.
Property 2 implies 4 by faithfulness of the trace.

### A quadratic obstruction even on a single leaf

Suppose 1 fails.
Choose the forbidden pair of corners, initially denoted by \(q_0,d_0,\psi,w_0\) in blocks \(i,j\).
Take \(s\in S_i\) with \(q_0 \operatorname{supp}(b_i(s))\ne0\), which is possible by (1).
Write \(c=\operatorname{supp}(b_i(s))\).
We select a nonzero projection \(q\in Q_i\) with \(q\le q_0 c\).
When \(i=j\) select it to have an equivalent projection in \(p_i-q\).
Indeed if \(q_0 c\) is noncentral in \(p_i Q_i\), use the polar part of a nonzero off-diagonal block across it.
If it is central the corresponding summand is nonabelian by the active corner observation, so apply the same procedure to a noncentral projection in that summand.

Put \(w=q w_0,\ r=w^*w,\ S=ww^*\).
Then \(w\) is a nonzero partial isometry because \(w_0w_0^*\) commutes with \(q_0 Q_i q_0\) and its representation of that corner is faithful.
We have \(S\le q\le c,\ r\le p_j\), and for \(x\in Q_i\)
\[
                     w^*x w=r\psi(qxq)=\psi(qxq)r .
\]
Choose \(a\in Q_j\) with \(ar\ne0\).
For \(i\ne j\) take \(a=I\).
For \(i=j\) require also \(q a=0\) and \(a=p_i a\).
Use \(p_i-q\) if \((p_i-q)r\ne0\).
Otherwise \(r\le q\), so use a partial isometry with initial projection \(q\) and range under \(p_i-q\).
In both cases \(\operatorname{lp}(ar)\le p_j\).
Choose \(t\in S_j\) such that \(\operatorname{supp}(b_j(t)) a r\ne0\), again by (1).

For any \(x\in Q_i,\ z\in Q_j\) there is the identity
\[
                        [w^*xw,\ r a^* z a r]=0,                   \tag{2}
\]
since \(\psi(qxq)\in D_j\) commutes with \(a,z\) and \(r\).
Apply it to the internal conjugates of \(s^\circ,t^\circ\).
This expression is a polynomial as in 4, since the subtracted central means are fixed by the conjugations.

In the reduced evaluation put \(Y=j_i(s^\circ),\ Z=j_j(t^\circ)\).
The two products
\[
                L=w^*Y w a^* Z a r,\qquad
                R=r a^* Z a w^*Y w
\]
are orthogonal in trace \(L^2\).
Indeed the leaf sequence in \(R^*L\) is \(i,j,i,j\), with centered entries.
For distinct indices it is reduced.
For the same index the three intervening coefficients are \(w a^*,a r w^*=a w^*,w a^*\).
They are centered over \(D_i\), since \(q a=0,\ q w=w\), and \(q,a\) commute with \(D_i\).
For example \(\tau(d w a^*)=\tau(a^*d q w)=0\) for \(d\in D_i\).
The reduced word rule gives orthogonality also in this case.

Finally
\[
 \begin{split}
       H &= a w^* E_{D_i}(S)b_i(s) w a^*,\\
       \|L\|_2^2
         &=\tau\!\left(E_{D_j}(H)b_j(t)\,a r a^*\right)>0 .          \tag{3}
 \end{split}
\]
To see the equality expand \(Y^* S Y\) in \(L^*L\).
The part \(S-E_{D_i}(S)\) between the two occurrences of leaf \(i\) gives trace zero.
For \(i=j\) this uses again the centered separators \(a w^*,w a^*\) at the other two returns.
Since \(Y\) commutes with \(D_i\), the part remaining there has expectation \(E_{D_i}(S)b_i(s)\), and its centered remainder likewise gives trace zero by the same reduced word rule.
The remaining pair of \(Z\)'s gives \(E_{D_j}(H)b_j(t)\) by the single leaf calculation.
Cycling the outside coefficients proves the equality.

For strictness the support of \(E_{D_i}(S)\) contains \(S\) by [C981](Yin_C_A0981_v1.md#subspaces-and-the-upper-bound).
The factor \(b_i(s)\) is central in \(D_i\) and its support also contains \(S\).
Thus the compression by \(w\) has support \(r\), and \(H\) and \(a r a^*\) have the same support \(\operatorname{lp}(ar)\), by taking the ranges of the positive square roots before and after the multiplication by \(a\).
Their expectations onto \(D_j\) have the same support as each other by the minimal projection characterization of C981.
That support meets \(\operatorname{supp}(b_j(t))\) nontrivially by the choice of \(t\).
Since \(b_j(t)\) is central in \(D_j\), the positive pair \(E_{D_j}(H)b_j(t)\) and \(E_{D_j}(a r a^*)\) has nonorthogonal supports.
The trace of their product is therefore positive by faithfulness.
This proves (3).
It follows that the commutator (2) is nonzero in the reduced evaluation, contradicting 4.
This proves necessity and the equivalence.

## Current assessment

[Selected decision](#decision-reviewed-conjugations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:00 |
| status | open |
| reason | The block trace construction and the converse, including a repeated index, require independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unrestricted upper bound, nonembedding on the active corners, simultaneous internal ranks and the criterion by quadratic identities. |
| argument | [Argument](#argument) | Central supports, block diagonal trace approximation, parameter uniformity, the regular closures and the explicit quadratic witness. |
| dependency | [C1004](Yin_C_A1004_v1.md#decision-reviewed-prescribed-support) | Alternating tests at the identity of the block corner and the projection comparison there. |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Trace and reduction on the graph. |
| dependency | [C987](Yin_C_A0987_v1.md#two-ranks-on-one-presentation) | Upper bound on every internal rank for the full edge rings. |
| dependency | [C975](Yin_C_A0975_v1.md#decision-reviewed-simultaneous-maxima) | Simultaneous maximization on a countable alphabet with all complex parameters. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular expressions via systems. |
| dependency | [C977](Yin_C_A0977_v1.md#equality-in-the-original-factor) | Extending equality to the rank closures. |
| dependency | [C981](Yin_C_A0981_v1.md#subspaces-and-the-upper-bound) | Least projection over a subalgebra and the support of an expectation. |
| dependency | [Pop14](../audits/literature/Pop14/Yin_U001.md#pop14-u001) | Corner intertwining convention of §1.5. |

### Decision reviewed-conjugations

| Field | Value |
| --- | --- |
| date | 2026-12-20T19:05 |
| status | proved |
| reason | The active diagonal corner gives the required reduced traces in the limit. The converse commutator has strictly positive reduced rank also for a single leaf, and the parameter argument works on exactly the active factors. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Unrestricted upper bound, nonembedding on the active corners, simultaneous internal ranks and the criterion by quadratic identities. |
| argument | [Argument](#argument) | Central supports, block diagonal trace approximation, parameter uniformity, the regular closures and the explicit quadratic witness. |
| dependency | [C1004](Yin_C_A1004_v1.md#decision-reviewed-prescribed-support) | Alternating tests at the identity of the block corner and the projection comparison there. |
| dependency | [C839](Yin_C_A0839_v1.md#a-loop-and-a-graph) | Trace and reduction on the graph. |
| dependency | [C987](Yin_C_A0987_v1.md#two-ranks-on-one-presentation) | Upper bound on every internal rank for the full edge rings. |
| dependency | [C975](Yin_C_A0975_v1.md#decision-reviewed-simultaneous-maxima) | Simultaneous maximization on a countable alphabet with all complex parameters. |
| dependency | [C837](Yin_C_A0837_v1.md#systems-on-affiliated-columns) | Regular expressions via systems. |
| dependency | [C977](Yin_C_A0977_v1.md#equality-in-the-original-factor) | Extending equality to the rank closures. |
| dependency | [C981](Yin_C_A0981_v1.md#subspaces-and-the-upper-bound) | Least projection over a subalgebra and the support of an expectation. |
| dependency | [Pop14](../audits/literature/Pop14/Yin_U001.md#pop14-u001) | Corner intertwining convention of §1.5. |
| review | [R967](../audits/reviews/Yin_R_A0967_v1.md#finding) | All four equivalent conditions including both topologies, the universal upper bound, closure isomorphisms, the trace approximation and the repeated-index witness. |
