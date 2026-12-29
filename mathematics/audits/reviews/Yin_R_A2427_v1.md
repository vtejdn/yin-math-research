---
author: Yin
---

# Independent review of the extension comparison in C2456

## Finding

At 2026-12-29T21:10 UTC I found the full statement of C2456 v1 proved, including the equivalence, (3)–(6) and the circuit assertion.
I was an isolated reviewing agent with no role in developing the proof.
I first read the proposal through its initial decision (Git blob `a78ed8c6feb9dbb51340b7e7f5a0fd9dee45e3bc`), then C2453 v1 (blob `d2c2827665cb77b9ad84f4637cc0c00a9dd0b7bf`) and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) for conventions.
I received no development discussion, defense or earlier review of this proposal.

Conjugating \(nI_d\) by a model letter gives \((b_i n b_i^{-1})I_d\) because \(b_i n b_i^{-1}\in N\) commutes with every correction in \(Z\).
A mismatch with the prescribed conjugation makes the trace of the resulting relation zero.
Likewise a nontrivial product in \(B/Z\) excludes an identity entry at every fixed site, so all relations descend.
For \(Z=C_B(N)\), the generators and \(N\) together put the entire conjugation image of \(G\) inside that of \(B\).
Conversely, writing \(g=n\sigma(w)\) identifies the first coordinate in (7) as \(n\beta(w)\).
The actions on \(N\) agree for all words, so this preserves multiplication, and retaining \(w\) makes the map injective.
Its first coordinate modulo \(Z\) is \(\lambda(g)\), regardless of the path word.

I checked the marked pairings and walk comparison in C2453 at the radii used here.
For each finite stage one can first secure the connection probabilities and then make the losses from truncation and rational approximation small enough for \(1/j^2\) in total per letter.
The reverse path at the endpoint gives the inverse partial permutation.
Even with repeated letters and adjoints, each of at most \(j\) steps pulls its exceptional set back by a permutation, costing at most \(1/j\) in total.
On the remaining sites an identity word closes in the initial tree and cancels by paired reversals.
On all sites, including the added entries, the first pullback component still evaluates to the group word.
In particular no nonidentity word contributes before removing the free coordinate.
The finite ball test includes every suffix of each tested reduced free word, and the inverse of each completed translation agrees with the required inverse on those steps.
The regular action of the finite image then gives zero normalized trace for each separated word, even if its permutation on the ball has fixed points.
This preserves all tested traces simultaneously and leaves the kernel diagonals unchanged.

The domain singular measures divided by the copy count have fixed mass and common compact support, so the Gram moments suffice.
The positive mass of the limit is at most the lower limit of the positive masses, in the direction needed because \(\log t>0\).
After subtraction, \(\log(x^2+1/t)\) has a common upper bound on the positive support and decreases to \(2\log x\).
This yields (3) for finite \(L_B\), with the case \(-\infty\) automatic.
For a fixed outer test of size \(e\), its corrections are kernel coefficients, so substituting a single size \(d\) choice per letter gives admissible permutations on \(ed\) sites with corrections \(zz'\).
All repetitions and adjoints use the same substituted matrices.
Division by \(d\) alone thus gives a lower bound \(e L_B(X;Z)\) before division by \(e\) and passage to the outer infimum.
No infimum needs to be attained.

At each \(q\) in the common quotient, the automorphisms induced by its lifts fill the prescribed coset of \(\operatorname{Inn}(N)\), since one can multiply a lift on the left by any kernel element.
Pairing the quotient coordinate with the conjugation action thus gives the same image on both sides, with kernel \(Z(N)\) and matching images of the adjusted letters.
The lifts generate with \(N\) on either side since their cosets generate \(Q\).
This proves equality of the normalized infima, without identifying unamplified determinants.

A kernel gate costs \(d p(T)\) by separate copies, regardless of the price of a larger block gate.
Each multiplier uses \(d\) charged letter gates, free corrections and free integer routing, with the operations reversed and inverted for an adjoint.
Free kernel corrections stay free, and reuse of outputs requires no repeated gate.
This transfers the bound with the stated prices, in both directions for the matched extensions.
With free kernel gates one charged coset lift per signed coefficient unit suffices for (6).
The review uses only the forest construction, circuit conventions and measure argument of C2453 and gives no completion finding for A0006.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2456 statement](../../claims/Yin_C_A2456_v1.md#statement) | All hypotheses, marked model equivalence, centralizer case, normalized comparisons, common outer action and circuit bounds through (6). |
| [Finding](#finding) | [C2456 argument](../../claims/Yin_C_A2456_v1.md#argument) | Whole proof, including pullback and free coordinate, simultaneous word tests, singular measures, iterated models, quotient identification and gate charges. |
| [Finding](#finding) | [C2453 forest comparison](../../claims/Yin_C_A2453_v1.md#decision-reviewed-forest-quotients) | Invariant forest hypothesis, finite marked pairings, partial permutations, walk traces, circuit conventions and omitted-zero measure inequality. |
