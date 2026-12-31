---
author: Yin
---

# Independent review of twisted graph products and position quotients

## Finding

At 2026-12-31T07:34 UTC an isolated agent working for Yin independently checked the entire statement and argument of C2696 v1.
The reviewer had no role in developing the proof and received the fixed mathematical text, the A0006 v2 contract and the indicated mathematical inputs without earlier findings or development discussion.
I find the finite test sufficient, including both special cases.

The transport identity gives the identity map at the group identity and inverse maps for inverse moves.
Adjacency preservation therefore gives an action on the graph product.
For each finite word test one first collects the original and moved sites, reduces each nontrivial lamp product and pulls its surviving syllables back using the fixed site representatives.
These are finitely many requirements on the \(L_i\).
Adding the identities makes injectivity there sufficient to keep every selected syllable nontrivial after any automorphism of \(D_i\).
The quotient and homomorphism choices thus precede the random choices and need no uniformity over future tests.

Put \(t=c_{av}^{-1}a c_v\in H_i\).
In the field at \(a x\), the two sets for the minimum differ, after common left translation, as \(U_i\) and \(\bar t U_i\).
The location of the minimum is uniform on the union, so disagreement has probability \(\lvert U_i\mathbin{\triangle}\bar t U_i\rvert/\lvert U_i\cup\bar t U_i\rvert\).
The left Følner condition handles the finite set of such \(t\) simultaneously.
For a fixed lift, replacing \(c\) by \(c s\) with \(s\in H_i\) gives the following composition before the final factor \(\alpha(c,v_i)^{-1}\),
\[
 \beta_i(\bar s^{-1}\bar h)^{-1}f_i\alpha(s,v_i)^{-1}
 =\beta_i(\bar h)^{-1}\beta_i(\bar s)\beta_i(\bar s)^{-1}f_i.
\]
This proves independence of the representative and, using \(a c\) for the moved site on lift agreement, gives (5) with the stated order of composition.

Both projections to \(Q_{ij}\) exist by normality.
The difference of projected lifts of \(a v_i,b v_j\) is the image of \(h^{-1}a^{-1}b h'\) for some \(h\in H_i,\ h'\in H_j\).
Changing representatives preserves its double coset.
The separation hypothesis excludes every nonedge between distinct tested sites from the list of edge differences in each orientation, also for \(i=j\).
There are finitely many possible positions after the Følner sets are fixed.
In each name field with \(m\) positions and alphabet size \(r\), the collision probability is at most \(\binom m2/r\).
Outside these collisions the orbit index and the separate \(Q_i\) names distinguish sites, even if a pair projection identifies their lifts.
The shared pair field then tests exactly \(w=u z\).
Left translation commutes with the right multiplication by \(z\), so lift agreement transports the entire color.

All choices use finite measurable comparisons or finite tables on standard probability spaces, with measurable tie resolution.
Each site map on the model is a Bernoulli translation on each piece of a finite partition of the fixed position variable.
It preserves probability, has the specified inverse and stays in the product relation, as do the diagonal position moves.
The right suffix has position \(a^{-1}p\), so (5) identifies the letter there with the transported letter at \(p x\).
Invariance bounds the union of the finitely many translated exceptions by the sum of their probabilities, arbitrarily small even after adding the graph test.
On success the map from the induced product respects all edge relations, and retraction from \(K\) ensures that identities are preserved.
The reduced sequence criterion in C1812 applies to the distinct colors and surviving syllables because every required intervening nonneighbor remains one.
Thus a nonidentity lamp product stays nontrivial.
For \(p=1\) the good event depends only on the position variables, leaving the independent lamp shift essentially free.
For \(p\ne1\) the original \(B_P\) coordinate already excludes fixed points almost surely.
The test with no site letters needs only that coordinate.

C2586 part 1 applies to one vertex group per color in each new block and singleton blocks for every position, quotient and unchanged entry, with all repetitions allowed.
This supplies MDC for the product of the separate model relations required by C2694 (2).
The tested alphabet generates each group, and the criterion permits different models for different finite tests.
By C2535 the constant coefficients on the resulting essentially free shift have the left regular trace law, with the original sum on matrix diagonals and zero omitted.
The bound zero covers both A0006 questions on the stated groups only.

For the fixed kernels case the site groups remain in \(\mathcal C\).
The preimage of \(\bar H_i\) is \(H_i\), and normality moves \(N_i\) to the left of \(H_i r H_j\) while \(N_j\) is absorbed on the right.
The original double coset determines the diagonal orbit of the ordered pair, hence its adjacency.
Trivial action of \(N_i\) gives the required factorization with \(f_i\) the identity.
For trivial kernels, splitting the labels on one \(B_P\) supplies all fields equivariantly.
With sofic site groups, C2586 part 2 adds all the color groups to this single entry before part 1 combines them, so no repeated test of \(P\) is needed.

I checked the cited local statements and the proof passages used at these interfaces.
The amenability input is the finite left Følner criterion for the image stabilizers.
I found no missing mathematical input at this scope.
This review does not certify external source editions, unrelated conclusions of the cited claims or completion of A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2696 statement](../../claims/Yin_C_A2696_v1.md#statement) | Entire finite test, product conclusion, determinant bound and special cases. |
| [Finding](#finding) | [C2696 argument](../../claims/Yin_C_A2696_v1.md#argument) | Whole proof, including the transport, quotient, coloring and measured action constructions. |
| [Finding](#finding) | [C1812 argument](../../claims/Yin_C_A1812_v1.md#putting-the-couplings-on-the-graph) | Reduction, induced subgroups and nontriviality of reduced graph products. |
| [Finding](#finding) | [C2535 definition](../../claims/Yin_C_A2535_v1.md#definition-of-the-measured-determinant-condition) | Integral kernels, trace, essential freeness and splitting of labels. |
| [Finding](#finding) | [C2535 action rings](../../claims/Yin_C_A2535_v1.md#action-rings-and-moments) | Constant coefficients and regular trace. |
| [Finding](#finding) | [C2586 statement](../../claims/Yin_C_A2586_v1.md#statement) | Product hypothesis and parts 1 and 2 for finite graph blocks and adjoining sofic entries. |
| [Finding](#finding) | [C2586 argument](../../claims/Yin_C_A2586_v1.md#argument) | Separate block labels and trace, finite graph products and adding sofic groups. |
| [Finding](#finding) | [C2694 criterion](../../claims/Yin_C_A2694_v1.md#a-test-on-probability-spaces) | Sufficiency of the finite full group tests. |
| [Finding](#finding) | [C2694 argument](../../claims/Yin_C_A2694_v1.md#testing-the-product-of-actions) | Endpoint comparisons and product trace in that criterion. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Normalization and restricted scope of the common bound only. |
