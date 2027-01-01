---
author: Yin
---

# Selected right cosets in the scaled Gram identity

## Finding

At 2027-01-01T22:56 UTC an isolated agent for Yin independently checked the entire statement and argument of C2977 v1.
The reviewer had no part in developing the proof and received the fixed mathematical text, the A0006 v2 contract and the necessary upstream mathematics without development discussion, assessments or prior reviews.

**Mathematical conclusion.**
The argument establishes the stated necessary condition for every admissible choice of \(I,E\).
The point and the positive fraction can depend on that choice, but stay fixed as the cost varies.
The auxiliary nilpotent concentration is required only along a sequence.
The argument leaves open the case of many repetitions on infinite orbits and resolves neither lower-bound question in the [contract](../../tasks/Yin_T_A0006_v2.md#contract).

### Restriction and normalization

The finite-orbit points form an invariant subgroup by taking products and inverses.
For \(k_i,k_j\in K\), membership of \(k_i g_i g_j^{-1}k_j^{-1}\) in \(K\) is equivalent to \(K g_i=K g_j\).
This gives the diagonal sum for \(E_K X\) without forming a quotient group.
Its compression to \(\ell^2(K)^k\) is injective because a vector with zero quadratic form there is killed by \(X^{1/2}\).
Right translations give the other copies.
The [blocks](../../claims/Yin_C_A2948_v1.md#weights-on-the-free-product) generate \(F\) as a group, hence generate its entire permutation image on the finite tuple orbit as a monoid.
A uniform list includes the original tuple among its images, so \(M\) is injective and both averages are invariant.

For \(A\) of size \(k\times n\), Cauchy–Schwarz on the \(m\) vectors \(g_i^{-1}A_i^*\xi\) gives \(AA^*\le mE_K X\le R^2\).
Invariance supplies the same bound for \(UU^*,VV^*\).
The [factorization](../../claims/Yin_C_A2943_v1.md#a-bounded-factor-after-normalization) extends directly to \(k\times n\) matrices since \(R\xi\mapsto A^*\xi\) is contractive into the \(n\)-column space and intertwines right translations.
Applying this on \(K\) for each piece and extending on right cosets gives the unique \(B_i\), and uniqueness gives both the formula for \(B\) and finiteness of the tuple orbit.
Cancelling \(R\) on the left by injectivity and on the right by density yields the normalized equations.
Writing \(M_E=R S_E R\) with \(S_E\) the left side of (3), the inequality \(M_E\ge cR^2/(m|I|)\) gives (3) on the dense range of \(R\).

### The spectral estimate

A nonzero kernel projection gives a fixed positive lower bound for \(p_t\).
Otherwise \(U',V'\) and their adjoints are injective contractions by equality of the two support traces for each square matrix.
Their singular laws agree with that of \(P^{1/2}\).
In [C1327 (4)–(5)](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) the products are \(U'(V')^*=e^{-d}P\) and \(P^{1/2}P^{1/2}=P\).
With trace \(\mathrm t/k\) and argument \(t/2\), the two strict tails sum to \(2\mathrm t\mathbf1_{[0,e^{-t})}(P)/k\).
Thus the closed cutoff in (4) gives \(\liminf t p_t\ge kd\) in this case.

Cauchy–Schwarz for the translated products gives the quadratic form inequality used to prove [C2948 (8)](../../claims/Yin_C_A2948_v1.md#propagation-to-a-whole-interval-of-costs).
The maximum argument uses contractivity at the boundary, strict negative mean log ratio off the identity and finiteness of the weight superlevel set.
A positive maximum of the comparison function minus the negative logarithm forces both successor logarithms to be finite.
This permits zeros and requires no support assumption.
Since the concatenation \(wh\) is reduced in blocks, \(t\rho(wh)\ge e^{-C}\min_{h\in I}p(h)\,T\).
The comparison function exceeds half its argument for large arguments, uniformly in the chosen words.
Taking the trace of \(Q_t(wh P)Q_t\) gives (5) for each \(h\) on the same projection.

### The point and the cost interval

By [C2947 (5)](../../claims/Yin_C_A2947_v1.md#summing-the-probabilities), prefixing the chosen suffixes gives mass at least \(\eta e^{-C}\) counted with repetitions.
Possible suffixes of one word have costs separated by at least \(\min_s\ell_s\), giving multiplicity at most \(1+C/\min_s\ell_s\) and hence at least a constant times \(e^r\) distinct words.
The possible prefix costs fit in two intervals of width \(C\) with nonnegative lower endpoints.
Thus the number of images divided by \(e^r\) is bounded by a constant times the original image count divided by \(e^{r_i}\).
The largest eligible \(i\) tends to infinity even for unbounded gaps.
Failure of the large-subset lower bound for a single fixed fraction gives such a sequence, since a nonempty image set has size at least one.

For each selected ratio \(x\), distinct cosets imply \(x\notin K\).
Appending \(h\) injects formal words into the interval shifted by \(\ell(h)\), preserving the images at \(h(x)\) as images at \(x\) and changing the fraction by a fixed factor.
It also preserves equality of count vectors, so \(D_{h(x)}\le D_x\).
Consequently the negation of the claimed alternatives excludes [C2976 (2)](../../claims/Yin_C_A2976_v1.md#counting-one-orbit) for each \(h(x)\), since the same auxiliary point would satisfy persistence and retain its original sequence of concentrations.
These are exactly the pointwise hypotheses in the last clause of [C2976 (3)](../../claims/Yin_C_A2976_v1.md#consequences-for-products) with \(D=G\).
The alphabet has at least two blocks with positive probabilities and \(F\) has finite abelianization, as required there.

### Averaging and endpoints

Finitely many simultaneous values of all \(wh(B_j)\) give a subset of size at least a fixed multiple of \(N\).
C2976 permits thinning inside this subset with one common choice for all ratios.
Left multiplication on the \(n\) rows of \((wh B)^*\) gives exactly \(wh(g_i g_j^{-1})C_{hj}^*\) in each term, preserving the order of the factors.
For \(Z=Z_{hij}\) and \(L=C_{hj}\), cyclicity between rectangular sizes gives
\[
 \|ZL^*Q_t\|_2^2
   =\mathrm t_n\big((Z^*Z)I_n L^*Q_tL\big)
   \le \sqrt n\,\|ZZ^*\|_{2,G}\sqrt{p_t},
\]
where \(\mathrm t_n\) sums diagonal traces and the scalar norm uses the probability trace.
Indeed \(L\) is contractive and the scalar norms of \(Z^*Z,ZZ^*\) agree.
At fixed \(T\), \(Np_t=t p_t/T\) stays bounded away from zero, so the bound \(\|ZZ^*\|_{2,G}=o(N^{-1/2})\) gives \(o(p_t)\) for the squared norm of every off-diagonal term.
Applying one retained \(w\) to (3) and using (6) forces \(c/(m|I|)\le |E|e^{-\gamma T}\) after passage to the limit, impossible for sufficiently large fixed \(T\).
For \(m=1\) the same contradiction needs no thinning or off-diagonal estimates.
The empty selection cannot dominate \(M\), and a scalar singleton gives a strictly positive constant times the identity, which dominates a positive multiple of \(M\).

For square injective \(A\), the adjoint is injective by equality of support traces, and multiplying \(a(A)\) by the phase of \(\lambda\) realizes (1) with \(d=\log|\lambda|\).
The [stabilizer argument](../../claims/Yin_C_A2948_v1.md#stabilizers) needs only one point at a time, with its own subgroup and fraction.
For two involutions the cyclic subgroup generated by their product has index at most two.
Dividing \(X\) by its norm and both factors by the square root of that norm allows [C2344](../../claims/Yin_C_A2344_v1.md#restrictions-without-a-prescribed-tail) to apply.

**Source scope.**
The cited fixed inputs cover the uses above.
In particular the proof uses the propagation and product arguments of C2948 separately from its quotient theorem.
I found no missing substantive external attribution in C2977.
I checked the applicability of the upstream results as given inputs, without independently certifying their full proofs or the literature behind them.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2977 v1 statement](../../claims/Yin_C_A2977_v1.md#statement) | All hypotheses, choices of positions, persistent repetitions, auxiliary concentration and special cases. |
| [Finding](#finding) | [C2977 v1 argument](../../claims/Yin_C_A2977_v1.md#argument) | Whole argument including normalization, the kernel case, propagation, persistence, simultaneous thinning, averaging and cited interfaces. |
| [Finding](#finding) | [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) | Comparison of scope only. |
| [Finding](#finding) | [C2975 v1](../../claims/Yin_C_A2975_v1.md#left-cosets-of-varying-subgroups) | Formal words, order of action and interval width. |
| [Finding](#finding) | [C2976 v1](../../claims/Yin_C_A2976_v1.md#statement) | Auxiliary groups in (2) and the finite-list version of (3). |
| [Finding](#finding) | [C2947 v1](../../claims/Yin_C_A2947_v1.md#words-and-probabilities) | Word probabilities and pointwise quantifiers. |
| [Finding](#finding) | [C2947 v1 mass estimate](../../claims/Yin_C_A2947_v1.md#summing-the-probabilities) | Bounds (5) for shifted intervals. |
| [Finding](#finding) | [C2948 v1](../../claims/Yin_C_A2948_v1.md#argument) | Block generation, harmonic weights, propagation before averaging, product tail and stabilizers. |
| [Finding](#finding) | [C2943 v1](../../claims/Yin_C_A2943_v1.md#argument) | Compression and bounded factorization on dense range. |
| [Finding](#finding) | [C1327 v1](../../claims/Yin_C_A1327_v1.md#two-products-with-given-marginal-laws) | Threshold and normalized trace in (4)–(5). |
| [Finding](#finding) | [C2344 v1](../../claims/Yin_C_A2344_v1.md#restrictions-without-a-prescribed-tail) | Virtually cyclic exclusion for the two involutions. |
