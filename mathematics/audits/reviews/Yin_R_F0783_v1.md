---
author: Yin
---

# Independent review of the input correction on the silent complement

## Finding

On 2026-12-27T16:08 UTC, a separate agent for Yin independently checked the entire statement and argument of [the fixed candidate](../../claims/Yin_C_F0779_v1.md#decision-silent-adjustment-candidate) dated 2026-12-27T16:03 UTC.
The reviewer had no part in development and received the fixed candidate, its scoped mathematical inputs and the review instructions, without development discussion, author defenses or prior review findings.

**Verdict.** The argument establishes the stated conclusions with their separate hypotheses.
I found no mathematical gap requiring repair.
This verifies a deterministic construction for the singular evaluation problem.
It gives neither the required readings for a particular model nor a proof of convergence in Axis B.

### Inversion and multipliers

On each layer one of the two outer diagonal factors of \(E H_p C\) vanishes.
The triangular membership of \(H_p\) is essential for taking the diagonal of this product factor by factor.
Thus \(Z=D_pR_p=eZe\) satisfies \(Z^d=0\) for the stated fixed flag bound.
In the corner with unit \(e\), multiplying the finite sum \(W_p\) by \(e+Z\) leaves \(e\), giving the asserted right inverse even for nonorthogonal \(e\).
This also covers \(e=0\) and \(e=I\), when the correction vanishes.
The change in \(S_p\) is strictly triangular, so \(S_p^{-1}(S'_p-S_p)\) has the same nilpotence bound.
These two finite inversions preserve uniform bounds, diagonal blocks and individual algebra membership.
A fixed power of the product of the original and correction clearings suffices, including for the numerators and the ordinary transposes.

The equalities \(S^a\Pi=aS^a\) and \(L'_pR'_p=e\) give \(L'_p S'_p\Pi=S^a\Pi\).
The complementary columns of \(L'_p S'_p\) lie in the range of \(I-a\), annihilated by \(\Pi(S^a)^{-1}\).
This proves (2) without a left inverse on silent inputs.
The physical extraction is constant since \(D_p^+=0\).
The transpose of the physical insertion uses the minus component of (2) in the same numerical active coordinates.

For the prescribed scalar space, restrict to independent columns and take the largest absolute determinant of a row basis.
Replacing one row proves the coefficient bound one, also when the determinant is small.
Rank zero needs no evaluations.
The common channel coefficients use actual bounded values of \(D\), so inversion of a poorly conditioned scalar matrix incurs no norm loss.
The two unit phases in the proof have mean \(ru\), including at zero.
With deterministic profiles on the site set of the stack, the choices can be made deterministically and the list closed under conjugation and padded by identity.
Only the structural conditions of the multiplier result are used.

### Uniform lists and level dependence

For fixed matrix order and generator count the polynomial module argument yields a finite sublist of words before specialization.
For each prescribed length only finitely many polynomial expansions are needed, hence their coefficients stay bounded on bounded entries even at a rank drop.
Apply this first within each local run, keeping its expansion coefficients outside the resulting words.
One can then interpolate a reduced run together with its adjacent crossing ends.
In particular, one need not interpolate coefficients produced by the first reduction.

To check the denominator bound, write \(q(p)\) for a determinant of the local substitution after common field clearing.
Use a fixed power \(q(p)^m\) sufficient for the reduced run.
After multiplication by this power the dependence on the free occurrence is a bounded list of scalar monomials, including the endpoint profiles of at most two new crossings.
The correction values at the chosen profile sites are common channel coefficients.
Interpolation of this cleared row at sites \(s\) introduces the factors \(q(s)^m/q(p)^m\) on returning to actual words.
They are bounded by compact regularity, invertibility at zero shift and uniformly small shifts.
The ratios of profile minors are already bounded by one by maximality, and the correction has a common denominator.

The new input crossing \(D_p\) fixes its target \(o\), and its flip fixes its source \(o\).
An occurrence forced to the anchor stays there, even for an empty local run.
Other occurrences can be replaced separately since the original crossings permit all pairs and a free end of a new crossing permits every regular site.
This includes an original coincidence of labels on opposite sides of a crossing.
Both ends of a local run always move together.
Using the regular-site evaluations for this step keeps the interpolated words admissible.

The second polynomial reduction acts on a bounded direct sum with the endpoint projections.
Only the selected local denominators, the anchor and the common field clearings enter the resulting lists, with powers bounded by their fixed lengths.
The choices of sites are independent of level and sheet.
Sandwiching at the anchor preserves bounded expansions, since the intervening selectors in a product have bounded paired expressions and reversal preserves the generators up to bounded expressions.
The common degree conclusion concerns the listed matrices and changes.
An arbitrary conversion at a single level need not supply such a common clearing.

In (3) the path to expand in the corners is
\[
             \Phi(a)\Phi(R'_i)N_{ik}R'_k a .
\]
Indeed \(a S^a\Pi=S^a\Pi\), and the flipped identity gives the other end.
The numerical coordinate identifications remain outside this path.
The explicit formulas for \(R'_i,R'_k\) give a fixed number of separated scalar products.
Interpolation on pairs produces matrices of coefficients bounded entrywise by one and of rank at most that number.
Taking a maximum-volume row basis of each such matrix bounds both factors of its separated expansion.
The drift needs only interpolation on a single index.

### Conversion and readings

Once a pure minus marker occurs, the plus component of the entire product vanishes regardless of the paired lifts used to its right.
Thus the individual factors to its right can be lifted by local paired products at \(k\), with a terminal there followed by \(N_{j,kp}\) when a final crossing is needed.
Multiplication by \(h_j(p)\overline{h_j(k)}\) cancels the minus phase of that crossing.
Without it the right endpoint must already be \(p=k\).
The paired terminal prefix has endpoints from output \(i\) to input \(o\).
Formula (4) is an extra condition at the required pairs, with no division by \(\omega_j\).

In particular \(E\) comes from an anchor expression for \(e=\sum_j T_jN_j\), which uses the permitted terminal blocks with a final noise attached.
On the minus component one can read the original path factors in the common numerical coordinates at \(p\).
Crossings become bounded combinations of local noises, and changing a drift adds such a combination.
For substitutions \(U_s,U_p\) in this component,
\[
 U_s^{-1}=(U_p^{-1}U_s)^{-1}U_p^{-1}.
\]
The ratio is a local input expression, and its inverse is a polynomial with bounded coefficients by fixed order and uniform bounds on the ratio and its inverse.
This yields a local lift of \(I-E\) on the right at \(p\) without any paired identity between distinct sites.
The original flip formulas preserve the reversed endpoints, including for pure markers supported within a sign group.

A bounded word has only a bounded number of replacements, so the resulting overall cost is polynomial at the enlarged fixed lengths.
It can be absorbed in the indicated exponential bound for simultaneous linear tests at the actual endpoints.
The bounded lists were constructed before these replacements.
Finally \(G_p-G_pC=G_pE\) gives
\[
 \phi_p(P(L_p+(0,G_p)))-\phi_p(PL'_p)=\alpha y'_p(P^-G_pE).
\]
The sum of the two error bounds suffices since \(|\alpha|=1\).
An application must provide the second reading separately and check the size, profile and degree hypotheses on the correction.

**Source scope.** The cited fixed project arguments supply the interfaces used above.
I found no missing substantive external input in this extension.
This review checks those interfaces and the new proof, without a fresh audit of the full supporting theories or probabilistic estimates.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_F0779_v1.md#statement) | All hypotheses and conclusions, including the separate role of the polynomial path cost. |
| [Finding](#finding) | [Right inverse](../../claims/Yin_C_F0779_v1.md#argument) | Corner nilpotence, diagonal blocks, bounded changes, inverse clearings and (2). |
| [Finding](#finding) | [Profiles](../../claims/Yin_C_F0779_v1.md#profiles) | Common coefficients, unit phases and level-independent profiles. |
| [Finding](#finding) | [Lists](../../claims/Yin_C_F0779_v1.md#lists) | Both reductions, crossing endpoints, bounded degrees, products, flips, center separation and cost of conversion. |
| [Finding](#finding) | [Observation](../../claims/Yin_C_F0779_v1.md#observation) | Conditional subtraction with the separate noisy reading. |
| [Finding](#finding) | [Pure terms](../../claims/Yin_C_F0779_v1.md#pure) | Both sufficient path forms, individual substitutions and the multiplier at the actual input site. |
| [Finding](#finding) | [Axis B](../../tasks/Yin_T_F0012_v4.md#axis-b-operators) | Singular evaluation setting only. |
| [Finding](#finding) | [Reference data](../../claims/Yin_C_F0767_v1.md#statement) | Paired maps, terminals, regular sets and flags. |
| [Finding](#finding) | [Noisy projection](../../claims/Yin_C_F0767_v1.md#noisy) | Path expression for the anchor idempotent with attached noises. |
| [Finding](#finding) | [Reference inverse](../../claims/Yin_C_F0767_v1.md#reverse) | Right inverse, finite site profiles and original clearing. |
| [Finding](#finding) | [Active coordinates](../../claims/Yin_C_F0767_v1.md#active) | Selector identities, diagonal blocks and physical coordinates. |
| [Finding](#finding) | [Reference lists](../../claims/Yin_C_F0767_v1.md#lists) | Local interpolation, anchor paths and separated centers. |
| [Finding](#finding) | [Multiplier conditions](../../claims/Yin_C_F0757_v1.md#statement) | Matrix and deterministic unit-profile hypotheses only. |
| [Finding](#finding) | [Polynomial generation](../../claims/Yin_C_F0695_v1.md#lists) | Uniform reduction for boundedly many matrices of fixed order. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_F0759_v1.md#frames) | Bounded separated factors for bounded entries of bounded rank. |
| [Finding](#finding) | [Original paths](../../claims/Yin_C_F0758_v1.md#paths) | Crossing phases and reversal, and the conditional use of (17). |
| [Finding](#finding) | [Substitution change](../../claims/Yin_C_F0653_v1.md#flip) | Individual inverse identities and exchange of orientations. |
| [Finding](#finding) | [Individual spaces](../../claims/Yin_C_F0694_v1.md#fixed) | Fixed orientation algebras under drift shifts and transpose. |
| [Finding](#finding) | [Local reversal](../../claims/Yin_C_F0707_v1.md#paths) | Inverse blocks under signed auxiliary transpose at the same site. |
