---
author: Yin
---

# Finitely many commutations suffice for any finite list of lamp visits

For A0006 v2 on S49, one way to disprove [C2731 (2)](Yin_C_A2731_v1.md#three-consequences-which-also-suffice) would be to find a convergent operator expression that becomes zero only after imposing infinitely many commutations.
A delegated strategy researcher for Yin on 31 December 2026 UTC ruled this out for one visit of each of two types by separating translates of the first coefficient spaces.
The main researcher extended the argument to arbitrary finite products with both signs, arbitrary sets of allowed commutations and coefficients in the full group von Neumann algebra of the position group.

## Statement

### Two types of lamps

Take any discrete group \(H\).
For \(S\subseteq H\) put
\[
           G_S=\langle H,x,y\mid[x,s y s^{-1}]=1,\ s\in S\rangle .
\]
Use left convolution and \(M_H=\mathcal N(H)\) with group probability trace.
The subgroup \(H\) is a retract, and its operators act on every right coset in \(\ell^2(G_S)\).
Use the same finite expression \(A\) in all groups, a sum of products
\[
       a_0 \sigma_1 a_1\cdots \sigma_n a_n,\qquad
       a_j\in M_H,\qquad \sigma_j\in\{x,x^{-1},y,y^{-1}\}.              \tag{1}
\]
Different terms may have different \(n\ge0\), the number of visits.
Write \(A_S\) for the value in \(M_{G_S}\).
If \(A_S=0\), then there is a finite \(S_0\subseteq S\) such that
\[
                       A_{S'}=0\quad\text{for all }S'\supseteq S_0 .     \tag{2}
\]
This holds entrywise for matrices.
There is no bound required on the supports of the coefficients in \(H\) and no condition on ranks or torsion.
In particular the coefficients in (1) can already sum series of all lengths in \(H\).

In fact it suffices to use the algebra of the coefficients, the inverses of the lamp letters and the commutations for \(S_0\) to prove the zero identity by finitely many algebraic operations.
The statement concerns polynomials in the lamp letters and their inverses.
It does not include taking the inverse of an arbitrary sum containing lamps.

### Relevance to marked groups

If \(H\) is finitely generated and recursively presented without torsion, all \(G_S\) are torsion-free.
For finite \(S'\) they embed in the fixed group \(U\) of [C413](Yin_C_A0413_v1.md#statement).
Whenever \(S_i\to S\) pointwise in membership in \(H\), the corresponding marked groups on the fixed generators of \(H\) and the two extra letters converge to \(G_S\).
Thus (2) rules out a loss of a nonzero value in this limit, also for rational expressions of the displayed kind whose inversions inside \(M_H\) are bounded.

## Argument

### Words at the positions

For \(g\in H\) write \(\sigma_g=g\sigma g^{-1}\) and call \(x^{\pm1}\) the first type and \(y^{\pm1}\) the second.
The group is the semidirect product by \(H\) of the group on \(x_g,y_g\), with just the commutations between \(x_g\) and \(y_{gs}\) for \(g\in H,\ s\in S\).
Indeed the action by left translation on the indices preserves these relations, and the formulas for the conjugates give the inverse to the map sending \(x,y\) to the letters at the identity.
An element therefore has a lamp word followed by a final position in \(H\).

We recall the word rule in this graph product, using the [reduction in C1812](Yin_C_A1812_v1.md#argument) in oriented letters.
Moves interchange adjacent letters at commuting distinct generators and cancel adjacent inverses.
In a reduced word, two inverse letters cannot be brought together by interchanges.
Reduced representatives for the same element differ only by interchanges.
Here is a direct check of the latter rule.
On words modulo interchanges, an available cancellation consists of two inverse occurrences with all intervening letters commuting with their generator and at different generators.
Availability is independent of the representative, since the relative order of letters that cannot be interchanged is fixed.
Two available cancellations on disjoint pairs leave each other available and give the same result after both deletions.
For overlapping pairs the three occurrences have alternating signs at one generator and every intervening letter commutes with it.
Either deletion leaves the same class by interchanges.
Length decreases on every deletion, so by induction these comparisons give a unique reduced class.
This class respects also insertion of inverse pairs, hence all defining relations.
In particular each type has at most one possible initial oriented lamp, since occurrences of that type cannot pass one another.
If two initial lamps are possible, they commute with one another.
After choosing a possible first lamp the remaining reduced class is unique, by deleting this first occurrence.

This rule also proves the claimed marked convergence.
For each fixed word only finitely many labels and commutations need testing after moving the \(H\)-letters to the right.
Alternatively for torsion consider the free product \(J=H*\langle y\rangle\) with \(y\) of infinite order.
For \(L=\langle y_s:s\in S\rangle\le J\), the presentation gives
\[
                        G_S=J *_L(L\times\langle x\rangle).
\]
Thus torsion-freeness follows from the [normal form of amalgams](Yin_C_A0377_v4.md#tail-preservation-of-every-finite-reduced-loop), first for \(J\) and then for this splitting.
For finite \(S'\) the presentation is recursive, giving the embedding asserted above.

### Coefficients at the largest possible length

Denote by \(\mathcal A_n\) the expressions (1) with at most \(n\) visits, including sums.
All coefficients of their values at lamp length greater than \(n\) vanish.
At length exactly \(n\), only terms with \(n\) visits contribute, with no cancellations.
For a specified ordered list of visits at positions \(g_1,\ldots,g_n\) and final position \(h\), a term with the given oriented letters has coefficient
\[
  \widehat a_0(g_1)\widehat a_1(g_1^{-1}g_2)\cdots
           \widehat a_{n-1}(g_{n-1}^{-1}g_n)\widehat a_n(g_n^{-1}h).     \tag{3}
\]
Sum this over all lists giving the prescribed reduced class.
There are only finitely many such lists, by the interchange rule.
The calculation follows first by multiplication of group polynomials.
It extends one coefficient at a time by trace square norm approximation with group polynomials.
At each step all other factors are fixed bounded operators, so products converge in trace square norm and every Fourier coefficient converges.
This gives both the vanishing above length \(n\) and (3), without an absolute convergence requirement.

Call a lamp initial for a reduced class if a representative starts with it.
For a class \(\xi\), let \(g\xi\) here denote left translation of every lamp index by \(g\), not a new visit.
The coefficient rules concern the pair of a reduced class and a final position.
We call the coefficients with lamp length \(n\) the top coefficients of an expression in \(\mathcal A_n\).

### Extraction with prescribed initial lamps

We prove the following induction statement for every \(n\ge1\).
Let \(D\) be a finite set of oriented lamps with specified positions, possibly empty.
Suppose the top coefficients at \(S\) of an expression in \(\mathcal A_n\) vanish except on classes admitting an initial lamp in \(D\).
Then by using only finitely many relations from \(S\) we can rewrite it as a sum of an expression in \(\mathcal A_{n-1}\) and finitely many terms
\[
                             \sigma_g B,\qquad
                   \sigma_g\in D,\quad B\in\mathcal A_{n-1}.            \tag{4}
\]
All rewrites here are algebraic identities with coefficients in \(M_H\).
In particular \(\sigma_g\) in (4) includes both group translations in its definition.

Work modulo expressions of fewer than \(n\) visits.
For each oriented letter \(\sigma\) put \(D_\sigma=\{g:\sigma_g\in D\}\).
In a term \(a\sigma B\), extract the part of \(a\) at \(D_\sigma\) as a finite polynomial.
It gives terms \(\widehat a(g)\sigma_g\,gB\) of the form (4).
Subtracting them preserves the hypothesis on the remaining top coefficients by (3).
By taking a basis of each remaining finite-dimensional initial coefficient space we obtain a sum
\[
                            \sum_{\sigma,j} a_{\sigma j}\sigma B_{\sigma j},
                        \qquad B_{\sigma j}\in\mathcal A_{n-1},          \tag{5}
\]
where the functions \(\widehat a_{\sigma j}\) for each \(\sigma\) are linearly independent and vanish on \(D_\sigma\).
For \(n=1\) every output class at length one specifies its only visit.
Its remaining coefficient is zero for all positions by the hypothesis and the vanishing on \(D_\sigma\).
Varying the initial position at fixed relative endpoint makes every coefficient of each \(B_{\sigma j}\in M_H\) zero by independence.
This proves the base.

### The possible starts of a tail

Assume \(n\ge2\) and the extraction statement through \(n-1\).
For a fixed \(\sigma\) in (5), consider a reduced class \(\tau\) of length \(n-1\) and any final position \(k\), both relative to the first visit.
If \(\sigma_1\tau\) is not reduced, then \(\tau\) admits \(\sigma_1^{-1}\) initially, by the cancellation rule.
Here the index \(1\) denotes the group identity.
Otherwise put \(\xi=\sigma_1\tau\).
Consider the top coefficient at \((g\xi,gk)\) as \(g\) varies.
All terms beginning with \(\sigma\) contribute together
\[
             F(g)=\sum_j\widehat a_{\sigma j}(g)
                       \widehat B_{\sigma j}(\tau,k),                  \tag{6}
\]
where the last coefficients are those of the tails at \(S\).
No other initial lamp of this type is possible.

If there is no other initial lamp of \(\xi\), then \(F\) vanishes outside \(D_\sigma\) by hypothesis and on that set by (5), hence all the tail coefficients in (6) vanish.
Otherwise the other possible initial lamp is some \(\rho_s\) of the opposite type, commuting with \(\sigma_1\).
Write \(\xi=\rho_s(s\tau')\) in the translated-class notation.
Its contribution is \(G(gs)\) with
\[
                   G(h)=\sum_j\widehat a_{\rho j}(h)
                              \widehat B_{\rho j}(\tau',s^{-1}k).
\]
An empty family contributes zero.
The sum \(F(g)+G(gs)\) vanishes except possibly for \(g\in D_\sigma\) or \(gs\in D_\rho\).

Put \(V_\sigma=\operatorname{span}_j\{\widehat a_{\sigma j}\}+\ell^2(D_\sigma)\), with the latter functions extended by zero, and similarly for \(\rho\).
By [the right translate separation in C2051 (5)](Yin_C_A2051_v1.md#separating-translates-on-a-finite-union-of-cosets),
\[
             V_\sigma\cap\{g\mapsto v(gs):v\in V_\rho\}=0
                          \quad\text{off a finite set of }s .           \tag{7}
\]
Indeed all cross inner products of the two orthonormal bases tend to zero off finite sets by approximation with finite supports.
The norm of the cross Gram matrix is then less than one.
Split the possible exceptional values of \(F(g)+G(gs)\) into functions on \(D_\sigma\) and on \(D_\rho s^{-1}\), assigning overlaps to just one of them.
Equation (7) now forces \(F\) itself to be supported on \(D_\sigma\).
It vanishes there, and independence gives zero for every coefficient of (6).

Consequently for each \(\sigma\), the top coefficients of every \(B_{\sigma j}\) are supported on classes admitting one of the following finitely many initial lamps.

* the cancelling lamp \(\sigma_1^{-1}\),
* some \(\rho_s\) commuting with \(\sigma_1\) and at one of the finitely many exceptions to (7).

For the second alternative the initial lamp of \(\xi\) remains available after the first \(\sigma_1\) is removed, since they commute and are of distinct types.
The exceptional lists depend only on the finite spaces, not on the class or endpoint.

### Completing the induction

Apply the induction hypothesis to the tails in (5) for both signs of the first type \(x\).
Every resulting term of degree \(n\) now starts either with an immediately cancellable pair or with commuting lamps \(\sigma_1,\rho_s\) after its initial coefficient.
Cancel the former and interchange the latter.
The latter rewrite uses a single defining commutation at the indicated relative position, including for inverses.
Terms of lower degree remain of lower degree after restoring the first visit.
Thus all still unextracted terms of degree \(n\) can be taken to start with type \(y\).
Their top coefficients still satisfy the prescribed support condition.
All statements about starts in this paragraph mean actual displayed starts in (1), allowing an initial coefficient in \(M_H\).

First note a special case.
When only type \(y\) starts the displayed terms and **all** top coefficients vanish, no separation of translates is needed.
In (6) the other contribution is zero even when an \(x\)-start of the reduced class is possible.
Hence every tail of the independent expansion is supported in top degree only on classes admitting the cancelling initial lamp.
Use the induction hypothesis with that one lamp to eliminate the degree \(n\) terms by cancellation.
This special case only uses the induction hypothesis for smaller degree.

Return to the general remaining terms starting with type \(y\).
Extract again the displayed starts in \(D\) and form (5) just for the two signs of \(y\).
The conclusion about the possible starts of a tail still applies, since the functions for the absent type are allowed to have empty list and the point functions on its prescribed positions remain in (7).
Use the induction hypothesis on those tails.
After the cancellations the remaining terms have the form
\[
                        a\,\sigma_1\rho_s B,\qquad
          \sigma=y^{\pm1},\quad \rho=x^{\pm1},\quad
                    B\in\mathcal A_{n-2},
\]
where the displayed pair commutes and \(\widehat a\) vanishes on \(D_\sigma\).
For each term extract from \(a\) the finite polynomial on the positions \(g\) with \(gs\in D_\rho\).
Commuting the pair, its part at \(g\) becomes
\[
                    \widehat a(g)\rho_{gs}\,g\sigma_1 B ,
\]
which has the form (4).
In every unextracted term, a contribution at length \(n\) can now have only the two initial lamps \(\sigma_g,\rho_{gs}\), neither prescribed.
Indeed both are available, and each type has at most one possible initial lamp.
As all extracted terms can contribute at length \(n\) only in the prescribed set, the remaining top coefficients vanish everywhere.
The remaining displayed starts are still of type \(y\), so the special case eliminates this top degree.
This proves extraction.

If \(A_S=0\), use extraction with \(D=\varnothing\).
The rewritten expression of lower degree also vanishes at \(S\).
Induction down to degree zero gives the asserted algebraic identity because the final coefficient is zero already in \(M_H\).
The entire argument used only a finite number of commutations from \(S\), each with its translates and inverse forms.
This proves (2).

## Current assessment

[Selected decision](#decision-reviewed-finite-commutations)

## Assessment history

### Decision initial

| Field | Value |
| --- | --- |
| date | 2026-12-31T12:05 |
| status | open |
| reason | The statement and proof are ready for independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Algebraic transfer of vanishing identities for finite products with arbitrary bounded position coefficients and either sign of each visit. |
| argument | [Argument](#argument) | Top length coefficients, finite supports of possible initial lamps by translate separation, and extraction by induction. |
| dependency | [C2051](Yin_C_A2051_v1.md#decision-reviewed-rectangular-observations) | Separation of translates in (5), used also with point functions. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Normal forms and torsion for the specified amalgam. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Embedding the groups with recursive presentations. |
| support | [C1812](Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) | Comparison with graph product reduction. The word rule is checked directly here. |
| support | [C2731](Yin_C_A2731_v1.md#decision-reviewed-single-coordinate) | Motivation via the scalar zero criterion, with no rank hypothesis used for the transfer. |

### Decision reviewed-finite-commutations

| Field | Value |
| --- | --- |
| date | 2026-12-31T12:10 |
| status | proved |
| reason | The independent review confirms the relative positions and the induction for both signs. The single-type zero case uses only shorter tails, so the final extraction makes no circular appeal at its own length. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Algebraic transfer of vanishing identities for finite products with arbitrary bounded position coefficients and either sign of each visit. |
| argument | [Argument](#argument) | Top length coefficients, finite supports of possible initial lamps by translate separation, and extraction by induction. |
| dependency | [C2051](Yin_C_A2051_v1.md#decision-reviewed-rectangular-observations) | Separation of translates in (5), used also with point functions. |
| dependency | [C377 v4](Yin_C_A0377_v4.md#decision-reviewed-compatible-finite-graphs) | Normal forms and torsion for the specified amalgam. |
| dependency | [C413](Yin_C_A0413_v1.md#decision-reviewed-conjugacy-orbit) | Embedding the groups with recursive presentations. |
| support | [C1812](Yin_C_A1812_v1.md#decision-reviewed-graph-coupling) | Comparison with graph product reduction. The word rule is checked directly here. |
| support | [C2731](Yin_C_A2731_v1.md#decision-reviewed-single-coordinate) | Motivation via the scalar zero criterion, with no rank hypothesis used for the transfer. |
| review | [R2721](../audits/reviews/Yin_R_A2721_v1.md#finding) | Full independent review of finite commutations including arbitrary bounded coefficients in the position group and the marked-group examples. |
