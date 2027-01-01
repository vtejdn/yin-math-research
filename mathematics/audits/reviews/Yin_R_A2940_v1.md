---
author: Yin
---

# Generator detection from a separated row of a minimal failure

## Finding

At 2027-01-01T20:06 UTC a separate agent for Yin independently checked the full [statement](../../claims/Yin_C_A2950_v1.md#statement) and [argument](../../claims/Yin_C_A2950_v1.md#argument) of C2950 v1.
The reviewer had no part in developing the proof and received the fixed mathematics, its specified dependencies and the [A0006 v2 contract](../../tasks/Yin_T_A0006_v2.md#contract) without proposer discussions, defenses or prior verdicts on the claim.
The comparison (2), its adjoint form and the sufficient action and quotient conditions follow with the stated uniformity.
I found no mathematical gap or missing substantive source for these deductions.
I checked the cited upstream results at their uses and did not conduct a fresh review of their entire proofs or a completion review of A0006.

### Cutoffs and inversion

The [minimality conventions](../../claims/Yin_C_A1311_v1.md#two-choices-of-a-smallest-failure) fix the sizes and edge coefficients along a sequence.
Under [integral ranks](../../claims/Yin_C_A1312_v1.md#under-integral-ranks), C1312 (1) uniformly bounds the integral of the absolute difference between the logarithmic tails of \(y\) and \(X\) on the positive half-line, giving \(\lvert J_T(X)-J_T(y)\rvert=O(1)\) at finite \(T\).
In particular this comparison never subtracts two infinite integrals.
The [full product estimate](../../claims/Yin_C_A1312_v1.md#comparing-without-a-change-of-scale) uses the [positive expansion bound](../../claims/Yin_C_A1192_v1.md#expansion-in-a-positive-direction) with the summed trace for rectangular products.
In the [cutoff argument](../../claims/Yin_C_A2946_v1.md#passing-to-the-median), discarding the two spectral parts above \(e^T\) saves \(T\) times the sum of their ranks, exactly enough to pay for the change of the product by [rank comparison](../../claims/Yin_C_A2915_v1.md#elementary-comparisons-and-the-common-cutoff).
The coefficient one on both factors is therefore available, and splitting a sum at half the threshold costs only a dimension constant.

Write \(c=\min(I,e^T|y|^{-1})\) and \(p=\mathbf1_{[0,e^T]}(|y|)\).
The low part of \(v^{-1}s v\) is \(p(y^{-1}s y)c\) and the complementary part has norm at most \(e^{-T}\|v\|\le1\).
The tail at \(e^{T+r}\) of the whole product is bounded by the tail at \(e^r\) of \(v^{-1}\), since \(\|s v\|\le e^T\).
Clipping above \(e^T\ge1\) preserves the negative logarithmic integral of \(y\), proving (3) even for \(T=0\).
For a square unit at an allowed inversion and each finite \(T\), the full \(J\) is finite on \(D,V_k\) and both inverses.
The difference \(J(D)-J(D^{-1})\) is \(k\log\Delta(D)\) for the normalized matrix trace.
Multiplicativity cancels the two factors from \(V_k\), giving \(\Psi(D^{-1})=\Psi(D)-J(D)+J(D^{-1})\).
This makes the induction uniform without a uniform bound on \(J(v)\).
Numerical coordinate maps commute with the corresponding diagonal copies of \(v\), and moving adjoints to the leaves uses symmetry of \(S\).

### The projection and the logarithmic density

Every part is nonempty and proper, so its evaluation is nonzero by C1312 applied to its indicator vector.
Only finitely many such vectors occur, so one can discard a single finite initial segment of the sequence.
The [replacement formula](../../claims/Yin_C_A1312_v1.md#rows-with-fewer-terms) applies to these parts and to coordinate rows since every row has at least two terms.
In particular \(x z^{-1}=B_i(e_j^*)^{-1}e_i\) is affiliated over \(H\) by decomposition into right cosets of \(H\).
Writing \(D_l=g_l d_l\) gives \(D^*D=\sum_l d_l^*d_l\) over \(H\).
The product and sum estimates bound \(J(D^*D)\), and comparison with \(D_1^*D_1\) bounds \(J((D^*D)^{-1})\) by \(2J(D_1^{-1})\).
Thus this inverse is allowed and \(D(D^*D)^{-1}D^*\) is the range projection, with bounded entries in the indicated translates in (4).

For \(y=X_{ac}\) the right factor \(X_{ac}^{-1}X_{ai}\) is the adjoint of the common column ratio \((X^*)_{ia}((X^*)_{ca})^{-1}\).
The left factor \(X_{ji}X_{ai}^{-1}\) comes directly from column \(i\).
Both and their reciprocals use only coordinate replacements.
The factorization of \(z^{-1}v\) therefore costs \(O(M)\) since \(y^{-1}v=c\).
Now \(e^*D=z^{-1}\) gives the upper bound in (5), and \(v=D_1^{-1}e_1^*D v\) with \(PD=D\) gives the lower bound with coefficient one.

For \(W=[V_k,U V_k]\), positivity of \(F(W)-F(V_k)\) follows from the shifted inverse formula for the logarithm.
Its trace is \(O(M)\) when \(\Psi(U)=O(M)\) by \(W=V_k[I_k,V_k^{-1}U V_k]\) and the scalar error bound \((\log 2)/2\) per row.
For unitary \(U\), \(F(W)-UF(V_k)U^*\) is positive with the same trace.
The two trace norms thus control the change under conjugation, giving (6) by reflection in \(P\) and telescoping.
For \(U=P\), compressing the first positive difference by \(P\) costs at most its full trace, while \(F(PV_m)\) is supported on \(P\) and dominated by \(F(W)\).
This gives (7).

In the [estimate preceding the limit in C2915 (8)](../../claims/Yin_C_A2915_v1.md#positive-functionals-from-the-joint-high-spectral-projections), \(q_r\) is the high **left** projection.
Thus \(e^r V_m^{-1}q_r\) is contractive, and the count above \(e^{-r/2}\) for \(Aq_r\) is at most that above \(e^{r/2}\) for \(AV_m\).
Integrating yields \(2\|A\|^2J(AV_m)+m\) as an upper bound, applicable to \(A=e^*P\) by (5).
Replacing the logarithmic density by \(F=F(V_m)\) costs a bounded amount.
In \(\mathrm t(ee^*PFP)\) the replacement of \(PFP\) by \(PF\) costs at most \(m\|[F,P]\|_1\), proving (8).

### Separation, uniformity and sources

Conjugating \(P_{lj}\) by \(g_j^{-1}\) puts it in \(g_j^{-1}g_l\mathcal N(H)\) even for nonnormal \(H\).
Its compression to \(\ell^2(E)\) vanishes by (1).
Splitting the translated unit vector at \(E\) costs at most \(2\sqrt\epsilon\) in its matrix coefficient.
After multiplication by \(\tau(F_0)\), changing the density back costs \(O_L(M)\) by (6) since \(g_j\) is a marked letter.
The \(m(m-1)\) ordered terms together cost at most \((m-1)\tau(F_0)/(8m)+O_L(M)\).
Hence (7) and (8) force \(\Lambda=O_L(M)\), also immediate if the density vanishes.
The opposite comparison uses \(J(y^{-1})=O(1)\) and the cutoff product bound.
Taking the supremum over finite cutoffs commutes with the supremum over letters, allowing infinite \(S\) and infinite cost.
On passing to \(B^*\), the adjoint of \((y^*)^{-1}s y^*\) is \(y s^{-1}y^{-1}\), giving the stated column version.

I checked the [HS07 source unit](../literature/HS07/Yin_U001.md#affiliated-logarithms) against Definition 2.1 and Lemma 2.3 in the [author edition, pp. 3–4](../../literature/pdf/HS07--author.pdf#page=3), and [Proposition 2.5, p. 7](../../literature/pdf/HS07--author.pdf#page=7).
I accept multiplicativity here only on the indicated integrable units.
For the [boundary argument](../../claims/Yin_C_A2915_v1.md#support-over-a-fixed-quotient-and-over-varying-groups) I checked [BKKO17, published edition, Definition 2.1, boundary existence and Proposition 2.3, pp. 39–40](../../literature/pdf/BKKO17--published.pdf#page=5) and [Proposition 2.8, p. 42](../../literature/pdf/BKKO17--published.pdf#page=8).
I accept those boundary facts for discrete \(Q\) without a full proof audit of either source.
The orbit closure of each probability contains all point masses, so the open conditions of giving a translate of \(U\) mass greater than \(1-\epsilon\) cover the compact probability space.
A finite subcover gives bounded word lengths in the common generating list for the fixed action and open sets.
Pullback along \(g\mapsto\pi(g)z_0\) gives the required \(t^{-1}E\) mass and (9) gives disjointness.
For a kernel, faithfulness of the boundary action supplies such a neighborhood for each nonidentity image, with finitely many pairs under the fixed pattern.
This use needs no determinant hypothesis on all kernel matrices.
The result neither forces a separated row in a smallest failure nor bounds the generator costs themselves.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C2950 v1 statement](../../claims/Yin_C_A2950_v1.md#statement) | Both minimality settings, all entries and cutoffs, the adjoint assertion and the sufficient quotient condition. |
| [Finding](#finding) | [C2950 v1 argument](../../claims/Yin_C_A2950_v1.md#argument) | Entire proof including the projection, trace estimates, action criterion, uniformity and applicability of the cited inputs. |
