---
author: Yin
---
# Independent review of spectral counts with bounded displacement of the logarithmic threshold

## Finding

At 2026-12-22T06:02 UTC I found that the [argument of C1243 v1](../../claims/Yin_C_A1243_v1.md#argument) establishes its [statement](../../claims/Yin_C_A1243_v1.md#statement) at Git blob `8b0f42d5d661bbc3eecc16b63071c3121850f192`.
Both constants in (1) can be fixed before choosing the targets.
The countable realization uses torsion and gives no conclusion for torsion-free groups.
I make no Task completion assessment.

I reviewed the proof for Yin in an isolated Codex context outside its development and repair.
I received the fixed input and scope without proposer discussion or defenses.
I formed initial findings from the statement, argument, necessary mathematics and source units before consulting assessment decisions and earlier project reviews.

### The selected position and the inverse row

The labelled carry in C1237 reads exactly the bits passed on the forward traverse.
The return restores the observation point, so the prefix test cuts at the all-ones value of the first \(k\) counter digits.
The added central sign halves the trace of the working corner to \(1/16\).
The conditional probabilities of the code length, the zero counter value and the \(h\) destination bits give (4).
Summing over the \(\ell\) positions and all strings recovers \(\kappa w_k\).
The independent coefficient corner of \(D\) therefore uses its normalized trace.

In (5) only \(h\) forward steps and \(h\) backward steps survive in \(H\).
The forward labels of \(D_1\) multiply last on the left, so the entry of \(R\) at \(i\) is \(G_i^{-1}\).
The two array indices are \(z_0^r q^h\) and \(G_i^{-1}\).
Their relative index records \(r,h,i\) and all digits including leading zeros.
Exactly one prefix meets the predicate, since every eligible length already contains the first \(\ell/2\) bits.
The negative central sign changes anticommutation there into the coefficient \(2ab_m'\) in (7).

The difference equation for \(w_i\) has data \(g_i'-a f_i\) and terminal value \(r_0\).
The backward coefficients have uniformly bounded absolute sum, and the row with entries \(b_i'\) has norm \(\sqrt\ell\).
The last start equation hence fixes \(u_m\) with inverse coefficient of norm \(1/2\).
Forward propagation to \(h\) gives the first line of (8), including the empty sum when \(m=h\).
Back substitution from \(u_h\) has uniformly bounded column norm and leaves a uniformly bounded remainder independent of \(s\).
This proves the factorization through one site, the norm bound and the exact entry \(M^d/2\) times a unitary.

### Elimination and the two column bounds

The first path realization uses only inverses of identities minus finite shifts with unitary labels.
Keeping whole shifts together preserves the interval decomposition.
Deleting at most \(\ell/\lfloor e^t\rfloor\) edges leaves an inverse of norm at most \(e^t\).
Summation with (4) and truncation in fixed products give the exponential estimate for the remainder in (9).
Each inverse costs at most \(\ell\) on a block, so a fixed exponent \(b_0\) suffices for the two multipliers together with the inverse row.
The identity components of both multipliers preserve the original corner and the auxiliary inverse misses it.
Thus \(P B_0 Q=0\) exactly.

The two negative signs in (11) cancel in the upper right block.
For each endpoint column the squared coefficients at order \(a_0\) and distances at least \(\ell/2\) sum to at least \(c\ell^{2a_0-1}\), while the fixed number of entries at any site costs at most \(C\ell^{2a_0-2}\) in squared norm.
The column Gram operators are scalar on their endpoint projections.
This gives the single mass in (13) with trace one before weighting, and all other blocks of \(Z\) use at most one \(D_0^{-1}\).
The whole \(Z\) still factors through the same site.

The second realization satisfies the fixed dyadic data and central compression hypotheses of C1242.
For both the forward and the adjoint steps, each intermediate inverse contributes the initial run length plus one to the squared norm on a unit vector of fixed run length.
For each fixed translation and sign, only one of the \(\ell\) positions can continue a run past \(k\), giving the bound \(C(\ell+t)\) on the sum after the common cut.
For either column in (12), different types have orthogonal inputs and outputs at a given position.
With half the exponential weight on each column, C1242 (6) therefore applies with
\[
 b_\ell=C\ell^{a_0-1/2}\sup_{\omega:(k,\omega)\in\mathcal I}M^{d/2}.
\]
The two bounds multiply to give the factor \(1+t/\ell\) in (15).
Using the cruder factor \(1+t\) on the other blocks suffices because \(a_0>b_0+4\).
Cutting on both sides loses at most twice the complementary trace, since closed multiplication cannot increase the discarded rank.
The same rank argument permits discarding a whole type at cost (4) for \(Z\) alone.

### The threshold, weights and group

The overlapping lamp patterns in C1228 conflict at every nonzero displacement of magnitude less than \(l\).
Their matrix units contribute \(2^{-l}\) times the summed trace.
The complement contributes no small values, and polar decomposition gives exactly the strict threshold \(b_{\rm int}e^{t/2}\) in (16).
For the lower bound the actual corner (12) precedes both cuts.
Its high spectral subspace on any finite collection of types intersects the full low subspace trivially by the norm inequality on that intersection.
Normality then gives (19), including at atoms.

The first moment of \(p_n\) is finite by summation by parts.
Since \(8n\le\ell<16n\), the choice in (17) eventually lies in the permitted range and rounding changes the scale by at most \(M^{1/2}\) in either direction.
The tail first moment and the geometric sum over occupied lengths leave room for upward rounding of the masses.
The increasing-length cylinder count in C1237 realizes the resulting probabilities, also when the entire mass comes from fractional binary digits.
At each length the sum of the unrounded prefix counts is at most \(2^{\ell/2}\).
Each lost fraction costs at most \(c_*w_k2^{-\ell/2}/\ell\) in (18), and \(w_k=0\) forces all corresponding \(p_n=0\).

For \(t/2<n\le t-C_1\), (15) divided by the threshold is \(O(e^{-C_1/2})\).
For smaller assigned \(n\) it is \(O((1+t)e^{-t/4})\).
On unused types the retained polynomial is negligible for \(\epsilon(2a_0-1)<1/2\), and the other unused types cost at most \(\kappa e^{-\epsilon t}\).
The truncated remainder leaves the bound strictly below threshold.
Intersecting the high subspace with the kernel of the discarded difference proves (20).
The geometric tail of the rounding errors and the floor in \(f(\lfloor v\rfloor)\) cost respectively an exponential error and at most one extra unit of displacement.

The integer arrays modulo the central involution are torsion-free abelian, and their acting group is torsion-free metabelian.
This gives derived length at most four for both array factors and confines their torsion to the indicated signs.
The bit and lamp factors have torsion-free quotients by their normal elementary abelian subgroups.
Translations generate all array sites from the identity sites.
The two list coordinates separate all prescriptions while their marked powers supplement fixed generators, leaving the word, matrix size and denominator independent of the list.

### Logarithms and source evidence

After the two unit shears in (7), the \(w\) equations contribute \(h\) factors of modulus \(M\).
The \(u\) equations contribute one factor of modulus two and \(m\) of modulus \(M\).
This gives (21) with summed trace.
The exponential tail of the positive logarithm and the nonnegative block logarithms control both parts after summation.
The chain pivots have zero logarithm on every block, and the eliminating shears and their inverses have integrable positive logarithm by the same truncation bounds.
Sign conjugation and multiplicativity give zero logarithm for each shear.
The final square doubles the logarithm and only the matrix corner receives the weight \(2^{-l}\).

For the unit ratio hypothesis, telescoping logarithms gives \(\log f(t)=o(t)\), making the exponential error negligible.
Monotonicity handles bounded shifts, including the squeeze by fixed dilations for regularly varying tails.
For the stretched exponential the unit increment of \(t^\beta\) tends to zero.
Integrating the strict count gives the negative logarithmic integral, proving the necessary condition.

I checked [R1189](Yin_R_A1189_v1.md#finding), [R1193](Yin_R_A1193_v1.md#finding) and [R1178](Yin_R_A1178_v1.md#finding) on the respective inputs used here.
Restoring each initial selector and excluding the appended decision reproduced the reviewed blobs.
R1189 records the attribution of the binary count to the extended Kraft inequality in Vou24, slides 20–22.
I checked the [Schur identities](../../claims/Yin_C_A0012_v1.md#rational-expressions-and-explicit-polynomial-schur-realizations) and the [closed product rank argument](../literature/MSY23/Yin_U004.md#lemma-59-a-local-domain-aware-proof) at the scopes used by C1242.
I accept bounded multiplicativity from the FK52 unit for the finite tracial interval corners and affiliated multiplicativity from the HS07 unit, author edition pp. 3–7, with the recorded printing corrections.
Multiplying the normalized logarithm by matrix size gives the summed version in each case.
I relied on the recorded source inspections without a new audit of the originals and found no unresolved source use.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1243_v1.md#statement) | All targets in (1), uniform constants, fixed word, group and countable assertions, logarithm, (2), examples and necessity. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1243_v1.md#argument) | Whole argument (3)–(21), including the recurrences, exact corner, both realizations, counts, rounding and determinant. |
| [Finding](#finding) | [C1237](../../claims/Yin_C_A1237_v1.md#decision-reviewed-critical-tails) | Counter and prefix test (3)–(5), array pairing, interval traces, chain estimate (10), coding after (14) and retained group factors. |
| [Finding](#finding) | [C1242](../../claims/Yin_C_A1242_v1.md#decision-reviewed-counter-graphs) | Path realization and inverse corner, dyadic counter realization, truncation, common cut and both estimates for the lifted columns in (1)–(6). |
| [Finding](#finding) | [C1228](../../claims/Yin_C_A1228_v1.md#one-integral-group-ring-element) | Rational lamp matrix units in (11), orthogonality, trace and scalar scaling. |
| [Finding](#finding) | [FK52](../literature/FK52/Yin_U001.md#bounded-multiplicativity-and-the-finite-tracial-adaptation) | Bounded multiplicativity for the invertible interval factors with finite tracial coefficients. |
| [Finding](#finding) | [HS07](../literature/HS07/Yin_U001.md#affiliated-logarithms) | Ring and determinant product for affiliated factors with integrable positive logarithm, under summed trace. |
