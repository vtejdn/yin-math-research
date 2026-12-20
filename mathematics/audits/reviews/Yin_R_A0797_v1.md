---
author: Yin
---

# The cyclic subgroup criterion for one rank-one projection in the dyadic group

## Finding

At 2026-12-20T02:11 UTC an isolated reviewer for Yin checked the full statement and argument of [C843 v1 as registered at 2026-12-20T02:07 UTC](../../claims/Yin_C_A0843_v1.md#decision-initial).
The reviewer took no part in proof development and received the fixed candidate, the applicable rules and the scope of the assignment.
The reviewer read the argument, checked its scope against the [A0009 contract](../../tasks/Yin_T_A0009_v1.md#contract) and inspected the cited parts of C842 without access to proposer discussion, defenses or prior verdicts on C843.
The argument establishes the stated equivalence, the simultaneous ideal memberships, the obstruction to bounded approximation and the Fox gauge consequence.
The projection in (8) works for all finite lists and all exponent choices, independently of the preliminary example in (1).

### Coordinates and lifting

The common-denominator formula for dyadic translations respects conjugation by \(t\), which doubles the horizontal coordinate.
Basis inversion sends \(\rho_{g^{-1}}\) to \(\lambda_g\).
Consequently \(\partial_g Z\) corresponds to \([\rho_g,Z'\rho_{g^{-1}}]\), and the change of coefficient is bijective and isometric in each prescribed ideal.
Inversion also transports every finite-rank trace test.
In [C842, equations (1)–(3)](../../claims/Yin_C_A0842_v1.md#the-two-maps), transposing the logarithmic variation gives the stated \(P,Q\), and \(d^*J^*=0\) reduces to \(A^{-1}B^{-1}=B^{-1}A^{-2}\).

In (2) the odd terms move to the even positions, where the subtraction of twice the even terms leaves exactly one negative copy.
The preceding level has normalization \(2^{1-l}\).
For (3) the trace of the product of two translated rank-one projections is the squared modulus of their vector overlap.
Expanding the overlap gives the squared normalized geometric sum, whose integral over an arc of length \(2^{-l}\) at distance at least \(j2^{-l}\) from a fixed angle is \(O(a_l/j^2)\) for \(j\ge1\).
The two adjacent arcs cost at most \(2a_l\).
For \(1<p<2\), applying Hölder to \(\lambda^p=(\lambda^2)^{p-1}\lambda^{2-p}\) on the eigenvalues gives the asserted exponent.
For \(p\ge2\) the Hilbert–Schmidt norm suffices.

### The two window constructions

The law in (5) is absolutely continuous because of \(W\), so the square root of its probability density defines a unit vector by Fourier inversion.
At level \(0\le n\le N\) multiplication of the angle by \(2^{N-n}\) removes exactly the digits above \(n\) modulo one.
The deterministic phases agree within each residue class since \(2^m\equiv1\bmod d'\).
Disjoint levels make the horizontal error vectors orthogonal, so the mean square bound \(4\pi^2(2m/N+1/m)\) controls the squared operator norm on the whole subspace.
The endpoint estimate \(2md'\sqrt{2m/N}=2\sqrt2(d')^{-2}\) controls the trace norm in (4).
In (9) the small support of \(W\) bounds the sum of the horizontal projection errors by \(4\pi/(md')\).
The separated windows make the nonzero vertical endpoint errors mutually orthogonal, giving the operator bound \(O(1/m)\).

Each translated row has squared mass \(1/(Nd')\), and applying \(V^l\) preserves the disjointness of levels.
For \(q=n+l\le N\), oddness of \(d'\) gives the full grid of phases.
For \(q>N\), only shifts divisible by \(2^{q-N}\) in units of \(2^{-q}\) return the supporting subgroup to itself.
The resulting Fourier coefficients give the uniform lift, with grid size \(2^{q-N}d'\).
In (6) an arc meets at most two dyadic cells up to null endpoints after the deterministic shift is removed.
The first \(l\) digits of the random angle before translation come from the fair lift digits and the biased digits, since \(l\le q\).
Each cell therefore costs at most \((1-1/m)^l\).
For fixed \(0<\alpha\le1\) the bounds on the sums of \(a_l^\alpha\) are of order at most \(1+m(d')^{-\alpha/2}\) in (6) and \(1+(m^3+1)(d')^{-\alpha}\) in (9), both uniform in \(m\).

The weighted Cauchy–Schwarz bound for (1) has a trace-norm convergent majorant since the weights are summable.
Positivity of the averages and eigenvalue monotonicity justify summing the Schatten estimates.
The coefficient series have a common operator-norm limit for all \(p>1\), and the terminal averages vanish.
The tests in (7) see exactly \(c^2i^{-4}\), whereas the two transposed differences cost \(O(i^{-6})\) and \(O((2^{i^{12}}-1)^{-2})\) in the required dual norms.

### Simultaneous tests and the converse

For a horizontal word the dyadic rescaling is an automorphism, and telescoping powers in (9) gives the trace estimate, including the identity.
For nonzero height one can invert the word without changing either difference norm.
With positive height \(k\), the conjugate \(ht^kh^{-1}\) has horizontal coordinate \((1-2^k)u=a\).
The right cosets have horizontal representatives modulo \(D_0\), numbering at most \(q_g\) because \(2\) is invertible modulo \(2^k-1\) when this number exceeds one.
The conjugated test inherits the trace estimate for \(t^k\) and the operator estimates for the fixed words \(b,h^{-1}th\).
The horizontal conjugation leaves the spectral masses unchanged.
Taking the \(q_g\)-th power first costs at most \(q_g\) by preimages of arcs.
The chosen block reduces the original \(U,V\), so normalizing its vector costs at most another \(q_g\) in mass.
Compression contracts both difference norms and preserves a lower bound \(\beta\ge1/q_g\) on the expectation by compressing the rank-one minorant.
This verifies (10) with constants uniform in \(m\).

Right translations can separate all countably many finite sets of levels while preserving the estimates.
For a fixed cyclic subgroup generated by \(h_j\), (11) gives the lower bound \(c^2 4^{-j}q_{h_j}^{-9}i^{-4}\).
For \(p_\nu>1\) every retained word is a fixed power of \(h_j\), so the corresponding trace-norm error is \(O(i^{-6})\).
Every other word has operator-norm error \(O(i^{-6})\), and \(\|T\|_1\le\|T\|_p\) for \(0<p\le1\).
Cyclicity with the finite-rank test \(E\) gives \(\operatorname{Tr}(E\partial_g T)=\operatorname{Tr}(((C_g-I)E)T)\), so a fixed finite sum has pairing \(O(i^{-6})\).
These estimates apply to the trivial subgroup and to repeated or empty lists.
For a fixed list and uniform coefficient bounds, passing to the proposed limit at each fixed test before increasing \(i\) gives the same contradiction.

A finitely generated noncyclic subgroup has both nonzero height image and nonzero horizontal kernel, since a finite set of dyadic rationals has a common denominator and every subgroup of \(\mathbb Z\) is cyclic.
Clearing a denominator gives \(b^r\) with \(r>0\).
The horizontal part of \(g^l\) commutes with \(U^r\), so the arc estimate costs at most \(r a_{kl}\).
For \(\alpha=\min(1/2,(p-1)/p)\) the sum of \(w_{j,i}q_{h_j}^{2\alpha}\) converges since \(2\alpha-4\le-3\).
Thus the same vector works before choosing the subgroup or exponent.
For \(D=2^k\) the weight \(D\) gives the preceding level with normalization \(D^{1-l}\).
At residue zero the net weight is \(D-1-D=-1\), and at all other residues the successive weights decrease by one down to zero.
Both coefficient series are dominated levelwise by \(D Z'_l\), so the telescope converges in every indicated Schatten norm.
The word identities follow from \(C_{vw}^{-1}=C_w^{-1}C_v^{-1}\) and preserve all those memberships under finite sums.
This also gives compact coefficients when requested at infinity.

For \(b,t\), retaining either generator alone gives a cyclic subgroup.
A bounded representative of a Fox parameter modulo finite rank preserves the output exactly, and a finite-rank residual is trace class.
The obstruction therefore applies to either elimination.

### Source coverage and limits

The [homogeneous cycles in C842](../../claims/Yin_C_A0842_v1.md#compact-cycles) serve as a comparison.
Their finite partial sums are gauges, while the grid estimate after division by \(M=2^N\) precludes an exact bounded gauge with trace-class residual.
The proof of C843 uses its own tests and lifts.
The checked conventions and ordinary Fourier, trace and Schatten calculations suffice for the argument, with no unresolved source dependency identified.
This review covers one projection and finite lists of group elements, with no conclusion for general linear combinations, unbounded approximating coefficients or completion of A0009.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C843 v1 statement](../../claims/Yin_C_A0843_v1.md#statement) | All finite lists and exponents, the single projection, the compact variant, bounded approximation and both Fox eliminations. |
| [Finding](#finding) | [C843 v1 argument](../../claims/Yin_C_A0843_v1.md#argument) | Entire argument including (1)–(11), both spectral constructions, compression, the weighted vector, both directions and transport back to right multiplication. |
| [Finding](#finding) | [C842 v1 coordinates](../../claims/Yin_C_A0842_v1.md#the-two-maps) | Dyadic normal form, operator conventions and Fox column with its output identity. |
| [Finding](#finding) | [C842 v1 homogeneous example](../../claims/Yin_C_A0842_v1.md#compact-cycles) | Comparison of exact and approximate gauge elimination only. |
