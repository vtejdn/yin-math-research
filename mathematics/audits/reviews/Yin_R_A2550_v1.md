---
author: Yin
---
# One cyclic modulus, a positive unitary average and a shifted projection average

## Finding

At 2026-12-30T16:08 UTC, a separate agent for Yin independently checked the full [statement](../../claims/Yin_C_A2571_v1.md#statement) and [argument](../../claims/Yin_C_A2571_v1.md#argument) of C2571 v1.
The reviewer had no part in developing the proof and used the fixed mathematical texts, the original contract and the applicable rules in isolation, without prior findings or development discussions.
The argument establishes (1)–(3) with the stated quantifiers.

### The sequence and its realization in one group

The sequence assertion in C2570 alone would not ensure the required spacing.
Its [measured construction](../../claims/Yin_C_A2570_v1.md#the-measured-equations) uses [C1114's finite searches](../../claims/Yin_C_A1114_v1.md#effective-small-spaces) for every sufficiently large multiple of \(2000\) in the exponent.
The bounds \(n\le 2^{(\log_2 P)^2}\) and \(N\le nP^{1-9\cdot10^{-10}}\) give \(d=O((1+\log P)^2)\).
Thus the squared threshold \((16d)^{2d}2^{-P/2}\) is at most \(e^{-cP}\), and \(cn/(D T m^2)\) gives (4) since \(D\le 2N\) and \(T m^2\) costs only powers of \(1+\log P\).
The [combined shifts and linearization](../../claims/Yin_C_A2570_v1.md#why-the-combined-shifts-work) give an injective square of fixed size with the inverse equations already present.
The free group on the three shifts realizes the prescribed permutations and has the required infinite cyclic subgroups.
The bits come from infinite cyclic factors, including both free address factors.
This use requires no rational half projection in a torsion-free group.

Each \(qz\) has infinite order, including for \(q=e\).
Even repeated targets leave the stable letters free by projection killing the base.
Consecutive runs at distinct heights leave nonzero intervening powers of \(a\), so the amalgamation identifies two free bases.
The [normal forms](../../claims/Yin_C_A0377_v3.md#normal-form-source) give embeddings and exclude new torsion by cyclic reduction, also for the final conjugacy to the independent lamp.
Each word in the increasing union already lies at a finite stage.
Right cosets preserve the regular spectral laws, including the bit projections.

The [finite list operations](../../claims/Yin_C_A1114_v1.md#groups-and-word-problems) and [time permutations](../../claims/Yin_C_A0491_v1.md#recording-the-times-by-permutations-of-independent-bits) use finite words, matchings and binary orbits.
Fixing a sufficiently large integer \(j_0\) makes the whole sequence effective without testing spectra.
The resulting presentations and all subsequent relations are computably enumerable, which is the countably generated scope of [Chiodo's Theorem 3.9 in C413](../../claims/Yin_C_A0413_v1.md#recursive-torsion-free-quotients-and-two-fixed-words).
In [C447's two-generator extension](../../claims/Yin_C_A0447_v1.md#making-the-groups-available-at-prescribed-distances) projection to the free factor detects both free lists, and the finitely many relations recover \(a=y^{-1}xy\) and every original generator from \(x,y\).
This preserves finite presentation and gives one torsion-free \(G\) and one \(u\) before choosing \(r\).

### The trace estimate and scalar diagonal

Treating each \(a^j b_i^{\pm1}a^{-j}\) as one letter gives (5) with fixed coefficients.
The triangular solves preserve injectivity.
On each lifted spectral space the retained coordinate bounds the old input norm by the new one.
Projection through the same threshold is injective there by the strict reverse inequality above it, giving the [summed dimension comparison](../../claims/Yin_C_A0448_v1.md#dimension-at-a-singular-value-threshold).
In the [interval construction](../../claims/Yin_C_A0448_v1.md#the-interval-operator-with-no-free-boundary-variables) the left equation now forces \(\eta_i=D a^{-j}x\).
Propagation leaves exactly \(M_jx\) on the right, also at \(j=0\).
Boundedness of the lift for each interval suffices.
Disjoint outputs split the input Gram, and summing over the \(j+1\) origin positions gives the entire block trace with weight \(2^{-j-2}\).
The fixed ratio of consecutive scales makes the first eligible \(P_j\) comparable to \(t\).
The weight leaves exponent \(-1+8\cdot10^{-10}\) before logarithmic losses, enough for (1) at every sufficiently large \(t\).

For odd \(r\), multiplication by \(2f\) is injective and \(2f p(u)=f+D_r\).
Distinct copied columns allow all modulus terms to occupy distinct diagonal places.
The row multipliers cost at most an additive constant in the lower estimate for logarithmic depth for each \(r\).
The polar isometry of \(R_r\) is unitary by finiteness, so \(b_{L_r}=2 b_{R_r}\).
Each paired row of \(K\) contributes the two-by-two all-ones block of \(I-J\).
The unique lower solve in (8) is bounded since \(D_r\operatorname{sgn}(f)=f\), and the top correction is \(-D_rK^*K\) because \(K\) has scalar entries.
This leaves precisely \(L_r\) and preserves the estimate with \(k\) independent of \(r\).
Integrating \(b_{H_r}(e^{-t})\) over \(t>0\) gives infinite negative logarithmic part, while boundedness controls the positive part.
At each cosine zero the first derivative order with a jump is \(r\), including \(r=1\).
Piecewise integration by parts gives decay of order \(r+1\), hence summability with weight exponent \(a<r\).
The jump excludes finite Fourier support, and subgroup inclusion preserves these coefficients.

### The two averages

The denominator of \(W(v^N)\) vanishes only on a null set and has the numerator's modulus.
The two circle expansions give \(E W=-(4-|g|)/(4+|g|)\), yielding (9).
Since \(D_r^2=g^{2r}\), neither ordered mixed term in \(H_r^2\) requires a product of averages.
Signed monomial pairs isolate each matrix entry, and padding with opposite pairs permits \(N/q>2\|H_r^2\|\).
Walsh conjugation contributes the rational factor \(1/N\), and the off-diagonal phases have nonzero degrees modulo \(N\), so their means vanish.
The resulting copies of \(H_r^2/C\) are positive and injective with norm below \(1/2\).
Squaring doubles the logarithm and scaling adds a finite constant per diagonal coordinate.

The plus space is exactly the graph \(x=Vy\).
Undoing the common conjugation and multiplying on the left by \(d h^{-1}\) preserves the graph equations by injectivity, without commuting \(h\) through \(d\).
The inverse coordinate changes have a common factor \(1/\sqrt N\), leaving integral equations after rescaling with no added input coordinates.
The absolute value of the centered projection average is two copies of \(E V/2\), giving (3) and the finite logarithm of the unshifted average.
The sizes of these realizations may depend on \(r\).
The [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) concerns integral matrices themselves, so these divergences do not resolve its torsion-free questions.

### Source scope

The direct inputs and their cited uses are identified above.
I found no missing source for these steps.
I used the normal-form and embedding theorems at the scopes recorded in C377 v3 and [C413](../../claims/Yin_C_A0413_v1.md#source-scope), without a fresh inspection of the original publications or a new audit of the earlier claims' full proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A2571_v1.md#statement) | All quantifiers, (1)–(3), Fourier support and summability, and logarithmic consequences. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A2571_v1.md#argument) | Whole proof, including the direct input applications, common group and size, spectral estimates and both realizations. |
