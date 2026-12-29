---
author: Yin
---

# Bounded tensor tests and the two marked trace readings

## Finding

At 2026-12-29T07:00 UTC I found the full statement and argument of C2277 v1 correct.
I reviewed them for Yin as an isolated agent with no role in proof development.
I received the fixed proposal and dependency locators without development discussion or prior verdicts on the proposal.
I formed my findings from the proof and its inputs before comparing the relevant earlier Claim reviews.
The base was `f8845d534454eef3e3196dbcfeac4d17aab92f99`, with the four working blobs specified below.

### Arithmetic and the lattice

For fixed \(D\) the rounding mesh times the odd part of \(n\) is at most \(n2^{-\lfloor n/D\rfloor}\), since powers of two are invertible at every imposed prime.
The prescribed zero prefix satisfies its own congruences.
The density error from \(1-\rho\) is at most \(2L\rho+1/(100(H+1))\).
This gives full support, the stated lower bound and total variation tending to zero uniformly in \(D\).
Orthogonality gives the prescribed moments, including the zero prefix.
Centered alternating tensors have a positive definite product pairing on each index string and different strings are orthogonal.
Triangular expansion therefore proves faithfulness, while merging powers never increases the sum of absolute exponents.
This proves short word agreement and gives the denominator bound since \(\sum_i\lfloor n_i/D\rfloor\le\lfloor(\sum_i n_i)/D\rfloor\) for the absolute moment indices \(n_i\).

Each repetition has as many distinct rotations as the length of its primitive cycle.
Pairing terms at consecutive prime exponents in Möbius inversion yields integral Euler exponents, and subtraction of the divisor sums recovers the congruences.
For a scaled cyclic monomial the odd congruences follow at the multiple of the repetition index, and the factor \(2^{39rk}\) suffices at two for \(r>0\).
The zero exponent case is scalar.
In the free product recursion the degree \(n\) term of \(J^{-1}\) multiplies a positive-order series, leaving only \(-P_n\) and \(-Q_n\) as new terms in the respective equations.
In the given order \((I-U)X=U\) and \(Y(I-V)=V\), so the middle subtraction cancels \(UV\).
Entrywise centering kills all traced powers of \(XY\).
Cyclicity justifies the formal logarithmic derivative, and the path construction has an acyclic internal block, giving exactly \(I-z^bW\) after elimination, also for \(b=1\).

At odd primes division by the scalar powers is legitimate in the dyadic ring.
For a primitive length \(h\) dividing \(qk\) but not \(k\), its multiplier already contains \(q^{1+v_q(k)}\).
Otherwise it supplies the valuation lost on passing to \(k/h\).
Each diagonal insertion carries its scalar once and each coordinate uses at most \(r\) scaled letters.
Hence \(40rk-d\lfloor rk/D\rfloor\ge39rk\) for \(d\le D\).
At \(r=0\) the regular factor has no nontrivial returning powers.
This covers all matrix sizes.

C1894 needs only the indicated norms, integral pairings and the lower Gram bound for its rounding and reserved coordinates.
The atom preserves that bound.
The identity has a single unit coordinate, so subtracting the integral means places the centered lattices in its orthogonal complement.
Tensoring those coordinates preserves each product pairing with finite support.
Equality of Gram forms ensures every additive relation maps to zero.

### Ranks and logarithms

For a diffuse law the diagonal has product measure zero, giving the asserted Hilbert–Schmidt convergence on the single factor.
Only the vacuum prefix contributes to the extended commutator for \(j=i\), since a nonempty prefix ending outside \(i\) cannot be erased by that multiplication.
For \(j\ne i\) the whole prefix space is invariant and the last factor is untouched.
Thus operator norm convergence suffices against each fixed finite-rank operator and pair of commutant translates.
Their density forces each cycle component to vanish.
MSY23 applies to bounded nonselfadjoint tuples, with injectivity giving affiliated invertibility in the finite algebra.
The diffuse construction and the regular trace therefore give the same polynomial inner ranks.
Each inverse gate adds one invertible diagonal pivot, so elimination and zero padding preserve the comparison for all rectangular group matrices.

The atom at one has precisely the irrational mass (3), which tends to zero since \(L\ge H\).
The diffuse exceptional component contributes at most \(-\rho\int_1^\infty ds/s\) to the logarithm.
The bounded density has finite logarithmic integral by the square-summable radial expansion of C2272, which also gives Haar mean zero.
Scaling adds only a finite constant on the positive spectrum.

### Marked observations and scope

The Fejér approximants have norm at most one, so the tripled repeated inputs divided by three are contractions.
Telescoping bounded products gives convergence of both signed pairings in C2254 v2 at each degree.
The padded law has weight \(3M/m\) on the original Gram complement.
C2260 therefore gives both series at both addresses, and total variation controls the exact input moments simultaneously in every degree.
C1693 includes the spectral projections needed for the cutoff.

The first crossing of \(9/20\) is strict and lies below \(3/5\) by irrationality and the ratio bound.
The high projection then exceeds the \(j\) columns by at least \(1/5\) at a suitable cutoff, whereas the kernel intersects the \(N\) columns in trace greater than \(7/20\).
Here \(\tau(B^*B)=2\).
In units of \(M/(m^2N)\) the lower bound \(217/1920\) exceeds \(1/9\) and still exceeds \(1/18\) after losing \(24/1000\).
The trigger estimate retains \(3/2\) by the compressed moment error \(1/(5000j)\).
For the diffuse law every positive mass level has finite time, but the mass integral diverges and truncation retains at least \(3/20\) of it.
The covering intervals and summable errors of C2269 thus give finite individual costs and infinite weighted sum even with varying permitted laws.

For each nonidentity word, faithfulness excludes equality in \(|\tau(w)|\le1\).
The integers in (2) tend to zero along that word's own unbounded orders with a fixed multiplier.
This forces vanishing, as does order one with multiplier one.
The changed pairings do not identify formal coefficients or answer the regular-representation questions of [A0001](../../tasks/Yin_T_A0001_v1.md#contract) or [A0006](../../tasks/Yin_T_A0006_v2.md#contract).

### Sources and limits

I found no missing substantive source for these steps.
I checked the MSY23 interfaces in the cited units and the [free projection endpoints](../literature/CK14/Yin_U001.md#ck14-u001) used through C2258.
[Shlyakhtenko and Skoufranis, Theorem 3.4](../../literature/pdf/SS15--arxiv-v1.pdf#page=8) in arXiv:1305.1920v1 gives integrality with all \(d_j=1\) for the diffuse free normal tuple.
It is a comparison only.
I did not re-audit the external proofs or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2277 v1 statement](../../claims/Yin_C_A2277_v1.md#statement) | Blob `38c313dd36335798c4c3e639a484d239df574281`. All quantifiers, both traces, arithmetic, lattice, ranks, logarithms, readings and rigidity. |
| [Finding](#finding) | [C2277 v1 argument](../../claims/Yin_C_A2277_v1.md#argument) | Same blob. Entire proof and the interfaces below. |
| [Finding](#finding) | [C1894 v1](../../claims/Yin_C_A1894_v1.md#simultaneous-realization-in-standard-integer-coordinates) | Cyclic Gram construction and its hypotheses, compared with [R1858](Yin_R_A1858_v1.md#finding). |
| [Finding](#finding) | [MSY23 U002](../literature/MSY23/Yin_U002.md#theorem-31-all-four-implications-reconstructed) | Left finite-rank cycles and injectivity of full affine matrices. |
| [Finding](#finding) | [MSY23 U004](../literature/MSY23/Yin_U004.md#theorem-56-exact-equivalences) | Affiliated invertibility and inner ranks. |
| [Finding](#finding) | [MSY23 U005](../literature/MSY23/Yin_U005.md#definition-61-and-proposition-62-the-dual-system-route) | Bounded dual pairing at fixed cutoff. |
| [Finding](#finding) | [C1693 v1](../../claims/Yin_C_A1693_v1.md#decision-reviewed-free-basis) | Dyadic freeness for bounded entries, compared with [R1653](Yin_R_A1653_v1.md#finding). |
| [Finding](#finding) | [C2254 v2](../../claims/Yin_C_A2254_v2.md#decision-reviewed-two-translations) | Both words, signs and diagonal identities, compared with [R2221](Yin_R_A2221_v1.md#finding). |
| [Finding](#finding) | [C2257 v1](../../claims/Yin_C_A2257_v1.md#the-two-coefficient-sequences) | Second series (8). |
| [Finding](#finding) | [C2257 v1 projections](../../claims/Yin_C_A2257_v1.md#rank-spectral-gap-and-domination) | Lower endpoint and absence of kernel on the smaller block. |
| [Finding](#finding) | [C2258 v1](../../claims/Yin_C_A2258_v1.md#a-spectral-cutoff-from-finite-data) | Columns, normalization and compressed projection bound. |
| [Finding](#finding) | [C2260 v1](../../claims/Yin_C_A2260_v1.md#decision-reviewed-uniform-precision) | Compression, both series and substitution errors, compared with [R2227](Yin_R_A2227_v1.md#finding). |
| [Finding](#finding) | [C2269 v1](../../claims/Yin_C_A2269_v1.md#decision-reviewed-delay-sum) | Blob `caeb754f8644b9c810de9018e0bdc3c796b79ed7`. Both conventions, cutoffs and delay summation, compared with [R2236](Yin_R_A2236_v1.md#finding). |
| [Finding](#finding) | [C2272 v1](../../claims/Yin_C_A2272_v1.md#decision-reviewed-extreme-times) | Blob `53f2059a81c8251c31560fd434b24637ef7e2936`. Radial logarithm expansion, compared with [R2238](Yin_R_A2238_v1.md#finding). |
| [Finding](#finding) | [C2274 v1](../../claims/Yin_C_A2274_v1.md#where-the-failures-occur) | Blob `aef88130d76c6520dec861705ac6eefcb838122c`. Crossing and singular cutoff arguments, compared with [R2242](Yin_R_A2242_v1.md#finding). |
