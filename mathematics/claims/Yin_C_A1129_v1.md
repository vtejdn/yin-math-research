---
author: Yin
---
# Reading a rational identity along a sequence of subgroup copies

Let \(p\) be prime.
We compare rational evaluation in a completed group ring at \(p\) with evaluation in the affiliated algebra after adding free letters centralizing a subgroup.
One set of finite upper triangular substitutions suffices in both rings.
On the analytic side an invariant projection replaces convergence of a power series of unbounded operators.
On the arithmetic side each coefficient of a Magnus expansion can be read on a group containing several copies of the original group.

I developed this application of the rank comparison in [C1003](Yin_C_A1003_v1.md#the-ambient-rank-comparison) on 21 December 2026 UTC for Yin in [A0008](../tasks/Yin_T_A0008_v2.md#original-question).
The graph product application is parallel to [C744 v2](Yin_C_A0744_v2.md#statement) for stable finiteness.

## Statement

### Centralizing letters

Use
\[
           U_G=L^0(\mathcal N(G)),\qquad
           \mathcal B_p(G)=\varprojlim_a(\mathbb Z/p^a\mathbb Z)G.
\]
Write \(\mathrm{EF}_p(G)\) for the following two assertions.
Every square matrix \(A\) over \(\mathbb ZG\) invertible modulo \(p\) has an inverse over \(U_G\).
For every such \(A\) and integral row \(B\) and column \(C\) over the group, one has
\[
            BA^{-1}C=0\text{ in }\mathcal B_p(G)
              \quad\Longleftrightarrow\quad
            BA^{-1}C=0\text{ in }U_G .                                \tag{1}
\]
The inverse in the completion always exists, by lifting the two-sided inverse modulo \(p\) and using geometric series.
Write \(\mathrm{EF}_p^\infty(G)\) for \(\mathrm{EF}_p(G^n)\) at every \(n\ge1\).
We use discrete groups, without any determinant or torsion hypothesis.

For a subgroup \(H\le G\) and a free group on a family \(t_i\), put
\[
     \Gamma=\langle G,t_i\mid t_i h=h t_i\quad(h\in H)\rangle
                   =G*_H(H\times F).
\]
The inverse assertion alone is equivalent for \(\Gamma\) and \(G\), for **every** \(H\).
For (1) use the following condition.

For each integer \(k\ge0\), take a family of lists of embeddings
\[
                       \alpha_j:G\longrightarrow L\qquad(0\le j\le k)
\]
agreeing on \(H\) within each list.
The target group \(L\) may vary.
For every finite selection of inequalities of the form
\[
    \alpha_j(g)\ne w\big(\alpha_{j+1}(G),\ldots,\alpha_k(G)\big),
       \qquad 0\le j< k,\quad g\in G\setminus H,                    \tag{2}
\]
there must be a list satisfying all of them at once.
Here \(w\) is a prescribed word in labeled elements of the later copies.
Each family must be nonempty.

If \(\mathrm{EF}_p(L)\) holds for all the targets, then \(\mathrm{EF}_p(\Gamma)\) holds.
The same is true with only one fixed implication in (1) throughout, together with the inverse assertion.
In fact the two vanishing tests reduce to precisely the same products on these lists, as given in (4) below.

### Consequences

1. If \(\mathrm{EF}_p(G)\) holds, then \(\mathrm{EF}_p(G\times F)\) holds for every free group.
   The same hypothesis gives \(\mathrm{EF}_p(\Gamma)\) whenever each \(g\notin H\) has infinite orbit under conjugation by \(C_G(H)\) or can be separated from \(H\) in some finite quotient of \(G\).
   These alternatives may depend on \(g\).
   In particular the result holds for separable subgroups, and for \(G*F\) if every nonidentity element of \(G\) has infinite conjugacy class.
2. Suppose \(H\) is the common equalizer of pairs of homomorphisms \(r_i,s_i:G\rightarrow K_i\).
   It suffices to have \(\mathrm{EF}_p\) on \(G\) times arbitrary finite products of the \(K_i\), allowing repetitions.
   If each \(K_i=G\), then \(\mathrm{EF}_p^\infty(G)\) is equivalent to \(\mathrm{EF}_p^\infty(\Gamma)\).
   This includes every retract \(H\) of \(G\).
3. For the graph product \(J\) of any family of vertex groups, \(\mathrm{EF}_p^\infty(J)\) is equivalent to \(\mathrm{EF}_p\) on all finite products of the vertex groups with repetitions.
   In particular for any nonempty graph with all vertex groups \(G\),
   \[
                         \mathrm{EF}_p^\infty(J)
                              \ \Longleftrightarrow\
                         \mathrm{EF}_p^\infty(G).                    \tag{3}
   \]
   For the inverse assertion alone on \(J\), it suffices to assume that assertion on every finite product with **distinct** vertices.

All implications hold separately at each prime.
No implication from \(\mathrm{EF}_p\) on arbitrary individual factors to \(\mathrm{EF}_p\) on their direct product is assumed.

## Argument

### Linearization at the identity

Subgroup inclusions preserve the regular law, ranks, affiliated operations and the two evaluations, by decomposition into right cosets and injection at each modulus.
See [C373 v3](Yin_C_A0373_v3.md#actual-subgroup-inclusion-and-containment-of-the-rational-coefficients).
Every test on \(\Gamma\) uses only finitely many letters, including those used in an inverse modulo \(p\).
Thus take \(t_1,\ldots,t_m\).

By the [group trace calculation of C839](Yin_C_A0839_v1.md#a-loop-and-a-graph), the regular law on \(\Gamma\) is the reduced tracial graph with vertex \(\mathcal N(G)\) and loops transporting \(\mathcal N(H)\) identically.
By [C1003](Yin_C_A1003_v1.md#the-ambient-rank-comparison), the regular rank of every matrix over \(\mathbb Z\Gamma\) dominates its rank after substituting any units commuting with the copy of \(\mathcal N(H)\) in a rank-preserving extension of \(U_G\).
In particular specialize all \(t_i\) to \(1\).
If \(A\) is invertible modulo \(p\), so is its specialization.
The inverse assertion for \(G\) therefore gives full regular rank of \(A\), hence its invertibility over \(U_\Gamma\) by relative inversion.
This proves the inverse assertion.

For a rational evaluation on \(\Gamma\) introduce an unknown for the solution of \(Az=C\) and intermediate columns for each successive letter or group coefficient on the inputs in \(A,B,C\).
Use one additional initial coordinate fixed to the scalar input by an identity equation.
An inverse letter uses \(t_i y=x\) in place of \(y=t_i^{-1}x\).
The auxiliary pivots are units also modulo \(p\).
Eliminating them recovers the original system, and the final output is a linear combination of coordinates over \(\mathbb ZG\).
Thus with new \(B,C\) over \(\mathbb ZG\) the same two evaluations have the form
\[
         x=B\left(A_0-\sum_i A_i(t_i-1)\right)^{-1} C,
              \qquad A_i\in M_d(\mathbb ZG)\quad(0\le i\le m).
\]
The new pivot is invertible modulo \(p\), and so is \(A_0\) by specialization.
In either ring on \(G\) put \(D_i=A_0^{-1}A_i\), \(v=A_0^{-1}C\).
From now on assume the inverse assertion on \(G\), which follows also from that on any target containing \(G\).

We claim in **each** evaluation that \(x=0\) is equivalent to the vanishing, for all lengths, letter lists and lists of embeddings above, of
\[
  \boxed{\quad
   \alpha_0(BD_{i_1})\,\alpha_1(D_{i_2})\cdots
                      \alpha_{k-1}(D_{i_k})\,\alpha_k(v).
               \quad}                                               \tag{4}
\]
At length zero use \(\alpha_0(Bv)\).
The target is \(U_L\) or \(\mathcal B_p(L)\) respectively.
Each product is a rational evaluation over \(\mathbb ZL\) with pivot invertible modulo \(p\), by upper triangular block inversion as in [C587](Yin_C_A0587_v1.md#rational-operations-and-powers-of-a-prime).

### Upper triangular tests

For a fixed list use \(k+1\) copies with diagonal action \(\operatorname{diag}(\alpha_0,\ldots,\alpha_k)\) on \(G\).
Put
\[
                  t_i\longmapsto I+\sum_{j:\,i_j=i}e_{j-1,j},
                        \qquad 1\le j\le k
\]
where the bounds on \(j\) apply to the sum.
These units commute with the action of \(H\).
On the affiliated side the diagonal map on \(U_G\) preserves rank for the normalized copy trace and the commutation holds for all of \(\mathcal N(H)\).
The upper triangular pivot is invertible in both evaluations, and the top right entry of the substituted rational value is (4).
Indeed, after multiplying the equations on the left by the diagonal inverse of the copies of \(A_0\), the strict upper blocks on the first superdiagonal are \(-\alpha_{j-1}(D_{i_j})\).

The substitution gives a continuous homomorphism on the completions, so vanishing in the completion implies vanishing in (4).
For affiliated evaluation the substituted units need not be unitary.
Apply the purely algebraic rank comparison above to the bordered matrix obtained by adjoining \(C,B,0\) to the pivot.
If \(x=0\), the regular rank of the border is \(d\).
Its substituted rank is at most \(d\), while the substituted pivot already has rank \(d\).
Elimination forces the entire substituted value to vanish.
This proves necessity on both sides.

### Detecting a nonzero digit

There is a presentation
\[
             \Gamma=F_{\{1,\ldots,m\}\times G/H}\rtimes G
\]
where \(G\) acts by left translation on the cosets and the free generator at \((i,gH)\) goes to \(g t_i g^{-1}\).
The assignments in both directions are inverse by the defining relations.
At each modulus use the expansion of a free generator as \(1+X_{i,gH}\) in noncommuting variables, with inverse the alternating geometric series.
Together with the action of \(G\) on the variables this gives an injective expansion on the group ring.
Indeed the [separated powers argument of C744 v2](Yin_C_A0744_v2.md#separated-powers) gives injectivity for the free group with coefficients modulo \(p^a\), and the trailing group element in \(G\) is retained.
All homogeneous parts of any such expansion at fixed modulus are finitely supported.
Equivalently we use products of homogeneous sums by degree, with the multiplication rule \(gX_{i,c}=X_{i,gc}g\).

For prescribed letters \(i_1,\ldots,i_k\) a term
\[
             g_0(t_{i_1}-1)g_1\cdots(t_{i_k}-1)g_k
\]
has a single monomial with labels
\[
         (g_0 H,\ g_0 g_1 H,\ldots,g_0\cdots g_{k-1}H,\ g_0\cdots g_k).
\]
Every such list occurs, and two tuples give the same list exactly up to passing elements of \(H\) across adjacent positions.
Indeed align the first entries by passing their difference to the next position and repeat.
In the top right entry of the triangular test this monomial gives \(\alpha_0(g_0)\cdots\alpha_k(g_k)\), independently of the passes.
All other degrees or different letters give zero in that entry.
This reading of coefficients holds for every group-ring element by expanding inverse letters through degree \(k\), since a product of more than \(k\) strict upper triangular factors vanishes even with diagonal factors interspersed.

A finite collection of distinct label lists can be made distinct in the target.
For each pair pass elements of \(H\) to align entries as long as possible.
If only the last entries differ, injectivity suffices.
Otherwise equality of the two target products would equate the image of a difference outside \(H\) at the first unaligned position with a word in the later copies.
Exclude all these equalities at once by (2).
A nonzero expansion at any modulus therefore gives a nonzero top right entry for some test.
Applied to \(x\) modulo that modulus this proves sufficiency of (4) in the completion.

### Removing the later copies

Here is the analytic substitute for comparing monomials.
For a matrix \(Y\) over an affiliated group algebra let \([Y]_H\) be the smallest projection over \(\mathcal N(H)\) containing its range.
It is the support of the entrywise conditional expectation onto \(\mathcal N(H)\) of the range projection, by [C1003](Yin_C_A1003_v1.md#several-transport-relations).
Suppose two subgroups \(P,Q\) of a common group intersect in \(H\).
For \(X\) over \(U_P\) and \(Y\) over \(U_Q\) one has
\[
         XY=0\quad\Longleftrightarrow\quad X[Y]_H=0,\qquad
                  [XY]_H=[X[Y]_H]_H.                                \tag{5}
\]
Indeed the range projection of \(Y\) belongs to the matrix algebra over \(\mathcal N(Q)\).
Its expectation onto \(\mathcal N(P)\) equals its expectation onto \(\mathcal N(H)\), by Fourier coefficients.
Hence the smallest \(P\)-projection containing that range is already \([Y]_H\).
The kernel projection of \(X\) is over \(\mathcal N(P)\), so it contains the range of \(Y\) exactly when it contains \([Y]_H\).
The second equality follows by applying the first to \((1-e)X\) for each \(H\)-projection \(e\).

For any fixed \(k\) we may use the vanishing of (4) in an auxiliary group with
\[
       \alpha_j(G)\ \cap\
        \langle\alpha_{j+1}(G),\ldots,\alpha_k(G)\rangle
                              =\alpha_j(H)\qquad(0\le j<k).         \tag{6}
\]
To see this, direct the finite requirements (2) by inclusion and choose one list for each.
Pass to a convergent subnet of the kernels of the induced maps on the free product of the \(k+1\) copies of \(G\), in the compact space of subsets with pointwise membership.
The limit is a normal subgroup since all group tests here involve only finitely many membership conditions at a time.
The quotient gives embeddings agreeing on \(H\), and (2) gives (6).
The vanishing passes to this quotient even though we assume no evaluation property for it.
Indeed use the upper triangular pivot and its border as matrices over that fixed free product.
Each regular word trace converges to the regular word trace in the quotient.
Thus the ranks of the borders in the limit are at most the lower limits of their ranks.
This is the [lower semicontinuity of C1074](Yin_C_A1074_v1.md#spectral-measures-and-inverse-operations), here immediate by testing continuous functions increasing to the positive support indicator on a common bounded interval for the squared singular values.
Uniform polynomial approximation on that interval reduces each test to the converging word traces.
All diagonal pivots remain invertible by the inverse assertion on \(G\).
For this argument choose the border with just the first output and last input, so that its Schur complement tests only (4).
Its rank along the subnet is the full pivot size, forcing the same equality in the quotient.

In \(G\) define the following projections, over \(\mathcal N(H)\), indexed by words in the indices \(i\),
\[
                 p_\varnothing=[v]_H,\qquad p_{iw}=[D_i p_w]_H .
\]
Identify the \(H\)-copies in (6).
Starting at the right of (4), apply (5) with \(P\) the current copy and \(Q\) generated by the later copies.
For the final step one obtains \(BD_i p_w=0\) for every \(i,w\), and \(Bv=0\) from length zero.
Since \(B\) itself is only over \(G\), we must retain this last multiplication on the left of the **first** \(D_i\).
In particular these equalities alone do not say \(Bp_w=0\).

To record the resulting invariant subspace let \(p=\bigvee_w p_w\).
For every \(i\), \(D_i p\) has range in \(p\) and \(BD_i p=0\), since the kernels of \((1-p)D_i\) and \(BD_i\) contain all \(p_w\).
Set
\[
                         T=I-\sum_i D_i(t_i-1).
\]
In \(U_\Gamma\) each \(t_i\) commutes with \(p\), so \(T\) preserves the range of \(p\).
It is invertible on the full module, by the pivot assertion.
Its restriction maps the range of \(p\) onto itself, since the image on affiliated columns is a projection module of the same finite trace.
Thus \(z=T^{-1}v\) belongs to that module.
As \(v=Tz\) and \(BD_i p=0\), we get \(Bz=Bv=0\).
This is \(x=0\) and finishes the proof of (4) on the affiliated side.
Comparing (4) on the targets proves the asserted transfer of (1).

### Constructing the lists

For \(H=G\) take every copy to be the identity into \(G\).
Also \(\mathrm{EF}_p(G)\) passes to a product of \(G\) with any finite group \(K\).
Use the faithful matrix expansion on the regular basis of \(K\), both modulo each \(p^a\) and in the regular tracial algebra.
Full rank is then the full expanded rank on \(G\), and equality of expanded rational matrices follows entry by entry.
The same reasoning applies to each implication separately.

For pairs \(r_i,s_i\) agreeing on \(H\), separate a finite list of differences outside \(H\) whenever possible by selecting finitely many of the pairs.
Combine the chosen pairs into maps \(r,s\) to their product \(K\).
Use a copy of \(K\) for each cut between consecutive positions.
Into \(G\times K^k\) put \(g\) itself in the first component of \(\alpha_j(g)\).
At the cut after position \(l\) put \(r(g)\) if \(j\le l\) and \(s(g)\) otherwise.
For a forbidden equality at position \(j\), the component in \(G\) would make the later word evaluate to \(g\).
The cut just after \(j\) would then give \(r(g)=s(g)\).
Thus (2) holds for a common equalizer.

For the mixed alternative in part 1 use only finite targets for these pairs.
If a finite quotient \(\varphi:G\rightarrow Q\) separates \(g\) from \(H\), put \(D=\varphi(H)\).
In the finite group \((C_2)^Q\rtimes Q\) with left translation action, use the inclusion of \(\varphi\) and its conjugate by the indicator of \(D\).
These agree precisely on \(\varphi^{-1}(D)\).

For the remaining requirements, choose \(a_j\in C_G(H)\) backwards from the last position and put \(a_j g a_j^{-1}\) in the \(G\)-component instead of \(g\).
To retain the cut test use a further finite component with the diagonal list of quotient maps \(\varphi(g)\) at all positions, independent of \(a_j\).
This determines the value of every later word under all the maps used to define \(s\), so the cut argument still applies.
For a required inequality involving \(g\) with infinite orbit the later word now has a fixed \(G\)-component at the time of choosing \(a_j\).
One must avoid at most a coset of an infinite index subgroup of \(C_G(H)\) for each such constraint.
Finitely many such cosets cannot cover a group by B. H. Neumann's lemma, as stated in [Lettl and Sun, Theorem 1.1, p. 341](../literature/pdf/LS08.pdf#page=1).
Indeed in the direct sum of the permutation Hilbert spaces on the corresponding infinite coset spaces, the closed convex hull of the orbit of the tuple of base point vectors contains zero.
Its unique minimum norm vector is invariant and each infinite transitive permutation space has no nonzero invariant vector.
A finite cover would give inner product at least one throughout the orbit against the tuple of indicators of the finitely many specified cosets, a contradiction.
This proves part 1 over a product with just a finite group.

### Passing to products and graphs

For a further factor \(L\) one has
\[
        L\times\Gamma=\langle L\times G,t_i\mid
                            [t_i,L\times H]=1\rangle .
\]
An equalizer description using \(K_i\) on \(G\) gives the same one on \(L\times G\) by first forgetting \(L\).
Thus if \(K_i=G\), one can replace any one \(G\)-factor by \(\Gamma\) at the cost of allowing more \(G\)-factors in the hypothesis.
Induction on the number of replacements proves the power assertion in part 2.
For a retract take the identity and the retraction followed by inclusion.

For a finite graph remove a vertex with group \(A\), let \(D\) be the remaining product and \(H\le D\) the graph product on the neighbors.
Then \(H\) is a retract by deleting the other vertices, and the original graph product is \(D*_H(H\times A)\), as in [C744 v2](Yin_C_A0744_v2.md#deleting-one-vertex).
It embeds into the group obtained from \(G=D\times A\) by adjoining one letter centralizing \(H\times\{1\}\).
Use \(D\) itself and \(tAt^{-1}\).
For injectivity represent any word as
\[
                     d_0 a_1 d_1\cdots a_n d_n
\]
with each \(a_i\ne1\) and internal \(d_i\notin H\), by moving elements of \(H\) across \(A\) and combining adjacent entries.
If \(n>0\), after substitution no return between opposite letters has intervening coefficient in \(H\times\{1\}\).
It is therefore a nontrivial word by C839.
If \(n=0\), use the inclusion of \(D\).

At the inverse assertion alone this argument requires only that assertion for \(D\times A\).
Apply induction to the smaller graph with the extra direct factor \(A\) retained.
More explicitly, a product with any extra factor can be kept throughout the induction by the displayed presentation of \(L\times\Gamma\).
This proves the assertion using distinct vertices.
For \(\mathrm{EF}_p^\infty\), products of finitely many copies of a graph product are graph products by joining the graphs with all cross edges.
Equivalently keep an extra factor \(L\) and prove \(\mathrm{EF}_p^\infty(L\times J)\) assuming \(\mathrm{EF}_p\) on all finite products of \(L\) and the vertex groups with repetitions.
Induct with \(L\times A\) as extra factor for the smaller graph, then apply part 2 to the retract \(L\times H\) of \(L\times D\times A\) and use the embedding.
This argument works for arbitrary graphs by restriction to the finite subgraphs used in the test and in the inverse modulo \(p\), since full subgraphs are retracts.
Conversely all finite products of vertex groups occur in powers of the graph product.
This proves part 3.

## Current assessment

[Selected decision](#decision-reviewed-triangular-tests)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:46 |
| status | open |
| reason | The paired triangular tests and the single-group and power consequences await independent inspection. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inverse assertion, transfer in either direction of (1), centralizers, common equalizers, all powers and graph products. |
| argument | [Argument](#argument) | Linearization, (4) in both evaluations, separation by (2), subgroup support, compactness, invariant projection, conjugacy and graph induction. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Regular and affiliated subgroup inclusion used independently of any division hypothesis. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Products of integral rational evaluations by triangular pivots, independent of determinant hypotheses. |
| dependency | [C744 v2](Yin_C_A0744_v2.md#decision-reviewed-power-tests) | Free group expansion over residue rings at each prime power and the deletion of a graph vertex. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced word test and regular group trace on the loop. |
| dependency | [C1003](Yin_C_A1003_v1.md#decision-reviewed-transports) | Greatest rank over the ambient affiliated vertex and smallest subgroup projection. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Lower semicontinuity of the bordered rank in the marked limit. |

### Decision reviewed-triangular-tests

| Field | Value |
| --- | --- |
| date | 2026-12-21T17:51 |
| status | proved |
| reason | The independent review verifies the common vanishing criterion, the marked limit, both evaluation implications and the product arguments. The attribution to Neumann adds the source locator identified in the review to the existing direct proof. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Inverse assertion, transfer in either direction of (1), centralizers, common equalizers, all powers and graph products. |
| argument | [Argument](#argument) | Linearization, (4) in both evaluations, separation by (2), subgroup support, compactness, invariant projection, conjugacy and graph induction. |
| dependency | [C373 v3](Yin_C_A0373_v3.md#decision-reviewed-subgroup-division-criterion) | Regular and affiliated subgroup inclusion used independently of any division hypothesis. |
| dependency | [C587](Yin_C_A0587_v1.md#decision-reviewed-completed-ring-evaluations) | Products of integral rational evaluations by triangular pivots, independent of determinant hypotheses. |
| dependency | [C744 v2](Yin_C_A0744_v2.md#decision-reviewed-power-tests) | Free group expansion over residue rings at each prime power and the deletion of a graph vertex. |
| dependency | [C839](Yin_C_A0839_v1.md#decision-reviewed-reduced-graph-law) | Reduced word test and regular group trace on the loop. |
| dependency | [C1003](Yin_C_A1003_v1.md#decision-reviewed-transports) | Greatest rank over the ambient affiliated vertex and smallest subgroup projection. |
| dependency | [C1074](Yin_C_A1074_v1.md#decision-reviewed-affiliated-laws) | Lower semicontinuity of the bordered rank in the marked limit. |
| support | [Lettl and Sun](../literature/pdf/LS08.pdf#page=1) | Attribution of the coset covering lemma, proved here by a convex hull argument. |
| review | [R1081](../audits/reviews/Yin_R_A1081_v1.md#finding) | Both directions of (4), transfer of (1), the inverse assertion alone, the different choices of embeddings and all product and graph conclusions. |
