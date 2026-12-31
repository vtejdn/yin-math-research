---
author: Yin
---

# Fixed block tests and the weight of repeated representatives

## Finding

At 2026-12-31T18:27 UTC an isolated agent for Yin independently checked the entire statement and argument of [C2789 v2](../../claims/Yin_C_A2789_v2.md#statement).
The agent took no part in development or revision and received the fixed mathematical texts and the comparison question without prior findings, development discussion or author defenses.
Both findings below use this arrangement.
The proof of v2 is valid with the stated dependence on the formats and with arbitrary common suffix coefficients.

### Separation and selection

Projecting to the free factor gives freely generating conjugates of \(x\) on both sides of the HNN identification.
Killing \(x\) and the other direct factors sends the domain of conjugation to the identity and preserves the address subgroup.
Thus HNN normal form separates different reduced differences there, and the transversal separates the remaining \(B_0\) cosets.
At reduced length \(2a\) the positive and negative halves recover both prefixes, whose last bits differ.
The cancelled suffix is common to both addresses.
For \(a\le s\) this puts exactly the same \(R_z\) inside the state for every choice of the preceding output bits, in its original order before \(g'cZ\) since \(g'c\) commutes with the coefficient algebra.
Summing the \(2^{a-1}\) output choices gives the wrong-bit error by distributivity.
These collections of coset coefficients are disjoint as the input prefix and representative vary.
Consequently Cauchy–Schwarz costs \(2^{a-1}\) once for the entire level in (5).
The identity difference gives the root discrepancy.
The common right cuts in C2787 apply to finitely many affiliated coefficient sums, with the remaining target series square summable by the row bound.
Normality then gives the same squared norm estimates without the cuts.

Within one block the reversed products sum to the identity, so a nonzero remaining common kernel admits a strict decrease.
For a stack, projecting the solution module with zero terminal values onto the common input has dimension equal to the difference of the two nullities obtained before and after imposing zero input.
Indeed the relative inverse equations in C2787 put \(y\) in the initial support of \(D\) and force \(Dy\) to equal the range projection of \(D\) applied to the input.
The relative inverse gives that output and a witness for \(y=D^*w\).
Thus the projected module is exactly the stack kernel, and polar decomposition gives the dimension difference.
For each stack of up to \(m=kj\) strings either a padded system fails the grid test or every strict decrease costs at least \(1/j\), exhausting dimension \(k\) within \(m\) choices.
The private chains use at most \(mb\) gate occurrences.
Clearing fixed denominators inside each gate graph keeps the entry sums bounded, and the separate integral state equations and zero padding preserve the linear total size and coefficient bounds.
The factors of \(1/2\) in the exact chains preserve the common kernel.
This proves the input selector identity before any suffix, labels or trial data are specified.

### Errors and recovery

At depth \(a\) write \(E_0,E_1\) for the two child errors at one parent.
Substituting the global weights into the two state equations gives \(2^{1-a}(E_0+E_1)\) and \(\pm2^{-a}(E_0-E_1)\), including at a block boundary.
Their combined squared norm is at most \(10\,4^{-a}(\|E_0\|_2^2+\|E_1\|_2^2)\).
Each parent used in the chains extends a unique retained starting prefix of this block and occurs in at most \(m\) private chains.
By (5) the entire level costs at most \(5m2^{-a}\epsilon^2\).
Only the first block adds initial discrepancies, costing at most \(m\epsilon^2\).
The graph variables solve the internal equations exactly.

Outside the union of selected labels, all final terminal rows vanish.
Every earlier terminal row corresponds to exactly one common input of the next block because the block lengths are fixed.
Recovery by \(J_iM_i^\dagger\) therefore substitutes the exact weighted states in reverse order, even when intermediate states are only affiliated.
The projections defining the inverses and kernel identities persist under the trace preserving subgroup inclusion.
All other coordinates pass by identities, permutations or zero insertions.
Their \(J\) vanishes, and direct sums add \(J\) in summed trace.
The rectangular product bound after C1312 (4) thus charges at most \(m^{i-1}L_-(M_i)\) for block \(i\), with no dependence on the trials.

For a finite horizontal row \(X=VR\), the right support of the discarded product has trace at most the trace of the high spectral projection of \(|V|\), by comparison of range projections and polar decomposition.
On that support \(X\) is a contraction.
On its orthogonal complement the squared norm costs at most \(e^a\|R\|_2^2\le Ce^{-a}\).
The same tail bound holds for every finite row and trial since \(V\) is fixed over \(H\).
The nested suprema are nonincreasing, and integrating the tail at \(e^{a/2}\) gives \(2J(V)\), also for infinite integrals.
This proves (1), and the union bound on the removed representatives and coset orthogonality give (2).

### Consequences and limits

With \(j=1\) and fixed \(b\) as in v2, \(m^r\mu_s\le m C_0 P^{-1+\eta-\theta+\delta}=o(P^{-1+\eta})\), including \(m=1\).
Absent any failed grid test, (2) with \(a=cP\) forces the weighted sum to be at least a positive constant times \(P^\eta\) for every sufficiently large trial.
Dividing by \(r m^r\) gives (4), allowing the block and group to vary.
The positive logarithmic part stays bounded by the dimension and coefficient bounds, so this would defeat a uniform lower bound across the family.
A nonintegral nullity instead violates complex strong Atiyah on a torsion-free group, and the torsion-free implication of C1114 gives a possibly different group with divergent negative logarithmic integral by integration of its tail (1).
Neither alternative establishes existence of trials satisfying (3) or resolves the Task contract.

For a given prefix, summing whole representative weights counts precisely all addresses whose representatives occur there.
This proves the bound using \(n_s\), including the multiplicity bound since at most \(2^{d-s}\) representatives occur there.
When each representative is confined to one prefix the counted set equals that prefix's addresses, proving the sharper bound.

The cited local inputs match these uses.
The review checked the relevant reasoning in C2787 and took the product inequality of C1312 and the torsion-free implication of C1114 as supplied results.
It did not audit their upstream sources or the full dependency chain for Task completion.

## Weight implication in v1

The last example of v2 **refutes** the unrestricted inference in the sentence beginning “More generally” in the [last paragraph of the v1 statement](../../claims/Yin_C_A2789_v1.md#a-consequence-for-a-proposed-uniform-counterexample).
With trivial \(H,G,L,L_0\), \(k=j=b=1\), \(d=s\ge1\) and gates \(1,0\), only output address \(0^d\) survives and only its matching input is nonzero.
The stable letter fixes \(c_{0^d}\), so multiplication by \(Z_{0^d}=c_{0^d}^{-1}\) gives \(Y=A=X_e=1\) at zero error with the row bound attained.
All \(2^d\) assigned weights \(2^{-d}\) sum to the required squared trace weight one of the sole representative.
Every prefix counts that same unit weight, giving \(\mu_s=1>2^{-s}\) for \(C_1=1\).
This leaves the distinct-representative estimate intact and concerns only the asserted sufficiency of distributing weights in the presence of repetitions.
The example does not satisfy the spread requirement in (3).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |
| [Weight implication in v1](#weight-implication-in-v1) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2789 v2 statement](../../claims/Yin_C_A2789_v2.md#statement) | All hypotheses, both alternatives, (1)–(4) and all representative weight assertions. |
| [Finding](#finding) | [C2789 v2 argument](../../claims/Yin_C_A2789_v2.md#argument) | Whole proof through the final example. |
| [Finding](#finding) | [C2787 v1 statement](../../claims/Yin_C_A2787_v1.md#statement) | Binary list, formats, trace and row conventions. |
| [Finding](#finding) | [C2787 v1 argument](../../claims/Yin_C_A2787_v1.md#argument) | Coset separation, right cuts, selected products, graph equations, residuals and trace cut. |
| [Finding](#finding) | [C1312 v1 product bound](../../claims/Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) | Applicability of (4) and its product consequence to rectangular affiliated maps. |
| [Finding](#finding) | [C1114 v1 statement](../../claims/Yin_C_A1114_v1.md#statement) | Torsion-free implication and divergence from its tail (1). |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Omitted-zero normalization and individual versus uniform consequences only. |
| [Weight implication in v1](#weight-implication-in-v1) | [C2789 v1 statement](../../claims/Yin_C_A2789_v1.md#statement) | Setup, definition of prefix weight and applicability of the example. |
| [Weight implication in v1](#weight-implication-in-v1) | [C2789 v1 final statement paragraph](../../claims/Yin_C_A2789_v1.md#a-consequence-for-a-proposed-uniform-counterexample) | The per-address sufficiency assertion beginning “More generally” with repeated representatives. |
| [Weight implication in v1](#weight-implication-in-v1) | [C2789 v2 final example](../../claims/Yin_C_A2789_v2.md#counting-the-full-weight-of-repeated-representatives) | Zero-error trial with one representative and equal assigned weights. |
