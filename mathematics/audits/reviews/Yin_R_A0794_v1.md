---
author: Yin
---

# The two logarithms of the commutator column and their precision

## Finding

At 2026-12-20T02:04 UTC an isolated agent for Yin independently checked the full statement and argument of [C840 v1 registered at 2026-12-20T02:01 UTC](../../claims/Yin_C_A0840_v1.md#decision-initial).
I had no role in proof development and received the fixed claim, the applicable rules, its mathematical inputs and the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) for scope.
I formed my findings without proposer discussion, defenses or prior findings on C840.
I then compared the inputs for the examples with the independent findings [R787](Yin_R_A0787_v1.md#finding), [R788](Yin_R_A0788_v1.md#finding) and [R789](Yin_R_A0789_v1.md#finding) on their respective fixed claims.

The argument proves all four assertions.
A single exact equality detects the regular trace among faithful states on the group algebra.
For each fixed positive scale, neither a small gap nor a small deficit from the maximum guarantees a division rank, even if both are required together.
The criterion alone gives no integrality conclusion for the regular trace of a general group and leaves the [completion criteria](../../tasks/Yin_T_A0009_v1.md#completion-criteria) open.

### The two traces and the equality cases

Group elements act unitarily in the tracial GNS construction, and the commuting right action makes the trace vector separating for the generated von Neumann algebra.
On the coarse bimodule the second tensor factor acts by right multiplication.
The contribution of the \(j\)-th commutator to the squared column is \(p_j(2I-D_j-D_j^*)\).
With the summed matrix trace, padding the column to size \(n\) adds \((n-1)\log s\) to twice the rectangular regularized potential.

Opposite multiplication places \(x_h^{-1}x_g^{-1}\) in the second factor of \(D_gD_h\), giving the representation law.
The product trace first gives \(\sigma(g)\overline{\sigma(g)}\) and then its square.
The symmetric average has norm at most one, so \(\sum_{m\ge1}r^m/m<\infty\) justifies the logarithm expansion, taking traces and regrouping by group element.
Every element has a positive weight, including the identity by a two-step return, even with repeated or involutive generators.
Thus the gap in (3) vanishes exactly when every modulus lies in \(\{0,1\}\).
The same reasoning works for the stated summable coefficients with strictly positive resulting weights.

The squared distance to \(\sigma(g)I\) detects scalar action by faithfulness in the realization.
Only the further inference \(K=\{e\}\) uses faithfulness on the original group algebra, which prevents the nonzero element \(g-\sigma(g)I\) for \(g\ne e\) from acting by zero.
For a normalized section put \(k(a,b)=c(a)c(b)c(ab)^{-1}\).
Comparing the two associations of \(c(a)c(b)c(d)\) gives \(k(a,b)k(ab,d)=(c(a)k(b,d)c(a)^{-1})k(a,bd)\).
Applying \(\chi\) gives the cocycle identity.
Distinct cosets give orthogonal unit vectors, and scalar action within each coset makes their span dense.
Conversely conjugation invariance supplies the factor \(\chi(l)\) when multiplying \(kc(a)\) by \(lc(b)\), giving exactly the twisted translations and the conjugation-invariant identity coefficient in (2).
Changing the section multiplies the cocycle by a coboundary and changes the basis by phases.

### Variation and precision

All states have the same identity coefficient, and all other coefficients of the regular trace vanish.
The squared norm of \(\sigma-\tau_G\) in \(\ell^2(G,w)\) therefore gives the deficit, and its convex combination identity gives the strictly positive excess for distinct states at interior weights.
Each coordinate is continuous for the resulting distance, while the squared tail of any difference is bounded by four times the tail mass of \(w\).
This gives both topology implications and convergence of the iterates since the moduli raised to \(2^j\) converge pointwise to \(\mathbf 1_K\).
The mixture with the trivial character is faithful for \(0<\eta<1\) and has modulus \(1-\eta\) off the identity, verifying the small-gap example.

For a match through word length \(k\), every walk of at most \(k\) steps contributes zero to both errors.
Each remaining walk contributes a factor at most one, giving (4) uniformly in the probabilities for fixed \(s>0\).
For fixed \(k\) the upper bound in (4) diverges as \(s\) tends to zero.

For each pair of integers \(k\ge1\) and \(q\ge2\), [C834](../../claims/Yin_C_A0834_v1.md#transport-from-the-free-pair) uses one equivariant pair from [C833](../../claims/Yin_C_A0833_v1.md#statement) at complexity \(4k\) with that \(q\).
The four cosets enlarge matrix sizes by four and the action only changes signs of letters.
Orthogonality of the edge components preserves injectivity and gives vanishing off the free subgroup.
Within that subgroup the short nonidentity words are Haar, and restriction to the free pair preserves the two nullities \(0,1/4\) of the same Schur border.
The angle substitution, alternating tests, abelian subgroup ranks and simple Artinian closure checked in R787 and R788 use that same pair.
The regular rank is a division rank by [Lin93, Theorem 1.3](../literature/Lin93/Yin_U001.md#group-class-and-exact-theorems) since the group is torsion-free with free normal subgroup and virtually abelian quotient.

The [C835 construction](../../claims/Yin_C_A0835_v1.md#a-family-of-surfaces) is a separate choice with the full edge condition released.
The first positive power of a short nonidentity word entering the index-four subgroup is nonidentity and has length at most \(4k\).
Its nontrivial free component or its bounded nonzero lattice character gives Haar law, and powers outside the subgroup have zero trace.
The positive Haar component of weight \(1-\delta\) preserves reduced faithfulness.
The signed transforms in the Laurent product give a kernel in all four cosets on every selected surface and none almost everywhere for Haar measure, hence discrepancy \(\delta\) for each fixed \(0<\delta<1\).
The witnesses may vary with the bound.
The nonlinear tensor measurements need only be close, so no exact linear integral constraint of C835 is being imposed on them.

For a change \(T\) of generator coordinates the unweighted column transforms by \(T\), canceling the inverse congruence on the form.
The iterated measurement evaluates the original marked unitaries after pullback.
Changing the group marking preserves the equality cases, without requiring identical numerical measurements.

### Sources

The source support suffices for these uses.
I checked [Franz, Skalski and Tomatsu, Theorem 3.7, journal p. 234](../../literature/pdf/FST13--journal.pdf#page=14).
Its subgroup correspondence for idempotent states concerns amenable discrete groups and serves only as a comparison.
For the examples I used the cited independent checks at their recorded scopes, including the [corrected dual](../literature/MSY23/Yin_U005.md#proposition-63-the-haar-example-and-its-sign), [free-field rank](../literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences), [finite substitutions](../literature/GGOW20/Yin_U001.md#exact-interface-and-definitions) and [full-matrix localization](../../claims/Yin_C_A0814_v1.md#realizing-full-matrices-by-units).
I checked the interfaces without a new full audit of the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C840 statement](../../claims/Yin_C_A0840_v1.md#statement) | All four assertions for the stated tracial states, positive scales and positive generator weights. |
| [Finding](#finding) | [C840 argument](../../claims/Yin_C_A0840_v1.md#argument) | Whole argument including tensor conventions, the scalar subgroup, converse realization, variational and convergence statements, precision and coordinate changes. |
| [Finding](#finding) | [C834](../../claims/Yin_C_A0834_v1.md#decision-reviewed-amalgam-tests) | The regular division rank and all simultaneous alternatives with exact short words, extremality and discrepancy one quarter. |
| [Finding](#finding) | [C835](../../claims/Yin_C_A0835_v1.md#decision-reviewed-exact-observations) | Faithful reduced examples with exact short words and the prescribed discrepancy after releasing the edge condition. |
| [Finding](#finding) | [FST13 comparison](../literature/FST13/readme.md#unaudited-discovery-overview) | Theorem 3.7 in the journal edition at its amenable scope. |
