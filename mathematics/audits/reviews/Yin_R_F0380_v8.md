---
author: Yin
---

# Review of critical determinant recurrence in jointly exchangeable infinite Wigner layers

<a id="exchangeable-critical-whole-proof"></a>
## Independent whole-proof finding

At 2026-12-01T19:12 UTC a separately assigned agent acting for Yin checked the [fixed eighth version](../../claims/Yin_C_F0373_v8.md#statement) and its precise recurrence input.
The reviewer previously inspected the positive-probability recurrence, but did not develop or receive the development reasoning for the exchangeable-extension argument.
This inspection used the fixed proof and its necessary fixed dependency without a working draft, author explanation or previous conclusion on this version.
The claimed result is valid with the stated extension hypothesis and pointwise shift quantifier.

Work in the canonical joint space of all the infinite raw arrays at all sizes.
The failure event is measurable, with the original extended logarithm at any zero.
For a finite vertex permutation supported among the first \(k\) sites, the leading \(N\)-tuple is, for every \(N\ge k\), simultaneously conjugated within those \(N\) vertices in every color of that layer.
The size-dependent normalization commutes with the conjugation and the determinant is unchanged, so both relevant upper limits and their joint failure event are invariant pathwise.

In one fixed layer, permutation translates of a measurable finite cylinder can be chosen on disjoint vertex sets.
They have the same probabilities and are mutually independent because the original raw coordinates on disjoint unordered edges and diagonals, in all three colors together, have the independent Wigner layer law.
No independence between layers or of these cylinders conditional on the failure event is needed.
Joint invariance makes the probability of intersection with failure the same for every translated cylinder.
The variance of the empirical average of \(m\) cylinder indicators is at most \(1/(4m)\), so multiplying it by the failure indicator and taking expectations proves factorization for the original cylinder.
The cylinder monotone class argument consequently preserves the complete joint law of this layer on conditioning on failure of positive probability.
Doing this for each layer preserves each leading matrix triple with its full prescribed one-size law.

The conditioned sequence of leading triples is therefore an allowed coupling for the earlier uniform positive-probability theorem.
Its exact conclusion gives positive probability for the simultaneous dyadic and full limsup equality at this same fixed shift.
That event is the complement of the conditioning event, which gives the contradiction.
Ergodicity of a possibly nonergodic joint layer law and conditional independence across layers are not hypotheses of this step.
A sequence admitting the stated extension inherits the conclusion by restriction to its finite input sequence.
For the nested model one takes the same infinite iid-coordinate Wigner triple at every layer; it is simultaneously invariant and its leading restrictions have exactly the required raw inputs before the size-specific scaling.

The established conclusion concerns both upper limits, for each prescribed nonreal \(z\), with an event that may depend on \(z\).
It does not assert a full-sequence ordinary logarithmic limit or extend the probability-one conclusion to arbitrary finite couplings lacking the specified extension.
The proof uses the fixed seventh-version recurrence at its actual all-coupling positive-probability scope and otherwise elementary invariance, \(L^2\) averaging and conditioning.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Exchangeable critical whole proof](#exchangeable-critical-whole-proof) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Exchangeable critical whole proof](#exchangeable-critical-whole-proof) | [Exact statement](../../claims/Yin_C_F0373_v8.md#statement) | Critical integer input, infinite-layer hypotheses, nested restriction, simultaneous upper limits at each prescribed nonreal shift. |
| [Exchangeable critical whole proof](#exchangeable-critical-whole-proof) | [Invariant conditioning](../../claims/Yin_C_F0373_v8.md#argument) | Conjugation of all sufficiently large finite tuples, disjoint single-layer cylinder copies, variance and full marginal preservation. |
| [Exchangeable critical whole proof](#exchangeable-critical-whole-proof) | [Conditioned coupling](../../claims/Yin_C_F0373_v8.md#recurrence) | Pushforward after conditioning, contradiction with positive recurrence and nested/nonergodic cases. |
| [Exchangeable critical whole proof](#exchangeable-critical-whole-proof) | [Critical original-law recurrence](../../claims/Yin_C_F0373_v7.md#decision-critical-recurrence-reviewed) | Uniform positive probability of the same pair of equalities under every coupling of the exact one-size laws. |
