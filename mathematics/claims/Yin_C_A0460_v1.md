---
author: Yin
---

# Passing subgroup filtrations to a limit and the base of a permutational wreath product

For [complex strong Atiyah](../tasks/Yin_T_A0001_v1.md#contract) and [deletion of the local test](../tasks/Yin_T_A0003_v3.md#contract) the question remains whether a counterexample forced by finitely many word tests in [the marked limit dichotomy](Yin_C_A0447_v1.md#statement) must also yield a jump.
The transfer below gives a way to detect a jump from failure of subgroup descent.
It does not produce such a failure.
The delegated strategy agent developed the dual test, the two transfer arguments and the permutation weights for Yin on 13 December 2026 UTC.
The main research agent supplied the [separate descent criterion](Yin_C_A0459_v1.md#statement) used for the last application.

## Statement

The first two assertions concern [amalgams](#transfer-across-amalgamated-products) and include the [consequences for sofic approximations and recursively presented subgroups](#where-the-convergence-hypotheses-hold).
The [wreath product assertion](#the-base-of-a-permutational-wreath-product) gives equality of the filtrations in the rank closures for the base subgroup of a restricted wreath product of countable sofic groups, also for a sofic action on a countable set.

### Transfer across amalgamated products

Write \(M_G=\mathcal N(G)\), \(U_G=L^0(M_G)\) and \(R_G,E_G\) for the actual regular closure of \(\mathbb CG\) and its closure in the rank metric.
Use left convolution, the group trace and its **unnormalized** matrix extension \(\operatorname{tr}\).
Let \(K\le G\) be countable discrete groups, possibly with torsion.
By equality of filtrations we mean the [condition in C417](Yin_C_A0417_v1.md#comparing-two-projection-lattices) comparing optimization over \(E_K\) and \(E_G\) on each input projection over \(M_K\).
It gives \(E_G\cap U_K=E_K\), the subgroup support of each matrix projection over \(E_G\) in \(E_K\), and the injectivity of \(E_G\otimes_{E_K} U_K\rightarrow U_G\) by [C417, (3)](Yin_C_A0417_v1.md#conclusions).

We use two kinds of convergence.
Rank convergence on a marked sequence means convergence of the unnormalized ranks of every fixed finite complex word matrix to its rank on the limit.
Countable markings are allowed, with each test using only finitely many names.
In a product of copies use separate names in the different copies, identifying the common subgroup in the group itself.

* Suppose \(K_i\le G\) increase with union \(K\), and the filtrations are equal for \(K_i\le G\) for every \(i\).
  Suppose for every \(l\ge1\) the sequence of amalgams of \(l\) copies of \(G\) over \(K_i\) has rank convergence to the amalgam over \(K\).
  Then the filtrations are equal for \(K\le G\).
* Suppose a **fixed** \(K\) embeds in all \(G_i\) and \(G\), with common names for its elements and a common further list of generators.
  For every word whose value in \(G\) is \(k\in K\) require eventual equality to this very \(k\) in \(G_i\).
  For every word whose value lies outside \(K\) require that its values in \(G_i\) eventually lie outside \(K\).
  Suppose the filtrations are equal for \(K\le G_i\).
  Assume rank convergence for each fixed number of copies of \(G_i\) amalgamated over \(K\), and for each fixed number of copies of
  \[
                          G_i *_K G_j
  \]
  amalgamated over \(K\), to the corresponding products with every vertex replaced by \(G\).
  In the mixed case take \(i,j\rightarrow\infty\) independently, retaining distinct copies even if \(i=j\).
  Then the filtrations are equal for \(K\le G\).

In both assertions the tested groups converge as marked groups.
Indeed reduce a fixed word in the limit by combining neighboring syllables and moving a syllable in the edge subgroup across an edge.
Each step uses only finitely many membership and equality decisions.
In the first assertion the required decisions stabilize by the increasing union, and in the second they stabilize by hypothesis.
The remaining syllables outside the edge subgroup stay outside, so the [amalgam normal form](Yin_C_A0377_v3.md#normal-form-source) gives the same answer eventually.
Thus failure of the conclusion under just the group and filtration hypotheses produces a marked jump on one of the indicated sequences, by passing to a subsequence and restricting to the finite marking used in the test.
In the torsion-free case all these products are torsion-free by the action on the [associated tree](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability), since a finite-order element fixes a vertex.
A complex jump gives an integral one on products with fixed groups by [C449](Yin_C_A0449_v1.md#statement).

## Argument

### A dual test using the full subgroup algebra

For projections of one size \(n\), define
\[
  F_s(P,q)=\operatorname{tr}(P\wedge q)-s\operatorname{tr}q,\qquad
  m_s(P,K)=\max_{q\text{ over }M_K}F_s(P,q),\qquad 0<s<1.
\]
Let \(e_s(P,K)\) denote the maximum with \(q\) restricted to projections over \(E_K\).
The [complete lattice argument of C417, (9)](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) works for either lattice inside \(M_n(M_G)\), with **any** input projection \(P\) there.
It uses modularity of the trace, supermodularity of the intersection term and closure under arbitrary joins and meets.
In particular the maxima exist, minimizers and maximizers of trace among the maximizing projections exist, and the maximizing projection is unique except at countably many \(s\).
Both values are \(n\)-Lipschitz in \(s\).

The filtrations are equal for \(K\le G\) if and only if
\[
         m_s(P,K)=e_s(P,K)\qquad
               (P\text{ over }R_G,\ 0<s<1).                         \tag{1}
\]
Indeed under equality use [C417, (10)](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice) on \(q\) over \(M_K\) and \(P\) over \(R_G\).
It bounds \(F_s(P,q)\) by the integral of \(F_s(P,q_t^K)\) for the maximizing projections \(q_t^K\) over \(E_K\), since their traces integrate to \(\operatorname{tr}q\).
This gives (1).

Conversely, let \(V_s\) be the largest maximizing projection for \(m_s(P,K)\).
By uniqueness and (1) it is over \(E_K\) almost everywhere.
Now apply (9) of C417 to the complete lattice of **all** projections over \(M_K\), with input \(P\).
For \(q\) over \(M_K\) and \(0<t<1\) we get
\[
 \operatorname{tr}(P\wedge q)-t\operatorname{tr}P
 \le \int_0^1\big(\operatorname{tr}(V_s\wedge q)-t\operatorname{tr}V_s\big)\,ds
 \le e_t(q,K).
\]
Approximate projections over \(E_G\) in rank by projections over \(R_G\) using [C417, (8)](Yin_C_A0417_v1.md#operations-and-limits).
For fixed \(q\) the change in intersection trace is at most the rank of the difference, by intersecting first with the common subspace.
This proves equality of the original value functions and hence of the filtrations by C417.

### Realizing the test at rational parameters

Take \(l\) copies of an ambient group \(D\) with common subgroup \(K\) in \(\Omega=*_{K,a=1}^l D_a\).
Write \(\iota\) for the map sending \(x\) over \(M_D\) to the block diagonal of its \(l\) copies in \(M_{ln}(M_\Omega)\).
For this amplification only, divide the matrix trace by \(l\), so \(\iota\) preserves the trace.
Put \(B=I_l\otimes M_n(M_K)\).
Choose a constant projection \(f\) of size \(l\), rank \(r\) and diagonal \(r/l\), by conjugating a coordinate projection by the unitary discrete Fourier matrix.
Write \(f\) also for \(f\otimes I_n\).

The image \(\iota(M_n(M_D))\) and the algebra generated by \(B,f\) are free over \(B\).
The trace-preserving expectation onto \(B\) averages the diagonal blocks after subgroup expectation.
A centered member of the first algebra has diagonal blocks with zero subgroup expectation.
A centered member of the second algebra is a multiple of \(f-(r/l)I\) by a member of \(B\), since \(f\) commutes with \(B\) and is a projection.
Its diagonal blocks vanish.
In each diagonal entry of an alternating product the successive blocks from the first algebra therefore come from different consecutive copies and have coefficients from the subgroup between them.
Their subgroup expectation vanishes by amalgamated freeness, including matrix amplification as in [C7 v13](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel).
A single centered factor already has expectation zero.
This also covers \(r=0,l\) when the second algebra is \(B\).

For projections \(P_b\) in finitely many algebras free over a common tracial algebra \(B\), one has
\[
 \operatorname{tr}\Big(\bigwedge_{b=1}^h P_b\Big)
 =\max_{q\in\operatorname{Proj} B}
       \left(\sum_{b=1}^h\operatorname{tr}(P_b\wedge q)
                                      -(h-1)\operatorname{tr}q\right). \tag{2}
\]
For clarity, the proof of [C150](Yin_C_A0150_v1.md#argument) permits distinct projections here.
The common kernel inside \(q\) of the rows \(1-P_b\) has dimension at least \(\operatorname{tr}q-\sum_b\operatorname{rk}((1-P_b)q)\), giving one inequality.
Put \(p=\bigwedge_bP_b\) and \(q=s(\mathbb E_B p)\).
Then \(p\le q\), and the full common kernel of the rows \((1-P_b)q\) is \(p+1-q\), with full expected support.
Each partial common kernel has full expected support too.
Successively apply [C7 v13, (3)](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) to the meet so far and the next kernel.
This subtracts each individual row rank from the initial dimension, giving equality after discarding \(1-q\).

Apply (2) to \(\iota(P),f\) with \(D=G\).
For \(q\) over \(M_K\) the trace of \(f\wedge\iota(q)\) is \((r/l)\operatorname{tr}q\).
Writing \(\operatorname{tr}_{[l]}\) for the trace divided by \(l\), we have
\[
        m_s(P,K)=\operatorname{tr}_{[l]}(\iota(P)\wedge f),
                    \qquad s=1-r/l.                               \tag{3}
\]
For \(P,P'\) in the two factors of \(D=G_1*_K G_2\), their diagonal algebras and the algebra generated by \(B,f\) are jointly free over \(B\).
Indeed the first two are free in the diagonal embedding of \(D\), and their generated algebra is free from the third by the preceding argument.
Centering consecutive blocks from the first two algebras proves joint freeness.
Now (2) gives
\[
  \max_q \big(F_s(P,q)+F_s(P',q)\big)
        =\operatorname{tr}_{[l]}(\iota(P)\wedge\iota(P')\wedge f),
                \qquad 2s=2-r/l,\quad \tfrac12\le s<1.             \tag{4}
\]
Here again \(q\) ranges over all projections over \(M_K\).
For \(0<s<1/2\) take complements on both sides of each pair, using
\[
 F_s(P,q)=F_{1-s}(1-P,1-q)+\operatorname{tr}P-sn .
\]
This follows from the dimension formula for the join.
Thus all rational parameters in both tests are available without assuming a fractional projection in any group ring.

### Passage to the limit

For \(P\) over \(R_G\) choose a fixed presentation of its range as the closed coordinate image of the kernel of a group-ring matrix, using [C158 v2](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) and [C399 v4, (8)](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures).
Take the same word system for the approximating groups and call the resulting projections \(P_i\).
They are over the respective regular closures.
The dimension of a coordinate image is the nullity of the system minus the nullity after setting that coordinate block to zero.
For an intersection of several such images require equality of their indicated coordinate blocks before taking the common image.
For intersection with \(f\) add the equation that \(1-f\) kills the common output.
These calculations are exact on affiliated modules by relative inversion, and their dimensions are those of the closed Hilbert images.
Thus all the dimensions in (3) and (4) are obtained by rank tests on **fixed word matrices**.
The same reasoning applies to a fixed additional projection over \(R_K\) when \(K\) is fixed.

In the increasing case (3) gives \(m_s(P,K_i)\rightarrow m_s(P,K)\) at rational \(s\).
At each finite stage (1) supplies the same value over \(E_{K_i}\subset E_K\).
Taking limits gives (1) at \(K\), first for rational and then for all parameters.
In particular the two copies used for \(s=1/2\) can be realized by adjoining a letter centralizing \(K_i\) and conjugating the first copy by that letter, by the HNN normal form.
For \(P\) supported on \(K\), [C417, (13)](Yin_C_A0417_v1.md#two-copies-give-the-closest-subgroup-subspace) identifies half the rank of the difference of these two copies with the distance to the closest projection over \(M_{K_i}\).
The other parameters give the full filtration conclusion.

In the fixed subgroup case put \(m_i(s)=m_s(P_i,K)\) and \(m(s)=m_s(P,K)\).
By (3) and (4),
\[
 m_i(s)\longrightarrow m(s),\qquad
 \max_q\big(F_s(P_i,q)+F_s(P_j,q)\big)\longrightarrow 2m(s).        \tag{5}
\]
In the limit the two functions of \(q\) in the second maximum are identical.
All the functions in (5) are \(2n\)-Lipschitz, so (5) holds at every real \(0<s<1\).

Fix \(s\) where \(m\) is differentiable.
This leaves out at most countably many points, since the one-sided slopes of a convex function are ordered and the disjoint open intervals between unequal slopes each contain a rational number.
For any \(q_i\) with \(m_i(s)-F_s(P_i,q_i)\rightarrow0\), its trace tends to \(-m'(s)\).
Indeed the inequalities at \(s-h\) and \(s+h\) bound the trace from above and below by the corresponding difference quotients with the loss divided by \(h\) added to the error.
First let \(i\) grow with \(h>0\) fixed, then let \(h\) decrease to zero.
The same conclusion holds for such trials indexed by \(i,j\rightarrow\infty\).

Take a maximizer \(Q_i\) over \(E_K\), which by hypothesis and (1) attains \(m_i(s)\).
Choose \(Q_{ij}\) attaining the mixed maximum over \(M_K\).
By (5) its two nonnegative losses both tend to zero.
By supermodularity \(Q_i\wedge Q_{ij}\) has loss for \(P_i\) no larger than that of \(Q_{ij}\), since \(Q_i\vee Q_{ij}\) cannot exceed the maximum.
Thus \(Q_i,Q_{ij},Q_i\wedge Q_{ij}\) have traces tending to the same value.
The identity
\[
 \operatorname{rk}(Q_i-Q_{ij})
   =\operatorname{tr}Q_i+\operatorname{tr}Q_{ij}
                             -2\operatorname{tr}(Q_i\wedge Q_{ij})
\]
gives convergence to zero, and similarly for \(Q_j-Q_{ij}\).
Consequently \(Q_i\) is Cauchy in rank.

These projections converge to a projection \(Q\) over \(E_K\).
Indeed choose a subsequence with summable successive rank distances.
The meets of its tails increase to a projection in the complete lattice over \(E_K\).
The rank distance of a subsequence term to its tail meet is bounded by the corresponding tail sum, by the dimension formula applied one term at a time.
Writing \(S_a\) for a tail meet and \(V_a\) for its first term, the increase \(\operatorname{tr}(S_{a+1}-S_a)\) is at most \(\operatorname{tr}V_{a+1}-\operatorname{tr}(V_{a+1}\wedge V_a)\), since \(S_{a+1}\le V_{a+1}\) and \(S_a=S_{a+1}\wedge V_a\).
Summing bounds the increase from the tail meet to the limit by the same tail sum.
This proves convergence of the subsequence and hence of the sequence.

For a fixed \(V\) over \(R_K\) we have \(F_s(P_i,V)\rightarrow F_s(P,V)\) by rank convergence of the indicated coordinate systems.
Changing the trial from \(V\) to any \(W\) costs at most \(2\operatorname{rk}(V-W)\), uniformly in \(i\).
Approximate \(Q\) by such \(V\), then use \(Q_i\rightarrow Q\).
It follows that \(F_s(P,Q)=m(s)\).
The equality in (1) now holds at all differentiability points and hence everywhere by continuity.
This use of the mixed products avoids any compactness hypothesis on the projection space of the fixed subgroup.

### Where the convergence hypotheses hold

If the approximating amalgams in either assertion are sofic, [Jaikin-Zapirain, JZ19, Theorem 10.1](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) gives the required rank convergence.
Use each marked approximant in its left and right regular actions with one orbit for the coefficient group, restricting the marking to any finite list needed.
The word tests are exactly marked convergence in that model.
For mixed limits apply the sequential assertion along every sequence with both indices tending to infinity.
The hypotheses concern the amalgams, and soficity of the vertex groups alone has not been used to infer them.

For example, in the fixed \(K\) case let \(K\lhd G_i\), suppose every \(G_i/K\) is sofic and let the \(G_i\) map to a common sofic group \(L\) with the same injective restriction on \(K\).
Then any finite mixed product of these groups along \(K\) embeds in
\[
                        L\times\mathop{\ast}_a(G_{i_a}/K).
\]
The second projection has kernel \(K\), by normality and the presentation of the amalgam, and the first projection is injective there.
The free product is sofic by the trivial-edge case of the [amalgamation theorem used in C454](Yin_C_A0454_v1.md#decision-sofic-descent), and the direct product by taking products of the finite models.
Thus equality for the approximating inclusions suffices in this case.
For instance it holds by [C417, (6)](Yin_C_A0417_v1.md#conclusions) if each quotient is in the class \(\mathcal A\) there.

For a **fixed countable recursively presented torsion-free \(K\)** there is another consequence.
Assume rank continuity throughout torsion-free marked spaces.
Then equality of filtrations for every embedding of \(K\) in a finitely presented torsion-free group implies equality for every embedding in a countable torsion-free group \(G\).
It suffices first to take \(G\) generated by \(K\) and a finite tuple, since each \(P\) over \(R_G\) uses only finitely many additional letters and (1) is unchanged by the ambient enlargement preserving the inclusion.
Take \(G_i\) to be the universal torsion-free quotient of \(K*F\) by the first \(i\) relations of a list defining \(G\), where \(F\) is free on the extra letters.
No effectiveness of the list is needed.
Each \(G_i\) is recursively presented by enumerating the normal closure with the torsion-free rule and hence embeds in a finitely presented torsion-free group by [Chiodo's result used in C413](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
The quotient onto \(G\) is the identity on the named \(K\), so \(K\) embeds at every stage and a word outside \(K\) in the limit cannot belong to it at any stage.
Equalities to fixed elements of \(K\) hold eventually by the defining list.
The filtrations agree for \(K\le G_i\) by the assertion for the finitely presented overgroup and the intermediate-group observation following [C417, (10)](Yin_C_A0417_v1.md#maximization-on-a-complete-projection-lattice).
Apply the fixed subgroup assertion.
The increasing assertion then handles countable unions of increasing subgroups with this property.
No recursive presentation of an arbitrary finitely generated subgroup is asserted.

By [C447](Yin_C_A0447_v1.md#continuity-when-projections-can-be-recovered), the continuity assumption here follows if strong Atiyah fails and complete deletion holds on all finitely generated torsion-free groups.
Thus failure of this transfer, in the presence of the specified finite presentation hypothesis and failure of strong Atiyah, would refute complete deletion.
The implication does not show that the finite presentation hypothesis holds.

### The base of a permutational wreath product

Here the main investigator for Yin supplied the following sufficient criterion, the constant diagonal case of [C459](Yin_C_A0459_v1.md#statement).
Let \(G,B\) be countable groups with common subgroup \(K\), suppose \(K\le B\) has equal filtrations and let every positive direct power of \(B\) satisfy the integral determinant bound.
Suppose \(G\) has identity-preserving models on finite sets of sizes tending to infinity by permutations weighted in \(B\), with multiplication correct outside a vanishing fraction of columns for each pair.
Require \(K\) to act diagonally by its own elements and every element outside \(K\) to fix a vanishing fraction of the sites.
The criterion gives equality of filtrations for \(K\le G\).
The following construction of the required weights is the contribution of the delegated investigation.
Its conclusion uses the criterion as a separate input.

Let \(H,Q\) be countable sofic groups and let \(Q\) act on a countable set \(Y\) by a sofic action.
Write
\[
        K=\bigoplus_{y\in Y}H,\qquad
        G=K\rtimes Q,\qquad B=K\rtimes\operatorname{Sym}_{\rm fin}(Y),
\]
with both actions permuting the copies of \(H\).
Then the criterion gives equality for \(K\le G\), including the ordinary restricted wreath product with \(Y=Q\) and left translation.
This permits nonamenable lamps.
No integral-rank hypothesis on the lamp groups is used.
The filtration conclusion gives the three consequences in the first paragraph of the amalgam assertion, without deciding integrality on \(G\).

To verify the coefficient assumption, each finite part of \(B\) is contained in the product of finitely many lamp factors extended by a finite permutation group on those factors.
Products and finite extensions of sofic groups are sofic by the product models and the [coset model in C377 v8](Yin_C_A0377_v8.md#graph-ranks-and-soficity).
Thus \(B\) and its finite direct powers are sofic and satisfy the [integral determinant bound in C451](Yin_C_A0451_v1.md#statement).
The quotient by \(K\) is locally finite, hence amenable, so [C417, (6)](Yin_C_A0417_v1.md#conclusions) gives equality for \(K\le B\).

We use [Gao, Kunnawalkam Elayavalli and Patchell, Definition 2.1](https://link.springer.com/article/10.1007/s40687-025-00526-6), with left actions.
For increasing finite tests exhausting \(Q,Y\), write \(D_i\subseteq Y\) for the finite set of positions.
Take finite sets \(X_i\), almost multiplicative permutations \(\sigma_s\) of \(X_i\) with \(\sigma_1=1\), good sets \(X'_i\) of proportion tending to one and injections \(\pi_x:D_i\rightarrow Z_i\) for \(x\in X'_i\), with finite target \(Z_i\).
The requirement is
\[
                       \pi_{\sigma_s x}(s y)=\pi_x(y)                 \tag{6}
\]
when \(s\) is tested, both roots are good and both positions lie in \(D_i\).
We may also require the permutations for \(s\ne1\) to have a vanishing proportion of fixed sites, by taking a product with an ordinary sofic approximation of \(Q\) and ignoring this second component in the injections.
Use disjoint repetitions as necessary so that \(|X_i|\rightarrow\infty\), including for finite \(Q\).
For \(Y=Q\) take just an ordinary sofic approximation, \(Z_i=X_i\) and \(\pi_x(y)=\sigma_{y^{-1}}x\).
On good roots injectivity and (6) follow from distinctness and multiplication on the required finite lists, since \((s y)^{-1}s=y^{-1}\).

For infinite \(Y\), inject \(Z_i\) into \(Y\) and extend each resulting map on \(D_i\) to a finitary permutation \(\beta_x\) of \(Y\).
Indeed complete the bijection on the union of the domain and image, fixing its complement.
Take identity permutations at the bad roots.
For finite \(Y\) we may use exact orbit labels by taking a product of an ordinary sofic approximation with the finite image of \(Q\) acting on itself by left translation.
At a root with second coordinate \(u\) take \(\beta_x=u^{-1}\) as a permutation of \(Y\).
This gives (6) everywhere.

Use \(K\) as constant diagonal weights and send \(s\in Q\) to the monomial unitary carrying the site \(x\) to \(\sigma_s x\) with left weight
\[
                         \beta_{\sigma_s x}^{-1}\beta_x\in B.         \tag{7}
\]
Represent \(ks\) by the ordered product of the two indicated matrices, so the identity acts exactly.
Products of the weights in (7) telescope on every path.
In particular multiplication of two such unitaries agrees with the rule for their product wherever the permutations multiply correctly.
By (6) the weight in (7) sends a lamp at \(y\) to the lamp at \(s y\) on the good tests.
It therefore implements the required conjugation of every fixed finitely supported lamp configuration except at a vanishing fraction of sites.
These multiplication and conjugation tests suffice for every fixed word by collecting the lamps and using a union bound along the finitely many bijective steps.
A word collected to \(k\in K\) acts by the constant weight \(k\) on almost every site, and that weight is trivial precisely for \(k=1\).
A word with nontrivial \(Q\)-component moves almost every site.
On \(X_i\times B\) the weighted permutations commute with right \(B\)-translation, giving the required approximation after inversion of the action convention if necessary.

For source scope, on 13 December 2026 UTC the delegated agent checked the publisher's HTML of [Soficity for group actions on sets and applications](https://doi.org/10.1007/s40687-025-00526-6), Research in the Mathematical Sciences 12, article 48 (2025), Definition 2.1(1)–(5) and the statement of Theorem 3.6.
The latter gives soficity of the generalized wreath product under the hypotheses here.
It serves for comparison only.
The calculation above supplies the constant action of the base needed in the filtration criterion.
The main agent checked the definition also in [arXiv v3, p. 3](../literature/pdf/GKP25--arxiv-v3.pdf#page=3) and the [statement on p. 11](../literature/pdf/GKP25--arxiv-v3.pdf#page=11).
The proof of that comparison theorem was not audited here.

## Assessment history

### Decision filtration-limits

| Field | Value |
| --- | --- |
| date | 2026-12-13T08:33 |
| status | open |
| reason | The dual test, both transfer assertions, conditional consequences and wreath product application await independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both transfer criteria, jump implication, class and subgroup consequences, and permutational wreath products at the stated scopes. |
| argument | [Proof](#argument) | Whole proof including (1)–(7), the dual maximization, Fourier projection, limits with two indices, recursive quotients, countable sets and the finite-site weights. |
| dependency | [Rank closure](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Lattices, approximating projections, (3), (6), (8)–(10) and the closest projection identity (13). |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | Amalgam reductions and HNN embeddings. |
| dependency | [Tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Torsion in the amalgams. |
| dependency | [Free projections](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) | Additivity for a joint kernel of full expected support, formula (3). |
| dependency | [Two rows](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Group amalgamation and matrix amplification of freeness. |
| dependency | [Finite intersections](Yin_C_A0150_v1.md#argument) | The intersection argument adapted to distinct projections here. |
| dependency | [Coordinate images](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Realization and intersection of regular projections by finite systems. |
| dependency | [Dimension groups](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Formula (8) and subgroup dimensions. |
| dependency | [General approximation](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Theorem 10.1, p. 530 for sofic approximants with one coefficient orbit, and Section 6.3. |
| dependency | [Sofic amalgamation](Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) | Trivial-edge free products. |
| dependency | [Quotients and embedding](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Recursive presentations of the least torsion-free quotients and Chiodo's embedding. |
| dependency | [Integral detection](Yin_C_A0449_v1.md#statement) | Detection of a complex jump by one integral matrix. |
| dependency | [Marked continuity](Yin_C_A0447_v1.md#continuity-when-projections-can-be-recovered) | Continuity under failure of strong Atiyah and universal deletion. |
| dependency | [Coefficient descent](Yin_C_A0459_v1.md#statement) | The constant diagonal case of the finite-site criterion with trivial permutation action of the base. |
| dependency | [Finite extensions](Yin_C_A0377_v8.md#graph-ranks-and-soficity) | Permutation construction for finite extensions of sofic groups. |
| dependency | [Determinant bound](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Sofic groups and their direct powers. |
| dependency | [Sofic action](../literature/pdf/GKP25--arxiv-v3.pdf#page=3) | Gao, Kunnawalkam Elayavalli and Patchell, Definition 2.1, also compared with the publisher HTML. |
| support | [Wreath product comparison](../literature/pdf/GKP25--arxiv-v3.pdf#page=11) | Theorem 3.6 concerns soficity of the whole group. |

### Decision reviewed-filtration-limits

| Field | Value |
| --- | --- |
| date | 2026-12-13T08:40 |
| status | proved |
| reason | The independent review verifies the two limit transfers and the finite-site construction for permutational wreath products. Only the latter invokes the coefficient descent criterion. The limits require the stated rank convergence on amalgams, and the argument has not exhibited a discontinuity. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both transfer criteria, jump implication, class and subgroup consequences, and permutational wreath products at the stated scopes. |
| argument | [Proof](#argument) | Whole proof including (1)–(7), the dual maximization, Fourier projection, limits with two indices, recursive quotients, countable sets and the finite-site weights. |
| dependency | [Rank closure](Yin_C_A0417_v1.md#decision-reviewed-rank-filtrations) | Lattices, approximating projections, (3), (6), (8)–(10) and the closest projection identity (13). |
| dependency | [Normal forms](Yin_C_A0377_v3.md#normal-form-source) | Amalgam reductions and HNN embeddings. |
| dependency | [Tree action](Yin_C_A0377_v5.md#the-algebraic-finite-graph-interfaces-and-their-applicability) | Torsion in the amalgams. |
| dependency | [Free projections](Yin_C_A0007_v13.md#free-vertex-projections-with-a-common-kernel-of-full-expected-support) | Additivity for a joint kernel of full expected support, formula (3). |
| dependency | [Two rows](Yin_C_A0007_v13.md#two-rows-on-the-support-of-their-common-kernel) | Group amalgamation and matrix amplification of freeness. |
| dependency | [Finite intersections](Yin_C_A0150_v1.md#argument) | The intersection argument adapted to distinct projections here. |
| dependency | [Coordinate images](Yin_C_A0158_v2.md#coordinate-projections-of-finite-systems) | Realization and intersection of regular projections by finite systems. |
| dependency | [Dimension groups](Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Formula (8) and subgroup dimensions. |
| dependency | [General approximation](../audits/literature/JZ19/Yin_U001.md#rank-and-approximation-definitions) | Theorem 10.1, p. 530 for sofic approximants with one coefficient orbit, and Section 6.3. |
| dependency | [Sofic amalgamation](Yin_C_A0454_v1.md#decision-reviewed-sofic-descent) | Trivial-edge free products. |
| dependency | [Quotients and embedding](Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words) | Recursive presentations of the least torsion-free quotients and Chiodo's embedding. |
| dependency | [Integral detection](Yin_C_A0449_v1.md#statement) | Detection of a complex jump by one integral matrix. |
| dependency | [Marked continuity](Yin_C_A0447_v1.md#continuity-when-projections-can-be-recovered) | Continuity under failure of strong Atiyah and universal deletion. |
| dependency | [Coefficient descent](Yin_C_A0459_v1.md#statement) | The constant diagonal case of the finite-site criterion with trivial permutation action of the base. |
| dependency | [Finite extensions](Yin_C_A0377_v8.md#graph-ranks-and-soficity) | Permutation construction for finite extensions of sofic groups. |
| dependency | [Determinant bound](Yin_C_A0451_v1.md#sofic-groups-and-arbitrary-conjugacy-classes) | Sofic groups and their direct powers. |
| dependency | [Sofic action](../literature/pdf/GKP25--arxiv-v3.pdf#page=3) | Gao, Kunnawalkam Elayavalli and Patchell, Definition 2.1, also compared with the publisher HTML. |
| support | [Wreath product comparison](../literature/pdf/GKP25--arxiv-v3.pdf#page=11) | Theorem 3.6 concerns soficity of the whole group. |
| dependency | [Reviewed coefficient descent](Yin_C_A0459_v1.md#decision-reviewed-coefficient-descent) | The same criterion using its independently reviewed finite-site proof. |
| review | [Whole independent finding](../audits/reviews/Yin_R_A0402_v1.md#filtration-limits) | All statements, whole proof including both directions of the dual test, the source conventions and the dependence on C459. |

## Current assessment

[Selected decision](#decision-reviewed-filtration-limits)
