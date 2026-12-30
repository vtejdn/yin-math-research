---
author: Yin
---

# Independent review of simultaneous coordinate choices over a complex division ring

## Finding

At 2026-12-30T01:37 UTC an isolated agent with no role in proof development checked the complete statement and argument of [C2507 v1](../../claims/Yin_C_A2507_v1.md#decision-initial) through the initial decision, Git blob `ccf1e3175f2bf032cd1e4d287fe395ad5e3fccf6`.
The proposal was the sole mathematical input, with no development discussion, author defenses or prior findings supplied.
The proof establishes (1) and all three closure assertions.
The review covers this lemma alone and leaves its applications to A0006 outside the verdict.

Every fixed finite complex linearly independent list in \(D\) remains independent over the scalar ultrapower \(K\), so the tensor ring \(R\) embeds in \(E\).
Polynomial growth forces the two images of \(D\otimes L_j\) to intersect nontrivially for some \(j\), since their right \(D\)-dimensions both equal \(\dim_{\mathbb C} L_j\).
The side of multiplication is essential.
If \(ch=dk\ne0\), then \(ac^{-1}=ah(ch)^{-1}\) and \(c^{-1}d=hk^{-1}\).
These identities give both common denominators and the product rule for fractions, and justify the corresponding valuation rules.

In the enlargement argument a single shape, failure type and any required pivot set persist on a set in the ultrafilter.
Elimination over \(F\) preserves the ranks computed in \(E\).
Right multiplication of each kernel column by its own common denominator preserves the basis, whereas inverse and normalized entries retain their two fraction components.
Finitely many fixed tensor coefficients suffice for all these data, so a single tail captures them and intersects the set where the component identities, ranks and nonvanishing conditions hold.
This proves uniformity even for prescribed valid pivot sets.

The maximal dominating local ring extends the Gauss valuation because an excluded \(t\) makes \(t^{-1}\) integral, and the finite module argument permits localization over the same maximal ideal.
Two terms attaining the same minimum value in an algebraic relation express the value of its nonzero root as a difference of base values divided by a nonzero integer.
For fixed rational function coefficients the exceptional primes are finite and their exponents tend to infinity whenever selected along an infinite subsequence.
Thus coarsening gives \(v(c)=0\) for each fixed \(c\in\mathbb C^\times\) while preserving \(v(q)=1\).
Lifting a transcendence basis and extending algebraically embeds \(k\) over \(\mathbb C\) into \(K\), so \(D\otimes k\) embeds in \(R\).
Consequently products of tensors scaled to minimum value zero have nonzero reduction, establishing multiplicativity before passage to fractions.

The fixed finite space \(V'\) makes each score modulo infinitesimals the truncated minimum of the actual fraction values, for any chosen presentations.
Scaling a minimum pivot on the right makes its column integral, and clearing later pivot rows in earlier columns uses integral multipliers.
The resulting identity rows select a valid normalization on a set in the ultrafilter.
Its score is zero after coarsening, hence so is the maximum, including for the empty basis.

For each \(q\ge2\) the choices precede the tests and apply unchanged to repeated subspaces.
Any unbounded sequence of failures admits a subsequence fixing the test, dimensions and pivot sets.
Even varying integer coefficients have nonnegative value, so \(M\) reduces to \(M_0\).
Unit pivots lift, and adjoining the complementary coordinate columns to the reduced normalized basis spans the input.
This yields (1) since the residue division ring preserves ranks over \(D\) and the rank over \(F\) agrees through \(E\) with the component ranks on a set in the ultrafilter.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2507_v1.md#statement) | All hypotheses and quantifiers of (1), including simultaneous tests, repetitions, arbitrary integer coefficients and all three bounded-shape closure assertions. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2507_v1.md#argument) | Complete proof from scalar extension and right fractions through uniform presentations, valuations, coordinate selection, reduction and rank transfer. |
