---
author: Yin
---

# Rank bounds from a conjugation gap and converse tests with projections

## Finding

On 2026-12-16T15:02 UTC an isolated agent outside proof development independently checked the entire statement and proof of [C797 v1](../../claims/Yin_C_A0797_v1.md#decision-initial), Git blob `03f900213d42726ae16be6be921cb2b426d72491`.
I received the fixed input and review requirements, read the statement, proof, relevant contract and mathematical dependencies, and reported initial findings before consulting assessments, source audit findings or prior reviews.
No development discussion or author defense was supplied.
I find the proof valid at its stated scope.

### Graph and trace comparison

In (6) the normalized columns can be multiplied on the right by the invertible block diagonal of their denominators.
Subtracting the first column times \(Y\) leaves the second column \(([Y,X],0)^{\mathsf t}\), and the lower entry of the first column is the identity.
For the translated graph, \(K\) acts on both columns because it commutes with \(W_s\).
The two projections have trace one each, so a join of trace \(1+d\) gives a meet of trace \(1-d\) and difference of rank \(2d\), including coincident ranges.
Here \(d=\operatorname{rk}[\pi(s),X]\).
The minimum norm vector in the closed convex hull of the conjugates of a bounded input remains bounded by weak operator compactness and agreement of matrix coefficients on bounded trace vectors.
It is fixed and hence lies in \(M_2(B)\).
This identifies the invariant projection on bounded inputs with the trace expectation, entry by entry.
Pythagoras for the summed trace gives \(\|H_K\|_2^2=1/2-\|P_K-E(P_K)\|_2^2\).
Applying the gap separately bounds the subtracted term by \(2b/\kappa^2\) with the sum over \(F\).
Taking a single maximum uses the gap on the four entries together, available for a Kazhdan pair.

The Gram operator stays bounded below by the squared lower bound of the invertible change of coordinates.
C397's norm expansion justifies differentiation along the positive invertible path even for noncommuting derivatives.
The initial slope is \(-2\operatorname{Tr}(H_K^2)\) and the second derivative is \(4\|(1-P(s))H_K P(s)\|_2^2\le1\).
Thus each step costs at most \(t(-1+4b/\kappa^2)+t^2/2\) in the upper bound for \(\Phi\).
On the full two-column space the trace logarithm is unchanged under each congruence because its derivative is \(-2\operatorname{Tr}H_K=0\).

With \(\lambda=e^{-jt}\), the two norm bounds give \(\lambda^2KK^*\le\lambda I_2\) and \(U^*K^*KU\ge\lambda I\).
The square products have equal spectral traces including their kernels.
By concavity, averaging a matrix with its block sign conjugate can only increase the trace logarithm.
Since \(KV=VK\) and \(V\) is contractive, the second diagonal block is bounded above by the first.
The residual shift costs at most \(2\log 2\).
After division by \(2jt\) the spectral integrand tends boundedly to minus the zero indicator at fixed \(t>0\).
Hence \(-1+\operatorname{rk}[Y,X]\le-1+4b/\kappa^2+t/2\), with no logarithmic integrability assumption.
Letting \(t\downarrow0\) and using spectral cutoffs in the two respective algebras gives (2), since the change of each commutator has rank at most twice the sum of the two input errors.
In (3) normality puts the bounded diagonal images in the generated algebra, and the common corner trace factor cancels even for singular \(T\).

### Converse and scope

Negation of the relative property permits exhaustion by finite sets and representations lacking \(H\)-fixed vectors.
Orbit convexity supplies \(h_n\) with chord at least \(1/2\).
The product of the real Gaussian actions yields a single tracial crossed product with the canonical group trace.
The angle divided by \(\pi\) tends to zero for each fixed \(g\) and exceeds \(1/8\) for \(h_n\), including the antipodal case.
The continuous trace approximants give lower semicontinuity in the \(\ell^1\) norm.
Two failures on one line would bound the rank for \(h_n\) by \(2/16\), so each strict superlevel set is dense.
The Baire argument applies on each positive-radius closed ball because its interior is dense there.
It gives the asserted simultaneous lower bound, and the maximum form of (2) gives the forward implication for \(H=G\).

For the cyclic test, C547 obtains conditional uniformity by averaging each nonconstant Gaussian Fourier mode along \(h\).
The spectral mass at roots of bounded order tends to zero because the measures concentrate at one and give it zero mass.
For a fixed band of length \(r<\delta\), center at any nonzero sample.
Along the subsequence of radii where the averages converge at every integer translate of \(x\), the prescribed zeros contribute \(2R(d_n(x)+o(1))\) to the logarithmically weighted count.
The centered [Jensen bound](../../claims/Yin_C_A0544_v1.md#a-rotation-and-two-spectral-projections) is \(2rR+O_x(1)\), forcing the lost dimension to be at most \(\Pr(d_n\le r)=o(1)\).
Only the commutator step of the cut needs the assumption (4) on \(P\).
The trace product formula and the off-diagonal rank estimate then give \(\tau(P1_I(h))\le\delta\tau(P)\) after passing to the limit.
First decreasing \(\delta\) to \(r\), then using the complementary arc and diffuseness, gives equality with \(r\tau(P)\).
Equality of measures on arcs applies to the defining spectral set, contradicting \(0<\tau(P)<1\).

### The example and the finite-rank equation

C540's relative inverse estimate has three contributing corners, each bounded by the original commutator rank.
The same identities hold with any projection in any tracial extension, and twice the rank approximation error suffices for \(E_G\).
For \(B(\mathbb Z)\), the two-coordinate planes and the elementary subgroup give uniform almost invariance as in C557, with central translations supplied by commutators.
The matrix representation has precisely the stated semidirect action.
Reduction on the entire matrix retains the infinite central translation by three in the kernel.
Coset rewriting gives finite generation, and induction over the finite coset set preserves almost invariance while a fixed vector would already have a fixed identity component determining all the others.

The congruence calculation is independent of matrix size.
Cubing increases the minimum valuation of the difference from the identity by one, and a power prime to three preserves it.
The successive additive matrix layers give the pro-three structure and the open matrix coordinates give analyticity.
The ambient group is torsion-free, and reduction detects every nonidentity element of the subgroup.
The [discrete rank convention of JZ19](../../literature/pdf/JZ19.pdf#page=4) applies to each finite support, with both least common multiples equal to one in [Corollary 1.2(4) and the subgroup observation](../../literature/pdf/JZ19.pdf#page=5).
Passing from right to left multiplication by the adjoint on trace vectors preserves the integer rank assertion.
In C399 (8) at the identity the projection trace is a difference of two integral nullities.
Consequently nonzero elements of the scalar regular closure have both supports equal to one, and all distinct elements have rank distance one.
This gives \(D_G=R_G=E_G\).

The central semicircle has trace \(1/2\).
A solution of the [equation in A0003](../../tasks/Yin_T_A0003_v3.md#contract) would, by [C131's tensor identification](../../claims/Yin_C_A0131_v1.md#balancing-and-ordinary-finite-rank), give \(1\otimes u=u\otimes1\) over the group algebra after clearing the outer factors.
The [regular dominion argument](../../claims/Yin_C_A0131_v1.md#the-equalizer-in-the-affiliated-ring) forces \(u\in R_G\).
Thus the projection separates the rank tests from the equation and leaves the deletion question open.

### Sources and limits

I checked the original passages bound below and accept the external theorem statements in the indicated applications without a fresh audit of their complete proofs.
The definition in [Popa, (4.1.1)](../../literature/pdf/Pop07--arxiv-v8.pdf#page=32) requires a nonzero subgroup-fixed vector.
The [Gaussian angle calculation](../../literature/pdf/BHV08--draft-2007.pdf#page=290) in Bekka, de la Harpe and Valette, draft §6.3, pp. 284–285, matches the locally proved sign formula, with collinear vectors treated directly.
Their [Theorem 1.7.1](../../literature/pdf/BHV08--draft-2007.pdf#page=71) applies by invariant counting measure on the finite coset set, and the hint to [Exercise 4.4.3](../../literature/pdf/BHV08--draft-2007.pdf#page=233) gives the generator formula.
These are attributions for the local arguments.
For C557, [Ershov and Jaikin-Zapirain, Theorem 1.1](../../literature/pdf/EJZ10--arxiv-v2.pdf#page=1) applies to the unital ring \(\mathbb Z\) in size three and [Shalom, Theorem 2.1](../../literature/pdf/Sha99.pdf#page=9) to the standard integral planes and their equivalent duals.
For C131, [JZ19, Proposition 4.2](../../literature/pdf/JZ19.pdf#page=17) applies to the regular subring, and [Proposition 6.1](../../literature/pdf/JZ19.pdf#page=28) gives the reverse tensor implication for the generated regular ring.
I found no unresolved source premise for the claim.
This finding covers the cited portions of earlier claims and their use here, without a completion assessment for A0003.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A0797_v1.md#statement) | Both gap hypotheses, (2)–(5), subgroup and cyclic tests, example and scope for A0003. |
| [Finding](#finding) | [Graph](../../claims/Yin_C_A0797_v1.md#graphs-in-the-commutant-coordinates) | Graph rank, translated projections, expectation and gap estimates (6)–(8). |
| [Finding](#finding) | [Trace logarithm](../../claims/Yin_C_A0797_v1.md#a-trace-logarithm-on-the-graph) | Both derivatives, iteration, inverse bounds and congruence identity (9)–(10). |
| [Finding](#finding) | [Second column](../../claims/Yin_C_A0797_v1.md#comparison-with-the-second-column) | (11), kernel limit, affiliated cutoffs and off-diagonal application. |
| [Finding](#finding) | [Converse](../../claims/Yin_C_A0797_v1.md#proof-of-the-converse) | Both arguments, including the single extension, dense intersection and cyclic spectral cut. |
| [Finding](#finding) | [Example](../../claims/Yin_C_A0797_v1.md#an-explicit-group-and-projection) | Regular closure test, full congruence subgroup, division ring and failure of the equation. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=43) | Proposition 2.4.5 applied to the trace of a join and a meet. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=111) | Theorem 7.2.8 on operations in the affiliated algebra of a tracial von Neumann algebra. |
| [Finding](#finding) | [AP18](../../literature/pdf/AP18.pdf#page=145) | Section 9.1, especially Theorem 9.1.2 on the next page, with the matrix trace normalized for the expectation. |
| [Finding](#finding) | [C397 v1](../../claims/Yin_C_A0397_v1.md#a-finite-dimensional-choice-of-weights) | Differentiation and concavity of the trace logarithm on the positive invertible cone. |
| [Finding](#finding) | [C533 v1](../../claims/Yin_C_A0533_v1.md#statement) | Relative property (T) with a finite set and positive tolerance. |
| [Finding](#finding) | [C540 v1](../../claims/Yin_C_A0540_v1.md#crossing-an-event-boundary) | Tracial extension, event rank and three-corner relative inverse estimate. |
| [Finding](#finding) | [C547 v1](../../claims/Yin_C_A0547_v1.md#decision-reviewed-cyclic-gaussian) | Countable case of (5)–(11), conditional Gaussian limits, commutator bound, sampling and arc comparison. |
| [Finding](#finding) | [BHK18 v2](../../literature/pdf/BHK18--arxiv-v2.pdf#page=2) | Theorem 1.1 on nonempty complete closed balls, also Theorem 1.2 for density. |
| [Finding](#finding) | [C557 v1](../../claims/Yin_C_A0557_v1.md#decision-reviewed-heisenberg-models) | Multiplication, generators and property (T) for \(B(\mathbb Z)\), and arbitrary matrix size in the congruence calculation. |
| [Finding](#finding) | [C377 v5](../../claims/Yin_C_A0377_v5.md#a-torsion-free-congruence-group-at-every-prime) | Valuations, layers and compact analytic group at level three in size five. |
| [Finding](#finding) | [JZ19 source unit](../literature/JZ19/Yin_U001.md#torsion-free-p-adic-analytic-pro-p-groups) | Journal pp. 467–468, Corollary 1.2(4), complex coefficients, discrete rank convention and subgroup restriction. |
| [Finding](#finding) | [C399 v4](../../claims/Yin_C_A0399_v4.md#dimension-groups-for-regular-closures) | Formula (8) at the identity via the coordinate image of a kernel. |
| [Finding](#finding) | [C131 v1](../../claims/Yin_C_A0131_v1.md#which-rationality-is-detected) | The equivalence of the finite-rank equation and regular closure membership, applied where the two algebraic closures agree. |
| [Finding](#finding) | [LZ08 v2](../../literature/pdf/LZ08--arxiv-v2.pdf#page=3) | Proposition 2.1 and Lemma 2.2, pp. 3–5, for comparison with the conjugation estimate for finite-dimensional irreducible representations only. |
