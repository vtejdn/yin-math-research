---
author: Yin
---

# Independent review of the infinite-support sign example

## Finding

At 2026-12-21T18:30 UTC I found that the [argument of C1135 v1](../../claims/Yin_C_A1135_v1.md#argument) establishes the [statement](../../claims/Yin_C_A1135_v1.md#statement) through (5) with the stated [limits](../../claims/Yin_C_A1135_v1.md#scope-for-the-zero-divisor-question).
I inspected Git blob `d18dedcfc39541be02da23474ae657f125b2a5d9`.
I worked for Yin in an isolated agent context and took no part in developing or repairing the proof.
I received the fixed input, scope, human requirements and applicable rules without proposer discussion or defenses.
I formed initial findings from the mathematics and necessary inputs before reading assessments or prior reviews.
This finding gives no Task completion judgment.

### The phase and the generated subgroup

In the coordinates of C776, moving \(c^{-1}\) through \(z^{-1}\) in the adjoint term gives the displayed \(cD\).
The difference of squared moduli forces \(z=\pm1\), where cancellation requires \(w=\pm\mathrm i\) with the corresponding sign.
The nonzero transverse derivative of the modulus difference and the tangential derivative in \(w\) give two simple zeros.
Their Haar measure is zero, so the selfadjoint operator is injective and its polar factor is an odd selfadjoint unitary.
Outside the disks of radius \(2h\), integrating the squared derivative estimate contributes at most a constant times \(h^2\int_{2h}^1 d\rho/\rho\).
The disks contribute \(O(h^2)\).
The weighted difference integral therefore converges for \(0<\alpha<2\), and the frequency lower bound in each variable gives (1), with \(\alpha=0\) supplied by unitarity.

The continuous \(w\)-mean has values zero and one at \(\mathrm i\) and \(-\mathrm i\), respectively, ruling out support at a single frequency in \(z\).
Both \(b\) and \(b^{-1}\) have first coordinate one, whereas every \(cz^jw^k\) has first coordinate zero and negates that axis.
The two products in the commutator thus have disjoint supports and are nonzero by unitarity of \(u_0\).
The perturbed support retains the pair in (6) and meets the class of \(bc\), so its image generates the Klein quotient.
Squares of lifts in the three nonidentity classes span a finite-index translation lattice, and each square is inverted by another lift.
This proves finite index and forces every homomorphism to \((\mathbb R,+)\) to vanish, hence finite abelianization by finite generation.
The coefficient formula in C935 fixes \(u\) under subgroup expectation.
The weighted convolution estimate for the exponential factors and the finite coset rewriting preserve (1) on \(H\).

On each translation component the exceptional set is contained in finitely many circles.
After a frequency shift, averaging over the annihilator of a nonzero cyclic direction selects the corresponding Fourier coefficients.
Each translate of the averaging subgroup meets the exceptional circles in a set of zero Haar measure on that translate, so dominated convergence gives continuity everywhere.
Intersections of affine cyclic sets are empty, points or cosets of their intersection subgroups.
Thus a finite cover would put every component in the continuous torus algebra and the half-trace projection in \(C_r^*(P)\).
I checked [HK97, Corollary 1.3](../literature/HK97/Yin_U001.md#amenable-assembly) in the publisher TeX and [BCM04, Definition 3.5 and Theorem 6.3](../literature/BCM04/Yin_U001.md#assembly-trace) on pages 9 and 18–19 of the author PDF.
For countable amenable \(P\) the reduced assembly map is onto, and torsion-freeness makes the trace on its image integral.
This verifies the scalar contradiction in C1098 without assuming that the projection has dense finite vectors.

### The two parities

I checked KLM88, Theorem 1.4, on printed page 676 of the publisher edition.
The torsion-free group \(H\) has a normal abelian lattice of finite index, so it is elementary amenable and its ordinary group ring over the field \(\mathbb C\) is a domain.
I accept these external statements at the indicated scope without reviewing their proofs.
The twist exchanges the two halves, so a finite vector in either is orthogonal to every right translate of its twist.
The resulting zero product excludes such a nonzero vector, and applying both complementary projections to \(a\) excludes a nonzero finite denominator.

The polynomial \(p\) is invariant under inversion of \(d\), hence central, and has only finitely many zeros in the circle variable with zero in its essential range.
This gives dense range, injectivity and the spectral assertions for \(2p^2\).
Thus \(q=up\) is injective and infinite in support, and \(x=2\pi p\) is positive with the required range closure and twist orthogonality.
At both singularities \(p\) vanishes to order \(2k\), allowing extension of the derivatives of \(pv\) through order \(2k-1\).
Counting \(O(N)\) frequencies of maximum coordinate size \(N\) gives a summable bound \(O(N^{J+2-2k})\) for each weighted shell when \(k=J+5\).
Conjugation by \(V\) preserves this summability for every prescribed \(J\).

### Algebraic separation

The signed sum vanishes by orthogonality, and opposite parities ensure finite support of the testing products.
At \(d^{j+l}y\) the conjugated factor contributes \(\overline{q_{d^{l-r}t^{-1}}}=Q_{r-l}\).
At \(td^{j+r-l}y\) it contributes \(p_l\) since \(t\) inverts \(d\).
The opposite signs give exactly (8).
Weighting a convolution by \(\lambda^n\) weights both factors, which yields (9) with finite sums at each index.

On the unit circle the last sequence in (9) is square summable and the Laurent multiplier is nonzero almost everywhere.
Off the circle the backward shift gives exponential bases \(1,-1,\lambda,-\lambda\).
Decay on one end kills the first pair of polynomial coefficients separately on even and odd indices, and division by \(\lambda^n\) gives the other pair at the opposite end.
Consequently \(U_0U_1\ne0\) excludes a common root of the minors away from \(1\) in \(\mathbb C^\times\).
At \(1\) the common column is nonzero by injectivity on square summable sequences.
Differentiating (9) with \(a=b=1\) gives \(-p*p*(nU_n)_n\).
If every minor had zero derivative, the resulting proportionality would make \((n+c)U_n\) polynomial on each parity.
Linear growth of the translation coordinate gives the finite first weighted square moment from (1), whereas any nonzero such polynomial forces at least a harmonic divergence.
Vanishing at both indices \(0,1\) is impossible for this sequence.

The Laurent ideal therefore contains \(X-1\) as a finite combination of minors.
Eliminating \(g_\bullet\) gives invariance under \(d\) for arbitrary functions in (7).
For every element of the support of \(u\) the two sequences are then constant and the common column at \(1\) remains nonzero.
This forces invariance under the generating support, proving \(W=I_\chi\) by algebraic separation.
The absence of finite vectors in the orthogonal complement gives surjective finite restrictions of \(A_0\).
For \(I_\chi\) one additional site suffices to correct the signed sum.
These restrictions isolate a site of any nonzero element of \(B_0\), and simultaneous translations give both remaining equalities of (3).

### Positive convolutions and scope

In the extension of C1092 (9), \(\sum_t\|w_t\|_1=\|x\|_1^2\) justifies the sum of squares in convolution norm, and \(\sum_t C_t<\infty\) follows from (2) already for \(J=1\).
Telescoping the signed adjoint words gives the upper estimate with \(\sum_t C_t^2<\infty\).
For the reverse estimate the relative translate is \(ab^{-1}\) for right multipliers \(a,b\), so the odd rows generate \(W\) over \(R\).
Each generator difference has a finite expression in them, giving (4) by the row inequality.
Signed Følner vectors give zero infimum for the Laplacian and hence for the positive convolution.

Restriction to the diagonal gives the adjoint coefficients \(|\pi_g|^{2m}\) with trace scaling one and \(\tau^{\otimes 2m}(P_m)=4^{-m}\).
The two nonzero coefficients in (6) and \(\sum_g|u_g|^2=1\) force \(\theta<1\).
The off-identity mass after scaling is bounded by \(\theta^{2m-2}\), and at \(m=1\) it cancels the identity in the signed sum.
Absolute summability permits the same Følner test there.
In C1106 (2) the distance to the stated interval is nonnegative, continuous and convex on \([0,1]\).
The identity rescaling gives trace zero, so faithfulness places the spectrum of \(Z_m\) in that interval.
The strictly positive common lower bound consequently holds for \(m\ge2\).

I checked the invoked arguments against [R729](Yin_R_A0729_v1.md#finding), [R893](Yin_R_A0893_v1.md#finding), [R1049](Yin_R_A1049_v1.md#finding), [R1055](Yin_R_A1055_v1.md#finding) and [R1063](Yin_R_A1063_v1.md#finding) at the scopes below.
In particular the least-support assertions of C1092 serve as a comparison.
Here \(A_0\cap R=0\) and the self-product space contains the infinite vector \((|x_g|^2)_g\).
Thus (3)–(5) and the moments in (1) do not force a finite zero divisor.
The [deletion test of C1133](../../claims/Yin_C_A1133_v1.md#real-weights-after-deleting-a-product) uses a finite multiplication table, which this example lacks.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_A1135_v1.md#statement) | All group, support and parity assertions, (1)–(5) and the spectral endpoints. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_A1135_v1.md#argument) | Whole proof including the phase, the support cover, smoothing, (6)–(9), algebraic separation and both operator comparisons. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_A1135_v1.md#scope-for-the-zero-divisor-question) | Finite and infinite supports in the product space, absence of finite denominators and scope of the zero-divisor comparison. |
| [Finding](#finding) | [C776](../../claims/Yin_C_A0776_v1.md#decision-reviewed-path-ratios) | Group coordinates (6)–(7), the three translations, signs, squares, torsion-freeness and finite index. |
| [Finding](#finding) | [C935](../../claims/Yin_C_A0935_v1.md#decision-reviewed-regular-kneser) | Trace-preserving subgroup inclusion and selection of the subgroup coefficients by expectation. |
| [Finding](#finding) | [C1098](../../claims/Yin_C_A1098_v1.md#decision-reviewed-sign-cosets) | Integral trace of projections in the reduced algebra of the countable torsion-free amenable group. |
| [Finding](#finding) | [KLM88](../literature/KLM88/Yin_U001.md#klm88-u001) | Theorem 1.4 for the ordinary complex group algebra of the torsion-free elementary amenable subgroup. |
| [Finding](#finding) | [C1106](../../claims/Yin_C_A1106_v1.md#decision-reviewed-optimal-law) | Convex trace minimum (2) for the normalized diagonal inclusion and distance to a closed interval. |
| [Finding](#finding) | [C1092](../../claims/Yin_C_A1092_v1.md#decision-reviewed-exact-products) | Half-rank sign comparison, relative translates, sum of squares and signed Følner tests. |
