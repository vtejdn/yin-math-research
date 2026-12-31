---
author: Yin
---

# Rank comparison and logarithmic bounds for changes at the last level

## Finding

At 2026-12-31T22:45 UTC an isolated agent for Yin independently checked the entire statement and argument of [C2837 v1](../../claims/Yin_C_A2837_v1.md#statement) and found that (1)–(3) follow with the stated quantifiers.
The reviewer had no part in developing the proof and received the fixed mathematical text, the specified inputs below and the Task contract without development discussions, defenses or prior findings.
The review takes the specified results as given and checks their applicability.

### Two finite constructions

At the first stage only the acting groups and site sets need to be finite.
For a fixed word, multiplying by \((b,t)\) after a prefix with top component \(h\) inserts each entry \(b_i\) at \(hi\).
Inverting a mark first moves its inverted entries by \(t^{-1}\).
Thus the two tests preserve the top identity and the partition of the ordered bottom letters by final address, even for a nonfaithful action.
The bottom products are then evaluated in the original groups on each side.

Write \(H\) for the product of the source bases at this stage and \(m=|T_*|\).
Identifying each copy of \(\ell^2(H)\) by \(\delta_h\mapsto\delta_{u_fh}\) gives the claimed blocks since only terms of \(u_f^{-1}Xu_g\) in \(H\) can contribute.
The trace of each diagonal block of the range projection sums its matrix coefficients at \(u_f\), equal to those at the identity by right translation.
Hence the expanded rank is \(m\) times the original rank on each side, with no division by matrix width.
The top component is unchanged by substitution, so extraction of the blocks commutes with the map.
The pullback of image rank is normalized because the base algebra map is unital.
Since \(H\) is a finite product of finitely generated free groups, [C2073](../../claims/Yin_C_A2073_v1.md#simultaneous-matrix-substitutions-for-products-of-free-groups) gives the regular rank of \(H\) as the greatest normalized Sylvester rank, so it dominates this pullback.
Cancelling \(m\) gives the required direction even for mixed rectangular matrices.

The second construction takes finite quotients of the source stages alone.
Completion of the partial generator permutations preserves all suffix paths used in evaluating the selected reduced words at the identity.
Using one quotient per permuted family of sites preserves the action and separates the prescribed differences, also in a finite product of stages.
In each finite quotient the nonzero Gram eigenvalues have product at least one by the integral characteristic polynomial, including the empty product.
Take \(p\) to be the input width and \(B\) the larger of one and the formal sum of absolute coefficients.
With the trace divided by group order, the positive logarithms sum to at most \(p\log B\), so the negative logarithms give (4).
Moment convergence on \([0,B]\) follows from the word tests and the fixed input width.
The open interval \((0,t)\) transfers (4) first to the stages and then to the limit.
The error in integrating \(\min(1,x/t)\) in place of the positive support indicator is bounded by that same mass.
This proves rank convergence for integral tests also on mixed stages as their least index grows, since their word traces factor and the estimate is uniform.
For \(s\) complex scalar generators, this supplies exactly the \(2^s\) distinct source indices of [C458 (1)](../../claims/Yin_C_A0458_v1.md#statement) on the bounded unitary tuples.
Convergence of nullity gives convergence of rank by subtraction from the fixed input width.
Weak convergence on the image side now suffices, since
\[
 r_{\rm image}\le\liminf_j r_{{\rm image},j}
 \le\liminf_j r_{{\rm source},j}=r_{\rm source}.
\]
No separation property of \(P\) enters.

### Recursive actions and products

In [C2833 (1)](../../claims/Yin_C_A2833_v1.md#statement) the directed generator \(d_x\) fixes \(e^{n-1}x\) and has its sole nonidentity bottom translation there.
The section at \(e^n\) has trivial root action.
At each smaller depth the support of the local translations of \(gh\) lies in the support for \(h\) together with the inverse image under \(h\) of the support for \(g\).
For fixed words and depth this gives finitely many transported vertices, including those needed for inverses and the two listed sites.
Separating the letters and products in these computations prevents extra collisions in the finite alphabets.
The support inclusion excludes any further vertices, and the local translations detect the identity on the truncated tree.
This verifies both tests even though projection of the alphabet need not intertwine the actions on every vertex.
Restriction to the generated subgroups preserves the regular trace by the right coset decomposition, giving the comparison from \(Q_{n+1}\) to \(G_n(P,\rho)\).

For arbitrary products a nonidentity word on either side has a witness coordinate.
Taking increasing finite unions of witnesses for the countable word list gives both trace limits, also when the set of coordinates is uncountable.
On the source a nontrivial finitely generated subgroup projects onto a nontrivial finitely generated subgroup of some locally indicable factor.
For a fixed integral template both the occupied positions and the coefficient norm are bounded after any identifications.
Thus [C1271 (3)](../../claims/Yin_C_A1271_v1.md#statement) with index one bounds the negative logarithms by \(p\log B+C'\log(2+B)\), which suffices for the same rank limit.
Applying the image inequality again proves (2).
Repeating coordinates with identity words in the unused copies gives the separate replicated marks, and empty products give identical evaluations.

### Effective range and scope

Use the enlarged \(l\) for [C2835 (3)](../../claims/Yin_C_A2835_v1.md#tests-against-a-model).
At coordinate \(s\), substitution multiplies the test length by at most \(2^{n_s-2}/l\).
By C2833 the three coordinate evaluations agree on each identity test with the one in \(Q_{n_s}\).
Taking the conjunction over \(s\) gives agreement for the products.
A nontrivial subgroup of \(G\) generated by words of length at most \(l\) has a nontrivial generator detected by a projection through \(G_{n_s}(P_s,\rho_s)\) to \(Q_{n_s}\).
Its image maps onto the integers, giving \(P_l=1\).
The coordinate argument gives local indicability for \(J\) and \(L_0\).
Equation (2) on the required power gives zero error against \(J\), so the finite rank rule also gives equality with \(L_0\).
Using each locally indicable group as its own model gives the same bound there.
The zero-error estimate at infinity covers both logarithms off the kernel, including for relative inverses and specializations where listed polynomials vanish.
All constants and tests come from the expression and marking length before choosing any coordinates or scalar values.
For the four original marks the length restriction holds once \(2^{n-2}\ge l\).

The cited project inputs cover the non-elementary steps used here.
Their proofs and underlying external sources were outside this review.
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) asks for conclusions across all discrete groups and the torsion-free class.
The uniform logarithmic conclusion here covers the indicated markings and lengths only, leaving those general questions open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2837_v1.md#statement) | All hypotheses and conclusions of (1)–(3), including products, replicated marks, effective lengths and complex specializations. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2837_v1.md#argument) | Entire proof, including both finite constructions, rank limits, tree models and the applications of the given results. |
