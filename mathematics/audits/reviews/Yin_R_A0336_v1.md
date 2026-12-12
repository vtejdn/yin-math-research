---
author: Yin
---

# Independent review of the separated band and its finite annihilators

## Whole-proof finding

On 2026-12-12T18:57 UTC, a separately assigned Codex reviewer for Yin checked the complete working-tree C_A0394 v1 with the [band-comparison decision](../../claims/Yin_C_A0394_v1.md#decision-band-comparison).
I took no part in development or repair.
I received the fixed candidate, review scope and governing instructions, and examined the statement, proof, applicable sources and fixed dependencies without a draft, development discussion, author defense or prior verdict on this candidate.
I used the earlier independent review of C_A0012 v2 only for that dependency.

All four assertions are supported at their stated scopes.
The deductions for the specific band assume the Ope26e construction and estimates.
The finite matrix criterion itself holds for any discrete group.
Neither a finite set with \(d_F<1\) for \(p_0\) nor an atom for an approximant is established, so this finding leaves the [A0001 contract](../../tasks/Yin_T_A0001_v1.md#contract) unresolved.

### Twisted trace

In (8.2) the constant term contributed by the second linear form is \(\mu(B^{-1}-1)\).
The affine action and its inverse reduce modulo every positive \(b\), so the phase in the candidate gives precisely the multiplier of \(u_{a/b}\), even for nonprimitive fractions.
Conjugation by the diagonal unitary in the argument sends each amplified twisted generator to \(u_0(\gamma)\otimes R_\gamma\) and fixes the identity fiber pointwise.
The amplified projection thus lies in the untwisted reduced matrix algebra with trace \(b^n h(a/b)\).
Lemma 8.3 gives countability, nilpotence and torsion-freeness of \(L\).
Amenability gives reduced assembly surjectivity by HK97, and the ring in BCM04 Definition 3.5 is \(\mathbb Z\), so Theorem 6.3 gives the required integer with the unnormalized matrix trace.

The cut in (3) is the positive spectral cut of \(2K_\theta-1\).
On compact subintervals away from zero the scaled Schwartz coefficients and their derivatives have uniform summable bounds with every polynomial weight.
The graded multiplication law has mixed correction terms of strictly smaller weight in each argument, giving the stated degree-\(m\) bound in the sum of input sizes for the accumulated central coordinate.
Thus \(r\) derivatives cost polynomially many terms in \(j+1\) and leave at least \(j-mr-r\) defect factors at norm at most \(1/8\).
The binomial coefficient has absolute value at most one, so the resulting polynomial times \(2^{-j}\) permits differentiation through order \(n+1\) of the identity coefficient.

All points of each difference use the same denominator.
The integer after scaling by \(b^n\) is \(O(1/b)\) on each such interval and eventually vanishes.
Rescaling the original difference by \(b^{n+1}\) takes a local average of the continuous derivative, proving its vanishing throughout each sign interval.
The normalized Riemann sum on p. 45 and the bounded defect multiplier on p. 46 give \(\|p_\theta\|_2/|\theta|^{n/2}\rightarrow1\).
This determines each polynomial of degree at most \(n\), including the sign on the negative interval.

### Equivariant comparison and scalar compression

By (10.19) the discarded squared norms sum to at most \(S\|u\|^2\) for \(u\in\mathcal U\).
Disjointness makes the sum of the retained squared norms exactly \(\|A_D^*u\|^2\).
The distinct estimate (10.28) controls the operator norm of \(A-A_D\).
The defect on the retained domains is bounded by \(\alpha+2\sqrt S\), and replacing \(T_D\) by \(T\) costs at most \(f_\ell\).
The complementary spectral distance in (10.20) is at least \(\chi-4\alpha\), giving \(c_0\le 2.1/996\) and \(c_0+\sqrt S<1/100\).
Hence \(p_0 A^*\) is bounded below.
Only the full map is needed for equivariance in the incidence representation (10.26).
Its polar decomposition gives \(S_0\le \tau_{\Gamma,N}(p_0)\), reversing (10.34).

Integrating the fiber trace (10.10) and using the identity diagonals in (10.27) gives the integral of (8.21), with multiplicity \(N\) exactly once.
The substitution \(s=qt\) gives \(q^{-n-1}\int_0^1 s^n(1-s)^n\,ds\), whose integral is \((n!)^2/(2n+1)!\).
The order of choices on pp. 7–8 and 50 fixes \(n\) before \(q\) grows, so the total trace of \(N\) copies decays as \(1/q\).

Every component map in Theorem 7.1 preserves matrix coordinates, including under deck alignment.
Thus support of \(p_0\) on coordinate \(i\) would force \(\|(1-P_i)E_P\|<1/100\) by (5) and the one-copy loss.
In (9.7) the two compressions cost at most \(2\sqrt{\beta_\ell}\) on \(E_*\) since \(OE_*=E_*\).
Equations (10.7)–(10.9) then give \(\|(1-E_P)E_*\|<1/100\), including the deleted zero summand.
But the whole identity block in Lemma 8.9 is preserved, and the two normalized sides in (9.3) have total squared weight one.
By the adjoint-square trace identity, \(E_*P_iE_*\) has fraction \(1/N\) of the positive finite trace of \(E_*\).
This forces \(\|(1-P_i)E_*\|^2\ge 1-1/N\), contradicting the preceding estimates for \(N\ge2\).

Proposition 2.2 applies since the matrix trace is in \((0,1/2)\).
The corner inverse makes \(e\) the range projection of \(Up_0\).
At least two diagonal entries of \(p_0\) are nonzero, so one eligible free generator extends a maximal free-letter word without cancellation.
Equality of the resulting coset with another contributing coset requires the same maximal length after extension, hence the identical reduced representative ending in the same letter.
The nonzero diagonal Fourier vector therefore survives, even when the initial word has no free letter.
Adjoints and disjoint translates of \(G\) in an overgroup give both asserted sides.

### Finite test and independent variables

For general \(p\), zero extension identifies \(\ker C_F\) with the finite vectors in \(\ker p\) supported on \(F\).
Taking adjoints reverses their support to \(F^{-1}\), and right translations give \(p b^*=0\) whenever \(p b^*\delta_{1_\Gamma}=0\).
Rowwise orthogonal projection therefore minimizes the squared \(L^2\) error with value \(d_F\).
Right multiplication by \(K\) contracts the tracial \(L^2\) norm, so \((I_N-B)K=K\) gives the upper bound on nullity while \(p\le K\) gives strict positivity.
Conversely the squared errors of \(B_k\) are traces of \((I_N-L_0^*L_0/c)^{2k}\), decreasing to the kernel trace, which is below one under the rank hypothesis.
Each \(B_k\) still kills \(p\) and has finite support.
The increasing extended kernels give the stated exhaustion limit by strong convergence on the identity vectors.
The intertwining test uses the gap in (10.20), and the subgroup restriction preserves the kernel trace by coset decomposition.
For \(e\) the extended kernels are all zero.
Norm approximation of the complements is available for \(p_0,e\) in their reduced algebras and gives no exact annihilation conclusion.

The common gap along the line to \(X\) makes the upper projections norm-continuous, hence locally equivalent and of constant trace.
Both bands have positive mass, so any atom has mass strictly between zero and one.
For a diffuse law, the Laurent substitution covers \([-R,R]\) and sends the countable exceptional set to a countable set.
Generic constants agree on nested intervals, and the product trace integrates a single integer because the assumed strong Atiyah property of \(\mathbb CH\) is the integer-rank property.
This uses the one-variable conclusion of [C_A0012 v2 and its review](Yin_R_A0038_v2.md#whole-proof-finding), including the finite-corner compression and countable exception argument.
Countability gives separable preduals, and free-product normal forms give the required trace for SS15 Theorem 3.1 with \(d=1\).
Using \(P^*P\) avoids the rectangular kernel subscript in Definition 2.1.
Theorem 3.4 also applies to the diffuse scalar and free Haar unitaries alone.
The argument makes no assertion for the original correlated coefficients.

### Source scope

I found the source identifications and applicability sufficient for the stated deductions.
I checked the cited passages in the 23 September 2026 Ope26e original, including Proposition 2.2, Theorems 7.1 and 9.2, the deck and model formulas on pp. 40–52 and the estimates and comparisons on pp. 65–73.
The construction, geometric existence and simultaneous sampling remain assumptions of this review.
I checked HK97 §1 through Corollary 1.3, BCM04 pp. 9 and 18–19, and SS15 arXiv:1305.1920v1 pp. 4–8 against the uses above.
I accept these external theorems at statement level without a new proof audit.
The close-projection argument in [L94](../../ledger/Yin_L_A0094_v1.md#bounded-gate-collapse-and-amenable-spectral-connectedness) uses only norm distance below one.
The assembly application here concerns the countable group \(L\) itself and is independent of the unsupported parenthetical assertion about finite generation for arbitrary reduced-algebra entries in the inspected text of L94.
The remaining route comparisons provide context only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Whole-proof finding](#whole-proof-finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Whole-proof finding](#whole-proof-finding) | [Statement](../../claims/Yin_C_A0394_v1.md#statement) | All four assertions with the preprint assumptions, general matrix scope and A0001 limits. |
| [Whole-proof finding](#whole-proof-finding) | [Argument](../../claims/Yin_C_A0394_v1.md#argument) | Entire proof including the trace, two comparisons, annihilator obstruction, finite criterion, adverse tests and independent-variable conclusions. |
| [Whole-proof finding](#whole-proof-finding) | [Ope26e](../../literature/pdf/Ope26e.pdf#page=38) | Proposition 2.2 and the construction and estimates in §§7–10 at the specified conditional scope. |
| [Whole-proof finding](#whole-proof-finding) | [HK97](../literature/HK97/Yin_U001.md#amenable-assembly) | Reduced assembly surjectivity for the countable amenable quotient. |
| [Whole-proof finding](#whole-proof-finding) | [BCM04](../literature/BCM04/Yin_U001.md#assembly-trace) | Unnormalized trace on the degree-zero assembly image for torsion-free groups. |
| [Whole-proof finding](#whole-proof-finding) | [C_A0012 v2](../../claims/Yin_C_A0012_v2.md#exact-generic-rank-for-rectangular-laurent-matrices) | Countable exceptional set for bounded rectangular Laurent matrices in one variable. |
| [Whole-proof finding](#whole-proof-finding) | [SS15](../../literature/pdf/SS15--arxiv-v1.pdf#page=8) | Definition 2.1 and Theorems 3.1 and 3.4 for integer ranks with free generators. |
